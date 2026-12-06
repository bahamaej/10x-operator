---
name: decision-toolkit
description: Four worksheets for making the call yourself: decide (weighted scoring of options), prioritize (rank competing work), premortem (imagine the plan failed, then work backward to why) and focus-audit (compare where your time went with where it should go). Each produces a structured, editable output you can act on. Use for "help me decide", "what should I do first", "stress-test this plan before I commit" or "where is my time actually going".
argument-hint: "[decide|prioritize|premortem|focus-audit] [topic]"
license: MIT
metadata:
  pack: thinking
---

# Decision Toolkit

Ask for it in plain words ("help me decide between these two") or run it as `/decision-toolkit` in Claude Code.

Four thinking operations for the operator who has to make the call themselves. Each one turns a fuzzy "I'm not sure what to do" into a structured output you can act on, defend later, and revise as you learn.

The four operations answer four different questions:

| Operation | The question it answers | Use when |
|---|---|---|
| **decide** | "Which option should I pick?" | You have 2+ named choices and need a defensible pick. |
| **prioritize** | "What should I do first?" | You have a pile of competing work and limited time. |
| **premortem** | "What will I wish I had known?" | You are about to commit to a plan and want to catch failure early. |
| **focus-audit** | "Is my time going where it should?" | You feel busy but unsure the busyness is the right busyness. |

This skill is a set of tools you work through yourself in the session, as a worksheet. For an outside read on one decision from a fresh context, use `strategy-read` (planning pack, must be on).

**Customize freely.** Every operation ships with default criteria and weights. They are starting points, not law. The `[CUSTOMIZE]` markers below show where to tune the instrument to how you actually think. The output is yours to edit.

---

## How to invoke

Parse the operation and topic from `$ARGUMENTS` (if your tool does not fill it in, use what the person asked for). The first word selects the operation; the rest is the topic.

- `decide should I take on the retainer client or keep chasing project work`
- `prioritize` (then list the items when asked)
- `premortem launching the paid community next month`
- `focus-audit` (then describe last week, or paste your calendar)

If no operation is named, ask which of the four fits, using the question-it-answers column above. If the topic is missing, ask one or two questions to get it, then proceed. Do not over-interview; these are fast instruments, not a full requirements gathering.

---

## Operation 1: decide

**Goal:** turn a set of options into a defensible recommendation, with the reasoning visible so you can disagree with it.

### Method

1. **Name the options.** Get the real, distinct choices on the table (including "do nothing" if that is genuinely an option). If there is only one option, there is no decision; say so and stop.
2. **Surface the decision's weight.** Ask one question: is this easy to reverse, or hard? An easily reversed choice deserves a fast call and a bias toward action; a hard-to-reverse choice deserves more care. State which kind this is, because it changes how much rigor the rest of the method warrants.
3. **Set the criteria that actually matter.** Default starting set (replace with your own):
   - `[CUSTOMIZE]` Impact on the goal (how much does this move the thing I care about?)
   - `[CUSTOMIZE]` Cost (money, time, energy)
   - `[CUSTOMIZE]` Speed to result (how soon do I see whether it worked?)
   - `[CUSTOMIZE]` Reversibility (how cheaply can I undo it?)
   - `[CUSTOMIZE]` Fit (does it match who I am and where I am going?)
4. **Weight the criteria.** Assign each a weight from 1 (minor) to 5 (decisive). Most people skip this and let a loud-but-minor criterion dominate. Naming the weights stops that.
5. **Score each option** against each criterion, 1 to 5. Be honest where you have no data; mark a guess as a guess.
6. **Compute and read.** Multiply score by weight, sum per option. The highest total is the suggestion, not the verdict.
7. **Run the gut check.** Ask yourself: if the math points at an option you do not want, why? That reluctance is data the table missed. Surface it before locking the call.
8. **Recommend with reasoning.** State the pick, the one or two criteria that drove it, and the strongest case against it.

### Structured output

