#!/usr/bin/env python3
"""
Create Handoff - Generate a pre-filled handoff document from session state.

Gathers: git branch, recent commits, modified files, and (if available) session
journal data + memory context to scaffold a structured handoff document.

Session-scoped: Only captures activity from the CURRENT session where the data
is available, not the entire repo or other concurrent/previous sessions.

Stdlib-only. Degrades gracefully: if the optional session-journal substrate is
absent (no `logs/sessions/`, no journal helper), the script still produces a
git-aware scaffold from git state alone.

Usage:
    python3 create_handoff.py <task-slug>
    python3 create_handoff.py <task-slug> --session-id <id>
    python3 create_handoff.py <task-slug> --continues-from <previous-handoff.md>

Output: knowledge/handoffs/YYYY-MM-DD-HHMMSS-<slug>.md
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path


def find_project_root() -> Path:
    """Locate the repo root.

    Prefer $CLAUDE_PROJECT_DIR (set by Claude Code). Otherwise walk up from this
    script's location until a directory containing a `.claude/` folder is found.
    Falls back to the current working directory.
    """
    env_root = os.environ.get("CLAUDE_PROJECT_DIR")
    if env_root:
        p = Path(env_root).expanduser()
        if p.is_dir():
            return p
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / ".claude").is_dir():
            return parent
    return Path.cwd()


# Paths
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
PROJECT_DIR = find_project_root()
HANDOFFS_DIR = PROJECT_DIR / "knowledge" / "handoffs"
MEMORY_DIR = PROJECT_DIR / "logs" / "memory"
SESSIONS_DIR = PROJECT_DIR / "logs" / "sessions"
TEMPLATE_PATH = SKILL_DIR / "references" / "handoff-template.md"

# Optional session-journal substrate. Absent in a fresh clone (no journal hooks
# are required by this product); the script degrades to a git-only scaffold.
sys.path.insert(0, str(PROJECT_DIR / ".claude" / "scripts"))
try:
    from journal_utils import get_session_info, get_journal_path, read_journal_entries, truncate
    HAS_JOURNAL = True
except ImportError:
    HAS_JOURNAL = False


def run_git(args: list[str]) -> str:
    """Run a git command and return stdout."""
    try:
        result = subprocess.run(
            ["git"] + args,
            capture_output=True, text=True, timeout=10,
            cwd=str(PROJECT_DIR)
        )
        return result.stdout.strip()
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return ""


def get_session_start_time(session_id: str = None) -> str | None:
    """Get the session start time from journal frontmatter, if a journal exists.

    Args:
        session_id: Explicit session ID. If provided, looks up that session's
                    journal directly. If None, falls back to whichever session
                    the journal helper considers current (only meaningful when
                    the journal substrate is present).
    """
    if not HAS_JOURNAL:
        return None
    if session_id:
        journal_path = get_journal_path(session_id)
        if not journal_path or not journal_path.exists():
            return None
    else:
        session_info = get_session_info()
        started_at = session_info.get("started_at")
        if started_at:
            return started_at
        session_id = session_info.get("session_id", "")
        if not session_id:
            return None
        journal_path = get_journal_path(session_id)
    if not journal_path or not journal_path.exists():
        return None
    try:
        with open(journal_path, 'r') as f:
            in_fm = False
            for line in f:
                stripped = line.strip()
                if stripped == "---":
                    in_fm = not in_fm
                    continue
                if in_fm and stripped.startswith("started_at:"):
                    return stripped.split(":", 1)[1].strip()
    except IOError:
        pass
    return None


def get_git_context(session_files: list[str] = None, session_start: str = None) -> dict:
    """
    Gather git state, scoped to the current session where possible.

    Args:
        session_files: Files modified in this session (from journal). Used to
                       separate session-touched uncommitted changes from pre-existing.
        session_start: ISO timestamp of session start. Used to filter commits
                       to only those made during this session.
    """
    branch = run_git(["branch", "--show-current"])
    last_commit_hash = run_git(["rev-parse", "HEAD"])

    # Session-scoped commits: only commits made after session started
    if session_start:
        # Strip timezone suffix for git --since compatibility
        since_time = session_start.replace("Z", "").replace("+00:00", "")
        session_commits = run_git(["log", "--oneline", f"--since={since_time}"])
    else:
        # Fallback: last 10 commits
        session_commits = run_git(["log", "--oneline", "-10"])

    # Full git status for uncommitted changes
    full_status = run_git(["status", "--short"])

    # Split uncommitted changes into session-touched vs pre-existing
    session_status_lines = []
    preexisting_status_lines = []

    if full_status and session_files:
        session_files_set = set(session_files)
        for line in full_status.splitlines():
            if len(line) > 3:
                file_path = line[3:].strip()
                if file_path in session_files_set:
                    session_status_lines.append(line)
                else:
                    preexisting_status_lines.append(line)
            else:
                preexisting_status_lines.append(line)
    elif full_status:
        # No session file list available; treat all as unscoped
        preexisting_status_lines = full_status.splitlines()

    return {
        "branch": branch,
        "session_commits": session_commits,
        "session_uncommitted": "\n".join(session_status_lines),
        "preexisting_uncommitted": "\n".join(preexisting_status_lines),
        "last_commit_hash": last_commit_hash,
    }


def get_session_context(session_id: str = None) -> dict:
    """Extract context from the current session journal, if one exists.

    Returns {} when the journal substrate is absent (the common case in a fresh
    clone). The handoff scaffold then relies on git state + conversation context.
    """
    if not HAS_JOURNAL:
        return {}

    if not session_id:
        session_info = get_session_info()
        if not session_info:
            return {}
        session_id = session_info.get("session_id", "")

    if not session_id:
        return {}

    journal_path = get_journal_path(session_id)
    if not journal_path or not journal_path.exists():
        return {"session_id": session_id}

    entries = read_journal_entries(journal_path)

    context = {
        "session_id": session_id,
        "user_requests": [],
        "tasks_launched": [],
        "tasks_completed": [],
        "errors": [],
        "files_modified": [],
    }

    for entry in entries:
        entry_type = entry.get("type", "")
        data = entry.get("data", {})

        if entry_type == "user_request":
            prompt = data.get("prompt", "")
            if prompt and len(prompt) > 20:
                context["user_requests"].append(truncate(prompt, 300))

        elif entry_type == "task_launch":
            agent = data.get("subagent_type", "unknown")
            desc = data.get("description", "") or truncate(data.get("prompt", ""), 100)
            context["tasks_launched"].append(f"{agent}: {desc}")

        elif entry_type == "task_complete":
            agent = data.get("subagent_type", "unknown")
            status = entry.get("status", "completed")
            context["tasks_completed"].append(f"{agent} ({status})")

        elif entry_type == "tool_error":
            error = entry.get("error", "")
            if error:
                context["errors"].append(truncate(error, 200))

        if entry_type == "file_write":
            file_path = data.get("file", "")
            if file_path and file_path not in context["files_modified"]:
                if file_path.startswith("/"):
                    try:
                        file_path = str(Path(file_path).relative_to(PROJECT_DIR))
                    except ValueError:
                        file_path = Path(file_path).name
                context["files_modified"].append(file_path)

    # Trim to reasonable sizes
    context["user_requests"] = context["user_requests"][-15:]
    context["tasks_launched"] = context["tasks_launched"][-10:]
    context["tasks_completed"] = context["tasks_completed"][-10:]
    context["errors"] = context["errors"][-5:]
    context["files_modified"] = context["files_modified"][-20:]

    # Remove empty lists
    return {k: v for k, v in context.items() if v}


def get_memory_context(session_id: str) -> list[dict]:
    """Read memory snapshots for this session, if a memory log exists."""
    context_file = MEMORY_DIR / "session-context.jsonl"
    if not context_file.exists():
        return []

    entries = []
    try:
        with open(context_file) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    entry = json.loads(line)
                    if entry.get("session_id") == session_id:
                        entries.append(entry)
                except json.JSONDecodeError:
                    continue
    except IOError:
        pass

    return entries[-3:]  # Last 3 snapshots


def build_handoff(slug: str, git: dict, session: dict, memory: list,
                  continues_from: str = None) -> str:
    """Assemble the handoff document."""
    now = datetime.now()
    timestamp = now.strftime("%Y-%m-%d %H:%M")

    lines = [
        "---",
        f"created: {timestamp}",
        f"slug: {slug}",
        f"branch: {git['branch']}",
        f"commit: {git['last_commit_hash'][:8]}",
    ]
    if session.get("session_id"):
        lines.append(f"session_id: {session['session_id']}")
    if continues_from:
        lines.append(f"continues_from: {continues_from}")
    lines.extend(["---", ""])

    lines.append(f"# Handoff: {slug.replace('-', ' ').title()}")
    lines.append("")

    # Chain link
    if continues_from:
        lines.append(f"> Continues from: `{continues_from}`")
        lines.append("")

    # Current State Summary
    lines.append("## Current State Summary")
    lines.append("")
    lines.append("[TODO: What is the current state of this work? 2-3 sentences.]")
    lines.append("")

    # Session Activity (auto-filled from journal, when present)
    if session.get("user_requests") or session.get("tasks_launched"):
        lines.append("## Session Activity (Auto-Captured)")
        lines.append("")

        if session.get("user_requests"):
            lines.append("### User Requests")
            for req in session["user_requests"]:
                lines.append(f"- {req}")
            lines.append("")

        if session.get("tasks_launched"):
            lines.append("### Agent Activity")
            launched = session.get("tasks_launched", [])
            completed = session.get("tasks_completed", [])
            for task in launched:
                lines.append(f"- {task}")
            if completed:
                lines.append(f"- Completed: {len(completed)}/{len(launched)}")
            lines.append("")

        if session.get("files_modified"):
            lines.append("### Files Modified")
            for f in session["files_modified"]:
                lines.append(f"- `{f}`")
            lines.append("")

        if session.get("errors"):
            lines.append("### Errors Encountered")
            for err in session["errors"]:
                lines.append(f"- {err}")
            lines.append("")

    # Memory snapshots (auto-filled, when present)
    if memory:
        lines.append("## Memory Snapshots")
        lines.append("")
        for i, snap in enumerate(memory, 1):
            ts = snap.get("timestamp", "?")
            lines.append(f"### Snapshot {i} ({ts})")
            ctx = snap.get("context", {})
            if ctx.get("user_requests"):
                lines.append(f"- Requests: {', '.join(ctx['user_requests'][:5])}")
            if ctx.get("tasks_launched"):
                lines.append(f"- Tasks: {', '.join(ctx['tasks_launched'][:5])}")
            if ctx.get("files_modified"):
                lines.append(f"- Files: {', '.join(ctx['files_modified'][:5])}")
            lines.append("")

    # Git Context (auto-filled, session-scoped)
    lines.append("## Git Context")
    lines.append("")
    lines.append(f"**Branch:** `{git['branch']}`")
    lines.append("")

    if git.get("session_commits"):
        lines.append("### Commits This Session")
        lines.append("```")
        lines.append(git["session_commits"])
        lines.append("```")
        lines.append("")
    else:
        lines.append("### Commits This Session")
        lines.append("_No commits made during this session._")
        lines.append("")

    if git.get("session_uncommitted"):
        lines.append("### Uncommitted Changes (This Session)")
        lines.append("```")
        lines.append(git["session_uncommitted"])
        lines.append("```")
        lines.append("")

    if git.get("preexisting_uncommitted"):
        lines.append("### Pre-Existing Uncommitted Changes (Not This Session)")
        lines.append("_These were already uncommitted before this session started._")
        lines.append("```")
        lines.append(git["preexisting_uncommitted"])
        lines.append("```")
        lines.append("")

    # Human-completed sections
    lines.append("## Important Context")
    lines.append("")
    lines.append("[TODO: Critical information the next agent MUST know. Decisions made with rationale, not just outcomes.]")
    lines.append("")

    lines.append("## System Layer Changes")
    lines.append("")
    lines.append("[TODO: Rules, skills, agents, or settings modified during this session. What changed in the system itself, not just features.]")
    lines.append("")

    lines.append("## Immediate Next Steps")
    lines.append("")
    lines.append("1. [TODO: First action for the next session]")
    lines.append("2. [TODO: Second action]")
    lines.append("3. [TODO: Third action]")
    lines.append("")

    lines.append("## Blockers & Open Questions")
    lines.append("")
    lines.append("[TODO: Anything unresolved that the next session needs to address or that might block progress.]")
    lines.append("")

    lines.append("## Potential Gotchas")
    lines.append("")
    lines.append("[TODO: Known issues, edge cases, or things that almost broke. The 'watch out for...' warnings.]")
    lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Create a session handoff document")
    parser.add_argument("slug", help="Task slug (e.g., implementing-auth, q1-planning)")
    parser.add_argument("--continues-from", help="Path to previous handoff being continued")
    parser.add_argument(
        "--session-id",
        help=(
            "Explicit session ID for this session (e.g., the value from the "
            "SessionStart hook output). When provided and a session journal "
            "exists, the script reads journal/memory/start-time for THIS session "
            "directly. Optional; without it (or without a journal substrate) "
            "the scaffold is built from git state."
        ),
    )
    args = parser.parse_args()

    # Ensure output directory exists
    HANDOFFS_DIR.mkdir(parents=True, exist_ok=True)

    # Gather session context first (needed to scope git); {} if no journal.
    session = get_session_context(session_id=args.session_id)
    session_id = session.get("session_id", "") or args.session_id or ""

    # Get session start time for commit filtering (None if no journal)
    session_start = get_session_start_time(session_id=session_id or None)

    # Get session-scoped git context
    session_files = session.get("files_modified", [])
    git = get_git_context(session_files=session_files, session_start=session_start)

    # Get memory snapshots if available
    memory = get_memory_context(session_id) if session_id else []

    # Build handoff
    handoff = build_handoff(
        slug=args.slug,
        git=git,
        session=session,
        memory=memory,
        continues_from=args.continues_from
    )

    # Write file
    now = datetime.now()
    filename = f"{now.strftime('%Y-%m-%d-%H%M%S')}-{args.slug}.md"
    filepath = HANDOFFS_DIR / filename
    filepath.write_text(handoff)

    # Output path for the assistant to read
    print(json.dumps({
        "status": "created",
        "path": str(filepath),
        "filename": filename,
        "session_id": session_id,
        "git_branch": git["branch"],
        "files_modified": len(session.get("files_modified", [])),
        "user_requests_captured": len(session.get("user_requests", [])),
        "memory_snapshots": len(memory),
        "journal_available": HAS_JOURNAL,
        "sections_to_complete": [
            "Current State Summary",
            "Important Context",
            "System Layer Changes",
            "Immediate Next Steps",
            "Blockers & Open Questions",
            "Potential Gotchas"
        ]
    }, indent=2))


if __name__ == "__main__":
    main()
