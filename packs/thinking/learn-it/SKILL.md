---
name: learn-it
description: Helps you learn a new skill, tool, software, language or AI workflow fast and keep it. Four operations (break-it-down, practice, retain, test-understanding) for splitting a skill into its high-payoff pieces, designing effortful practice with feedback, spacing review so it sticks, and proving you understand it by explaining it simply. Use when adopting a new tool, picking up a craft, ramping on unfamiliar software, or onboarding to anything you need to get good at quickly.
argument-hint: "[break-it-down|practice|retain|test-understanding] [skill or tool]"
license: MIT
metadata:
  pack: thinking
---

# Learn It

Ask for it in plain words ("help me learn this tool") or run it as `/learn-it` in Claude Code.

Four operations for the operator who has to get good at something new without a teacher standing over them. Each one turns "I need to learn this" into a structured plan you can run today, check against later, and revise as your understanding grows.

The four operations answer four different questions:

| Operation | The question it answers | Use when |
|---|---|---|
| **break-it-down** | "Where do I even start?" | A new skill or tool is too big to swallow whole and you need an entry plan. |
| **practice** | "How do I get reps that count?" | You know the pieces and need to actually build the ability. |
| **retain** | "How do I stop forgetting it?" | You learned something and want it to stick past next week. |
| **test-understanding** | "Do I really get this?" | You think you understand it and want to find out where you are fooling yourself. |

This is the learning partner to the skills that do the work. Reach for it the moment you adopt a new tool, language, or AI workflow and want to compress the ramp from months to weeks.

**Customize freely.** Every operation ships with default counts, intervals, and prompts. They are starting points, not law. The `[CUSTOMIZE]` markers below show where to tune the instrument to how you actually learn. The output is yours to edit.

---

## How to invoke

Parse the operation and subject from `$ARGUMENTS` (if your tool does not fill it in, use what the person asked for). The first word selects the operation; the rest names the skill or tool.

- `break-it-down learning to use a video editor`
- `practice cold outreach calls`
- `retain the keyboard shortcuts for my new IDE`
- `test-understanding how database indexes work`

If no operation is named, ask which of the four fits, using the question-it-answers column above. If the subject is missing, ask one question to get it, then proceed. Do not over-interview; these are fast instruments, not a course syllabus.

---

## Operation 1: break-it-down

**Goal:** turn an intimidating skill into a short, ordered starting plan, so the first move is obvious instead of paralyzing.

This follows a four-part route to fast skill acquisition credited to Tim Ferriss (see Inspired by below). In our own words: take the skill apart, keep only the few pieces that produce most of the result, put them in the order that builds on itself, then attach a real deadline so you follow through.

### Method

1. **Take it apart.** List the distinct sub-skills the whole thing is made of. Push past the obvious; a skill usually has more moving parts than it first looks like. For "use a video editor" that might be: importing footage, cutting on the timeline, audio levels, transitions, color, exporting.
2. **Find the vital few.** Of those pieces, which small handful gives most of the usable result? Most of the payoff comes from a minority of the parts. Mark the two to four that matter most and set the rest aside for later. Name what you are deliberately skipping for now.
3. **Sequence for momentum.** Order the vital few so each one makes the next easier and gives a visible win early. Front-load the piece that unlocks a usable result fastest, so you feel progress before motivation fades.
4. **Set a stake.** Attach a real deadline and a consequence that makes skipping it cost something: a thing you will ship, a session booked with someone, a public commitment, a small bet. A vague "I'll learn this eventually" rarely survives a busy week; a dated commitment does.
5. **Name the first session.** End with the single thing to do first and how long it takes. A breakdown that does not end in "so start with X for 30 minutes" failed.

### Structured output

```markdown
# Learning plan: [the skill or tool]

**Why now / the stake:** [the deadline and what it costs to skip]
**Date:** YYYY-MM-DD

## The pieces it breaks into
- [sub-skill], [sub-skill], [sub-skill], ...

## The vital few (most of the result)
1. [piece]: [why it carries weight]
2. [piece]: [why it carries weight]

## Deliberately skipping for now
- [piece]: [why it can wait]

## Order to learn them
1. [first] -> 2. [next] -> 3. [next]   ([one line on why this order builds])

## First session
**[The single first thing to do]** for [time box]. Done looks like: [concrete result].
```

