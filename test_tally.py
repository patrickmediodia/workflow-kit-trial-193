import unittest

import tally


class TotalTest(unittest.TestCase):
    def test_adds_numbers(self) -> None:
        self.assertEqual(tally.total(["2", "3"]), 5)

    def test_reads_numbers_with_a_comma(self) -> None:
        cases = (("1,500", 1500), ("2,250", 2250), ("1,234,567", 1234567))
        for text, value in cases:
            with self.subTest(text=text):
                self.assertEqual(tally.total([text]), value)

    def test_keeps_large_numbers_exact(self) -> None:
        self.assertEqual(tally.total(["9007199254740993"]), 9007199254740993)

    def test_rejects_what_is_not_a_whole_number(self) -> None:
        bad_commas = ("2,5", "1,50,0", ",500", "1,500,", "1000,000")
        leading_zeros = ("0,500", "00,001")
        for text in (*bad_commas, *leading_zeros, "2.5"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                tally.total([text])


class AverageTest(unittest.TestCase):
    def test_averages_numbers(self) -> None:
        self.assertEqual(tally.average(["2", "3"]), 2.5)

    def test_averages_numbers_with_a_comma(self) -> None:
        self.assertEqual(tally.average(["1,500", "2,250"]), 1875)

    def test_rejects_empty_list(self) -> None:
        with self.assertRaises(ValueError):
            tally.average([])
