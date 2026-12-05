# Lifecycle Handoffs, Cadence, and Task Patterns

How work moves between the lifecycle stages: PRD to Plan, Plan to Tasks, Plan to Execute, Plan and PRD to QA. Plus the two cadence rules that decide when a stage gets its own session, and the task-list conventions for in-session execution.

The planning rules (the setup file names them) keep the lifecycle core: the size tiers, the tracking files, the deviations log, and the statement that this skill is the default execute route for the larger tiers. This page holds the mechanics.

Read this when a stage is about to hand off to the next one, when planning a large install, or when deciding whether a run needs task-list mirroring.

## Handoff Conventions

### PRD to Plan
- The PRD's "Recommended Next Steps" section triggers the plan.
- The plan references the PRD path in its header (`PRD: path/to/PRD.md`).
- The plan reads the codebase to translate PRD requirements into file-level changes.

### Plan to Tasks
- For the larger tiers running IN-SESSION (not through this skill), the plan's implementation steps convert to entries in the tool's task list (the setup file names it).
- Record dependency chains between tasks.
- Task naming: `[verb] [object] [qualifier]`, for example "Create schema migration for lead scoring".
- **When execution runs through `execute-plan`, the plan's U-ID checkboxes are the authoritative step state.** Task-list mirroring is optional (session-level visibility only), never a second source of truth.

### Plan to Execute (the default execution route)
- **Plans are authored to the zero-context-executor standard** (`assets/plan-template.md`): stable step IDs (U1, U2, ...), exact file targets, an observable READ-ONLY verify criterion per step. A plan a fresh subagent cannot execute from its text alone is under-specified.
- **Larger-tier execution runs through this skill by default.** The loop itself (gate-check, decisions settled first, a fresh builder per delegated step working from a packet, an independent check by a light checker agent at each milestone, one judgment review after the person's look, orchestrator-owned state writes, deviations logged) is specified in `SKILL.md` §1 and §2, not restated here.
- Smaller tiers execute in-session; keep the per-step verify discipline.
- The two patterns this route keeps are the zero-context plan standard and the subagent-per-task loop. Where they came from: the setup file, "Where the rules came from".

### Plan to QA
- The test plan generated from the PRD (the QA checks the setup file names) feeds into the plan's verification steps.
- The pre-deployment checklist runs before any external writes.

### PRD to QA (direct)
- For medium and larger tiers, generate a test plan from the PRD before execution begins.
- The test plan defines what "correct" looks like, which is what prevents scope drift during implementation.

## Session Cadence for Large Installs

For **the largest installs** that are high-blast-radius, multi-agent-validated, or large migrations, split the lifecycle across **separate sessions with a handoff between each**. Do NOT plan-and-execute in one session:

1. **PRD + Plan** (session 1): lock requirements, then the file-level plan.
2. **Execute** (session 2, fresh): run the build or migration, often through the fan-out tool for graduated execution.
3. **Validate** (session 3, fresh): verify against the plan's success criteria and quality gates.

Each session stays focused and bounded; the plan gets a fresh-context review before execution; checkpoints are clean. Variation is fine when work is very large: PRD and Plan may themselves split across two sessions. **The invariant: a large migration's plan and its execution live in different sessions.**

Carry the state between sessions with the handoff skill the setup file names, which owns the handoff document format and the resume path.

## Plan-for-the-Plan (deep non-code deliverables)

For deep NON-code deliverables requested directly from an agent (strategy docs, decks, competitive analyses, board-style syntheses, but not PRDs, which `new-prd` already gates with its interview): do not ask for the deliverable in one shot.

First have the agent produce a short plan for HOW it will produce the deliverable: which sources it will read, in what order, what structure the output takes, what "done" looks like. Then execute that plan. Asking for the deliverable directly invites corner-cutting; asking for the production plan first reliably gets the deep version.

This is the agent-side complement to the PRD to Plan to Tasks structure.

## Task Patterns

Use the task list when:
- 3+ implementation steps with dependencies
- Multi-file changes where order matters
- Work that may span context compaction
- Parallel subtasks that need coordination

Task conventions:
- Mark a task in progress when starting, completed when done.
- Record dependency ordering.
- The setup file names a worked example of a task-based workflow, if one exists.

Reminder: when this skill drives execution, plan checkboxes are the authoritative state and the task list is optional visibility only.

## Related

The setup file's "Related pages" lists the planning rules, the plan conventions, the handoff skill and the plan template for this business.
