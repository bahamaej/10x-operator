# Handoff Document Template

This reference describes the structure and purpose of each section in a handoff document. Use this when completing the `[TODO:]` sections after `create_handoff.py` generates the scaffold.

## Section Guide

### Current State Summary
Write 2-3 sentences answering: "If someone asked what's happening right now, what would you say?" Include:
- What task/feature/initiative is in progress
- How far along it is (percentage or milestone)
- Whether it's blocked, flowing, or at a decision point

### Session Activity (Auto-Captured)
This section is pre-filled by the script when a session journal is present. Review for accuracy. Add context where the raw data is ambiguous. (On a fresh clone with no journal substrate, this section is omitted and you fill the narrative from conversation context + git state.)

### Memory Snapshots
Auto-captured from the session memory log, when one exists. These show what was preserved during the session -- useful for recovering context that may have been lost to compaction.

### Git Context
Auto-filled and **session-scoped**. Shows:
- **Commits This Session** -- only commits made after this session started (filtered by session start time)
- **Uncommitted Changes (This Session)** -- files recorded as modified during this session
- **Pre-Existing Uncommitted Changes** -- files that were already uncommitted before this session (context only, not this session's work)

Review to confirm the session/pre-existing split is accurate.

### Important Context
The most critical section. Write what the next agent MUST know:
- Decisions made with rationale (not just outcomes)
- Constraints discovered during the session
- Patterns or conventions established
- Domain knowledge learned that isn't in code/docs

Format as bullet points. Lead with the decision, follow with "because..."

### System Layer Changes
Document modifications to the system itself:
- Rules added or modified (`.claude/rules/`)
- Skills created or updated (`.claude/skills/`)
- Agent specs changed (`.claude/agents/`)
- Commands added (`.claude/commands/`)
- Settings changed (`.claude/settings.json`)
- Knowledge files created or updated (`knowledge/`)

Tracking how the system that builds things is itself evolving is as valuable as tracking the features.

### Immediate Next Steps
Numbered list, ordered by priority. Each item should be:
- Specific enough that the next agent can start without asking questions
- Scoped to a single action (not "finish the feature")
- Include file paths where relevant

### Blockers & Open Questions
Anything unresolved:
- Dependencies on other people/systems
- Decisions that need your input
- Technical unknowns that need research
- Things that were attempted but didn't work (with what was tried)

### Potential Gotchas
The "watch out for..." warnings:
- Edge cases discovered but not yet handled
- Fragile code that might break if touched wrong
- External dependencies that behave unexpectedly
- Things that almost broke during the session
