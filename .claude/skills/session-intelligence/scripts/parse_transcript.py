#!/usr/bin/env python3
"""
Parse Transcript - Deterministic native CC transcript -> normalized event stream.

This is the stdlib-only, deterministic parser for session-intelligence. It reads
a native Claude Code transcript JSONL and emits a normalized, classified event
stream. Downstream consumers (summary rendering) read this structured substrate.

Usage:
    python3 parse_transcript.py <transcript.jsonl>            # JSON stream to stdout
    python3 parse_transcript.py <transcript.jsonl> --out events.json
    python3 parse_transcript.py <transcript.jsonl> --summary  # human-readable counts to stderr
    python3 parse_transcript.py <session-id>                  # resolve by id under the project's transcript dir

Transcript locations: Claude Code stores native transcripts under
``~/.claude/projects/<project-slug>/<session-id>.jsonl``, where ``<project-slug>``
is the project's absolute path with every ``/`` replaced by ``-``. When a bare
session-id is given, this module derives the slug from the current project root
(``$CLAUDE_PROJECT_DIR`` or a walk-up to the nearest ``.claude/``) and, as a
fallback, scans every project dir under ``~/.claude/projects/``.

------------------------------------------------------------------------------
NATIVE TRANSCRIPT STRUCTURE
------------------------------------------------------------------------------
Each line is one JSON object. Top-level `type` is one of:
    assistant            -> message.content[] blocks: text | thinking | tool_use | tool_result
    user                 -> message.content is a str (human prompt) OR a list of
                            {type:text} (human/system text) OR {type:tool_result}
                            (the result of a prior tool_use; carries is_error + toolUseResult)
    attachment           -> editor/file attachments (not a journal event)
    system               -> hook output, away_summary, meta (subtype field)
    file-history-snapshot-> real file state captured around Write/Edit
    last-prompt          -> bookkeeping (the last typed prompt; no event emitted)
    permission-mode      -> bookkeeping
    ai-title             -> bookkeeping
    queue-operation      -> bookkeeping

Per-entry metadata used here: uuid, parentUuid, sessionId, timestamp, cwd,
gitBranch, isSidechain, attributionSkill.

------------------------------------------------------------------------------
EMITTED EVENT SCHEMA
------------------------------------------------------------------------------
Each event is a flat dict. Common fields:
    type        (str)  : one of the normalized types below
    ts          (str)  : ISO timestamp from the source entry (may be "" if absent)
    session     (str)  : session id
    tool        (str, optional)         : tool name for tool-derived events
    detail      (str/obj, optional)     : redacted, classified payload
    text        (str, optional)         : redacted text (user/orchestrator/narrative)
    duration_s  (float, optional)       : for session_start/session_end + task_complete
    is_error    (bool, optional)        : True on error/failure events
    error_text  (str, optional)         : redacted error message on error events
    error_class (str, optional)         : coarse failure taxonomy (deterministic)
    error_source(str, optional)         : "tool_result" | "narrative" (provenance of an error)
    subagent_type / agent (str, opt.)   : agent name on task_launch/task_complete
    command     (str, optional)         : slash-command token on user_request
    skill       (str, optional)         : skill name on skill_invocation
    tool_use_id (str, optional)         : links task_complete/error back to its dispatch
    has_thinking(bool, optional)        : orchestrator_response carried a thinking block
    operation   (str, optional)         : write/edit on file_write

Normalized event types:
    session_start, session_end, session_resumed,   (1 file -> 1 start, 1 end; resume if applicable)
    user_request, orchestrator_response,
    task_launch, task_complete,
    file_write, git_commit,
    browser_action, mcp_call,                        (mcp_call = any other installed MCP tool)
    skill_invocation,
    tool_error                                       (the failure layer: THE POINT)

Anything an entry can't be classified into goes to the `unknown` bucket in the
summary (with a small sample), so completeness is auditable.

------------------------------------------------------------------------------
THE FAILURE LAYER (why this module exists)
------------------------------------------------------------------------------
Native transcripts expose failures in TWO distinct ways, and a parser must
capture BOTH:

  1. STRUCTURED tool errors: `tool_result` blocks with `is_error:true`
     (and `toolUseResult` error fields). Reliable, deterministic.
     -> error_source="tool_result"

  2. NARRATIVE failures: the tool returned 200/no-error, but the agent
     self-reported a hang or dead-end in its own text. These appear ONLY in
     assistant text, so they're caught here by a conservative keyword scan and
     flagged `error_source="narrative"`.

The narrative layer is heuristic by nature (it reads prose). error_source lets
a downstream analyzer tell the two apart.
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

# ---------------------------------------------------------------------------
# Transcript resolution
# ---------------------------------------------------------------------------

HOME = Path.home()
PROJECTS_ROOT = HOME / ".claude" / "projects"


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


def project_slug(root: Path) -> str:
    """Derive Claude Code's project-dir slug from an absolute path.

    Claude Code names the transcript dir after the project's absolute path with
    every non-alphanumeric separator replaced by '-' (leading '-' included).
    """
    abs_str = str(root.resolve())
    return re.sub(r"[^A-Za-z0-9]", "-", abs_str)


def transcript_dirs() -> List[Path]:
    """Candidate transcript directories, this project's slug first."""
    dirs: List[Path] = []
    slug_dir = PROJECTS_ROOT / project_slug(find_project_root())
    if slug_dir.is_dir():
        dirs.append(slug_dir)
    # Fallback: every project dir (covers worktrees / renamed checkouts).
    if PROJECTS_ROOT.is_dir():
        for d in sorted(PROJECTS_ROOT.iterdir()):
            if d.is_dir() and d not in dirs:
                dirs.append(d)
    return dirs


