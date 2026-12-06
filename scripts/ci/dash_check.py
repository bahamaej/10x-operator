#!/usr/bin/env python3
"""Dash check: no em dash (U+2014) in any tracked text file. Standard library only;
Python 3.9 and later.

Usage: python scripts/ci/dash_check.py [--root DIR]
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import List

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _common as C  # noqa: E402

EM_DASH = chr(0x2014)


def check(root: Path) -> List[str]:
    out: List[str] = []
    for rel, text in C.text_files(root):
        # Recorded session transcripts calibrate a judge; their text must stay as recorded.
        if rel.startswith("tests/install/fixtures/"):
            continue
        for n, line in enumerate(text.splitlines(), 1):
            if EM_DASH in line:
                out.append("%s:%d: em dash" % (rel, n))
    return out


if __name__ == "__main__":
    sys.exit(C.finish(check(C.parse_root(sys.argv[1:])), "dash_check"))
