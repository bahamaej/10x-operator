---
name: call-feedback
description: "Turns a sales, discovery or scoping call transcript or notes into honest coaching: a per-criterion read of how the call went, the questions and signals that got missed, the objection that got fumbled with a stronger line for next time, and the one highest-leverage change for the next call. Use after a call, or when asked to review a call, debrief a call, or coach me on this call."
argument-hint: "[paste the transcript or notes, or point to a file; optionally name the related deal]"
license: MIT
metadata:
  pack: revenue
---

# Call Feedback

Ask for it in plain words ("give me feedback on this call") or run it as `/call-feedback` in Claude Code.

A self-review instrument for the operator who runs their own sales calls and has no one to debrief with. Paste in the transcript (or your notes from memory) and this turns the raw call into coaching: where it went well, where it leaked, the objection you could have handled better, and the single change worth carrying into the next one.

The skill ships the **shape** of a discovery-call rubric, not the verdict. Every criterion below is a starting point marked `[CUSTOMIZE]`. The first time a score feels wrong for how you sell, that is the signal to edit the rubric here so it matches your actual playbook.

This reviews the call after it happened and gives you a worksheet you can act on. For a rehearsal before the next call, ask the assistant to play the prospect and practice the stronger line out loud.

---

## How to invoke

The operator pastes a call transcript or notes, or points to a file. Optionally they name the related deal (so coaching points can land in `business/crm/deals/`) and hand over their own call rubric.

- "Give me call feedback" then paste the transcript when asked
- "Call feedback: here are my notes from the discovery call with the bakery owner"
- "Call feedback: review business/crm/deals/2026-06-14_acme.md and the transcript below"

If only thin notes are available, work with them; say up front that a fuller transcript yields sharper coaching. If the operator supplied their own rubric, use it in place of the default below and say so. Do not over-interview; this is a fast debrief, not a fresh discovery.

---

## Operation 1: score the call

**Goal:** give a per-criterion read of how the call went, so the feedback names specific moves rather than a vague "good call / bad call."

### The rubric

Five default criteria for a discovery or scoping call. Replace, drop, or add your own; these are common across consultative selling but they are not law. The point is a per-criterion read, not a single number.

| Criterion | What a strong call looks like | `[CUSTOMIZE]` weight |
|---|---|---|
| **Diagnosed before pitching** | Asked enough about their situation to understand the problem before proposing anything. | `[CUSTOMIZE: 5]` |
| **Surfaced need, authority, budget, timeline** | Learned whether there is a real problem, who decides, what they can spend, and when they need it. | `[CUSTOMIZE: 4]` |
| **Handled objections** | Heard the real concern, addressed it directly, did not get defensive or talk past it. | `[CUSTOMIZE: 3]` |
| **Listened more than pitched** | Let them talk; followed their thread instead of running a script. | `[CUSTOMIZE: 3]` |
| **Set a concrete next step** | Ended with a specific, dated, agreed action, not a vague "let me think." | `[CUSTOMIZE: 4]` |

Weights run 1 (minor) to 5 (decisive). The defaults say diagnosing first and setting a real next step decide most of whether a call worked. If that is not how your sales motion runs, change the numbers; that is the whole point of the instrument.

### Scoring procedure

1. **Read the call against each criterion.** Score each 1 to 5 from what the transcript or notes actually show. Where the evidence is thin (notes rather than a transcript), mark the score as a read, not a measurement.
2. **Quote the moment for each criterion.** A score without an anchor is hard to learn from. Point to the line or the part of the call where the criterion was met or missed.
3. **Compute, but lead with the per-criterion read.** Multiply each score by its weight and sum if a total helps, but the coaching lives in the per-criterion reads, not the number.
4. **Name the one criterion that most shaped the outcome,** up or down.

### Structured output

```markdown
# Call Feedback: [who the call was with, in a line]

**Date of call:** YYYY-MM-DD
**Source:** [full transcript / notes from memory]

## Per-criterion read
| Criterion | Score (1-5) | What happened (anchor it to the call) |
|---|---|---|
| Diagnosed before pitching | [s] | [the moment; mark as a read if from thin notes] |
| Surfaced need / authority / budget / timeline | [s] | |
| Handled objections | [s] | |
| Listened more than pitched | [s] | |
| Set a concrete next step | [s] | |

**The one criterion that most shaped this call:** [name it, up or down].
```

---

## Operation 2: what was missed

**Goal:** surface the questions not asked and the signals not followed, which is where most of the learning on a call hides.

### Method

