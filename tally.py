"""Add up the numbers given on the command line."""

import sys


def total(numbers: list[str]) -> float:
    """Return the sum of numbers written as text."""
    return sum(_number(number) for number in numbers)


def _number(text: str) -> float:
    """Return one number. Three digits after a comma mean thousands."""
    _, comma, after = text.partition(",")
    return float(text.replace(",", "" if comma and len(after) == 3 else "."))


if __name__ == "__main__":
    print(total(sys.argv[1:]))
