"""Shared helpers for the CI checks. Standard library only; Python 3.9 and later.

Every check prints one line per finding as `path:line: what` and exits 0 on
pass, 1 on fail. Paths are relative to the repo root with forward slashes.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from typing import Iterator, List, Optional

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv"}
MAX_BYTES = 2_000_000
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".ico", ".pdf", ".mp4", ".mov", ".zip", ".woff", ".woff2", ".ttf"}


def default_root() -> Path:
    return Path(__file__).resolve().parents[2]


def parse_root(argv: List[str]) -> Path:
    """Return the repo root: `--root DIR` if given, else two levels above this file."""
    if "--root" in argv:
        i = argv.index("--root")
        return Path(argv[i + 1]).resolve()
    return default_root()


def tracked_files(root: Path) -> List[str]:
    """Tracked plus untracked-not-ignored files (so a local run sees new files too).

    Falls back to walking the folder when it is not a git checkout.
    """
    try:
        out = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            capture_output=True, check=True,
        ).stdout.decode("utf-8", "replace")
        names = [n for n in out.split("\0") if n]
        return sorted(n for n in names if (root / n).is_file())
    except (OSError, subprocess.CalledProcessError):
        found = []
        for p in root.rglob("*"):
            rel = p.relative_to(root)
            if any(part in SKIP_DIRS for part in rel.parts):
                continue
            if p.is_file():
                found.append(rel.as_posix())
        return sorted(found)


def read_text(path: Path) -> Optional[str]:
    """File text, or None when it looks binary or too large."""
    try:
        if path.stat().st_size > MAX_BYTES:
            return None
        data = path.read_bytes()
    except OSError:
        return None
    if b"\0" in data[:8192]:
        return None
    return data.decode("utf-8", "replace")


def text_files(root: Path, suffixes: Optional[tuple] = None) -> Iterator[tuple]:
    """Yield (relative path, text) for tracked text files, optionally by suffix."""
    for rel in tracked_files(root):
        if suffixes and not rel.lower().endswith(suffixes):
            continue
        text = read_text(root / rel)
        if text is not None:
            yield rel, text


def md_lines_outside_fences(text: str) -> Iterator[tuple]:
    """Yield (line number, line) for markdown lines that are not inside a code fence."""
    fence = None
    for n, line in enumerate(text.splitlines(), 1):
        s = line.lstrip()
        if s.startswith("```") or s.startswith("~~~"):
            mark = s[:3]
            if fence is None:
                fence = mark
            elif fence == mark:
                fence = None
            continue
        if fence is None:
            yield n, line


def finish(findings: List[str], label: str) -> int:
    for f in findings:
        print(f)
    if findings:
        print("%s: %d finding(s)" % (label, len(findings)), file=sys.stderr)
        return 1
    print("%s: ok" % label)
    return 0
