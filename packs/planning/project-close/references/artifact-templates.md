# Project Close: Artifact Templates

The three fixed-shape artifacts the close-out produces. Fill and present, do not improvise the structure.

## COMPLETION.md

Written to the project directory before the move, and shown in the report after it.

```markdown
# COMPLETION.md

**Project:** {project-name}
**Status:** Completed
**Completed:** {current-month} {current-year}
**Duration:** {estimated from git history or STATUS.md last_active}

## What Was Done
[2-4 sentences summarizing the work, derived from PRD/STATUS.md/artifacts]

## Outcome
[1-3 sentences on the result: what was built, decided, or learned]

## Key Artifacts
- [List significant files with brief descriptions]

## Lessons Learned
- [1-3 bullet points, only if obvious from the artifacts. Otherwise omit this section for Lightweight tier.]
```

The Lessons Learned section is where lessons surfaced by the lesson search in Phase 2a get referenced by title and path.

## ADR entry (Full tier only)

One file per architectural decision, written to the decisions folder the setup file names, as `YYYY-MM-DD_{decision-slug}.md`.

```markdown
# ADR: {Title}
**Date:** YYYY-MM-DD
**Status:** Accepted
**Context:** [Why this decision was needed]
**Decision:** [What was decided]
**Consequences:** [What follows from this decision]
```

## Final report

Displayed after the Phase 4 health scan completes.

```
Project closed: {project-name}
Tier: {tier}
COMPLETION.md: {destination}/COMPLETION.md
Moved from: {original-path}
Moved to: {destination}
Session history: {included/not available}
Existing lessons surfaced: {count}
New lessons captured: {yes/no}
ADRs created: {count or n/a}
Project index updated: {yes/no/none kept}
Orphaned references: {count found, count fixed}
```
