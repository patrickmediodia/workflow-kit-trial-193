import unittest

import tally


class TotalTest(unittest.TestCase):
    def test_adds_numbers(self) -> None:
        self.assertEqual(tally.total(["2", "3"]), 5)

    def test_reads_numbers_with_a_comma(self) -> None:
        for text, value in (("1,500", 1500), ("2,250", 2.25)):
            with self.subTest(text=text):
                self.assertEqual(tally.total([text]), value)


class AverageTest(unittest.TestCase):
    def test_averages_numbers(self) -> None:
        self.assertEqual(tally.average(["2", "3"]), 2.5)

    def test_rejects_empty_list(self) -> None:
        with self.assertRaises(ValueError):
            tally.average([])
