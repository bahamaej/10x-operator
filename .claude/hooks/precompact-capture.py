#!/usr/bin/env python3
"""PreCompact hook: save a stub handoff before the context is compacted.

Compaction replaces the conversation with a summary, and detail can be lost. Just
before that happens, this hook reads the session's own transcript and writes
`knowledge/handoffs/<date>-<time>-auto.md` with:
  - the person's recent requests,
  - the files changed in this session,
  - anything that looked like an open task (unfinished todo items, unchecked
    `- [ ]` lines or "Next step" lines in the assistant's recent replies).

One stub per session: a second compaction in the same session writes nothing new.
The stub is a starting point; a real handoff written by the session-handoff skill
is better and sorts beside it.

PreCompact stdout is read as guidance for the compaction summary, so the only
output is one line naming the stub's path.

Fails open: any error writes nothing and prints nothing.
"""

import re
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

import hooklib

MAX_REQUESTS = 8
MAX_FILES = 25
MAX_TASKS = 12
TASK_LINE = re.compile(r"^\s*(?:[-*]\s*\[ \]\s+|(?:next steps?|todo|still open)\s*[:\-]\s*)(.+)$", re.IGNORECASE)


def already_saved(hdir: Path, sid: str) -> bool:
    tag = f"session_id: {sid}"
    for f in hdir.glob("*-auto.md"):
        try:
            with f.open(encoding="utf-8", errors="replace") as fh:
                head = "".join(fh.readline() for _ in range(8))
            if tag in head:
                return True
        except Exception:
            continue
    return False


REMINDER = re.compile(r"<system-reminder>.*?</system-reminder>", re.DOTALL)


def person_text(text: str) -> str:
    """The person's own words: tool and system notices (tagged text) dropped."""
    text = REMINDER.sub("", text).strip()
    if not text or text.startswith(("<", "[Image", "(Re-invocation")) or text.startswith(NOTICES):
        return ""
    return text


# Text Claude Code itself places in the user turn.
NOTICES = (
    "Stop hook feedback:",
    "This session is being continued from a previous conversation",
    "Base directory for this skill:",
    "Caveat: The messages below",
)


def one_line(text: str, limit: int = 300) -> str:
    s = " ".join(str(text).split())
    return s if len(s) <= limit else s[: limit - 3] + "..."


def gather(path: Path, root: Path) -> Dict[str, List[str]]:
    requests: List[str] = []
    replies: List[str] = []
    pt = hooklib.load_parser(root)
    if pt is not None:
        try:
            events, _meta = pt.parse_transcript(path)
        except Exception:
            events = []
        for e in events:
            if e.get("type") == "user_request":
                text = person_text(str(e.get("text") or ""))
                if text:
                    requests.append(one_line(text))
            elif e.get("type") == "orchestrator_response" and e.get("text"):
                replies.append(str(e["text"]))

    files: List[str] = []
    for f in hooklib.file_writes(path, root):
        r = hooklib.rel(f, root)
        if r in files:
            files.remove(r)
        files.append(r)

    tasks: List[str] = list(hooklib.open_todos(path))
    for reply in replies[-3:]:
        for line in reply.splitlines():
            m = TASK_LINE.match(line)
            if m:
                item = one_line(m.group(1), 200)
                if item not in tasks:
                    tasks.append(item)

    return {
        "requests": requests[-MAX_REQUESTS:],
        "files": files[-MAX_FILES:],
        "tasks": tasks[-MAX_TASKS:],
    }


def render(sid: str, trigger: str, now: datetime, g: Dict[str, List[str]]) -> str:
    def section(title: str, items: List[str], empty: str) -> List[str]:
        return [f"## {title}", ""] + ([f"- {i}" for i in items] if items else [empty]) + [""]

    out = [
        "---",
        "type: auto-handoff",
        f"session_id: {sid}",
        f"saved: {now.strftime('%Y-%m-%d %H:%M')}",
        f"trigger: {trigger}",
        "---",
        "",
        f"# Auto handoff, {now.strftime('%Y-%m-%d %H:%M')}",
        "",
        "Saved from the transcript just before the context was compacted. It lists "
        "what was asked and what changed; it does not say what was decided. Check the "
        "files before relying on it.",
        "",
    ]
    out += section("Recent requests", g["requests"], "(none found)")
    out += section("Files changed this session", g["files"], "(none)")
    out += section("Looked like open tasks", g["tasks"], "(none found)")
    return "\n".join(out)


def main() -> None:
    data: Dict[str, Any] = hooklib.read_input()
    sid = hooklib.safe_id(str(data.get("session_id") or ""))
    if not sid:
        return
    root = hooklib.repo_root()
    path = hooklib.transcript_path(data, root)
    if path is None:
        return
    hdir = root / "knowledge" / "handoffs"
    hdir.mkdir(parents=True, exist_ok=True)
    if already_saved(hdir, sid):
        return

    g = gather(path, root)
    if not any(g.values()):
        return
    now = datetime.now()
    target = hdir / f"{now.strftime('%Y-%m-%d-%H%M')}-auto.md"
    if target.exists():
        target = hdir / f"{now.strftime('%Y-%m-%d-%H%M%S')}-auto.md"
    if target.exists():
        return
    text = render(sid, str(data.get("trigger") or "auto"), now, g)
    with target.open("x", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"A stub handoff for this session was saved at knowledge/handoffs/{target.name}.")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
