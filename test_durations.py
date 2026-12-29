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

    def test_reads_fractions_of_an_hour_in_words(self) -> None:
        self.assert_reads(
            {
                "an hour and a quarter": 75,
                "an hour and three quarters": 105,
                "2 hours and a quarter": 135,
                "two and three-quarter hours": 165,
                "one-and-a-half hours": 90,
                "hour and a half": 90,
                "1 hour and a quarter of an hour": 75,
                "an hour and a quarter hour": 75,
                "1 and a half hour": 90,
                "half of an hour": 30,
                "½ an hour": 30,
                "a quarter hour": 15,
                "three-quarter hour": 45,
                "a third of an hour": 20,
                "1/2 hour 10 minutes": 40,
            }
        )

    def test_reads_more_number_words(self) -> None:
        self.assert_reads(
            {
                "ninety minutes": 90,
                "a hundred and twenty minutes": 120,
                "one hundred minutes": 100,
                "zero minutes": 0,
                "a couple of hours": 120,
                "a couple hours": 120,
            }
        )

    def test_reads_surrounding_words_and_marks(self) -> None:
        self.assert_reads(
            {
                "about 2 hours": 120,
                "~45m": 45,
                "approx. 1h": 60,
                "for an hour or so": 60,
                "45 minutes.": 45,
                "2-hour": 120,
                "1 hour, and 15 minutes": 75,
                "1 hour plus 15 minutes": 75,
                "1h 30m 0s": 90,
                "120 seconds": 2,
                "1:30:00": 90,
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
            "a quarter",
            "2 half hours",
            "a few hours",
            "an hour or two",
            "just over an hour",
            "90 seconds",
            "a day",
        ):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    durations.parse_minutes(text)
