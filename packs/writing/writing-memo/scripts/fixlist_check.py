#!/usr/bin/env python3
"""
Fix-List Check
--------------
Check a fix list against the writer copy of the register before the writer
sees it. This replaces a checker agent on every fix list.

A fix is one table body row, one bullet item or one paragraph under a `##`
heading. Rows named in a `##` heading count as cited by every fix under it.
Text before the first `##` heading is the preamble (the title and the
counts line) and is checked for row IDs only.

Each row a fix cites must have its current statement written beneath the
fix, one line per row, in this form:

    > C-012: At four weeks, the client sees the numbers: ...

A table row cannot carry lines beneath it, so a table fix that cites rows
is reported until the list is written in block form; `--annotate` does that.

check (default)
    UNKNOWN       a cited ID is not a row in the register
    NO-STATEMENT  a cited row has no statement line beneath its fix
    STALE         a statement line differs from the register's statement
    NO-ROW        a fix states a figure (a digit, $ or %) and cites no row
    Exit 1 when anything is listed, 0 when the list is clean, 2 on a read
    error. NO-ROW items are for the main session to judge: an instruction
    about length can carry a number with no row, a fact cannot.

--annotate OUT
    Writes a copy of the fix list with each cited row's current statement
    beneath its fix, tables rewritten as blocks, so the check passes on
    everything but NO-ROW. Run the check on OUT before it goes out.

Usage:
    python3 fixlist_check.py fix-list-1.md sources.writer.md
    python3 fixlist_check.py fix-list-1.md sources.writer.md --annotate fix-list-1.rows.md
"""

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
from writer_copy import is_separator, is_table_line, parse_rows, split_row  # noqa: E402

ID_TOKEN = re.compile(r'\b([A-Z])-(\d+)\b')
ID_RANGE = re.compile(r'\b([A-Z])-(\d+)\s+(?:to|through|-)\s+\1-(\d+)\b')
STATEMENT_LINE = re.compile(r'^\s*>\s*`?([A-Z]-\d+)`?\s*:\s*(.*)$')
BULLET = re.compile(r'^(\s*)(?:[-*+]|\d+\.)\s+')
HEADING = re.compile(r'^#{1,6}\s')
CODE_SPAN = re.compile(r'`[^`]*`')
FIGURE = re.compile(r'[\d$%]')


def norm(text: str) -> str:
    """Whitespace-collapsed text for comparing statements."""
    return re.sub(r'\s+', ' ', text).strip()


def cited_ids(text: str) -> List[str]:
    """Every row ID a passage names, ranges like Q-001 to Q-004 expanded."""
    ids: List[str] = []
    for m in ID_RANGE.finditer(text):
        prefix, lo, hi = m.group(1), int(m.group(2)), int(m.group(3))
        width = len(m.group(2))
        ids.extend(f'{prefix}-{n:0{width}d}' for n in range(lo, hi + 1))
    for m in ID_TOKEN.finditer(text):
        ids.append(f'{m.group(1)}-{m.group(2)}')
    seen, ordered = set(), []
    for rid in ids:
        if rid not in seen:
            seen.add(rid)
            ordered.append(rid)
    return ordered


def has_figure(text: str) -> bool:
    """A digit, $ or % outside row IDs and code spans."""
    stripped = CODE_SPAN.sub('', ID_TOKEN.sub('', text))
    return bool(FIGURE.search(stripped))


@dataclass
class Fix:
    line: int
    kind: str                      # 'table', 'bullet', 'para'
    text: str
    cells: List[str] = field(default_factory=list)
    header: List[str] = field(default_factory=list)
    statements: Dict[str, str] = field(default_factory=dict)
    statement_lines: Dict[str, int] = field(default_factory=dict)
    section_ids: List[str] = field(default_factory=list)

    @property
    def ids(self) -> List[str]:
        own = cited_ids(self.text)
        return own + [rid for rid in self.section_ids if rid not in own]


@dataclass
class Parsed:
    preamble_ids: List[tuple]      # (line, id)
    fixes: List[Fix]


def parse_fix_list(text: str) -> Parsed:
    lines = text.splitlines()
    preamble_ids = []
    fixes: List[Fix] = []
    in_body = False
    header: Optional[List[str]] = None
    current: Optional[Fix] = None
    section_ids: List[str] = []

    def close():
        nonlocal current
        if current is not None:
            fixes.append(current)
        current = None

    for i, raw in enumerate(lines, start=1):
        line = raw.rstrip()
        if HEADING.match(line) and line.startswith('##'):
            close()
            header = None
            in_body = True
            section_ids = cited_ids(line)
            continue
        if not in_body:
            preamble_ids.extend((i, rid) for rid in cited_ids(line))
            continue
        st = STATEMENT_LINE.match(line)
        if st and fixes or st and current:
            target = current if current is not None else fixes[-1]
            target.statements[st.group(1)] = st.group(2)
            target.statement_lines[st.group(1)] = i
            continue
        if HEADING.match(line):
            close()
            header = None
            continue
        if not line.strip():
            close()
            header = None if not is_table_line(raw) else header
            continue
        if is_table_line(line):
            close()
            if is_separator(line):
                continue
            cells = split_row(line)
            if header is None:
                header = cells
                continue
            fixes.append(Fix(i, 'table', ' '.join(cells), cells=cells, header=header,
                             section_ids=section_ids))
            continue
        header = None
        if BULLET.match(line):
            close()
            current = Fix(i, 'bullet', line, section_ids=section_ids)
            continue
        if current is not None:
            current.text += ' ' + line.strip()
            continue
        current = Fix(i, 'para', line, section_ids=section_ids)
    close()
    return Parsed(preamble_ids, fixes)


