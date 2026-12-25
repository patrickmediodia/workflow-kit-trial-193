import unittest

import lines


class CountLinesTest(unittest.TestCase):
    def test_final_newline_adds_no_line(self) -> None:
        self.assertEqual(lines.count_lines("a\nb\n"), 2)

    def test_empty_text_has_no_lines(self) -> None:
        self.assertEqual(lines.count_lines(""), 0)

    def test_counts_last_line_without_newline(self) -> None:
        self.assertEqual(lines.count_lines("a\nb"), 2)
