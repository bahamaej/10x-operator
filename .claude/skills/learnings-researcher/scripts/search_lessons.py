#!/usr/bin/env python3
"""Search captured lesson files in knowledge/lessons/ for relevant past solutions.

Lessons are plain Markdown with YAML frontmatter, written by the capture-lesson skill (or
by hand). They live in the in-repo accrual layer at knowledge/lessons/.

Usage:
    python3 search_lessons.py --query "deploy failing on a fresh clone"
    python3 search_lessons.py --category system-config --severity high
    python3 search_lessons.py --tags api,webhook --limit 3
    python3 search_lessons.py --problem-type config-error --json
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

# Severity ranking (higher = more severe)
SEVERITY_RANK = {"critical": 4, "high": 3, "medium": 2, "low": 1}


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


# Default lessons directory: the in-repo accrual layer.
DEFAULT_LESSONS_DIR = str(find_project_root() / "knowledge" / "lessons")


def parse_frontmatter(filepath: Path) -> dict | None:
    """Parse YAML frontmatter from a lesson file without PyYAML.

    Handles flat key: value pairs and simple bracket lists [a, b, c].
    Returns None if no valid frontmatter found.
    """
    try:
        text = filepath.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None

    # Must start with ---
    if not text.startswith("---"):
        return None

    # Find closing ---
    end = text.find("\n---", 3)
    if end == -1:
        return None

    fm_block = text[4:end].strip()
    meta = {}

    for line in fm_block.split("\n"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        colon_idx = line.find(":")
        if colon_idx == -1:
            continue
        key = line[:colon_idx].strip()
        val = line[colon_idx + 1:].strip()

        # Parse bracket lists: [tag1, tag2, tag3]
        if val.startswith("[") and val.endswith("]"):
            items = [item.strip().strip("'\"") for item in val[1:-1].split(",") if item.strip()]
            meta[key] = items
        else:
            meta[key] = val.strip("'\"")

    # Attach the body (everything after closing ---)
    body_start = end + 4  # skip \n---
    meta["_body"] = text[body_start:].strip()
    meta["_path"] = str(filepath)

    return meta


def extract_summary(body: str, max_sentences: int = 2) -> str:
    """Extract the first N sentences from the Problem section, or the body start."""
    # Try to find ## Problem section
    match = re.search(r"##\s*Problem\s*\n+(.*?)(?=\n##|\Z)", body, re.DOTALL)
    text = match.group(1).strip() if match else body[:500]

    # Split into sentences and take first N
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    summary = " ".join(sentences[:max_sentences])
    if len(summary) > 300:
        summary = summary[:297] + "..."
    return summary


def score_match(meta: dict, query: str | None, tags_filter: list | None,
                files_filter: list | None) -> int:
    """Score a lesson against search criteria. Higher = better match."""
    score = 0
    if not query and not tags_filter and not files_filter:
        return 1  # Base score when only enum filters are used

    if query:
        query_lower = query.lower()
        query_terms = query_lower.split()

        # Title match: +3 per matching term
        title = meta.get("title", "").lower()
        for term in query_terms:
            if term in title:
                score += 3

        # Tag match: +2 per matching term
        meta_tags = [t.lower() for t in meta.get("tags", [])]
        for term in query_terms:
            if any(term in tag for tag in meta_tags):
                score += 2

        # Body match: +1 per matching term
        body = meta.get("_body", "").lower()
        for term in query_terms:
            if term in body:
                score += 1

    if tags_filter:
        meta_tags = [t.lower() for t in meta.get("tags", [])]
        for tag in tags_filter:
            if tag.lower() in meta_tags:
                score += 2

    if files_filter:
        meta_files = [f.lower() for f in meta.get("files_involved", [])]
        for f in files_filter:
            f_lower = f.lower()
            if any(f_lower in mf for mf in meta_files):
                score += 2

    return score


def matches_filters(meta: dict, args: argparse.Namespace) -> bool:
    """Check if a lesson matches all specified enum/exact filters."""
    if args.category and meta.get("category", "").lower() != args.category.lower():
        return False

    if args.problem_type and meta.get("problem_type", "").lower() != args.problem_type.lower():
        return False

    if args.root_cause and meta.get("root_cause", "").lower() != args.root_cause.lower():
        return False

    if args.severity:
        min_rank = SEVERITY_RANK.get(args.severity.lower(), 0)
        lesson_rank = SEVERITY_RANK.get(meta.get("severity", "low").lower(), 0)
        if lesson_rank < min_rank:
            return False

    return True


def search(args: argparse.Namespace, solutions_dir: Path) -> list[dict]:
    """Search all lesson files and return ranked matches."""
    if not solutions_dir.exists():
        return []

    results = []

    for md_file in sorted(solutions_dir.rglob("*.md")):
        meta = parse_frontmatter(md_file)
        if meta is None:
            continue  # Skip malformed files

        # Apply enum filters first (cheap)
        if not matches_filters(meta, args):
            continue

        # Score against query/tags/files
        tags_filter = args.tags.split(",") if args.tags else None
        files_filter = args.files.split(",") if args.files else None
        score = score_match(meta, args.query, tags_filter, files_filter)

        if score == 0:
            continue

        meta["_score"] = score
        results.append(meta)

    # Sort: score desc, severity desc, date desc
    results.sort(key=lambda m: (
        m.get("_score", 0),
        SEVERITY_RANK.get(m.get("severity", "low").lower(), 0),
        m.get("date", "0000-00-00"),
    ), reverse=True)

    return results[:args.limit]


def format_markdown(results: list[dict]) -> str:
    """Format results as human-readable markdown."""
    if not results:
        return "No matching lessons found."

    lines = [f"## {len(results)} Relevant Lesson{'s' if len(results) != 1 else ''} Found", ""]

    for i, meta in enumerate(results, 1):
        severity = meta.get("severity", "unknown")
        title = meta.get("title", "Untitled")
        path = meta.get("_path", "unknown")
        tags = ", ".join(meta.get("tags", []))
        root_cause = meta.get("root_cause", "unknown")
        summary = extract_summary(meta.get("_body", ""))

        lines.append(f"### {i}. [{severity}] {title}")
        lines.append(f"**File:** `{path}`")
        if tags:
            lines.append(f"**Tags:** {tags}")
        lines.append(f"**Root Cause:** {root_cause}")
        lines.append(f"**Summary:** {summary}")
        lines.append("")

    return "\n".join(lines)


def format_json(results: list[dict]) -> str:
    """Format results as machine-readable JSON."""
    output = []
    for meta in results:
        entry = {
            "title": meta.get("title", ""),
            "file": meta.get("_path", ""),
            "date": meta.get("date", ""),
            "category": meta.get("category", ""),
            "severity": meta.get("severity", ""),
            "problem_type": meta.get("problem_type", ""),
            "root_cause": meta.get("root_cause", ""),
            "resolution_type": meta.get("resolution_type", ""),
            "tags": meta.get("tags", []),
            "files_involved": meta.get("files_involved", []),
            "score": meta.get("_score", 0),
            "summary": extract_summary(meta.get("_body", "")),
        }
        output.append(entry)
    return json.dumps(output, indent=2)


def main():
    parser = argparse.ArgumentParser(
        description="Search captured lessons in knowledge/lessons/",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --query "deploy failing on a fresh clone"
  %(prog)s --category system-config --severity high
  %(prog)s --tags api,webhook --limit 3
  %(prog)s --problem-type config-error --json
  %(prog)s --files "setup.md" --root-cause documentation-gap
        """,
    )
    parser.add_argument("--query", "-q", help="Full-text search across title, tags, and content")
    parser.add_argument("--category", "-c", help="Filter by category (exact match)")
    parser.add_argument("--tags", "-t", help="Match any of the given tags (comma-separated)")
    parser.add_argument("--files", "-f", help="Match against files_involved (comma-separated)")
    parser.add_argument("--problem-type", help="Filter by problem_type enum value")
    parser.add_argument("--root-cause", help="Filter by root_cause enum value")
    parser.add_argument("--severity", "-s", help="Filter by minimum severity (critical > high > medium > low)")
    parser.add_argument("--limit", "-n", type=int, default=5, help="Max results (default: 5)")
    parser.add_argument("--json", action="store_true", help="Output as JSON instead of markdown")
    parser.add_argument("--lessons-dir", help="Override lessons directory path (for testing)")

    args = parser.parse_args()

    # Require at least one search criterion
    has_filter = any([
        args.query, args.category, args.tags, args.files,
        args.problem_type, args.root_cause, args.severity,
    ])
    if not has_filter:
        parser.print_help()
        sys.exit(1)

    # Resolve lessons directory (in-repo accrual layer)
    if args.lessons_dir:
        lessons_dir = Path(args.lessons_dir)
    else:
        lessons_dir = Path(DEFAULT_LESSONS_DIR)

    if not lessons_dir.exists():
        if args.json:
            print("[]")
        else:
            print("No lessons directory found. Lessons are created by the capture-lesson skill.")
        sys.exit(0)

    results = search(args, lessons_dir)

    if args.json:
        print(format_json(results))
    else:
        print(format_markdown(results))


if __name__ == "__main__":
    main()
