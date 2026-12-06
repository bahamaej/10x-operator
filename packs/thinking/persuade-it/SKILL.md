---
name: persuade-it
description: Structures a message so it lands: lead with the answer, balance credibility with emotion and logic, choose the frame that changes how the same facts feel, and apply influence principles honestly. Three operations (structure-the-message, make-it-land, frame-and-influence) that turn raw points into a persuasion structure for a pitch, landing page, sales email or hard conversation. This is persuasion structure for any message, distinct from writing the draft to a brief. Use for "structure this pitch", "why does this read flat", "how should I frame this" or "pressure-test whether this persuades".
argument-hint: "[structure-the-message|make-it-land|frame-and-influence] [what you are trying to say]"
license: MIT
metadata:
  pack: thinking
---

# Persuade It

Ask for it in plain words ("help me structure this pitch") or run it as `/persuade-it` in Claude Code.

Three operations for the operator who has to make the message land, not just send it. Each one turns a pile of points into a structure that earns attention, carries the argument, and moves the reader to act. This is the persuasion layer for anything you send.

It is distinct from writing the draft. The writing pack (`writing-memo`, then the writer; pack must be on) takes a brief and produces a finished draft in your voice. This skill works one level up: it decides what to say first, why it should be believed, and how to frame it so it feels the way the facts deserve. Run it before drafting, or on a draft that reads flat.

The three operations answer three different questions:

| Operation | The question it answers | Use when |
|---|---|---|
| **structure-the-message** | "What do I say first, and in what order?" | You have the points but they land as a list, not an argument. |
| **make-it-land** | "Why should anyone believe and care?" | The logic is sound but the message feels cold or unconvincing. |
| **frame-and-influence** | "How do I make the same facts feel right?" | The case is true but the framing is doing it no favors. |

**Customize freely.** Every operation ships with defaults: a structure, a balance, a checklist. They are starting points, not law. The output is yours to edit.

---

## How to invoke

Parse the operation and topic from `$ARGUMENTS` (if your tool does not fill it in, use what the person asked for). The first word selects the operation; the rest is what you are trying to say and to whom.

- `structure-the-message pitch our retainer to a prospect who thinks they can do it in-house`
- `make-it-land the case for raising prices, going to existing clients`
- `frame-and-influence the renewal email for the client who has gone quiet`

If no operation is named, ask which of the three fits, using the question-it-answers column above. If the audience is missing, ask one question to get it (who is reading, and what they currently believe), then proceed. Do not over-interview; these are fast instruments.

---

## Operation 1: structure-the-message

**Goal:** put the points in the order that persuades, leading with the answer instead of building up to it, so a busy reader gets the conclusion before they lose interest.

### Method

1. **Name the audience and the one thing.** Who reads this, and what is the single takeaway if they remember nothing else? If you cannot state the one thing in a sentence, the message is not ready to structure.
2. **Pick the spine.** Two defaults; choose the fit:
   - **Answer first** (default): state the conclusion, then group the support beneath it. Each top-level reason stands on its own and is mutually distinct, so the support reads as a tidy set rather than a ramble. This follows the pyramid structure credited to Barbara Minto (see Inspired by below).
   - **Set up the tension first:** describe the stable situation, name the complication that breaks it, pose the question that complication raises, then answer it. Good for a reader who does not yet feel the problem.
3. **Group the support.** Sort every supporting point under the conclusion (answer first) or under the answer (tension first). Aim for a small number of groups, ideally three, because a set of three is easy to hold and hard to forget (the rule of three). Merge or cut until the groups are distinct and do not overlap.
4. **Order the groups.** Strongest first if attention is scarce; build-to-strongest only if the reader is already committed to reading. State which you chose and why.
5. **Write the one-line opener.** The first sentence carries the conclusion (answer first) or the tension (tension first). If it needs a second sentence to make sense, it is not the opener yet.
6. **Recommend the structure.** Lay out the spine, the opener, and the ordered groups, and name the one point that does the most work.

