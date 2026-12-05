#!/usr/bin/env python3
"""Tests for markers.py against the fixture draft and register."""

import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import contextlib  # noqa: E402
import io  # noqa: E402

from markers import MarkerChecker, cmd_check, strip_markers  # noqa: E402

FIXTURES = HERE / 'fixtures'


class TestMarkers(unittest.TestCase):
    def setUp(self):
        self.draft = (FIXTURES / 'draft.md').read_text()
        self.checker = MarkerChecker(self.draft, (FIXTURES / 'sources.md').read_text())

    def test_reads_both_marker_forms(self):
        ids = {rid for _, rid in self.checker.markers()}
        self.assertTrue({'N-001', 'R-001', 'Q-001', 'V-001', 'D-001'} <= ids)

    def test_flags_made_up_ids(self):
        self.assertEqual({rid for _, rid in self.checker.unknown()}, {'N-999', 'Z-7'})

    def test_lists_unverified_placeholders(self):
        self.assertEqual(len(self.checker.unverified()), 1)

    def test_strip_leaves_no_markers(self):
        out = strip_markers(self.draft)
        self.assertEqual(out.count('<!--'), 0)
        self.assertIn('no working booking link.\n', out)
        self.assertEqual(len(out.splitlines()), len(self.draft.splitlines()) - 1)


class TestCheckExit(unittest.TestCase):
    def run_check(self, name):
        with contextlib.redirect_stdout(io.StringIO()):
            return cmd_check(FIXTURES / name, FIXTURES / 'sources.md')

    def test_leftover_placeholder_fails(self):
        self.assertEqual(self.run_check('draft_placeholder_only.md'), 1)

    def test_clean_draft_passes(self):
        self.assertEqual(self.run_check('draft_clean.md'), 0)


if __name__ == '__main__':
    unittest.main()
