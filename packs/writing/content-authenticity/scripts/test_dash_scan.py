#!/usr/bin/env python3
"""Tests for dash_scan.py: the HTML fixture and markdown strings.

Em dashes are written as the escape \\u2014 so this file holds none itself.
"""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dash_scan  # noqa: E402
from dash_scan import scan_file, scan_text  # noqa: E402

DASH = "\u2014"
FIXTURE = HERE / "fixtures" / "dash_fixture.html"


def lines(hits):
    return [line for line, _ in hits]


class TestHtmlFixture(unittest.TestCase):
    def test_visible_prose_hits_only(self):
        # Line 8: plain prose. Line 11: an entity in prose. Line 14: SVG text.
        # Exempt: <code>, a quoted passage, <script>, an href, an attribute, <defs>/<style>.
        self.assertEqual(lines(scan_file(FIXTURE)), [8, 11, 14])

    def test_range_is_not_a_hit(self):
        hits = scan_file(FIXTURE)
        self.assertFalse(any("2019-2026" in s and DASH not in s for _, s in hits))


class TestMarkdown(unittest.TestCase):
    def scan(self, text):
        return lines(scan_text(text, is_html=False))

    def test_prose_dash_is_a_hit(self):
        self.assertEqual(self.scan(f"The oven was hot {DASH} too hot.\n"), [1])

    def test_spaced_double_hyphen_is_a_hit(self):
        self.assertEqual(self.scan("We fixed the pipe -- then the tap.\n"), [1])

    def test_unspaced_double_hyphen_is_not(self):
        self.assertEqual(self.scan("Run it with the --dry-run flag.\n"), [])

    def test_literal_entity_in_markdown_is_a_hit(self):
        self.assertEqual(self.scan("Bread&mdash;fresh daily.\n"), [1])

    def test_inline_code_is_exempt(self):
        self.assertEqual(self.scan(f"Type `a {DASH} b` exactly.\n"), [])

    def test_fenced_code_is_exempt(self):
        text = f"Before.\n```\nx {DASH} y\n```\nAfter {DASH} this.\n"
        self.assertEqual(self.scan(text), [5])

    def test_url_is_exempt(self):
        self.assertEqual(self.scan("See https://example.com/a--b--c for more.\n"), [])

    def test_quoted_passage_is_exempt(self):
        self.assertEqual(self.scan(f'The owner said "fresh {DASH} always" twice.\n'), [])
        self.assertEqual(self.scan(f"The owner said “fresh {DASH} always” twice.\n"), [])

    def test_hyphen_range_is_not_a_hit(self):
        self.assertEqual(self.scan("Open 2019-2026, pages 4-9.\n"), [])


class TestCommandLine(unittest.TestCase):
    def run_main(self, args):
        old = sys.argv
        sys.argv = ["dash_scan.py"] + args
        out, err = io.StringIO(), io.StringIO()
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = dash_scan.main()
        finally:
            sys.argv = old
        return code, out.getvalue()

    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            clean = Path(tmp) / "clean.md"
            clean.write_text("A plain sentence.\n", encoding="utf-8")
            self.assertEqual(self.run_main([str(clean)])[0], 0)
            code, out = self.run_main([str(FIXTURE)])
            self.assertEqual(code, 1)
            self.assertIn("dash_fixture.html:8:", out)
            self.assertEqual(self.run_main([str(Path(tmp) / "missing.md")])[0], 2)

    def test_help(self):
        code, out = self.run_main(["--help"])
        self.assertEqual(code, 0)
        self.assertIn("Usage:", out)


if __name__ == "__main__":
    unittest.main()
