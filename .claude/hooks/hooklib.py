"""Shared helpers for the hooks in this folder. Not a hook itself.

Standard library only. Python 3.9 and later. Every helper fails soft: it returns
an empty value instead of raising, so a hook can stay short.
"""

import hashlib
import json
import os
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional

HOOKS_DIR = Path(__file__).resolve().parent
FILE_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}


def repo_root() -> Path:
    """The project folder: CLAUDE_PROJECT_DIR, else two levels above this file."""
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env:
        p = Path(env).expanduser()
        if p.is_dir():
            return p.resolve()
    return HOOKS_DIR.parent.parent


def read_input() -> Dict[str, Any]:
    """The hook's JSON input from stdin, or {} when it is empty or not JSON."""
    try:
        raw = sys.stdin.read()
        data = json.loads(raw) if raw.strip() else {}
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def state_dir() -> Path:
    """Where runtime markers live: the system temp folder, never the repo."""
    d = Path(tempfile.gettempdir()) / "kit-hooks"
    d.mkdir(parents=True, exist_ok=True)
    return d


def safe_id(value: str) -> str:
    """A session id reduced to characters that are safe in a file name."""
    cleaned = "".join(c for c in str(value) if c.isalnum() or c in "-_")
    return cleaned[:80]


def project_key(root: Path) -> str:
    return hashlib.sha1(str(root).encode("utf-8")).hexdigest()[:12]


def print_json(obj: Dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(obj) + "\n")


def add_context(event: str, text: str) -> None:
    """Hand text to the model through hookSpecificOutput.additionalContext."""
    print_json({"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}})


def rel(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root).as_posix()
    except Exception:
        return str(path)


# ---------------------------------------------------------------------------
# Transcript access, built on the kit's shipped parser
# ---------------------------------------------------------------------------

def load_parser(root: Optional[Path] = None):
    """Import session-intelligence/scripts/parse_transcript.py, or None."""
    root = root or repo_root()
    scripts = root / ".claude" / "skills" / "session-intelligence" / "scripts"
    if not (scripts / "parse_transcript.py").is_file():
        return None
    if str(scripts) not in sys.path:
        sys.path.insert(0, str(scripts))
    try:
        import parse_transcript  # type: ignore
        return parse_transcript
    except Exception:
        return None


def transcript_path(payload: Dict[str, Any], root: Optional[Path] = None) -> Optional[Path]:
    """The session transcript named in the hook input, if the file exists."""
    tp = payload.get("transcript_path")
    if isinstance(tp, str) and tp:
        p = Path(tp).expanduser()
        if p.is_file():
            return p
    sid = payload.get("session_id")
    pt = load_parser(root)
    if pt is not None and isinstance(sid, str) and sid:
        try:
            found = pt.resolve_transcript(sid)
            if found and Path(found).is_file():
                return Path(found)
        except Exception:
            return None
    return None


def _tool_uses(path: Path) -> Iterator[Dict[str, Any]]:
    """Every tool_use block in a transcript, oldest first. Fast: only lines that
    mention a tool use are decoded."""
    try:
        fh = path.open("r", encoding="utf-8", errors="replace")
    except Exception:
        return
    with fh:
        for line in fh:
            if '"tool_use"' not in line:
                continue
            try:
                entry = json.loads(line)
            except Exception:
                continue
            if entry.get("type") != "assistant":
                continue
            content = (entry.get("message") or {}).get("content")
            if not isinstance(content, list):
                continue
            for block in content:
                if isinstance(block, dict) and block.get("type") == "tool_use":
                    yield block


def file_writes(path: Path, root: Optional[Path] = None) -> List[Path]:
    """Files written or edited in this transcript, in order (repeats kept).

    Uses the parser's own tool classification when it is available, so the kit
    has one definition of a file write.
    """
    pt = load_parser(root)
    out: List[Path] = []
    for block in _tool_uses(path):
        name = block.get("name") or ""
        tin = block.get("input") or {}
        if not isinstance(tin, dict):
            continue
        is_write = name in FILE_TOOLS
        if pt is not None:
            try:
                is_write = pt.classify_tool(name, tin)[0] == "file_write" or name == "MultiEdit"
            except Exception:
                pass
        if not is_write:
            continue
        f = tin.get("file_path") or tin.get("notebook_path")
        if isinstance(f, str) and f:
            out.append(Path(f).expanduser())
    return out


def open_todos(path: Path) -> List[str]:
    """Items not marked completed in the last todo list the session wrote."""
    last: List[Any] = []
    for block in _tool_uses(path):
        if block.get("name") == "TodoWrite":
            todos = (block.get("input") or {}).get("todos")
            if isinstance(todos, list):
                last = todos
    items = []
    for t in last:
        if isinstance(t, dict) and t.get("status") != "completed":
            text = str(t.get("content") or "").strip()
            if text:
                items.append(text)
    return items
