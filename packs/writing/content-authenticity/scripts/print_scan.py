#!/usr/bin/env python3
"""
Printed-Content Scan
--------------------
Flags content a folder's own rulings say must never print (a supplier's tax
note, season totals, an hourly rate, a name), in a file's visible text, its
metadata and its filename. A rule written into a pattern file is caught by
this script at release, and on every save where a save hook runs it; no
reviewer pass is needed to catch it.

Pattern files are named `print-patterns.txt` (the PATTERN_FILE constant) and
sit in the folder whose files they govern. Every pattern file from the scanned
file's folder up to the repository root applies, so a file at a client's top
folder covers each piece inside it.

Pattern file format, one rule per line, `#` starts a comment line:
    reason :: regex [:: path-glob]
The regex is matched case-insensitively. The optional path-glob (fnmatch,
against the file's path) limits a rule to some files, for example
`*proposal*` for a rule about proposals only.

What is scanned:
    .pdf        text from `pdftotext`, metadata from `pdfinfo` (poppler tools;
                only PDFs need them)
    .html/.htm  visible text, plus the title, meta content and image alt text
    .md/.txt    the text, with HTML comments (row markers) removed
    any file    its filename

Importable by a save hook (`scan_path`), and run directly at release:
    python3 print_scan.py FILE [FILE ...]
    python3 print_scan.py FILE --patterns path/to/print-patterns.txt
Exit 1 on any hit, 0 when clean, 2 on a read or extraction error.
"""

import argparse
import fnmatch
import re
import subprocess
import sys
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import List, Optional, Tuple

PATTERN_FILE = 'print-patterns.txt'


@dataclass
class Rule:
    reason: str
    regex: 're.Pattern[str]'
    glob: Optional[str]
    source: Path


@dataclass
class Hit:
    path: Path
    where: str          # visible, metadata, filename
    line: int
    reason: str
    snippet: str


def repo_root(start: Path) -> Optional[Path]:
    for d in [start] + list(start.parents):
        if (d / '.git').exists():
            return d
    return None


def pattern_files(path: Path) -> List[Path]:
    """Every pattern file from the file's folder up to the repository root, nearest first."""
    folder = path.resolve().parent
    stop = repo_root(folder)
    found = []
    for d in [folder] + list(folder.parents):
        candidate = d / PATTERN_FILE
        if candidate.is_file():
            found.append(candidate)
        if stop is not None and d == stop:
            break
    return found


def load_rules(files: List[Path]) -> List[Rule]:
    rules = []
    for f in files:
        for raw in f.read_text(encoding='utf-8').splitlines():
            line = raw.strip()
            if not line or line.startswith('#'):
                continue
            parts = [p.strip() for p in line.split(' :: ')]
            if len(parts) < 2:
                continue
            reason, regex = parts[0], parts[1]
            glob = parts[2] if len(parts) > 2 and parts[2] else None
            rules.append(Rule(reason, re.compile(regex, re.IGNORECASE), glob, f))
    return rules


class _Visible(HTMLParser):
    SKIP = {'script', 'style', 'template', 'svg', 'noscript'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0
        self.in_title = False
        self.text: List[str] = []
        self.meta: List[str] = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self.SKIP:
            self.depth += 1
        if tag == 'title':
            self.in_title = True
        if tag == 'meta' and a.get('content'):
            self.meta.append(a['content'])
        if tag == 'img' and a.get('alt'):
            self.meta.append(a['alt'])

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.depth:
            self.depth -= 1
        if tag == 'title':
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.meta.append(data)
        elif not self.depth:
            self.text.append(data)


def surfaces(path: Path) -> List[Tuple[str, str]]:
    """(where, text) pairs for one file."""
    suffix = path.suffix.lower()
    out = [('filename', path.name)]
    if suffix == '.pdf':
        text = subprocess.run(['pdftotext', '-enc', 'UTF-8', str(path), '-'],
                              capture_output=True, text=True, check=True).stdout
        info = subprocess.run(['pdfinfo', str(path)], capture_output=True, text=True, check=True).stdout
        meta = '\n'.join(l for l in info.splitlines()
                         if l.split(':', 1)[0] in ('Title', 'Subject', 'Keywords', 'Author', 'Creator'))
        out += [('visible', text), ('metadata', meta)]
    elif suffix in ('.html', '.htm'):
        parser = _Visible()
        parser.feed(path.read_text(encoding='utf-8', errors='replace'))
        out += [('visible', ''.join(parser.text)), ('metadata', '\n'.join(parser.meta))]
    elif suffix in ('.md', '.txt'):
        text = path.read_text(encoding='utf-8', errors='replace')
        text = re.sub(r'<!--.*?-->', lambda m: '\n' * m.group(0).count('\n'), text, flags=re.DOTALL)
        out.append(('visible', text))
    return out


def scan_path(path: Path, rules: Optional[List[Rule]] = None) -> List[Hit]:
    """Hits for one file. Rules default to the pattern files up the tree."""
    if rules is None:
        rules = load_rules(pattern_files(path))
    rules = [r for r in rules if r.glob is None or fnmatch.fnmatch(str(path), r.glob)]
    if not rules:
        return []
    hits = []
    for where, text in surfaces(path):
        for n, line in enumerate(text.splitlines(), start=1):
            for rule in rules:
                m = rule.regex.search(line)
                if m:
                    s = re.sub(r'\s+', ' ', line).strip()
                    hits.append(Hit(path, where, n, rule.reason, s if len(s) <= 100 else s[:97] + '...'))
    return hits


def main() -> int:
    parser = argparse.ArgumentParser(
        description='Flag printed content a folder\'s print-patterns.txt bans, in visible text, '
                    'metadata and filenames.')
    parser.add_argument('files', nargs='+', type=Path)
    parser.add_argument('--patterns', type=Path, action='append',
                        help='use this pattern file instead of the ones up the tree; repeatable')
    args = parser.parse_args()

    total = 0
    checked = 0
    for path in args.files:
        try:
            files = args.patterns or pattern_files(path)
            rules = load_rules(files)
            hits = scan_path(path, rules)
        except (OSError, subprocess.CalledProcessError, re.error) as exc:
            print(f'error: {path}: {exc}', file=sys.stderr)
            return 2
        names = ', '.join(str(f) for f in files) or 'none found'
        print(f'print scan: {path.name}; {len(rules)} rules from {names}')
        for h in hits:
            print(f'HIT  {h.where} line {h.line}: {h.reason}: "{h.snippet}"')
        total += len(hits)
        checked += len(rules)
    if not total and not checked:
        print('result: NOTHING CHECKED (no rules were found, so this is not a pass)')
        return 0
    print('result: FAIL' if total else 'result: PASS')
    return 1 if total else 0


if __name__ == '__main__':
    sys.exit(main())
