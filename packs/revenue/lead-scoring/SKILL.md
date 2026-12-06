---
name: lead-scoring
description: "Scores an inbound inquiry or lead against a weighted matrix and gives a chase, nurture or decline verdict, plus a self-calibration exercise that tunes the matrix to your real outcomes. Use to triage leads, decide which to chase and which to decline, or build a repeatable scoring matrix so the call is consistent instead of vibes-based."
argument-hint: "[score|calibrate] [the inquiry, or paste a few]"
license: MIT
metadata:
  pack: revenue
---

# Lead Scoring

Ask for it in plain words ("score this lead") or run it as `/lead-scoring` in Claude Code.

A weighted matrix that turns "should I take this one?" into a number you can defend, plus a calibration loop that tunes the matrix to how your deals actually turn out. Built for the operator who fields inbound inquiries themselves and cannot afford to chase every one.

The skill ships the **shape**, not the answer. Every criterion and weight below is a starting point marked `[CUSTOMIZE]`. The first time a score feels wrong, that is the signal to edit the matrix here. The calibration operation exists to make that tuning evidence-based rather than a guess.

This is the repeatable instrument for a stream of inquiries. For a single hard call, talk it through with the assistant, or use the strategy-read skill (planning pack, which must be on) for an outside read.

---

## How to invoke

Take the operation from `$ARGUMENTS` (if your tool does not fill it in, use what the person asked for). The first word selects it; the rest is the inquiry.

| Operation | What it does | Ask like |
|---|---|---|
| **score** (default) | Scores one inquiry against the weighted matrix and gives a chase / nurture / decline verdict. | "Score this: web design inquiry, $3k budget, wants it next week" |
| **calibrate** | Walks the self-calibration exercise: score your last 5 real inquiries, compare to how they turned out, adjust the weights. | "Calibrate my lead scoring" |

If no operation is named, assume `score`. If the inquiry details are thin, ask one or two questions to fill the criteria below, then proceed. Do not over-interview; this is a fast triage instrument.

---

## Operation 1: score

**Goal:** turn an inbound inquiry into a weighted score and a clear verdict, with the reasoning visible so you can override it.

### The matrix

Five default criteria. Replace, drop, or add your own; these are common across service and product businesses but they are not law.

| Criterion | What it measures | `[CUSTOMIZE]` weight |
|---|---|---|
| **Fit** | How well the work matches what you do best and want more of. | `[CUSTOMIZE: 5]` |
| **Budget** | Whether the money on the table clears your floor. | `[CUSTOMIZE: 5]` |
| **Urgency** | Whether they need it on a timeline you can actually serve. | `[CUSTOMIZE: 3]` |
| **Clarity** | How well they know what they want (vague briefs cost you later). | `[CUSTOMIZE: 3]` |
| **Reach** | Whether this client opens doors: referrals, a portfolio piece, a new segment. | `[CUSTOMIZE: 2]` |

Weights run 1 (minor) to 5 (decisive). The defaults above say fit and budget decide most calls, urgency and clarity matter, reach is a tiebreaker. If that is not how your business works, change the numbers. They are the whole point of the instrument.

### Scoring procedure

1. **Confirm the criteria and weights.** Read the matrix to the operator (or assume the defaults if they say "just use defaults"). If any weight is obviously wrong for this business, flag it and offer to adjust before scoring.
2. **Score each criterion 1 to 5** for this inquiry, against what you know. Be honest where you are guessing; mark a guess as a guess.
3. **Apply the gates first.** Some criteria are pass/fail, not weighted. The default hard gate is the **budget floor**: if the inquiry cannot clear your stated minimum, it is a decline regardless of total score. Name any gate that fired before showing the math, so a high score on a deal that fails a gate never looks like a green light.
4. **Compute.** Multiply each score by its weight, sum the products. Note the maximum possible total (sum of weights times 5) so the score reads as a fraction, not a bare number.
5. **Map to a verdict band.** Default bands (also `[CUSTOMIZE]`, expressed as a share of the max):
   - **Chase** (>= 70% of max): worth your real time; respond fast.
   - **Nurture** (40% to 69%): not now, not never; a templated reply and a note to revisit.
   - **Decline** (< 40%, or any hard gate failed): say no cleanly and move on.
6. **State the verdict with its driver.** Name the band, the one or two criteria that drove the total, and the single thing that would move it up a band (often "a real budget" or "a clearer brief").

### Structured output

