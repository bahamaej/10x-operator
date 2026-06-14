#!/usr/bin/env python3
"""
Parse Journal - Deterministic session-journal -> normalized event stream (DEGRADED fidelity).

The journal-fed counterpart to ``parse_transcript.py``. It mirrors that module's
PUBLIC CONTRACT exactly -- ``parse_journal(filepath) -> (events, meta)`` --
emitting the SAME normalized event-dict + meta shape so downstream consumers
treat both sources uniformly.

Why this module exists: Claude Code prunes native transcripts after ~30 days. If
the system keeps a lightweight per-session journal at
``logs/sessions/YYYY-MM/<date>_<shortid>.jsonl``, this module reconstructs the
same normalized event stream from that journal so older sessions can still be
summarized -- at DEGRADED fidelity, which it labels honestly. (The journal
substrate is optional; if a project never writes journals, this module simply
finds nothing.)

------------------------------------------------------------------------------
DEGRADED vs FULL fidelity
------------------------------------------------------------------------------
The journal is a pre-distilled summary, NOT the full record. Compared to a native
transcript it LACKS:
  * full tool I/O (browser params, file diffs, full SQL, full agent reports)
  * ``thinking`` blocks
  * narrative orchestrator prose (only a short ``data.summary`` survives)

So the FAILURE LAYER from the journal is SPARSE BY DESIGN. The journal logged a
failure ONLY when a hook explicitly flagged it -- a ``tool_error`` entry, or a
domain event written with ``status: failed`` / ``status: error`` and a populated
``data.error``. There is NO full prose to scan for self-reported hangs/dead-ends,
so this module does NOT run the transcript parser's narrative-failure heuristic.
It surfaces ONLY the failures the journal explicitly recorded.
``meta["fidelity"]="degraded"`` tells the reader the errors layer is floor, not
ceiling.

------------------------------------------------------------------------------
JOURNAL SCHEMA
------------------------------------------------------------------------------
Each journal file is YAML frontmatter (``session_id``, ``started_at``,
``git_branch``, ``session_purpose``, ...) followed by one JSON object per line.
Every entry has: ``id``, ``type``, ``timestamp`` (ISO + trailing 'Z'), ``agent``
(``"user"`` on user_request, else ``"orchestrator"`` or a subagent name).
Optional: ``data`` (type-specific), ``parent_id``, ``task_id``, ``status``
(``completed`` | ``failed`` | ``error`` | ``orphaned``), ``error`` (top-level,
on tool_error), ``tags``.

Per-type ``data`` payloads (the fields this parser reads):

  session_start        data: session_id, working_directory, git_branch, is_resumed
  session_end          data: reason, summary, stats{...}, duration_minutes
  session_resumed      data: resumed_at, reason, previous_summary
  user_request         data: prompt, command, args
  orchestrator_response data: summary, response_length, tools_used, error_type
  task_launch          data: subagent_type, description, prompt, model, background
  task_complete        data: subagent_type, description, result, error_type,
                             orphaned, duration_seconds, files_modified, ...
  skill_invocation     data: skill, event(start|complete), args, duration_ms
  skill_invoke         data: skill, args, result
  file_write           data: file, operation(write|edit), old_length, new_length, error
  git_commit           data: operation, message, hash, amend, error
  browser_action       data: source, action, url, value, key, computer_action
  tool_error           data: tool, display_name, error, input_summary;  + top-level error

Failure signals the journal explicitly logged (-> tool_error events here):
  * ``type=="tool_error"``                                   (always a failure)
  * any domain event with ``status in {failed, error}`` AND a populated
    ``data.error`` / top-level ``error``
  * ``task_complete`` with ``status=="error"`` or ``data.error_type``
    (``orphaned`` is NOT a failure -- a session-end timing gap)
  * ``orchestrator_response`` with ``status=="error"`` or ``data.error_type``

------------------------------------------------------------------------------
EMITTED EVENT SCHEMA (matches parse_transcript.py exactly)
------------------------------------------------------------------------------
Same flat-dict shape and same normalized ``type`` values. Differences:
  * every event carries  source="journal"
  * meta["fidelity"]="degraded"  and  meta["source"]="journal"
  * error events carry  error_source="journal"  (vs transcript's
    "tool_result"/"narrative") so a downstream analyzer can tell provenance apart.
"""

