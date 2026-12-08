#!/usr/bin/env python3
"""
Generate Summary - Create narrative markdown summaries from JSONL session logs.

Usage:
    python3 generate-summary.py --daily                    # Today's summary
    python3 generate-summary.py --daily 2026-01-27         # Specific date
    python3 generate-summary.py --weekly                   # Current week
    python3 generate-summary.py --weekly 2026-W04          # Specific week
    python3 generate-summary.py --project "clients/acme"   # Project-specific
    python3 generate-summary.py --session <session_id>     # Single session
    python3 generate-summary.py --stdout                   # Output to terminal

Reads session journals from logs/sessions/ (in-repo, optional). When that
substrate is absent, the script reports that no sessions were found and exits
cleanly. Output goes to knowledge/summaries/daily/ or knowledge/summaries/weekly/.

Design Philosophy: "Surface the raw material. Don't over-process."
- Show what actually happened (narrative excerpts, not counts)
- Preserve the good stuff (key recommendations, decisions, insights)
- Organize by usefulness (accomplishments, decisions, content fodder)
- Connect to goals (what moved the needle on this period's priorities?)
"""

import argparse
import json
import os
import re
import sys
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple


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
PROJECT_DIR = find_project_root()
SESSIONS_DIR = PROJECT_DIR / "logs" / "sessions"
SUMMARIES_DIR = PROJECT_DIR / "knowledge" / "summaries"
GOALS_FILE = PROJECT_DIR / "business" / "goals.md"

# Configuration
MAX_RESULT_CHARS = 500  # How much of agent results to show
MAX_USER_PROMPTS = 20   # How many user prompts in content fodder

# Frustration indicator keywords
FRUSTRATION_KEYWORDS = [
    "again", "still", "why isn't", "doesn't work", "confused", "frustrated",
    "not working", "broken", "failed", "wrong", "incorrect", "help me understand",
    "what am i doing wrong", "stuck", "can't figure", "keeps failing"
]


def parse_jsonl_file(filepath: Path) -> Tuple[Dict, List[Dict]]:
    """
    Parse a JSONL file, handling YAML frontmatter.
    Returns (frontmatter_dict, entries_list)
    """
    entries = []
    frontmatter = {}

    if not filepath.exists():
        return frontmatter, entries

    with open(filepath, 'r') as f:
        in_frontmatter = False
        frontmatter_lines = []

        for line in f:
            line_stripped = line.strip()
            if not line_stripped:
                continue
            if line_stripped == '---':
                if not in_frontmatter and not frontmatter_lines:
                    in_frontmatter = True
                else:
                    in_frontmatter = False
                    # Parse frontmatter
                    for fm_line in frontmatter_lines:
                        if ':' in fm_line:
                            key, value = fm_line.split(':', 1)
                            frontmatter[key.strip()] = value.strip()
                continue
            if in_frontmatter:
                frontmatter_lines.append(line_stripped)
                continue
            try:
                entries.append(json.loads(line))
            except json.JSONDecodeError:
                continue

    return frontmatter, entries


def get_sessions_for_date(date: datetime) -> List[Path]:
    """Get all session files for a specific date."""
    date_str = date.strftime("%Y-%m-%d")
    month_dir = SESSIONS_DIR / date.strftime("%Y-%m")
    if not month_dir.exists():
        return []
    return list(month_dir.glob(f"{date_str}_*.jsonl"))


def get_sessions_for_week(year: int, week: int) -> List[Path]:
    """Get all session files for a specific ISO week."""
    sessions = []
    # Get Monday of the week
    jan4 = datetime(year, 1, 4)
    start_of_week = jan4 + timedelta(weeks=week-1, days=-jan4.weekday())

    for i in range(7):
        day = start_of_week + timedelta(days=i)
        sessions.extend(get_sessions_for_date(day))

    return sessions


def get_sessions_for_project(project_filter: str) -> List[Path]:
    """Get all sessions that touched a specific project."""
    matching_sessions = []
    if not SESSIONS_DIR.exists():
        return matching_sessions
    for month_dir in SESSIONS_DIR.iterdir():
        if not month_dir.is_dir():
            continue
        for session_file in month_dir.glob("*.jsonl"):
            _, entries = parse_jsonl_file(session_file)
            for entry in entries:
                data = entry.get("data", {})
                file_path = data.get("file", "") or data.get("file_path", "")
                if project_filter in file_path:
                    matching_sessions.append(session_file)
                    break
    return matching_sessions


def extract_project_from_path(filepath: str) -> Tuple[str, str]:
    """
    Extract a project category and name from a file path.
    Returns (category, project_name).
    Handles both absolute paths and relative paths. Categories map to the
    generic 10x-operator workspace layout; unknown paths fall to "other".
    """
    if not filepath:
        return ("system", "system")

    filepath = filepath.replace("\\", "/")

    # business/clients/<name> or top-level clients/<name>
    if filepath.startswith("clients/") or "/clients/" in filepath:
        match = re.search(r'clients/([^/]+)', filepath)
        name = match.group(1) if match else "unknown"
        return ("clients", name)

    elif filepath.startswith("projects/") or "/projects/" in filepath:
        match = re.search(r'projects/([^/]+)', filepath)
        name = match.group(1) if match else "unknown"
        return ("projects", name)

    elif filepath.startswith("content/") or "/content/" in filepath:
        return ("content", "content")

    # Handle .claude paths (both relative and absolute)
    elif filepath.startswith(".claude/") or "/.claude/" in filepath:
        if "/skills/" in filepath or filepath.startswith(".claude/skills/"):
            match = re.search(r'skills/([^/]+)', filepath)
            skill_name = match.group(1) if match else "skills"
            return ("system", f"skill-{skill_name}")
        elif "/scripts/" in filepath or filepath.startswith(".claude/scripts/"):
            return ("system", "scripts")
        elif "/agents/" in filepath or filepath.startswith(".claude/agents/"):
            return ("system", "agents")
        return ("system", "harness")

    elif filepath.startswith("docs/") or "/docs/" in filepath:
        return ("docs", "documentation")

    elif filepath.startswith("knowledge/") or "/knowledge/" in filepath:
        return ("knowledge", "knowledge")

    elif filepath.startswith("templates/") or "/templates/" in filepath:
        return ("templates", "templates")

    elif filepath.startswith("logs/") or "/logs/" in filepath:
        return ("system", "logs")

    # Root level files
    elif "/" not in filepath or filepath.count("/") == 0:
        return ("system", "root-config")

    return ("other", "other")


