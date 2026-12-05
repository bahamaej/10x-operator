#!/usr/bin/env python3
"""
Source Markers
--------------
Check and strip the hidden source markers a writer puts beside each fact.

A marker is an HTML comment naming one or more register row IDs:
    <!-- src: N-012 -->        (standard form)
    <!-- src: N-012, Q-003 --> (several rows)
    <!--N-012-->               (short form, also accepted)

check  Lists every marker ID that is not a row in the given register
       (normally the writer copy) and every [unverified: ...] placeholder
       left in the draft. Exit 1 when any ID is unknown, a marker is
       malformed or a placeholder remains; exit 0 otherwise.
strip  Writes the draft with every source marker removed, for the cold read
       and for release. Warns about any other HTML comment left in the text.

Usage:
    python3 markers.py check DRAFT SOURCES
    python3 markers.py strip DRAFT OUT
"""

import argparse
import re
import sys
from pathlib import Path
from typing import List, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
from writer_copy import register_ids  # noqa: E402

ID_TOKEN = r'[A-Z]-\d+'
# Any comment whose body is "src:" plus IDs, or bare IDs.
MARKER = re.compile(
    r'<!--\s*(?:src\s*:\s*)?(' + ID_TOKEN + r'(?:\s*,\s*' + ID_TOKEN + r')*)\s*-->'
)
# Comments that announce themselves as source markers but do not parse.
LOOSE_MARKER = re.compile(r'<!--\s*src\s*:[^>]*?-->')
ANY_COMMENT = re.compile(r'<!--.*?-->', re.DOTALL)
UNVERIFIED = re.compile(r'\[unverified:[^\]]*\]')


class MarkerChecker:
    """Match draft markers against a register."""

    def __init__(self, draft_text: str, register_text: str):
        self.draft = draft_text
        self.known = set(register_ids(register_text))

    def markers(self) -> List[Tuple[int, str]]:
        """Return (line_number, id) for every ID named in a marker."""
        found = []
        for lineno, line in enumerate(self.draft.splitlines(), start=1):
            for match in MARKER.finditer(line):
                for rid in re.split(r'\s*,\s*', match.group(1)):
                    found.append((lineno, rid))
        return found

    def malformed(self) -> List[Tuple[int, str]]:
        """Return src: comments that do not parse as a list of IDs."""
        bad = []
        for lineno, line in enumerate(self.draft.splitlines(), start=1):
            for match in LOOSE_MARKER.finditer(line):
                if not MARKER.fullmatch(match.group(0)):
                    bad.append((lineno, match.group(0)))
        return bad

    def unknown(self) -> List[Tuple[int, str]]:
        """Return marker IDs that are not rows in the register."""
        return [(n, rid) for n, rid in self.markers() if rid not in self.known]

    def unverified(self) -> List[Tuple[int, str]]:
        """Return [unverified: ...] placeholders still in the draft."""
        hits = []
        for lineno, line in enumerate(self.draft.splitlines(), start=1):
            hits.extend((lineno, m.group(0)) for m in UNVERIFIED.finditer(line))
        return hits


def strip_markers(text: str) -> str:
    """
    Remove every source marker and the space in front of it.

    A line that held nothing but markers is removed entirely.
    """
    out = []
    for line in text.splitlines(keepends=True):
        had_marker = bool(MARKER.search(line))
        stripped = re.sub(r'[ \t]*' + MARKER.pattern, '', line)
        if had_marker and not stripped.strip():
            continue
        out.append(stripped)
    return ''.join(out)


def cmd_check(draft: Path, sources: Path) -> int:
    checker = MarkerChecker(draft.read_text(encoding='utf-8'), sources.read_text(encoding='utf-8'))
    markers = checker.markers()
    unknown = checker.unknown()
    malformed = checker.malformed()
    unverified = checker.unverified()

    print(f'markers: {len(markers)} IDs checked against {len(checker.known)} register rows')
    for lineno, rid in unknown:
        print(f'UNKNOWN  line {lineno}: {rid} is not a row in {sources.name}')
    for lineno, raw in malformed:
        print(f'MALFORMED line {lineno}: {raw}')
    for lineno, raw in unverified:
        print(f'UNVERIFIED line {lineno}: {raw}')
    if unknown or malformed or unverified:
        print('result: FAIL')
        return 1
    print('result: PASS')
    return 0


def cmd_strip(draft: Path, out: Path) -> int:
    text = strip_markers(draft.read_text(encoding='utf-8'))
    out.write_text(text, encoding='utf-8')
    leftover = ANY_COMMENT.findall(text)
    print(f'wrote {out}; source markers left: {len(MARKER.findall(text))}')
    if leftover:
        print(f'warning: {len(leftover)} other HTML comment(s) remain: {leftover}', file=sys.stderr)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description='Check or strip source markers in a draft.')
    sub = parser.add_subparsers(dest='command', required=True)
    p_check = sub.add_parser('check', help='flag marker IDs not in the register')
    p_check.add_argument('draft', type=Path)
    p_check.add_argument('sources', type=Path, help='register to check against (normally sources.writer.md)')
    p_strip = sub.add_parser('strip', help='remove every source marker')
    p_strip.add_argument('draft', type=Path)
    p_strip.add_argument('out', type=Path)
    args = parser.parse_args()

    try:
        if args.command == 'check':
            return cmd_check(args.draft, args.sources)
        return cmd_strip(args.draft, args.out)
    except OSError as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
