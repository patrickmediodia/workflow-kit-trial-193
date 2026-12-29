import unittest

import dates


class IsoTest(unittest.TestCase):
    def test_writes_a_date(self) -> None:
        self.assertEqual(dates.iso(2026, 12, 1), "2026-12-01")

    def test_rejects_a_date_that_does_not_exist(self) -> None:
        with self.assertRaises(ValueError):
            dates.iso(2026, 2, 30)


if __name__ == "__main__":
    unittest.main()
