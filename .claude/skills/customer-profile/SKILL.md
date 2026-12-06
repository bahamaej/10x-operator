---
name: customer-profile
description: "Interviews you and writes a light, usable profile of who your business serves to business/customer-profile.md. Use when you want to get clear on your best-fit customer: who they are, their main problem and the job they are trying to get done, where their attention is, what makes them start looking, and what success looks like to them. Triggers: \"customer profile\", \"who is my ideal customer\", \"best-fit customer\". Re-runnable; feeds offer-builder and lead-scoring (revenue pack)."
license: MIT
argument-hint: "[skip-to: who|problem|attention|triggers|success]"
---

# Customer profile

Ask for it in plain words ("build my customer profile") or run it as `/customer-profile` in Claude Code.

A short, friendly interview that turns "who do you serve" into a real profile you can keep and edit. It captures the person your business is for: who they are, the main problem they carry, the job they are trying to get done, where their attention already is, what sends them looking for help, and what a win looks like from their side of the table.

This is a personalization accelerator. Once the profile exists, other tools have a real customer to work from: `offer-builder` shapes the offer around the job this customer is hiring you for, and `lead-scoring` triages inbound against who is actually a fit. Both are in the revenue pack and appear once it is on: `python3 scripts/kit.py pack on revenue`. You are building a piece of foundation the rest of the system stands on.

You run this yourself when you want it. Other tasks may also ask for it, because a clear customer is something many of them need. The output is a first-pass profile written to `business/customer-profile.md`, populated from your answers, yours to edit by hand any time after.

On the four levels (`docs/methodology.md`), this is part of the **workspace** level: getting a clear picture of who you serve down on paper so the system works from your real customer, not a generic one.

---

## How to run this

You (the assistant running this skill) interview the operator, then write their answers into `business/customer-profile.md`. Follow the flow below.

**Tone for the whole interview:** warm, plain, unhurried. One small batch of questions at a time, never a wall of them. After each batch, reflect back what you heard in a sentence or two, in your own words, so they can correct you before anything is written. No jargon. If a question could be read two ways, ask the simpler version.

**Question design matters.** Ask open questions that do not hint at the answer you expect. "Who is the best-fit customer for what you do?" gets a real answer. "Your customer is busy founders who want to save time, right?" puts words in their mouth that then leak into the profile. Keep every question neutral, and write the profile in your own clean words, never lifted from a framework or forced into their exact phrasing where a clearer line serves them better.

**First, read what already exists.** Before the opening, check two files:
1. If `business/customer-profile.md` already exists, read it. This is a refresh, not a blank start. Acknowledge what is there, carry forward any hand-written detail the interview does not touch, and confirm before you overwrite.
2. If `business/canvas.md` exists, read it. The Customer Segments and Problem boxes already hold a first cut of who they serve and what hurts. Pull those in as a starting draft and ask them to confirm or sharpen, rather than asking cold. If the canvas does not exist, no problem; just run the interview from scratch and mention the business-canvas skill once at the end as a way to see the whole model around this customer.

**If a `skip-to` word was given** (the argument; if your tool does not fill it in, use what the person asked for), jump straight to that part (`who`, `problem`, `attention`, `triggers`, or `success`) and skip the opening. Otherwise open with the short framing below, then run all four parts in order.

---

## Opening / What you are mapping

Before the first question, give the operator a brief, plain picture of what this is and why a light profile is enough. Keep it to a few lines, not a lecture. Say it in your own warm words, covering about this much:

- A customer profile is a short, honest picture of the one person your business is really for: who they are, what problem they carry, where their attention already is, what makes them start looking, and what a win feels like to them.
- The point of keeping it light is that you can actually hold it in your head and use it. One clear customer beats a fat persona document nobody reads.
- This is a first pass built from a short conversation. It will be honest about what one pass can settle and what it cannot. Wherever an answer is thin, the profile marks the spot to revisit rather than inventing a detail.

Close the framing with a plain transition: a handful of questions, in small batches, and at the end they get a profile they own. Then begin Part 1.

---

## Part 1 / Who you serve

The goal is the **Who you serve** section: a plain description of the best-fit customer, with any distinct groups named separately.

Ask, in one batch:

1. "Describe your best-fit customer in plain terms. The kind of person or business you do your best work for, the one you would happily take more of."
2. "Is that really one kind of customer, or a few different ones? If there is more than one distinct group, name them separately rather than blending them into an average."

If they say "anyone" or "everyone," gently ask them to pick the single group that fits best right now, the one they would build for first. A profile that tries to describe everyone describes no one. Reflect back who you heard in your own words and let them adjust.

**Writes to the profile:** the Who you serve section, with separate groups named if there is more than one.

---

## Part 2 / Their main problem and the job

The goal is two linked pieces: the **main problem** this customer carries, and the **job they are hiring you to get done**.

Ask, in one batch:

1. "What is the main thing this customer is trying to achieve, or trying to avoid? The thing that is on their mind, in their words if you know them."
2. "When someone like this turns to you, what are they really trying to get done? Not the thing you sell, the result they want in their own life or work."

The second question is doing the quiet work. People do not buy a service; they hire it to make progress on something. The gap between what you sell and the result they actually want is where a sharp offer comes from later. Reflect back both the problem and the job, and let them sharpen the job especially; it almost always improves on the second pass.

