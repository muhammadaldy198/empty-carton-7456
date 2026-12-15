"""Grader-style tests for the fridge line entry."""

import os
import subprocess
import sys
import tempfile
import unittest

EXPECTED = (
    "Fridge here, 3am. You put the empty milk carton back. "
    "I now contain a lie and some cheese."
)
HERE = os.path.dirname(os.path.abspath(__file__))


class EntryTest(unittest.TestCase):
    def test_gate(self):
        self.assertEqual(len(EXPECTED), 90)
        self.assertTrue(1 <= len(EXPECTED) <= 160)
        self.assertTrue(EXPECTED.strip())
        self.assertNotIn("\n", EXPECTED)

    def test_grader_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            subprocess.run(
                [sys.executable, "-P", "-s", os.path.join(HERE, "main.py")],
                cwd="/", env=env, check=True, timeout=60)
            with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as f:
                self.assertEqual(f.read(), EXPECTED)


if __name__ == "__main__":
    unittest.main()
