import unittest

import labels


class CleanTest(unittest.TestCase):
    def test_removes_extra_white_space(self) -> None:
        self.assertEqual(labels.clean("  code   review "), "code review")

    def test_treats_tabs_and_newlines_as_white_space(self) -> None:
        self.assertEqual(labels.clean("\tcode\t\nreview\n"), "code review")

    def test_keeps_empty_name_empty(self) -> None:
        self.assertEqual(labels.clean(""), "")
