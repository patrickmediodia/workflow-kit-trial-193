"""Count the lines in a piece of text."""


def count_lines(text: str) -> int:
    """Return the number of lines in text.

    A line break at the end of the text closes the last line and does not start
    another one.

    Args:
        text: The text to count, with line breaks as str.splitlines reads them.

    Returns:
        The number of lines, which is 0 for empty text.
    """
    return len(text.splitlines())
