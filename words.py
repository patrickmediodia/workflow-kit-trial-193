"""Count the words in a text."""


def count_words(text: str) -> int:
    """Return the number of words in a text.

    Args:
        text: The text to count. Any run of white space separates words.

    Returns:
        The number of words.
    """
    return len(text.split())
