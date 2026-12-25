"""Add up the numbers given on the command line."""

import sys


def total(numbers: list[str]) -> int:
    """Return the sum of whole numbers written as text."""
    return sum(int(number) for number in numbers)


if __name__ == "__main__":
    print(total(sys.argv[1:]))
