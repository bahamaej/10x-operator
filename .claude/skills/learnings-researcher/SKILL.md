---
name: learnings-researcher
description: "Searches past captured lessons in knowledge/lessons/ and surfaces relevant solutions from earlier sessions. Use when hitting an error, a failed approach or a recurring problem, or when asked 'have we seen this before', 'any past lessons' or 'check solutions'."
license: MIT
---

# Learnings Researcher

Search the `knowledge/lessons/` lesson archive for relevant past solutions. Companion to the `capture-lesson` skill (`/capture-lesson` in Claude Code): that skill writes lessons, this skill reads them. Lessons live in the in-repo accrual layer, so they travel with the repo and surface in every session.

## When to Use

Use this skill when:
- Encountering an error, traceback, or unexpected behavior during task execution
- A tool call or approach fails 2+ times in a row
- Working in domains with known gotchas (integrations, browser automation, data ops, MCP tools)
- User asks "have we seen this before?", "any past lessons?", "check solutions"
- Starting work on a system that has previously caused problems

## Instructions

### 1. Extract Search Terms from Context

Identify the most relevant search terms from the current situation:
- **Error messages:** Extract key phrases (strip timestamps, paths, and variable data)
- **Tool names:** The tool or service involved (API names, CLI tools, etc.)
- **File names:** The files currently being worked on
- **Problem pattern:** What type of failure is occurring (timeout, permission, schema, etc.)

### 2. Run the Search Script

```bash
python3 -B .claude/skills/learnings-researcher/scripts/search_lessons.py --query "search terms here"
```

On Windows, use `python` or `py` in place of `python3`.

**Common search patterns:**

```bash
# Full-text query (most common)
python3 -B .claude/skills/learnings-researcher/scripts/search_lessons.py --query "deploy failing on a fresh clone"

# Filter by category + query
python3 -B .claude/skills/learnings-researcher/scripts/search_lessons.py --query "blocked request" --category browser-automation

# Filter by problem type
python3 -B .claude/skills/learnings-researcher/scripts/search_lessons.py --problem-type config-error --severity high

# Match by files involved
python3 -B .claude/skills/learnings-researcher/scripts/search_lessons.py --files "setup.md"

# JSON output for programmatic use
python3 -B .claude/skills/learnings-researcher/scripts/search_lessons.py --query "webhook" --json
```

All filters are AND-combined. The `--query` flag searches title (+3 weight), tags (+2), and body (+1). Point the search at a different directory with `--lessons-dir` if needed (for testing).

### 3. Present Results

**When auto-surfacing (proactive search after failures):** Be concise. Show only the lesson title and a one-line summary. Do not read the full lesson file unless it is directly actionable.

Example:
> Found a relevant past lesson: **[critical] partial config update silently wiped fields**. A partial update dropped fields not present in the payload. (See `knowledge/lessons/2026-02-28_partial-update-field-wipe.md`)

**When user explicitly asks:** Show the full markdown output from the script.

**When a lesson is directly actionable:** Read the full lesson file to get the exact fix, then apply it.

### 4. When to Proactively Search

Trigger a search automatically (without user asking) when:
- 2+ consecutive failed attempts at the same operation
- An error traceback contains a tool or system name that maps to a lesson category
- Starting a task in a domain where past lessons exist (check with `--category`)

Do NOT search proactively for every minor issue. Reserve auto-surfacing for problems that are taking multiple attempts to resolve.

## Bundled Resources

### scripts/
- `search_lessons.py`: Search and rank lesson files by query, category, tags, severity, problem type, root cause, or files involved. Outputs markdown or JSON. Stdlib-only, no external dependencies. Reads from `knowledge/lessons/` (resolved via `$CLAUDE_PROJECT_DIR` when set, or by walking up to the folder that holds `.claude/`). Runs on Python 3.9 or newer.

## Taxonomy Reference

Lessons are organized by these categories (matches the `capture-lesson` skill). Edit to fit your own work:

| Category | Covers |
|----------|--------|
| `integrations` | External API changes, auth failures, rate limits |
| `browser-automation` | Browser/scraping issues, bot detection |
| `data-ops` | Schema drift, migration failures, query issues |
| `mcp-tools` | MCP server bugs, tool routing, permission gaps |
| `prompt-engineering` | Prompt failures, calibration, model quirks |
| `client-delivery` | Process lessons, communication, scope issues |
| `system-config` | Hook issues, settings conflicts, environment problems |

## Examples

**Example 1: Proactive search after a failure**

Situation: A config update silently dropped fields.

```bash
python3 -B .claude/skills/learnings-researcher/scripts/search_lessons.py --query "config update field wipe" --category data-ops
```

Response (concise): "Found a past lesson on this exact issue: partial updates drop unspecified fields. Reading the fix..."

**Example 2: User asks for past browser lessons**

```bash
python3 -B .claude/skills/learnings-researcher/scripts/search_lessons.py --category browser-automation --severity medium --limit 10
```

Show the full markdown output.

**Example 3: Searching by files involved**

```bash
python3 -B .claude/skills/learnings-researcher/scripts/search_lessons.py --files "setup.md"
```
