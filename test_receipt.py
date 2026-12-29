import unittest

import receipt


class HeaderTest(unittest.TestCase):
    def test_names_the_shop(self) -> None:
        self.assertEqual(receipt.header("Corner"), "Till receipt for Corner")

    def test_removes_surrounding_white_space(self) -> None:
        self.assertEqual(
            receipt.header(" \t Corner \n"), "Till receipt for Corner"
        )

    def test_keeps_white_space_inside_the_name(self) -> None:
        self.assertEqual(
            receipt.header(" Corner Shop "), "Till receipt for Corner Shop"
        )

    def test_rejects_an_empty_name(self) -> None:
        for shop in ("", " \t\n"):
            with self.subTest(shop=shop), self.assertRaises(ValueError):
                receipt.header(shop)

    def test_adds_the_day(self) -> None:
        self.assertEqual(
            receipt.header("Corner", "2026-12-01"),
            "Till receipt for Corner (2026-12-01)",
        )

    def test_accepts_none_as_the_day(self) -> None:
        self.assertEqual(
            receipt.header("Corner", None), "Till receipt for Corner"
        )

    def test_removes_white_space_around_the_day(self) -> None:
        self.assertEqual(
            receipt.header("Corner", " \t 2026-12-01 \n"),
            "Till receipt for Corner (2026-12-01)",
        )

    def test_uses_the_day_as_given(self) -> None:
        self.assertEqual(
            receipt.header("Corner", "Tue  1 Dec"),
            "Till receipt for Corner (Tue  1 Dec)",
        )

    def test_rejects_an_empty_day(self) -> None:
        for day in ("", " \t\n"):
            with self.subTest(day=day), self.assertRaises(ValueError):
                receipt.header("Corner", day)

    def test_removes_white_space_around_the_shop_with_a_day(self) -> None:
        self.assertEqual(
            receipt.header(" \t Corner \n", "2026-12-01"),
            "Till receipt for Corner (2026-12-01)",
        )

    def test_rejects_an_empty_name_with_a_day(self) -> None:
        for shop in ("", " \t\n"):
            with self.subTest(shop=shop), self.assertRaises(ValueError):
                receipt.header(shop, "2026-12-01")
