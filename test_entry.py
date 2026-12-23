# SPDX-License-Identifier: MIT
"""Tests for the cat-on-shoes one-line excuse entry."""

import os
import tempfile
import unittest

import main


class EntryGateTest(unittest.TestCase):
    def test_within_character_gate(self):
        # Sealed gate: UTF-8 text of 1 to 159 characters, not only white space.
        self.assertGreaterEqual(len(main.ENTRY), 1)
        self.assertLessEqual(len(main.ENTRY), 159)
        self.assertTrue(main.ENTRY.strip())

    def test_within_byte_budget_too(self):
        # Safe even if a scorer counted UTF-8 bytes instead of characters.
        self.assertLessEqual(len(main.ENTRY.encode("utf-8")), 159)

    def test_exact_length(self):
        self.assertEqual(len(main.ENTRY), 152)
        self.assertEqual(len(main.ENTRY.encode("utf-8")), 154)

    def test_one_line(self):
        self.assertNotIn("\n", main.ENTRY)
        self.assertNotIn("\r", main.ENTRY)

    def test_on_subject(self):
        lowered = main.ENTRY.lower()
        for word in ("sorry", "cat", "shoes", "laces", "meeting"):
            self.assertIn(word, lowered)

    def test_write_entry_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "entry.txt")
            main.write_entry(path)
            with open(path, encoding="utf-8") as handle:
                self.assertEqual(handle.read(), main.ENTRY)

    def test_output_path_is_the_gate_path(self):
        self.assertEqual(main.OUTPUT_PATH, "/output/entry.txt")


if __name__ == "__main__":
    unittest.main()
