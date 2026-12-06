---
name: focus-system
description: Designs how you work so the important things actually get done. Three operations (design-deep-work, build-a-habit, kill-a-distraction) for protecting blocks of focused time, wiring a behavior to run on autopilot with a cue and a reward, and raising friction on whatever derails you. Each produces a structured, editable output. Use for "protect time for deep work", "help me build this habit", "stop me getting distracted" or "box this hard task into a time window".
argument-hint: "[design-deep-work|build-a-habit|kill-a-distraction] [topic]"
license: MIT
metadata:
  pack: thinking
---

# Focus System

Ask for it in plain words ("help me protect time for deep work") or run it as `/focus-system` in Claude Code.

Three operations for the operator who has to design their own working conditions. Each one turns a vague "I keep meaning to focus" into a concrete setup you can run, defend, and revise as you learn what actually sticks.

The three operations answer three different questions:

| Operation | The question it answers | Use when |
|---|---|---|
| **design-deep-work** | "How do I protect time for the hard, important work?" | You have cognitively demanding work that keeps losing to shallow, urgent work. |
| **build-a-habit** | "How do I get this behavior to run on its own?" | You want a recurring behavior to happen without willpower every time. |
| **kill-a-distraction** | "How do I stop the thing that keeps derailing me?" | A specific distraction repeatedly pulls you off the important work. |

This is the ongoing-design counterpart to the `focus-audit` operation in the `decision-toolkit` skill. That operation is a one-shot triage: it tells you, right now, whether your time is going where it should. This skill is for what you build afterward: the standing structures, habits, and guardrails that keep your attention pointed at the right work week after week. Run `focus-audit` to find the gap; run these operations to close it.

**Customize freely.** Every operation ships with defaults: block lengths, interval timings, friction tactics. They are starting points, not law. The `[CUSTOMIZE]` markers below show where to tune the instrument to how you actually work. The output is yours to edit.

---

## How to invoke

Parse the operation and topic from `$ARGUMENTS` (if your tool does not fill it in, use what the person asked for). The first word selects the operation; the rest is the topic.

- `design-deep-work writing the quarterly strategy memo`
- `build-a-habit review the pipeline every morning before email`
- `kill-a-distraction checking social media during work blocks`

If no operation is named, ask which of the three fits, using the question-it-answers column above. If the topic is missing, ask one or two questions to get it, then proceed. Do not over-interview; these are fast instruments, not a planning marathon.

---

## Operation 1: design-deep-work

**Goal:** turn a demanding piece of work into a protected, time-boxed block you will actually defend, so the hard thing gets real attention instead of leftover scraps.

This operation operationalizes three ideas: deep work (protecting uninterrupted stretches for cognitively heavy tasks), timed work intervals (working in fixed, focused chunks with short breaks), and the observation that work expands to fill whatever time you give it (so a tight box forces a result).

### Method

1. **Name the work and why it is deep.** What is the task, and what makes it cognitively demanding rather than shallow? If it is shallow work that just feels heavy, say so; it may not need a protected block at all.
2. **Set a tight box, on purpose.** Ask how long it would take if it had all the time in the world, then deliberately set a shorter ceiling. Work stretches to fill the time available, so a tight deadline concentrates the effort. State the box explicitly: "This gets [N] hours, not an open-ended afternoon."
3. **Choose the rhythm inside the box.** Default is timed intervals: roughly 25 minutes of single-task focus, then a 5-minute break, repeating; a longer break after about four rounds. Adjust the interval length to the work and to how you concentrate. `[CUSTOMIZE]` your own interval (some people run 50/10 for writing).
4. **Pick the slot and protect it.** When in the day does your focus actually hold? Put the block there, not in the dregs. Name what gets shut off for the duration: notifications, inbox, phone, the door.
5. **Define done for the block.** A block without a target drifts. State the concrete output the block should produce ("a complete first draft," not "work on the memo").
6. **Name the one likely interrupter and pre-handle it.** What realistically breaks a block of yours? Decide now how you will hold the line (auto-reply, status set, a holding answer for the person who walks up).

### Structured output

```markdown
# Deep Work Block: [the task]

**Why it is deep:** [what makes it cognitively demanding]
**The box:** [N hours/minutes] (deliberately tighter than "as long as it takes")
**Date:** YYYY-MM-DD

## Setup
- **Slot:** [when in the day, chosen for when focus holds]
- **Rhythm:** [e.g. 25 on / 5 off, longer break every 4 rounds]
- **Shut off for the duration:** [notifications / inbox / phone / door]

## Done for this block
**[The concrete output the block must produce.]**

## The likely interrupter
- [What breaks your blocks]: [how you will hold the line this time]
```

---

## Operation 2: build-a-habit

**Goal:** engineer a recurring behavior so it runs close to automatically, instead of depending on a fresh act of willpower every time.

This operation operationalizes the habit loop (a cue that triggers a routine that delivers a reward), the idea of lowering the effort it takes to start (make the wanted behavior easy to begin), and pairing a thing you want with a thing you should do so the want pulls the should along.

### Method

