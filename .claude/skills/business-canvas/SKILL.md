---
name: business-canvas
description: "Interviews you and writes a complete, editable one-page business canvas to business/canvas.md. Use when you want to map your whole business model in one place: the problem, who it is for, your value, how you make and spend money, how you reach people, and your edge. Triggers: \"business canvas\", \"map my business model\", \"one-page plan\". Re-runnable."
license: MIT
argument-hint: "[skip-to: problem|customer|value|money|reach|edge]"
---

# Business canvas

Ask for it in plain words ("build my business canvas") or run it as `/business-canvas` in Claude Code.

A focused, friendly interview that turns "what's your business" into a real one-page canvas you can keep and edit. It maps your whole model on a single sheet: the problem you solve, who you solve it for, what makes you worth choosing, how money comes in and goes out, how people find you, and the edge that is hard to copy.

This is the first personalization accelerator. Once your canvas exists, the rest of the system has something solid to work from: `offer-builder` (revenue pack) sharpens the offer inside it, `validate-it` (thinking pack) tests the assumptions under it, and writing work speaks from it. A pack's skills appear once the pack is on: `python3 scripts/kit.py pack on revenue`. You are building the foundation other tools stand on.

You run this yourself when you want it. It does not fire on its own. The output is a first-pass canvas written to `business/canvas.md`, populated from your answers, yours to edit by hand any time after.

On the four levels (`docs/methodology.md`), this is part of the **workspace** level: getting the shape of your business down on one page so the system works from your reality, not a generic one.

---

## How to run this

You (the assistant running this skill) interview the operator, then write their answers into `business/canvas.md`. Follow the flow below.

**Tone for the whole interview:** warm, plain, unhurried. One small batch of questions at a time, never a wall of them. After each batch, reflect back what you heard in a sentence or two, in your own words, so they can correct you before anything is written. No jargon. If a question could be read two ways, ask the simpler version.

**Question design matters.** Ask open questions that do not hint at the answer you expect. "What problem do you solve for the people you work with?" gets a real answer. "You help small teams save time, right?" puts words in their mouth that then leak into the canvas. Keep every question neutral, and write the canvas in your own original words, never lifted from a framework or from their exact phrasing where a cleaner line serves them better.

**First, read what already exists.** Before the opening, check two files:
1. If `business/canvas.md` already exists, read it. This is a refresh, not a blank start. Acknowledge what is there, carry forward any hand-written detail the interview does not touch, and confirm before you overwrite.
2. If `business/profile.md` already carries real business context (its placeholder lines have been filled in, usually by the setup skill), read it so you do not re-ask what they already told the system. Pull those answers in as a starting draft and ask them to confirm or sharpen, rather than asking cold.

**If a `skip-to` word was given** (the argument; if your tool does not fill it in, use what the person asked for), jump straight to that part (`problem`, `customer`, `value`, `money`, `reach`, or `edge`) and skip the opening. Otherwise open with the short framing below, then run all six parts in order.

---

## Opening / What you are mapping

Before the first question, give the operator a brief, plain picture of what a canvas is and why one page is enough. Keep it to a few lines, not a lecture. Say it in your own warm words, covering about this much:

- A business canvas is the whole model on one page: the problem, the people, the value, the money in and out, the way you reach people, and your edge. Nine boxes, one sheet.
- The point of one page is that you can see the whole thing at once and spot where it does not hang together yet.
- This is a first pass built from a short conversation. It will be honest about what one pass can settle and what it cannot. Wherever an answer is thin, the canvas marks the spot to revisit rather than inventing a detail.

Close the framing with a plain transition: a handful of questions, in small batches, and at the end they get a canvas they own. Then begin Part 1.

---

## Part 1 / Problem

The goal is the **Problem** box: the top one to three problems you solve, and how people cope with them today.

Ask, in one batch:

1. "What problem do you solve for the people you work with? If a few come to mind, name the top one to three, the ones that matter most."
2. "Before someone finds you, how do they deal with that problem today? What do they cobble together, pay for, or just put up with?"

The second question is doing quiet work: how people cope today is where your value and your competition both come from. Reflect back the problems in your own words and let them adjust.

