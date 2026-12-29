import unittest

import tally


class TotalTest(unittest.TestCase):
    def test_adds_numbers(self) -> None:
        self.assertEqual(tally.total(["2", "3"]), 5)


class AverageTest(unittest.TestCase):
    def test_averages_numbers(self) -> None:
        self.assertEqual(tally.average(["2", "3"]), 2.5)

    def test_rejects_empty_list(self) -> None:
        with self.assertRaises(ValueError):
            tally.average([])
