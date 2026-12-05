#!/usr/bin/env python3
"""
Writer Copy
-----------
Make the writer's copy of a sources register.

Reads a register (`sources.md`, or a separate inventory file in the same
table shape) and writes a copy that holds facts. From every row whose Use is
`ok` or `internal` (method rows included) it keeps the ID, Statement, Base and
date, Source and Verbatim columns, and Status only on a row that is not
`confirmed`. It leaves out the Note, Kind and Use columns, every decision row
(`D-`), and every row whose Use is `sensitive` or `hold`. A row with a blank or
unknown Use value is dropped and reported, so a mistyped flag can only hide a
row, never leak one.

It prints the IDs of kept rows whose Note it left off, for the brief-builder
to read once; a fact sitting in a note moves into the row's Statement or Base.

The change log (`changes.md`) is never opened. Header lines that point at
the change log are left out of the copy as well.

Usage:
    python3 writer_copy.py sources.md                 # writes sources.writer.md
    python3 writer_copy.py sources.md -o out.md
    python3 writer_copy.py inventory.md               # writes inventory.writer.md
"""

import argparse
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

ID_PREFIXES = ('N', 'R', 'T', 'Q', 'D', 'C', 'V', 'M')
ID_PATTERN = re.compile(r'^[A-Z]-\d+$')
KEEP_USE = ('ok', 'internal')
DROP_USE = ('sensitive', 'hold')
DECISION_PREFIX = 'D-'
CHANGE_LOG_NAME = 'changes.md'
# Columns the writer copy carries, matched on the lowercased header name.
WRITER_COLUMNS = ('id', 'statement', 'status', 'base and date', 'source', 'verbatim')
CONFIRMED = 'confirmed'


def split_row(line: str) -> List[str]:
    """
    Split a markdown table line into stripped cells, honouring escaped pipes.

    Args:
        line: One table line, e.g. "| N-001 | text | ok |"

    Returns:
        list: Cell values without the outer pipes
    """
    body = line.strip()
    if body.startswith('|'):
        body = body[1:]
    if body.endswith('|') and not body.endswith('\\|'):
        body = body[:-1]
    cells = re.split(r'(?<!\\)\|', body)
    return [c.strip() for c in cells]


def is_table_line(line: str) -> bool:
    """True when the line is part of a markdown table."""
    return line.lstrip().startswith('|')


def is_separator(line: str) -> bool:
    """True for the |---|---| line under a table header."""
    cells = split_row(line)
    return bool(cells) and all(re.fullmatch(r':?-{3,}:?', c) for c in cells if c)


def join_row(cells: List[str]) -> str:
    """Join cells back into one markdown table line."""
    return '| ' + ' | '.join(cells) + ' |'


class RegisterTable:
    """One register table found in a sources file: its header and column map."""

    def __init__(self, header_cells: List[str], header_line: int = -1):
        self.header = header_cells
        self.header_line = header_line
        self.columns: Dict[str, int] = {c.lower(): i for i, c in enumerate(header_cells)}

    @staticmethod
    def looks_like_register(header_cells: List[str], need_use: bool = True) -> bool:
        """
        A full register table has an ID column and a Use column. A writer copy
        has no Use column, so a reader of either shape (need_use=False) also
        accepts ID plus Statement.
        """
        lowered = [c.lower() for c in header_cells]
        if 'id' not in lowered:
            return False
        if 'use' in lowered:
            return True
        return not need_use and 'statement' in lowered

    def cell(self, cells: List[str], name: str) -> str:
        """Return the value of a named column, or '' when absent."""
        idx = self.columns.get(name)
        if idx is None or idx >= len(cells):
            return ''
        return cells[idx].strip().strip('`').strip()

    def raw_cell(self, cells: List[str], idx: int) -> str:
        """Return a cell by position as written, or '' when the row is short."""
        return cells[idx] if idx < len(cells) else ''


def parse_rows(text: str, need_use: bool = False) -> List[Tuple[int, RegisterTable, List[str]]]:
    """
    Find every data row of every register table in a sources file.

    Args:
        text: Full file contents
        need_use: True to accept only full register tables (with a Use column),
            as the copy builder needs; False (the default, for the marker and
            fix-list checks) to accept a writer copy's tables as well

    Returns:
        list: (line_index, table, cells) per data row
    """
    lines = text.splitlines()
    rows: List[Tuple[int, RegisterTable, List[str]]] = []
    table: Optional[RegisterTable] = None
    i = 0
    while i < len(lines):
        line = lines[i]
        if not is_table_line(line):
            table = None
            i += 1
            continue
        if table is None:
            nxt = lines[i + 1] if i + 1 < len(lines) else ''
            cells = split_row(line)
            if is_table_line(nxt) and is_separator(nxt) and RegisterTable.looks_like_register(cells, need_use):
                table = RegisterTable(cells, i)
                i += 2
                continue
            i += 1
            continue
        rows.append((i, table, split_row(line)))
        i += 1
    return rows