1. **Name the behavior in one line.** State the exact action, small and specific ("write 200 words," not "be a writer"). Vague habits do not stick; tiny concrete ones do.
2. **Pick the cue.** What will reliably trigger it? The strongest cue is an existing routine you already do without fail; anchor the new behavior to it ("after I pour my morning coffee, I..."). Time and place can work too, but a stable existing action is sturdier.
3. **Lower the effort to start.** Find the smallest possible first step and remove friction in advance: lay out what is needed, open the file the night before, shrink the ask to something almost too easy to skip. The aim is to make starting nearly effortless, because starting is the hard part.
4. **Pick the reward.** What closes the loop and tells the brain "do that again"? It can be intrinsic (the satisfaction, a checkmark) or a small pairing: attach something you genuinely enjoy to the behavior so the behavior borrows its pull. `[CUSTOMIZE]` your own reward (the podcast you only let yourself hear while doing the task).
5. **Decide how you will track it.** A simple visible streak (a calendar mark, a tally) gives the loop a reward and shows you whether it is actually taking hold.
6. **Name the most likely failure point and pre-solve it.** When does this kind of habit usually break for you (travel, a busy day, low energy)? Define a shrunk-down minimum version that still counts on those days, so a hard day does not break the chain.

### Structured output

```markdown
# Habit Build: [the behavior]

**The behavior (small and specific):** [one line]
**Date:** YYYY-MM-DD

## The loop
- **Cue:** [the trigger, ideally anchored to an existing routine]
- **Routine:** [the behavior itself]
- **Reward:** [what closes the loop / the thing it is paired with]

## Lowering the effort to start
- **Smallest first step:** [the almost-too-easy version]
- **Friction removed in advance:** [what you set up beforehand]

## Tracking
**[How the streak stays visible.]**

## When it usually breaks
- [The likely failure point]: [the shrunk minimum that still counts]
```

---

## Operation 3: kill-a-distraction

**Goal:** raise the friction on whatever keeps derailing you and pre-commit against it, so the distraction has to fight past a barrier you set up in a calmer moment.

This operation operationalizes two ideas: a pre-commitment device (binding your future self in advance, named for Ulysses having himself tied to the mast so he could not act on temptation), and raising the effort it takes to reach the distraction (the mirror image of making a good habit easy: make the bad one hard).

### Method

1. **Name the distraction and its trigger.** What specifically pulls you off, and what sets it off? Distractions have cues too (a notification, a lull, a hard moment in the work). Name the cue, because that is where to intervene.
2. **Measure the current friction.** How many seconds and taps does it currently take to reach the distraction? If it is one tap away, it will win. The goal is to add steps.
3. **Raise the activation energy.** Stack friction so reaching the distraction is annoying: log out, delete the app, move the phone to another room, use a site blocker, hand the device to someone. The more steps you add now, the less the in-the-moment urge can act on impulse.
4. **Set a pre-commitment.** Bind your future self in advance, while you are clear-headed, rather than relying on willpower in the heat of the moment. Options, from soft to hard: a stated rule, a blocker on a timer, a removed credential, a public commitment, a stake you forfeit if you slip. Pick one you will not be able to easily wriggle out of.
5. **Plan the replacement.** A killed distraction leaves a gap; if nothing fills it, the urge finds a new outlet. Decide what the better default is for that moment (a short walk, the next task, a real break).
6. **Set the escape hatch on purpose.** Total bans often fail and breed guilt. Decide in advance where the distraction is allowed (a set window, after the block), so you are denying it during focus, not forever.

### Structured output

```markdown
# Distraction Plan: [the distraction]

**The trigger:** [what cues it]
**Current friction:** [how few seconds/taps to reach it now]
**Date:** YYYY-MM-DD

## Raising the friction
- [Step added]: [e.g. logged out, app deleted, phone in another room]
- [Step added]: [...]

## The pre-commitment
**[The binding set in advance, chosen so you cannot easily wriggle out.]**

## The replacement
**[The better default for that moment, so the gap gets filled.]**

## The escape hatch (on purpose)
[Where/when the distraction is allowed, so it is denied during focus, not forever.]
```

---

## Quality bar (all operations)

Before showing the output, check:

- [ ] The output ends in a concrete setup you can act on today, not just analysis.
- [ ] Where a timing, count, or estimate is a guess, it is marked as a guess.
- [ ] The most likely failure point is named and pre-handled, not ignored.
- [ ] Block lengths, intervals, cues, and friction tactics were treated as editable, not as the right answer.
- [ ] No AI clichés in the prose (delve, tapestry, realm, unleash, seamless, robust).

## Notes

- These are fast instruments. If an operation is taking more than a handful of questions to set up, simplify it rather than deepen it.
- These design standing structures; to first find where your attention is actually leaking, run the `focus-audit` operation in the `decision-toolkit` skill, then close the gap here.
- The defaults are deliberately generic. The first time an interval, cue, or friction tactic feels slightly wrong for how you work, that is the signal to edit it here.
- Offer to save a finished setup to `knowledge/lessons/` or a project folder if it is something you will want to reuse or revisit.

## Inspired by

These operations operationalize well-established thinking tools into repeatable worksheets. The ideas are not original to this project; the contribution is turning them into instruments you can run in seconds. Credit where it is due:

- **design-deep-work** draws on the idea of deep work (Cal Newport), the practice of working in fixed timed intervals known as the Pomodoro Technique (Francesco Cirillo), and Parkinson's Law, that work expands to fill the time available (Cyril Northcote Parkinson).
- **build-a-habit** draws on the habit loop of cue, routine, and reward (Charles Duhigg, "The Power of Habit," with related habit work by James Clear and BJ Fogg), lowering the activation energy needed to start a behavior (popularized by Shawn Achor), and temptation bundling, pairing a want with a should (Katherine Milkman).
- **kill-a-distraction** draws on the pre-commitment device, also called a Ulysses pact, a long-standing idea named for Ulysses (Odysseus) binding himself to the mast, and on raising the activation energy of an unwanted behavior, the inverse of the habit-formation idea above.

For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root. Listing a source here does not imply its author endorses this project.
