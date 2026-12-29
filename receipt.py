"""Format the parts of a shop receipt."""


def header(shop: str, day: str | None = None) -> str:
    """Return the heading of a receipt.

    Args:
        shop: The shop's name. Surrounding white space is ignored.
        day: The day to show after the name, or None to show no day.
            Surrounding white space is ignored.

    Returns:
        The heading line.

    Raises:
        ValueError: The name or the day is empty or only white space.
    """
    name = shop.strip()
    if not name:
        raise ValueError("shop name is empty")
    heading = f"Till receipt for {name}"
    if day is None:
        return heading
    shown_day = day.strip()
    if not shown_day:
        raise ValueError("day is empty")
    return f"{heading} ({shown_day})"
