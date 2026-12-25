import hashlib
import unittest

import banner

# SHA-256 of the agreed design sample for the title "Trial".
_DESIGN_SHA256 = (
    "074bebf09f10849c232e7564ee542904cbfa2f223d77a3994dec3b1fbff86506"
)


class BannerTest(unittest.TestCase):
    def test_draws_three_lines(self) -> None:
        self.assertEqual(
            banner.banner("Trial").split("\n"),
            ["+-------+", "| Trial |", "+-------+"],
        )

    def test_matches_design_sample(self) -> None:
        digest = hashlib.sha256(banner.banner("Trial").encode()).hexdigest()
        self.assertEqual(digest, _DESIGN_SHA256)
