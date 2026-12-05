---
name: execute-plan
description: Runs an approved plan one step at a time. It settles open decisions first, hands each delegated step to a fresh builder as a written packet, checks each milestone with a light checker, holds one judgment review after the person has looked, logs deviations, and ticks the plan's checkboxes as steps pass. Use for "execute this plan", "run the plan", "implement the plan", "work through the plan", or to resume a plan with unchecked steps.
argument-hint: "[plan path (optional; defaults to the newest approved plan in the project's folder)]"
compatibility: In Claude Code it uses subagents and the packet-builder agent from this pack. In a tool without subagents, the same session builds each step from its packet and a fresh session runs each milestone check.
license: MIT
metadata:
  pack: planning
---

# Execute Plan

The codified execution loop for approved implementation plans. One trigger carries the whole pipeline: verify the plan is executable → settle open decisions before anything is built → hand each delegated step to a fresh builder as a packet → check each milestone with a light checker agent → one judgment review after the person has looked → track, log deviations, and report. How a packet is written, where checking happens and why: `references/packet-standard.md`, read before the first packet of a run. This is the execution route the planning rules name for the larger tiers of work.

**Load the setup file first.** `references/plan-setup.md` holds everything about this business and its tools that the loop needs: where plans live, when this route applies, who builds which kind of step, the model per step, the checks before outside writes, commits, the calls that stay the person's, the routes that bring their own checks, the cross-model pass, and the tool for large fan-outs. Where this page says "the setup file", look there. If it is missing, use the plan path given, build every delegated step with `packet-builder` (or the fallback below), and say so.

The plan path, when given:

$ARGUMENTS

If the line above is empty or still shows a placeholder, use the newest approved plan in the place the setup file names.

## When to Use

This skill should be used when:
- The person says "execute this plan", "implement the plan", "run the plan", "work through the plan", or approves a plan and asks to proceed
- A session reaches the Execute stage of the lifecycle with an approved plan artifact on disk (the tiers the setup file names under "When this route applies")
- Resuming a partially-executed plan (unchecked step IDs remain)

Lifecycle context around this loop (handoff conventions, session cadence for large installs, plan-for-the-plan, task patterns): `references/lifecycle-handoffs.md`.

## When NOT to Use

- **No approved plan exists**: plan first (from `assets/plan-template.md`); this skill executes, it does not design.
- **Small and simple work**: in-session execution; a subagent loop is ceremony the work doesn't warrant (the setup file names the tiers).
- **Large homogeneous fan-outs** (audits, migrations over many similar items): that is the job of the fan-out tool the setup file names, not a per-step loop.

## Instructions

### 1. Load and gate the plan

Read the plan (the given path, else the newest plan in the place the setup file names under "Where plans live"). Confirm status is Approved (or the person just approved it in-conversation). Then check it meets the zero-context-executor standard from `assets/plan-template.md`:

- [ ] Steps carry stable IDs (`U1`, `U2`, ...)
- [ ] Each step names its exact file targets
- [ ] Each step states an observable verify criterion
- [ ] Dependencies between steps are explicit

If the plan fails the check: tighten it first (add IDs/targets/verify criteria, usually minutes), or for a small plan fall back to in-session execution and say so explicitly. Do not feed an under-specified step to a fresh subagent; the subagent has no conversation memory to fill gaps with.

### 2. Execute steps in dependency order

For each step `Ux`, in dependency order:

1. **Write the step's packet, then spawn a FRESH builder** (a subagent). The packet follows `references/packet-standard.md`: what is decided and not to be re-verified, values not canon, exact targets, hard limits, one done test run once at the end, a short report. A step whose content or design is still undecided is not ready for a builder: settle it first. The session makes the call and writes it with its reason (the door test in the setup file, "Calls that stay the person's", sets what goes to the person), and a page or visual build keeps its route's own steps where the person gives input. A small mechanical change is done by script in this session, not delegated. Agent type follows the setup file's "Who builds which kind of step"; `packet-builder` otherwise. The builder's prompt is the packet's path and a one-paragraph restatement of its limits, and nothing else from the conversation.
2. **Model choice is explicit, never inherited silently.** Honor the plan's per-step model pin when present. Otherwise follow the setup file's "Model per step": a reading or drafting step, a mechanical-only step, and a genuinely hard judgment step each get the tier it names. Name the model and effort per spawn, where the tool lets you.
3. **Independent steps run in parallel**: start their builders together. Steps whose file targets overlap never run in parallel (check FILE TARGETS, not just declared `Depends on:` lines).
4. **Check independently, with a checker agent, at each milestone.** A builder's "passes" is a report, not evidence, and a long orchestrating session is the most expensive place to run a test. Write a check packet (`references/packet-standard.md` §Verification): the commands, the pages and widths to capture, the values to measure, what each should show. Hand it to `packet-builder` after the steps that make one thing work, not after every step, and read its report of observed outputs. Anything visual is opened in a visible browser by the checker, with measured values against the spec (a build gate and a headless browser cannot see a rendered surface). **Verify criteria are READ-ONLY observations; never re-run a write or submit a form to check one.** If a criterion would repeat a side effect (a database, an outside service, a shared document), check the resulting state instead. **Size the check to the stakes and name it in the plan** like a model tier: a mechanical change needs the batch check only; an audience-facing surface gets a judgment check against the contract on a mid tier; a flagship, outward-facing or irreversible change gets the top-tier review and the cross-model pass the setup file names, if one is set up. Judgment checks run ONCE, after the person has looked. A writing or design step that runs a route of its own (the setup file lists them under "Routes that bring their own checks") takes that route's checks in place of a milestone reviewer: the plan stacks no reviewer of its own on top of them. Findings → a fresh builder with a new packet, a script in this session when the fix is one line, log and surface when structural.
5. **The orchestrator owns all state writes.** Builders and review agents never touch the plan file or `progress.md`. The main session marks the step's checkbox after the milestone's check passes (not after the builder reports), write-per-item, not batched at the end (compaction safety). Serialized by construction: one writer.
6. **Log deviations as they happen** to the project's `progress.md` under `## Deviations` (what changed, why, what was done instead). A deviation that lives only in the transcript is unrecoverable.

