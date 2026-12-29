"""Read durations that people type."""

import re
from collections.abc import Callable
from fractions import Fraction

_ONES = (
    "one two three four five six seven eight nine ten eleven twelve thirteen "
    "fourteen fifteen sixteen seventeen eighteen nineteen"
).split()
_TENS = "twenty thirty forty fifty sixty seventy eighty ninety".split()
_WORDS = {word: number for number, word in enumerate(("zero", *_ONES))}
for _ten, _word in enumerate(_TENS, start=2):
    _WORDS[_word] = _ten * 10
    for _one, _suffix in enumerate(_ONES[:9], start=1):
        _WORDS[f"{_word} {_suffix}"] = _ten * 10 + _one
# Longest first, so that "twenty five" wins over "twenty".
_WORD = re.compile(rf"\b({'|'.join(sorted(_WORDS, key=len, reverse=True))})\b")

_HOUR = r"(?:hours?|hrs?|h)"
_MINUTE = r"(?:minutes?|mins?|m)"
_SECOND = r"(?:seconds?|secs?|s)"
_PART = r"(?:1/[234]|[23]/[34])"


def _hundreds(match: re.Match[str]) -> str:
    """Return "a hundred and twenty" and the like as one number."""
    hundreds = 1 if match[1] == "a" else int(match[1])
    return str(hundreds * 100 + int(match[2] or 0))


def _part_of_hour(match: re.Match[str]) -> str:
    """Return a fraction of an hour as minutes."""
    return f"{Fraction(match[1]) * 60} minutes"


# Applied in order: later phrases rely on the rewrites made by earlier ones.
_PHRASES: tuple[tuple[str, str | Callable[[re.Match[str]], str]], ...] = (
    # Words and marks around a duration that do not change it.
    (
        r"^(?:(?:about|around|approximately|approx\.?|roughly|circa|exactly"
        r"|just|for) |~ ?)+",
        "",
    ),
    (r"(?: (?:or so|long|exactly))?[.!]*$", ""),
    # Fractions in words. "2 half hours" is left alone, so it is rejected.
    (r"\b3 quarters?\b", "3/4"),
    (r"\b2 thirds\b", "2/3"),
    (r"(?<!\d )\b(?:(?:a|1) )?half\b", "1/2"),
    (r"(?<!\d )\b(?:(?:a|1) )?quarter\b", "1/4"),
    (r"(?<!\d )\b(?:(?:a|1) )?third\b", "1/3"),
    (r"\b(?:a )?couple (?:of )?(?=(?:hour|hr|minute|min)s?\b)", "2 "),
    (r"\b(a|[1-9]) hundred\b(?:(?: and)? ([1-9]\d?)\b)?", _hundreds),
    # "2 and 1/2 hours" is the mixed number "2 1/2 hours".
    (rf"\b(\d+) and ({_PART}) ({_HOUR}|{_MINUTE})\b", r"\1 \2 \3"),
    (rf"(?<![\d/])({_PART}) (?:of )?an? (?:hour|hr)\b", _part_of_hour),
    (rf"(?<=and )({_PART}) (?:hour|hr)\b", _part_of_hour),
    (r"\ban? (?=(?:hour|hr|minute|min)\b)", "1 "),
    (r"^(?=(?:hour|hr) and )", "1 "),
    # "2 hours and a half" is "2 1/2 hours".
    (rf"\b(\d+) ?({_HOUR})\.? and ({_PART})$", r"\1 \3 \2"),
)

# A comma marks decimals only before one or two digits, so "1,000" is rejected.
_AMOUNT = r"(?:(?:\d+ )?\d+/[1-9]\d*|\d+,\d{1,2}(?!\d)|\d*\.\d+|\d+)"
_DURATION = re.compile(
    rf"(?:(?P<hours>{_AMOUNT}) ?{_HOUR}\.?)?"
    r" ?(?:(?:, ?and|,|and|&|\+|plus) ?)?"
    rf"(?:(?P<minutes>{_AMOUNT})(?P<unit> ?{_MINUTE}\.?)?)?"
    rf"(?: ?(?:(?:,|and) ?)?(?<!\d)(?P<seconds>\d+) ?{_SECOND}\.?)?"
)
_CLOCK = re.compile(rf"(\d+):([0-5]\d)(?::00)?(?: ?{_HOUR}\.?)?")


def _normalize(text: str) -> str:
    """Return the text in lower case with words written as digits."""
    result = text.lower()
    for mark, fraction in (("½", " 1/2"), ("¼", " 1/4"), ("¾", " 3/4")):
        result = result.replace(mark, fraction)
    result = " ".join(result.split())
    result = re.sub(r"(?<=[a-z])-(?=[a-z])|(?<=\d)-(?=[a-z])", " ", result)
    result = _WORD.sub(lambda match: str(_WORDS[match[1]]), result)
    for pattern, replacement in _PHRASES:
        result = re.sub(pattern, replacement, result)
    return result.strip()


def _amount(text: str | None) -> Fraction:
    """Return the value of a matched amount, or zero if there is none."""
    parts = (text or "0").replace(",", ".").split()
    return sum((Fraction(part) for part in parts), Fraction())


def _read(text: str) -> Fraction | None:
    """Return the minutes in normalized text, or None without a duration."""
    if clock := _CLOCK.fullmatch(text):
        return Fraction(int(clock[1]) * 60 + int(clock[2]))
    match = _DURATION.fullmatch(text)
    if match is None:
        return None
    hours, minutes, unit, seconds = match.group(
        "hours", "minutes", "unit", "seconds"
    )
    if hours is None and unit is None and seconds is None:
        return None
    # A number without a unit means minutes only after hours, as in "1h30".
    if minutes is not None and unit is None:
        if not (minutes.isdecimal() and int(minutes) < 60):
            return None
    total = _amount(hours) * 60 + _amount(minutes)
    return total + _amount(seconds) / 60


def parse_minutes(text: str) -> int:
    """Return the minutes in a duration that a person typed.

    Args:
        text: Hours, minutes or both, such as "2h 15m", "1:30", "1.5 hours"
            or "half an hour".

    Returns:
        The duration in whole minutes.

    Raises:
        ValueError: The text is not a duration in whole minutes.
    """
    total = _read(_normalize(text))
    if total is None or total.denominator != 1:
        raise ValueError(f"not a duration in whole minutes: {text!r}")
    return total.numerator