import argparse
import json
import os
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# Reuse the transcript parser's redaction + iso parsing + tool-error taxonomy so
# the two parsers share one vocabulary. parse_journal lives next to it.
_THIS_DIR = Path(__file__).resolve().parent
if str(_THIS_DIR) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR))

import parse_transcript as b2a  # noqa: E402  (shared helpers; stdlib-only)


# ---------------------------------------------------------------------------
# Journal resolution
# ---------------------------------------------------------------------------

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


# Journals live in the in-repo accrual/log substrate (optional).
JOURNAL_SESSION_DIRS = [find_project_root() / "logs" / "sessions"]


def resolve_journal(arg: str) -> Optional[Path]:
    """Resolve a journal arg to a path.

    Accepts a direct path to a .jsonl, or a bare (possibly partial) session id /
    short id to look up under the journal session dir. Journal filenames are
    ``<date>_<shortid>.jsonl``.
    """
    p = Path(arg).expanduser()
    if p.is_file():
        return p
    short = arg[:8] if len(arg) > 8 else arg
    for base in JOURNAL_SESSION_DIRS:
        if not base.is_dir():
            continue
        # Newest month dirs first.
        for month_dir in sorted(base.glob("*"), reverse=True):
            if not month_dir.is_dir():
                continue
            matches = sorted(month_dir.glob(f"*_{short}*.jsonl"))
            if matches:
                return sorted(matches, key=lambda x: x.stat().st_mtime, reverse=True)[0]
    return None


# ---------------------------------------------------------------------------
# Frontmatter + entry reading (self-contained so this module stays stdlib-only)
# ---------------------------------------------------------------------------

def _read_frontmatter(filepath: Path) -> Dict[str, str]:
    """Parse the simple ``key: value`` YAML frontmatter at the top of a journal."""
    fm: Dict[str, str] = {}
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            in_fm = False
            for line in f:
                s = line.strip()
                if s == "---":
                    if not in_fm:
                        in_fm = True
                        continue
                    break  # end of frontmatter
                if in_fm and ":" in s:
                    k, v = s.split(":", 1)
                    fm[k.strip()] = v.strip()
    except OSError:
        pass
    return fm


def _iter_entries(filepath: Path) -> Tuple[List[Dict[str, Any]], int, int]:
    """Return (entries, total_lines, parse_errors) -- JSON objects only (skips FM)."""
    entries: List[Dict[str, Any]] = []
    total = 0
    errs = 0
    in_fm = False
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s:
                continue
            if s == "---":
                in_fm = not in_fm
                continue
            if in_fm:
                continue
            total += 1
            try:
                entries.append(json.loads(s))
            except json.JSONDecodeError:
                errs += 1
    return entries, total, errs


# ---------------------------------------------------------------------------
# Failure-signal classification (journal-explicit only -- no narrative scan)
# ---------------------------------------------------------------------------

FAILED_STATUSES = {"failed", "error"}


def _journal_error_class(tool_name: str, error_text: str, etype: str, status: str) -> str:
    """Map a journal-logged failure onto the shared deterministic taxonomy labels."""
    if etype == "task_complete" and status == "orphaned":
        return "process_error"  # subagent ended without a clean result
    return b2a.classify_tool_error(error_text or "", tool_name or "")


def _extract_error_text(entry: Dict[str, Any]) -> str:
    """Pull the best available error text from a journal entry."""
    d = entry.get("data") or {}
    if isinstance(d, dict):
        for k in ("error", "error_type", "error_details"):
            v = d.get(k)
            if v and str(v).strip():
                return str(v)
    top = entry.get("error")
    if top and str(top).strip():
        return str(top)
    if entry.get("type") == "task_complete" and entry.get("status") == "orphaned":
        d = entry.get("data") or {}
        return f"Subagent task orphaned (no clean completion): {d.get('description','') if isinstance(d,dict) else ''}".strip()
    return ""


