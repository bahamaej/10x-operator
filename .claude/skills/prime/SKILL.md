---
name: prime
description: "This skill should be used when starting a new work session, loading project context, priming for a specific task area, or returning to work after time away. Gathers recent handoffs, session history, git state, and focus-specific context to establish a clean starting point."
argument-hint: "[focus-area] e.g., content, client <name>, projects"
context: fork
agent: Explore
model: sonnet
---

# Prime

Gather dynamic context at session start based on the stated work focus. Reads recent handoffs, session intelligence, git state, and focus-specific sources to produce a concise context brief for the main session.

## When to Use

This skill should be used when:
- Starting a new work session ("let me prime for today's work")
- Returning to a project after time away ("what was I working on?")
- Switching focus areas mid-session ("now I need to work on content")
- Before planning or executing a complex task ("prime me for client work on acme")

## When NOT to Use

- For generating session summaries after work (use session-intelligence)
- For creating handoff documents (use session-handoff)

## Instructions

### Step 1: Determine Focus

Parse the focus area from `$ARGUMENTS`.

| Input | Focus Profile |
|-------|--------------|
| *(empty)* | Generic -- universal context only |
| `content` | Content creation, editorial, publishing |
| `client <name>` | Specific client engagement |
| `projects` | Internal project / build work |

If the focus doesn't match a known profile, treat it as a keyword and search for relevant STATUS.md files and project folders matching that term. Add your own profiles by editing `${CLAUDE_SKILL_DIR}/references/focus-profiles.md`.

### Step 2: Gather Universal Context

Always gather these regardless of focus. Read `${CLAUDE_SKILL_DIR}/references/focus-profiles.md` for the full source list.

1. **Recent handoffs** -- Find and read the most recent handoff in `knowledge/handoffs/`. If it exists and is FRESH or SLIGHTLY_STALE, include its key sections (Current State, Important Context, Next Steps).

2. **Session intelligence** -- Run:
   ```bash
   python3 .claude/skills/session-intelligence/scripts/generate-summary.py --daily --stdout
   ```
   Extract: key accomplishments, active projects, agent activity patterns. (Returns data only if a session journal exists; skip silently otherwise.)

3. **Git state** -- Run `git log --oneline -15` and `git status --short`. Note the work trajectory and any uncommitted changes.

4. **Recent decisions** -- Skim the most recent entries in `knowledge/decisions/` for settled calls worth carrying forward.

### Step 3: Gather Focus-Specific Context

Read the matching profile from `${CLAUDE_SKILL_DIR}/references/focus-profiles.md`.

For each source listed in the profile:
- **HIGH priority:** Always read
- **MEDIUM priority:** Read if the source exists and is likely relevant
- **LOW priority:** Skim headers only, or skip if context is getting large

For `client <name>`: Search `business/clients/<name>/` (and any top-level `clients/<name>/`).

### Step 4: Produce Context Brief

Structure the output as a concise brief (target: 500-1500 tokens returned to main session):

```
## Prime Brief: [Focus Area]

### Recent State
[2-3 sentences: What was the last session about? Any handoff to resume?]

### Active Work
[Bullet list: What's in progress based on git log + session intelligence]

### Key Context for This Focus
[Focus-specific findings: STATUS summaries, relevant docs found]

### Recommended First Actions
[2-3 suggested starting points based on handoffs, uncommitted work, or open items]
```

Keep the brief focused. The goal is to orient the main session, not to dump everything found. Prioritize actionable information over comprehensive inventory.

## Bundled Resources

### references/
- `focus-profiles.md` -- Maps focus keywords to context sources with priority levels. Edit this file to add new focus profiles without changing the skill.

## Examples

**Input:** `/prime`

**Expected:**
1. No focus specified -- gather universal context only
2. Check for recent handoffs, read most recent
3. Run session-intelligence for today (if journals exist)
4. Read git log and status
5. Return brief: "Last session worked on the onboarding flow. 3 uncommitted files. Recommended: continue with the handoff's next step or commit current changes."

**Input:** `/prime content`

**Expected:**
1. Gather universal context
2. Read the content focus profile from focus-profiles.md
3. Skim `business/brand/voice.md`, check recent content under `business/content/`
4. Return brief with active content threads + recommended next actions

**Input:** `/prime client acme`

**Expected:**
1. Gather universal context
2. Search for the acme folder under `business/clients/acme/`
3. Read STATUS.md, discovery docs, recent comms
4. Return brief: "Acme: post-discovery phase. Proposal draft in progress. Recommended: finalize the proposal's pricing section."
