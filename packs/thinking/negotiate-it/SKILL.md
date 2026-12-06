---
name: negotiate-it
description: Prepares you for a negotiation before you say a word. Three operations (know-your-floor, map-the-zone, plan-your-moves) for finding your walk-away number and your real alternative, estimating the other side's limits and the overlap where a deal can exist, and planning your opening number and how to frame concessions. Each produces a structured, editable output. Use for "prep me for this negotiation", "what is my walk-away", "where should I open" or "how do I frame this concession".
argument-hint: "[know-your-floor|map-the-zone|plan-your-moves] [the deal]"
license: MIT
metadata:
  pack: thinking
---

# Negotiate It

Ask for it in plain words ("prep me for this negotiation") or run it as `/negotiate-it` in Claude Code.

Three preparation operations for the operator who has to sit across the table themselves. Each one turns "I'm not sure what I'd accept" into a structured output you can act on, hold to under pressure, and revise as you learn more.

The job this skill does: **know my floor, their floor, and my walk-away.** The side that knows its own numbers, and has a real alternative if the deal falls through, holds the power. These operations get you there before you say a word.

The three operations answer three different questions:

| Operation | The question it answers | Use when |
|---|---|---|
| **know-your-floor** | "What's the worst deal I'd still say yes to, and what do I do if I walk?" | You need your true walk-away number and your backup plan before you talk. |
| **map-the-zone** | "Where can a deal actually exist between us?" | You want to estimate their limits and find the overlap, or learn there is none. |
| **plan-your-moves** | "Where do I open, and how do I frame what I give up?" | You have your numbers and want a fair, prepared opening and concession plan. |

This skill is preparation, not a live coach: you run it before the conversation so you walk in with your numbers settled instead of inventing them in the room.

**Customize freely.** Every operation ships with default prompts and structure. They are starting points, not law. The `[CUSTOMIZE]` markers below show where to tune the instrument to your situation. The output is yours to edit.

---

## How to invoke

Parse the operation and the deal from `$ARGUMENTS` (if your tool does not fill it in, use what the person asked for). The first word selects the operation; the rest names the deal.

- `know-your-floor the annual retainer renewal with my biggest client`
- `map-the-zone buying out the contractor's remaining hours`
- `plan-your-moves the speaking fee for the March conference`

If no operation is named, ask which of the three fits, using the question-it-answers column above. The natural order is know-your-floor, then map-the-zone, then plan-your-moves, but each runs on its own. If the deal is missing, ask one or two questions to get it, then proceed. Do not over-interview; these are fast instruments, not a full discovery.

---

## Operation 1: know-your-floor

**Goal:** find your true walk-away point and the strength of your backup, so you never accept a deal that is worse than simply walking.

Operationalizes the best-alternative-to-a-deal idea with a quick cost-benefit read: your power in any negotiation comes from what you can do instead, not from how badly you want this one to close.

### Method

1. **Name the deal and what you actually want from it.** One line on the agreement you are after and the few things that matter most in it (price, timeline, scope, terms).
2. **Spell out your best alternative.** If this deal does not happen, what is your single best other move? Take the work elsewhere, keep the status quo, do it yourself, wait. Make it concrete and real, not "I'll figure something out." This is your source of power.
3. **Cost-benefit the alternative.** What does that backup actually get you, and what does it cost (money, time, hassle, relationship)? A weak backup means you need this deal more than you thought; a strong one means you can hold firm.
4. **Convert the alternative into your walk-away number.** Your floor is the point where this deal stops being better than your best alternative. Below it, walking is the smarter move. State it as a number or a clear line, not a vibe.
5. **Mark what is a guess.** Some inputs (their flexibility, the value of your backup) you are estimating. Flag each guess so you know which numbers to firm up before the conversation.
6. **State the floor and the trigger.** End with the walk-away number and the one condition that, if the other side crosses it, means you stop and take your alternative.

### Structured output

```markdown
# Floor: [the deal]

**Date:** YYYY-MM-DD
**What I want most:** [the 1-3 terms that matter]

## My best alternative (if this deal dies)
[The concrete other move.]

| Alternative | What it gets me | What it costs | Strength |
|---|---|---|---|
| [backup] | [benefit] | [cost] | [weak / okay / strong] |

## My walk-away
**Floor:** [the number or clear line below which walking beats the deal].
**Why this is the floor:** [one line tying it to the alternative above].

## Guesses to firm up
- [input I am estimating]: [how I would confirm it]

## Walk-away trigger
**If [condition], I stop and take my alternative.**
```

Offer to save the result to `knowledge/decisions/YYYY-MM-DD_<slug>.md` so you do not re-derive your floor mid-conversation.

---

## Operation 2: map-the-zone

**Goal:** estimate the other side's limits, then find the overlap where a deal can exist, or name clearly that no overlap exists.

Operationalizes the zone-of-possible-agreement idea: a deal is only possible where your acceptable range and theirs overlap. If they do not overlap, no amount of skill closes the gap, and knowing that early saves you the negotiation.

### Method

1. **Restate your floor.** Pull in your walk-away from know-your-floor, or set it now. This is one edge of the zone.
2. **Estimate their floor.** Put yourself in their position: what is the worst deal they would still accept, given their own likely alternatives? You are guessing here; that is fine, mark it as a guess and reason it out rather than skipping it.
3. **Set both opening hopes.** What is the best realistic outcome you would love, and what is theirs? These are the optimistic edges; the floors are the hard edges.
4. **Find the overlap.** Lay your range against theirs. The span between your floor and their floor is the zone where a deal can live.
   - **Overlap exists:** name the range. Any deal inside it beats both sides walking.
   - **No overlap:** say so plainly. Either someone's floor has to move, a term outside price has to change the math, or there is no deal. Name which.
