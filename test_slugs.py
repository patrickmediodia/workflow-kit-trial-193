"""Test address slug conversion from page titles."""

import unittest

import slugs


class FromTitleTest(unittest.TestCase):
    def test_converts_page_title(self) -> None:
        self.assertEqual(slugs.from_title("My first page!"), "my-first-page")

    def test_collapses_runs_outside_ascii_letters_and_digits(self) -> None:
        self.assertEqual(
            slugs.from_title(" --Aé_K!9\t—B٣__ "),
            "a-9-b",
        )

    def test_keeps_title_with_only_ascii_digits(self) -> None:
        self.assertEqual(slugs.from_title(" 012 "), "012")

    def test_rejects_title_without_ascii_letters_or_digits(self) -> None:
        for title in ("", "?!_ ", "Ké٣"):
            with self.subTest(title=title):
                with self.assertRaises(ValueError):
                    slugs.from_title(title)