### Structured output

```markdown
# Message structure: [the topic]

**Audience:** [who reads it, and what they currently believe]
**The one thing:** [the single takeaway in one sentence]
**Spine:** [answer first / tension first]; [one line on why this spine fits]
**Date:** YYYY-MM-DD

## Opener (the first line)
> [the conclusion, or the tension, in one sentence]

## Support, grouped (aim for three)
1. **[group 1]** [the point, in plain words]
2. **[group 2]** [the point]
3. **[group 3]** [the point]

## Order and why
[Strongest-first / build-to-strongest], because [reason tied to the audience].

## The point doing the most work
[Name it, so the draft protects it.]
```

---

## Operation 2: make-it-land

**Goal:** take a structurally sound message and make it convincing and felt, by balancing credibility, emotion, and logic, and by leading from purpose before mechanics.

### Method

1. **Start from why.** Before the what and the how, name the belief or purpose behind the message: why this matters, what you are really for. People connect to the reason before the offer. Lead with the why, then the how, then the what (the start-with-why idea credited below). If the why is missing, the rest will read as features.
2. **Check the three legs.** A message persuades on three legs at once; operationalizes Aristotle's ethos, pathos, logos. Rate each as thin, present, or strong:
   - **Credibility (ethos):** why should this reader trust the source? Proof of standing, track record, plain honesty, named limits.
   - **Emotion (pathos):** what does the reader feel, and is it the right feeling for the action you want? Stakes, relief, belonging, urgency that is real.
   - **Logic (logos):** does the argument hold? Evidence, numbers, a clear chain from claim to conclusion.
3. **Find the thin leg.** Most flat messages are strong on one leg and thin on another (often strong logic, thin emotion, or strong emotion, thin credibility). Name the thinnest leg; that is where the work is.
4. **Add one concrete fix per thin leg.** Not "add more emotion" but the specific move: a named proof point for credibility, a real stake for emotion, a missing number for logic. Mark any proof you are assuming rather than confirming as a guess to verify.
5. **Re-read as the reader.** Read it once as the skeptical reader, not the author. Where do they stop believing, or stop caring? That spot is the next fix.
6. **Recommend the rebalance.** State the why in one line, the three legs rated, and the one move that does the most to make it land.

### Structured output

```markdown
# Make it land: [the topic]

**Audience:** [who reads it]
**Date:** YYYY-MM-DD

## The why (lead with this)
[The purpose or belief behind the message, in one or two sentences.]

## The three legs
| Leg | Rating | What is there | The fix |
|---|---|---|---|
| Credibility | thin / present / strong | [what gives standing] | [concrete move, mark guesses as guesses] |
| Emotion | thin / present / strong | [what the reader feels] | [concrete move] |
| Logic | thin / present / strong | [the argument and evidence] | [concrete move] |

## The thinnest leg
[Name it and the one fix that matters most.]

## Read as the skeptic
[Where the reader stops believing or caring, and what to do about it.]
```

---

## Operation 3: frame-and-influence

**Goal:** choose the frame that makes the same true facts feel the way they deserve, and apply influence principles ethically, so the reader moves for honest reasons.

### Method

1. **Write the bare claim.** State the fact or ask with no spin: "the price is going up 15 percent," "we missed the deadline by a week." The neutral version is the baseline you will frame.
2. **Try two or three frames.** The same fact feels different depending on what it is set against; operationalizes framing effects. Common moves:
   - **Gain vs loss:** "you keep priority support" versus "you lose priority support if you downgrade." Reaching the same fact, one frames the upside, one the cost of inaction.
   - **Reference point:** set the fact against a comparison that makes it read fairly ("still below market," "first increase in three years").
   - **Time horizon:** near-term pain against the longer-term payoff, or the reverse.
   Pick the frame that is both honest and most fitting, and say why.
