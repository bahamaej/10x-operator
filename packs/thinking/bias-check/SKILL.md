---
name: bias-check
description: "This skill should be used when you want to pressure-test your own thinking before you commit to a decision, belief, plan, or conclusion. Catches the common cognitive traps: confirmation bias (only seeing supporting evidence), sunk cost (continuing because of what you already spent), the availability trap (overweighting a vivid recent example), anchoring (an early number stuck in your head), and the halo effect (one strong trait coloring a whole judgment). Also flags fast intuitive snap calls that deserve slow scrutiny, and tests whether your mental model matches reality and whether you are learning from failures or explaining them away. Three operations (run-the-checklist, slow-it-down, check-the-map), each producing a structured, editable output you can act on. In the THINK pillar."
user-invocable: true
argument-hint: "[run-the-checklist|slow-it-down|check-the-map] [the decision or belief]"
---

# Bias Check

Three thinking operations for the operator who has to trust their own judgment but knows judgment runs on autopilot. Each one turns a quiet "I think I'm right" into a structured pass over the traps that make smart people confidently wrong, with an output you can act on and revise as you learn.

The three operations answer three different questions:

| Operation | The question it answers | Use when |
|---|---|---|
| **run-the-checklist** | "Which traps is my thinking falling into?" | You have a decision or belief and want to walk it through the common biases before committing. |
| **slow-it-down** | "Is this a snap call that deserves slow scrutiny?" | Something feels obvious and fast, and the stakes are high enough that fast might be wrong. |
| **check-the-map** | "Does my model match reality, and am I learning from failure?" | Your plan rests on a mental model, or something went wrong and you want the lesson, not an excuse. |

This is the partner skill to the `business-advisor` agent. The agent spars with you live and in conversation, pushing back in real time; this skill is a checklist you run on your OWN thinking before you commit. Reach for the agent when you want an argument; reach for this skill when you want a quiet self-audit you can run in seconds.

**Customize freely.** Each operation ships with default prompts and correctives. They are starting points, not law. The `[CUSTOMIZE]` markers below show where to tune the instrument to the traps you personally fall into most. The output is yours to edit.

---

## How to invoke

Parse the operation and topic from `$ARGUMENTS`. The first word selects the operation; the rest is the decision, belief, or plan to test.

- `run-the-checklist should I keep investing in the course that is not selling`
- `slow-it-down hiring this candidate, they remind me of my best past hire`
- `check-the-map the launch flopped and I think I know why`

If no operation is named, ask which of the three fits, using the question-it-answers column above. If the topic is missing, ask one or two questions to get it, then proceed. Do not over-interview; these are fast instruments for catching your own blind spots, not a full investigation.

---

## Operation 1: run-the-checklist

**Goal:** walk a decision or belief through the common cognitive traps, one at a time, so the ones you are caught in get named before you commit.

This operationalizes five well-documented biases into a single pass: confirmation bias, the sunk-cost fallacy, the availability heuristic, anchoring, and the halo effect. For each, you answer one honest prompt and apply one corrective.

### Method

1. **State the call.** Get the decision or belief in one sentence, plus the lean: which way are you currently inclined? Naming the lean is what makes the rest of the checklist bite.
2. **Walk each trap.** For each row, ask the prompt out loud and answer honestly. A "maybe" counts as a yes; the point is to surface, not to acquit.
   - **Confirmation bias** (only seeing evidence that fits): "What evidence have I gone looking for, and what have I avoided looking for?" Corrective: name the single strongest fact that would prove you wrong, and go check whether it is true.
   - **Sunk cost** (continuing because of past spend): "If I were starting fresh today, knowing what I now know, would I still choose this?" Corrective: decide on the future payoff only; the money, time, and effort already spent are gone either way.
   - **Availability** (overweighting a vivid recent case): "Is one memorable story doing the work that a base rate should do?" Corrective: ask how often this actually happens across many cases, not how easily one case comes to mind.
   - **Anchoring** (an early number stuck in your head): "Is the first figure I heard quietly setting my range?" Corrective: estimate the number from scratch, ignoring the anchor, then compare.
   - **Halo effect** (one strong trait coloring the whole): "Is one impressive quality making me assume the rest is good too?" Corrective: score the thing on each dimension separately, so one bright spot cannot carry the dim ones.
   - `[CUSTOMIZE]` **Your own recurring trap:** the bias you know you fall into. Add its prompt and corrective.