def resolve_transcript(arg: str) -> Optional[Path]:
    """Resolve a transcript arg to a path.

    Accepts a direct path to a .jsonl, or a bare session-id to look up under
    the project's transcript directories.
    """
    p = Path(arg).expanduser()
    if p.is_file():
        return p
    dirs = transcript_dirs()
    # Treat as a (possibly partial) session id
    for d in dirs:
        candidate = d / f"{arg}.jsonl"
        if candidate.is_file():
            return candidate
    # Prefix match (allow short ids)
    for d in dirs:
        if not d.is_dir():
            continue
        matches = sorted(d.glob(f"{arg}*.jsonl"))
        if matches:
            return matches[0]
    return None


# ---------------------------------------------------------------------------
# Tool-name classification (classify by tool_use.name prefix)
# ---------------------------------------------------------------------------

BROWSER_PREFIXES = (
    "mcp__claude-in-chrome__",
    "mcp__playwright__",
    "mcp__chrome-devtools__",
    "mcp__computer-use__",
)

# Older-era unified browser tools that used a single bare name + an `action`
# parameter instead of the per-action `mcp__server__action` form.
BROWSER_BARE_TOOLS = {"mcp__claude-in-chrome", "computer", "mcp__computer-use"}

# Tools that legitimately do NOT map to a domain event (control-flow,
# read-only, or session-state tools). Listed so they're counted in the unknown
# bucket without being flagged as a sample to investigate.
NON_DOMAIN_TOOLS = {
    "Read", "Bash", "TaskCreate", "TaskUpdate", "TaskStop", "TaskList",
    "AskUserQuestion", "ToolSearch", "Glob", "Grep", "WebFetch", "WebSearch",
    "EnterWorktree", "ExitWorktree", "TeamCreate", "TeamDelete", "SendMessage",
    "Monitor", "RemoteTrigger", "PushNotification", "ScheduleWakeup",
    "CronCreate", "CronDelete", "CronList",
}

FILE_WRITE_TOOLS = {"Write", "Edit", "NotebookEdit"}

# Top-level entry types that are session bookkeeping, not domain events. New
# bookkeeping types that surface in future CC versions land in the `unknown`
# bucket as `untyped/<name>`; add them here once confirmed non-event.
BOOKKEEPING_TYPES = {
    "attachment", "last-prompt", "permission-mode", "ai-title",
    "queue-operation", "file-history-snapshot", "system",
    "mode", "worktree-state", "summary", "compact-boundary", "pr-link",
}