def load_goals() -> List[Dict[str, Any]]:
    """Load goals from goals.md file with keywords for matching."""
    goals = []
    if not GOALS_FILE.exists():
        return goals

    with open(GOALS_FILE, 'r') as f:
        in_goals_section = False
        current_category = ""
        seen_quarter = False

        for line in f:
            line = line.strip()

            # Track section headers
            if line.startswith("### "):
                current_category = line[4:].strip()
                in_goals_section = True
                continue
            if line.startswith("## Q") and "Goals" in line:
                # The newest quarter sits on top; older quarters are history.
                if seen_quarter:
                    break
                seen_quarter = True
                in_goals_section = True
                continue
            if in_goals_section and line.startswith("## ") and "Goals" not in line:
                in_goals_section = False

            if in_goals_section and line.startswith("- ["):
                match = re.match(r'- \[[x ]\] (.+)', line)
                if match:
                    goal_text = match.group(1)
                    keywords = extract_goal_keywords(goal_text)
                    goals.append({
                        "text": goal_text,
                        "category": current_category,
                        "keywords": keywords,
                        "completed": "[x]" in line
                    })

    return goals


def extract_goal_keywords(goal_text: str) -> List[str]:
    """Extract keywords from a goal for activity matching."""
    goal_lower = goal_text.lower()
    keywords = []

    # Common goal terms and their related activity terms
    keyword_mappings = {
        "client": ["client", "consulting", "engagement", "proposal"],
        "content": ["content", "post", "article", "blog", "publish", "newsletter"],
        "agent": ["agent", "skill", "automation", "system", "workflow"],
        "research": ["research", "analysis", "report"],
        "onboarding": ["onboarding", "delivery", "client"],
        "voice": ["voice", "brand", "content"],
        "product": ["product", "offer", "launch", "feature"],
    }

    for key, related in keyword_mappings.items():
        if key in goal_lower:
            keywords.extend(related)

    # Also add individual words from the goal
    words = re.findall(r'\b\w{4,}\b', goal_lower)
    keywords.extend(words)

    return list(set(keywords))


