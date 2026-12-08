#!/usr/bin/env python3
"""Pointer check: nothing the assistant reads points the person at the kit's makers.

The kit's skills, agents, rules, setup files, starter files and guide pages never send
the person to an offer, a booking page, a community or a brand. Provenance pages may
name where the kit came from: README.md, SUPPORT.md, CONTRIBUTING.md, ATTRIBUTIONS.md,
CHANGELOG.md, docs/keeping-current.md. Scripts, tests and CI files are not read as
instructions and are not checked.

The consulting brand's name is not listed here: the leak check blocks it everywhere
by hash, so this public file does not spell it out.

Usage: python scripts/ci/pointer_check.py [--root DIR]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import List

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _common as C  # noqa: E402

PROVENANCE = {
    "README.md", "SUPPORT.md", "CONTRIBUTING.md", "ATTRIBUTIONS.md", "CHANGELOG.md",
    "docs/keeping-current.md",
}
NOT_READ = ("scripts/", "tests/", ".github/")

BLOCKED = [
    ("the source brand", re.compile(r"live\s*your\s*hobby|\blyh\b", re.I)),
    ("the community", re.compile(r"\bskool\b", re.I)),
    ("the founder's name", re.compile(r"\beric\s+lopez\b", re.I)),
    ("an offer to hire the makers", re.compile(r"\b(?:work\s+with\s+us|hire\s+us)\b", re.I)),
]


def assistant_reads(rel: str) -> bool:
    if rel in PROVENANCE or rel.startswith(NOT_READ):
        return False
    return rel.lower().endswith((".md", ".json", ".txt", ".yml", ".yaml"))


def check(root: Path) -> List[str]:
    out: List[str] = []
    for rel, text in C.text_files(root):
        if not assistant_reads(rel):
            continue
        for n, line in enumerate(text.splitlines(), 1):
            for what, pat in BLOCKED:
                if pat.search(line):
                    out.append("%s:%d: points to %s" % (rel, n, what))
    return out


if __name__ == "__main__":
    sys.exit(C.finish(check(C.parse_root(sys.argv[1:])), "pointer_check"))
