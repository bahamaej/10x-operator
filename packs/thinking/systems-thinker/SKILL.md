---
name: systems-thinker
description: Fixes the system behind a problem that keeps coming back, instead of firefighting each instance. Four operations (map-the-system, find-leverage, trace-consequences, check-the-metric) for seeing a recurring problem as the output of a system, finding the small change that shifts the whole thing, thinking past the first effect to second- and third-order consequences, and stress-testing a metric before you optimize it. Each produces a structured, editable output. Use for "this keeps happening", "where is the leverage", "and then what happens" or "will this target get gamed".
argument-hint: "[map-the-system|find-leverage|trace-consequences|check-the-metric] [topic]"
license: MIT
metadata:
  pack: thinking
---

# Systems Thinker

Ask for it in plain words ("why does this keep happening") or run it as `/systems-thinker` in Claude Code.

Four thinking operations for the operator who is tired of solving the same problem twice. Each one operationalizes a different move from systems thinking, turning "this keeps happening and I keep patching it" into a structured output that targets the cause instead of the symptom.

This skill performs the thesis of the whole product: build a system that compounds, rather than chasing one fire after another. Where the rest of the workspace helps you do today's work, this skill helps you redesign so a class of work stops being yours to do.

The four operations answer four different questions:

| Operation | The question it answers | Use when |
|---|---|---|
| **map-the-system** | "What keeps producing this?" | A problem recurs no matter how many times you fix the instance. |
| **find-leverage** | "Where is the small change that moves everything?" | You see the system but do not know where to push. |
| **trace-consequences** | "And then what happens?" | You are about to act and want the downstream effects before they surprise you. |
| **check-the-metric** | "Will this number get gamed?" | You are about to set a target and want to catch the distortion first. |

This is the partner skill to the `problem-solver` skill. That one chases the root cause of a single broken thing; this one asks why the breakage keeps regenerating and what structure to change so it stops. Reach for `problem-solver` when one thing broke; reach for this when the same thing keeps breaking.

**Customize freely.** Every operation ships with default prompts and lenses. They are starting points, not law. The `[CUSTOMIZE]` markers below show where to tune the instrument to how your business actually works. The output is yours to edit.

---

## How to invoke

Parse the operation and topic from `$ARGUMENTS` (if your tool does not fill it in, use what the person asked for). The first word selects the operation; the rest is the topic.

- `map-the-system support tickets keep spiking every Monday`
- `find-leverage` (then describe the system when asked)
- `trace-consequences we are about to cut prices to win the deal`
- `check-the-metric paying the sales team on calls booked`

If no operation is named, ask which of the four fits, using the question-it-answers column above. If the topic is missing, ask one or two questions to get it, then proceed. Do not over-interview; these are fast instruments, not a full audit.

---

## Operation 1: map-the-system

**Goal:** see the recurring problem as the predictable output of a system, not a string of bad luck, so you can change the structure instead of patching each instance.

Operationalizes systems-over-goals thinking and the stock-flow-feedback model: a result that keeps coming back is being manufactured by a loop, and the loop, not the latest instance, is the real target.

### Method

1. **State the recurring result.** Name the thing that keeps happening, in plain terms, with how often. If it has only happened once, this is the wrong instrument; use `problem-solver` instead and say so.
2. **Find the stocks.** Stocks are the things that accumulate or drain: a backlog, a cash balance, a reputation, a list of unhappy customers, team energy. Name the one or two stocks this problem revolves around.
3. **Find the flows.** What raises each stock and what lowers it? A backlog rises with incoming requests and falls with completed ones. Naming both sides shows whether the problem is too much inflow or too little outflow.
4. **Find the feedback loops.** Trace at least one loop and label its type:
   - **Reinforcing** (a result feeds more of itself: more backlog leads to slower replies leads to more chase-up messages leads to more backlog).
   - **Balancing** (something pushes back toward a set point: more backlog leads to overtime leads to less backlog, until people burn out).
5. **Name the delay.** Where is the lag between a cause and its visible effect? Delays are why problems feel random; the cause fired weeks before the symptom showed.
6. **State the structure in one sentence.** "This keeps happening because [loop] runs faster than [counter-loop], with a [delay] that hides it." If you cannot write that sentence yet, the map is not done.
7. **Point at the change.** Name where in the structure a change would actually alter the output, and hand off to `find-leverage` if the answer is not obvious yet.

### Structured output

