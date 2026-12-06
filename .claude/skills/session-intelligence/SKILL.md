---
name: session-intelligence
description: Turns Claude Code session logs into daily, weekly, project or single-session summaries of what was worked on, what changed, where errors and stalls showed up, and how activity lines up with goals. Use for "what did I work on", "what did I do yesterday", a daily or weekly review, project status from activity, or mining past work for content ideas. Needs Claude Code session transcripts.
license: MIT
allowed-tools: ["Bash"]
argument-hint: "[--daily | --weekly | --session <id>] [--stdout]"
---

# Session Intelligence

Ask for it in plain words ("what did I work on yesterday?") or run it as `/session-intelligence` in Claude Code.

**Needs Claude Code.** This skill reads Claude Code's own session transcripts (the `.jsonl` files Claude Code keeps under `~/.claude/projects/`) and the optional journal files in `logs/sessions/`. In any other AI tool there is nothing for it to read, and it does nothing useful there.

Extract insights from session logs to support operational awareness and content generation. Reads the optional in-repo session-journal substrate at `logs/sessions/`; when that substrate is absent, the script reports no sessions and exits cleanly.

Everything here is **deterministic and stdlib-only**: no API calls, no model dependency, no network. The scripts parse the local event stream and render markdown.

## When to Use

This skill should be used when:
- User asks "what did I work on" (today/yesterday/this week)
- User wants a summary of recent activity
- Preparing for a daily or weekly review
- Generating project status reports
- Mining session activity for content ideas
- Reviewing agent performance or error patterns

## Core Capability

The `generate-summary.py` script extracts and aggregates session data into actionable summaries.

### Available Modes

| Mode | Flag | Output |
|------|------|--------|
| Daily | `--daily [YYYY-MM-DD]` | Single day summary |
| Weekly | `--weekly [YYYY-Www]` | Week summary, with goal alignment when `business/goals.md` exists |
| Project | `--project <filter>` | Filtered by project path |
| Session | `--session <id>` | Single session detail |

Add `--stdout` to output to terminal instead of file.

### Usage

```bash
# Today's summary
python3 .claude/skills/session-intelligence/scripts/generate-summary.py --daily --stdout

# Specific date
python3 .claude/skills/session-intelligence/scripts/generate-summary.py --daily 2026-01-26 --stdout

# This week
python3 .claude/skills/session-intelligence/scripts/generate-summary.py --weekly --stdout

# Save to file (default)
python3 .claude/skills/session-intelligence/scripts/generate-summary.py --daily
# → knowledge/summaries/daily/YYYY-MM-DD.md
```

## Interpreting Summaries

### Quick Signal Section

| Metric | Healthy | Warning |
|--------|---------|---------|
| Commits | 1+ per work session | 0 for multiple sessions |
| Files modified | Correlates with task count | Very high with low commits = WIP sprawl |
| Agent tasks completed | Most launched should complete | < 50% completion = blocked work |

### Health Check

- **Errors > 3:** Investigate patterns - tooling issues or edge cases?
- **Carryover completions high:** Long-running tasks or session interruptions
- **Failed tasks:** Check agent activity for which agents are struggling

### Attention Distribution

Watch for:
- **Too many projects:** > 4 projects/day = context switching tax
- **"other/other" category:** Untracked work - consider better file organization

### Agent Activity

| Pattern | Interpretation |
|---------|----------------|
| High launch, low complete | Tasks timing out or being abandoned |
| Unknown agent | Data capture issue |
| Single agent dominates | May be appropriate or over-reliance |
| 0 duration | Completion logged but timing not captured |

### Content Mining

The "User Requests" section captures what you asked about - these reveal:
- Topics you're actively thinking about
- Questions that could become content
- Struggles that resonate with audience

## Red Flags to Surface

When generating summaries, proactively highlight:

1. **Goal Drift:** Weekly summary shows no activity on stated goals (only when the person keeps a `business/goals.md`; without one, skip this)
2. **Error Spikes:** Sudden increase in tool errors
3. **Context Fragmentation:** 5+ projects touched in single day
4. **Agent Failures:** Any agent with > 30% failure rate
5. **Stale Projects:** Projects with no activity for 7+ days

## Bundled Resources

### scripts/
- `generate-summary.py` - Main summary generator (daily / weekly / project / session). Stdlib-only.
- `parse_transcript.py` - Deterministic native-transcript -> normalized event-stream parser (full fidelity). Stdlib-only.
- `parse_journal.py` - Deterministic journal -> normalized event-stream parser (degraded fidelity, for sessions whose native transcript has aged out). Stdlib-only; imports `parse_transcript` for shared helpers.

### references/
- `goals-integration.md` - How goals are checked for alignment (optional `business/goals.md`)

## Examples

**User:** "What did I accomplish yesterday?"
```bash
python3 .claude/skills/session-intelligence/scripts/generate-summary.py --daily <yesterday as YYYY-MM-DD> --stdout
```
Then interpret the Quick Signal and highlight key completions.

**User:** "Am I on track for my goals?"
```bash
python3 .claude/skills/session-intelligence/scripts/generate-summary.py --weekly --stdout
```
If `business/goals.md` exists, check the Strategic Alignment section and surface any goals with "No direct activity." If it does not, say so, give the activity summary, and offer to set up a goals file (it is optional).

**User:** "What's the status of the acme project?"
```bash
python3 .claude/skills/session-intelligence/scripts/generate-summary.py --project "acme" --stdout
```
Summarize files touched, time invested, completion status.
