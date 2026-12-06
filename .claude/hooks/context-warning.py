#!/usr/bin/env python3
"""PostToolUse hook: tell the model once when the context is nearly full.

The status line (context-monitor.py) writes how full the context is to a bridge
file in the system temp folder. After each tool call this hook reads it and, the
first time the context passes 85% full, adds one note for the model. It adds one
more at 95%. Each level is said once per session, so the note never repeats.

It stays silent inside a subagent: the bridge file measures the main
conversation, and a subagent's own context is a different size.

Fails open: any error prints nothing.
"""

import json
import time

import hooklib

WARN_AT = 85.0       # percent used
CRITICAL_AT = 95.0
STALE_SECONDS = 300  # ignore a bridge file older than this


def main() -> None:
    data = hooklib.read_input()
    if data.get("agent_id"):
        return
    sid = hooklib.safe_id(str(data.get("session_id") or ""))
    if not sid:
        return
    d = hooklib.state_dir()
    raw = hooklib.read_marker(d / f"ctx-{sid}.json")
    if raw is None:
        return
    metrics = json.loads(raw)
    if time.time() - float(metrics.get("timestamp") or 0) > STALE_SECONDS:
        return
    used = float(metrics.get("used_pct") or 0)
    if used < WARN_AT:
        return
    level = "critical" if used >= CRITICAL_AT else "warning"

    marker = d / f"ctx-{sid}-warned.json"
    said = []
    raw_said = hooklib.read_marker(marker)
    if raw_said is not None:
        try:
            said = json.loads(raw_said).get("said", [])
        except Exception:
            said = []
    if level in said:
        return
    said.append(level)
    if not hooklib.write_marker(marker, json.dumps({"said": said})):
        return  # cannot record it was said; stay quiet rather than repeat

    if level == "critical":
        text = (
            f"Context is about {used:.0f}% full, and automatic compaction is close. "
            "A handoff in knowledge/handoffs/ now would keep where the work stands; "
            "compaction will otherwise summarise the conversation on its own."
        )
    else:
        text = (
            f"Context is about {used:.0f}% full. A handoff now would preserve the work. "
            "Other options: finish the current step and then /compact, or hand the "
            "remaining parts to a subagent."
        )
    hooklib.add_context("PostToolUse", text)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
