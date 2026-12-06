#!/usr/bin/env python3
"""
Held-Limits Scan (report only)
------------------------------
Reports where a piece's text touches a limit the operator chose to hold by an
output check. It REPORTS and never blocks: it always exits 0, no hook calls
it, and nothing schedules it. The checker runs it on the pieces its setup file
names (content-authenticity, Privacy) and files each hit as a FLAG.

The limits live in a plain text file, one per line, `#` starts a comment line:
    reason :: regex [:: path-glob, path-glob, ...]
The regex is matched case-insensitively. The globs (fnmatch, against the
file's absolute path) limit a rule to some files; with none, it applies to
every file. `--all-rules` ignores the globs, for text that sits outside the
folders the globs name (a site repo, a preview's saved text). The default
limits file is `held-limits.txt` beside this script; `--limits` names another.
When the limits file does not exist, the scan says so and exits 0.
`fixtures/held-limits.example.txt` shows the format.

The file is deliberately not named `print-patterns.txt`: that name is read at
release (and by a save hook where one runs), where a hit holds the piece. A
limit moves there only when the operator decides it should block.

Register and QC apparatus (`*.qc.md`, `sources*.md`, `changes.md`) is skipped:
it holds held facts and struck claims on purpose.

Text extraction is shared with print_scan.py (visible text, metadata and the
filename of .md, .txt, .html and .pdf files).

    python3 held_limits_scan.py PATH [PATH ...]      # files or folders
    python3 held_limits_scan.py PATH --limits other.txt --all-rules
"""

import argparse
import fnmatch
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Optional

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from print_scan import surfaces  # noqa: E402

LIMITS_FILE = HERE / 'held-limits.txt'
SUFFIXES = {'.md', '.txt', '.html', '.htm', '.pdf'}
SKIP_NAMES = ('*.qc.md', 'sources*.md', 'changes.md')


@dataclass
class Limit:
    reason: str
    regex: 're.Pattern[str]'
    globs: List[str]


@dataclass
class Hit:
    path: Path
    where: str
    line: int
    reason: str
    snippet: str


def load_limits(path: Path) -> List[Limit]:
    limits = []
    for raw in path.read_text(encoding='utf-8').splitlines():
        line = raw.strip()
        if not line or line.startswith('#'):
            continue
        parts = [p.strip() for p in line.split(' :: ')]
        if len(parts) < 2:
            continue
        globs = [g.strip() for g in parts[2].split(',') if g.strip()] if len(parts) > 2 else []
        limits.append(Limit(parts[0], re.compile(parts[1], re.IGNORECASE), globs))
    return limits


def files_under(paths: Iterable[Path]) -> List[Path]:
    out = []
    for p in paths:
        if p.is_dir():
            out += sorted(f for f in p.rglob('*') if f.is_file() and f.suffix.lower() in SUFFIXES)
        else:
            out.append(p)
    return [f for f in out if not any(fnmatch.fnmatch(f.name, s) for s in SKIP_NAMES)]


def applies(limit: Limit, path: Path, all_rules: bool) -> bool:
    if all_rules or not limit.globs:
        return True
    full = str(path.resolve())
    return any(fnmatch.fnmatch(full, g) for g in limit.globs)


def scan(path: Path, limits: List[Limit], all_rules: bool = False) -> List[Hit]:
    active = [l for l in limits if applies(l, path, all_rules)]
    if not active:
        return []
    hits = []
    for where, text in surfaces(path):
        for n, line in enumerate(text.splitlines(), start=1):
            for limit in active:
                if limit.regex.search(line):
                    s = re.sub(r'\s+', ' ', line).strip()
                    hits.append(Hit(path, where, n, limit.reason, s if len(s) <= 100 else s[:97] + '...'))
    return hits


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description='Report text that touches a held limit. Never blocks.')
    parser.add_argument('paths', nargs='+', type=Path)
    parser.add_argument('--limits', type=Path, default=LIMITS_FILE)
    parser.add_argument('--all-rules', action='store_true', help='apply every limit, ignoring its path globs')
    args = parser.parse_args(argv)

    if not args.limits.is_file():
        print(f'held-limits scan: no limits file at {args.limits}; nothing to report (report only)')
        return 0
    limits = load_limits(args.limits)
    files = files_under(args.paths)
    total = 0
    for path in files:
        try:
            hits = scan(path, limits, args.all_rules)
        except Exception as exc:  # report-only: a read error is reported, never fatal
            print(f'could not read {path}: {exc}')
            continue
        for h in hits:
            print(f'{h.path}: {h.where} line {h.line}: {h.reason}: "{h.snippet}"')
        total += len(hits)
    print(f'held-limits scan: {len(files)} files, {len(limits)} limits from {args.limits.name}, '
          f'{total} hits (report only)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
