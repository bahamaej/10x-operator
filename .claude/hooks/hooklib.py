"""Shared helpers for the hooks in this folder. Not a hook itself.

Standard library only. Python 3.9 and later. Every helper fails soft: it returns
an empty value instead of raising, so a hook can stay short.
"""

import getpass
import hashlib
import json
import os
import re
import stat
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


def _user_tag() -> str:
    """The current user's id on POSIX, the user name on Windows, for a folder name."""
    getuid = getattr(os, "getuid", None)
    if getuid is not None:
        return str(getuid())
    try:
        name = getpass.getuser()
    except Exception:
        name = os.environ.get("USERNAME") or "user"
    cleaned = "".join(c for c in name if c.isalnum() or c in "-_")
    return cleaned[:40] or "user"


def state_dir() -> Path:
    """Where runtime markers live: a per-user folder in the system temp folder,
    never the repo.

    On POSIX the folder is created with mode 0o700 and checked after creation: it
    must be a real directory (not a symbolic link) owned by the current user. Any
    other state raises OSError, which every hook catches and turns into silence.
    """
    d = Path(tempfile.gettempdir()) / f"kit-hooks-{_user_tag()}"
    try:
        os.mkdir(str(d), 0o700)
    except FileExistsError:
        pass
    st = os.lstat(str(d))
    if stat.S_ISLNK(st.st_mode) or not stat.S_ISDIR(st.st_mode):
        raise OSError(f"{d} is not a real directory")
    getuid = getattr(os, "getuid", None)
    if getuid is not None:
        if st.st_uid != getuid():
            raise OSError(f"{d} is owned by another user")
        if st.st_mode & 0o077:
            os.chmod(str(d), 0o700)
    return d


def _is_link(path: Path) -> bool:
    try:
        return stat.S_ISLNK(os.lstat(str(path)).st_mode)
    except FileNotFoundError:
        return False


def marker_exists(path: Path) -> bool:
    """True when a marker file is there and is a regular file, not a link."""
    try:
        return stat.S_ISREG(os.lstat(str(path)).st_mode)
    except OSError:
        return False


def read_marker(path: Path) -> Optional[str]:
    """A marker's text, or None when it is missing, a link or unreadable."""
    try:
        if not marker_exists(path):
            return None
        flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
        fd = os.open(str(path), flags)
        with os.fdopen(fd, "r", encoding="utf-8", errors="replace") as fh:
            return fh.read(1024 * 1024)
    except Exception:
        return None


def write_marker(path: Path, text: str) -> bool:
    """Write a marker (mode 0o600), refusing a path that is a symbolic link."""
    try:
        if _is_link(path):
            return False
        flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, "O_NOFOLLOW", 0)
        fd = os.open(str(path), flags, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        return True
    except Exception:
        return False


SESSION_ID_RE = re.compile(r"^[A-Za-z0-9_-]{1,128}$")


def safe_id(value: Any) -> str:
    """The session id when it matches a strict pattern (letters, digits, dash,
    underscore; 1 to 128 characters), else ''. A hook given '' does nothing."""
    s = value if isinstance(value, str) else ""
    return s if SESSION_ID_RE.match(s) else ""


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
    if isinstance(tp, str) and tp and "\x00" not in tp:
        p = Path(tp).expanduser()
        if p.suffix == ".jsonl" and p.is_file():
            return p
    sid = safe_id(payload.get("session_id"))
    pt = load_parser(root)
    if pt is not None and sid:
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
