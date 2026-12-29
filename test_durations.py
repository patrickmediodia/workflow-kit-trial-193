import unittest

import durations


class ParseMinutesTest(unittest.TestCase):
    def assert_minutes(self, cases: dict[str, int]) -> None:
        for text, minutes in cases.items():
            with self.subTest(text=text):
                self.assertEqual(durations.parse_minutes(text), minutes)

    def test_reads_hours_and_minutes(self) -> None:
        self.assert_minutes({"2h 15m": 135, "45m": 45, "3h": 180, "0m": 0})

    def test_reads_unit_spellings_case_and_spacing(self) -> None:
        self.assert_minutes(
            {
                "  2H15M ": 135,
                "1 hour 1 minute": 61,
                "2 hours 30 minutes": 150,
                "1hr 5min": 65,
                "2 hrs. 15 mins.": 135,
                "90 min": 90,
            }
        )

    def test_reads_separators(self) -> None:
        self.assert_minutes(
            {
                "1h, 30m": 90,
                "1 hour and 30 minutes": 90,
                "1 hour, and 30 minutes": 90,
                "1h & 30m": 90,
                "1h+30m": 90,
            }
        )

    def test_reads_decimal_hours(self) -> None:
        self.assert_minutes(
            {"1.5h": 90, "1,5 hours": 90, "0.25 h": 15, "1.33h": 80}
        )

    def test_reads_short_forms(self) -> None:
        self.assert_minutes({"1:30": 90, "0:45": 45, "1h30": 90, "1h 5": 65})

    def test_reads_word_forms(self) -> None:
        self.assert_minutes(
            {
                "an hour": 60,
                "a minute": 1,
                "Half an hour": 30,
                "half hour": 30,
                "a half hour": 30,
                "an hour and a half": 90,
                "2 and a half hours": 150,
                "1 and a half hour": 90,
                "an hour and 15 minutes": 75,
            }
        )

    def test_reads_iso_8601_durations(self) -> None:
        self.assert_minutes(
            {
                "PT1H20M": 80,
                " pt2h ": 120,
                "PT45M": 45,
                "PT90M": 90,
                "PT1.5H": 90,
                "PT0,25H": 15,
            }
        )

    def test_rejects_malformed_iso_8601_durations(self) -> None:
        for text in ("PT", "P1H", "PT20", "PT1H20", "PT20M1H", "PT 1H"):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    durations.parse_minutes(text)

    def test_reads_clock_ranges(self) -> None:
        self.assert_minutes(
            {
                "from 9:30 to 11:00": 90,
                " From 09:05 To 09:50 ": 45,
                "from 0:00 to 23:59": 1439,
                "from 9:00 to 9:00": 0,
            }
        )

    def test_rejects_unclear_clock_ranges(self) -> None:
        for text in (
            "from 11:00 to 9:30",
            "from 23:00 to 24:00",
            "from 9:60 to 11:00",
            "from 9 to 11",
            "from 9:30",
            "from 9:30 to 11:00 to 12:00",
        ):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    durations.parse_minutes(text)

    def test_rejects_text_without_a_duration(self) -> None:
        for text in (
            "",
            "   ",
            "soon",
            "h",
            "45",
            "an",
            "2h soon",
            "about lunch 2h",
            "1h 75",
            "1:75",
            "1h,",
            "1h and",
            "15m 2h",
            "1.5m",
            "-5m",
        ):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    durations.parse_minutes(text)