def classify_tool(name: str, tool_input: Dict[str, Any]) -> Tuple[str, Dict[str, Any]]:
    """Map a tool_use to a normalized event type + extra fields.

    Returns (event_type, extra_fields). event_type is one of the domain types
    or "" if this tool_use should NOT emit a standalone domain event (e.g.
    Read, AskUserQuestion, which are captured elsewhere or are bookkeeping).
    """
    extra: Dict[str, Any] = {}

    # Agent / Task dispatch -> task_launch (handled by caller for the result link)
    if name in ("Agent", "Task"):
        extra["subagent_type"] = tool_input.get("subagent_type", "unknown")
        extra["agent"] = tool_input.get("subagent_type", "unknown")
        return "task_launch", extra

    # File writes
    if name in FILE_WRITE_TOOLS:
        op = "edit" if name in ("Edit", "NotebookEdit") else "write"
        extra["operation"] = op
        extra["detail"] = {"file": tool_input.get("file_path", "")}
        return "file_write", extra

    # Skill invocation
    if name == "Skill":
        extra["skill"] = tool_input.get("command") or tool_input.get("skill") or ""
        return "skill_invocation", extra

    # Browser (per-action form like mcp__chrome-devtools__click, AND the older
    # bare/unified form with an `action` parameter).
    if name.startswith(BROWSER_PREFIXES) or name in BROWSER_BARE_TOOLS:
        if "__" in name:
            action = name.split("__")[-1]
        else:
            action = tool_input.get("action", name.split("__")[-1])
        extra["detail"] = {"action": action}
        return "browser_action", extra

    # Bash -> git_commit if the command contains `git commit`
    if name == "Bash":
        cmd = tool_input.get("command", "") or ""
        if re.search(r"\bgit\s+commit\b", cmd):
            extra["detail"] = {"command": cmd}
            return "git_commit", extra
        return "", extra  # other Bash is not a standalone domain event

    # Any other MCP tool the operator has installed -> a generic mcp_call event,
    # so the parser stays useful without hardcoding any specific integration.
    if name.startswith("mcp__"):
        extra["detail"] = {"tool": name}
        return "mcp_call", extra

    return "", extra


# ---------------------------------------------------------------------------
# Redaction: redact secrets from any text/payload before emit.
# Conservative regex set. The stream may be persisted, so redact at emit.
# ---------------------------------------------------------------------------

REDACTION_PATTERNS: List[Tuple[re.Pattern, str]] = [
    # OpenAI-style keys: sk-..., sk-proj-..., etc.
    (re.compile(r"\bsk-[A-Za-z0-9_\-]{16,}"), "[REDACTED_OPENAI_KEY]"),
    # xAI keys
    (re.compile(r"\bxai-[A-Za-z0-9_\-]{16,}"), "[REDACTED_XAI_KEY]"),
    # Anthropic keys
    (re.compile(r"\bsk-ant-[A-Za-z0-9_\-]{16,}"), "[REDACTED_ANTHROPIC_KEY]"),
    # AWS access key id
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "[REDACTED_AWS_KEY]"),
    # GitHub tokens
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}"), "[REDACTED_GITHUB_TOKEN]"),
    # Slack tokens
    (re.compile(r"\bxox[baprs]-[A-Za-z0-9\-]{10,}"), "[REDACTED_SLACK_TOKEN]"),
    # Google API key
    (re.compile(r"\bAIza[0-9A-Za-z_\-]{30,}"), "[REDACTED_GOOGLE_KEY]"),
    # Bearer / Authorization header values
    (re.compile(r"(?i)\b(authorization\s*:?\s*)?bearer\s+[A-Za-z0-9._\-]{12,}"), "[REDACTED_BEARER]"),
    (re.compile(r"(?i)\bauthorization\s*:\s*\S+"), "Authorization: [REDACTED]"),
    # DB connection strings with credentials: scheme://user:pass@host
    (re.compile(r"\b(postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis|amqp)://[^\s:/@]+:[^\s:/@]+@[^\s]+", re.IGNORECASE),
     r"\1://[REDACTED_CREDENTIALS]@[REDACTED_HOST]"),
    # JWTs (header.payload.signature)
    (re.compile(r"\beyJ[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}"), "[REDACTED_JWT]"),
    # Private key blocks
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----", re.DOTALL),
     "[REDACTED_PRIVATE_KEY]"),
    # Common secret key-name = value (env-var style or JSON)
    (re.compile(
        r"(?i)\b(DATABASE_URL|[A-Z0-9_]*(?:API_KEY|APIKEY|SECRET|PASSWORD|PASSWD|TOKEN|ACCESS_KEY|PRIVATE_KEY|CREDENTIAL)[A-Z0-9_]*)"
        r"(\s*[=:]\s*)(\"?)([^\s\"',}]{6,})(\"?)"),
     lambda m: f"{m.group(1)}{m.group(2)}{m.group(3)}[REDACTED]{m.group(5)}"),
]


def redact(value: Any) -> Any:
    """Recursively redact secrets from a string / dict / list before emit."""
    if isinstance(value, str):
        out = value
        for pat, repl in REDACTION_PATTERNS:
            out = pat.sub(repl, out)
        return out
    if isinstance(value, dict):
        return {k: redact(v) for k, v in value.items()}
    if isinstance(value, list):
        return [redact(v) for v in value]
    return value


# ---------------------------------------------------------------------------
# Narrative failure detection (heuristic, for failures with NO tool error)
# ---------------------------------------------------------------------------