1. **Find the unasked questions.** Walk the four basics (need, authority, budget, timeline) and any custom ones from your rubric. Which never got asked? An unasked budget question is a deal you cannot size.
2. **Find the dropped signals.** People hand you openings: a complaint about their current setup, a passing mention of a deadline, a name of whoever else has to approve. Find the moments where they said something and the call moved on instead of pulling the thread.
3. **Separate the costly misses from the minor ones.** Not every unasked question matters. Name the two or three misses that actually cost information you needed to move the deal.

### Structured output

```markdown
## What was missed
**Questions not asked**
- [question]: [why it mattered for this deal]

**Signals not followed**
- [the thing they said] -> [the thread that went unpulled]

**The miss that cost the most:** [the single one, and what it would have told you].
```

---

## Operation 3: the objection that got fumbled

**Goal:** take the objection that landed worst and write a stronger line to use next time, so the same wall does not stop the next call.

### Method

1. **Find the objection that got handled worst.** The one where the answer was defensive, evasive, a price drop reflex, or a topic change. If no objection came up, say so and note that surfacing the real hesitation is itself a skill to work on.
2. **Name what the objection was really about.** "It's expensive" is often "I'm not sure it will work" or "I can't sell this internally." Get under the stated words.
3. **Write a stronger line.** One or two sentences that acknowledge the real concern and answer it without getting defensive or discounting on reflex. Keep it in the operator's voice; mark anything offer-specific as `[CUSTOMIZE]` so they fill in their own proof or terms.

### Structured output

```markdown
## The objection that got fumbled
**They said:** [the objection, roughly quoted]
**It was really about:** [the concern underneath]
**What happened:** [how it got handled, and why that was weak]
**A stronger line for next time:**
> [one or two sentences, in your voice; `[CUSTOMIZE]` any proof or terms]
```

---

## Operation 4: the one highest-leverage change

**Goal:** compress everything above into a single change for the next call, because one real change beats five aspirational ones.

### Method

1. **Look across the three operations.** The low criterion score, the costly miss, the fumbled objection: which one, if fixed, would most improve the next call?
2. **Make it a behavior, not a resolution.** "Be more confident" is not actionable. "Ask the budget question before talking scope" is. Phrase it as something to do, at a specific point in the call.
3. **Tie it to a trigger.** Name the moment in the next call where this change kicks in, so it is a cue rather than a hope.

### Structured output

```markdown
## The one change for the next call
**Do this:** [the single behavior, made concrete].
**Trigger:** [the moment in the call when it kicks in].
**Why this one:** [the pattern from this call it fixes].
```

---

## Output: append to the deal

If a related deal was named, offer to append the key coaching points and the agreed next step to that deal's touch log. Update `business/crm/deals/YYYY-MM-DD_<slug>.md` (the deal record built from `templates/crm-deal.md`; the open deals are listed in `business/crm/pipeline.md`): add a dated bullet to the **Touch log** summarizing the call and the next step, and set `next_step` / `next_step_date` to whatever was agreed on the call. If no deal exists yet for this contact, offer to create one at `business/crm/deals/YYYY-MM-DD_<slug>.md` instead. Keep it as an offer; do not write without confirmation.

Any follow-up message that comes out of the call (a recap email, a next-step note to the prospect) is produced as a DRAFT for your review and is never sent. The skill writes records and drafts; it does not contact anyone.

---

## Quality bar (all operations)

Before showing the output, check:

- [ ] Every criterion score is anchored to a moment in the call, not asserted.
- [ ] Scores drawn from thin notes are marked as reads, not measurements.
- [ ] The output ends in one concrete behavior change, not a list of resolutions.
- [ ] The stronger objection line is in the operator's voice, with offer-specifics left as `[CUSTOMIZE]`.
- [ ] No real third-party names are exposed beyond what the operator already supplied; no other operator's calls enter the review.
- [ ] Plain prose, no filler or hype words.

## Honest edge

A transcript self-review is good at surfacing patterns: the question you keep forgetting to ask, the objection that keeps winning, the next step you keep leaving vague. What it cannot do is build the skill. Reading about a stronger objection line is not the same as delivering it under pressure, and a worksheet cannot give you the live reps that actually move you from knowing to doing. Use this to spot the pattern; get the reps from real calls, and get a second read from a coach or a peer group who can hear what a transcript flattens. For a live rehearsal before the next call, ask the assistant to play the prospect; that is better practice than this after-the-fact worksheet.

## Inspired by

This skill operationalizes well-established sales practice into a repeatable worksheet; the contribution is the structure, not the underlying ideas.

- The diagnose-before-prescribing and listen-more-than-pitch emphasis reflects long-standing consultative-selling practice, associated with Mack Hanan's "Consultative Selling" and the question-led discovery approach Neil Rackham documented in "SPIN Selling."
- The need / authority / budget / timeline checklist is a generic qualification frame common across sales practice; it is not original to this project.

For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root. Listing a source here does not imply its author endorses this project.