5. **Find what could widen a tight zone.** If the overlap is thin or absent, list the non-price levers that could move a floor: timeline, scope, payment terms, future work, risk-sharing. Often the zone opens on a term nobody was negotiating.
6. **State the read.** End with where the zone is, how confident you are in their floor, and the one thing to test in conversation to confirm it.

### Structured output

```markdown
# Zone: [the deal]

**Date:** YYYY-MM-DD

## The ranges
| Side | Floor (walk-away) | Opening hope |
|---|---|---|
| Me | [number/line] | [best realistic] |
| Them (estimated) | [number/line] *(guess)* | [best realistic] *(guess)* |

## The overlap
**[Zone exists: range is X to Y]** / **[No overlap: gap is Z]**
[One line on what any deal inside the zone, or the absence of one, means.]

## Levers that could widen the zone
- [non-price term]: [how it changes a floor]

## The read
**Confidence in their floor:** [low / medium / high].
**One thing to test in the room:** [the question or signal that confirms their floor].
```

---

## Operation 3: plan-your-moves

**Goal:** prepare an opening number and a concession plan that claim fair value, using where to anchor and how to frame what you give up.

Operationalizes two well-studied tactics: the opening number pulls the final outcome toward it, and people feel a loss more sharply than an equal gain, so a concession framed as something the other side stands to lose lands harder than the same thing framed as a gift.

**Ethics guardrail.** These tactics are for claiming your fair share of value in a deal where both sides can win, not for pressuring someone into a deal that is bad for them. Anchor inside what you can honestly defend. Frame losses that are real, not invented. If a move only works because the other side is uninformed or cornered, do not make it. A reputation outlasts any single negotiation.

### Method

1. **Set the anchor.** Decide your opening number. Open near the top of the zone you mapped, ambitious but defensible, because the first number on the table pulls the settling point toward it. If you cannot justify the anchor with a straight face, it is too high; bring it down.
2. **Arm the anchor with a reason.** A number alone invites a counter; a number with a reason ("this reflects X scope and Y outcome") sets the terms of the discussion. Write the one-line justification you will say out loud.
3. **Plan the concession ladder.** List what you are willing to give, in order, and what you want back for each. Concede slowly and in shrinking steps; a fast or large concession signals there is more room.
4. **Frame each concession as a loss avoided.** For the things you want them to value, describe what they would lose by not agreeing, not just what they gain by agreeing. Same fact, sharper pull. Keep the framed loss real.
5. **Decide your first move and your reaction to theirs.** What you open with, and how you respond if they anchor first (do not negotiate against their extreme anchor; re-anchor to your defensible number).
6. **State the plan.** End with your opening line, your bottom line (the floor, restated), and the first concession you are prepared to trade.

### Structured output

```markdown
# Moves: [the deal]

**Date:** YYYY-MM-DD
**My floor (do not cross):** [walk-away from know-your-floor]

## The anchor
**Opening number:** [ambitious, defensible].
**Said out loud as:** "[the one-line justification]".

## Concession ladder (give in this order, shrinking each time)
| I give | I ask in return | Framed as (loss they avoid) |
|---|---|---|
| [concession] | [what I want back] | [the real loss this avoids for them] |

## If they anchor first
[How I re-anchor to my defensible number instead of negotiating off their extreme.]

## The plan
**Open with:** [the line].
**First concession I'll trade:** [the move].
**Walk if:** [the floor, restated].
```

Offer to save to `knowledge/decisions/` if this is a real deal worth a record.

---

## Quality bar (all operations)

Before showing the output, check:

- [ ] The output ends in an action, a number, or a clear line, not just analysis.
- [ ] Every estimate of the other side is marked as a guess.
- [ ] The floor (walk-away) is a concrete number or line, never a vibe.
- [ ] In plan-your-moves, the tactics claim fair value and the framed losses are real, not invented.
- [ ] No AI clichés in the prose (delve, tapestry, realm, unleash, seamless, robust).

## Notes

- These are fast preparation instruments. If an operation takes more than a handful of questions to set up, simplify it rather than deepen it.
- Run them in order for a full deal: floor first, then zone, then moves. Each later operation pulls numbers from the earlier one.
- The strongest move in any negotiation is a real alternative. If know-your-floor surfaces a weak backup, the highest-value work may be improving the backup before you ever sit down.
- The defaults are deliberately generic. The first time an operation feels slightly wrong for your kind of deal, that is the signal to edit its prompts here.

## Inspired by

These operations operationalize well-established thinking tools into repeatable worksheets. The ideas are not original to this project; the contribution is turning them into instruments you can run in seconds. Credit where it is due:

- **know-your-floor** and **map-the-zone** draw on the best-alternative-to-a-negotiated-agreement and zone-of-possible-agreement concepts from Roger Fisher and William Ury's "Getting to Yes" and the Harvard Negotiation Project, paired with cost-benefit analysis, a standard method from economics.
- **plan-your-moves** draws on anchoring, studied by Amos Tversky and Daniel Kahneman, and loss aversion, central to the prospect theory of Daniel Kahneman and Amos Tversky.

For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root. Listing a source here does not imply its author endorses this project.
