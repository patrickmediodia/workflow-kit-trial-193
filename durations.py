"""Read durations that people type."""

import fractions
import re
from collections.abc import Callable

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

# Common misspellings, corrected before number words are read.
_TYPOS = (
    (r"\bfourty\b", "forty"),
    (r"\bninty\b", "ninety"),
    (r"\b(?:mintues?|minuts?|minuets?)\b", "minutes"),
)

_HOUR = r"(?:hours?|hrs?|hs|h)"
_MINUTE = r"(?:minutes?|mins?|mns?|m|'|′|’)"
_SECOND = r"(?:seconds?|secs?|s)"
_PART = r"(?:1/[234]|[23]/[34])"
# A comma before one or two digits marks decimals. Thousands separators are
# removed by the first phrase.
_AMOUNT = r"(?:(?:\d+ )?\d+/[1-9]\d*|\d+,\d{1,2}(?!\d)|\d*\.\d+|\d+)"
# Where a duration may end: the text ends, or a count or another term follows.
_END = r"(?=$| ?[+&]|,| (?:x|and|plus|minus|less|short of)\b)"


def _hundreds(match: re.Match[str]) -> str:
    """Return "a hundred and twenty" and the like as one number."""
    hundreds = 1 if match[1] == "a" else int(match[1])
    return str(hundreds * 100 + int(match[2] or 0))


def _part_of_hour(match: re.Match[str]) -> str:
    """Return a fraction of an hour as minutes."""
    return f"{fractions.Fraction(match[1]) * 60} minutes"


# Applied in order: later phrases rely on the rewrites made by earlier ones.
_PHRASES: tuple[tuple[str, str | Callable[[re.Match[str]], str]], ...] = (
    # "1,440" has a thousands separator, as three digits follow the comma.
    (r"(?<![\d.,])([1-9]\d{0,2}),(\d{3})(?![\d,])", r"\1\2"),
    # Words and marks around a duration that do not change it.
    (r"^\((.*)\)$", r"\1"),
    (r"(?<=[a-z])\(s\)", "s"),
    (r"(?<=hour)['’]s\b|(?:(?<=hours)|(?<=utes))['’]", ""),
    (
        r"^(?:(?:about|around|approximately|approx\.?|roughly|circa|ca\.?"
        r"|exactly|just|for|took|takes|spent|lasted) |[~≈] ?|\+ ?)+",
        "",
    ),
    (r"(?<=\d) ?ish\b", ""),
    (
        r"(?: (?:or so|long|exactly|ish|worth|in total|total|altogether))*"
        r"[.!]*$",
        "",
    ),
    (r"\b(a|an|1) (?:full|whole|solid) (?=hour|minute)", r"\1 "),
    (r" (?:&|n|'n') (?=a |1/)", " and "),
    (r"\ba dozen\b", "12"),
    # "2 half hours" is two lots of half an hour.
    (r"(?<!and )\b(\d+) (half|quarter) (hour|hr)s\b", r"\1 x 1 \2 \3"),
    (r"^twice (.+)$", r"2 x \1"),
    # A count at the end stays at the end, so that it repeats only its own term.
    (r" twice$", " x 2"),
    (r",? (\d+) ?(?:times|x|×)$", r" x \1"),
    (r"^(\d+) (\d+ (?:min|minute|hour|hr)) (?:sessions|blocks)$", r"\1 x \2"),
    (rf"(min(?:ute)?s?) each{_END}", r"\1"),
    (rf"(\d ?(?:min|minute|hour)) (?:sessions|blocks){_END}", r"\1"),
    # Fractions in words.
    (r"\b3 quarters?\b", "3/4"),
    (r"\b2 thirds\b", "2/3"),
    (r"(?<!\d )\b(?:(?:a|1) )?half\b", "1/2"),
    (r"(?<!\d )\b(?:(?:a|1) )?quarter\b", "1/4"),
    (r"(?<!\d )\b(?:(?:a|1) )?third\b", "1/3"),
    (r"\b(?:a )?couple (?:of )?(?=(?:hour|hr|minute|min)s?\b)", "2 "),
    # The digits after "hundred" are not the top of a fraction, as in "1/2".
    (r"\b(a|[1-9]) hundred\b(?:(?: and)? ([1-9]\d?)\b(?!/))?", _hundreds),
    # "2 and 1/2 hours" is the mixed number "2 1/2 hours".
    (rf"\b(\d+) and ({_PART}) ({_HOUR}|{_MINUTE})\b", r"\1 \2 \3"),
    (rf"(?<![\d/])({_PART}) (?:of )?an? (?:hour|hr)\b", _part_of_hour),
    (rf"(?<=and )({_PART}) (?:hour|hr)\b", _part_of_hour),
    (r"\ban? (?=(?:hour|hr|minute|min)\b)", "1 "),
    (r"^(?=(?:hour|hr)(?: |$))", "1 "),
    # "2 hours and a half" is "2 1/2 hours".
    (rf"\b(\d+) ?({_HOUR})\.? and ({_PART}){_END}", r"\1 \3 \2"),
    # Hours and the minutes after them are one duration: drop what joins them.
    (
        # A clock time such as "1:30 hours" already has its minutes.
        rf"(?<![\d:])(\d+ ?{_HOUR}\.?)(?:, ?(?:and )?| and | ?& ?)"
        rf"(?={_AMOUNT} ?{_MINUTE}(?![a-z]))",
        r"\1 ",
    ),
)

