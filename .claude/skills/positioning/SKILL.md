---
name: positioning
description: "Re-runnable builder that interviews you and writes a crisp positioning statement plus a few usable variants to business/positioning.md. Use when you need to nail how you describe what you do: a primary one-liner, a short 'I help X do Y' line, an elevator version, and a tagline. Triggers on positioning statement, one-liner, how to describe what you do, elevator pitch, tagline, what do you do."
license: MIT
argument-hint: "[skip-to: who|what|difference|write]"
---

# Positioning

Ask for it in plain words ("help me write my positioning statement") or run it as `/positioning` in Claude Code.

A short, friendly interview that turns "what do you do" into a positioning statement you can actually use, plus a few variants for different moments. The output is a primary one-liner you would say out loud, a short "I help X do Y" line, a slightly longer elevator version, and a tagline-style version, all written to `business/positioning.md` and yours to edit any time.

Positioning is the single line that does the most work in your whole business. It is what someone repeats when they describe you to a friend. This skill gets you a sharp first pass from a few plain questions, and it offers you candidates to pick and sharpen rather than declaring one answer as the truth.

This pairs with the rest of the personalization tools. If you have built a `business/canvas.md` or a `business/customer-profile.md`, this skill reads them so it is not asking cold. Once your positioning exists, `offer-builder` (revenue pack) can sharpen the offer that sits underneath it, and the writing pack can speak from a consistent line. A pack skill works once its pack is on (`python3 scripts/kit.py pack on <name>`).

On the four levels (`docs/methodology.md`), this is part of the **workspace** level: getting the one line right so everything the system writes for you points the same direction.

---

## How to run this

You (the assistant running this skill) interview the operator, then write their answers into `business/positioning.md`. Follow the flow below.

**Tone for the whole interview:** warm, plain, unhurried. A few questions at a time, never a wall of them. After each batch, reflect back what you heard in a sentence or two, in your own words, so they can correct you before anything is written. No jargon. If a question could be read two ways, ask the simpler version.

**Question design matters.** Ask open questions that do not hint at the answer you expect. "Who do you help?" gets a real answer. "You help busy founders, right?" puts words in their mouth that then leak into the statement. Keep every question neutral, and write the positioning in your own clean words, never lifted from a framework or padded with their exact phrasing where a sharper line serves them better.

**First, read what already exists.** Before the opening, check three files:
1. If `business/positioning.md` already exists, read it. This is a refresh, not a blank start. Acknowledge what is there, carry forward any hand-written line the interview does not touch, and confirm before you overwrite.
2. If `business/canvas.md` exists, read it. The Customer Segments, Unique Value Proposition, and Unfair Advantage boxes already hold most of what you are about to ask. Pull them in as a starting draft and ask the operator to confirm or sharpen, rather than asking cold.
3. If `business/customer-profile.md` exists, read it for who the work is for, and use it the same way.

If the canvas or profile already answers a question well, say so and ask them to confirm it instead of re-asking from scratch.

**If `skip-to` was passed** (in `$ARGUMENTS`; if your tool does not fill it in, use what the person asked for), jump straight to that part (`who`, `what`, `difference`, or `write`) and skip the opening. Otherwise open with the short framing below, then run the three parts in order.

---

## Opening / What you are sharpening

Before the first question, give the operator a brief, plain picture of what a positioning statement is and why one line is worth this much care. Keep it to a few lines, not a lecture. Say it in your own warm words, covering about this much:

- Positioning is how you land in someone's head: who you are for, what you do for them, and why you and not the next option.
- The aim here is a line you would actually say out loud, not a paragraph that sounds impressive and means little.
- This is a first pass from a short conversation. It will be honest about what one pass can settle and what it cannot. Wherever an answer is thin, the statement marks the spot to revisit rather than inventing a detail.

Close the framing with a plain transition: three short questions, then a few candidate lines to pick from, then a file they own. Then begin Part 1.

---

## Part 1 / Who you help

The goal is the **who**: the specific person or business this is for.

Ask, in one batch:

1. "Who do you help? Describe the person or business you are at your best for. If there is more than one group, name the one you would most want more of."
2. "When that person is at their sharpest need, what is going on for them? What has them looking for someone like you right now?"

If they answer "everyone," gently ask them to pick the one group that fits best, the way a real referral would describe them. A positioning line that is for everyone lands with no one. Reflect back who you heard and let them adjust.

---

## Part 2 / What you help them do or become

The goal is the **what**: the change you create, in their terms, not yours.

Ask, in one batch:

1. "What do you help them do, or become? Describe the better situation they are in after working with you."
2. "If they could only keep one result from working with you, what would it be?"

Push gently past the deliverable toward the outcome. "I build them a website" is the deliverable; "they finally look as serious as the work they do" is the change. The second question is there to find the one result that matters most, which is usually the heart of the line. Reflect back the change you heard.

---

## Part 3 / What makes your way different

The goal is the **why you**: the thing that makes your version not interchangeable with the next option.

Ask, in one batch:

1. "What makes your way of doing this different from the obvious alternatives? It might be your method, your focus, who you say no to, or something you believe that others in your field do not."
2. (Optional, only if it fits) "Is there a proof point that backs it up: a track record, a body of work, a result you keep getting?"

This is the box people most often cannot fill cleanly, and an honest "still figuring this out" beats a manufactured claim. If they have nothing sharp yet, capture what is true and mark it as something to sharpen, do not invent an edge. Reflect back the difference you heard.

---

## Part 4 / Offer candidates, then let them pick and sharpen

Do not declare one positioning statement as the answer. Offer choices.

1. **Reflect the three pieces back together** in a sentence so they can hear the raw material as one thing: who, the change, and the difference.

2. **Offer two or three candidate one-liners.** Write them in different shapes so the choice is real, for example one that leads with the customer, one that leads with the outcome, and one that leads with the different method. Keep each to a single plain line they would actually say. Then ask which one feels most like them, and what they would change about it. Sharpen the one they pick with them, in a round or two, until it sounds like their voice and not a brochure.

3. **Once the primary line is settled, derive the variants from it** so they all point the same direction:
   - a short **"I help X do Y"** line for fast introductions,
   - a slightly longer **elevator version** of two or three sentences for when there is room to explain,
   - a **tagline-style version**, short and memorable, for a header or a bio.

   Show the set and let them adjust any of them before you write.

---

## Part 5 / Write the file, then the honest edge

1. **Write `business/positioning.md`.** Create the `business/` folder if it is missing. Populate it from their answers and the line they chose, in your own clean wording. Where an answer was thin, write what you have and add a short `> Worth revisiting:` note in that section saying what would sharpen it; never invent detail to fill a line. If this was a refresh, carry forward any hand-written line the interview did not touch. Use this structure:

```markdown
# Positioning: [their business or brand name]

**Last built:** YYYY-MM-DD
*A first-pass positioning statement, built from a short interview. Yours to edit by hand any time.*

## Primary one-liner
[the line they chose and sharpened, the one they would say out loud]

## Variants

**Short (I help X do Y):** [one line for fast introductions]

**Elevator:** [two or three sentences for when there is room to explain]

**Tagline:** [short and memorable, for a header or a bio]

## The pieces underneath
- **Who it is for:** [the who, from Part 1]
- **The change:** [what they do or become, from Part 2]
- **Why you:** [the difference, from Part 3]

## What makes this sharper
[written per step 2 below]
```

2. **Write the honest edge into the file and say it plainly.** End the file with a short **"What makes this sharper"** section, and say the same thing out loud to them. Name, without false completeness, what a single pass cannot settle:
   - Deep market and competitive positioning is a bigger exercise than one interview. This statement captures how *you* see your place; it is not a researched map of where you sit against real competitors and what space is actually open.
   - The line is still a claim until it is tested on the people it is for. A statement that sounds right to you can still miss how a customer hears it.

   Then point softly, in plain language, at where it gets sharper using tools that ship in this workspace:
   - `offer-builder` (revenue pack) to sharpen the offer and the value that sit underneath the line.
   - `validate-it` (thinking pack) to test the positioning on real prospects before you commit to it everywhere.
   - the community, through `docs/going-further.md`, for the deeper version, when you want a researched, pressure-tested position rather than a first pass.

   If a pack is off, name it and turn it on only on a yes.

   Frame it honestly: "This is a real starting statement, and here is what makes it sharper." Never "the free one is incomplete," never a wall in front of the next step.

3. **Confirm and close.** Show them what went into the file and where it is. Invite edits, remind them it is theirs, and that re-running the positioning skill refreshes it. One plain closing line: a sharp line is worth saying out loud a few times this week and adjusting from how it lands. Point them at `docs/methodology.md` for the four levels.

---

## Notes

- This is safe to run as many times as they like. Re-running refreshes the statement; always read the existing `business/positioning.md` first and confirm before overwriting, so hand edits are not lost.
- The job is one sharp line they would actually say, plus a few variants for different moments. Resist writing a paragraph that says everything; a positioning statement that tries to cover everything covers nothing.
- Offer candidates, never a single decree. The operator picks and sharpens; you supply the raw material and the wording, not the verdict.
- A visibly thin spot is information. If the difference is not sharp yet, say so and mark it to revisit; inventing an edge is the one thing this skill must never do.
- Only ever point at tools that actually ship in this workspace: `offer-builder` (revenue pack), `validate-it` (thinking pack), the writing pack, and the agents under `.claude/agents/`. Do not invent tools or external services. It needs no API keys and nothing to sign up for.

## Inspired by

This skill turns the general idea of positioning into a repeatable interview you can run inside your own system. The discipline of positioning, the idea that you win by owning a clear place in your customer's mind rather than by being better at everything, was popularized by Al Ries and Jack Trout in their book "Positioning: The Battle for Your Mind." This project claims authorship of neither the idea nor their text; it describes the concept in its own words and points you at the original if you want to go deep. For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root. Listing a source here does not imply its author endorses this project.