# Each tuple: (regex, error_class). Conservative, phrased so the agent's
# own self-report of a hang/dead-end/abandonment is caught, while ordinary
# mentions of the words "error" or "timeout" in passing are not.
NARRATIVE_FAILURE_PATTERNS: List[Tuple[re.Pattern, str]] = [
    (re.compile(r"render[\s\-]?hang", re.IGNORECASE), "tool_hang"),
    (re.compile(r"\b(?:render(?:ing)?|report|it|run|page) hung\b", re.IGNORECASE), "tool_hang"),
    (re.compile(r"\bhung (?:at|on|while|after|again|the)\b", re.IGNORECASE), "tool_hang"),
    (re.compile(r"\b(?:injection|inject(?:ed|ion)?) (?:didn'?t|did not|failed to) (?:register|work|land|take)", re.IGNORECASE), "injection_failed"),
    (re.compile(r"\bclipboard paste failed\b", re.IGNORECASE), "approach_failed"),
    (re.compile(r"\b(?:didn'?t work|did not work|that didn'?t work)\b", re.IGNORECASE), "approach_failed"),
    (re.compile(r"\b(?:dead[\s\-]?end|gave up on|had to abandon|abandoned that approach)\b", re.IGNORECASE), "dead_end"),
    (re.compile(r"\bprotocol(?:Timeout)? (?:timeout|timed out)\b", re.IGNORECASE), "mcp_timeout"),
    (re.compile(r"\bover[\s\-]?narrow", re.IGNORECASE), "rework"),
]

# A negation immediately before "hung" / "hang" flips the meaning ("no render
# hang", "didn't hang"), a deterministic guard against the most common false
# positive.
_NEGATED_HANG_RE = re.compile(
    r"\b(?:no|not|never|without|n'?t|clean[,\s])\s+(?:\w+\s+){0,3}?(?:render[\s\-]?)?(?:hung|hang)\b",
    re.IGNORECASE,
)


def scan_narrative_failures(text: str) -> List[str]:
    """Return distinct error_class labels for any narrative-failure phrases in text.

    Deterministic heuristic. Suppresses negated hang mentions ("no render hang",
    "didn't hang") which describe success, not failure.
    """
    found: List[str] = []
    for pat, cls in NARRATIVE_FAILURE_PATTERNS:
        m = pat.search(text)
        if not m:
            continue
        if cls == "tool_hang":
            window = text[max(0, m.start() - 25): m.end() + 5]
            if _NEGATED_HANG_RE.search(window):
                if not _has_unnegated_hang(text):
                    continue
        if cls not in found:
            found.append(cls)
    return found


def _has_unnegated_hang(text: str) -> bool:
    """True if text contains a hang mention that is NOT negated."""
    for pat, cls in NARRATIVE_FAILURE_PATTERNS:
        if cls != "tool_hang":
            continue
        for m in pat.finditer(text):
            window = text[max(0, m.start() - 25): m.end() + 5]
            if not _NEGATED_HANG_RE.search(window):
                return True
    return False


# ---------------------------------------------------------------------------
# User-friction detection (rework/friction channel)
# ---------------------------------------------------------------------------
#
# Scans the USER's prompt text (a user_request event) for EXPLICIT correction /
# rework / undo markers: the operator visibly flagging the agent's output as
# wrong, or asking to redo/revert/undo. Conservative-by-design: when in doubt,
# do NOT match. Normal forward iteration ("can you also...", "next let's...",
# "now add...") does NOT fire. error_class for ALL of these is "user_rework".
USER_FRICTION_PATTERNS: List[Tuple[re.Pattern, str]] = [
    (re.compile(r"\bno[,\s\-\u2013\u2014]+(?:i\s+)?meant\b", re.IGNORECASE), "no-i-meant"),
    (re.compile(r"\bthat'?s\s+(?:wrong|not\s+right|incorrect|not\s+what)\b", re.IGNORECASE), "thats-wrong"),
    (re.compile(r"\bthat\s+is\s+(?:wrong|not\s+right|incorrect|not\s+what)\b", re.IGNORECASE), "thats-wrong"),
    (re.compile(r"\bnot\s+what\s+i\s+(?:asked|wanted|meant|said)\b", re.IGNORECASE), "not-what-i-asked"),
    (re.compile(r"\byou\s+(?:misunderstood|got\s+(?:it|that|this)\s+wrong|didn'?t\s+understand)\b", re.IGNORECASE), "agent-misunderstood"),
    (re.compile(r"\bwrong\s+(?:approach|direction|file|place|way)\b", re.IGNORECASE), "wrong-approach"),
    (re.compile(r"(?:^|[.!?]\s+)incorrect\b", re.IGNORECASE | re.MULTILINE), "flagged-incorrect"),
    (re.compile(r"(?:^|[.!?\n]\s*)actually[,\s]", re.IGNORECASE), "actually-correction"),
    (re.compile(r"(?:^|[.!?\n]\s*)i\s+said\b", re.IGNORECASE), "i-said-reassert"),
    (re.compile(r"(?:^|[.!?\n]\s*)stop[,\s\-\u2013\u2014]", re.IGNORECASE), "stop-redirect"),
    (re.compile(r"(?:^|[.!?\n]\s*)no[,.\s\-\u2013\u2014]", re.IGNORECASE), "no-reversal"),
    (re.compile(r"\b(?:redo|re-do)\b", re.IGNORECASE), "redo-request"),
    (re.compile(r"\b(?:revert|roll\s+back|rollback)\b", re.IGNORECASE), "revert-request"),
    (re.compile(r"\bundo\b", re.IGNORECASE), "undo-request"),
    (re.compile(r"\b(?:go\s+back|start\s+over)\b", re.IGNORECASE), "go-back-request"),
    (re.compile(r"\bthat\s+broke\b", re.IGNORECASE), "that-broke"),
]

