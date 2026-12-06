---
name: problem-solver
description: Finds the real cause of something broken, stuck or confusing, and the next move. Four operations (diagnose, reframe, decompose, interrogate) for root-cause analysis, getting unstuck, breaking a big problem into solvable parts, and exposing hidden angles with a question battery. Each produces a structured, editable output. Use for "why did this break", "I'm stuck", "how do I attack something this big" or "what am I not seeing".
argument-hint: "[diagnose|reframe|decompose|interrogate] [the problem]"
license: MIT
metadata:
  pack: thinking
---

# Problem Solver

Ask for it in plain words ("help me find the cause of this") or run it as `/problem-solver` in Claude Code.

Four thinking operations for the operator staring at something that broke, stalled, or stopped making sense. Each one turns "I'm stuck and I'm not sure why" into a structured output that names a likely cause and a concrete next move.

This skill is the diagnostic instrument of the thinking pack. Its sibling, `decision-toolkit`, helps you choose between options you already have. This skill is for the step before that: figuring out what is actually wrong, or what the problem even is, so the choice you make later is the right one.

The four operations answer four different questions:

| Operation | The question it answers | Use when |
|---|---|---|
| **diagnose** | "What is actually causing this?" | A specific thing broke or underperformed and you want the root cause, not the symptom. |
| **reframe** | "Am I even solving the right problem?" | You are stuck, going in circles, or the obvious fixes keep failing. |
| **decompose** | "How do I attack something this big?" | The problem is too large or tangled to solve whole and needs splitting. |
| **interrogate** | "What am I not seeing?" | You want to stress-test your understanding before committing to a fix. |

**Customize freely.** Every operation ships with default categories and prompts. They are starting points, not law. The `[CUSTOMIZE]` markers below show where to tune the instrument to the kind of problems you actually face. The output is yours to edit.

---

## How to invoke

Parse the operation and the problem from `$ARGUMENTS` (if your tool does not fill it in, use what the person asked for). The first word selects the operation; the rest is the problem.

- `diagnose our trial-to-paid conversion dropped 30 percent last month`
- `reframe` (then describe what you are stuck on when asked)
- `decompose migrate the whole client onboarding flow to the new system`
- `interrogate the plan to cut our support response time in half`

If no operation is named, ask which of the four fits, using the question-it-answers column above. If the problem is missing, ask one or two questions to get it, then proceed. Do not over-interview; these are fast instruments, not a full investigation.

---

## Operation 1: diagnose

**Goal:** trace a problem from the visible symptom to a root cause you can actually act on, and prefer the simplest explanation that fits the facts.

### Method

1. **State the symptom precisely.** What broke, by how much, and since when? A vague symptom ("things feel off") produces a vague diagnosis. Pin it to something observable before going further.
2. **Chase the causal chain.** Operationalizes the "five whys" approach: take the symptom and ask why it happened, then ask why of that answer, and keep going (roughly five rounds, more or fewer as needed) until you reach a cause that is within your control to fix. Each answer should be a fact you can point to, not a guess dressed as one. Mark any link you cannot verify as a guess.
3. **Spread the candidate causes across categories.** Operationalizes the fishbone (Ishikawa) approach: instead of one chain, fan out across the buckets where causes usually hide, so you do not tunnel on the first story. Default buckets (replace with your own):
   - `[CUSTOMIZE]` People (skills, handoffs, who owned what)
   - `[CUSTOMIZE]` Process (the steps, the order, the missing check)
   - `[CUSTOMIZE]` Tools / systems (the software, the integration, the data)
   - `[CUSTOMIZE]` Inputs (what came in: leads, briefs, raw materials, upstream work)
   - `[CUSTOMIZE]` Outside forces (market, seasonality, a vendor, a platform change)
4. **Prefer the simplest explanation that fits.** Operationalizes Occam's razor: when two explanations both account for the symptom, favor the one with fewer moving parts and fewer assumptions. A single broken handoff explains more, more cheaply, than a theory needing five things to go wrong at once.
5. **Name the most likely root cause** and the one cheap test that would confirm or kill it before you spend real effort on a fix.
6. **Recommend the next move.** State the fix to try, or the test to run first if the cause is still a guess.

### Structured output