```markdown
# Decision: [the question]

**Reversibility:** [easy to reverse / hard to reverse]; [one line on what that means for how fast to move]
**Date:** YYYY-MM-DD

## Options
- A: [option]
- B: [option]
- C: [option]

## Scoring

| Criterion | Weight | A | B | C |
|---|---|---|---|---|
| [criterion 1] | [1-5] | [1-5] | [1-5] | [1-5] |
| [criterion 2] | [1-5] | ... | ... | ... |
| **Weighted total** |  | **[sum]** | **[sum]** | **[sum]** |

## Recommendation
**[Option X]**, driven mainly by [criterion]. 

**The honest case against it:** [the strongest reason this could be wrong].

**Gut check:** [does the math match the gut? if not, what is the gut catching?]

## What would change this
[The one new fact that would flip the recommendation, so you know what to watch for.]
```

Offer to save the result to `knowledge/decisions/YYYY-MM-DD_<slug>.md` so future-you does not re-litigate it.

---

## Operation 2: prioritize

**Goal:** rank a pile of competing items so the next thing to do is obvious, and the things to drop are named out loud.

### Method

1. **List the items.** Get every candidate on one list. The act of seeing them together is half the value.
2. **Pick the lens.** Default is a value-vs-effort read; offer alternatives so the instrument fits the situation:
   - **Value vs effort** (default): biggest payoff for least work first. Good for a mixed backlog.
   - **Urgent vs important**: separates what screams loudest from what matters most. Good when reactive work is crowding out real work.
   - **`[CUSTOMIZE]` your own lens**: e.g. revenue-now vs revenue-later, or energy-giving vs energy-draining.
3. **Score each item on the two axes**, 1 to 5. For value-vs-effort: value 1 to 5, effort 1 to 5.
4. **Sort into quadrants** (or rank by a value-minus-effort score). For value-vs-effort:
   - **Do first**: high value, low effort.
   - **Plan in**: high value, high effort. Needs a slot, not a spare moment.
   - **Fill-in**: low value, low effort. Only when waiting on something else.
   - **Drop**: low value, high effort. Name these explicitly; the point is permission to not do them.
5. **Name the one next action.** A ranking that does not end in "so do X next" failed.

### Structured output

```markdown
# Priorities: [the set]

**Lens:** [value-vs-effort / urgent-vs-important / custom]
**Date:** YYYY-MM-DD

| Item | [Axis 1] | [Axis 2] | Quadrant |
|---|---|---|---|
| [item] | [1-5] | [1-5] | [Do first / Plan in / Fill-in / Drop] |

## Do first
1. [item]: [why it leads]

## Plan in (needs a real slot)
- [item]

## Drop (deliberately not doing)
- [item]: [why it is not worth it]

## Next action
**[The single thing to do next.]**
```

---

## Operation 3: premortem

**Goal:** before committing to a plan, imagine it has already failed and work backward to the causes, so you can defuse them while it is still cheap.

### Method

1. **State the plan and the commit point.** What are you about to do, and what is the moment of no easy return?
2. **Jump to the failure.** Frame it in the past tense: "It is [horizon] from now. This failed. It was a clear, avoidable failure." The past-tense framing is the trick; it gives permission to name doubts that "will it work?" suppresses.
3. **List the causes.** Generate every plausible reason it failed. Push past the first three; the useful ones are usually fourth or fifth. Cover at least:
   - What I assumed that turned out false.
   - What I depended on that did not come through.
   - What I underestimated (time, cost, difficulty, resistance).
   - What outside my control went against me.
4. **Rate each cause** on likelihood (how probable) and damage (how bad if it hits), low/medium/high each.
5. **Defuse the live ones.** For every high-likelihood or high-damage cause, name one concrete thing to do now: a check to add, an assumption to test cheaply, a fallback to line up, or a reason to not proceed.
6. **Decide.** After seeing the failure modes, is the plan still worth it as-is, worth it with the safeguards added, or not worth it? Say which.

### Structured output

