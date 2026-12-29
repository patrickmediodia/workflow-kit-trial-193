import unittest

import dates


class IsoTest(unittest.TestCase):
    def test_writes_a_date(self) -> None:
        self.assertEqual(dates.iso(2026, 12, 1), "2026-12-01")

    def test_rejects_a_date_that_does_not_exist(self) -> None:
        with self.assertRaises(ValueError):
            dates.iso(2026, 2, 30)

    def test_rejects_a_number_too_large_for_a_date(self) -> None:
        with self.assertRaises(ValueError):
            dates.iso(2026, 1, 2**31)


class WordsTest(unittest.TestCase):
    def test_writes_dates_with_english_month_names(self) -> None:
        for month, name in enumerate(
            (
                "January",
                "February",
                "March",
                "April",
                "May",
                "June",
                "July",
                "August",
                "September",
                "October",
                "November",
                "December",
            ),
            start=1,
        ):
            text = f"2026-{month:02d}-01"
            with self.subTest(text=text):
                self.assertEqual(dates.words(text), f"1 {name} 2026")

    def test_writes_a_leap_day(self) -> None:
        self.assertEqual(dates.words("2024-02-29"), "29 February 2024")

    def test_rejects_invalid_date_text(self) -> None:
        for text in (
            "",
            "01/12/2026",
            "2026-12-1",
            "20261201",
            "2026-W49-2",
            "2026-02-29",
            "2026-13-01",
            "2026-12-01\n",
        ):
            with self.subTest(text=text), self.assertRaises(ValueError):
                dates.words(text)


class FullTest(unittest.TestCase):
    def test_writes_each_day_of_the_week(self) -> None:
        for day, name in enumerate(
            (
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday",
                "Saturday",
                "Sunday",
                "Monday",
            ),
            start=1,
        ):
            text = f"2026-12-{day:02d}"
            with self.subTest(text=text):
                self.assertEqual(
                    dates.full(text), f"{name} {day} December 2026"
                )

    def test_writes_a_leap_day(self) -> None:
        self.assertEqual(
            dates.full("2024-02-29"), "Thursday 29 February 2024"
        )

    def test_rejects_invalid_date_text(self) -> None:
        for text in ("", "2026-02-29", "20261201"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                dates.full(text)


if __name__ == "__main__":
    unittest.main()
