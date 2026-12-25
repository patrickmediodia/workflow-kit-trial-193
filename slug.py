"""Turn titles into slugs."""


def slug(text: str) -> str:
    """Return a title as a slug.

    Args:
        text: The title.

    Returns:
        The words of the title in lowercase, joined by single hyphens.
        Words are separated by whitespace, and punctuation is kept.
    """
    return "-".join(text.lower().split())
