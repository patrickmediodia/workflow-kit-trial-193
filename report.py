"""Summarize the size of a piece of text."""

import words


def summary(text: str) -> str:
    """Return the word and line counts of a text.

    Args:
        text: The text to count, with line breaks as str.splitlines reads them.

    Returns:
        The counts in the form "3 words, 2 lines".
    """
    return f"{words.count_words(text)} words, {len(text.splitlines())} lines"
