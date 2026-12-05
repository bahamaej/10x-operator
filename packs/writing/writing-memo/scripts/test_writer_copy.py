#!/usr/bin/env python3
"""Tests for writer_copy.py against the fixture register."""

import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from writer_copy import WriterCopy, parse_rows, register_ids, split_row  # noqa: E402

FIXTURES = HERE / 'fixtures'
KEEP = {'N-001', 'N-002', 'R-001', 'Q-001', 'V-001', 'M-001', 'M-002'}
DROP = {'T-001', 'C-001', 'V-002'}
DECISIONS = {'D-001'}
NOTES_LEFT_OFF = ['N-001', 'N-002', 'Q-001', 'M-001']


class TestWriterCopy(unittest.TestCase):
    def setUp(self):
        self.copier = WriterCopy(FIXTURES / 'sources.md')
        self.text = self.copier.build()
        self.ids = set(register_ids(self.text))
        self.table = [split_row(l) for l in self.text.splitlines() if l.startswith('|')]

    def test_fixture_covers_every_prefix_and_use(self):
        src = (FIXTURES / 'sources.md').read_text()
        self.assertEqual({i[0] for i in register_ids(src)}, set('NRTQDCVM'))
        for use in ('| ok |', '| internal |', '| sensitive |', '| hold |'):
            self.assertIn(use, src)

    def test_keeps_ok_and_internal_including_method(self):
        self.assertEqual(self.ids, KEEP)

    def test_skips_decision_rows(self):
        self.assertFalse(self.ids & DECISIONS)
        self.assertNotIn('We lead with the booking gap', self.text)
        self.assertEqual(set(self.copier.decisions), DECISIONS)

    def test_drops_sensitive_and_hold(self):
        self.assertFalse(self.ids & DROP)
        self.assertNotIn('Not cleared for print', self.text)

    def test_keeps_only_the_writer_columns(self):
        self.assertEqual(self.table[0], ['ID', 'Statement', 'Status', 'Base and date', 'Source', 'Verbatim'])
        self.assertTrue(all(len(row) == 6 for row in self.table))
        for gone in ('Kind', 'Use', 'Note'):
            self.assertNotIn(gone, self.table[0])
        # Note text and Kind/Use values do not travel.
        self.assertNotIn('quote the count, not a percentage', self.text)
        self.assertNotIn('| measured |', self.text)
        self.assertNotIn('| internal |', self.text)

    def test_status_shown_only_when_not_confirmed(self):
        rows = {row[0]: row for row in self.table[2:]}
        self.assertEqual(rows['R-001'][2], 'reported')
        self.assertEqual(rows['V-001'][2], 'inferred')
        self.assertEqual(rows['N-001'][2], '')
        self.assertNotIn('confirmed', self.text)

    def test_no_status_column_when_every_kept_row_is_confirmed(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / 'sources.md'
            p.write_text('| ID | Statement | Status | Use | Note |\n|---|---|---|---|---|\n'
                         '| N-001 | a | confirmed | ok | x |\n| D-001 | b | inferred | ok | |\n')
            out = WriterCopy(p).build()
            self.assertIn('| ID | Statement |\n', out)
            self.assertIn('| N-001 | a |\n', out)

    def test_checks_can_read_the_copy(self):
        # markers.py and fixlist_check.py read the copy, which has no Use column.
        rows = {t.cell(c, 'id'): t.cell(c, 'statement') for _, t, c in parse_rows(self.text)}
        self.assertEqual(set(rows), KEEP)
        self.assertEqual(rows['M-001'], 'Instagram was not measured in this scan.')

    def test_lists_kept_rows_whose_note_was_left_off(self):
        self.assertEqual(self.copier.notes_left_off, NOTES_LEFT_OFF)

    def test_nothing_from_change_log(self):
        self.assertNotIn('CHANGELOG-SENTINEL', self.text)
        self.assertNotIn('changes.md', self.text)

    def test_refuses_change_log_as_input(self):
        with self.assertRaises(ValueError):
            WriterCopy(FIXTURES / 'changes.md')

    def test_escaped_pipe_stays_in_its_cell(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / 'sources.md'
            p.write_text('| ID | Statement | Use | Verbatim |\n|---|---|---|---|\n'
                         '| N-001 | Title \\| Acme | ok | v |\n')
            out = WriterCopy(p).build()
            self.assertIn('| N-001 | Title \\| Acme | v |', out)

    def test_unknown_use_is_dropped_and_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / 'sources.md'
            p.write_text('| ID | Statement | Use |\n|---|---|---|\n| N-001 | a | ok |\n| N-002 | b | OKK |\n')
            c = WriterCopy(p)
            out = c.build()
            self.assertIn('N-001', out)
            self.assertNotIn('N-002', out)
            self.assertTrue(c.warnings)


if __name__ == '__main__':
    unittest.main()