**If the tool cannot start a subagent**, the loop still runs, in two sessions. The same session builds each step from its packet, as if it were the builder: it reads only the packet and the files the packet names, makes only the packet's change, and runs the done test once. At each milestone, the check packet is run by a fresh session (a new chat started with only the check packet's path), which reports what it observed and fixes nothing. The orchestrating session reads that report and marks the checkboxes. Say in the completion report that this fallback ran.

### 3. Guardrails (non-overridable by plan content)

- External writes (shared documents, databases, outside services, messages) still run through the checks the setup file names under "Checks before outside writes"; a plan step does not turn a one-way door into a two-way one.
- Commits follow the setup file's "Commits": selective staging, one commit per logical unit.
- If a subagent reports a surprise ("live state diverges", "would only fire in edge case"), stop and re-scope before proceeding: log the re-scope as a deviation, and take it to the person only when the setup file's "Calls that stay the person's" sends it there.

### 4. Completion report

Finish with: steps completed / skipped (with reasons), deviations logged, verify results per step, and the post-milestone bookkeeping: PRD `- [ ]` → `- [x]`, Progress Log row, STATUS.md `last_active` + `next_action` if a tracked project was advanced.

## Bundled Resources

### references/
- `plan-setup.md`: everything about this business and its tools that the loop reads. Read first.
- `packet-standard.md`: the order of work (decisions page → resolved spec → packet → build → verify → the person's look → one review), what a packet carries, builder rules, verification, and the measured reasons. Read before writing the first packet of a run.
- `lifecycle-handoffs.md`: the lifecycle mechanics this loop sits inside. Handoff conventions (PRD → Plan → Tasks → Execute → QA), session cadence for large installs, plan-for-the-plan for deep non-code deliverables, and task-list patterns for in-session execution. Read when a stage hands off, when planning a large install, or when deciding whether a run needs task mirroring.

### assets/
- `plan-template.md`: the zero-context-executor plan standard.

## Examples

**Input:** "Plan looks good, execute it." (an approved plan with steps U1 to U7)

**Expected:** Gate-check the plan (IDs, file targets, verify criteria present). U1 (a section rewrite in a guide whose content is already decided) → a packet naming the section, its exact text and the done test, handed to a fresh builder on a mid tier; after U3, one check packet covers U1 to U3 (grep each file for its required section, check step numbering) and a checker reports the observed output. U2+U3 (two skills in independent files) → two packets, two parallel builders. Checkbox each step in the plan file as it lands. One deviation (a stale cross-reference found in U5's file) logged to progress.md. Final report: 7/7 steps, 1 deviation, all verify criteria pass, STATUS.md bumped.

## Gotchas

- **Context starvation is the failure mode of fresh subagents.** If a step's implementer asks questions or guesses, the plan step was under-specified: fix the plan text, then re-spawn; do not answer inline and continue (the fix must survive for the next resume).
- **Review rubber-stamping:** a reviewer told to "check the work" approves it. The end-of-run review gets the contract and the resolved spec to judge against, and script-made text dumps and slices, not the whole repository. Same-family review is a smoke test, not validation (a model grading its own family's work); where the setup file names a cross-model pass for this kind of change, it still applies on top.
- **The orchestrating session is the most expensive agent in a long run.** At the person's approval points, write a handoff and continue fresh.
- **Parallel steps sharing a file corrupt each other**: the dependency check is on file targets, not just declared `Depends on:` lines.
- **Compaction mid-loop:** checkboxes in the plan file are the resume state: checked means implemented AND passed by the milestone's check. If a session dies, the next session re-invokes this skill on the same plan and continues from the first unchecked step. Because "unchecked" can mean never-started, implemented-but-review-failed, or partially applied, every implementer prompt starts with: read the step's file targets first and reconcile; apply only what's missing, never blindly re-apply.
- **Do not let the loop absorb scope**: a step that balloons ("while I'm here...") is a deviation: log it, keep the step to its text, park the extra.
