import unittest

import report


class SummaryTest(unittest.TestCase):
    def test_reports_word_and_line_counts(self) -> None:
        self.assertEqual(report.summary("a b\nc"), "3 words, 2 lines")

    def test_reports_zero_counts_for_empty_text(self) -> None:
        self.assertEqual(report.summary(""), "0 words, 0 lines")