Offer to save the plan to `knowledge/` so you can check progress against it later.

---

## Operation 2: practice

**Goal:** design practice that actually builds the ability, instead of comfortable repetition that just logs hours.

This operationalizes two ideas. First, effortful practice at the edge of your current ability with fast, specific feedback (the kind that separates people who improve from people who merely accumulate time). Second, alternating concentrated, heads-down work with looser, relaxed time that lets the new material settle, because some learning happens while you are not actively trying.

### Method

1. **Pick one narrow target.** Not "get better at the editor"; pick the single sub-skill to work this session (clean cuts on the beat, say). Narrow beats broad; one specific thing improves faster than the whole skill at once.
2. **Set the edge.** Choose a task just past what you can comfortably do now: hard enough to make you concentrate and miss sometimes, not so hard you flail. If you are getting it right every time, it is too easy; make it harder. If you are lost, dial it back.
3. **Wire in feedback.** Decide before you start how you will know each rep was good or bad, and get that signal fast: a checklist, a recording you review, a rubric, a person, a test that passes or fails. Practice without quick feedback mostly cements mistakes.
4. **Do focused reps.** Run a concentrated block (a default of 25 to 45 minutes works for most people; `[CUSTOMIZE]`) with full attention and no multitasking. Quality of attention matters more than length.
5. **Then step away on purpose.** Schedule loose, diffuse time after the block: a walk, a chore, sleep, anything that is not grinding the same task. Connections and consolidation happen in this relaxed mode, so the break is part of the method, not a reward for finishing.
6. **Log one fix for next time.** Note the single thing to adjust in the next session. Practice compounds when each block starts from the last block's lesson.

### Structured output

```markdown
# Practice session: [the skill]

**Date:** YYYY-MM-DD

## Target this session
[The one narrow sub-skill.]

## The edge
**Task:** [the specific task, set just past comfort]
**Too easy if:** [signal it needs to be harder] · **Too hard if:** [signal to dial back]

## Feedback loop
How I will know each rep was good: [checklist / recording / rubric / person / test]

## Focused block
- Length: [time box, full attention, no multitasking]
- Reps / cycles: [what one rep is]

## Diffuse time after
[What I will do to step away and let it settle.]

## One fix for next session
[The single adjustment to start with next time.]
```

---

## Operation 3: retain

**Goal:** lock learned material into long-term memory by reviewing it at widening intervals, so you stop relearning the same thing.

This operationalizes spaced retrieval: actively recalling material (not rereading it) at increasing gaps, which fights the steep curve of normal forgetting. It uses a box-style review system to decide what to review and when: items you recall easily move to a slower box; items you stumble on drop back to a faster one.

### Method

1. **Cut it into recall-sized items.** Break what you learned into small prompts you can answer from memory: a question, a command, a definition, a step. One fact per item beats a dense page.
2. **Set up the boxes.** Use a small ladder of review intervals, each box reviewed less often than the one before. A sensible default ladder (`[CUSTOMIZE]`):
   - Box 1: every day
   - Box 2: every 3 days
   - Box 3: weekly
   - Box 4: every 2 weeks
   - Box 5: monthly
3. **Always test, never reread.** For each due item, try to produce the answer from memory first, then check. The effort of pulling it up is what builds retention; rereading feels productive but does much less.
4. **Move on the result.** Got it cleanly? Promote the item to the next, slower box. Stumbled or blanked? Send it back to Box 1. The system spends your review time on the things you are actually losing.
5. **Review only what is due.** Each session, touch only the items whose box is due that day. This keeps daily review small and sustainable, which is the whole point; an overwhelming review pile gets abandoned.
6. **Name the cadence.** End with when the next review is and roughly how many items it covers, so it is a scheduled thing, not a someday thing.

### Structured output

```markdown
# Retention plan: [the skill or body of knowledge]

**Date:** YYYY-MM-DD
**Interval ladder:** Box 1 daily · Box 2 every 3d · Box 3 weekly · Box 4 every 2w · Box 5 monthly

## Recall items (test, do not reread)
| Item / prompt | Answer (hidden when testing) | Box | Next review |
|---|---|---|---|
| [prompt] | [answer] | [1-5] | YYYY-MM-DD |

## Rules in force
- Recall from memory first, then check.
- Clean recall -> promote one box. Stumble -> back to Box 1.
- Review only items due today.

## Next review
[Date], about [N] items due.
```

