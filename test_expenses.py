import decimal
import unittest

import expenses


class ReadTest(unittest.TestCase):
    def test_reads_one_record(self) -> None:
        records = expenses.read("2026-12-01,food,12.50")

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0].date, "2026-12-01")
        self.assertEqual(records[0].category, "food")
        self.assertIsInstance(records[0].amount, decimal.Decimal)
        self.assertEqual(str(records[0].amount), "12.50")

    def test_ignores_empty_lines(self) -> None:
        records = expenses.read(
            "\n2026-12-01,food,12.50\n\r\n\n2026-12-02,travel,3\n\n"
        )

        self.assertEqual(
            [record.category for record in records], ["food", "travel"]
        )

    def test_rejects_wrong_field_count_with_line_number(self) -> None:
        for line in ("2026-12-01,food", "2026-12-01,food,1,250.00"):
            with self.subTest(line=line):
                with self.assertRaisesRegex(ValueError, r"^line 3:"):
                    expenses.read(f"2026-12-01,food,12.50\n\n{line}")

    def test_rejects_invalid_amount_with_line_number(self) -> None:
        for amount in ("nan", "sNaN", "Infinity", "-Inf", "abc", ""):
            with self.subTest(amount=amount):
                with self.assertRaisesRegex(ValueError, r"^line 3:"):
                    expenses.read(
                        f"2026-12-01,food,12.50\n\n2026-12-02,food,{amount}"
                    )
