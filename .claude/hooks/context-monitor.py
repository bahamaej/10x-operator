#!/usr/bin/env python3
"""Status line: how full the context is, plus the folder and git branch.

Claude Code runs this after each assistant message and passes session data as
JSON on stdin; the first line printed becomes the status line. It also writes a
small bridge file to the system temp folder, `kit-hooks/ctx-<session id>.json`,
which context-warning.py reads to tell the model when the context is nearly full.

Example line:  [Opus] ██████▁▁ 74% context · my-business · main

Fails open: any error prints nothing.
"""

import json
import os
import subprocess
import time
from pathlib import Path
from typing import Any, Dict, Optional

import hooklib

SEGMENTS = 8


def used_percent(data: Dict[str, Any]) -> Optional[float]:
    cw = data.get("context_window") or {}
    if not isinstance(cw, dict):
        return None
    pct = cw.get("used_percentage")
    if isinstance(pct, (int, float)):
        return float(pct)
    size = cw.get("context_window_size")
    usage = cw.get("current_usage")
    if isinstance(size, int) and size > 0 and isinstance(usage, dict):
        tokens = sum(v for v in usage.values() if isinstance(v, int))
        if tokens > 0:
            return min(100.0, tokens * 100.0 / size)
    return None


def write_bridge(session_id: str, pct: float) -> None:
    sid = hooklib.safe_id(session_id)
    if not sid:
        return
    path = hooklib.state_dir() / f"ctx-{sid}.json"
    tmp = path.with_suffix(".tmp")
    if not hooklib.write_marker(tmp, json.dumps({"timestamp": int(time.time()), "used_pct": round(pct, 1)})):
        return
    # os.replace swaps the name itself and never follows a link at the target.
    os.replace(str(tmp), str(path))


def branch(cwd: str) -> str:
    try:
        out = subprocess.run(
            ["git", "-C", cwd, "branch", "--show-current"],
            capture_output=True, text=True, timeout=1,
        )
        return out.stdout.strip() if out.returncode == 0 else ""
    except Exception:
        return ""


def main() -> None:
    data = hooklib.read_input()
    if not data:
        return
    model = str((data.get("model") or {}).get("display_name") or "Claude")
    ws = data.get("workspace") or {}
    cwd = str(ws.get("current_dir") or data.get("cwd") or os.getcwd())

    pct = used_percent(data)
    if pct is not None:
        try:
            write_bridge(str(data.get("session_id") or ""), pct)
        except Exception:
            pass
        filled = max(0, min(SEGMENTS, int(pct / 100 * SEGMENTS)))
        color = "\033[31m" if pct >= 85 else "\033[33m" if pct >= 60 else "\033[32m"
        ctx = f"{color}{'█' * filled}{'▁' * (SEGMENTS - filled)}\033[0m {pct:.0f}% context"
    else:
        ctx = "context not measured yet"

    bits = [f"[{model}] {ctx}", Path(cwd).name or cwd]
    b = branch(cwd)
    if b:
        bits.append(b)
    print(" · ".join(bits))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
