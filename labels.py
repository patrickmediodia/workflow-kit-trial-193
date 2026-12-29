"""Tidy the names of activities."""


def clean(text: str) -> str:
    """Return the name of an activity without extra white space.

    Args:
        text: The name as written.

    Returns:
        The words of the name joined by single spaces.
    """
    return " ".join(text.split())
