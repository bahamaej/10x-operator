#!/usr/bin/env python3
"""
cross_artifact_diversity.py
---------------------------
Cross-artifact vocabulary concentration check for the content-authenticity skill
(Step 7).

Two modes:
  1. `--files a.md b.md c.md ...` -- measure an explicit list of artifacts. This
     is the primary, portable mode: pass the artifacts in a content arc directly.
  2. `--session-id <id>` -- read a session journal at
     `<repo>/logs/sessions/YYYY-MM/{session-id}.jsonl` (if your harness keeps one)
     to auto-discover content artifacts the session produced or modified. This is
     optional; if no journal exists, use `--files`.

Flags terms appearing in >=4 of 5 artifacts in the same arc with cumulative
count >20, per tier-s-structural-patterns.md section 2.7.

Stdlib only -- no third-party imports. Run directly with python3:

    python3 .claude/skills/content-authenticity/scripts/cross_artifact_diversity.py \\
        --content-arc {arc-identifier} \\
        --files drafts/p1.md drafts/p2.md drafts/p3.md \\
        --output json

The arc identifier is a free-form label you choose (e.g., `launch-week`,
`pricing-thesis`). In --session-id mode it filters the discovered artifacts.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

# Make sibling module importable so repo-root discovery + frontmatter handling
# stay consistent across the three scripts (no duplicated path-depth logic).
_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from measure_voice_metrics import find_repo_root  # noqa: E402

REPO_ROOT = find_repo_root(Path(__file__))


# Loose stopword list -- matches measure_voice_metrics.py for consistency.
STOPWORDS: set[str] = {
    "the", "a", "an", "and", "or", "but", "if", "in", "on", "at", "to", "for",
    "of", "is", "are", "was", "were", "be", "been", "being", "have", "has",
    "had", "do", "does", "did", "will", "would", "could", "should", "may",
    "might", "must", "can", "this", "that", "these", "those", "i", "you",
    "he", "she", "it", "we", "they", "me", "him", "her", "us", "them",
    "my", "your", "his", "its", "our", "their", "what", "which", "who",
    "whom", "whose", "where", "when", "why", "how", "as", "so", "than",
    "with", "from", "by", "about", "into", "out", "up", "down", "over",
    "under", "again", "further", "then", "once", "here", "there", "all",
    "any", "both", "each", "few", "more", "most", "other", "some", "such",
    "no", "nor", "not", "only", "own", "same", "very", "just", "also",
    "well", "way", "make", "made", "go", "going", "get", "got", "see",
    "saw", "say", "said", "know", "knew", "think", "thought", "take",
    "took", "come", "came", "want", "wanted", "use", "used", "look",
    "looked", "now", "every", "still", "yet", "even", "much", "many",
    "lot", "let", "lets", "thing", "things", "one", "two", "three",
    "first", "second", "third", "last", "next", "back", "before", "after",
    "while", "during", "between", "without", "within", "around", "through",
    "because", "since", "though", "although", "however", "instead", "anyway",
    "really", "actually", "probably", "maybe", "perhaps", "almost", "rather",
    "quite", "pretty", "kind", "sort", "ever", "never", "always", "sometimes",
    "often", "usually", "today", "tomorrow", "yesterday", "year", "years",
    "week", "weeks", "day", "days", "month", "months", "time", "times",
    "people", "person", "work", "works", "working", "worked", "build",
    "built", "building", "builds", "system", "systems", "tool", "tools",
    "model", "models", "data", "case", "cases", "team", "teams", "user",
    "users", "name", "named", "names", "right", "real", "true", "wrong",
    "good", "bad", "new", "old", "high", "low", "big", "small", "long",
    "short", "less", "least", "different", "same", "yes", "ok", "okay",
    "post", "posts", "page", "pages", "piece", "pieces", "line", "lines",
}


# Path hints that mark a file as a content artifact (vs source/config/scripts).
# Generic defaults; extend for your own content directory layout.
CONTENT_PATH_HINTS: tuple[str, ...] = (
    "business/content/",
    "/content/",
    "/drafts/",
    "/briefs/",
    "examples/",
    "case-studies/",
    "lead-magnets/",
)


def is_content_artifact_path(path: str) -> bool:
    """Heuristic: is this path a content artifact (vs source/config/scripts)?"""
    p = path.lower()
    if not (p.endswith(".md") or p.endswith(".mdx") or p.endswith(".html")):
        return False
    if "/.claude/" in p or "/node_modules/" in p:
        return False
    return any(hint in p for hint in CONTENT_PATH_HINTS)


def split_frontmatter(text: str) -> tuple[dict, str]:
    """Strip YAML-ish frontmatter; return (frontmatter_dict, body)."""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    fm_block = text[4:end]
    body = text[end + 5 :]
    fm: dict = {}
    for line in fm_block.splitlines():
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*)\s*:\s*(.*)$", line)
        if m:
            key = m.group(1).strip()
            val = m.group(2).strip().strip("'\"")
            fm[key] = val
    return fm, body


def read_session_journal(session_id: str) -> tuple[Path | None, list[dict], list[str]]:
    """
    Locate a session journal jsonl by session-id prefix and parse event lines.

    Optional: only used in --session-id mode. The journal lives at
    `<repo>/logs/sessions/YYYY-MM/{session-id}.jsonl` if your harness writes one.
    Returns (journal_path, events, warnings). The journal has YAML frontmatter
    followed by `---` followed by one JSON object per line.
    """
    warnings: list[str] = []
    sessions_root = REPO_ROOT / "logs" / "sessions"
    if not sessions_root.exists():
        warnings.append(
            f"sessions root not found: {sessions_root} (no session journal; use --files instead)"
        )
        return None, [], warnings

    matches: list[Path] = []
    for month_dir in sorted(sessions_root.iterdir()):
        if not month_dir.is_dir():
            continue
        for f in month_dir.glob("*.jsonl"):
            if session_id in f.name or session_id[:8] in f.name:
                matches.append(f)
    if not matches:
        warnings.append(f"no session journal found for session_id={session_id}")
        return None, [], warnings
    if len(matches) > 1:
        exact = [m for m in matches if session_id in m.name]
        if exact:
            matches = exact

    journal_path = matches[0]
    text = journal_path.read_text(encoding="utf-8", errors="replace")
    _, body = split_frontmatter(text)
    events: list[dict] = []
    for line in body.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            ev = json.loads(line)
            if isinstance(ev, dict):
                events.append(ev)
        except json.JSONDecodeError:
            continue
    return journal_path, events, warnings


def find_artifacts_in_session(
    events: list[dict],
    arc: str,
) -> list[str]:
    """
    Walk session events looking for file_write events on content artifacts.
    Returns a deduped list of file paths.
    """
    arc_l = arc.lower()
    seen: dict[str, bool] = {}
    for ev in events:
        if ev.get("type") not in {"file_write", "tool_use"}:
            continue
        data = ev.get("data") or {}
        file_field = data.get("file") or data.get("file_path") or data.get("path")
        if not file_field or not isinstance(file_field, str):
            continue
        if not is_content_artifact_path(file_field):
            continue
        if arc_l not in file_field.lower():
            continue
        seen[file_field] = True
    return list(seen.keys())


def detect_artifact_type(path: str) -> str:
    """Heuristic content-type label from path."""
    p = path.lower()
    if "/briefs/" in p:
        return "brief"
    if "x-thread" in p or "/x-" in p or "x_thread" in p:
        return "x-thread"
    if "linkedin" in p:
        return "linkedin-content"
    if "newsletter" in p:
        return "newsletter"
    if "case-stud" in p:
        return "case-study"
    if "lead-magnet" in p or "/lead-magnets/" in p:
        return "lead-magnet"
    if "dossier" in p:
        return "dossier"
    if "/drafts/" in p:
        return "draft"
    return "unknown"


def tokenize_content(body: str) -> Counter[str]:
    """Tokenize body into lowercase 4+-character words, skipping stopwords."""
    counts: Counter[str] = Counter()
    for tok in re.findall(r"\b[a-zA-Z]{4,}\b", body):
        tok_l = tok.lower()
        if tok_l in STOPWORDS:
            continue
        counts[tok_l] += 1
    return counts


def compute_concentrations(
    artifact_paths: list[str],
    threshold_appears: int = 4,
    threshold_cumulative: int = 20,
    threshold_min_artifacts: int = 5,
) -> list[dict]:
    """
    Compute term concentrations across artifacts.

    Flag if appears_in >= threshold_appears (of >=threshold_min_artifacts total)
    AND cumulative > threshold_cumulative.
    """
    per_artifact_counts: dict[str, dict[str, int]] = {}
    all_terms: set[str] = set()
    for path in artifact_paths:
        p = Path(path)
        if not p.is_absolute():
            p = REPO_ROOT / p
        if not p.exists():
            per_artifact_counts[path] = {}
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        _, body = split_frontmatter(text)
        counts = tokenize_content(body)
        per_artifact_counts[path] = dict(counts)
        all_terms.update(counts.keys())

    rows: list[dict] = []
    for term in all_terms:
        per_counts = [per_artifact_counts.get(p, {}).get(term, 0) for p in artifact_paths]
        appears_in = sum(1 for c in per_counts if c > 0)
        cumulative = sum(per_counts)
        if appears_in < 2 or cumulative < 3:
            continue
        of_total = len(artifact_paths)
        flagged = (
            of_total >= threshold_min_artifacts
            and appears_in >= threshold_appears
            and cumulative > threshold_cumulative
        )
        rows.append({
            "term": term,
            "count_per_artifact": per_counts,
            "cumulative": cumulative,
            "appears_in": appears_in,
            "of_total": of_total,
            "flagged": flagged,
            "threshold": threshold_cumulative,
        })

    rows.sort(key=lambda r: (not r["flagged"], -r["cumulative"], -r["appears_in"]))
    return rows


def measure_artifact_metadata(path: str) -> dict:
    """Compute light per-artifact metadata for the report."""
    p = Path(path)
    if not p.is_absolute():
        p = REPO_ROOT / p
    if not p.exists():
        return {"path": path, "type": detect_artifact_type(path),
                "word_count": 0, "exists": False}
    text = p.read_text(encoding="utf-8", errors="replace")
    _, body = split_frontmatter(text)
    word_count = len(re.findall(r"\b\w+\b", body))
    return {
        "path": path,
        "type": detect_artifact_type(path),
        "word_count": word_count,
        "exists": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Cross-artifact vocabulary concentration check.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Explicit file list (primary, portable mode):
  python3 .claude/skills/content-authenticity/scripts/cross_artifact_diversity.py \\
      --content-arc launch-week \\
      --files drafts/p1.md drafts/p2.md drafts/p3.md \\
      --output json

  # From a session journal (optional, if your harness keeps one):
  python3 .claude/skills/content-authenticity/scripts/cross_artifact_diversity.py \\
      --session-id <session-id> --content-arc launch-week --output json
""",
    )
    parser.add_argument("--session-id", help="Session id (jsonl filename match; optional).")
    parser.add_argument("--content-arc", required=True,
                        help="Content arc identifier (e.g. 'launch-week'). "
                             "In --session-id mode it filters discovered artifacts.")
    parser.add_argument("--files", nargs="+",
                        help="Explicit list of artifact file paths (primary mode).")
    parser.add_argument("--threshold-appears", type=int, default=4,
                        help="Concentration appears-in threshold (default 4 of 5).")
    parser.add_argument("--threshold-cumulative", type=int, default=20,
                        help="Concentration cumulative-count threshold (default 20).")
    parser.add_argument("--threshold-min-artifacts", type=int, default=5,
                        help="Minimum artifacts for flag thresholds to apply (default 5).")
    parser.add_argument("--output", choices=["json"], default="json")
    args = parser.parse_args()

    runtime_warnings: list[str] = []
    journal_path: Path | None = None

    if args.files:
        artifact_paths = args.files
    else:
        if not args.session_id:
            print(json.dumps({"error": "--session-id or --files required"}), file=sys.stderr)
            return 1
        journal_path, events, warns = read_session_journal(args.session_id)
        runtime_warnings.extend(warns)
        if not events:
            print(json.dumps({
                "error": f"session journal empty or unreadable for {args.session_id}; use --files",
                "runtime_warnings": runtime_warnings,
            }), file=sys.stderr)
            return 1
        artifact_paths = find_artifacts_in_session(events, args.content_arc)

    if not artifact_paths:
        result = {
            "arc_id": args.content_arc,
            "artifacts_in_arc": [],
            "vocabulary_concentrations": [],
            "metadata": {
                "session_id": args.session_id,
                "session_log_path": str(journal_path) if journal_path else None,
                "arc_identifier": args.content_arc,
            },
            "runtime_warnings": runtime_warnings + ["no artifacts matched the arc filter"],
        }
        json.dump(result, sys.stdout, indent=2, ensure_ascii=False)
        sys.stdout.write("\n")
        return 0

    artifacts_meta = [measure_artifact_metadata(p) for p in artifact_paths]

    concentrations = compute_concentrations(
        artifact_paths,
        threshold_appears=args.threshold_appears,
        threshold_cumulative=args.threshold_cumulative,
        threshold_min_artifacts=args.threshold_min_artifacts,
    )

    flagged_rows = [r for r in concentrations if r["flagged"]]
    non_flagged_rows = [r for r in concentrations if not r["flagged"]][:10]
    output_rows = flagged_rows + non_flagged_rows

    if len(artifact_paths) < args.threshold_min_artifacts:
        runtime_warnings.append(
            f"artifact set size ({len(artifact_paths)}) below "
            f"threshold-min-artifacts ({args.threshold_min_artifacts}); "
            "flags are informational only (per tier-s section 2.7 cross-artifact rule)"
        )

    result = {
        "arc_id": args.content_arc,
        "artifacts_in_arc": artifacts_meta,
        "vocabulary_concentrations": output_rows,
        "metadata": {
            "session_id": args.session_id,
            "session_log_path": str(journal_path) if journal_path else None,
            "arc_identifier": args.content_arc,
            "thresholds": {
                "appears_in_minimum": args.threshold_appears,
                "cumulative_minimum": args.threshold_cumulative,
                "min_artifacts_for_flagging": args.threshold_min_artifacts,
            },
        },
        "runtime_warnings": runtime_warnings,
    }

    json.dump(result, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
