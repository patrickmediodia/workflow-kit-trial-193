"""Format the parts of a shop receipt."""


def header(shop: str) -> str:
    """Return the heading of a receipt.

    Args:
        shop: The shop's name. Surrounding white space is ignored.

    Returns:
        The heading line.

    Raises:
        ValueError: The name is empty or only white space.
    """
    name = shop.strip()
    if not name:
        raise ValueError("shop name is empty")
    return f"Till receipt for {name}"
