import unittest

import labels


class CleanTest(unittest.TestCase):
    def test_removes_extra_white_space(self) -> None:
        self.assertEqual(labels.clean("  code   review "), "code review")
        self.assertEqual(labels.clean("code\t\nreview"), "code review")

    def test_keeps_empty_name_empty(self) -> None:
        self.assertEqual(labels.clean(""), "")
