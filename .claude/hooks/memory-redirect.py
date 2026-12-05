#!/usr/bin/env python3
"""PreToolUse hook (Write, Edit, MultiEdit): keep memory inside this project.

Claude Code can keep its own memory under ~/.claude/projects/<project>/memory/.
This project keeps memory in its own files instead (knowledge/MEMORY.md and
business/profile.md), so a write aimed at that folder is denied with a pointer to
the right file. Every other write passes untouched.

Fails open: bad input or any error means no output, and the write goes ahead.
"""

from pathlib import Path

import hooklib

REASON = (
    "This project keeps memory in its own files. Write it to knowledge/MEMORY.md "
    "(one dated line) or to business/profile.md under Standing instructions."
)
TOOLS = {"Write", "Edit", "MultiEdit"}


def is_outside_memory(target: str, cwd: str, root: Path) -> bool:
    p = Path(target).expanduser()
    if not p.is_absolute():
        p = Path(cwd or str(root)) / p
    try:
        p = p.resolve()
    except Exception:
        pass
    try:
        p.relative_to(root)
        return False  # inside the repo: not Claude Code's memory folder
    except ValueError:
        pass
    parts = [x.lower() for x in p.parts]
    for i in range(len(parts) - 3):
        if parts[i] == ".claude" and parts[i + 1] == "projects" and parts[i + 3] == "memory":
            return True
    return False


def main() -> None:
    data = hooklib.read_input()
    if data.get("tool_name") not in TOOLS:
        return
    tin = data.get("tool_input") or {}
    target = tin.get("file_path") if isinstance(tin, dict) else None
    if not isinstance(target, str) or not target:
        return
    if not is_outside_memory(target, str(data.get("cwd") or ""), hooklib.repo_root()):
        return
    hooklib.print_json({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": REASON,
        }
    })


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
