"""Test selection of unused page addresses."""

import unittest

import unique


class AddressTest(unittest.TestCase):
    def test_keeps_free_slug(self) -> None:
        for taken in ([], ["page-2"]):
            with self.subTest(taken=taken):
                original = taken.copy()

                result = unique.address("page", taken)

                self.assertEqual(result, "page")
                self.assertNotIn(result, original)
                self.assertEqual(taken, original)

    def test_adds_suffix_when_slug_is_taken(self) -> None:
        taken = {"my-first-page"}
        original = taken.copy()

        result = unique.address("my-first-page", taken)

        self.assertEqual(result, "my-first-page-2")
        self.assertNotIn(result, original)
        self.assertEqual(taken, original)

    def test_uses_first_gap_in_suffixes(self) -> None:
        taken = ("page", "page-2", "page-4")

        result = unique.address("page", taken)

        self.assertEqual(result, "page-3")
        self.assertNotIn(result, taken)

    def test_continues_to_two_digit_suffixes(self) -> None:
        taken = {"page"} | {f"page-{suffix}" for suffix in range(2, 10)}

        result = unique.address("page", taken)

        self.assertEqual(result, "page-10")
        self.assertNotIn(result, taken)

    def test_appends_suffix_to_original_numbered_slug(self) -> None:
        taken = ("page-2", "page-2-2")

        result = unique.address("page-2", taken)

        self.assertEqual(result, "page-2-3")
        self.assertNotIn(result, taken)
