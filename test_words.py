import unittest

import words


class CountWordsTest(unittest.TestCase):
    def test_counts_words_separated_by_runs_of_white_space(self) -> None:
        self.assertEqual(words.count_words("to  be or not"), 4)

    def test_counts_no_words_in_empty_text(self) -> None:
        self.assertEqual(words.count_words(""), 0)
