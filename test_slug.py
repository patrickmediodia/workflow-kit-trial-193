import unittest

import slug


class SlugTest(unittest.TestCase):
    def test_lowercases_and_hyphenates_words(self) -> None:
        self.assertEqual(slug.slug("  Hello   World "), "hello-world")

    def test_empty_text_gives_empty_slug(self) -> None:
        self.assertEqual(slug.slug(""), "")
