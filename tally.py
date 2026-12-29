"""Add up the numbers given on the command line."""

import sys


def total(numbers: list[str]) -> int:
    """Return the sum of whole numbers written as text."""
    return sum(int(number) for number in numbers)


def average(numbers: list[str]) -> float:
    """Return the average of whole numbers written as text."""
    if not numbers:
        raise ValueError("cannot average an empty list")
    return total(numbers) / len(numbers)


if __name__ == "__main__":
    print(total(sys.argv[1:]))
