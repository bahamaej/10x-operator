---
name: session-handoff
description: Creates and resumes session handoff documents that carry work context across a pause, a session boundary or a full context window, saved in knowledge/handoffs/. Use when saving state before pausing, picking up where a previous session left off, or when someone says "save state", "create handoff", "I need to pause", "context is getting full", "load handoff", "resume from" or "continue where we left off".
license: MIT
argument-hint: "[create <slug> | resume <handoff-file> | list]"
allowed-tools: ["Bash", "Read", "Write", "Glob"]
---

# Session Handoff

Create structured handoff documents that let a fresh session continue work with zero ambiguity. Handoffs live in the in-repo accrual layer at `knowledge/handoffs/`, so they travel with the repo. The scaffold is git-aware; when an optional session journal is present it also captures session activity, but it works fine without one.

## When to Use

This skill should be used when:
- User requests a handoff, state save, or context preservation
- Context window is approaching capacity (multiple compactions already occurred)
- A major task milestone is completed and work will continue in a future session
- User says "save state", "create handoff", "I need to pause", or "context is getting full"
- Resuming work with "load handoff", "resume from", or "continue where we left off"

## When NOT to Use

- For daily/weekly activity summaries (use the session-intelligence skill)

## Instructions

### Mode Selection

Determine mode from `$ARGUMENTS` or from intent:

| Mode | Trigger | Action |
|------|---------|--------|
| **create** | "save state", "create handoff", slug provided | CREATE workflow |
| **resume** | "resume from", "continue", handoff file referenced | RESUME workflow |
| **list** | "list handoffs", "show handoffs" | List available handoffs |

### CREATE Workflow

#### Step 1: Generate Scaffold

Name the slug from the work.

```bash
python3 <this skill folder>/scripts/create_handoff.py "<task-slug>"
```

For continuation handoffs (linking to previous work):
```bash
python3 <this skill folder>/scripts/create_handoff.py "<task-slug>" --continues-from <previous-handoff.md>
```

The script auto-fills: timestamp, git branch, recent commits, modified files, and (when a session journal exists) session activity and memory snapshots. The output JSON reports `journal_available` so you know which sections were auto-populated.

#### Step 2: Complete the Handoff

Read the generated file and fill ALL `[TODO:]` sections. Use conversation context to populate:

1. **Current State Summary:** 2-3 sentences on where work stands
2. **Important Context:** Decisions made with rationale, constraints discovered, domain knowledge learned
3. **System Layer Changes:** Rules, skills, agents, settings modified during this session
4. **Immediate Next Steps:** Numbered, specific, actionable first steps for the next session
5. **Blockers & Open Questions:** Unresolved items, dependencies, decisions needed
6. **Potential Gotchas:** Edge cases, fragile code, things that almost broke

Read `<this skill folder>/references/handoff-template.md` for detailed guidance on each section.

#### Step 3: Update the tracking files before saving

A handoff is a short-lived note. A project's own tracking files are the lasting record, so bring them up to date before the handoff is saved.

1. From the files modified in this session (git status, or the scaffold's list), find any project folder that carries a `STATUS.md`, a `PRD.md` or a `progress.md` (projects live under `business/projects/`, plus any other project folder the person keeps).
2. **`STATUS.md`** (where things stand now): bump `last_active` to today and rewrite the next action to the real current state, what is done and what comes next. Add a one-line dated note if a milestone landed.
3. **`PRD.md` and `progress.md`**, whichever the project carries: set the PRD `Status`, tick the requirements that are now complete, and add a row to the Progress Log in `progress.md` (in the PRD when there is no `progress.md`). Note any scope deviation.
4. Skip when the session touched no tracked project (pure setup, research or housekeeping).
5. **No secrets.** Say where a credential is kept ("the email key in `.env`"), never its value or server access details.

#### Step 4: Report

Tell the user:
- Handoff file location (under `knowledge/handoffs/`)
- Count of auto-captured items (when a journal was present)
- Summary of what was captured
- First action item for next session

### RESUME Workflow

#### Step 1: Find Handoffs

```bash
ls -la knowledge/handoffs/ | tail -20
```

If user specifies a file, use it directly. Otherwise show recent handoffs.

#### Step 2: Check Staleness

```bash
python3 <this skill folder>/scripts/check_staleness.py <handoff-file>
```

Act on the result:

| Level | Action |
|-------|--------|
| FRESH | Proceed to Step 3 |
| SLIGHTLY_STALE | Review listed changes, then proceed |
| STALE | Read changed files carefully, verify assumptions still hold |
| VERY_STALE | Recommend creating a fresh handoff instead |

#### Step 3: Load Context

1. Read the handoff document completely
2. If part of a chain (`continues_from` in frontmatter), also read the predecessor
3. Follow `<this skill folder>/references/resume-checklist.md`

#### Step 4: Begin Work

Start with "Immediate Next Steps" item #1. Reference "Important Context" and "Potential Gotchas" throughout.

### LIST Mode

```bash
ls -la knowledge/handoffs/ 2>/dev/null || echo "No handoffs directory yet"
```

Show available handoffs with dates and slugs.

## Bundled Resources

### scripts/
- `create_handoff.py`: Git-aware scaffold generator. Writes to `knowledge/handoffs/`. Integrates with a session journal when present, degrades to a git-only scaffold when not. Stdlib-only. Run via: `python3 <this skill folder>/scripts/create_handoff.py <slug>`
- `check_staleness.py`: Staleness scoring against current git state. Stdlib-only. Run via: `python3 <this skill folder>/scripts/check_staleness.py <file>`

### references/
- `handoff-template.md`: Detailed section guide for completing handoff documents
- `resume-checklist.md`: Step-by-step verification checklist for resuming from handoffs

## Examples

**Input:** "create a handoff called q1-planning" (or `/session-handoff create q1-planning`)

**Expected:**
1. Run create_handoff.py with slug "q1-planning"
2. Read generated file, fill [TODO:] sections from conversation context
3. Report: "Handoff saved to knowledge/handoffs/2026-03-17-143022-q1-planning.md. First next step: ..."

**Input:** "resume from the last handoff" (or `/session-handoff resume`)

**Expected:**
1. List handoffs in knowledge/handoffs/
2. User selects one (or most recent)
3. Run check_staleness.py; it returns SLIGHTLY_STALE (3 commits since)
4. Read handoff, review 3 new commits, verify assumptions
5. Begin with Immediate Next Steps #1

**Input:** "I need to pause, save my state"

**Expected:**
1. Auto-detect CREATE mode
2. Name the slug from the work
3. Follow CREATE workflow

**Input:** "list my handoffs" (or `/session-handoff list`)

**Expected:**
1. Show all files in knowledge/handoffs/ with dates and slugs
2. Indicate which are part of chains (continues_from links)
