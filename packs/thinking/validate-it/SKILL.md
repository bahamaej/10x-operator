---
name: validate-it
description: Tests the riskiest assumption behind an idea before you build it or spend real money. Four operations (find-the-risk, design-the-test, run-it, read-the-result) for finding the load-bearing assumption, turning it into a hypothesis and the cheapest experiment, running it (including an A/B or split test), and reading the result honestly to decide whether to keep going, change direction or stop. Use for "is this idea worth building", "design a cheap test", "set up an A/B test" or "what does this result mean".
argument-hint: "[find-the-risk|design-the-test|run-it|read-the-result] [the idea or assumption]"
license: MIT
metadata:
  pack: thinking
---

# Validate It

Ask for it in plain words ("help me test this idea cheaply") or run it as `/validate-it` in Claude Code.

Four operations for the operator who is about to build something or spend money and wants to know, cheaply, whether the idea holds up. Each one turns "I think this will work" into a test you can run and a result you can read, so the call rests on evidence instead of hope.

The four operations answer four different questions:

| Operation | The question it answers | Use when |
|---|---|---|
| **find-the-risk** | "Which assumption, if wrong, sinks this?" | You have an idea and need to know what to test first. |
| **design-the-test** | "What is the cheapest way to learn the truth?" | You know the risky assumption and need an experiment. |
| **run-it** | "What happened when I tried it?" | You are ready to put the test in front of reality. |
| **read-the-result** | "Keep going, change course, or stop?" | The test produced a signal and you owe yourself an honest read. |

This is the partner skill to the `decision-toolkit` skill. That skill helps you choose between options you already understand; this one helps you find out whether an idea is true at all before you bet on it. Reach for this skill when the honest answer is "I do not actually know yet, and building it the long way to find out would be expensive."

**Customize freely.** Every operation ships with default prompts and thresholds. They are starting points, not law. The `[CUSTOMIZE]` markers below show where to tune the instrument to your situation. The output is yours to edit.

---

## How to invoke

Parse the operation and topic from `$ARGUMENTS` (if your tool does not fill it in, use what the person asked for). The first word selects the operation; the rest is the idea or assumption.

- `find-the-risk a paid newsletter for indie founders`
- `design-the-test people will pay 20 dollars a month for the newsletter`
- `run-it landing page test with two headline variants`
- `read-the-result 4 percent signup, target was 10 percent`

If no operation is named, ask which of the four fits, using the question-it-answers column above. If the topic is missing, ask one or two questions to get it, then proceed. These are fast instruments; do not turn the setup into a full interview.

The natural path is to run them in order: find-the-risk, then design-the-test, then run-it, then read-the-result. You can also enter at any point if you already know the earlier answers.

---

## Operation 1: find-the-risk

**Goal:** name the single assumption that, if it turns out false, makes the whole idea collapse, so you test that one first instead of the easy ones.

Operationalizes the riskiest-assumption-test framing: every idea rests on a stack of beliefs, and the smart move is to attack the one that is both most load-bearing and least proven, not the one that is most comfortable to check.

### Method

1. **State the idea in one plain sentence.** "I want to [do X] so that [Y happens]." If you cannot say it plainly, that fuzziness is itself a risk; sharpen it first.
2. **List the assumptions it rests on.** Force out every belief that has to be true for the idea to work. Push past the obvious ones. Cover at least:
   - **Demand:** that people actually want this.
   - **Willingness to pay or act:** that they will pay, sign up, or change behavior, not just say they like it.
   - **Reach:** that you can get in front of those people affordably.
   - **Delivery:** that you can actually build or provide it at a workable cost.
   - `[CUSTOMIZE]` any assumption specific to your idea (a channel, a partner, a piece of tech).
3. **Rate each assumption on two axes**, low/medium/high each:
   - **Load-bearing:** if this is false, how much of the idea falls down?
   - **Unproven:** how little real evidence do you have that it is true right now?
4. **Find the corner.** The riskiest assumption is the one rated high on both: it carries a lot of weight and you have little proof. That is what you test first.
5. **Name it as a single testable claim.** Rewrite the winner as a flat statement you could be proven wrong about, e.g. "Indie founders will pay 20 dollars a month for this." Vague claims cannot be tested.

### Structured output

