"""Convert page titles to lowercase address slugs."""

import re


def from_title(title: str) -> str:
    """Return a slug.

    Raises:
        ValueError: The title contains no ASCII letters or digits.
    """
    slug = re.sub(r"[^A-Za-z0-9]+", "-", title).strip("-").lower()
    if not slug:
        raise ValueError("Title must contain an ASCII letter or digit.")
    return slug
