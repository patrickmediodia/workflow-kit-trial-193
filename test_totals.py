import decimal
import unittest

import expenses
import totals


def _expense(category: str, amount: str) -> expenses.Expense:
    return expenses.Expense("2026-12-01", category, decimal.Decimal(amount))


class ByCategoryTest(unittest.TestCase):
    def test_totals_each_category(self) -> None:
        records = [
            _expense("food", "12.50"),
            _expense("travel", "3.00"),
            _expense("food", "7.25"),
        ]

        self.assertEqual(
            totals.by_category(records),
            {
                "food": decimal.Decimal("19.75"),
                "travel": decimal.Decimal("3.00"),
            },
        )

    def test_has_no_binary_rounding_error(self) -> None:
        records = [_expense("food", "0.10"), _expense("food", "0.20")]

        self.assertEqual(
            totals.by_category(records), {"food": decimal.Decimal("0.30")}
        )

    def test_groups_exact_category_names_in_a_plain_dict(self) -> None:
        records = [
            _expense("food", "1.00"),
            _expense("Food", "2.00"),
            _expense(" food", "3.00"),
        ]

        result = totals.by_category(records)

        self.assertIs(type(result), dict)
        self.assertEqual(
            result,
            {
                "food": decimal.Decimal("1.00"),
                "Food": decimal.Decimal("2.00"),
                " food": decimal.Decimal("3.00"),
            },
        )

    def test_no_records_give_no_totals(self) -> None:
        self.assertEqual(totals.by_category([]), {})

    def test_totals_records_read_from_text(self) -> None:
        records = expenses.read(
            "2026-12-01,food,12.50\n"
            "2026-12-02,travel,3.00\n"
            "2026-12-03,food,7.25\n"
        )

        self.assertEqual(
            totals.by_category(records),
            {
                "food": decimal.Decimal("19.75"),
                "travel": decimal.Decimal("3.00"),
            },
        )
