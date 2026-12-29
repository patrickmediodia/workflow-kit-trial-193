"""Add up the numbers given on the command line."""

import locale
import sys


def total(numbers: list[str]) -> float:
    """Return the sum of numbers written as text."""
    return sum(locale.atof(number) for number in numbers)


if __name__ == "__main__":
    print(total(sys.argv[1:]))
