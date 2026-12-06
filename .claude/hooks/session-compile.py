#!/usr/bin/env python3
"""SessionEnd hook: compound the session into an owned, in-repo digest.

What it does, at the end of a session:
  - Locates this session's native Claude Code transcript (by the session id on
    stdin, or a transcript_path if one is provided).
  - Parses it with the shipped, deterministic, stdlib `parse_transcript` module
    (no journal substrate, no API, no network) and writes a concise digest into
    `knowledge/summaries/daily/YYYY-MM-DD.md`.

This is the "compound" half of the memory loop: standing work accrues into files
you OWN, in your repo. It deliberately does NOT touch `knowledge/MEMORY.md` (the
lean index stays curated, not auto-grown) and does NOT auto-load anything at
start; that is the SessionStart hook's job.

Fail-open and silent: any error exits 0 so a session is never blocked. Writing a
summary is a convenience, never a requirement.

Stdlib only.
"""

import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import re

MAX_SUMMARY_LINES = 40
SESSION_ID_RE = re.compile(r"^[A-Za-z0-9_-]{1,128}$")


def repo_root() -> Path:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env and Path(env).is_dir():
        return Path(env)
    try:
        out = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            capture_output=True, text=True, timeout=5, check=True,
        )
        return Path(out.stdout.strip())
    except Exception:
        return Path.cwd()


def load_parser(root: Path):
    """Import the shipped transcript parser without hard-coupling to its path."""
    scripts = root / ".claude" / "skills" / "session-intelligence" / "scripts"
    if not (scripts / "parse_transcript.py").is_file():
        return None
    sys.path.insert(0, str(scripts))
    try:
        import parse_transcript as pt  # type: ignore
        return pt
    except Exception:
        return None


def read_stdin():
    try:
        raw = sys.stdin.read()
        return json.loads(raw) if raw.strip() else {}
    except Exception:
        return {}


def digest_date(meta) -> str:
    # Prefer the transcript's own last timestamp; fall back to the local date.
    ts = (meta or {}).get("last_ts") or (meta or {}).get("first_ts")
    if isinstance(ts, str) and ts:
        try:
            return datetime.fromisoformat(ts.replace("Z", "+00:00")).strftime("%Y-%m-%d")
        except Exception:
            pass
    return datetime.now().strftime("%Y-%m-%d")


def main() -> int:
    root = repo_root()
    payload = read_stdin()

    pt = load_parser(root)
    if pt is None:
        return 0

    # Resolve the transcript: an existing .jsonl path first, else a session id
    # that matches a strict pattern (it is used in a file name and a glob).
    tp = payload.get("transcript_path")
    sid_in = payload.get("session_id")
    arg = ""
    if isinstance(tp, str) and tp and "\x00" not in tp:
        p = Path(tp).expanduser()
        if p.suffix == ".jsonl" and p.is_file():
            arg = str(p)
    if not arg and isinstance(sid_in, str) and SESSION_ID_RE.match(sid_in):
        arg = sid_in
    if not arg:
        return 0
    try:
        path = pt.resolve_transcript(str(arg))
    except Exception:
        path = None
    if not path:
        return 0

    try:
        events, meta = pt.parse_transcript(path)
        summary = pt.summarize(events, meta)
    except Exception:
        return 0
    if not summary or not summary.strip():
        return 0

    summary_lines = summary.strip().splitlines()
    if len(summary_lines) > MAX_SUMMARY_LINES:
        summary_lines = summary_lines[:MAX_SUMMARY_LINES] + ["_(truncated; full transcript retained by Claude Code)_"]
    summary = "\n".join(summary_lines)

    sid = str(payload.get("session_id") or (meta or {}).get("session_id") or "")
    if not SESSION_ID_RE.match(sid):
        sid = ""
    sid_short = sid[:8] if sid else "session"
    date = digest_date(meta)

    out_dir = root / "knowledge" / "summaries" / "daily"
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except Exception:
        return 0
    out_file = out_dir / f"{date}.md"

    # Idempotent: skip if this session is already recorded for the day.
    try:
        if out_file.is_file() and sid and sid in out_file.read_text(encoding="utf-8"):
            return 0
    except Exception:
        pass

    block = []
    if not out_file.exists():
        block.append(f"# Daily summary - {date}\n")
        block.append(
            "_Auto-written at session end from the native transcript. Edit, prune, "
            "or promote anything worth keeping into `knowledge/decisions/` or "
            "`knowledge/MEMORY.md`._\n\n"
            "_This file may quote the person's own messages word for word. Read it "
            "before committing, sharing or publishing it._\n"
        )
    block.append(f"\n## Session {sid_short}\n")
    block.append(summary)
    block.append("")

    try:
        with out_file.open("a", encoding="utf-8") as fh:
            fh.write("\n".join(block) + "\n")
    except Exception:
        return 0

    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        # Fail open: never block a session on a summary write.
        sys.exit(0)