**Writes to the canvas:** the Problem box (top one to three, ranked) and a short "How they cope today" note under it.

---

## Part 2 / Customer

The goal is the **Customer Segments** box, with the early adopters called out.

Ask, in one batch:

1. "Who has this problem? Describe the kind of person or business you serve. If there is more than one distinct group, name them separately rather than blending them."
2. "Among those people, who feels it most sharply right now, the ones who would want this yesterday? Those are your early adopters."

Naming early adopters separately matters: it is who you build for first. If they name "everyone," gently ask them to pick the one group that is the best fit, the way they did with the top problem.

**Writes to the canvas:** the Customer Segments box, with an "Early adopters" line calling out the sharpest-need group.

---

## Part 3 / Value

The goal is two linked boxes: the **Unique Value Proposition** (why you, in one line) and the **Solution** (how you actually deliver it).

Ask, in one batch:

1. "What is the one thing you would want the right person to remember about what you offer? Say it the way you would say it to them, not the way a brochure would."
2. "How do you actually solve the problem? Walk me through what you do or deliver, in plain terms."

These two pull against each other in a useful way: the first is the promise, the second is the proof. If the promise and the delivery do not match, that gap is worth naming in the canvas. Reflect the value line back and let them sharpen it; people almost always improve it on the second pass.

**Writes to the canvas:** the Unique Value Proposition box (one clear line) and the Solution box (the few things you do or deliver).

---

## Part 4 / Money

The goal is two boxes: **Revenue Streams** (how money comes in) and **Cost Structure** (what it costs to deliver).

Ask, in one batch:

1. "How does money come in? What do people pay for, and how, one-off, monthly, per project, something else?"
2. "What does it cost you to run this? The main things you spend on to deliver, and count your time as a cost even if you do not pay yourself yet."

Keep this concrete and do not push for a financial model; a one-page canvas captures the shape of the money, not a forecast. If they are pre-revenue, capture how they intend money to come in and mark it as a plan, not a fact.

**Writes to the canvas:** the Revenue Streams box and the Cost Structure box, with pre-revenue or planned figures marked as such.

---

## Part 5 / Reach

The goal is two boxes: **Channels** (how people find you and how you reach them) and **Key Metrics** (the few numbers that tell you it is working).

Ask, in one batch:

1. "How do people find you, and how do you reach them? The paths that actually bring you work, not the ones you wish worked."
2. "What few numbers would tell you this is working? The ones you would genuinely watch, even if you do not track them yet."

For metrics, steer them toward a small handful that reflect real progress, not a dashboard of everything countable. If they are unsure, that is fine; capture one or two and mark the box as worth revisiting.

**Writes to the canvas:** the Channels box and the Key Metrics box.

---

## Part 6 / Edge

The goal is the **Unfair Advantage** box, and an optional light note on any automation or AI angle.

Ask, in one batch:

1. "What do you have that a competitor could not easily copy or buy? It might be a reputation, a relationship, a body of work, or something you know that others do not. It is genuinely fine if you are not sure yet; many real businesses are still earning theirs."
2. (Optional, only if it fits) "Is there a part of this you have started to speed up or hand off to tools or AI? Only mention it if it is real; there is no need to invent one."

Unfair advantage is the box people most often cannot fill honestly, and a blank-but-honest answer beats an invented one. If they have nothing yet, write that plainly and note it as something to build, do not manufacture an edge. Keep the automation note light and to the side; it is never the center of the canvas, and never date the canvas to whatever tool is current.

**Writes to the canvas:** the Unfair Advantage box (honest, even if thin), and an optional short "Automation angle" line if one genuinely exists.

---

## Part 7 / Write the canvas, then the honest edge, then the summary

1. **Write `business/canvas.md`.** Create the `business/` folder if it is missing. Populate every one of the nine sections from their answers, in your own clean wording. Where an answer was thin, write what you have and add a short `> Worth revisiting:` note in that section saying what would sharpen it; never invent detail to fill a box. If this was a refresh, carry forward any hand-written detail the interview did not touch. Use this structure:

