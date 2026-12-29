"""Choose unused page addresses."""

from collections.abc import Collection


def address(slug: str, taken: Collection[str]) -> str:
    """Return the slug or its first free numbered variant."""
    candidate = slug
    suffix = 2
    while candidate in taken:
        candidate = f"{slug}-{suffix}"
        suffix += 1
    return candidate
