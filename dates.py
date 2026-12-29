"""Write dates in forms that people and programs can read."""

import datetime


def iso(year: int, month: int, day: int) -> str:
    """Return a date in ISO form. Raise ValueError if it does not exist."""
    try:
        return datetime.date(year, month, day).isoformat()
    except OverflowError as error:
        raise ValueError("the date is out of range") from error
