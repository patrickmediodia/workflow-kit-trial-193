"""Write dates in forms that people and programs can read."""

import datetime


_MONTH_NAMES = (
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
)


def iso(year: int, month: int, day: int) -> str:
    """Return a date in ISO form. Raise ValueError if it does not exist."""
    try:
        return datetime.date(year, month, day).isoformat()
    except OverflowError as error:
        raise ValueError("the date is out of range") from error


def words(text: str) -> str:
    """Write a YYYY-MM-DD date with an English month name."""
    date = datetime.date.fromisoformat(text)
    if date.isoformat() != text:
        raise ValueError("expected a date in YYYY-MM-DD form")

    return f"{date.day} {_MONTH_NAMES[date.month - 1]} {date.year}"