def load_register(path: Path) -> Dict[str, str]:
    rows = {}
    for _, table, cells in parse_rows(path.read_text(encoding='utf-8')):
        rid = table.cell(cells, 'id')
        if rid:
            rows[rid] = table.cell(cells, 'statement')
    return rows


def check(parsed: Parsed, register: Dict[str, str], reg_name: str) -> List[str]:
    out = []
    for lineno, rid in parsed.preamble_ids:
        if rid not in register:
            out.append(f'UNKNOWN      line {lineno}: {rid} is not a row in {reg_name}')
    for fix in parsed.fixes:
        ids = fix.ids
        missing = []
        for rid in ids:
            if rid not in register:
                out.append(f'UNKNOWN      line {fix.line}: {rid} is not a row in {reg_name}')
                continue
            if rid not in fix.statements:
                missing.append(rid)
            elif norm(fix.statements[rid]) != norm(register[rid]):
                out.append(f'STALE        line {fix.statement_lines[rid]}: {rid} statement differs from {reg_name}')
        if missing:
            where = ' (table row; write it as a block)' if fix.kind == 'table' else ''
            out.append(f'NO-STATEMENT line {fix.line}: {", ".join(missing)} cited with no statement beneath{where}')
        if not ids and has_figure(fix.text):
            snippet = norm(fix.text)
            snippet = snippet if len(snippet) <= 90 else snippet[:87] + '...'
            out.append(f'NO-ROW       line {fix.line}: figure with no row: "{snippet}"')
    return out


def annotate(text: str, register: Dict[str, str]) -> str:
    """Rewrite the fix list with each cited row's statement beneath its fix."""
    parsed = parse_fix_list(text)
    by_line = {f.line: f for f in parsed.fixes}
    lines = text.splitlines()
    out: List[str] = []
    i = 0
    pending: Optional[Fix] = None

    def statements_for(fix: Fix, indent: str) -> List[str]:
        return [f'{indent}> {rid}: {register.get(rid, "[no such row in the register]")}' for rid in fix.ids]

    def flush(indent: str = ''):
        nonlocal pending
        if pending is not None and pending.ids:
            out.extend(statements_for(pending, indent))
        pending = None

    while i < len(lines):
        raw = lines[i]
        lineno = i + 1
        if STATEMENT_LINE.match(raw):
            i += 1                 # old statement lines are rewritten fresh
            continue
        fix = by_line.get(lineno)
        if fix is not None and fix.kind == 'table':
            flush()
            label_cells = [(h, c) for h, c in zip(fix.header, fix.cells) if c]
            out.append('- ' + ' · '.join(f'**{h}:** {c}' for h, c in label_cells))
            out.extend(statements_for(fix, '  '))
            i += 1
            continue
        if is_table_line(raw):
            # header or separator of a table whose rows become blocks
            nxt = [by_line.get(n) for n in range(lineno, min(lineno + 3, len(lines) + 1))]
            if any(f is not None and f.kind == 'table' for f in nxt):
                i += 1
                continue
        if fix is not None:
            flush('  ' if pending is not None and pending.kind == 'bullet' else '')
            pending = fix
            out.append(raw)
            i += 1
            continue
        if not raw.strip() or HEADING.match(raw):
            flush('  ' if pending is not None and pending.kind == 'bullet' else '')
        out.append(raw)
        i += 1
    flush('  ' if pending is not None and pending.kind == 'bullet' else '')
    return '\n'.join(out) + '\n'


def main() -> int:
    parser = argparse.ArgumentParser(
        description='Check a fix list against the register writer copy: cited rows exist, '
                    'each fix carries its rows\' statements beneath it, figures without a row are listed.')
    parser.add_argument('fix_list', type=Path)
    parser.add_argument('sources', type=Path, help='the register writer copy, normally sources.writer.md')
    parser.add_argument('--annotate', type=Path, metavar='OUT',
                        help='write a copy with each cited row\'s statement beneath its fix')
    args = parser.parse_args()

    try:
        text = args.fix_list.read_text(encoding='utf-8')
        register = load_register(args.sources)
    except OSError as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 2

    if args.annotate:
        args.annotate.write_text(annotate(text, register), encoding='utf-8')
        print(f'wrote {args.annotate}; run the check on it before it goes out')
        return 0

    parsed = parse_fix_list(text)
    cited = {rid for f in parsed.fixes for rid in f.ids} | {rid for _, rid in parsed.preamble_ids}
    print(f'fix list: {args.fix_list.name}; {len(parsed.fixes)} fixes, {len(cited)} rows cited, '
          f'checked against {len(register)} rows in {args.sources.name}')
    findings = check(parsed, register, args.sources.name)
    for line in findings:
        print(line)
    print('result: FAIL' if findings else 'result: PASS')
    return 1 if findings else 0


if __name__ == '__main__':
    sys.exit(main())