3. **Mark the live ones.** Flag which traps you are actually caught in (a clear yes), versus checked-and-clear. Be honest; a checklist that clears every row is a checklist you did not run.
4. **Apply the correctives.** For each live trap, do the corrective or note why you are accepting the risk.
5. **Restate the call.** After the correctives, does the lean hold, flip, or need one more fact first? Say which.

### Structured output

```markdown
# Bias Checklist: [the decision or belief]

**Current lean:** [which way you are inclined, before the check]
**Date:** YYYY-MM-DD

| Trap | Prompt answer | Caught? | Corrective applied |
|---|---|---|---|
| Confirmation bias | [what you sought / avoided] | [yes / clear] | [the disproving fact you checked] |
| Sunk cost | [start-fresh answer] | [yes / clear] | [the future-only decision] |
| Availability | [the vivid case vs base rate] | [yes / clear] | [the base rate, or "guess: ..."] |
| Anchoring | [the early number] | [yes / clear] | [the from-scratch estimate] |
| Halo effect | [the one trait] | [yes / clear] | [the per-dimension scores] |

## The trap most likely to be biting
[Name it, and what the corrective changed.]

## Restated call
[Lean holds / lean flips / need this one fact first]: [one line why].
```

Offer to save the result to `knowledge/decisions/YYYY-MM-DD_<slug>.md` if the call is a real commitment.

---

## Operation 2: slow-it-down

**Goal:** detect when a fast, intuitive snap judgment deserves slow, deliberate scrutiny, and force the slow pass when it does.

This operationalizes the two-system account of judgment: a fast, automatic mode that is right most of the time but predictably wrong in certain conditions, and a slow, effortful mode that catches what the fast one misses. The instrument is to spot the conditions where fast fails, then deliberately switch modes.

### Method

1. **Catch the snap call.** Get the judgment and how it arrived: did it feel instant and obvious, or did you reason it out? An instant "obviously yes" is the signal this operation exists for.
2. **Check the danger conditions.** Fast judgment is least trustworthy when these hold. Tick each that applies:
   - **High stakes or hard to reverse:** getting it wrong is expensive or permanent.
   - **It feels emotionally loaded:** excitement, fear, irritation, or wanting it to be true.
   - **The situation is unfamiliar or rare:** your gut has little real practice to draw on here.
   - **A pattern-match is doing the deciding:** "this is just like that other time" (which may be the availability or halo trap in disguise).
   - **You are tired, rushed, or under pressure:** the slow mode is the first thing fatigue switches off.
3. **Decide the mode.** Zero or one tick on low stakes: trust the fast call and move; over-thinking is its own cost. Two or more ticks, or any high-stakes tick: run the slow pass below.
4. **Run the slow pass** (only if triggered): state the actual reasons for the call in full sentences, not a feeling; name what you would need to see to change your mind; and consider the opposite seriously for one minute before returning to your view.
5. **Recommend.** Trust the snap call, or override it with the slow-pass conclusion. Say which, and why.

### Structured output

```markdown
# Slow It Down: [the judgment]

**How it arrived:** [instant / reasoned]
**Date:** YYYY-MM-DD

## Danger conditions
- [ ] High stakes / hard to reverse
- [ ] Emotionally loaded
- [ ] Unfamiliar or rare situation
- [ ] Deciding by pattern-match
- [ ] Tired / rushed / pressured

**Ticks:** [count]; [trust fast / run slow pass]

## Slow pass (if triggered)
- **The real reasons, spelled out:** [full sentences, not a feeling]
- **What would change my mind:** [the fact or signal]
- **The opposite, taken seriously:** [the strongest version of the other view]

## Recommendation
[Trust the snap call / Override with: ...]: [one line why].
```

---

## Operation 3: check-the-map

**Goal:** test whether your mental model actually matches the territory it claims to describe, and whether you are learning from failures rather than explaining them away.