def aggregate_sessions(session_files: List[Path]) -> Dict[str, Any]:
    """Aggregate data from multiple session files with full data capture."""
    agg = {
        "sessions": [],
        "total_duration_seconds": 0,
        "user_requests": [],
        "tasks": [],
        "strategic_discussions": [],
        "files_written": [],
        "git_commits": [],
        "skill_invokes": [],
        "errors": [],
        "by_project": defaultdict(lambda: {"files": [], "commits": [], "tasks": [], "activity": []}),
        "by_agent": defaultdict(lambda: {
            "launched": 0, "completed": 0, "failed": 0,
            "tools_used": [], "duration_total": 0, "tasks": []
        }),
    }

    for session_file in session_files:
        frontmatter, entries = parse_jsonl_file(session_file)
        if not entries:
            continue

        session_info = {
            "file": session_file.name,
            "session_id": frontmatter.get("session_id", ""),
            "session_name": frontmatter.get("session_name", ""),
            "session_purpose": frontmatter.get("session_purpose", ""),
            "entries": len(entries),
            "start": None,
            "end": None,
        }

        for entry in entries:
            entry_type = entry.get("type", "")
            data = entry.get("data", {})
            timestamp = entry.get("timestamp", "")

            # Track session timing
            if timestamp:
                if not session_info["start"]:
                    session_info["start"] = timestamp
                session_info["end"] = timestamp

            # User requests - capture FULL prompts
            if entry_type == "user_request":
                prompt = data.get("prompt", "")
                agg["user_requests"].append({
                    "prompt": prompt,
                    "timestamp": timestamp,
                    "tags": entry.get("tags", []),
                    "session": session_info["session_name"]
                })

            # Task launches
            elif entry_type == "task_launch":
                agent = data.get("subagent_type", "unknown")
                task_id = data.get("task_id") or entry.get("task_id", "")
                agg["tasks"].append({
                    "task_id": task_id,
                    "agent": agent,
                    "description": data.get("description", ""),
                    "prompt": data.get("prompt", ""),
                    "status": "launched",
                    "timestamp": timestamp
                })
                agg["by_agent"][agent]["launched"] += 1

            # Task completions - capture full results and key_outputs
            elif entry_type == "task_complete":
                agent = data.get("subagent_type", "unknown")
                status = entry.get("status", "completed")
                task_id = data.get("task_id") or entry.get("task_id", "")

                result = data.get("result", "")
                key_outputs = data.get("key_outputs", [])
                duration = data.get("duration_seconds", 0)
                tools_used = data.get("tools_used", [])
                files_modified = data.get("files_modified", [])

                task_info = {
                    "task_id": task_id,
                    "agent": agent,
                    "description": data.get("description", ""),
                    "result": result[:MAX_RESULT_CHARS] if result else "",
                    "result_full": result,
                    "key_outputs": key_outputs,
                    "duration_seconds": duration,
                    "tools_used": tools_used,
                    "files_modified": files_modified,
                    "status": status,
                    "timestamp": timestamp
                }

                agg["by_agent"][agent]["completed"] += 1
                if status in ("failed", "error"):
                    agg["by_agent"][agent]["failed"] += 1
                agg["by_agent"][agent]["tools_used"].extend(tools_used)
                agg["by_agent"][agent]["duration_total"] += duration
                agg["by_agent"][agent]["tasks"].append(task_info)

                # Track strategic discussions from a strategy/advisor agent
                if "advisor" in agent or "strateg" in agent:
                    agg["strategic_discussions"].append({
                        "description": data.get("description", ""),
                        "result": result,
                        "key_outputs": key_outputs,
                        "timestamp": timestamp,
                        "duration_seconds": duration
                    })

                # Track files modified by project
                for f in files_modified:
                    cat, proj = extract_project_from_path(f)
                    agg["by_project"][f"{cat}/{proj}"]["files"].append(f)
                    agg["by_project"][f"{cat}/{proj}"]["activity"].append(task_info)

                # Update task status in tasks list
                for task in reversed(agg["tasks"]):
                    if task.get("task_id") == task_id or (
                        task["agent"] == agent and task["status"] == "launched"
                    ):
                        task["status"] = status
                        task["result"] = result[:MAX_RESULT_CHARS] if result else ""
                        task["result_full"] = result
                        task["key_outputs"] = key_outputs
                        task["duration"] = duration
                        break

            # File writes
            elif entry_type == "file_write":
                filepath = data.get("file", "")
                operation = data.get("operation", "write")
                agg["files_written"].append({
                    "file": filepath,
                    "operation": operation,
                    "timestamp": timestamp,
                    "bytes": data.get("bytes", 0),
                    "lines": data.get("lines", 0)
                })
                cat, proj = extract_project_from_path(filepath)
                agg["by_project"][f"{cat}/{proj}"]["files"].append(filepath)

            # Git commits
            elif entry_type == "git_commit":
                agg["git_commits"].append({
                    "message": data.get("message", ""),
                    "hash": data.get("hash", ""),
                    "timestamp": timestamp
                })

            # Skill invocations
            elif entry_type == "skill_invoke":
                agg["skill_invokes"].append({
                    "skill": data.get("skill", ""),
                    "args": data.get("args", ""),
                    "timestamp": timestamp
                })

            # Errors - capture full details
            elif entry_type == "tool_error":
                agg["errors"].append({
                    "tool": data.get("display_name", data.get("tool", "")),
                    "error": data.get("error", ""),
                    "timestamp": timestamp,
                    "input_summary": data.get("input_summary", "")
                })

            # Session end duration
            elif entry_type == "session_end":
                duration = data.get("duration_minutes", 0) * 60
                agg["total_duration_seconds"] += duration

        # Calculate session duration from timestamps
        if session_info["start"] and session_info["end"]:
            try:
                start = datetime.fromisoformat(session_info["start"].replace("Z", "+00:00"))
                end = datetime.fromisoformat(session_info["end"].replace("Z", "+00:00"))
                session_info["duration_seconds"] = (end - start).total_seconds()
            except Exception:
                pass

        agg["sessions"].append(session_info)

    return agg


def extract_strategic_discussions(agg: Dict) -> List[Dict]:
    """Extract and format strategic discussions from a strategy/advisor agent."""
    discussions = []

    for disc in agg.get("strategic_discussions", []):
        result = disc.get("result", "")

        recommendation = ""
        questions = []

        if "Recommendation:" in result:
            rec_match = re.search(r'Recommendation:(.+?)(?:\n\n|\n###|\Z)', result, re.DOTALL)
            if rec_match:
                recommendation = rec_match.group(1).strip()[:300]

        if "Socratic" in result or "Question" in result:
            q_matches = re.findall(r'\d+\.\s+\*\*([^*]+)\*\*', result)
            questions = q_matches[:5]

        discussions.append({
            "topic": disc.get("description", "Strategic Discussion"),
            "result_excerpt": result[:MAX_RESULT_CHARS] if result else "",
            "key_outputs": disc.get("key_outputs", []),
            "recommendation": recommendation,
            "questions": questions,
            "duration": disc.get("duration_seconds", 0)
        })

    return discussions


def extract_content_fodder(agg: Dict) -> Dict[str, List]:
    """Extract content fodder: questions, insights, struggles."""
    fodder = {
        "questions": [],
        "insights": [],
        "struggles": [],
    }

    # User questions (full prompts)
    for req in agg["user_requests"][:MAX_USER_PROMPTS]:
        prompt = req.get("prompt", "")
        if len(prompt) > 30:
            fodder["questions"].append({
                "prompt": prompt,
                "timestamp": req.get("timestamp", "")
            })

    # Extract insights from key_outputs
    for agent, data in agg["by_agent"].items():
        for task in data.get("tasks", []):
            for output in task.get("key_outputs", [])[:3]:
                if len(output) > 20:
                    fodder["insights"].append({
                        "insight": output,
                        "source": agent
                    })

    # Struggles from errors and frustration keywords
    for err in agg["errors"]:
        fodder["struggles"].append({
            "type": "error",
            "tool": err.get("tool", ""),
            "description": err.get("error", "")[:200]
        })

    # Check for frustration in user prompts
    for req in agg["user_requests"]:
        prompt_lower = req.get("prompt", "").lower()
        for keyword in FRUSTRATION_KEYWORDS:
            if keyword in prompt_lower:
                fodder["struggles"].append({
                    "type": "frustration",
                    "indicator": keyword,
                    "context": req.get("prompt", "")[:200]
                })
                break

    return fodder


