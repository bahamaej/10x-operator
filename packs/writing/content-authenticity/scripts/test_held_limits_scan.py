#!/usr/bin/env python3
"""Tests for held_limits_scan.py on files written to a temporary tree.

The limits come from fixtures/held-limits.example.txt (invented businesses),
so the tests do not depend on any business's own limits file.
"""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from held_limits_scan import files_under, load_limits, main, scan  # noqa: E402

EXAMPLE = HERE / 'fixtures' / 'held-limits.example.txt'


class TestHeldLimits(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.limits = load_limits(EXAMPLE)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return p

    def reasons(self, path, all_rules=False):
        return [h.reason for h in scan(path, self.limits, all_rules)]

    def test_loads_the_three_limits(self):
        self.assertEqual(len({l.reason for l in self.limits}), 3)

    def test_white_label_hit_only_in_client_facing_folders(self):
        out = self.write('clients/harbor-homes/03-deliverables/page.md', 'Installed by Northside Plumbing.\n')
        internal = self.write('clients/harbor-homes/STATUS.md', 'Northside Plumbing does the work.\n')
        self.assertEqual(len(self.reasons(out)), 1)
        self.assertEqual(self.reasons(internal), [])

    def test_white_label_ignores_other_folders(self):
        p = self.write('content/post.md', 'Northside Plumbing at the trade fair.\n')
        self.assertEqual(self.reasons(p), [])

    def test_split_stated_is_reported(self):
        p = self.write('clients/corner-bakery/replies/r.md',
                       'Of the charge, 5% goes to the house.\nStaff keep 10% of it.\n')
        self.assertEqual(len(self.reasons(p)), 2)

    def test_the_owners_own_sentence_is_not_a_split(self):
        p = self.write('clients/corner-bakery/replies/r.md',
                       'Our 12% service charge is shared among the entire team, including bakers, '
                       'counter staff, drivers and cleaners.\n')
        self.assertEqual(self.reasons(p), [])

    def test_struck_claim(self):
        p = self.write('clients/harbor-homes/site/home.html',
                       '<p>We have fixed more than 500 leaks.</p>')
        self.assertEqual(self.reasons(p), ['Struck claim: more than 500 leaks'])

    def test_all_rules_reaches_text_outside_the_named_folders(self):
        p = self.write('elsewhere/site/home.md', 'Over 500 leaks fixed.\n')
        self.assertEqual(self.reasons(p), [])
        self.assertEqual(len(self.reasons(p, all_rules=True)), 1)

    def test_register_apparatus_is_skipped(self):
        folder = self.root / 'clients/harbor-homes/03-deliverables'
        self.write('clients/harbor-homes/03-deliverables/sources.md', 'Northside Plumbing\n')
        self.write('clients/harbor-homes/03-deliverables/changes.md', 'Northside Plumbing\n')
        self.write('clients/harbor-homes/03-deliverables/draft.qc.md', 'Northside Plumbing\n')
        kept = self.write('clients/harbor-homes/03-deliverables/draft.md', 'clean\n')
        self.assertEqual(files_under([folder]), [kept])

    def test_reports_and_exits_zero_on_hits(self):
        p = self.write('clients/harbor-homes/03-deliverables/page.md', 'Northside Plumbing made this.\n')
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = main([str(p), '--limits', str(EXAMPLE)])
        self.assertEqual(code, 0)
        self.assertIn('1 hits (report only)', buf.getvalue())

    def test_missing_limits_file_reports_and_exits_zero(self):
        p = self.write('clients/harbor-homes/03-deliverables/page.md', 'Northside Plumbing made this.\n')
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = main([str(p), '--limits', str(self.root / 'no-such-file.txt')])
        self.assertEqual(code, 0)
        self.assertIn('no limits file', buf.getvalue())


if __name__ == '__main__':
    unittest.main()
