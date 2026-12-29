import unittest

import durations


class ParseMinutesTest(unittest.TestCase):
    def assert_reads(self, cases: dict[str, int]) -> None:
        for text, minutes in cases.items():
            with self.subTest(text=text):
                self.assertEqual(durations.parse_minutes(text), minutes)

    def test_reads_hours_and_minutes(self) -> None:
        self.assert_reads({"2h 15m": 135, "45m": 45, "3h": 180})

    def test_reads_other_spellings(self) -> None:
        self.assert_reads(
            {
                "  2H15M ": 135,
                "2 hrs. 15 mins.": 135,
                "2 hours and 15 minutes": 135,
                "2 hours, 15 minutes": 135,
                "1h30": 90,
                "1:30": 90,
                "1:30 hours": 90,
                "90 min": 90,
            }
        )

    def test_reads_decimals_and_fractions(self) -> None:
        self.assert_reads(
            {
                "1.5h": 90,
                "1,5 h": 90,
                ".5 hours": 30,
                "1/2 hour": 30,
                "1 1/2 hours": 90,
                "1½h": 90,
            }
        )

    def test_reads_words(self) -> None:
        self.assert_reads(
            {
                "an hour": 60,
                "a minute": 1,
                "two hours": 120,
                "forty-five minutes": 45,
                "half an hour": 30,
                "a half hour": 30,
                "a quarter of an hour": 15,
                "three quarters of an hour": 45,
                "an hour and a half": 90,
                "two and a half hours": 150,
                "two hours and a half": 150,
            }
        )

    def test_rejects_text_without_a_duration(self) -> None:
        for text in (
            "",
            "soon",
            "h",
            "a m",
            "and",
            "90",
            "and 30",
            "1h 75",
            "1h 1.5",
            "1:75",
            "1/0h",
            "1,000 minutes",
            "1.5m",
            "-2h",
            "2h 3h",
            "2h later",
        ):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    durations.parse_minutes(text)