def _is_explicit_failure(entry: Dict[str, Any]) -> bool:
    """True iff the journal EXPLICITLY recorded this entry as a GROUNDED failure.

    Conservative: never infer a failure from prose, and a failure row must carry
    usable error text. Grounded signals:
      * type == tool_error                         (always grounded)
      * status in {failed, error} AND a populated data.error / top-level error
      * data.error_type present

    NOT a failure: task_complete with status==orphaned (a session-end timing gap,
    not a crash). The orphan event is still emitted (is_error=False) so a future
    "in-flight at session end" signal can use it.
    """
    etype = entry.get("type")
    status = entry.get("status")
    d = entry.get("data") if isinstance(entry.get("data"), dict) else {}
    if etype == "tool_error":
        return True
    if d.get("error_type"):
        return True
    if status in FAILED_STATUSES:
        return bool(_extract_error_text(entry).strip())
    return False


# ---------------------------------------------------------------------------
# Core parser
# ---------------------------------------------------------------------------

def parse_journal(filepath: Path) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    """Parse a session journal into a normalized event stream (degraded fidelity).

    Returns (events, meta). Same shape as parse_transcript.parse_transcript, with
    meta["fidelity"]="degraded" and meta["source"]="journal", and every event
    tagged source="journal".
    """
    fm = _read_frontmatter(filepath)
    entries, total_lines, parse_errors = _iter_entries(filepath)

    session_id = fm.get("session_id", "") or ""
    if not session_id:
        for e in entries:
            if e.get("type") == "session_start":
                d0 = e.get("data")
                sid = d0.get("session_id") if isinstance(d0, dict) else None
                if sid:
                    session_id = sid
                    break
    if not session_id:
        stem = filepath.stem
        session_id = stem.split("_", 1)[1] if "_" in stem else stem

    events: List[Dict[str, Any]] = []
    unknown_counter: Counter = Counter()
    unknown_samples: List[str] = []

    first_ts: Optional[str] = fm.get("started_at") or None
    last_ts: Optional[str] = None
    resumed = str(fm.get("is_resumed", "")).lower() == "true"

    def _note_ts(ts: Optional[str]) -> None:
        nonlocal first_ts, last_ts
        if not ts:
            return
        if first_ts is None:
            first_ts = ts
        last_ts = ts

    start_detail: Dict[str, Any] = {}
    for e in entries:
        if e.get("type") == "session_start":
            d = e.get("data") or {}
            if isinstance(d, dict):
                start_detail = {
                    k: d.get(k) for k in ("working_directory", "git_branch") if d.get(k)
                }
            break
    events.append({
        "type": "session_start",
        "ts": first_ts or "",
        "session": session_id,
        "source": "journal",
        "detail": start_detail,
    })

    for e in entries:
        etype = e.get("type", "")
        ts = e.get("timestamp", "") or ""
        _note_ts(ts)
        d = e.get("data") if isinstance(e.get("data"), dict) else {}

        if etype == "session_start":
            continue  # already emitted
        if etype == "session_resumed":
            resumed = True
            events.append({
                "type": "session_resumed",
                "ts": ts,
                "session": session_id,
                "source": "journal",
            })
            continue
        if etype == "session_end":
            continue

        if _is_explicit_failure(e):
            tool_name = ""
            if etype == "tool_error":
                tool_name = d.get("tool") or d.get("display_name") or "unknown"
            elif etype == "task_complete":
                tool_name = d.get("subagent_type") or "Agent"
            else:
                tool_name = etype  # file_write / git_commit / etc.
            err_text = _extract_error_text(e)
            ev = {
                "type": "tool_error",
                "ts": ts,
                "session": session_id,
                "source": "journal",
                "tool": tool_name or "unknown",
                "is_error": True,
                "error_source": "journal",
                "error_class": _journal_error_class(tool_name, err_text, etype, e.get("status", "")),
                "error_text": b2a.redact((err_text or "")[:1000]),
            }
            events.append(ev)
            if etype == "tool_error":
                continue

        if etype == "user_request":
            prompt = d.get("prompt", "") or ""
            ev = {
                "type": "user_request",
                "ts": ts,
                "session": session_id,
                "source": "journal",
                "text": b2a.redact(prompt),
            }
            cmd = d.get("command")
            if cmd:
                ev["command"] = "/" + str(cmd).lstrip("/")
            else:
                derived = b2a._extract_command(prompt)
                if derived:
                    ev["command"] = derived
            events.append(ev)
            markers = b2a.scan_user_friction(prompt)
            if markers:
                events.append({
                    "type": "tool_error",
                    "ts": ts,
                    "session": session_id,
                    "source": "journal",
                    "tool": "(user)",
                    "is_error": True,
                    "error_source": "user_friction",
                    "error_class": "user_rework",
                    "detail": {"markers": markers},
                    "error_text": b2a.redact(prompt[:400]),
                })
            continue

        if etype == "orchestrator_response":
            summary = d.get("summary", "") or ""
            events.append({
                "type": "orchestrator_response",
                "ts": ts,
                "session": session_id,
                "source": "journal",
                "text": b2a.redact(str(summary)[:2000]),
                "has_thinking": False,
            })
            continue

        if etype == "task_launch":
            sub = d.get("subagent_type", "unknown") or "unknown"
            events.append({
                "type": "task_launch",
                "ts": ts,
                "session": session_id,
                "source": "journal",
                "tool": "Agent",
                "tool_use_id": e.get("task_id", "") or "",
                "subagent_type": sub,
                "agent": sub,
                "detail": b2a.redact({"description": d.get("description", "") or ""}),
            })
            continue

        if etype == "task_complete":
            sub = d.get("subagent_type", "unknown") or "unknown"
            comp: Dict[str, Any] = {
                "type": "task_complete",
                "ts": ts,
                "session": session_id,
                "source": "journal",
                "tool": "Agent",
                "tool_use_id": e.get("task_id", "") or "",
                "subagent_type": sub,
                "agent": sub,
                "is_error": e.get("status") == "error",
                "text": b2a.redact(str(d.get("result", ""))[:2000]),
            }
            dur = d.get("duration_seconds")
            if isinstance(dur, (int, float)):
                comp["duration_s"] = round(float(dur), 1)
            events.append(comp)
            continue

        if etype in ("skill_invocation", "skill_invoke"):
            if etype == "skill_invocation" and d.get("event") == "complete":
                continue
            skill = d.get("skill", "") or ""
            events.append({
                "type": "skill_invocation",
                "ts": ts,
                "session": session_id,
                "source": "journal",
                "skill": skill,
            })
            continue

        if etype == "file_write":
            events.append({
                "type": "file_write",
                "ts": ts,
                "session": session_id,
                "source": "journal",
                "tool": "Edit" if d.get("operation") == "edit" else "Write",
                "operation": d.get("operation", "write"),
                "detail": b2a.redact({"file": d.get("file", "")}),
            })
            continue

        if etype == "git_commit":
            msg = str(d.get("message", ""))[:300]
            commit_hash = d.get("hash", "")
            synth_cmd = f"git commit -m {msg}".strip()
            if commit_hash:
                synth_cmd = f"{synth_cmd} ({commit_hash})"
            events.append({
                "type": "git_commit",
                "ts": ts,
                "session": session_id,
                "source": "journal",
                "tool": "Bash",
                "detail": b2a.redact({
                    "command": synth_cmd,
                    "message": msg,
                    "hash": commit_hash,
                }),
            })
            continue

        if etype == "browser_action":
            events.append({
                "type": "browser_action",
                "ts": ts,
                "session": session_id,
                "source": "journal",
                "tool": d.get("source", "browser") or "browser",
                "detail": b2a.redact({
                    "action": d.get("action") or d.get("computer_action") or "",
                    "url": d.get("url", ""),
                }),
            })
            continue

        unknown_counter[f"journal/{etype or 'none'}"] += 1
        if len(unknown_samples) < 12:
            unknown_samples.append(f"unhandled journal type={etype}")

    end_data: Dict[str, Any] = {}
    journal_dur_min: Optional[float] = None
    for e in entries:
        if e.get("type") == "session_end":
            dd = e.get("data") or {}
            if isinstance(dd, dict):
                journal_dur_min = dd.get("duration_minutes")
                end_data = {k: dd.get(k) for k in ("reason", "summary") if dd.get(k)}
            break

    session_duration: Optional[float] = None
    d0 = b2a._parse_iso(first_ts or "")
    d1 = b2a._parse_iso(last_ts or "")
    if d0 and d1:
        session_duration = round((d1 - d0).total_seconds(), 1)
    elif isinstance(journal_dur_min, (int, float)):
        session_duration = round(float(journal_dur_min) * 60, 1)

    end_ev: Dict[str, Any] = {
        "type": "session_end",
        "ts": last_ts or first_ts or "",
        "session": session_id,
        "source": "journal",
    }
    if session_duration is not None:
        end_ev["duration_s"] = session_duration
    if end_data:
        end_ev["detail"] = b2a.redact(end_data)
    events.append(end_ev)

    meta = {
        "session": session_id,
        "transcript": str(filepath),  # keyed 'transcript' for downstream parity
        "source": "journal",
        "fidelity": "degraded",
        "total_lines": total_lines,
        "parse_errors": parse_errors,
        "first_ts": first_ts,
        "last_ts": last_ts,
        "session_duration_s": session_duration,
        "resumed": resumed,
        "branch": fm.get("git_branch", "") or start_detail.get("git_branch", "") or "main",
        "unknown": dict(unknown_counter),
        "unknown_samples": unknown_samples,
    }
    return events, meta


