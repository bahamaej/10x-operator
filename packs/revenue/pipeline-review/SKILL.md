---
name: pipeline-review
description: "Keeps the deal pipeline clean and surfaces what needs attention: scans the open deals, flags stale ones, deals with no next step, deals past their next-step date, and skipped stages, surfaces a couple of pipeline insights like a stage bottleneck or concentration risk, proposes a specific next action per flagged deal, and offers to write the updates back to the pipeline board and the affected deal records. Use for \"review my pipeline\", \"what deals need attention\", or a weekly pipeline check."
argument-hint: "[optional: a staleness threshold in days, e.g. 14]"
license: MIT
metadata:
  pack: revenue
---

# Pipeline Review

Ask for it in plain words ("review my pipeline") or run it as `/pipeline-review` in Claude Code.

A hygiene pass over the file-based CRM. It reads every open deal, flags the ones that have gone quiet or lost their next step, surfaces a couple of patterns across the whole pipeline, and proposes a specific action for each thing it flags, so a pile of deal files turns into a short list of what to actually do today.

The skill ships the **mechanics** of the review, not a judgment about which deals matter. It can tell you a deal has not been touched in three weeks and has no next step; it cannot tell you whether that deal is worth chasing. That call stays yours. The thresholds below are starting points marked `[CUSTOMIZE]`.

This pairs with `lead-qualification` (which feeds new deals in) and `strategy-read` (planning pack, which must be on; for deciding how hard to push a specific deal). Reach for this skill on a weekly cadence, or whenever the pipeline feels foggy.

---

## How to invoke

The skill reads the deal records in `business/crm/deals/` and the board at `business/crm/pipeline.md`. The operator may pass a staleness threshold in days (from `$ARGUMENTS`; if your tool does not fill it in, use what the person asked for); otherwise the default below applies.

- "review my pipeline"
- "review my pipeline, treat 21 days as stale" (treat 21 days of no touch as stale)

First, read every open deal file and the pipeline board. Use today's date to compute staleness and overdue flags. Treat the deal files as the source of truth where they and the board disagree, and note the disagreement.

---

## Operation 1: scan the open deals

**Goal:** load the current state of the pipeline so the flags and insights rest on the real records, not the board's possibly-stale summary.

### Method

1. **Read each open deal** in `business/crm/deals/`. From the frontmatter, pull `stage`, `next_step`, `next_step_date`, `created`, and from the **Touch log** the date of the most recent entry. Open means any deal not in `won` or `lost`.
2. **Read `business/crm/pipeline.md`.** Note any deal on the board whose stage or next step disagrees with its file; the file wins, and the disagreement is itself a hygiene flag.
3. **Build a working table** of open deals with their stage, last touch date, days since last touch, and next-step date. This is the substrate the rest of the review reads from.

---

## Operation 2: flag what needs attention

**Goal:** surface the deals with a mechanical problem, sorted so the worst-off are obvious.

### The flags

| Flag | Rule | Why it matters |
|---|---|---|
| **Stale** | No touch-log entry in the last `[CUSTOMIZE: 14]` days. | A deal nobody has touched in two weeks is cooling; silence kills more deals than no. |
| **No next step** | `next_step` is empty or vague (no concrete action). | A deal without a defined next action has no momentum; it drifts. |
| **Overdue** | `next_step_date` is in the past relative to today. | The action you promised yourself already slipped; it needs rescheduling or doing. |
| **Skipped stage** | Stage jumped past a normal step (e.g. `new` straight to `proposal` with no `qualified` in between). | Often means qualification got skipped; the deal may be weaker than the stage implies. |

The stage order this assumes is the template's: `new` to `qualified` to `proposal` to `won` / `lost`. If your motion uses different stages, adjust the skipped-stage rule to match (`[CUSTOMIZE]`).

### Method

1. **Apply each flag** to every open deal. A deal can carry more than one flag; list all that apply.
2. **Sort by attention need:** deals carrying multiple flags first, then overdue, then stale, then the rest.
3. **Keep the flagging mechanical.** State what the rule found, not whether the deal deserves the effort; that judgment comes from the operator, not the rule.

### Structured output

```markdown
# Pipeline Review: YYYY-MM-DD
**Staleness threshold:** [N] days   **Open deals:** [count]

## Flagged deals
| Deal | Stage | Days since touch | Flags |
|---|---|---|---|
| [deal] | [stage] | [n] | [Stale / No next step / Overdue / Skipped stage] |
```