Offer to save the item list to `knowledge/` so the boxes persist between sessions.

---

## Operation 4: test-understanding

**Goal:** find out whether you actually understand something by explaining it in plain language, so the gaps where you stumble reveal what you only thought you knew.

This operationalizes the explain-it-simply technique: teach the idea as if to a curious beginner, and treat every spot where you reach for jargon or hand-wave as a flag for a hole in your understanding.

### Method

1. **Name the thing and the audience.** Pick the concept or skill to explain, and picture a specific beginner: a smart twelve-year-old, a new hire, a friend outside your field. The audience keeps you honest.
2. **Explain it from scratch, out loud or on paper.** Walk through it in plain words, start to finish, no notes. Use small words and concrete examples. If you cannot do it without jargon, that is the first finding, not a detail.
3. **Mark every stumble.** Flag each place you got vague, leaned on a term you could not unpack, hand-waved a step, or lost the thread. Each flag is a gap; do not smooth over it.
4. **Go back to the source on the gaps.** For each flagged spot, return to the material (or a primary source) and fill the hole. The point of the exercise is to send you back exactly where you are weak, not everywhere.
5. **Re-explain, simpler.** Redo the explanation, now shorter and plainer, with the gaps filled. Replace any remaining jargon with a plain phrase or a concrete example. If it got simpler and you stopped stumbling, the understanding is real.
6. **State what is still shaky.** Honestly mark anything you still could not explain cleanly. Guesses get marked as guesses. Knowing the edge of your understanding is itself a result.

### Structured output

```markdown
# Understanding check: [the concept or skill]

**Explaining to:** [the specific beginner]
**Date:** YYYY-MM-DD

## Plain-language explanation
[The from-scratch explanation, in small words, with a concrete example.]

## Where I stumbled (the gaps)
| Stumble | What it revealed | Filled from |
|---|---|---|
| [spot] | [the hole in understanding] | [source / "still open"] |

## Re-explained, simpler
[The shorter, plainer version after filling the gaps.]

## Still shaky (marked honestly)
- [anything I still cannot explain cleanly, flagged as a guess where it is one]
```

---

## Quality bar (all operations)

Before showing the output, check:

- [ ] The output ends in an action, a schedule, or a next step, not just analysis.
- [ ] Where a count, interval, or judgment is a guess, it is marked as a guess.
- [ ] The plan targets a narrow piece, not the whole skill at once (break-it-down, practice).
- [ ] Review is recall, not rereading; intervals widen (retain).
- [ ] Gaps are named, not smoothed over (test-understanding).
- [ ] Counts, intervals, and prompts were treated as editable, not as the right answer.
- [ ] No AI clichés in the prose (delve, tapestry, realm, unleash, seamless, robust).

## Notes

- These are fast instruments. If setting one up takes more than a handful of questions, simplify it rather than deepen it.
- The operations chain: break-it-down picks the pieces, practice builds them, retain keeps them, test-understanding checks them. You rarely need all four in one sitting.
- The defaults are deliberately generic. The first time an interval or block length feels wrong for how you learn, that is the signal to edit it here.
- Spacing and retrieval beat cramming for anything you need past tomorrow. If the goal is a one-time exam and then forget it, that is the one case where this skill is overkill.

## Inspired by

These operations operationalize well-established thinking tools into repeatable worksheets. The ideas are not original to this project; the contribution is turning them into instruments you can run in seconds. Credit where it is due:

- **break-it-down** draws on the deconstruct, select, sequence, and stake approach to fast skill acquisition that Tim Ferriss laid out in "The 4-Hour Chef."
- **practice** draws on deliberate practice (researched and named by Anders Ericsson) and the focused-versus-diffuse modes of thinking (popularized by Barbara Oakley, building on work by Guy Claxton and others on the value of stepping away).
- **retain** draws on the spacing effect (rooted in Hermann Ebbinghaus's work on forgetting) and the box-based review method named for Sebastian Leitner.
- **test-understanding** draws on the explain-it-simply technique named for the physicist Richard Feynman, who held that if you cannot explain something plainly, you do not yet understand it.

For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root. Listing a source here does not imply its author endorses this project.
