import unittest

import receipt


class HeaderTest(unittest.TestCase):
    def test_names_the_shop(self) -> None:
        self.assertEqual(receipt.header("Corner"), "Receipt: Corner")

    def test_removes_surrounding_white_space(self) -> None:
        self.assertEqual(receipt.header(" \t Corner \n"), "Receipt: Corner")

    def test_rejects_an_empty_name(self) -> None:
        for shop in ("", " \t\n"):
            with self.subTest(shop=shop), self.assertRaises(ValueError):
                receipt.header(shop)