```markdown
# Lead Score: [the inquiry in a line]

**Date:** YYYY-MM-DD
**Hard gates:** [passed / FAILED on <gate> -> auto-decline]

| Criterion | Weight | Score (1-5) | Weighted | Note |
|---|---|---|---|---|
| Fit | [w] | [s] | [w*s] | [one line; mark guesses] |
| Budget | [w] | [s] | [w*s] | |
| Urgency | [w] | [s] | [w*s] | |
| Clarity | [w] | [s] | [w*s] | |
| Reach | [w] | [s] | [w*s] | |
| **Total** | | | **[sum] / [max]** | **[xx% of max]** |

## Verdict
**[Chase / Nurture / Decline]**, driven mainly by [criterion].

**What would move it up a band:** [the one change, e.g., "a budget above the floor"].

**Override check:** [does the number match your gut? if not, what is the gut catching that the matrix missed?]
```

Offer to record the scored lead in the CRM (the company brain): create or update a deal at `business/crm/deals/YYYY-MM-DD_<slug>.md` from `templates/crm-deal.md` (the kit's own customer list, never a hosted CRM), populating `fit_score` with the total and `stage` from the verdict (chase to `qualified`, nurture to `new`, decline to `lost`), and add a row to `business/crm/pipeline.md`. Keep it as an offer; do not write without confirmation.

---

## Operation 2: calibrate (score your last 5 inquiries)

**Goal:** the matrix above is generic on purpose. This exercise makes it yours by checking its scores against reality. You score five inquiries you already know the outcome of, see where the matrix agreed and disagreed with how things actually went, and adjust the weights so it predicts better next time.

### The exercise

1. **Pull five recent, real inquiries you know the outcome of.** Good signups, bad clients, ones you declined and were glad, ones you took and regretted. The mix matters more than the count; five is enough to see a pattern. Use only your own data; never paste another operator's pipeline.
2. **Score each one with the current matrix** as if the outcome were unknown. Record the total and the band the matrix would have assigned.
3. **Write the real outcome next to each.** Did it become a great client, an okay one, a bad one, or rightly declined? A one-word verdict is fine.
4. **Find the disagreements.** Two kinds matter:
   - **False green:** the matrix said Chase, the outcome was bad. Something the matrix overweighted, or a gate it is missing.
   - **False red:** the matrix said Decline or Nurture, the outcome was great. Something the matrix underweighted.
5. **Diagnose the cause.** For each disagreement, ask which criterion or weight was responsible. A recurring false green on low-budget-but-high-fit work, for example, says budget is overweighted for you, or fit is underweighted.
6. **Propose one adjustment.** Change a weight, add a criterion, or add a hard gate. One real change per calibration round beats five speculative ones. Re-score the five with the adjusted matrix to confirm it now fits the outcomes better.

### Structured output

```markdown
# Lead-Scoring Calibration: YYYY-MM-DD

## The five
| Inquiry | Matrix total | Matrix band | Real outcome | Agree? |
|---|---|---|---|---|
| [inquiry] | [n/max] | [band] | [great/ok/bad/declined-rightly] | [yes / FALSE GREEN / FALSE RED] |

## Disagreements and their cause
- [inquiry]: [false green/red]. Caused by [criterion/weight], because [reason].

## The one adjustment
**[Re-weight X / add criterion Y / add hard gate Z]**, because [the pattern it fixes].

## Re-score check
[Did the adjustment make the matrix agree with the five outcomes? If a deliberate disagreement remains, name why it is acceptable.]

## New matrix
[The updated criteria + weights, ready to paste back into the skill.]
```

Offer to save the calibrated matrix to `knowledge/decisions/YYYY-MM-DD_lead-calibration.md` first, so the new weights and the reasoning behind them are a durable record. Only once a few calibration rounds agree on the same weights should you update the matrix table in this skill so they become the default. Re-run calibration whenever a run of inquiries starts feeling mis-scored, or every quarter, whichever comes first.

---

## Quality bar (both operations)

Before showing the output, check:

- [ ] Hard gates are evaluated and named before the weighted total, so a gate failure never reads as a green light.
- [ ] Every score that is a guess is marked as a guess.
- [ ] The verdict ends in an action (chase / nurture / decline), not just a number.
- [ ] Weights and criteria were treated as editable, not as the right answer.
- [ ] No real client names or another operator's data entered the matrix; calibration uses only the operator's own outcomes.
- [ ] Plain prose, no filler or hype words.

## Notes

- The shipped weights are deliberately generic. They will be wrong for your business until you calibrate; that is expected, not a bug.
- For a single high-stakes inquiry where the matrix and your gut disagree, talk it through with the assistant (or get an outside read from the strategy-read skill, planning pack) rather than trusting the number alone.
- Keep the matrix small. A scoring instrument with ten criteria is slower than reading the inquiry; if you find yourself adding criteria, ask whether you are tuning or just avoiding the call.