_DURATION = re.compile(
    rf"(?:(?P<hours>{_AMOUNT}) ?{_HOUR}\.?)?"
    r" ?(?:(?:, ?and|,|and|&|\+|plus) ?)?"
    rf"(?:(?P<minutes>{_AMOUNT})(?P<unit> ?{_MINUTE}\.?)?)?"
    rf"(?: ?(?:(?:,|and) ?)?(?<!\d)(?P<seconds>\d+) ?{_SECOND}\.?)?"
)
_CLOCK = re.compile(rf"(\d+):([0-5]\d)(?::00)?(?: ?{_HOUR}\.?)?")

_TIMES = r"(?:x|×|\*|times(?: of)?|(?:lots|sets|blocks|sessions|rounds) of)"
# A repeated duration cannot contain "+" or "and": "2 x 1h + 30m" is a sum.
_OPERAND = r"(?P<operand>(?:(?!\+|\bplus\b|\band\b).)+?)"
_COUNT_FIRST = re.compile(rf"(?P<count>\d+) ?{_TIMES} ?{_OPERAND}")
_COUNT_LAST = re.compile(rf"{_OPERAND} ?(?:x|×|\*|times) ?(?P<count>\d+)")
_PLUS = re.compile(r" ?(?:\+|,? ?\band\b|\bplus\b|&) ?")
# What follows one of these is added, even after a subtraction.
_EXPLICIT_PLUS = re.compile(r" ?(?:\+|\bplus\b) ?")


def _normalize(text: str) -> str:
    """Return the text in lower case with words written as digits."""
    result = text.lower()
    for mark, fraction in (("½", " 1/2"), ("¼", " 1/4"), ("¾", " 3/4")):
        result = result.replace(mark, fraction)
    result = " ".join(result.split())
    result = re.sub(r"(?<=[a-z])-(?=[a-z])|(?<=\d)-(?=[a-z])", " ", result)
    for pattern, correction in _TYPOS:
        result = re.sub(pattern, correction, result)
    result = _WORD.sub(lambda match: str(_WORDS[match[1]]), result)
    for pattern, replacement in _PHRASES:
        result = re.sub(pattern, replacement, result)
    return result.strip()


def _amount(text: str | None) -> fractions.Fraction:
    """Return the value of a matched amount, or zero if there is none."""
    parts = (text or "0").replace(",", ".").split()
    return sum(map(fractions.Fraction, parts), fractions.Fraction())


def _read(text: str) -> fractions.Fraction | None:
    """Return the minutes in normalized text, or None without a duration."""
    if clock := _CLOCK.fullmatch(text):
        return fractions.Fraction(int(clock[1]) * 60 + int(clock[2]))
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
        if hours is None or not (minutes.isdecimal() and int(minutes) < 60):
            return None
    total = _amount(hours) * 60 + _amount(minutes)
    return total + _amount(seconds) / 60


def _read_product(text: str) -> fractions.Fraction | None:
    """Return the minutes in one duration, which may be repeated."""
    match = _COUNT_FIRST.fullmatch(text) or _COUNT_LAST.fullmatch(text)
    if match is None:
        return _read(text)
    each = _read(match["operand"])
    return None if each is None else int(match["count"]) * each


def _read_sum(text: str) -> fractions.Fraction | None:
    """Return the minutes in durations that are added together."""
    whole = _read_product(text)
    if whole is not None:
        return whole
    terms = [_read_product(term) for term in _PLUS.split(text)]
    values = [term for term in terms if term is not None]
    if len(values) < 2 or len(values) != len(terms):
        return None
    return sum(values, fractions.Fraction())


def _read_difference(text: str) -> fractions.Fraction | None:
    """Return the minutes in a sum, which may have one subtraction."""
    added: list[str] = []
    if match := re.fullmatch(r"(.+) (?:less than|short of) (.+)", text):
        taken, start = match[1], match[2]
        # "a + b less than c" may take away b alone or both a and b.
        if _EXPLICIT_PLUS.search(taken):
            return None
    elif match := re.fullmatch(r"(.+) (?:minus|less) (.+)", text):
        start = match[1]
        taken, *added = _EXPLICIT_PLUS.split(match[2])
    else:
        return _read_sum(text)
    minuend, subtrahend = _read_sum(start), _read_sum(taken)
    if minuend is None or subtrahend is None or subtrahend > minuend:
        return None
    total = minuend - subtrahend
    for term in added:
        value = _read_sum(term)
        if value is None:
            return None
        total += value
    return total


def parse_minutes(text: str) -> int:
    """Return the minutes in a duration that a person typed.

    Args:
        text: Hours, minutes or both, such as "2h 15m", "1:30", "1.5 hours"
            or "half an hour", which may be repeated, added or subtracted, as
            in "3 x 20 min" or "an hour less 5 minutes".

    Returns:
        The duration in whole minutes.

    Raises:
        ValueError: The text is not a duration in whole minutes.
    """
    total = _read_difference(_normalize(text))
    if total is None or total.denominator != 1:
        raise ValueError(f"not a duration in whole minutes: {text!r}")
    return total.numerator
