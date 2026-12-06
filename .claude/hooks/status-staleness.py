#!/usr/bin/env python3
"""Stop hook: notice a project or client folder that changed without its STATUS.md.

When this session made three or more edits inside one folder under
business/projects/ or business/clients/ and touched no STATUS.md in that folder,
the hook adds one informational line for the model. The model decides whether
anything needs recording. Edits are read from the session's own transcript.

Says it once per session at most, and never while a Stop hook continuation is
already running. It never writes STATUS.md itself.

Fails open: any error prints nothing.
"""

import os
from pathlib import Path
from typing import Dict, Optional, Set, Tuple

import hooklib

EDIT_THRESHOLD = 3
AREAS = (("business", "projects"), ("business", "clients"))


def folder_of(f: Path, root: Path) -> Optional[Tuple[str, ...]]:
    """('business', 'projects', '<name>') for a file inside one, else None."""
    try:
        parts = f.resolve().relative_to(root).parts
    except Exception:
        return None
    if len(parts) >= 4 and tuple(parts[:2]) in AREAS:
        return tuple(parts[:3])
    return None


def main() -> None:
    data = hooklib.read_input()
    if data.get("stop_hook_active"):
        return
    sid = hooklib.safe_id(str(data.get("session_id") or ""))
    if not sid:
        return
    marker = hooklib.state_dir() / f"staleness-{sid}"
    if marker.exists() or os.path.islink(str(marker)):
        return
    root = hooklib.repo_root().resolve()
    path = hooklib.transcript_path(data, root)
    if path is None:
        return

    edits: Dict[Tuple[str, ...], int] = {}
    status_touched: Set[Tuple[str, ...]] = set()
    for f in hooklib.file_writes(path, root):
        folder = folder_of(f, root)
        if folder is None:
            continue
        if f.name.lower() == "status.md":
            status_touched.add(folder)
        else:
            edits[folder] = edits.get(folder, 0) + 1

    stale = [(k, n) for k, n in sorted(edits.items()) if n >= EDIT_THRESHOLD and k not in status_touched]
    if not stale:
        return
    where = ", ".join(f"{'/'.join(k)} ({n} edits)" for k, n in stale)
    if not hooklib.write_marker(marker, ""):
        return
    hooklib.add_context(
        "Stop",
        f"This session changed {where} and no STATUS.md there. If a milestone "
        "finished or a fact arrived from outside, that folder's STATUS.md is where "
        "it is recorded; if not, nothing is needed.",
    )


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
