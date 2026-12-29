"""Add up the numbers given on the command line."""

import re
import sys

_GROUPED_BY_THOUSANDS = re.compile(r"\s*[+-]?[1-9]\d{0,2}(,\d{3})+\s*")


def _whole_number(text: str) -> int:
    """Return a whole number, where a comma may separate thousands."""
    if "," in text and not _GROUPED_BY_THOUSANDS.fullmatch(text):
        raise ValueError(f"misplaced comma in {text!r}")
    return int(text.replace(",", ""))


def total(numbers: list[str]) -> int:
    """Return the sum of whole numbers written as text."""
    return sum(_whole_number(number) for number in numbers)


def average(numbers: list[str]) -> float:
    """Return the average of whole numbers written as text."""
    if not numbers:
        raise ValueError("cannot average an empty list")
    return total(numbers) / len(numbers)


if __name__ == "__main__":
    print(total(sys.argv[1:]))
