"""Lay out category totals as a text table."""

import decimal
from collections.abc import Mapping


def render(totals: Mapping[str, decimal.Decimal]) -> str:
    """Show the total of each category on its own line, sorted by name.

    Names are aligned on the left and amounts on the right. Amounts are
    written in full, without rounding or an exponent. Alignment counts
    characters, so it assumes that each one is one column wide.

    Args:
        totals: The total amount for each category.

    Returns:
        The lines of the table, with no line break after the last one, or an
        empty string if there are no totals.
    """
    rows = [(name, format(totals[name], "f")) for name in sorted(totals)]
    name_width = max((len(name) for name, _ in rows), default=0)
    amount_width = max((len(amount) for _, amount in rows), default=0)
    return "\n".join(
        f"{name.ljust(name_width)}  {amount.rjust(amount_width)}"
        for name, amount in rows
    )