def map_to_goals(agg: Dict, goals: List[Dict]) -> List[Dict]:
    """Map session activity to strategic goals."""
    goal_progress = []

    activity_text = ""
    for req in agg["user_requests"]:
        activity_text += " " + req.get("prompt", "").lower()
    for task in agg["tasks"]:
        activity_text += " " + task.get("description", "").lower()
    for fw in agg["files_written"]:
        activity_text += " " + fw.get("file", "").lower()
    for proj in agg["by_project"]:
        activity_text += " " + proj.lower()

    for goal in goals:
        matches = []
        for keyword in goal.get("keywords", []):
            if keyword in activity_text:
                matches.append(keyword)

        if len(matches) >= 3:
            progress = "Direct activity"
            specifics = []
            for proj, data in agg["by_project"].items():
                for keyword in matches:
                    if keyword in proj.lower():
                        specifics.append(f"{len(data['files'])} files in {proj}")
                        break
            if specifics:
                progress = "; ".join(specifics[:2])
        elif len(matches) >= 1:
            progress = f"Related activity ({', '.join(matches[:2])})"
        else:
            progress = "No direct activity"

        goal_progress.append({
            "goal": goal["text"],
            "category": goal.get("category", ""),
            "progress": progress,
            "matches": matches
        })

    return goal_progress


def analyze_error_patterns(agg: Dict) -> Dict[str, Any]:
    """Analyze errors to find patterns and recurring issues."""
    patterns = {
        "by_tool": defaultdict(list),
        "by_type": defaultdict(list),
        "total": len(agg["errors"]),
        "recommendations": []
    }

    for err in agg["errors"]:
        tool = err.get("tool", "unknown")
        error_msg = err.get("error", "")

        patterns["by_tool"][tool].append(error_msg[:100])

        error_lower = error_msg.lower()
        if "timeout" in error_lower:
            patterns["by_type"]["timeout"].append(tool)
        elif "permission" in error_lower or "access" in error_lower:
            patterns["by_type"]["permission"].append(tool)
        elif "not found" in error_lower or "missing" in error_lower:
            patterns["by_type"]["not_found"].append(tool)
        elif "connection" in error_lower or "network" in error_lower:
            patterns["by_type"]["network"].append(tool)
        else:
            patterns["by_type"]["other"].append(tool)

    for tool, errors in patterns["by_tool"].items():
        if len(errors) >= 3:
            patterns["recommendations"].append(
                f"Tool '{tool}' had {len(errors)} errors - consider investigating"
            )

    return patterns


def detect_repeated_questions(agg: Dict) -> List[Dict]:
    """Detect similar questions asked multiple times."""
    repeated = []
    prompts = [req.get("prompt", "") for req in agg["user_requests"]]

    prompt_keywords = []
    for prompt in prompts:
        words = set(re.findall(r'\b\w{5,}\b', prompt.lower()))
        prompt_keywords.append(words)

    seen_pairs = set()
    for i, words_i in enumerate(prompt_keywords):
        if len(words_i) < 3:
            continue
        for j, words_j in enumerate(prompt_keywords):
            if i >= j or len(words_j) < 3:
                continue
            pair_key = (min(i, j), max(i, j))
            if pair_key in seen_pairs:
                continue

            overlap = words_i & words_j
            if len(overlap) >= 3 and len(overlap) / min(len(words_i), len(words_j)) > 0.5:
                seen_pairs.add(pair_key)
                repeated.append({
                    "prompt1": prompts[i][:100],
                    "prompt2": prompts[j][:100],
                    "common_keywords": list(overlap)[:5]
                })

    return repeated


def detect_frustration(agg: Dict) -> List[Dict]:
    """Detect frustration indicators in user prompts."""
    frustrations = []

    for req in agg["user_requests"]:
        prompt = req.get("prompt", "")
        prompt_lower = prompt.lower()

        for keyword in FRUSTRATION_KEYWORDS:
            if keyword in prompt_lower:
                frustrations.append({
                    "indicator": keyword,
                    "prompt": prompt[:150],
                    "timestamp": req.get("timestamp", "")
                })
                break

    return frustrations


def generate_narrative_accomplishments(agg: Dict) -> Dict[str, List]:
    """Generate narrative accomplishments from file and task data."""
    accomplishments = {
        "shipped": [],
        "decisions": [],
        "in_progress": []
    }

    for proj_key, proj_data in agg["by_project"].items():
        if not proj_data["files"]:
            continue

        unique_files = list(set(Path(f).name for f in proj_data["files"]))
        cat, proj = proj_key.split("/", 1)

        if len(unique_files) >= 1:
            has_skill = any("SKILL.md" in f or "skill" in f.lower() for f in unique_files)
            has_script = any(f.endswith(".py") or f.endswith(".js") for f in unique_files)
            has_docs = any(f.endswith(".md") and "SKILL" not in f for f in unique_files)

            description = ""
            if has_skill:
                description = f"Created/updated skill with {len(unique_files)} files"
            elif has_script:
                description = f"Built scripts ({len([f for f in unique_files if f.endswith('.py') or f.endswith('.js')])} files)"
            elif has_docs:
                description = f"Documentation updates ({len(unique_files)} files)"
            else:
                description = f"Modified {len(unique_files)} files"

            accomplishments["shipped"].append({
                "project": proj,
                "category": cat,
                "description": description,
                "files": unique_files[:5]
            })

    for disc in agg.get("strategic_discussions", []):
        result = disc.get("result", "")
        if "Decision:" in result or "decided" in result.lower():
            accomplishments["decisions"].append({
                "topic": disc.get("description", "Decision"),
                "detail": disc.get("key_outputs", [""])[:2]
            })

    for task in agg["tasks"]:
        if task.get("status") == "launched":
            accomplishments["in_progress"].append({
                "agent": task.get("agent", ""),
                "description": task.get("description", "")
            })

    return accomplishments