```markdown
# System Map: [the recurring result]

**How often it recurs:** [frequency]
**Date:** YYYY-MM-DD

## Stocks (what accumulates or drains)
- [stock]: [currently rising / falling / stuck]

## Flows (what moves each stock)
| Stock | Inflow (raises it) | Outflow (lowers it) |
|---|---|---|
| [stock] | [what adds] | [what removes] |

## Feedback loops
- **[Reinforcing / Balancing]:** [trace the loop in one line]

## The delay that hides the cause
[where the lag sits, and how long]

## The structure in one sentence
[This keeps happening because ...]

## Where to push next
[the part of the structure to change; mark as a guess if untested]
```

Offer to save the map to `knowledge/decisions/YYYY-MM-DD_<slug>.md` so the next recurrence starts from the map, not from scratch.

---

## Operation 2: find-leverage

**Goal:** locate the smallest change that shifts the whole system, so your effort lands where it multiplies instead of where it is merely visible.

Operationalizes the idea of leverage points (some places in a system return far more than the effort put in) together with compounding (a small, consistent input that grows on itself over time).

### Method

1. **Start from the structure.** Use a system map (from `map-the-system`) or a quick description of the loops at play. Leverage only makes sense against a structure; if there is none, run `map-the-system` first.
2. **List the changes you could make.** Every plausible intervention, from the obvious (work harder, add people) to the structural (change the rule, change the incentive, change what gets measured).
3. **Rate each on reach and cost.** Reach is how much of the system it shifts (low/medium/high). Cost is what it takes to do (low/medium/high). The prize is high reach at low cost.
4. **Prefer the deeper points.** Shallow changes adjust numbers (do more, spend more) and fade. Deeper changes alter the rules, the incentives, the information people see, or the goal of the loop itself, and they hold. Default ranking, deepest last:
   - `[CUSTOMIZE]` Push harder on what you already do (shallow, fades).
   - `[CUSTOMIZE]` Change a flow rate (hire, automate a step).
   - `[CUSTOMIZE]` Change a rule or who decides.
   - `[CUSTOMIZE]` Change the incentive or what gets measured.
   - `[CUSTOMIZE]` Change the goal the loop is serving.
5. **Find the compounding input.** Separately, name one small input that, applied consistently, grows on itself: a habit, an asset that accrues, a reusable thing built once and reused forever. These pay back slowly then steeply; protect a slot for them.
6. **Pick one lever and one compounder.** One structural change to make now, one compounding input to start and keep. End in an action, not a menu.

### Structured output

```markdown
# Leverage: [the system]

**Date:** YYYY-MM-DD

## Candidate changes
| Change | Reach | Cost | Depth (number / flow / rule / incentive / goal) |
|---|---|---|---|
| [change] | L/M/H | L/M/H | [depth] |

## The lever to pull
**[the change]**, because [high reach for the cost]. Strongest objection: [what could go wrong].

## The compounding input to start
**[the small consistent input]**: pays back slowly, then steeply, because [it accrues / it is reused].

## First action
**[the single thing to do this week.]**
```

---

## Operation 3: trace-consequences

**Goal:** think past the immediate effect of a choice to its second- and third-order effects, so the downstream surprise arrives in this worksheet instead of in your business.

Operationalizes second-order thinking: the first effect is rarely the whole story, and the move that looks good at the first step often turns bad two steps out.

### Method

1. **State the action and its intended first effect.** What you are about to do, and the immediate result you want. This is the first order, the one everyone already sees.
2. **Ask "and then what?"** For the first effect, ask what it causes next. That is the second order. For each second-order effect, ask again: third order. Push to three levels; the trap usually lives there.
3. **Branch on the reactions of others.** People and markets respond. For each downstream step, ask: how do customers, competitors, the team, and you-later react once this is in place? Their reactions are second-order effects too.
4. **Mark each effect good, bad, or mixed**, and roughly how likely. The pattern to catch is a good first order hiding a bad second or third order (the discount that wins the deal and trains every customer to wait for discounts).
5. **Spot the reversibility cliff.** Note any downstream effect that would be expensive or impossible to undo once it lands. Those deserve weight out of proportion to their likelihood.
6. **Recommend with the chain visible.** Proceed, proceed with a guardrail against the worst downstream effect, or rethink. State which, and name the one downstream effect that most changed the call.

### Structured output

