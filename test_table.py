import decimal
import unittest

import expenses
import table
import totals


class RenderTest(unittest.TestCase):
    def test_aligns_amounts_and_sorts_by_category(self) -> None:
        result = table.render(
            {
                "travel": decimal.Decimal("3.00"),
                "food": decimal.Decimal("19.75"),
            }
        )

        self.assertEqual(result, "food    19.75\ntravel   3.00")

    def test_writes_amounts_in_full(self) -> None:
        result = table.render(
            {
                "a": decimal.Decimal("1E+3"),
                "b": decimal.Decimal("0.125"),
                "c": decimal.Decimal("-5"),
            }
        )

        self.assertEqual(result, "a   1000\nb  0.125\nc     -5")

    def test_sorts_capital_letters_before_small_ones(self) -> None:
        result = table.render(
            {"food": decimal.Decimal("1"), "Travel": decimal.Decimal("2")}
        )

        self.assertEqual(result, "Travel  2\nfood    1")

    def test_never_cuts_a_long_category_name(self) -> None:
        name = "home repairs and garden supplies in 2026"

        result = table.render(
            {
                "food": decimal.Decimal("19.75"),
                name: decimal.Decimal("1.00"),
                "travel": decimal.Decimal("3.00"),
            }
        )

        self.assertEqual(
            result,
            "food" + " " * 38 + "19.75\n"
            + name + "   1.00\n"
            + "travel" + " " * 37 + "3.00",
        )

    def test_no_totals_give_an_empty_string(self) -> None:
        self.assertEqual(table.render({}), "")

    def test_renders_totals_of_records_read_from_text(self) -> None:
        records = expenses.read(
            "2026-12-01,travel,3.00\n"
            "2026-12-02,food,12.50\n"
            "2026-12-03,food,7.25\n"
        )

        result = table.render(totals.by_category(records))

        self.assertEqual(result, "food    19.75\ntravel   3.00")