def register_ids(text: str) -> List[str]:
    """Return every row ID in a sources file or a writer copy, in file order."""
    ids = []
    for _, table, cells in parse_rows(text):
        rid = table.cell(cells, 'id')
        if rid:
            ids.append(rid)
    return ids


class WriterCopy:
    """Build the writer's copy of a register."""

    def __init__(self, source_path: Path):
        """
        Args:
            source_path: Path to sources.md or an inventory file
        """
        if source_path.name == CHANGE_LOG_NAME:
            raise ValueError(f'{source_path} is the change log; the writer copy is made from the register only')
        self.source_path = source_path
        self.kept: List[str] = []
        self.dropped: List[Tuple[str, str]] = []
        self.decisions: List[str] = []
        self.notes_left_off: List[str] = []
        self.warnings: List[str] = []

    @staticmethod
    def _writer_columns(table: RegisterTable, show_status: bool) -> List[int]:
        """Header positions the copy keeps, in the register's own order."""
        keep = []
        for idx, name in enumerate(table.header):
            lowered = name.lower()
            if lowered not in WRITER_COLUMNS:
                continue
            if lowered == 'status' and not show_status:
                continue
            keep.append(idx)
        return keep

    def build(self) -> str:
        """
        Produce the writer copy text.

        Returns:
            str: Filtered register contents
        """
        text = self.source_path.read_text(encoding='utf-8')
        lines = text.splitlines()

        # Decide each row, and note which tables have a kept row that is not confirmed.
        kept_rows: Dict[int, Tuple[RegisterTable, List[str]]] = {}
        row_lines: set = set()
        headers: Dict[int, RegisterTable] = {}
        status_tables: set = set()
        for idx, table, cells in parse_rows(text, need_use=True):
            row_lines.add(idx)
            headers[table.header_line] = table
            rid = table.cell(cells, 'id') or f'line {idx + 1}'
            if rid.startswith(DECISION_PREFIX):
                self.decisions.append(rid)
                continue
            use = table.cell(cells, 'use').lower()
            if use in KEEP_USE:
                self.kept.append(rid)
                kept_rows[idx] = (table, cells)
                if table.cell(cells, 'note'):
                    self.notes_left_off.append(rid)
                if table.cell(cells, 'status').lower() != CONFIRMED:
                    status_tables.add(table.header_line)
                if not ID_PATTERN.match(rid) or rid[0] not in ID_PREFIXES:
                    self.warnings.append(f'{rid}: ID does not use a known prefix ({", ".join(ID_PREFIXES)})')
                continue
            self.dropped.append((rid, use or 'blank'))
            if use not in DROP_USE:
                self.warnings.append(f'{rid}: Use is "{use or "blank"}", not one of ok/internal/sensitive/hold; row left out')

        out = []
        i = 0
        while i < len(lines):
            line = lines[i]
            if i in headers:
                # A register table header: rewrite it and its separator to the writer columns.
                table = headers[i]
                keep = self._writer_columns(table, i in status_tables)
                out.append(join_row([table.header[k] for k in keep]))
                out.append('|' + '|'.join(['---'] * len(keep)) + '|')
                i += 2
                continue
            if i in row_lines:
                if i in kept_rows:
                    table, cells = kept_rows[i]
                    keep = self._writer_columns(table, table.header_line in status_tables)
                    row = []
                    for k in keep:
                        value = table.raw_cell(cells, k)
                        if table.header[k].lower() == 'status' and value.strip('` ').lower() == CONFIRMED:
                            value = ''
                        row.append(value)
                    out.append(join_row(row))
                i += 1
                continue
            if not is_table_line(line) and CHANGE_LOG_NAME in line:
                i += 1
                continue
            out.append(line)
            i += 1
        return '\n'.join(out) + '\n'


def default_output(source_path: Path) -> Path:
    """sources.md -> sources.writer.md"""
    return source_path.with_name(f'{source_path.stem}.writer{source_path.suffix}')


def main() -> int:
    parser = argparse.ArgumentParser(description='Make the writer copy of a sources register.')
    parser.add_argument('source', type=Path, help='sources.md or an inventory file')
    parser.add_argument('-o', '--output', type=Path, help='output path (default: <name>.writer.md)')
    args = parser.parse_args()

    try:
        copier = WriterCopy(args.source)
        text = copier.build()
    except (OSError, ValueError) as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 2

    out_path = args.output or default_output(args.source)
    out_path.write_text(text, encoding='utf-8')

    print(f'wrote {out_path}')
    print(f'kept {len(copier.kept)}: {", ".join(copier.kept)}')
    print(f'decision rows skipped {len(copier.decisions)}: {", ".join(copier.decisions)}')
    print(f'dropped {len(copier.dropped)}: {", ".join(f"{r} ({u})" for r, u in copier.dropped)}')
    print(f'notes left off {len(copier.notes_left_off)} (read once; move any fact into its row): '
          f'{", ".join(copier.notes_left_off)}')
    for warning in copier.warnings:
        print(f'warning: {warning}', file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