def format_duration(seconds: float) -> str:
    """Format seconds into human-readable duration."""
    if seconds < 60:
        return f"{int(seconds)}s"
    elif seconds < 3600:
        return f"{int(seconds/60)}m"
    else:
        hours = seconds / 3600
        return f"{hours:.1f}h"


def generate_daily_summary(agg: Dict, date: datetime) -> str:
    """Generate daily summary markdown following the design spec."""
    lines = []
    date_str = date.strftime("%Y-%m-%d")

    session_names = [s["session_name"] for s in agg["sessions"] if s["session_name"]]
    session_purposes = [s["session_purpose"] for s in agg["sessions"] if s["session_purpose"]]

    lines.append(f"# Daily Summary: {date_str}")
    lines.append("")
    session_line = f"**Sessions:** {len(agg['sessions'])} | **Duration:** {format_duration(agg['total_duration_seconds'])}"
    if session_names:
        session_line += f" | **Names:** {', '.join(session_names)}"
    lines.append(session_line)
    if session_purposes:
        lines.append(f"**Purpose:** {session_purposes[0]}")
    lines.append("")
    lines.append("---")
    lines.append("")

    accomplishments = generate_narrative_accomplishments(agg)
    lines.append("## What I Accomplished")
    lines.append("")

    lines.append("### Shipped")
    if accomplishments["shipped"]:
        for item in accomplishments["shipped"]:
            lines.append(f"- **{item['project']}:** {item['description']}")
            for f in item["files"][:3]:
                lines.append(f"  - `{f}`")
    else:
        lines.append("- No completed deliverables tracked")
    lines.append("")

    lines.append("### Decisions Made")
    if accomplishments["decisions"]:
        for i, dec in enumerate(accomplishments["decisions"], 1):
            lines.append(f"{i}. **{dec['topic']}**")
            for detail in dec["detail"]:
                if detail:
                    lines.append(f"   - {detail}")
    else:
        lines.append("- No explicit decisions captured")
    lines.append("")

    if accomplishments["in_progress"]:
        lines.append("### In Progress")
        for item in accomplishments["in_progress"][:5]:
            lines.append(f"- **{item['agent']}:** {item['description'][:80]}")
        lines.append("")

    lines.append("---")
    lines.append("")

    strategic = extract_strategic_discussions(agg)
    if strategic:
        lines.append("## Strategic Discussions")
        lines.append("")

        for disc in strategic:
            lines.append(f"### {disc['topic']}")
            lines.append("")

            if disc["result_excerpt"]:
                excerpt_lines = disc["result_excerpt"].split('\n')[:10]
                for line in excerpt_lines:
                    lines.append(f"> {line}")
                if len(disc["result_excerpt"]) >= MAX_RESULT_CHARS:
                    lines.append("> [...]")
            lines.append("")

            if disc["questions"]:
                lines.append("**Key Questions Raised:**")
                for q in disc["questions"][:3]:
                    lines.append(f"- {q}")
                lines.append("")

            if disc["recommendation"]:
                lines.append(f"**Recommendation:** {disc['recommendation']}")
                lines.append("")

            if disc["key_outputs"]:
                lines.append("**Key Outputs:**")
                for output in disc["key_outputs"][:5]:
                    lines.append(f"- {output}")
                lines.append("")

        lines.append("---")
        lines.append("")

    lines.append("## Agent Activity")
    lines.append("")

    total_launched = sum(a["launched"] for a in agg["by_agent"].values())
    total_completed = sum(a["completed"] for a in agg["by_agent"].values())

    for agent, stats in sorted(agg["by_agent"].items(), key=lambda x: -x[1]["completed"]):
        if stats["completed"] == 0 and stats["launched"] == 0:
            continue

        avg_duration = stats["duration_total"] / stats["completed"] if stats["completed"] > 0 else 0
        lines.append(f"### {agent} ({stats['completed']} tasks, avg {format_duration(avg_duration)})")

        for task in stats["tasks"][:3]:
            lines.append(f"**Task:** {task.get('description', 'Task')}")
            if task.get("result"):
                result_preview = task["result"][:300].replace('\n', '\n> ')
                lines.append(f"> {result_preview}")
                if len(task["result"]) >= 300:
                    lines.append("> [...]")

            if task.get("key_outputs"):
                lines.append("**Key Outputs:**")
                for output in task["key_outputs"][:3]:
                    lines.append(f"- {output}")
            lines.append("")

    lines.append("---")
    lines.append("")

    goals = load_goals()
    if goals:
        goal_progress = map_to_goals(agg, goals)

        lines.append("## Goal Alignment")
        lines.append("")
        lines.append("| Goal | Today's Progress |")
        lines.append("|------|------------------|")
        for gp in goal_progress[:10]:
            goal_text = gp["goal"][:50] + "..." if len(gp["goal"]) > 50 else gp["goal"]
            lines.append(f"| {goal_text} | {gp['progress']} |")
        lines.append("")

        moved_needle = [gp for gp in goal_progress if "Direct" in gp["progress"] or len(gp.get("matches", [])) >= 2]
        if moved_needle:
            lines.append("### What Moved the Needle")
            for gp in moved_needle[:3]:
                lines.append(f"- {gp['goal'][:60]}: {gp['progress']}")
            lines.append("")

        lines.append("---")
        lines.append("")

    fodder = extract_content_fodder(agg)
    lines.append("## Content Fodder")
    lines.append("")

    lines.append("### Questions I Asked")
    lines.append("*(Full prompts - content gold)*")
    lines.append("")
    for i, q in enumerate(fodder["questions"][:10], 1):
        prompt = q["prompt"]
        if len(prompt) > 300:
            prompt = prompt[:300] + "..."
        lines.append(f'{i}. "{prompt}"')
        lines.append("")

    if fodder["insights"]:
        lines.append("### Insights & Realizations")
        for insight in fodder["insights"][:10]:
            lines.append(f"- {insight['insight']}")
        lines.append("")

    if fodder["struggles"]:
        lines.append("### Struggles & Blockers")
        for struggle in fodder["struggles"][:5]:
            if struggle["type"] == "error":
                lines.append(f"- **[{struggle['tool']}]** {struggle['description'][:100]}")
            else:
                lines.append(f"- **[{struggle['indicator']}]** {struggle['context'][:100]}...")
        lines.append("")

    lines.append("---")
    lines.append("")

    lines.append("## System Diagnostics")
    lines.append("")

    error_patterns = analyze_error_patterns(agg)
    if error_patterns["total"] > 0:
        lines.append("### Error Patterns")
        for tool, errors in error_patterns["by_tool"].items():
            lines.append(f"- **{tool}:** {len(errors)} error(s)")
            if len(errors) <= 3:
                for err in errors:
                    lines.append(f"  - {err[:80]}")
        lines.append("")

        if error_patterns["recommendations"]:
            for rec in error_patterns["recommendations"]:
                lines.append(f"*{rec}*")
            lines.append("")

    repeated = detect_repeated_questions(agg)
    if repeated:
        lines.append("### Repeated Questions")
        lines.append("*(Opportunities for automation/documentation)*")
        for rep in repeated[:3]:
            lines.append(f"- Similar prompts about: {', '.join(rep['common_keywords'][:3])}")
        lines.append("")

    frustrations = detect_frustration(agg)
    if frustrations:
        lines.append("### Frustration Indicators")
        for frust in frustrations[:5]:
            lines.append(f"- **[{frust['indicator']}]** \"{frust['prompt'][:80]}...\"")
        lines.append("")

    opportunities = []
    if repeated:
        opportunities.append("Consider creating documentation or a skill for repeated question patterns")
    if error_patterns["by_tool"]:
        most_errors = max(error_patterns["by_tool"].items(), key=lambda x: len(x[1]))
        if len(most_errors[1]) >= 2:
            opportunities.append(f"Investigate recurring {most_errors[0]} errors")
    if frustrations:
        opportunities.append("Review frustration points for workflow improvements")

    if opportunities:
        lines.append("### Improvement Opportunities")
        for opp in opportunities:
            lines.append(f"- {opp}")
        lines.append("")

    lines.append("---")
    lines.append("")

    lines.append("## By Project")
    lines.append("")

    for proj_key, proj_data in sorted(agg["by_project"].items(), key=lambda x: -len(x[1]["files"])):
        if not proj_data["files"]:
            continue

        unique_files = list(set(Path(f).name for f in proj_data["files"]))
        cat, proj_name = proj_key.split("/", 1)

        lines.append(f"### {proj_name} ({cat})")
        lines.append(f"**Files:** {len(unique_files)}")

        for f in unique_files[:5]:
            lines.append(f"- `{f}`")
        if len(unique_files) > 5:
            lines.append(f"- *...and {len(unique_files) - 5} more*")
        lines.append("")

    lines.append("---")
    lines.append("")

    lines.append("## Raw Metrics")
    lines.append("")
    lines.append("| Metric | Value |")
    lines.append("|--------|-------|")
    lines.append(f"| Sessions | {len(agg['sessions'])} |")
    lines.append(f"| User Requests | {len(agg['user_requests'])} |")
    lines.append(f"| Agent Tasks | {total_launched} launched, {total_completed} completed |")
    lines.append(f"| Files Modified | {len(agg['files_written'])} |")
    lines.append(f"| Git Commits | {len(agg['git_commits'])} |")
    lines.append(f"| Skills | {len(agg['skill_invokes'])} |")
    lines.append(f"| Errors | {len(agg['errors'])} |")
    lines.append("")

    lines.append("---")
    lines.append("")
    lines.append("## Tomorrow's Carryover")
    lines.append("")
    if accomplishments["in_progress"]:
        for item in accomplishments["in_progress"][:5]:
            lines.append(f"- [ ] {item['agent']}: {item['description'][:60]}")
    else:
        lines.append("- [ ] *No incomplete tasks tracked*")
    lines.append("")

    lines.append("---")
    lines.append("")
    lines.append(f"*Generated by session-intelligence skill at {datetime.now().strftime('%Y-%m-%d %H:%M')}*")

    return "\n".join(lines)