```markdown
# Business Canvas: [their business or brand name]

**Last built:** YYYY-MM-DD
*A first-pass one-page model, built from a short interview. Yours to edit by hand any time.*

## 1. Problem
- [top problem 1]
- [top problem 2]
- [top problem 3]

**How they cope today:** [the workaround, alternative, or doing-nothing]

## 2. Customer Segments
- [segment]

**Early adopters:** [the sharpest-need group to build for first]

## 3. Unique Value Proposition
[one clear line: why the right person should choose you]

## 4. Solution
- [what you do or deliver, in plain terms]

## 5. Revenue Streams
- [how money comes in; mark planned vs actual]

## 6. Cost Structure
- [main costs to deliver, time included]

## 7. Channels
- [how people find you and how you reach them]

## 8. Key Metrics
- [the few numbers that show it is working]

## 9. Unfair Advantage
[what is hard to copy or buy; honest, even if "still earning this"]

<!-- Optional, only if real: -->
## Automation angle
[a part you have started to speed up or hand off, kept light]

## What makes this sharper
[written per step 3 below]
```

2. **Confirm.** Show them, briefly, what went into each section and where the file is. Invite edits. Remind them it is theirs and that running this skill again refreshes it.

3. **Write the honest edge into the file and say it plainly.** End the canvas with a short **"What makes this sharper"** section, and say the same thing out loud to them. Name, without false completeness, what a single pass cannot settle:
   - Deep competitive and market analysis (this canvas captures how *you* see the field, not a researched map of it).
   - Financial modeling (it captures the shape of the money, not a forecast).
   - Validating the assumptions in it against real customers (every box still holds guesses until someone pays or says no).

   Then point softly, in plain language, at where each of those gets sharper using tools that ship in this workspace:
   - `validate-it` (thinking pack) to test the riskiest assumption in the canvas before betting on it.
   - `offer-builder` (revenue pack) to sharpen the value and the offer inside it.
   - The community (see `docs/going-further.md`) for the deeper version, when they want a researched, pressure-tested model rather than a first pass.
   If a pack is off, say so and give the command: `python3 scripts/kit.py pack on <pack>`.

   Frame it honestly: "This is a real starting canvas, and here is what makes it sharper." Never "the free one is incomplete," never a wall in front of the next step. It is a real artifact that points at how to go deeper, not a teaser.

4. **Offer to sharpen `business/profile.md`, only on a yes.** If the profile's "The business" and "Who we serve" sections are still the shipped placeholder lines or are thinner than the canvas, tell them the canvas now has sharper versions and ask whether they want those two sections updated from it. Only edit the profile if they say yes. If the profile already has real business context, do not duplicate it into the canvas or the other way around; just note that the two are aligned and cross-reference. Never silently rewrite the profile. Never write the person's details into `AGENTS.md` or `CLAUDE.md`.

5. **Close.** One plain line: the canvas is the foundation the rest of the system works from, and the more of it they fill in honestly, the more every other tool already knows when they reach for it. Point them at `docs/methodology.md` for the four levels.

---

## Notes

- This is safe to run as many times as they like. Re-running refreshes the canvas; always read the existing `business/canvas.md` first and confirm before overwriting, so hand edits are not lost.
- The nine sections are the standard shape of a one-page model. Keep them all, even when a box is thin; a visibly empty box is information, and inventing a filler answer is the one thing this skill must never do.
- Only ever point at tools that actually ship in this workspace: `validate-it` (thinking pack), `offer-builder` (revenue pack) and the writing pack's skills. Do not invent tools or external services. This skill needs no API keys and nothing to sign up for.
- Keep the automation or AI angle optional and to the side. A canvas should read the same a year from now; dating it to today's tooling ages it badly.

## Inspired by

This skill operationalizes a well-known one-page planning format into a repeatable interview you can run inside your own system. The format is not original to this project; the contribution is turning it into something you can sit down and build in a conversation. Credit where it is due:

- The one-page, nine-box lean canvas format this interview builds toward is Ash Maurya's adaptation, introduced in his book "Running Lean."
- That format is itself adapted from the Business Model Canvas created by Alexander Osterwalder and Yves Pigneur (Strategyzer), introduced in "Business Model Generation."

This project claims authorship of neither. The skill describes both in its own words and never reproduces their text or diagrams. To go deep, read the originals; they are worth it. For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root. Listing a source here does not imply its author endorses this project.