# System-injected prompt wrappers. When a user_request's text is a machine-injected
# wrapper it is NOT an operator correction; it is tooling noise.
_FRICTION_SKIP_WRAPPERS = (
    "<task-notification>",
    "<local-command-caveat>",
    "<command-name>",
    "<command-message>",
    "<system-reminder>",
)

# Negation guards: a marker word immediately preceded by a negation is NOT a
# rework request.
_NEGATED_UNDO_RE = re.compile(
    r"(?:do\s*n'?t|does\s*n'?t|did\s*n'?t|don'?t|dont|doesn'?t|didn'?t|not|never|no\s+need\s+to|so\s+(?:we|you|it)\s+(?:do\s*n'?t|don'?t|dont))\s+(?:\w+\s+){0,2}?(?:revert|undo|roll\s*back|rollback)\b",
    re.IGNORECASE,
)
# "go back to what you were doing" = RESUME, not a correction.
_GO_BACK_RESUME_RE = re.compile(
    r"go\s+back\s+to\s+(?:what|where|your|the\s+task|the\s+prior|doing)",
    re.IGNORECASE,
)


def scan_user_friction(text: str) -> List[str]:
    """Return distinct user-friction marker labels for correction/rework phrases.

    Conservative heuristic. Three deterministic false-positive guards:
      * SKIP machine-injected prompt wrappers entirely.
      * SUPPRESS negated `revert`/`undo` matches.
      * SUPPRESS the `go back to what you were doing` resume idiom.
    Empty list = no explicit friction marker = no candidate emitted.
    """
    if not text:
        return []
    stripped = text.lstrip()
    if stripped.startswith(_FRICTION_SKIP_WRAPPERS):
        return []
    found: List[str] = []
    for pat, label in USER_FRICTION_PATTERNS:
        if not pat.search(text):
            continue
        if label in ("revert-request", "undo-request") and _NEGATED_UNDO_RE.search(text):
            if not _has_unnegated_undo(text):
                continue
        if label == "go-back-request" and _GO_BACK_RESUME_RE.search(text):
            if not _has_non_resume_go_back(text):
                continue
        if label not in found:
            found.append(label)
    return found


def _has_unnegated_undo(text: str) -> bool:
    """True if text has a revert/undo/rollback mention that is NOT negated."""
    for m in re.finditer(r"\b(?:revert|undo|roll\s*back|rollback)\b", text, re.IGNORECASE):
        window = text[max(0, m.start() - 40): m.end() + 3]
        if not _NEGATED_UNDO_RE.search(window):
            return True
    return False


def _has_non_resume_go_back(text: str) -> bool:
    """True if text has a 'go back'/'start over' that is NOT the resume idiom."""
    for m in re.finditer(r"\b(?:go\s+back|start\s+over)\b", text, re.IGNORECASE):
        window = text[max(0, m.start()): m.end() + 30]
        if not _GO_BACK_RESUME_RE.search(window):
            return True
    return False


# ---------------------------------------------------------------------------
# Structured tool-error classification (deterministic)
# ---------------------------------------------------------------------------