```markdown
# Riskiest Assumption: [the idea]

**The idea in one line:** [I want to X so that Y.]
**Date:** YYYY-MM-DD

## Assumptions, ranked

| Assumption | Load-bearing | Unproven | Test first? |
|---|---|---|---|
| [assumption] | L/M/H | L/M/H | [yes / no] |

## The riskiest assumption
**[The single claim, stated flat enough to be proven wrong.]**

**Why this one:** [it is high load-bearing and high unproven; here is what falls down if it is false].

## What I am NOT testing yet
[The assumptions that can wait, named so you do not get distracted testing the easy ones.]
```

---

## Operation 2: design-the-test

**Goal:** turn the riskiest assumption into the cheapest, fastest experiment that still produces a real signal.

Operationalizes the scientific method as a hypothesis you can be wrong about, plus the minimum-viable-product and prototype idea: build the smallest thing that forces a genuine yes-or-no from reality, not the polished thing.

### Method

1. **Write the hypothesis.** Phrase it so a result can contradict it: "If I [do this], then [these people] will [do that], because [reason]." A hypothesis you cannot fail is not a test.
2. **Pick the success signal in advance.** Decide the number, behavior, or outcome that counts as a pass before you run anything. Pre-committing stops you from moving the goalposts after you see the result. State both:
   - **Pass:** what result would make you believe the assumption.
   - **Fail:** what result would make you stop or rethink.
3. **Choose the cheapest instrument that produces that signal.** Match the test to the assumption, smallest first:
   - **Landing page / signup or waitlist:** tests demand and intent to act.
   - **Pre-sale or paid pre-order:** tests willingness to pay (the strongest demand signal, because money changes hands).
   - **Prototype or mockup:** a clickable or fake version that tests whether people understand and want it, with no real build behind it.
   - **Concierge or manual version:** you deliver the thing by hand for a few people before automating anything.
   - **`[CUSTOMIZE]` your own instrument** for the assumption at hand.
4. **Strip it to the minimum.** Ask what you can fake, skip, or do by hand and still get a trustworthy answer. The build is only as big as the question requires; resist adding anything the test does not need.
5. **Set the cost and time box.** State what this test will cost in money and time, and the date you will call it. A test with no end date becomes a project.

### Structured output

```markdown
# Test Design: [the assumption]

**Hypothesis:** If [I do this], then [these people] will [do that], because [reason].
**Date:** YYYY-MM-DD

## Success signal (set before running)
- **Pass:** [the result that confirms the assumption]
- **Fail:** [the result that kills or reshapes it]

## The test
**Instrument:** [landing page / pre-sale / prototype / concierge / custom]
**What I am building (the minimum):** [the smallest version, with what is faked or done by hand]
**What I am deliberately NOT building yet:** [everything the test does not need]

## Box
- **Cost:** [money + time]
- **Call it by:** YYYY-MM-DD
```

---

## Operation 3: run-it

**Goal:** put the test in front of reality, capture what actually happened, and, when you are comparing two options, split traffic so the comparison is fair.

Operationalizes the build-measure-learn loop and split (A/B) testing: build the minimum, measure against the signal you pre-committed to, and learn one clear thing per loop.

### Method

1. **Confirm the signal is locked.** Before launching, restate the pass and fail thresholds from the test design. If they are not set yet, set them now; measuring without a target produces a story, not a result.
2. **Decide single-test or split-test.**
   - **Single test:** one version against the pass/fail threshold. Use when you are testing whether a thing works at all.
   - **Split / A/B test:** two versions (A and B) shown to comparable groups at the same time, differing in one thing, judged on one metric. Use when you are choosing between two specific options. Change only one variable, or you will not know what caused the difference.
3. **Build the minimum and launch.** Ship the smallest version. Note the launch date and the audience it went to.
4. **Measure against the signal, not your feelings.** Record the actual numbers or behaviors. For a split test, record both A and B on the same metric. Watch the sample size: a result from a handful of people is a hint, not proof; mark it as a hint if so.
5. **Capture the one clear learning.** Each loop should leave you knowing one thing you did not know before. Write it as a plain sentence.

### Structured output

```markdown
# Run Log: [the test]

**Launched:** YYYY-MM-DD  ·  **Audience:** [who saw it]  ·  **Sample size:** [N]
**Locked signal:** pass = [threshold] · fail = [threshold]

## Type
[Single test] or [Split / A/B test, one variable changed: ___]

## Result

| Variant | Metric | Result |
|---|---|---|
| A (or "the test") | [metric] | [number / behavior] |
| B (split tests only) | [metric] | [number / behavior] |

**Sample-size honesty:** [enough to trust / a hint only, too few to conclude]

## The one thing I learned this loop
[One plain sentence.]
```

