#!/usr/bin/env python3
"""Save-path audit (output dead-end guard).

Scans the files an agent treats as instructions:
  - .claude/agents/**
  - .claude/skills/**/SKILL.md

for save destinations (e.g. "save ... to `knowledge/summaries/daily/YYYY-MM-DD.md`")
whose target DIRECTORY does not exist in the repo. This is the failure described
in .claude/rules/quality-checks.md as Registration-vs-Resource-Scope: a skill that
tells the agent to write durable output into a folder that was never created sends
that output into the void on a fresh clone.

The originating bug: session-intelligence wrote summaries to logs/summaries/, a
folder that does not exist; the output evaporated instead of persisting.

Exit 0 when every referenced save directory exists, 1 otherwise. Stdlib only.

SCOPE AND FALSE-POSITIVE CONTROL
--------------------------------
To stay low-false-positive, this checker is deliberately narrow:
  - It only inspects backtick-quoted path tokens (real save destinations in these
    files are always written in backticks).
  - It only considers tokens rooted at a known output tree (business/, knowledge/,
    logs/). A passing mention of some other path is ignored.
  - It only fires on lines that carry save/write intent (save, write, output,
    create ... to). Lines that merely mention a path ("search for", "reads the
    optional substrate at") are ignored.
  - It checks the HOME directory only: the first two path segments
    (e.g. business/content, knowledge/summaries). Deeper segments are per-instance
    (a client name, a project slug, a dated leaf) and are created at write time, so
    verifying them would flag illustrative examples as bugs. A path like
    `business/clients/<client>/reports/YYYY-MM-DD_status.md` is verified down to
    `business/clients/` only.

This is a path-existence check on canonical homes, NOT a semantic "is this skill
durable-output?" classifier. It only flags a missing home folder on a save line.
"""

import os
import re
import subprocess
import sys

SCANNED_PREFIXES = (".claude/agents/", ".claude/skills/")

# Output trees a save destination is expected to live under. A backtick token
# rooted at one of these is treated as a save path worth verifying.
OUTPUT_ROOTS = ("business/", "knowledge/", "logs/")

# A path-like token captured from inside backticks.
BACKTICK_PATH = re.compile(r"`([A-Za-z0-9_./<>*\-]+/[A-Za-z0-9_./<>*\-]+)`")

# Save/write intent on the line. Only lines naming a destination to persist to
# are checked; a passing mention of a path (an input substrate, a "search for")
# is not a save dead-end.
SAVE_INTENT = re.compile(
    r"\b(save|saved|saving|write|writes|written|writing|output|outputs|"
    r"persist|store|stored)\b",
    re.IGNORECASE,
)


def repo_root():
    out = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        capture_output=True, text=True, check=True,
    )
    return out.stdout.strip()


def candidate_files(root):
    out = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
        cwd=root, capture_output=True, text=True, check=True,
    )
    for rel in out.stdout.splitlines():
        rel = rel.strip()
        if not rel:
            continue
        if not rel.startswith(SCANNED_PREFIXES):
            continue
        if rel.startswith(".claude/skills/") and not rel.endswith("/SKILL.md"):
            continue
        yield rel


def read_text(path):
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return fh.read()
    except (UnicodeDecodeError, OSError):
        return None


def home_dir(token):
    """Return the canonical home directory of a save token: the first two
    DIRECTORY segments (e.g. knowledge/summaries). A trailing filename segment
    (one containing a dot) is dropped first, so `business/canvas.md` resolves to
    the `business` root, not a phantom `business/canvas.md` directory.

    Returns None when fewer than two directory segments remain (the output root
    itself, e.g. `business/`, is assumed to exist and is not the bug class this
    checker targets). Deeper segments are per-instance and created at write time,
    so they are intentionally not verified."""
    segments = [s for s in token.split("/") if s]
    if segments and "." in segments[-1]:
        segments = segments[:-1]
    if len(segments) < 2:
        return None
    return "/".join(segments[:2])


def main():
    root = repo_root()
    missing = []
    checked = 0
    for rel in candidate_files(root):
        text = read_text(os.path.join(root, rel))
        if text is None:
            continue
        for lineno, line in enumerate(text.splitlines(), start=1):
            if not SAVE_INTENT.search(line):
                continue
            for m in BACKTICK_PATH.finditer(line):
                token = m.group(1)
                if not token.startswith(OUTPUT_ROOTS):
                    continue
                home = home_dir(token)
                if home is None:
                    continue
                checked += 1
                if not os.path.isdir(os.path.join(root, home)):
                    missing.append((rel, lineno, token, home, line.strip()))

    if missing:
        print("SAVE PATH(S) POINT AT A MISSING HOME DIRECTORY:\n")
        for rel, lineno, token, home, line in missing:
            print(f"  {rel}:{lineno}: save target `{token}`")
            print(f"      home directory {home}/  <-- NOT FOUND")
            print(f"      | {line}")
        print(
            f"\n{len(missing)} save path(s) with a missing directory. A skill that "
            "writes durable output into a folder that does not exist loses that "
            "output on a fresh clone. Create the directory (with a .gitkeep) or fix "
            "the path."
        )
        return 1

    print(
        f"audit_save_paths: GREEN ({checked} save path(s) checked, "
        "all target directories present)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
