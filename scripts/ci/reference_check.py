#!/usr/bin/env python3
"""Stale-reference check. Standard library only; Python 3.9 and later.

Every backticked repo-relative path in a tracked `.md` file that starts with `.claude/`,
`packs/`, `docs/`, `scripts/`, `kit/`, `templates/`, `examples/` or `tests/` must exist.

Allowances:
  - `.claude/skills/<skill>/...` resolves to `packs/*/<skill>/...` (a pack skill is
    copied into `.claude/skills/` when its pack is on); `.claude/agents/<file>` resolves
    to `packs/*/agents/<file>` the same way.
  - Paths with a placeholder (`<`, `{`, `*`, `$`, `...`) are skipped.
  - Paths git ignores (runtime files such as kit/state.json) are skipped.
  - Text inside code fences is skipped; only inline backticks count.
  - A trailing `:line`, `#anchor` or `/` is dropped before the check; when a backtick
    holds a command (`scripts/kit.py verify`), the first word is the path.

Usage: python scripts/ci/reference_check.py [--root DIR]
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from typing import List, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _common as C  # noqa: E402

PREFIXES = (".claude/", "packs/", "docs/", "scripts/", "kit/", "templates/", "examples/", "tests/")
TICKS = re.compile(r"`([^`\n]+)`")
# Files a person creates in their own copy. They are never in the kit, so they are not missing.
PERSON_FILES = (".claude/settings.local.json", "kit/state.json")
SKIP_CHARS = ("<", "{", "[", "*", "$", "...", "…")


def candidate(token: str) -> str:
    token = token.strip().split()[0] if token.strip() else ""
    token = token.rstrip(".,;:)")
    token = token.split("#", 1)[0]
    token = re.sub(r":\d+(-\d+)?$", "", token)
    return token.rstrip("/")


def exists(root: Path, path: str) -> bool:
    if path in PERSON_FILES or path.startswith("kit/backups"):
        return True
    if (root / path).exists():
        return True
    parts = path.split("/")
    if len(parts) >= 3 and parts[0] == ".claude" and parts[1] == "skills":
        rest = "/".join(parts[2:])
        if any(root.glob("packs/*/" + rest)):
            return True
    if len(parts) >= 3 and parts[0] == ".claude" and parts[1] == "agents":
        if any(root.glob("packs/*/agents/" + "/".join(parts[2:]))):
            return True
    return False


def ignored(root: Path, paths: List[str]) -> set:
    if not paths:
        return set()
    try:
        out = subprocess.run(
            ["git", "-C", str(root), "check-ignore", "--stdin"],
            input="\n".join(paths), capture_output=True, text=True,
        ).stdout
        return set(out.split("\n"))
    except OSError:
        return set()


def check(root: Path) -> List[str]:
    missing: List[Tuple[str, int, str]] = []
    for rel, text in C.text_files(root, (".md",)):
        for n, line in C.md_lines_outside_fences(text):
            for m in TICKS.finditer(line):
                tok = m.group(1)
                if not tok.strip().startswith(PREFIXES) or any(c in tok for c in SKIP_CHARS):
                    continue
                path = candidate(tok)
                if not path.startswith(PREFIXES) or "\\" in path:
                    continue
                near = any((root / d / path).exists() for d in Path(rel).parents)
                if not near and not exists(root, path):
                    missing.append((rel, n, path))
    skip = ignored(root, sorted({p for _, _, p in missing}))
    return ["%s:%d: path does not exist: %s" % (r, n, p) for r, n, p in missing if p not in skip]


if __name__ == "__main__":
    sys.exit(C.finish(check(C.parse_root(sys.argv[1:])), "reference_check"))
