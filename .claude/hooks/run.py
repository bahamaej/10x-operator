#!/usr/bin/env python3
"""Launcher for every hook in this folder.

Usage (from .claude/settings.json):
    python3 .claude/hooks/run.py <hook-name>

It loads `<hook-name>.py` from this folder and runs it in the same process, so the
hook reads the same stdin Claude Code sent. The launcher always exits 0: an unknown
name, a missing file, an old Python or a crash inside a hook ends quietly and the
session carries on. A hook that denies a tool call does so by printing JSON, never by
its exit code, so nothing is lost by this.

Why one launcher: the registration string in settings.json names one file and one
argument, so it stays the same on every platform. See README.md in this folder for
how the registration works on macOS, Linux and Windows.

Standard library only. Runs on Python 3.9 and later.
"""

import re
import runpy
import sys
from pathlib import Path

HOOKS_DIR = Path(__file__).resolve().parent
# Plain lower-case names only. Rejects paths, dots, and the helper modules.
NAME_RE = re.compile(r"^[a-z][a-z0-9-]{0,63}$")
NOT_HOOKS = {"run", "hooklib"}


def _utf8_streams() -> None:
    """Windows consoles default to a legacy code page and CRLF line ends; hook
    text is UTF-8 with LF line ends on every platform."""
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        try:
            if stream is sys.stdin:
                stream.reconfigure(encoding="utf-8", errors="replace")  # type: ignore[attr-defined]
            else:
                stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")  # type: ignore[attr-defined]
        except Exception:
            pass


def main() -> None:
    if sys.version_info < (3, 9):
        return
    _utf8_streams()
    if len(sys.argv) < 2:
        return
    name = sys.argv[1]
    if not NAME_RE.match(name) or name in NOT_HOOKS:
        return
    script = HOOKS_DIR / f"{name}.py"
    if not script.is_file():
        return
    sys.path.insert(0, str(HOOKS_DIR))
    sys.argv = [str(script)] + sys.argv[2:]
    runpy.run_path(str(script), run_name="__main__")


if __name__ == "__main__":
    try:
        main()
    except BaseException:  # includes SystemExit from inside a hook
        pass
    try:
        sys.stdout.flush()
    except Exception:
        pass
    # os._exit skips interpreter teardown that could raise on a closed pipe.
    import os
    os._exit(0)
