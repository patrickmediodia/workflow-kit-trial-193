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

    def test_reads_repeated_durations(self) -> None:
        self.assert_reads(
            {
                "3 x 20 min": 60,
                "3x20m": 60,
                "3 × 20 minutes": 60,
                "3*20 mins": 60,
                "three times twenty minutes": 60,
                "3 lots of 20 minutes": 60,
                "3 sets of 20 min": 60,
                "20 min x 3": 60,
                "twice 45 minutes": 90,
                "half an hour twice": 60,
                "2 x 1h 30m": 180,
                "2 x 1h + 30m": 150,
                "2 half hours": 60,
                "two quarter hours": 30,
                "three 20-minute sessions": 60,
                "3 x 20 min each": 60,
                "2 x 20 minute sessions": 40,
                "20min x3": 60,
                "20 min, 3 times": 60,
                "1 hour and 2 x 10 min": 80,
                "1:30 hours and 15 minutes": 105,
            }
        )

    def test_applies_a_count_at_the_end_to_its_own_term(self) -> None:
        self.assert_reads(
            {
                "20 min and 10 min twice": 40,
                "1h + 20 min 3 times": 120,
                "1h minus 10 min twice": 40,
                "an hour and a half twice": 180,
                "20 min each twice": 40,
                "20 min sessions twice": 40,
            }
        )

    def test_repeats_hours_and_minutes_together(self) -> None:
        self.assert_reads(
            {
                "twice 1 hour and 30 minutes": 180,
                "an hour and 15 minutes, 3 times": 225,
                "twice 1 hour and a half": 180,
                "twice 1 hour and 30 minutes and 5 min": 185,
                "1 hour, and 30 minutes x 2 plus 5 min": 185,
                "5 min and 2 x 1h & 30m": 185,
            }
        )

    def test_reads_forms_beside_each_other(self) -> None:
        self.assert_reads(
            {
                "3 x 20 mins each": 60,
                "3 x 20 minutes each": 60,
                "an hour and a half plus 10 minutes": 100,
                "an hour and a half less 5 minutes": 85,
                "an hour and a half & 10 minutes": 100,
                "two 1-hour sessions": 120,
                "a hundred and a half hours": 6030,
            }
        )

    def test_reads_sums_and_differences(self) -> None:
        self.assert_reads(
            {
                "20 min + 20 min": 40,
                "1 hour and 1 hour": 120,
                "1h + 30m + 15m": 105,
                "2 hours minus 10 minutes": 110,
                "an hour less 5 minutes": 55,
                "10 minutes less than an hour": 50,
                "5 minutes short of 2 hours": 115,
            }
        )

    def test_adds_what_follows_a_subtraction(self) -> None:
        self.assert_reads(
            {
                "2 hours minus 10 minutes plus 1 hour": 170,
                "1h minus 10 min + 5 min": 55,
                "an hour less 10 minutes plus 5 minutes": 55,
                "1h minus 10 min + 1h": 110,
                "3h minus 1h + 30m": 150,
                "10 minutes less than 1h + 30m": 80,            }
        )

    def test_rejects_a_sum_taken_before_its_start(self) -> None:
        for text in (
            "30 min + 10 minutes less than an hour",
            "30 min plus 5 minutes short of 2 hours",
            "1h minus 10 min +",
        ):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    durations.parse_minutes(text)

    def test_reads_other_ways_of_typing(self) -> None:
        self.assert_reads(
            {
                "45'": 45,
                "1h30’": 90,
                "20 mn": 20,
                "2hs": 120,
                "fourty five mintues": 45,
                "1 hour(s)": 60,
                "1,440 minutes": 1440,
                "hour": 60,
                "an hour n a half": 90,
                "1 hour & a half": 90,
                "a dozen minutes": 12,
                "a full hour": 60,
                "1 whole hour": 60,
                "an hour-ish": 60,
                "2ish hours": 120,
                "2 hours' worth": 120,
                "an hour's worth": 60,
                "1h in total": 60,
                "took 2 hours": 120,
                "≈ 30 min": 30,
                "(45 min)": 45,
                "+30m": 30,
            }
        )

    def test_rejects_unclear_arithmetic(self) -> None:
        for text in (
            "3 x 20",
            "x 20 min",
            "3 x",
            "20 min x",
            "1h - 15m",
            "2h-3h",
            "less than an hour",
            "10 minutes minus 1 hour",
            "an hour minus 5",
            "+ 2h 3h",
            "3 x 20 min + 10",
            "30 and 60 seconds",
            "30 60s",
        ):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    durations.parse_minutes(text)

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
            "1,0000 minutes",
            "1.5m",
            "-2h",
            "2h 3h",
            "2h later",
            "a quarter",
            "a few hours",
            "an hour or two",
            "just over an hour",
            "90 seconds",
            "a day",
        ):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    durations.parse_minutes(text)
