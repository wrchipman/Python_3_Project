"""Tests for sanitize_filename."""

import unittest

from dashboard.security import sanitize_filename


class TestSanitizeFilename(unittest.TestCase):
    def test_table(self) -> None:
        accepted = ["march.csv", "statement 2026.csv", ".hidden", "a..b.csv"]
        rejected = ["", ".", "..", "../march.csv", "/etc/passwd", "a\\b.csv", "a\0.csv"]
        for name in accepted:
            with self.subTest(name=name):
                self.assertEqual(sanitize_filename(name), name)
        for name in rejected:
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    sanitize_filename(name)
