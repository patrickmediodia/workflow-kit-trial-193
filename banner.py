"""Draw a title in a box."""


def banner(title: str) -> str:
    """Return the title framed by a border, as three lines.

    Args:
        title: The text to frame, as a single line.

    Returns:
        The border, the title line and the border, joined by newlines, with no
        final newline.
    """
    border = f"+{'-' * (len(title) + 2)}+"
    return "\n".join((border, f"| {title} |", border))