---

## Operation 4: read-the-result

**Goal:** interpret the signal honestly against the threshold you set, and decide to keep going, change direction, or stop.

Closes the loop: a result is only useful if it changes what you do next, so every test ends in a call to keep going, change direction, or stop.

### Method

1. **Lay the result against the pre-set threshold.** Compare what happened to the pass/fail you committed to before running. Resist re-reading a fail as a pass; the value of the test is gone the moment you negotiate with the number.
2. **Check the result is real, not noise.** Ask: was the sample big enough? Could something other than the thing you tested explain it (timing, audience, a fluke)? If the result is thin, the honest call may be "test again, bigger," not a verdict.
3. **Read what the signal is actually telling you.** A fail is not just "no"; it usually points somewhere. Was it the wrong audience, the wrong price, the wrong message, or genuinely the wrong idea? Name the most likely reason.
4. **Make the call.** Pick one and say why:
   - **Keep going:** the signal passed or is trending toward pass; keep building on this path.
   - **Change direction:** the core idea has life but this version missed; change one major thing (audience, price, format) and test again.
   - **Stop:** the riskiest assumption failed and there is no cheap reshape that saves it. Stopping here is a win, not a loss; you spent little to avoid spending a lot.
5. **Name the next test or the next move.** Keeping going and changing direction both lead to a new riskiest assumption; loop back to find-the-risk. Stopping leads to freed-up time and money; say where they go.

### Structured output

```markdown
# Result Read: [the test]

**Date:** YYYY-MM-DD

## Result vs the line I drew
- **Pre-set pass/fail:** [the thresholds]
- **What actually happened:** [the result]
- **Verdict on the number:** [passed / failed / too thin to call]

## Is it real?
[Big enough sample? Any other explanation? If thin, say so.]

## What the signal is telling me
[The most likely reason behind the result, not just the raw outcome.]

## The call
**[Keep going / Change direction / Stop]:** [one line on why].

## Next move
[Keep going or change direction: the next riskiest assumption to test. Stop: where the freed time and money go.]
```

Offer to save a real keep-going, change-direction or stop call to `knowledge/decisions/YYYY-MM-DD_<slug>.md` so the result is on record and you do not re-litigate it.

---

## Quality bar (all operations)

Before showing the output, check:

- [ ] The output ends in an action or a recommendation, not just analysis.
- [ ] The success signal was set BEFORE the result was known, and the result is read against that line, not a renegotiated one.
- [ ] Where a number or read is a guess or a thin sample, it is marked as a guess or a hint.
- [ ] The test is the cheapest thing that still answers the question; nothing was built that the question did not need.
- [ ] A split test changed only one variable.
- [ ] No AI clichés in the prose (delve, tapestry, realm, unleash, seamless, robust).

## Notes

- These are fast instruments. If designing a test is taking longer than running a small version would, the test is too big; shrink it.
- The strongest demand signal is money or a real commitment, not praise. "I love this" is cheap; a pre-order is not. Weight the test toward action over opinion.
- A failed test that cost you a weekend and saved you a six-month build is the best outcome this skill produces. Treat a clean stop as a success.
- The defaults are deliberately generic. The first time an instrument or threshold feels wrong for your situation, that is the signal to edit it here.

## Inspired by

These operations operationalize well-established thinking tools into repeatable worksheets. The ideas are not original to this project; the contribution is turning them into instruments you can run in seconds. Credit where it is due:

- **find-the-risk** draws on the riskiest-assumption-test framing associated with David Bland and the lean experimentation community: test the most load-bearing, least proven belief first.
- **design-the-test** draws on the scientific method (a long-standing practice of forming a falsifiable hypothesis) and the minimum-viable-product and prototype idea (the MVP term is associated with Frank Robinson and was popularized by Eric Ries and Steve Blank): build the smallest thing that produces a real signal.
- **run-it** draws on the build-measure-learn loop from Eric Ries's the Lean Startup, with customer-development thinking from Steve Blank, and on A/B (split) testing as a standard experimentation practice.
- **read-the-result** draws on the build-measure-learn decision point in the Lean Startup tradition (Eric Ries): each loop ends in a persevere, pivot, or kill call (the source's own terms; the steps above use plain labels for the same three calls).

For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root. Listing a source here does not imply its author endorses this project.
