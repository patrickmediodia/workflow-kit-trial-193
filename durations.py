"""Read a duration that a person typed."""

import fractions
import re

# Word forms, rewritten in order into the numeric forms that the patterns read.
_WORD_FORMS = (
    (r"\b(?:a )?half (?:an? )?hour\b", "30m"),
    (r"\ban? hour and a half\b", "1.5h"),
    (r"\b(\d+) and a half (?=h)", r"\1.5 "),
    (r"\ban? (?=hour\b|minute\b)", "1 "),
)

_CLOCK = re.compile(r"(?P<hours>\d+):(?P<minutes>[0-5]\d)", re.ASCII)

_HOURS = r"(?P<hours>\d+(?:[.,]\d+)?)\s*(?:hours?|hrs?|h)\.?"
_MINUTE_UNIT = r"(?:minutes?|mins?|m)\.?"
_SEPARATOR = r"\s*(?:,\s*)?(?:(?:and|&|\+)\s*)?"
# Minutes need a unit, except below 60 after hours, as in "1h30".
_UNITS = re.compile(
    rf"(?:{_HOURS}(?:{_SEPARATOR}(?=\d))?)?"
    rf"(?:(?P<minutes>\d+)\s*{_MINUTE_UNIT}|(?(hours)(?P<bare>[0-5]?\d)))?",
    re.ASCII,
)


def parse_minutes(text: str) -> int:
    """Return the minutes in a duration that a person typed.

    Args:
        text: Hours, minutes or both, such as "2h 15m", "1.5 hours", "1:30"
            or "half an hour". Case and surrounding spaces do not matter.

    Returns:
        The duration in minutes, rounded to a whole number.

    Raises:
        ValueError: The text is not a duration.
    """
    normalized = text.strip().lower()
    for pattern, replacement in _WORD_FORMS:
        normalized = re.sub(pattern, replacement, normalized)
    match = _CLOCK.fullmatch(normalized) or _UNITS.fullmatch(normalized)
    if match is None or not any(match.groupdict().values()):
        raise ValueError(f"not a duration: {text!r}")
    parts = match.groupdict()
    hours = fractions.Fraction((parts["hours"] or "0").replace(",", "."))
    minutes = int(parts["minutes"] or parts.get("bare") or 0)
    return round(hours * 60) + minutes