def classify_tool_error(error_text: str, tool_name: str) -> str:
    """Coarse, deterministic failure taxonomy from a structured tool error."""
    low = error_text.lower()
    if "timed out" in low or "timeout" in low or "protocoltimeout" in low:
        return "mcp_timeout"
    if "has been closed" in low or "page has been closed" in low:
        return "process_error"
    if "has not been read yet" in low or "file does not exist" in low:
        return "tool_misuse"
    if "ignored by one of your .gitignore" in low or "use -f if you really want" in low:
        return "tool_misuse"
    if "permission" in low or "not allowed" in low or "denied" in low:
        return "permission"
    if "trustedhtml" in low or "property on 'element'" in low:
        return "runtime_error"
    if "exit code" in low and tool_name == "Bash":
        return "command_error"
    if "connection" in low or "network" in low or "econnrefused" in low:
        return "network_error"
    return "tool_error"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _content_to_text(content: Any) -> str:
    """Flatten a tool_result content (str or list of {type:text,text:...}) to text."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for b in content:
            if isinstance(b, dict):
                if b.get("type") == "text":
                    parts.append(b.get("text", ""))
                elif "text" in b:
                    parts.append(str(b.get("text", "")))
            elif isinstance(b, str):
                parts.append(b)
        return "\n".join(parts)
    return str(content) if content is not None else ""


def _extract_command(prompt: str) -> Optional[str]:
    """Extract a slash-command token from a user prompt."""
    m = re.search(r"<command-name>\s*/?([A-Za-z0-9:_\-]+)\s*</command-name>", prompt)
    if m:
        return "/" + m.group(1).lstrip("/")
    stripped = prompt.lstrip()
    m = re.match(r"(/[A-Za-z0-9:_\-]+)", stripped)
    if m:
        return m.group(1)
    return None


def _is_human_prompt(content: Any) -> bool:
    """A user entry is a human prompt when content is a str, or a list that
    contains at least one text block and NO tool_result block."""
    if isinstance(content, str):
        return True
    if isinstance(content, list) and content:
        has_text = any(isinstance(b, dict) and b.get("type") == "text" for b in content)
        has_tool_result = any(isinstance(b, dict) and b.get("type") == "tool_result" for b in content)
        return has_text and not has_tool_result
    return False


def _parse_iso(ts: str) -> Optional[datetime]:
    if not ts:
        return None
    try:
        return datetime.fromisoformat(ts.replace("Z", "+00:00"))
    except (ValueError, TypeError):
        return None


# ---------------------------------------------------------------------------
# Core parser
# ---------------------------------------------------------------------------

def parse_transcript(filepath: Path) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    """Parse a native CC transcript into a normalized event stream.

    Returns (events, meta) where meta carries the unknown bucket + counts.
    """
    events: List[Dict[str, Any]] = []
    unknown_counter: Counter = Counter()
    unknown_samples: List[str] = []

    session_id = ""
    first_ts: Optional[str] = None
    last_ts: Optional[str] = None
    resumed = False
    entrypoints: set = set()
    parse_errors = 0
    total_lines = 0

    tool_use_index: Dict[str, Dict[str, Any]] = {}
    pending_tasks: Dict[str, Dict[str, Any]] = {}

    raw_entries: List[Dict[str, Any]] = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total_lines += 1
            try:
                raw_entries.append(json.loads(line))
            except json.JSONDecodeError:
                parse_errors += 1

    # First pass: index every tool_use so results can be linked, and track session metadata.
    for e in raw_entries:
        if not session_id:
            session_id = e.get("sessionId", "") or ""
        ts = e.get("timestamp")
        if ts:
            if first_ts is None:
                first_ts = ts
            last_ts = ts
        ep = e.get("entrypoint")
        if ep:
            entrypoints.add(ep)
        msg = e.get("message")
        if isinstance(msg, dict) and isinstance(msg.get("content"), list):
            for b in msg["content"]:
                if isinstance(b, dict) and b.get("type") == "tool_use":
                    tid = b.get("id")
                    if tid:
                        tool_use_index[tid] = {
                            "name": b.get("name", ""),
                            "ts": ts,
                            "input": b.get("input", {}) if isinstance(b.get("input"), dict) else {},
                        }

    if any(ep and "resume" in str(ep).lower() for ep in entrypoints):
        resumed = True

    events.append({
        "type": "session_start",
        "ts": first_ts or "",
        "session": session_id,
        "detail": {"entrypoints": sorted(entrypoints)},
    })
    if resumed:
        events.append({
            "type": "session_resumed",
            "ts": first_ts or "",
            "session": session_id,
        })

    # Second pass: classify each entry into normalized events.
    for e in raw_entries:
        etype = e.get("type", "")
        ts = e.get("timestamp", "") or ""
        attribution_skill = e.get("attributionSkill")
        msg = e.get("message") if isinstance(e.get("message"), dict) else None
        content = msg.get("content") if msg else None

        # --- user entries -------------------------------------------------
        if etype == "user":
            if _is_human_prompt(content):
                if isinstance(content, str):
                    text = content
                else:
                    text = _content_to_text(content)
                ev = {
                    "type": "user_request",
                    "ts": ts,
                    "session": session_id,
                    "text": redact(text),
                }
                cmd = _extract_command(text)
                if cmd:
                    ev["command"] = cmd
                events.append(ev)
                markers = scan_user_friction(text)
                if markers:
                    events.append({
                        "type": "tool_error",
                        "ts": ts,
                        "session": session_id,
                        "tool": "(user)",
                        "is_error": True,
                        "error_source": "user_friction",
                        "error_class": "user_rework",
                        "detail": {"markers": markers},
                        "error_text": redact(text[:400]),
                    })
                continue

            if isinstance(content, list):
                handled_any = False
                for b in content:
                    if not isinstance(b, dict) or b.get("type") != "tool_result":
                        continue
                    handled_any = True
                    tid = b.get("tool_use_id")
                    src = tool_use_index.get(tid, {})
                    tool_name = src.get("name", "")
                    result_text = _content_to_text(b.get("content"))

                    if b.get("is_error"):
                        ev = {
                            "type": "tool_error",
                            "ts": ts,
                            "session": session_id,
                            "tool": tool_name or "unknown",
                            "tool_use_id": tid or "",
                            "is_error": True,
                            "error_source": "tool_result",
                            "error_class": classify_tool_error(result_text, tool_name),
                            "error_text": redact(result_text[:1000]),
                        }
                        events.append(ev)

                    if tid in pending_tasks:
                        launch = pending_tasks.pop(tid)
                        dur = None
                        d_start = _parse_iso(launch.get("ts", ""))
                        d_end = _parse_iso(ts)
                        if d_start and d_end:
                            dur = round((d_end - d_start).total_seconds(), 1)
                        comp = {
                            "type": "task_complete",
                            "ts": ts,
                            "session": session_id,
                            "tool": launch.get("tool", "Agent"),
                            "tool_use_id": tid,
                            "subagent_type": launch.get("subagent_type", "unknown"),
                            "agent": launch.get("subagent_type", "unknown"),
                            "is_error": bool(b.get("is_error")),
                            "text": redact(result_text[:2000]),
                        }
                        if dur is not None:
                            comp["duration_s"] = dur
                        events.append(comp)
                if not handled_any:
                    unknown_counter["user/other-list"] += 1
                    if len(unknown_samples) < 12:
                        unknown_samples.append(f"user list content: {str(content)[:120]}")
                continue

            unknown_counter[f"user/{type(content).__name__}"] += 1
            if len(unknown_samples) < 12:
                unknown_samples.append(f"user content={str(content)[:120]}")
            continue

        # --- assistant entries -------------------------------------------
        if etype == "assistant":
            if not isinstance(content, list):
                unknown_counter["assistant/no-content-list"] += 1
                continue
            text_parts: List[str] = []
            has_thinking = False
            for b in content:
                if not isinstance(b, dict):
                    continue
                bt = b.get("type")
                if bt == "thinking":
                    has_thinking = True
                elif bt == "text":
                    text_parts.append(b.get("text", ""))
                elif bt == "tool_use":
                    name = b.get("name", "")
                    tin = b.get("input", {}) if isinstance(b.get("input"), dict) else {}
                    ev_type, extra = classify_tool(name, tin)
                    if ev_type == "task_launch":
                        launch = {
                            "type": "task_launch",
                            "ts": ts,
                            "session": session_id,
                            "tool": name,
                            "tool_use_id": b.get("id", ""),
                            "subagent_type": extra.get("subagent_type", "unknown"),
                            "agent": extra.get("agent", "unknown"),
                            "detail": redact({"description": tin.get("description", "")}),
                        }
                        events.append(launch)
                        if b.get("id"):
                            pending_tasks[b["id"]] = {
                                "tool": name,
                                "ts": ts,
                                "subagent_type": extra.get("subagent_type", "unknown"),
                            }
                    elif ev_type:
                        ev = {
                            "type": ev_type,
                            "ts": ts,
                            "session": session_id,
                            "tool": name,
                            "tool_use_id": b.get("id", ""),
                        }
                        if attribution_skill and ev_type != "skill_invocation":
                            ev["skill"] = attribution_skill
                        ev.update(redact(extra))
                        events.append(ev)
                    else:
                        unknown_counter[f"tool_use/{name}"] += 1
                        if len(unknown_samples) < 12 and name not in NON_DOMAIN_TOOLS:
                            unknown_samples.append(f"unclassified tool_use: {name}")

            joined = "\n".join(p for p in text_parts if p).strip()
            if joined:
                ev = {
                    "type": "orchestrator_response",
                    "ts": ts,
                    "session": session_id,
                    "text": redact(joined[:2000]),
                    "has_thinking": has_thinking,
                }
                if attribution_skill:
                    ev["skill"] = attribution_skill
                events.append(ev)
                for cls in scan_narrative_failures(joined):
                    events.append({
                        "type": "tool_error",
                        "ts": ts,
                        "session": session_id,
                        "tool": "(narrative)",
                        "is_error": True,
                        "error_source": "narrative",
                        "error_class": cls,
                        "error_text": redact(_narrative_excerpt(joined, cls)),
                    })
            elif not text_parts and not any(
                isinstance(b, dict) and b.get("type") in ("tool_use", "thinking") for b in content
            ):
                unknown_counter["assistant/empty"] += 1
            continue

        # --- bookkeeping / non-event entry types --------------------------
        if etype in BOOKKEEPING_TYPES:
            unknown_counter[f"bookkeeping/{etype}"] += 1
            continue

        # --- anything else ------------------------------------------------
        unknown_counter[f"untyped/{etype or 'none'}"] += 1
        if len(unknown_samples) < 12:
            unknown_samples.append(f"unhandled entry type={etype}")

    session_duration: Optional[float] = None
    d0 = _parse_iso(first_ts or "")
    d1 = _parse_iso(last_ts or "")
    if d0 and d1:
        session_duration = round((d1 - d0).total_seconds(), 1)
    end_ev: Dict[str, Any] = {
        "type": "session_end",
        "ts": last_ts or "",
        "session": session_id,
    }
    if session_duration is not None:
        end_ev["duration_s"] = session_duration
    events.append(end_ev)

    for ev in events:
        ev.setdefault("source", "transcript")

    meta = {
        "session": session_id,
        "transcript": str(filepath),
        "source": "transcript",
        "fidelity": "full",
        "total_lines": total_lines,
        "parse_errors": parse_errors,
        "first_ts": first_ts,
        "last_ts": last_ts,
        "session_duration_s": session_duration,
        "resumed": resumed,
        "unknown": dict(unknown_counter),
        "unknown_samples": unknown_samples,
    }
    return events, meta


def _narrative_excerpt(text: str, cls: str) -> str:
    """Return a short excerpt around the first matching narrative-failure phrase."""
    for pat, c in NARRATIVE_FAILURE_PATTERNS:
        if c == cls:
            m = pat.search(text)
            if m:
                i = m.start()
                return text[max(0, i - 60):i + 120].strip()
    return text[:120].strip()


# ---------------------------------------------------------------------------
# Summary (human-readable, to stderr)
# ---------------------------------------------------------------------------

def summarize(events: List[Dict[str, Any]], meta: Dict[str, Any]) -> str:
    by_type = Counter(ev["type"] for ev in events)
    errors = [ev for ev in events if ev.get("is_error")]
    err_by_source = Counter(ev.get("error_source", "?") for ev in errors)
    err_by_class = Counter(ev.get("error_class", "?") for ev in errors)

    lines = []
    lines.append(f"Session:     {meta['session']}")
    # File name only: the full path holds the person's home folder and user name.
    lines.append(f"Transcript:  {Path(str(meta['transcript'])).name}")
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
    lines.append(f"Errors captured: {len(errors)}")
    lines.append(f"  by source: {dict(err_by_source)}")
    lines.append(f"  by class:  {dict(err_by_class)}")
    for ev in errors:
        lines.append(f"  - [{ev.get('error_source')}/{ev.get('error_class')}] "
                     f"{ev.get('tool')}: {str(ev.get('error_text',''))[:90]}")
    lines.append("")
    unknown = meta.get("unknown", {})
    lines.append(f"Unknown / non-event bucket ({sum(unknown.values())} entries):")
    for k, c in sorted(unknown.items(), key=lambda x: -x[1]):
        lines.append(f"  {c:5d}  {k}")
    if meta.get("unknown_samples"):
        lines.append("  samples:")
        for s in meta["unknown_samples"]:
            lines.append(f"    - {s}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Parse a native Claude Code transcript into a normalized event stream.",
    )
    parser.add_argument("transcript", help="Path to a .jsonl transcript OR a (partial) session id")
    parser.add_argument("--out", "-o", help="Write the JSON event stream to this path (default: stdout)")
    parser.add_argument("--summary", action="store_true", help="Print a human-readable summary to stderr")
    args = parser.parse_args()

    filepath = resolve_transcript(args.transcript)
    if not filepath:
        print(f"Transcript not found: {args.transcript}", file=sys.stderr)
        print("Looked in:", file=sys.stderr)
        for d in transcript_dirs():
            print(f"  {d}", file=sys.stderr)
        sys.exit(1)

    events, meta = parse_transcript(filepath)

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