```markdown
# Consequence Trace: [the action]

**Intended first effect:** [what you want immediately]
**Date:** YYYY-MM-DD

## The chain
| Order | Effect | Good / Bad / Mixed | Likelihood |
|---|---|---|---|
| 1st | [immediate result] | [G/B/M] | [L/M/H] |
| 2nd | [and then what] | [G/B/M] | [L/M/H] |
| 3rd | [and then what] | [G/B/M] | [L/M/H] |

## How others react
- [Customers / competitors / team / future-you]: [their response, and which order it sits at]

## Reversibility cliff
[any downstream effect that is hard to undo once it lands, or "none spotted"]

## Recommendation
[Proceed / Proceed with a guardrail / Rethink]: driven by [the downstream effect that mattered most].
```

Offer to save to `knowledge/decisions/` if the action is a real commitment worth a record.

---

## Operation 4: check-the-metric

**Goal:** stress-test a metric before you make it a target, so you catch how it will get gamed while changing it is still cheap.

Operationalizes the warning that a measure stops being a good measure once it becomes a target: people optimize the number, the number drifts away from the thing it was a proxy for, and the proxy quietly replaces the goal.

### Method

1. **Name the metric and the real goal behind it.** The number you want to optimize, and the actual outcome it is standing in for. The gap between them is where the trouble starts (calls booked is a proxy for revenue, not revenue itself).
2. **Imagine the person being measured.** Assume they are smart and want to hit the number with the least effort. Ask: what is the laziest, most literal way to move this metric without delivering the real goal? List every way you can think of.
3. **Spot the proxy gap.** For each gaming move, name what the metric rewards that the goal does not want. If the metric can rise while the goal falls, the proxy is weak and the target will bend behavior the wrong way.
4. **Check what it crowds out.** What real work would people stop doing because it does not move this number? Anything important and unmeasured is at risk the moment this becomes the target.
5. **Strengthen or pair it.** For each weakness, pick one fix:
   - **Pair it** with a counter-metric that rises only if the goal is genuinely met (book calls, but also track calls that became revenue).
   - **Tighten the definition** so the easy gaming move no longer counts.
   - **Measure the outcome instead of the activity**, if you can.
   - **Keep it as a signal, not a target**, watched but not paid on.
6. **Verdict.** Safe to optimize as-is, safe once paired or tightened, or do not turn this into a target. Say which, and name the gaming move that worried you most.

### Structured output

```markdown
# Metric Check: [the metric]

**Real goal it stands for:** [the actual outcome]
**Date:** YYYY-MM-DD

## How a smart person would game it
| Gaming move | What it rewards that the goal does not want |
|---|---|
| [the lazy literal way to move the number] | [the proxy gap] |

## What this target would crowd out
- [important unmeasured work that would get dropped]

## Fix
**[Pair with counter-metric / Tighten definition / Measure the outcome / Keep as signal only]:** [made concrete].

## Verdict
[Safe as-is / Safe once paired or tightened / Do not make this a target]: because [the gaming move that worried you most].
```

---

## Quality bar (all operations)

Before showing the output, check:

- [ ] The output ends in an action or a recommendation, not just analysis.
- [ ] Where a cause, effect, or rating is a guess, it is marked as a guess.
- [ ] The operation targets the structure that produces the problem, not just the latest instance.
- [ ] Default prompts, lenses, and depth rankings were treated as editable, not as the right answer.
- [ ] No AI clichés in the prose (delve, tapestry, realm, unleash, seamless, robust).

## Notes

- These are fast instruments. If an operation is taking more than a handful of questions to set up, simplify it rather than deepen it.
- `map-the-system` and `find-leverage` chain naturally: map first, then find the lever on the map. `check-the-metric` is worth running on any metric before it goes into a comp plan, a dashboard, or a team goal.
- The defaults are deliberately generic. The first time an operation feels slightly wrong for how your business works, that is the signal to edit its prompts or lenses here.

## Inspired by

These operations operationalize well-established thinking tools into repeatable worksheets. The ideas are not original to this project; the contribution is turning them into instruments you can run in seconds. Credit where it is due:

- **map-the-system** draws on systems thinking and the stocks, flows, and feedback-loop model laid out by Donella Meadows in "Thinking in Systems," with the systems-over-goals framing popularized by Scott Adams.
- **find-leverage** draws on Donella Meadows' notion of leverage points (places to intervene in a system) and on compounding as a general principle: small consistent inputs that grow on themselves over time.
- **trace-consequences** draws on second-order thinking, a long-standing idea popularized in investing and decision-making by Howard Marks and Ray Dalio: ask what happens after the first effect.
- **check-the-metric** draws on Goodhart's Law (Charles Goodhart), sharpened by Marilyn Strathern into the form that a measure stops being a good measure once it becomes a target.

For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root. Listing a source here does not imply its author endorses this project.