# ---------------------------------------------------------------------------
# Summary (human-readable, to stderr) -- same shape as the transcript summarize()
# ---------------------------------------------------------------------------

def summarize(events: List[Dict[str, Any]], meta: Dict[str, Any]) -> str:
    by_type = Counter(ev["type"] for ev in events)
    errors = [ev for ev in events if ev.get("is_error")]
    err_by_class = Counter(ev.get("error_class", "?") for ev in errors)

    lines = []
    lines.append(f"Session:     {meta['session']}")
    lines.append(f"Journal:     {meta['transcript']}")
    lines.append(f"Fidelity:    {meta['fidelity']} (source={meta['source']})")
    lines.append(f"Lines:       {meta['total_lines']}  (parse_errors={meta['parse_errors']})")
    dur = meta.get("session_duration_s")
    if dur is not None:
        lines.append(f"Duration:    {dur} s  ({round(dur / 60, 1)} min)")
    lines.append(f"Resumed:     {meta['resumed']}")
    lines.append("")
    lines.append("Events by type:")
    for t, c in by_type.most_common():
        lines.append(f"  {c:5d}  {t}")
    lines.append("")
    lines.append(f"Errors captured (journal-explicit only): {len(errors)}")
    lines.append(f"  by class:  {dict(err_by_class)}")
    for ev in errors:
        lines.append(f"  - [journal/{ev.get('error_class')}] "
                     f"{ev.get('tool')}: {str(ev.get('error_text',''))[:90]}")
    unknown = meta.get("unknown", {})
    if unknown:
        lines.append("")
        lines.append(f"Unknown / non-event bucket ({sum(unknown.values())} entries):")
        for k, c in sorted(unknown.items(), key=lambda x: -x[1]):
            lines.append(f"  {c:5d}  {k}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Parse a session journal into a normalized event stream (degraded fidelity).",
    )
    parser.add_argument("journal", help="Path to a journal .jsonl OR a (partial) session id")
    parser.add_argument("--out", "-o", help="Write the JSON event stream to this path (default: stdout)")
    parser.add_argument("--summary", action="store_true", help="Print a human-readable summary to stderr")
    args = parser.parse_args()

    filepath = resolve_journal(args.journal)
    if not filepath:
        print(f"Journal not found: {args.journal}", file=sys.stderr)
        print("Looked in:", file=sys.stderr)
        for d in JOURNAL_SESSION_DIRS:
            print(f"  {d}", file=sys.stderr)
        sys.exit(1)

    events, meta = parse_journal(filepath)
    payload = {"meta": meta, "events": events}
    output = json.dumps(payload, indent=2, ensure_ascii=False)

    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(output, encoding="utf-8")
        print(f"Event stream written to: {out_path} ({len(events)} events)", file=sys.stderr)
    else:
        print(output)

    if args.summary:
        print("\n" + "=" * 70, file=sys.stderr)
        print(summarize(events, meta), file=sys.stderr)


if __name__ == "__main__":
    main()
