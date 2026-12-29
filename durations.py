"""Read durations that people type."""

import re
from fractions import Fraction

_ONES = (
    "one two three four five six seven eight nine ten eleven twelve thirteen "
    "fourteen fifteen sixteen seventeen eighteen nineteen"
).split()
_TENS = "twenty thirty forty fifty".split()
_WORDS = {word: number for number, word in enumerate(_ONES, start=1)}
for _ten, _word in enumerate(_TENS, start=2):
    _WORDS[_word] = _ten * 10
    for _one, _suffix in enumerate(_ONES[:9], start=1):
        _WORDS[f"{_word} {_suffix}"] = _ten * 10 + _one
# Longest first, so that "twenty five" wins over "twenty".
_WORD = re.compile(rf"\b({'|'.join(sorted(_WORDS, key=len, reverse=True))})\b")

_HOUR = r"(?:hours?|hrs?|h)"
_MINUTE = r"(?:minutes?|mins?|m)"

# Applied in order: each phrase is rewritten before a shorter one inside it.
_PHRASES = (
    (r"½", " 1/2"),
    (r"¼", " 1/4"),
    (r"¾", " 3/4"),
    (r"\b(?:3|three) quarters of an hour\b", "45 minutes"),
    (r"\b(?:a )?quarter (?:of )?(?:an )?hour\b", "15 minutes"),
    (rf"\b(\d+) and a half ({_HOUR})\b", r"\1.5 \2"),
    (rf"\ban ({_HOUR}) and a half\b", r"1.5 \1"),
    (rf"\b(\d+) ?({_HOUR}) and a half\b", r"\1.5 \2"),
    (r"\b(?:a )?half (?:an? )?hour\b", "30 minutes"),
    (r"\ban? (?=(?:hour|minute)\b)", "1 "),
)

# A comma marks decimals only before one or two digits, so "1,000" is rejected.
_AMOUNT = r"(?:(?:\d+ )?\d+/[1-9]\d*|\d+,\d{1,2}(?!\d)|\d*\.\d+|\d+)"
_DURATION = re.compile(
    rf"(?:(?P<hours>{_AMOUNT}) ?{_HOUR}\.?)?"
    r" ?(?:(?:,|and|&|\+) ?)?"
    rf"(?:(?P<minutes>{_AMOUNT})(?P<unit> ?{_MINUTE}\.?)?)?"
)
_CLOCK = re.compile(rf"(\d+):([0-5]\d)(?: ?{_HOUR}\.?)?")


def _normalize(text: str) -> str:
    """Return the text in lower case with words written as digits."""
    result = " ".join(text.lower().split())
    result = re.sub(r"(?<=[a-z])-(?=[a-z])", " ", result)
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
    hours, minutes, unit = match.group("hours", "minutes", "unit")
    if hours is None and unit is None:
        return None
    # A number without a unit means minutes only after hours, as in "1h30".
    if minutes is not None and unit is None:
        if not (minutes.isdecimal() and int(minutes) < 60):
            return None
    return _amount(hours) * 60 + _amount(minutes)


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