def generate_weekly_summary(agg: Dict, year: int, week: int) -> str:
    """Generate weekly summary markdown."""
    lines = []

    lines.append(f"# Weekly Summary: {year}-W{week:02d}")
    lines.append(f"## Sessions: {len(agg['sessions'])} | Total Duration: {format_duration(agg['total_duration_seconds'])}")
    lines.append("")
    lines.append("---")
    lines.append("")

    lines.append("## Executive Summary")
    lines.append("")

    total_launched = sum(a["launched"] for a in agg["by_agent"].values())
    total_completed = sum(a["completed"] for a in agg["by_agent"].values())

    agents_with_activity = [a for a in agg["by_agent"].values() if a["launched"] + a["completed"] > 0]
    if agents_with_activity:
        total_tasks = sum(a["launched"] + a["completed"] for a in agents_with_activity)
        weighted_success = sum(
            (a["completed"] / (a["launched"] + a["completed"]) * 100) * (a["launched"] + a["completed"])
            for a in agents_with_activity if a["launched"] + a["completed"] > 0
        ) / total_tasks if total_tasks > 0 else 0
        success_rate = weighted_success
    else:
        success_rate = 0

    lines.append("### Week in Numbers")
    lines.append("| Metric | Value |")
    lines.append("|--------|-------|")
    lines.append(f"| Sessions | {len(agg['sessions'])} |")
    lines.append(f"| Total Duration | {format_duration(agg['total_duration_seconds'])} |")
    lines.append(f"| Commits | {len(agg['git_commits'])} |")
    lines.append(f"| Agent Success Rate | {success_rate:.0f}% |")
    lines.append(f"| Errors | {len(agg['errors'])} |")
    lines.append("")

    strategic = extract_strategic_discussions(agg)
    if strategic:
        lines.append("### Strategic Sessions This Week")
        for disc in strategic[:5]:
            lines.append(f"- **{disc['topic']}**")
        lines.append("")

    goals = load_goals()
    if goals:
        goal_progress = map_to_goals(agg, goals)
        lines.append("### Strategic Alignment")
        lines.append("")
        lines.append("| Goal | This Week's Progress |")
        lines.append("|------|---------------------|")
        for gp in goal_progress[:8]:
            goal_text = gp["goal"][:40] + "..." if len(gp["goal"]) > 40 else gp["goal"]
            lines.append(f"| {goal_text} | {gp['progress']} |")
        lines.append("")

    lines.append("---")
    lines.append("")

    lines.append("## Attention Allocation")
    lines.append("")

    lines.append("### By Project")
    lines.append("| Project | Files | Activity |")
    lines.append("|---------|-------|----------|")
    for proj_key, proj_data in sorted(agg["by_project"].items(), key=lambda x: -len(x[1]["files"])):
        if len(proj_data["files"]) > 0:
            lines.append(f"| {proj_key} | {len(proj_data['files'])} | {len(proj_data.get('activity', []))} tasks |")
    lines.append("")

    lines.append("---")
    lines.append("")

    lines.append("## Agent System Health")
    lines.append("")
    lines.append("### Performance by Agent")
    lines.append("| Agent | Tasks | Success % | Avg Duration |")
    lines.append("|-------|-------|-----------|--------------|")

    for agent, stats in sorted(agg["by_agent"].items(), key=lambda x: -x[1]["launched"]):
        if stats["launched"] == 0:
            continue
        success_pct = (stats["completed"] / stats["launched"] * 100) if stats["launched"] > 0 else 0
        avg_duration = stats["duration_total"] / stats["completed"] if stats["completed"] > 0 else 0
        lines.append(f"| {agent} | {stats['launched']} | {success_pct:.0f}% | {format_duration(avg_duration)} |")

    lines.append("")

    lines.append("---")
    lines.append("")
    lines.append("## System Diagnostics")
    lines.append("")

    error_patterns = analyze_error_patterns(agg)
    if error_patterns["total"] > 0:
        lines.append("### Error Patterns")
        for tool, errors in sorted(error_patterns["by_tool"].items(), key=lambda x: -len(x[1])):
            lines.append(f"- **{tool}:** {len(errors)} errors")
        lines.append("")

    repeated = detect_repeated_questions(agg)
    if repeated:
        lines.append("### Repeated Question Patterns")
        lines.append(f"Found {len(repeated)} similar question pairs - consider documentation")
        lines.append("")

    lines.append("---")
    lines.append("")

    lines.append("## Content Mining")
    lines.append("")

    fodder = extract_content_fodder(agg)
    lines.append("### Questions Asked This Week")
    for q in fodder["questions"][:5]:
        lines.append(f'- "{q["prompt"][:100]}..."')
    lines.append("")

    if fodder["insights"]:
        lines.append("### Insights Discovered")
        for insight in fodder["insights"][:5]:
            lines.append(f"- {insight['insight']}")
        lines.append("")

    lines.append("---")
    lines.append("")
    lines.append("## Raw Metrics")
    lines.append("")
    lines.append("| Metric | Value |")
    lines.append("|--------|-------|")
    lines.append(f"| Sessions | {len(agg['sessions'])} |")
    lines.append(f"| User Requests | {len(agg['user_requests'])} |")
    lines.append(f"| Agent Tasks | {total_launched} |")
    lines.append(f"| Files Modified | {len(agg['files_written'])} |")
    lines.append(f"| Git Commits | {len(agg['git_commits'])} |")
    lines.append(f"| Errors | {len(agg['errors'])} |")
    lines.append("")

    lines.append("---")
    lines.append("")
    lines.append(f"*Generated by session-intelligence skill at {datetime.now().strftime('%Y-%m-%d %H:%M')}*")

    return "\n".join(lines)


