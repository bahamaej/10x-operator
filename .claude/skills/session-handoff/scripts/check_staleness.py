#!/usr/bin/env python3
"""
Check Staleness - Assess how current a handoff document is.

Compares handoff state against current git state to determine
if the handoff context is still valid for resuming work.

Stdlib-only, portable: resolves the repo root via $CLAUDE_PROJECT_DIR or a
walk-up to the nearest `.claude/` directory.

Usage:
    python3 check_staleness.py <handoff-file>

Output: JSON with staleness level and details.
"""

import json
import os
import re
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


PROJECT_DIR = find_project_root()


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


def parse_frontmatter(filepath: Path) -> dict:
    """Extract YAML frontmatter from handoff file."""
    content = filepath.read_text()
    fm = {}
    if content.startswith("---"):
        parts = content.split("---", 2)
        if len(parts) >= 3:
            for line in parts[1].strip().splitlines():
                if ":" in line:
                    key, val = line.split(":", 1)
                    fm[key.strip()] = val.strip()
    return fm


def count_commits_since(commit_hash: str) -> int:
    """Count commits since the given hash."""
    if not commit_hash:
        return -1
    result = run_git(["rev-list", "--count", f"{commit_hash}..HEAD"])
    try:
        return int(result)
    except ValueError:
        return -1


def files_changed_since(commit_hash: str) -> list[str]:
    """List files changed since the given commit."""
    if not commit_hash:
        return []
    result = run_git(["diff", "--name-only", commit_hash, "HEAD"])
    return [f for f in result.splitlines() if f.strip()]


def hours_since(timestamp_str: str) -> float:
    """Calculate hours since the given timestamp."""
    try:
        # Try "YYYY-MM-DD HH:MM" format
        created = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M")
        delta = datetime.now() - created
        return delta.total_seconds() / 3600
    except ValueError:
        return -1


def check_referenced_files(filepath: Path) -> list[str]:
    """Find referenced files in handoff that no longer exist."""
    content = filepath.read_text()
    missing = []
    # Match backtick-wrapped file paths
    for match in re.finditer(r'`([^`]+\.[a-z]{1,5})`', content):
        ref_path = match.group(1)
        full_path = PROJECT_DIR / ref_path
        if ref_path.startswith("/"):
            full_path = Path(ref_path)
        if not full_path.exists() and not ref_path.startswith("$"):
            # Only flag paths that look like real files (have extensions, no variables)
            if "/" in ref_path and not ref_path.startswith("http"):
                missing.append(ref_path)
    return missing


def assess_staleness(handoff_path: Path) -> dict:
    """Full staleness assessment."""
    fm = parse_frontmatter(handoff_path)

    commit_hash = fm.get("commit", "")
    created = fm.get("created", "")
    branch = fm.get("branch", "")

    # Current state
    current_branch = run_git(["branch", "--show-current"])
    commits_since = count_commits_since(commit_hash)
    changed_files = files_changed_since(commit_hash)
    hours = hours_since(created)
    branch_match = (branch == current_branch) if branch else True
    missing_refs = check_referenced_files(handoff_path)

    # Check for TODO sections still unfilled
    content = handoff_path.read_text()
    todo_count = content.count("[TODO:")

    # Staleness scoring
    score = 0
    reasons = []

    if hours > 168:  # > 1 week
        score += 3
        reasons.append(f"Created {hours:.0f} hours ago (>1 week)")
    elif hours > 48:  # > 2 days
        score += 2
        reasons.append(f"Created {hours:.0f} hours ago (>2 days)")
    elif hours > 24:
        score += 1
        reasons.append(f"Created {hours:.0f} hours ago (>1 day)")

    if commits_since > 20:
        score += 3
        reasons.append(f"{commits_since} commits since handoff (>20)")
    elif commits_since > 5:
        score += 2
        reasons.append(f"{commits_since} commits since handoff (>5)")
    elif commits_since > 0:
        score += 1
        reasons.append(f"{commits_since} commits since handoff")

    if not branch_match:
        score += 2
        reasons.append(f"Branch changed: {branch} -> {current_branch}")

    if missing_refs:
        score += 1
        reasons.append(f"{len(missing_refs)} referenced files missing")

    if len(changed_files) > 10:
        score += 1
        reasons.append(f"{len(changed_files)} files changed since handoff")

    # Determine level
    if score == 0:
        level = "FRESH"
        guidance = "Safe to resume. Minimal changes since handoff."
    elif score <= 2:
        level = "SLIGHTLY_STALE"
        guidance = "Review changes listed below, then resume."
    elif score <= 4:
        level = "STALE"
        guidance = "Verify context carefully. Some assumptions may no longer hold."
    else:
        level = "VERY_STALE"
        guidance = "Consider creating a fresh handoff. Too much has changed."

    return {
        "level": level,
        "score": score,
        "guidance": guidance,
        "reasons": reasons,
        "details": {
            "handoff_file": str(handoff_path),
            "created": created,
            "hours_since": round(hours, 1) if hours >= 0 else "unknown",
            "branch_at_handoff": branch,
            "current_branch": current_branch,
            "branch_match": branch_match,
            "commit_at_handoff": commit_hash,
            "commits_since": commits_since,
            "files_changed_since": changed_files[:20],
            "missing_references": missing_refs,
            "todo_sections_remaining": todo_count,
        }
    }


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print("Usage: check_staleness.py <handoff-file>", file=sys.stderr)
        sys.exit(0 if len(sys.argv) > 1 else 1)

    handoff_path = Path(sys.argv[1])
    if not handoff_path.is_absolute():
        handoff_path = PROJECT_DIR / handoff_path

    if not handoff_path.exists():
        print(json.dumps({"error": f"Handoff not found: {handoff_path}"}))
        sys.exit(1)

    result = assess_staleness(handoff_path)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
