"""Write dates in forms that people and programs can read."""

import datetime


def iso(year: int, month: int, day: int) -> str:
    """Return a date in ISO form. Raise ValueError if it does not exist."""
    return datetime.date(year, month, day).isoformat()