---

## Operation 3: surface a couple of insights

**Goal:** read the pipeline as a whole and name one or two patterns a per-deal scan misses.

### Method

Pick the one or two that the current pipeline actually shows; do not force all of them.

1. **Stage bottleneck.** Where are deals piling up? If most open deals sit at one stage (say, several stuck at `proposal`), that stage is where deals go to stall, and it is worth asking why.
2. **Concentration risk.** Is too much of the pipeline's value riding on one deal, one client, or one source? Name it; a pipeline that is one deal wide is fragile.
3. **Aging.** Is the pipeline as a whole getting older (rising average days-since-touch)? That is a leading sign of neglect even before individual deals go stale.

### Structured output

```markdown
## Pipeline insights
- [the one or two patterns that the numbers actually support, each in a line with the figure behind it]
```

---

## Operation 4: propose a next action per flagged deal

**Goal:** turn each flag into a specific thing to do, so the review ends in a to-do list rather than a diagnosis.

### Method

1. **For each flagged deal, name one concrete action.** Match it to the flag: a stale deal gets a re-touch (a specific message or call); a no-next-step deal gets a next step defined; an overdue deal gets its action done or its date moved; a skipped-stage deal gets the missing qualification.
2. **Make the action concrete and datable.** "Follow up" is not an action; "send the scope outline by Friday" is.
3. **Mark the deals to let go.** If a deal has been stale for a long time with no realistic path, say so plainly and offer to move it to `lost`. Permission to drop a dead deal is part of keeping the pipeline clean.

### Structured output

```markdown
## Proposed actions
| Deal | Flag(s) | Proposed next action | Suggested date |
|---|---|---|---|
| [deal] | [flags] | [the concrete action, or "move to lost"] | YYYY-MM-DD |

## The one to do first
**[The single deal and action most worth doing today.]**
```

---

## Output: write the updates back

Offer to write the review's conclusions back into the CRM:

- **Update `business/crm/pipeline.md`:** correct any stage or next-step rows that drifted from the deal files, and refresh the `Next step` / `Due` columns for flagged deals to the proposed actions.
- **Update the affected deal records** at `business/crm/deals/YYYY-MM-DD_<slug>.md`: set `next_step` and `next_step_date` to the proposed action, and add a dated **Touch log** bullet noting the review and what changed. For a deal being retired, set `stage: lost`. **Never advance a deal to `won`** during a review: `won` is a closed-won and only the operator confirms a client actually agreed; a sent proposal or an awaited reply is still an open deal.

Keep it as an offer; do not write without confirmation, and update only the fields the review actually changed rather than rewriting whole records. Any re-touch message the review suggests is produced as a DRAFT for the operator to review and is never sent; this skill updates records and proposes actions, it does not contact anyone.

---

## Quality bar (all operations)

Before showing the output, check:

- [ ] Staleness and overdue flags were computed against today's date, not assumed.
- [ ] Where the board and a deal file disagreed, the file was treated as the truth and the disagreement was flagged.
- [ ] Each flag is mechanical (what the rule found), with the push-or-drop judgment left to the operator.
- [ ] Every flagged deal ends with one concrete, datable action, not "follow up."
- [ ] Insights are limited to patterns the numbers actually support; none are invented to fill the section.
- [ ] Any suggested re-touch message is a DRAFT and is not sent; record writes touch only changed fields.
- [ ] No AI cliches in the prose (delve, tapestry, realm, unleash, seamless, robust, leverage).

## Honest edge

This review is good at the mechanics: it will reliably catch the deal nobody touched, the next step that went missing, the action whose date slipped past. What it cannot judge is which deals genuinely matter and how hard to push each one. A deal that looks stale by the calendar might be exactly right to let sit; a fresh deal with every field filled might be going nowhere. The flags tell you where to look; the call on what to do with your limited time is yours, and for a specific deal you are unsure about, the `strategy-read` skill (planning pack) is the better place to think it through than a hygiene scan.

## Inspired by

This skill operationalizes routine pipeline-management practice into a repeatable scan; the underlying ideas are common across sales operations and not original to this project. The staleness, missing-next-step, and stage-progression checks are standard CRM hygiene practices rather than any single named framework.

For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root. Listing a source here does not imply its author endorses this project.