This operationalizes two ideas: the map is not the territory (your model of a situation is a simplification that can quietly drift from reality), and black-box thinking (treating a failure as a chance to open it up and examine it, rather than hiding it or rationalizing it). Use it when a plan rests on a model, or when something broke and you want the real lesson.

### Method

1. **Draw the map.** State the model you are running on in plain terms: "I believe the situation works like this..." (who the customer is, why they buy, what causes what). A model you cannot state is a model you cannot test.
2. **Find where map and territory disagree.** For each key claim in the model, ask: what real evidence do I have that this is actually true, versus assumed? Mark each claim as observed (you have seen it), inferred (reasonable but unchecked), or assumed (taken on faith). The assumed ones are where the map is most likely wrong.
3. **Test the riskiest assumption cheaply.** Pick the assumed claim that the whole plan most depends on, and name one cheap way to check it against reality before betting on it.
4. **If a failure prompted this, open the box.** Run the black-box pass instead of an excuse:
   - **What actually happened**, in plain sequence, before any interpretation.
   - **The story I am tempted to tell** ("it was bad luck / the market / one bad actor"). Write it down so you can hold it at arm's length.
   - **The harder explanation** that puts the cause inside your own model or choices. This is the one worth most.
   - **The map correction:** what does this failure say is wrong in your model, and what changes because of it?
5. **Recommend.** State the one assumption to test or the one model change to make. A map check that ends in "interesting" and no change failed.

### Structured output

```markdown
# Check the Map: [the model or the failure]

**Date:** YYYY-MM-DD

## The map (model in plain terms)
[How I currently believe this works.]

## Map vs territory
| Claim in the model | Observed / inferred / assumed | Evidence (or "none yet") |
|---|---|---|
| [claim] | [status] | [what backs it] |

**Riskiest assumption:** [the one the plan most depends on]
**Cheap test:** [one concrete way to check it against reality]

## Black-box pass (if a failure prompted this)
- **What happened:** [plain sequence]
- **The easy story:** [the comfortable excuse, named so it can be set aside]
- **The harder explanation:** [cause inside my own model or choices]
- **Map correction:** [what changes in the model]

## Recommendation
[The one assumption to test / the one model change to make]: [one line why].
```

Offer to save to `knowledge/lessons/` if a failure produced a lesson worth keeping.

---

## Quality bar (all operations)

Before showing the output, check:

- [ ] The output ends in an action or a recommendation, not just a list of biases named.
- [ ] Where a base rate, number, or likelihood is a guess, it is marked as a guess.
- [ ] At least one trap or assumption is marked as live; a check that clears everything was not run honestly.
- [ ] The corrective or test is concrete and doable, not "be more objective."
- [ ] No AI clichés in the prose (delve, tapestry, realm, unleash, seamless, robust).

## Notes

- These are fast self-audits. If an operation is taking more than a handful of questions to set up, simplify it rather than deepen it.
- The instrument works on your own thinking. For a live opponent who argues back, the `business-advisor` agent is the better tool; this skill is the checklist you run alone before you commit.
- The hardest part is honesty, not method. The point of writing the lean and the easy story down is to make self-deception harder, not impossible. Treat a row that always clears as a sign to sharpen its prompt.
- The defaults are deliberately generic. The first time a prompt feels slightly wrong for how you think, that is the signal to edit it or add your own recurring trap here.

## Inspired by

These operations operationalize well-established thinking tools into repeatable worksheets. The ideas are not original to this project; the contribution is turning them into instruments you can run in seconds. Credit where it is due:

- **run-the-checklist** draws on confirmation bias, the availability heuristic, and anchoring (documented in the judgment-under-uncertainty work of Amos Tversky and Daniel Kahneman), the sunk-cost fallacy (a well-established finding in behavioral economics), and the halo effect (first described by the psychologist Edward Thorndike).
- **slow-it-down** draws on the two-system, fast-and-slow account of judgment associated with Daniel Kahneman's "Thinking, Fast and Slow."
- **check-the-map** draws on "the map is not the territory" (Alfred Korzybski) and black-box thinking (Matthew Syed): examine a failure rather than hide it or explain it away.

For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root. Listing a source here does not imply its author endorses this project.
