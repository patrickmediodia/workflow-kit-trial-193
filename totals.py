"""Add up expense records."""

import decimal
from collections.abc import Iterable

import expenses


def by_category(
    records: Iterable[expenses.Expense],
) -> dict[str, decimal.Decimal]:
    """Total the amounts of the records in each category.

    Categories are grouped exactly as written.

    Args:
        records: The expense records.

    Returns:
        The total amount for each category that has a record, in no promised
        order.
    """
    totals: dict[str, decimal.Decimal] = {}
    for record in records:
        total = totals.get(record.category, decimal.Decimal())
        totals[record.category] = total + record.amount
    return totals
