# Planning Lifecycle

Connect PRD, Plan, Tasks, and QA validation into a coherent workflow. Match ceremony to complexity — not everything needs a PRD.

**Core principle:** Requirements before design, design before execution, verification at every stage.

## Tool Definitions

| Tool | Role | Persistence | Description |
|------|------|-------------|-------------|
| **PRD** | What/Why | Durable | Requirements spec. Survives multiple implementation attempts. Created via `/new-prd`. |
| **Plan** | How | Ephemeral | Implementation strategy aware of your current files. Regenerable from PRD + current state. |
| **Tasks** | Do | Session-scoped | Execution checkpoints. Ordered, resumable, trackable. |
| **QA Validation** | Verify | Per-artifact | Test plans, checklists, calibration. |

## 3-Artifact Tracking Convention

Tracked initiatives carry up to three core artifacts, scaled by complexity:

| Artifact | Role |
|----------|------|
| **`PRD.md`** | What/why + the task checklist (durable requirements). |
| **`progress.md`** | Running log of what was actually done (append-only narrative). |
| **`STATUS.md`** | Snapshot of current state — current phase, what's next, when it was last touched. |

**Scale by complexity:** trivial → none · small → `PRD.md` only · medium+ → all three. A `plan.md` (and any spec/decision/journal files) stay separate from these three — they're contextual and regenerable.

## Complexity Tiers

| Tier | Signal | Ceremony |
|------|--------|----------|
| **Trivial** | Single file, < 30 min, well-understood | Just do it |
| **Simple** | 2-5 files, < 2 hours, clear approach | A lightweight plan (no PRD needed) |
| **Medium** | 5+ files, multi-step, some unknowns | PRD (quick mode) → Plan → Execute |
| **Complex** | New feature, multi-agent, multi-session | PRD → Plan → Tasks → Execute |
| **Strategic** | New capability, cross-cutting, architectural | PRD → review → Plan → Tasks → Execute |

**What does NOT require planning:**
- Read-only research, exploration, or analysis
- Simple bug fixes with an obvious cause and fix
- Single-file edits under 30 minutes
- Git operations, file organization, documentation typos
- Answering questions about the system

## Plan-for-the-Plan (deep non-code deliverables)

For deep non-code deliverables requested directly from an agent (strategy docs, decks, competitive analyses — not PRDs, which `/new-prd` already gates with its interview): do not ask for the deliverable in one shot. First have the agent produce a short plan for HOW it will produce the deliverable — which sources it will read, in what order, what structure the output takes, what "done" looks like — then execute that plan.

Asking for the deliverable directly invites corner-cutting; asking for the production plan first reliably gets the deep version. This is the agent-side complement to the PRD → Plan → Tasks structure below.

## Session Cadence for Large Builds

For **Complex/Strategic-tier work** that is high-blast-radius or a large migration, split the lifecycle across **separate sessions with a handoff between each** — do NOT plan-and-execute in one session:

1. **PRD + Plan** (session 1) — lock requirements, then the file-level plan.
2. **Execute** (session 2, fresh) — run the build/migration.
3. **Validate** (session 3, fresh) — verify against the plan's success criteria + quality gates.

Each session stays focused and bounded; the plan gets a fresh-context review before execution; checkpoints are clean. **The invariant: a large migration's plan and its execution live in different sessions.**

## Handoff Conventions

### PRD → Plan
- The PRD's "Recommended Next Steps" section triggers planning.
- The plan references the PRD's path in its header.
- The plan reads your current files to translate PRD requirements into file-level changes.

### Plan → Tasks
- For Complex+ tiers, the plan's implementation steps convert to tracked tasks.
- Use dependency ordering between tasks.
- Task naming: `[verb] [object] [qualifier]` (e.g., "Create schema for lead scoring").

### Plan → QA
- The test plan generated from the PRD feeds into the plan's verification steps.
- The pre-deployment checklist runs before any external writes.

### PRD → QA (direct)
- For Medium+ tiers, generate a test plan from the PRD before execution begins.
- The test plan defines what "correct" looks like — this prevents scope drift during implementation.

## Task Patterns

Use tracked tasks when:
- There are 3+ implementation steps with dependencies
- Multi-file changes where order matters
- Work that may span a context compaction
- Parallel subtasks that need coordination

Conventions:
- Set a task to `in_progress` when starting, `completed` when done.
- Use dependency ordering (`blockedBy`) for sequential work.

## Anti-Patterns

| Anti-Pattern | Detection | Fix |
|-------------|-----------|-----|
| PRD with an "Implementation Plan" section | PRD contains step-by-step build instructions | Extract to a plan; the PRD keeps architecture constraints only |
| Plan without a PRD for Complex+ work | A multi-session feature has no requirements doc | Write the PRD first — requirements survive implementation pivots |
| Tasks without a plan for 5+ steps | A task list created with no design thinking | Create the plan first to identify dependencies and risks |
| Skipping QA on external writes | Writes to a shared store with no pre-deployment check | Always run a pre-deployment check before production writes |
| Over-planning trivial work | A PRD for a config change or typo fix | Check the complexity tier — trivial and simple work needs minimal ceremony |

## Cross-References

| Resource | Purpose |
|----------|---------|
| `.claude/rules/quality-gates.md` | Graduated execution policy, AI calibration |
| `/new-prd` command | Socratic interview → PRD generation |