```markdown
# Diagnosis: [the symptom]

**Symptom (precise):** [what, how much, since when]
**Date:** YYYY-MM-DD

## Causal chain (why -> why -> why)
1. It happened because [cause]. (fact / guess)
2. That happened because [cause]. (fact / guess)
3. ...
-> **Root candidate from the chain:** [the controllable cause at the end]

## Causes by category
| Category | Candidate cause | Evidence | Plausible? |
|---|---|---|---|
| People | [cause] | [what points to it] | low / med / high |
| Process | ... | ... | ... |
| Tools | ... | ... | ... |
| Inputs | ... | ... | ... |
| Outside | ... | ... | ... |

## Simplest explanation that fits
[The fewest-moving-parts cause that accounts for the symptom.]

## Most likely root cause
**[The cause.]** Cheapest test to confirm: [the test].

## Next move
**[The fix to try, or the test to run first.]**
```

Offer to save the result to `knowledge/lessons/YYYY-MM-DD_<slug>.md` if it is a problem worth a record so future-you recognizes the pattern faster.

---

## Operation 2: reframe

**Goal:** when the obvious solutions keep failing, rebuild the problem from the ground up and check it from the opposite direction, so you stop solving the wrong thing.

### Method

1. **State the problem as you currently hold it.** Write the one sentence you have been operating on. Half the time the framing itself is the trap, and seeing it written down is the first crack.
2. **Strip it to first principles.** Operationalizes first-principles reasoning: peel away every assumption and inherited "that's just how it works" until you reach the parts you know are true. Ask of each piece: is this an actual constraint, or a habit I have stopped questioning? Rebuild the problem from only the pieces that survive.
3. **List the borrowed assumptions you just dropped.** Name what you had been taking for granted. These are often where the real solution was hiding, behind a rule that was never actually a rule.
4. **Invert it.** Operationalizes inversion ("invert, always invert"): instead of asking how to succeed, ask what would reliably make this fail. List the things that would guarantee the worst outcome. Then read the list as a do-not-do guide, because avoiding sure failure is often clearer than chasing uncertain success.
5. **Write the reframed problem.** State the problem again in light of the stripped-down truths and the inversion. A good reframe usually makes at least one previously stuck path either obviously wrong or newly open.
6. **Recommend the next move.** Name the one path the reframe opened, or the one assumption worth testing first.

### Structured output

```markdown
# Reframe: [short label for the problem]

**Date:** YYYY-MM-DD

## The problem as I was holding it
[The one sentence you had been operating on.]

## Stripped to first principles
**What is actually true (the constraints I can verify):**
- [truth]
- [truth]

**Borrowed assumptions I was treating as fixed (but are not):**
- [assumption]: [why it is not actually a rule]

## Inversion: what would guarantee failure
- [sure-fail action] -> avoid by [doing this instead]
- [sure-fail action] -> avoid by [doing this instead]

## The reframed problem
[The problem restated from the surviving truths. Note any path this opens or closes.]

## Next move
**[The path the reframe opened, or the assumption to test first.]**
```

---

## Operation 3: decompose

**Goal:** take a problem too big to attack whole and split it into independently solvable parts, so progress on one piece does not wait on all the others.

### Method

1. **State the whole problem and why it resists a single attack.** Too many moving parts, too many unknowns, or too long a timeline? Naming why it is unwieldy points at how to cut it.
2. **Split into parts.** Operationalizes the divide-and-conquer principle: break the whole into smaller sub-problems, each one a piece you could hand to someone (or one focused work block) and have them finish without needing the rest solved first. Aim for parts that barely overlap.
3. **Pressure-test the split.** Two checks on the breakdown:
   - **Coverage:** do the parts, solved together, actually solve the whole? Name anything that falls between them.
   - **Independence:** can each part move on its own? Where one part blocks another, note the dependency so the order is clear.
4. **Find the load-bearing part.** Which single piece, if solved, removes the most uncertainty or unblocks the most other parts? That is usually where to start, not the easiest piece.
5. **Sequence the parts.** Order them: what to do first (the load-bearing or blocking piece), what can run in parallel, what waits.
6. **Recommend the next move.** Name the first part to take on and what "done" looks like for it.

### Structured output

```markdown
# Decompose: [the whole problem]

**Why it resists a single attack:** [too many parts / too many unknowns / too long]
**Date:** YYYY-MM-DD

## The parts
| Part | What "solved" looks like | Depends on | Can start now? |
|---|---|---|---|
| [part] | [done definition] | [part, or "nothing"] | yes / no |

## Coverage check
[Do the parts together solve the whole? Name any gap between them.]

## Load-bearing part
**[The piece that, once solved, unblocks or de-risks the most.]**

## Suggested order
1. [part] (first, because [unblocks / de-risks])
2. [part] / [part] (parallel)
3. [part] (waits on the above)

## Next move
**[The first part to take on]**, done when [the done definition].
```

