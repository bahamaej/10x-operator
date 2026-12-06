#!/usr/bin/env python3
"""Tests for print_scan.py on files written to a temporary tree.

The tree is marked as a repository root with an empty `.git` folder, so the
pattern-file search stops there. Businesses in the patterns are invented.
PDF extraction needs pdftotext and is not tested here.
"""

import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from print_scan import load_rules, pattern_files, scan_path  # noqa: E402


class TestPrintScan(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / ".git").mkdir()
        self.write("print-patterns.txt",
                   "# top level\n"
                   "Supplier tax note :: \\bVAT\\b\n")
        self.write("clients/corner-bakery/print-patterns.txt",
                   "Season totals :: season[ -]total\n"
                   "Hourly rate in proposals :: \\bby the hour\\b :: *proposal*\n")

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return p

    def reasons(self, path):
        return [(h.where, h.reason) for h in scan_path(path)]

    def test_pattern_files_are_read_up_the_tree(self):
        p = self.write("clients/corner-bakery/drafts/post.md", "x\n")
        found = pattern_files(p)
        self.assertEqual(len(found), 2)
        self.assertEqual(found[0].parent.name, "corner-bakery")

    def test_clean_file_has_no_hits(self):
        p = self.write("clients/corner-bakery/drafts/post.md", "Fresh rye on Fridays.\n")
        self.assertEqual(self.reasons(p), [])

    def test_hits_from_both_levels(self):
        p = self.write("clients/corner-bakery/drafts/post.md",
                       "Prices include VAT.\nOur season total was high.\n")
        self.assertEqual(sorted(r for _, r in self.reasons(p)), ["Season totals", "Supplier tax note"])

    def test_glob_limits_a_rule(self):
        post = self.write("clients/corner-bakery/drafts/post.md", "We charge by the hour.\n")
        proposal = self.write("clients/corner-bakery/drafts/proposal.md", "We charge by the hour.\n")
        self.assertEqual(self.reasons(post), [])
        self.assertEqual(self.reasons(proposal), [("visible", "Hourly rate in proposals")])

    def test_markers_in_comments_are_not_scanned(self):
        p = self.write("clients/corner-bakery/drafts/post.md",
                       "Fresh rye. <!-- src: N-001 VAT -->\n")
        self.assertEqual(self.reasons(p), [])

    def test_filename_is_scanned(self):
        p = self.write("clients/corner-bakery/drafts/season-total.md", "Fresh rye.\n")
        self.assertEqual(self.reasons(p), [("filename", "Season totals")])

    def test_html_metadata_is_scanned(self):
        p = self.write("clients/corner-bakery/site/home.html",
                       "<html><head><title>Bakery</title>"
                       "<meta name='description' content='Prices include VAT'></head>"
                       "<body><img alt='season total chart'><script>VAT</script></body></html>")
        self.assertEqual(sorted(self.reasons(p)),
                         [("metadata", "Season totals"), ("metadata", "Supplier tax note")])

    def test_explicit_rules_replace_the_tree(self):
        other = self.write("elsewhere/rules.txt", "Owner name :: \\bDana\\b\n")
        p = self.write("clients/corner-bakery/drafts/post.md", "Dana bakes. VAT applies.\n")
        hits = scan_path(p, load_rules([other]))
        self.assertEqual([h.reason for h in hits], ["Owner name"])


if __name__ == "__main__":
    unittest.main()