```markdown
# Premortem: [the plan]

**Commit point:** [the moment of no easy return]
**Horizon:** [when we would know it failed]
**Date:** YYYY-MM-DD

## "It failed. Here is why."

| Failure cause | Likelihood | Damage | Safeguard (do this now) |
|---|---|---|---|
| [cause] | L/M/H | L/M/H | [concrete action, or "accept the risk"] |

## The one most likely to actually happen
[Name it, and what you are doing about it.]

## Verdict
[Proceed as-is / Proceed with the safeguards above / Do not proceed]: [one line why].
```

Offer to save to `knowledge/decisions/` if the plan is a real commitment worth a record.

---

## Operation 4: focus-audit

**Goal:** compare where your time and attention actually went against where they should have gone, and surface the gap.

### Method

1. **Get the actuals.** Ask the operator to reconstruct the last week (or paste a calendar): the main buckets of where time went, with a rough share of total for each. Rough is fine; precision is not the point.
2. **Get the intended.** Ask what the few things are that actually drive the business or the goal forward. Most of the result comes from a small share of the work; the aim is to find whether time matches that small vital share.
3. **Compare.** Lay actual share against "should be" share, bucket by bucket. The gaps are the finding.
4. **Name the drains.** Which buckets are eating time out of proportion to what they return? Be specific: the recurring meeting, the inbox, the low-value client, the rabbit hole.
5. **Name the starved.** Which high-leverage things got too little? These are usually the quiet, non-urgent, compounding things that never scream for attention.
6. **Propose one shift.** One concrete change for next week: a thing to stop, shrink, delegate, or protect a block for. One real change beats five aspirational ones.

### Structured output

```markdown
# Focus Audit: week of YYYY-MM-DD

## Where time actually went
| Bucket | Actual share | Should-be share | Gap |
|---|---|---|---|
| [bucket] | [~%] | [~%] | [over / under / about right] |

## Drains (eating more than they return)
- [bucket]: [the specific thing]

## Starved (high-leverage, got too little)
- [bucket]: [why it matters]

## The one shift for next week
**[Stop / shrink / delegate / protect a block for X.]**: [the change, made concrete].
```

---

## Quality bar (all operations)

Before showing the output, check:

- [ ] The output ends in an action or a recommendation, not just analysis.
- [ ] Where a number or score is a guess, it is marked as a guess.
- [ ] The strongest counter-case is stated, not hidden (decide, premortem).
- [ ] Criteria, weights, and lenses were treated as editable, not as the right answer.
- [ ] No AI clichés in the prose (delve, tapestry, realm, unleash, seamless, robust).

## Notes

- These are fast instruments. If an operation is taking more than a handful of questions to set up, simplify it rather than deepen it.
- For a live back-and-forth on decide or premortem, just talk it through with your assistant. For an outside read from a fresh context, use `strategy-read` (planning pack, must be on). This skill is for when you want the worksheet.
- The defaults are deliberately generic. The first time an operation feels slightly wrong for how you think, that is the signal to edit its criteria or lens here.

## Inspired by

These operations operationalize well-established thinking tools into repeatable worksheets. The ideas are not original to this project; the contribution is turning them into instruments you can run in seconds. Credit where it is due:

- **decide** draws on multi-criteria decision analysis (weighted-criteria scoring, a staple of decision science) and the reversible-versus-irreversible distinction Jeff Bezos popularized as "one-way and two-way door" decisions.
- **prioritize** draws on value-versus-effort prioritization (common in product practice) and the urgent-versus-important grid known as the Eisenhower matrix (attributed to Dwight D. Eisenhower, popularized by Stephen Covey).
- **premortem** is Gary Klein's technique, introduced in the Harvard Business Review in 2007: imagine the plan has already failed, then work backward to the causes.
- **focus-audit** rests on the Pareto principle (Vilfredo Pareto, with the "vital few" framing developed by Joseph Juran): a small share of the work produces most of the result.

For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root. Listing a source here does not imply its author endorses this project.