---

## Operation 4: interrogate

**Goal:** run a focused battery of questions at a problem (or a proposed fix) to expose the angles you have not considered, before you commit effort to it.

### Method

1. **State what is being interrogated.** A problem you do not fully understand yet, or a fix you are about to commit to. The questions differ slightly, but the discipline is the same: answer honestly, and mark what you do not know as unknown rather than papering over it.
2. **Run the question battery.** Operationalizes a published problem-questioning checklist (the kind used to attack a problem from many sides): work through these prompts and answer each in a sentence. Skip the ones that clearly do not apply; sit longer on the ones you want to skip because they feel uncomfortable, as those are usually the live ones.
   - **Restate it:** can I describe the problem in one plain sentence to someone outside the situation?
   - **Scope it:** what exactly is and is not part of this problem? What is the boundary?
   - **Question the givens:** which "facts" here are assumptions I have not checked?
   - **Find the unknown:** what is the single most important thing I do not know yet?
   - **Trace the want:** what would actually be true if this were solved? Who benefits, and how would I know?
   - **Check the connections:** what else does this touch? What breaks or improves elsewhere if I act?
   - **Try the opposite:** what if the reverse were the goal? Does that reveal anything?
   - **Borrow a parallel:** where has a problem like this been solved before, here or elsewhere?
   - `[CUSTOMIZE]` add your own recurring blind-spot question.
3. **Harvest the surprises.** Pull out the two or three answers that revealed something you had not seen: a hidden assumption, an unknown that matters, a side effect.
4. **Recommend the next move.** Name the one unknown worth resolving first, or the one assumption worth testing, before going further.

### Structured output

```markdown
# Interrogation: [the problem or fix]

**Subject:** [a problem to understand / a fix to commit to]
**Date:** YYYY-MM-DD

## Question battery
| Question | Answer (one line; "unknown" is a valid answer) |
|---|---|
| Restate in one plain sentence | [answer] |
| What is in / out of scope | [answer] |
| Which "facts" are unchecked assumptions | [answer] |
| Most important unknown | [answer] |
| What is true if this is solved (and who benefits) | [answer] |
| What else this touches | [answer] |
| What if the opposite were the goal | [answer] |
| Where a parallel was solved before | [answer] |

## Surprises worth acting on
- [the answer that revealed something new]

## Next move
**[The unknown to resolve first, or the assumption to test, before going further.]**
```

---

## Quality bar (all operations)

Before showing the output, check:

- [ ] The output ends in a next move, not just analysis.
- [ ] Every causal link or claim that is a guess is marked as a guess, not stated as fact.
- [ ] The simplest explanation that fits was considered, not just the most interesting one (diagnose).
- [ ] Categories, buckets, and question prompts were treated as editable, not as the right answer.
- [ ] No AI clichés in the prose (delve, tapestry, realm, unleash, seamless, robust).

## Notes

- These are fast instruments. If an operation is taking more than a handful of questions to set up, simplify it rather than deepen it.
- diagnose and reframe pair well: diagnose when you know roughly what broke, reframe when even the problem is unclear. If diagnose keeps hitting dead ends, the framing may be wrong, so switch to reframe.
- Once a problem is understood and you are choosing between fixes, hand off to `decision-toolkit`; that is the choosing instrument, this is the understanding one.
- The defaults are deliberately generic. The first time an operation feels slightly wrong for the problems you face, that is the signal to edit its categories or prompts here.

## Inspired by

These operations operationalize well-established thinking tools into repeatable worksheets. The ideas are not original to this project; the contribution is turning them into instruments you can run in seconds. Credit where it is due:

- **diagnose** draws on the "five whys" technique (Sakichi Toyoda, developed within the Toyota Production System), the fishbone (Ishikawa) cause-and-effect diagram (Kaoru Ishikawa), and Occam's razor (the preference for the simplest sufficient explanation, attributed to William of Ockham).
- **reframe** draws on first-principles reasoning (a long-standing mode of analysis traceable to Aristotle) and inversion in decision-making (popularized by Charlie Munger from Carl Jacobi's maxim "invert, always invert").
- **decompose** draws on divide and conquer, the general principle of breaking a problem into smaller, independently solvable parts.
- **interrogate** draws on the Phoenix Checklist, a published problem-interrogation question list used to attack a problem from many angles.

For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root. Listing a source here does not imply its author endorses this project.