3. **Choose influence principles that fit, honestly.** The six levers below follow the list of influence principles credited to Robert Cialdini (see Inspired by below). Select only the ones that are genuinely true here:
   - **Give first:** you gave something first, so the ask is balanced, not cold.
   - **Build on their own words:** tie the ask to something the reader already chose or said.
   - **Show what others like them do:** only if it is real.
   - **Show relevant expertise:** credentials or track record, stated plainly.
   - **Find real common ground:** genuine warmth, not flattery.
   - **Name a real limit:** a true limit on time or supply (never a fake countdown).
4. **Run the ethics guardrail.** For every frame and principle, ask: is this making a true case land, or is it a trick that props up a weak case? These tools are for the former. If the message only works through a manufactured scarcity, a fake reference point, or a borrowed authority, the case itself is the problem; fix the case, not the framing. State that any principle you keep is true as stated.
5. **Name the one ask.** End with the single action you want the reader to take. A frame with no ask is just spin.
6. **Recommend the frame and the principles.** State the chosen frame, the one or two true principles in play, and the ask.

### Structured output

```markdown
# Frame and influence: [the topic]

**Audience:** [who reads it]
**The bare claim:** [the fact or ask, no spin]
**Date:** YYYY-MM-DD

## Frames tried
| Frame | How it reads | Honest? |
|---|---|---|
| [frame 1] | [the same fact, framed] | yes / no, because |
| [frame 2] | [...] | ... |

**Chosen frame:** [which], because [reason] and it is honest.

## Influence principles in play (only the true ones)
- **[principle]:** [how it is genuinely true here]

## Ethics check
[Does the case stand on its own merits, or does it lean on a trick? If a trick, the case is the problem. Confirm every principle kept is true as stated.]

## The one ask
**[The single action you want the reader to take.]**
```

---

## Quality bar (all operations)

Before showing the output, check:

- [ ] The output ends in a recommendation or an ask, not just analysis.
- [ ] Any proof point, statistic, or social-proof claim assumed rather than confirmed is marked as a guess to verify.
- [ ] The message leads with the answer or the why, not a slow build (structure, make-it-land).
- [ ] Every influence principle kept is true as stated; no manufactured scarcity, fake reference point, or borrowed authority (frame-and-influence).
- [ ] The frame makes a true case land; it is not a trick propping up a weak case.
- [ ] No AI clichés in the prose (delve, tapestry, realm, unleash, seamless, robust).

## Notes

- These are fast instruments. If an operation takes more than a handful of questions to set up, simplify it rather than deepen it.
- Run this before drafting to fix the structure, then hand the result to `writing-memo` (writing pack, must be on) to produce the voiced draft. Run it on an existing draft when the draft reads flat but you cannot say why.
- The honesty guardrail in frame-and-influence is not optional decoration. Persuasion that needs a trick is a signal the offer or argument underneath needs work; that is an offer problem (`offer-builder`, revenue pack, must be on) or a decision problem, not a wording problem.
- The defaults (answer-first spine, three groups, three legs) are deliberately generic. The first time one feels wrong for your audience, that is the signal to edit it here.

## Inspired by

These operations operationalize well-established thinking tools into repeatable worksheets. The ideas are not original to this project; the contribution is turning them into instruments you can run in seconds. Credit where it is due:

- **structure-the-message** draws on the Minto Pyramid Principle and the SCQA pattern (Barbara Minto), and on the rule of three, a long-standing rhetorical pattern that predates any single author.
- **make-it-land** draws on classical rhetoric and its three appeals, ethos, pathos, and logos (Aristotle), and on the Golden Circle, the start-with-why framing popularized by Simon Sinek.
- **frame-and-influence** draws on framing effects in judgment and decision-making (Amos Tversky and Daniel Kahneman) and on the six principles of influence (Robert Cialdini, "Influence"). The idea of teaching-led, insight-first persuasion is informed by the challenger selling approach (Matthew Dixon and Brent Adamson, "The Challenger Sale," CEB/Gartner).

For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root. Listing a source here does not imply its author endorses this project.
