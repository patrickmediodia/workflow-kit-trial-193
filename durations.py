"""Read a duration that a person typed."""

import fractions
import re

# Word forms, rewritten in order into the numeric forms that the patterns read.
_WORD_FORMS = (
    (r"\b(\d+) and a half (?=h)", r"\1.5 "),
    (r"\b(?:a )?half (?:an? )?hour\b", "30m"),
    (r"\ban? hour and a half\b", "1.5h"),
    (r"\ban? (?=hour\b|minute\b)", "1 "),
)

_CLOCK = re.compile(r"(?P<hours>\d+):(?P<minutes>[0-5]\d)", re.ASCII)

# The time part of an ISO 8601 duration, such as "pt1h20m", without seconds.
_ISO = re.compile(
    r"pt(?:(?P<hours>\d+(?:[.,]\d+)?)h)?(?:(?P<minutes>\d+)m)?", re.ASCII
)

_HOURS = r"(?P<hours>\d+(?:[.,]\d+)?)\s*(?:hours?|hrs?|h)\.?"
_MINUTE_UNIT = r"(?:minutes?|mins?|m)\.?"
_SEPARATOR = r"\s*(?:,\s*)?(?:(?:and|&|\+)\s*)?"
# Minutes need a unit, except below 60 after hours, as in "1h30".
_UNITS = re.compile(
    rf"(?:{_HOURS}(?:{_SEPARATOR}(?=\d))?)?"
    rf"(?:(?P<minutes>\d+)\s*{_MINUTE_UNIT}|(?(hours)(?P<bare>[0-5]?\d)))?",
    re.ASCII,
)

# A span between two times on a 24-hour clock.
_TIME_OF_DAY = r"([01]?\d|2[0-3]):([0-5]\d)"
_RANGE = re.compile(
    rf"from\s+{_TIME_OF_DAY}\s+to\s+{_TIME_OF_DAY}", re.ASCII
)


def parse_minutes(text: str) -> int:
    """Return the minutes in a duration that a person typed.

    Args:
        text: Hours, minutes or both, such as "2h 15m", "1.5 hours", "1:30"
            or "half an hour", an ISO 8601 duration in hours and minutes,
            such as "PT1H20M", or a range within one day on a 24-hour clock,
            such as "from 9:30 to 11:00". Case and surrounding spaces do not
            matter.

    Returns:
        The duration in minutes, rounded to a whole number.

    Raises:
        ValueError: The text is not a duration, or its range ends before it
            starts.
    """
    normalized = text.strip().lower()
    span = _RANGE.fullmatch(normalized)
    if span:
        start_hour, start_minute, end_hour, end_minute = map(int, span.groups())
        length = (end_hour - start_hour) * 60 + end_minute - start_minute
        if length < 0:
            raise ValueError(f"range ends before it starts: {text!r}")
        return length
    for pattern, replacement in _WORD_FORMS:
        normalized = re.sub(pattern, replacement, normalized)
    match = (
        _CLOCK.fullmatch(normalized)
        or _ISO.fullmatch(normalized)
        or _UNITS.fullmatch(normalized)
    )
    if match is None or not any(match.groupdict().values()):
        raise ValueError(f"not a duration: {text!r}")
    parts = match.groupdict()
    hours = fractions.Fraction((parts["hours"] or "0").replace(",", "."))
    minutes = int(parts["minutes"] or parts.get("bare") or 0)
    return round(hours * 60) + minutes
