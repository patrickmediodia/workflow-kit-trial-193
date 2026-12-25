import unittest

import tally


class TotalTest(unittest.TestCase):
    def test_adds_numbers(self) -> None:
        self.assertEqual(tally.total(["2", "3"]), 5)
