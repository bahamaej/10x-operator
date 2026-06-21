#!/usr/bin/env python3
"""SessionStart hook: inject a lean, bounded context at the top of each session.

Design goals (deliberate):
  - Load an INDEX of what exists (pointers), not the whole knowledge base. As the
    repo grows, the start-of-session cost stays flat because this injects pointers
    plus the single most recent handoff plus git state, never the full corpus.
  - First-run aware: a fresh, un-personalized copy gets a friendly pointer to
    `/setup` instead of an empty memory dump.
  - Fail-open and silent on any error: a hook must never block or noise up a
    session. Everything is wrapped; the script always exits 0.

Output goes to stdout, which Claude Code adds to the session context for
SessionStart hooks. Tone is informational, never imperative.

Deeper, focus-scoped loading is the job of `/prime <focus>` (run by hand), not
this hook. This is only the cheap always-on baseline.

Stdlib only.
"""

import os
import subprocess
import sys
from pathlib import Path

MAX_HANDOFF_LINES = 20
MAX_STATUS_LINES = 15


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


def git(root: Path, args, limit=None):
    try:
        out = subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True, text=True, timeout=5, check=True,
        ).stdout.rstrip("\n")
        if not out:
            return ""
        if limit:
            out = "\n".join(out.splitlines()[:limit])
        return out
    except Exception:
        return ""


def is_first_run(root: Path) -> bool:
    """A fresh copy still has [CUSTOMIZE] markers in CLAUDE.md and no real
    knowledge entries."""
    claude_md = root / "CLAUDE.md"
    try:
        if claude_md.is_file() and "[CUSTOMIZE]" in claude_md.read_text(encoding="utf-8"):
            return True
    except Exception:
        pass
    return False


def is_dfy_handover(root: Path) -> bool:
    """A done-for-you instance ships a sentinel marking that it was set up in
    advance and handed over, so the first sessions point to /personalize instead
    of the generic 'continue where you left off' greeting."""
    return (root / "business" / "DFY-HANDOVER.md").is_file()


def latest_handoff(root: Path):
    d = root / "knowledge" / "handoffs"
    if not d.is_dir():
        return None
    files = sorted(
        (f for f in d.glob("*.md") if f.name.lower() != "readme.md"),
        key=lambda f: f.name,
        reverse=True,
    )
    return files[0] if files else None


def main() -> int:
    root = repo_root()

    # First-run: point to /setup, do not dump empty memory.
    if is_first_run(root):
        print(
            "This operating system has not been personalized yet (CLAUDE.md "
            "still has [CUSTOMIZE] markers). A natural way to open this session: "
            "warmly welcome the user, say in a sentence what this system is, and "
            "offer to walk through `/setup` together to make it theirs. They can "
            "also just start working and edit the files by hand any time."
        )
        return 0

    # Done-for-you handover: set up in advance from the user's own materials,
    # not yet used (no session history). Point to the orientation + /personalize
    # before falling through to the generic greeting.
    if is_dfy_handover(root) and latest_handoff(root) is None:
        print(
            "This operating system was prepared for the user in advance "
            "(done-for-you) and has not been used yet. A natural way to open: "
            "warmly welcome them, say this system was set up for them from their "
            "own materials, point them to `SETUP-SUMMARY.md` for a short tour, and "
            "offer to walk through `/personalize` to review what is there and make "
            "it theirs. They can also just start working; the marker file "
            "`business/DFY-HANDOVER.md` can be deleted once the system feels theirs."
        )
        return 0

    lines = ["## Session context (auto-loaded, lean)"]

    # 1. The memory index (pointers only, designed to load in full).
    mem = root / "knowledge" / "MEMORY.md"
    try:
        if mem.is_file():
            text = mem.read_text(encoding="utf-8").strip()
            if text:
                lines.append("\n### Memory index (`knowledge/MEMORY.md`)\n")
                lines.append(text)
    except Exception:
        pass

    # 2. The single most recent handoff (a pointer + its opening lines).
    h = latest_handoff(root)
    if h is not None:
        try:
            body = "\n".join(
                h.read_text(encoding="utf-8").splitlines()[:MAX_HANDOFF_LINES]
            )
            lines.append(
                f"\n### Most recent handoff (`knowledge/handoffs/{h.name}`)\n"
            )
            lines.append(body)
            lines.append("\n_(opening lines only; read the file for the rest.)_")
        except Exception:
            pass

    # 3. Git state.
    log = git(root, ["log", "--oneline", "-8"])
    status = git(root, ["status", "--short"], limit=MAX_STATUS_LINES)
    if log or status:
        lines.append("\n### Git state\n")
        if log:
            lines.append("Recent commits:\n```\n" + log + "\n```")
        if status:
            lines.append("Uncommitted changes:\n```\n" + status + "\n```")
        else:
            lines.append("Working tree clean.")

    has_context = len(lines) > 1  # more than just the header

    # Greeting cue: how to open the session conversationally (informational
    # guidance, not a command; the assistant decides). Handoff-gated.
    if h is not None:
        greeting = (
            "Opening this session: a recent handoff is shown above. A natural "
            "way to start is to briefly note where they left off and ask whether "
            "they want to continue there or pick up something new."
        )
    else:
        greeting = (
            "Opening this session: there is no recent handoff, so where they left "
            "off is not obvious. A natural way to start is to greet the user, note "
            "anything useful from the state above, and ask what they would like to "
            "focus on today before diving in."
        )

    if has_context:
        lines.append("\n" + greeting)
        lines.append(
            "\n_This is a lean baseline. For deeper, focus-scoped context run "
            "`/prime <focus>`._"
        )
        print("\n".join(lines))
    else:
        # No prior context yet; just the conversational opener.
        print(greeting)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        # Fail open: never block or noise up a session.
        sys.exit(0)
