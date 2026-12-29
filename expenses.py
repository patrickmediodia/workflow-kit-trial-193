"""Turn pasted text into expense records."""

import dataclasses
import decimal


@dataclasses.dataclass(frozen=True)
class Expense:
    """One expense, as written on one line of the text."""

    date: str
    category: str
    amount: decimal.Decimal


def read(text: str) -> list[Expense]:
    """Read expense records from lines of `date,category,amount`.

    Empty lines are ignored.

    Args:
        text: The pasted text.

    Returns:
        One record for each non-empty line, in the order of the text.

    Raises:
        ValueError: A line does not have exactly three fields, or its amount
            is not a finite number. The message names the line number, counted
            from 1 and including empty lines.
    """
    records: list[Expense] = []
    for number, line in enumerate(text.splitlines(), start=1):
        if not line:
            continue
        fields = line.split(",")
        if len(fields) != 3:
            raise ValueError(
                f"line {number}: expected 3 fields, got {len(fields)}"
            )
        date, category, amount = fields
        try:
            value = decimal.Decimal(amount)
        except decimal.InvalidOperation as error:
            raise ValueError(
                f"line {number}: amount {amount!r} is not a number"
            ) from error
        if not value.is_finite():
            raise ValueError(f"line {number}: amount {amount!r} is not finite")
        records.append(Expense(date, category, value))
    return records
