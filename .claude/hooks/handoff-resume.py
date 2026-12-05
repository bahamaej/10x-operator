#!/usr/bin/env python3
"""SessionEnd and SessionStart hook: carry a handoff across /clear.

The usual flow: the session writes a handoff to knowledge/handoffs/, then the
person types /clear to continue from it in a fresh conversation.

  - At SessionEnd with reason "clear", this hook reads the ending session's own
    transcript for the last file it wrote under knowledge/handoffs/. If there is
    one, it leaves a marker in the system temp folder, keyed by that session id,
    plus a short-lived pointer for this project.
  - At SessionStart with source "clear", it looks for a marker under the new
    session's id first, then for this project's pointer if it is under two
    minutes old (Claude Code may give the cleared conversation a new session id).
    It names the handoff once and deletes the markers.

A later, unrelated /clear finds nothing and starts clean. Markers older than six
hours are swept away.

Fails open: any error prints nothing.
"""

import json
import time
from pathlib import Path
from typing import Any, Dict, Optional

import hooklib

POINTER_MAX_AGE = 120        # seconds between the old session ending and the new one starting
MARKER_MAX_AGE = 6 * 60 * 60


def sweep(d: Path) -> None:
    for f in d.glob("handoff-*.json"):
        try:
            if time.time() - f.stat().st_mtime > MARKER_MAX_AGE:
                f.unlink()
        except Exception:
            pass


def on_end(data: Dict[str, Any], root: Path, d: Path) -> None:
    if data.get("reason") != "clear":
        return
    sid = hooklib.safe_id(str(data.get("session_id") or ""))
    path = hooklib.transcript_path(data, root)
    if not sid or path is None:
        return
    hdir = (root / "knowledge" / "handoffs").resolve()
    saved: Optional[Path] = None
    for f in hooklib.file_writes(path, root):
        try:
            p = f.resolve()
            if p.parent == hdir and p.suffix == ".md" and p.is_file():
                saved = p
        except Exception:
            continue
    if saved is None:
        return
    record = json.dumps({"handoff": str(saved), "session_id": sid, "at": time.time()})
    (d / f"handoff-{sid}.json").write_text(record, encoding="utf-8")
    (d / f"handoff-project-{hooklib.project_key(root)}.json").write_text(record, encoding="utf-8")


def read(path: Path, max_age: float) -> Optional[Dict[str, Any]]:
    try:
        rec = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None
    if time.time() - float(rec.get("at") or 0) > max_age:
        return None
    if not Path(str(rec.get("handoff") or "")).is_file():
        return None
    return rec


def on_start(data: Dict[str, Any], root: Path, d: Path) -> None:
    if data.get("source") != "clear":
        return
    sid = hooklib.safe_id(str(data.get("session_id") or ""))
    own = d / f"handoff-{sid}.json" if sid else None
    pointer = d / f"handoff-project-{hooklib.project_key(root)}.json"
    rec = read(own, MARKER_MAX_AGE) if own is not None and own.is_file() else None
    if rec is None and pointer.is_file():
        rec = read(pointer, POINTER_MAX_AGE)
    for f in (own, pointer):
        try:
            if f is not None and f.is_file():
                f.unlink()
        except Exception:
            pass
    if rec is None:
        return
    try:
        (d / f"handoff-{rec.get('session_id')}.json").unlink()
    except Exception:
        pass
    shown = hooklib.rel(Path(rec["handoff"]), root)
    minutes = int((time.time() - float(rec["at"])) / 60)
    print(
        f"Before the /clear, the previous conversation saved a handoff {minutes} min ago: "
        f"{shown}. It records where the work stood; reading it picks the work up from there."
    )


def main() -> None:
    data = hooklib.read_input()
    root = hooklib.repo_root()
    d = hooklib.state_dir()
    sweep(d)
    event = data.get("hook_event_name")
    if event == "SessionEnd":
        on_end(data, root, d)
    elif event == "SessionStart":
        on_start(data, root, d)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
