# Implementation Plan: [Feature Name]

**PRD:** [link to PRD if exists, or "N/A, simple tier"]
**Date:** YYYY-MM-DD
**Status:** Draft | Approved | In Progress | Complete

> **Authoring standard: write for a zero-context executor.** Every step must be executable by an agent (or a fresh session) that has read ONLY this plan and the files it names: no "as discussed", no unstated conventions, no step that presumes memory of the planning conversation. Each step is bite-sized (one sitting, one verifiable outcome), names its exact file targets, and states how to verify it worked. This is what lets the subagent-per-task execution loop (`execute-plan` skill) run the plan without the planner in the room.

## Objective

[1-2 sentences: what this plan implements]

## Volatile Decisions (settle these first)

[The decisions most likely to change on the person's review: data models, interfaces, UX flows, macro framing. Lead with these; bury mechanical steps below.]

## Codebase Analysis

[What was inspected, existing patterns to leverage, constraints discovered. Name the files read; the executor may need to re-read them.]

## Implementation Steps

Each step carries a stable ID (`U1`, `U2`, ...) so execution, review, and deviation logs can reference it unambiguously. Format per step: what to do → exact file targets → agent/model → how to verify. `Agent/Model:` pins who executes the step and on which model tier and effort (the `execute-plan` setup file, "Who builds which kind of step" and "Model per step"); when omitted, the executor derives them at spawn time. Cost or token estimates are for the person's read of the plan only: they never travel into a packet, a brief or a spawn prompt, because an estimate an agent can see becomes a ceiling it works to.

- [ ] **U1**: [Action]. Files: `path/to/file`. Agent/Model: [agent / model tier]. Verify: [observable READ-ONLY check: command output, rendered result, grep; never a check that re-runs a write].
- [ ] **U2**: [Action]. Files: `path/to/file`. Agent/Model: [agent / model tier]. Verify: [observable read-only check]. Depends on: U1.

## File Changes

| File | Action | Description |
|------|--------|-------------|
| `path/to/file` | Create/Modify/Delete | What changes |

## Risks & Mitigations

- Risk: [what could go wrong]. Mitigation: [what we do about it].

## Dependencies

[What must happen first, what can be parallelized: reference step IDs (e.g., "U3+U4 parallel after U2")]

## Execution Route

- **Larger tiers:** run via the `execute-plan` skill: decisions and the resolved spec are settled first, each delegated step goes to a fresh builder as a packet (`execute-plan/references/packet-standard.md`), a light checker agent checks each milestone from a check packet sized to the stakes, one judgment review runs after the person's look, deviations are logged to the project's progress.md. Name in the plan which steps are the person's reads and which are delegated.
- **Smaller tiers:** in-session execution is fine; keep the per-step verify discipline.

## QA Checkpoint

- [ ] Pre-deployment checklist: if external writes
- [ ] Test plan generated from the PRD: if medium tier or larger
- [ ] LLM calibration complete: if an LLM pipeline