def generate_client_summary(agg: Dict, project_filter: str) -> str:
    """Generate a project/client-specific summary for call prep."""
    lines = []

    lines.append(f"# Project Summary: {project_filter}")
    lines.append(f"## Prepared: {datetime.now().strftime('%Y-%m-%d')}")
    lines.append("")
    lines.append("---")
    lines.append("")

    project_data = None
    for proj_key, proj_data in agg["by_project"].items():
        if project_filter in proj_key:
            project_data = proj_data
            break

    if not project_data:
        project_data = {"files": [], "commits": [], "tasks": [], "activity": []}

    lines.append("## Work Completed")
    lines.append("")

    if project_data["files"]:
        lines.append("### Deliverables/Files")
        unique_files = list(set(Path(f).name for f in project_data["files"]))
        for f in unique_files:
            lines.append(f"- `{f}`")
        lines.append("")

    if project_data.get("activity"):
        lines.append("### Agent Work")
        for task in project_data["activity"][:10]:
            status = task.get("status", "completed")
            icon = "+" if status == "completed" else "~"
            lines.append(f"- [{icon}] {task.get('description', 'Task')}")
        lines.append("")

    name = project_filter.split("/")[-1].lower()
    related_commits = [c for c in agg["git_commits"] if name in c.get("message", "").lower()]
    if related_commits:
        lines.append("### Commits")
        for c in related_commits:
            lines.append(f"- {c['message']}")
        lines.append("")

    lines.append("## Talking Points")
    lines.append("- [Add based on work above]")
    lines.append("")

    lines.append("## Open Items")
    lines.append("- [Add any incomplete work]")
    lines.append("")

    lines.append("---")
    lines.append("")
    lines.append(f"*Generated by session-intelligence skill at {datetime.now().strftime('%Y-%m-%d %H:%M')}*")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Generate narrative summaries from session logs")
    parser.add_argument("--daily", nargs="?", const="today", help="Generate daily summary (YYYY-MM-DD or 'today')")
    parser.add_argument("--weekly", nargs="?", const="current", help="Generate weekly summary (YYYY-Wnn or 'current')")
    parser.add_argument("--project", help="Generate project-specific summary")
    parser.add_argument("--session", help="Generate summary for specific session ID")
    parser.add_argument("--output", "-o", help="Output file path (default: summaries folder)")
    parser.add_argument("--stdout", action="store_true", help="Output to stdout instead of file")

    args = parser.parse_args()

    if args.daily:
        if args.daily == "today":
            date = datetime.now()
        else:
            date = datetime.strptime(args.daily, "%Y-%m-%d")

        sessions = get_sessions_for_date(date)
        if not sessions:
            print(f"No sessions found for {date.strftime('%Y-%m-%d')}", file=sys.stderr)
            sys.exit(1)

        agg = aggregate_sessions(sessions)
        summary = generate_daily_summary(agg, date)

        if args.stdout:
            print(summary)
        else:
            output_path = args.output or (SUMMARIES_DIR / "daily" / f"{date.strftime('%Y-%m-%d')}.md")
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(summary)
            print(f"Summary written to: {output_path}", file=sys.stderr)

    elif args.weekly:
        if args.weekly == "current":
            now = datetime.now()
            year, week, _ = now.isocalendar()
        else:
            match = re.match(r"(\d{4})-W(\d{2})", args.weekly)
            if not match:
                print("Invalid week format. Use YYYY-Wnn (e.g., 2026-W04)", file=sys.stderr)
                sys.exit(1)
            year, week = int(match.group(1)), int(match.group(2))

        sessions = get_sessions_for_week(year, week)
        if not sessions:
            print(f"No sessions found for {year}-W{week:02d}", file=sys.stderr)
            sys.exit(1)

        agg = aggregate_sessions(sessions)
        summary = generate_weekly_summary(agg, year, week)

        if args.stdout:
            print(summary)
        else:
            output_path = args.output or (SUMMARIES_DIR / "weekly" / f"{year}-W{week:02d}.md")
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(summary)
            print(f"Summary written to: {output_path}", file=sys.stderr)

    elif args.project:
        sessions = get_sessions_for_project(args.project)
        if not sessions:
            print(f"No sessions found for project: {args.project}", file=sys.stderr)
            sys.exit(1)

        agg = aggregate_sessions(sessions)
        summary = generate_client_summary(agg, args.project)

        if args.stdout:
            print(summary)
        else:
            safe_name = args.project.replace("/", "-")
            output_path = args.output or (SUMMARIES_DIR / "projects" / f"{safe_name}_{datetime.now().strftime('%Y-%m-%d')}.md")
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(summary)
            print(f"Summary written to: {output_path}", file=sys.stderr)

    elif args.session:
        session_file = None
        if SESSIONS_DIR.exists():
            for month_dir in SESSIONS_DIR.iterdir():
                if not month_dir.is_dir():
                    continue
                for f in month_dir.glob(f"*_{args.session[:8]}*.jsonl"):
                    session_file = f
                    break

        if not session_file:
            print(f"Session not found: {args.session}", file=sys.stderr)
            sys.exit(1)

        date_match = re.match(r"(\d{4}-\d{2}-\d{2})", session_file.name)
        if date_match:
            date = datetime.strptime(date_match.group(1), "%Y-%m-%d")
        else:
            date = datetime.now()

        agg = aggregate_sessions([session_file])
        summary = generate_daily_summary(agg, date)

        if args.stdout:
            print(summary)
        else:
            output_path = args.output or (SUMMARIES_DIR / "sessions" / f"{session_file.stem}.md")
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(summary)
            print(f"Summary written to: {output_path}", file=sys.stderr)

    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
