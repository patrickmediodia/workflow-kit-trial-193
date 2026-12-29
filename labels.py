"""Tidy the names of activities."""


def clean(text: str) -> str:
    """Return the name of an activity without extra white space."""
    return " ".join(text.split())
