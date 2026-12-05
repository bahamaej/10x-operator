#!/usr/bin/env python3
"""Tests for fixlist_check.py against the fixture register."""

import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from fixlist_check import annotate, check, load_register, parse_fix_list  # noqa: E402

REGISTER = load_register(HERE / 'fixtures' / 'sources.md')
N001 = REGISTER['N-001']

FIX_LIST = f"""# Fix list 1: sample

Counts: 1 holds release, 2 majors.

## 1. Corrections

| Passage | Problem | Rows |
|---|---|---|
| "most shops" | Say 412 of 1,050. | N-001 |

- The founder line: quote the row. Q-001
- The date line: say the audit lands by 20 Oct. N-999

Cut the paragraph on pricing; it runs 300 words.

The scan line: say the number. N-001
> N-001: {N001}

The survey line: keep the count. N-002
> N-002: 38 shops answered.
"""


class TestFixListCheck(unittest.TestCase):
    def setUp(self):
        self.findings = check(parse_fix_list(FIX_LIST), REGISTER, 'sources.md')
        self.joined = '\n'.join(self.findings)

    def test_unknown_id(self):
        self.assertIn('UNKNOWN', self.joined)
        self.assertIn('N-999', self.joined)

    def test_table_fix_needs_block_form(self):
        self.assertIn('table row; write it as a block', self.joined)

    def test_missing_statement_on_bullet(self):
        self.assertTrue(any('NO-STATEMENT' in f and 'Q-001' in f for f in self.findings))

    def test_stale_statement(self):
        self.assertTrue(any('STALE' in f and 'N-002' in f for f in self.findings))

    def test_figure_with_no_row(self):
        self.assertTrue(any('NO-ROW' in f and '300 words' in f for f in self.findings))

    def test_preamble_counts_line_is_not_a_fix(self):
        self.assertFalse(any('Counts' in f for f in self.findings))

    def test_current_statement_passes(self):
        self.assertFalse(any(f.startswith(('STALE', 'NO-STATEMENT')) and 'N-001' in f and 'line 17' in f
                             for f in self.findings))

    def test_annotated_copy_passes_but_for_figures(self):
        fixed = annotate(FIX_LIST.replace(' N-999', ''), REGISTER)
        left = check(parse_fix_list(fixed), REGISTER, 'sources.md')
        self.assertTrue(left)
        self.assertTrue(all(f.startswith('NO-ROW') for f in left), left)


if __name__ == '__main__':
    unittest.main()