**Writes to the profile:** the Their main problem section and a clear "The job they are hiring you for" line under it.

---

## Part 3 / Where their attention is, and what sends them looking

The goal is two pieces: **where this customer's attention already is**, and **what triggers them** to start looking for a solution.

Ask, in one batch:

1. "Where does this customer already spend their attention? Where they hang out, who they listen to, where they would go to look for help with this."
2. "What usually has to happen before someone like this starts actively looking for a solution? The moment or the last straw that turns a background annoyance into something they will pay to fix."

The trigger matters as much as the place. Knowing where they are tells you where to show up; knowing what sets them off tells you when your message will actually land. If they are unsure about the trigger, that is fine; capture what you have and mark it as worth watching for in real conversations.

**Writes to the profile:** the Where their attention is section and the What sends them looking section.

---

## Part 4 / What success looks like for them

The goal is the **What success looks like** section: how this customer would describe a win, from their side.

Ask, in one batch:

1. "If working with you went well, how would this customer describe it afterward? In their words, what changed for them."
2. (Optional, only if it flows) "Is there a moment or a number that would tell them it worked? Something they would point to and say, that is what I wanted."

Steer them toward the customer's definition of done, not their own delivery checklist. "They finally stopped worrying about X" is worth more here than "I delivered the report." Reflect it back and let them refine.

**Writes to the profile:** the What success looks like section.

---

## Part 5 / Write the profile, then the honest edge, then the summary

1. **Write `business/customer-profile.md`.** Create the `business/` folder if it is missing. Populate every section from their answers, in your own clean wording. Where an answer was thin, write what you have and add a short `> Worth revisiting:` note in that section saying what would sharpen it; never invent detail to fill a section. If this was a refresh, carry forward any hand-written detail the interview did not touch. Use this structure:

```markdown
# Customer Profile: [their business or brand name]

**Last built:** YYYY-MM-DD
*A first-pass profile of who you serve, built from a short interview. Yours to edit by hand any time.*

## 1. Who you serve
[plain description; list distinct groups separately if there is more than one]

## 2. Their main problem
[the main thing this customer is trying to achieve or avoid]

**The job they are hiring you for:** [the real result they want, beyond what you sell]

## 3. Where their attention is
[where they hang out, who they listen to, where they look for help]

## 4. What sends them looking
[the trigger or last straw that turns the problem into active searching]

## 5. What success looks like for them
[how the customer would describe a win, in their terms]

## What makes this sharper
[written per step 3 below]
```

2. **Confirm.** Show them, briefly, what went into each section and where the file is. Invite edits. Remind them it is theirs and that running this skill again refreshes it.

3. **Write the honest edge into the file and say it plainly.** End the profile with a short **"What makes this sharper"** section, and say the same thing out loud to them. Name, without false completeness, what a single pass cannot settle:
   - Deep segmentation (this is one clear best-fit customer, not a researched breakdown of every segment you could serve and how they differ).
   - Market sizing (a light profile says who they are, not how many of them exist or what the opportunity is worth).
   - Confirming any of it against real customers (every line here is your best read until someone in this group tells you, in their words, that it is right).

   Then point softly, in plain language, at where this goes next using tools that ship in this workspace:
   - `offer-builder` (revenue pack) to shape an offer around the job this customer is hiring you for.
   - `lead-scoring` (revenue pack) to turn this profile into a way to triage who is actually a fit when inquiries come in.
   - The community (see `docs/going-further.md`) for the heavier version, when they want real segmentation and market sizing rather than a first pass.
   If the revenue pack is off, say so and give the command: `python3 scripts/kit.py pack on revenue`.

   Frame it honestly: "This is a real, usable profile, and here is what makes it sharper." Never "the free one is incomplete," never a wall in front of the next step. It is a real artifact that points at how to go deeper.

4. **Close.** One plain line: a clear customer is the foundation the offer and the lead triage both work from, and the more honestly this profile is filled in, the more those tools already know when they reach for it. If `business/canvas.md` does not exist yet, mention once that the business-canvas skill (`/business-canvas` in Claude Code) maps the whole model around this customer. Point them at `docs/methodology.md` for the four levels.

---

## Notes

- This is safe to run as many times as they like. Re-running refreshes the profile; always read the existing `business/customer-profile.md` first and confirm before overwriting, so hand edits are not lost.
- Keep all five sections, even when one is thin; a visibly empty section is information, and inventing a filler answer is the one thing this skill must never do.
- Only ever point at tools that actually ship in this workspace: `offer-builder` and `lead-scoring` (revenue pack), `business-canvas`, and the other skills under `.claude/skills/`. Do not invent tools or external services. This skill needs no API keys and nothing to sign up for.
- Keep it light on purpose. The value of this profile is that it stays short enough to actually use. Resist the pull to grow it into a full persona document; the heavier version is a separate, deliberate exercise.

## Inspired by

This skill turns two well-worn ideas into a short interview you can sit down and run: thinking about the *job* a customer hires you to do, and sketching the customer as a recognizable person rather than a demographic. Neither idea is original to this project; the contribution is the repeatable conversation that produces a profile you own. These influences are already credited under `offer-builder` in `ATTRIBUTIONS.md` at the repo root, so this skill adds no new source of its own. To go deep, the originals are worth reading. Listing an influence here does not imply its author endorses this project.
