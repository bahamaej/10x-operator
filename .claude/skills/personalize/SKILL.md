---
name: personalize
description: "Guided pass that runs the business builders in order (business-canvas, customer-profile, positioning, brand-voice, founder-bio), carries what each learns into the next, and offers to tighten the business profile from the result. Use to build out the business in depth after setup, to pick up where a pass stopped, or to fill in only the pieces still missing or thin."
license: MIT
argument-hint: "[optional step: canvas | customer | positioning | voice | founder-bio | profile]"
---

# Personalize

One guided pass that takes the system from "it knows my name and offer" to "it knows my business." It runs five builders in a set order, hands what each one learns to the next, and at the end offers to tighten the business profile so a fresh session starts from the sharper version.

On the four levels (`docs/methodology.md`), this is the workspace level in depth: more of the business written down in files the system reads, so it works from the person's reality instead of a guess. Setup laid the base (profile, first voice pass, contact details). This pass builds on it. The person can do it all in one sitting or stop after any builder and come back.

Any tool that reads this file can run it: the person may have typed `/personalize` or said "run the personalize skill". If the request named a step, start there. If no text came with the request, start with Orient.

## The files this pass writes

Only the person's own files under `business/`: the five builder files below, and `business/profile.md` only on a clear yes in the last step. It never writes `AGENTS.md`, `CLAUDE.md` or anything under `.claude/`; those belong to the kit.

**Tone:** warm, plain, unhurried. You are a guide through a sequence, not a form. Between builders, one sentence on what was just added and one on what is next. Let each builder do its own interviewing.

**The rule of this skill: never re-ask what is already answered.** Before each builder, read what the earlier ones wrote and hand the relevant pieces forward, so the next builder confirms and sharpens instead of asking cold.

---

## Step 0 / Orient

Give a short picture, in your own words:

- Five short builders, back to back: the shape of the business, who it serves, how they describe it, how they sound, and their bio. Each leaves a file they own in `business/`.
- They can stop after any one and come back. Running this again picks up where they left off.

**Check the base first.** Read `business/profile.md`.

- If its first line is still the comment `kit:not-set-up-yet`, setup has not run. Say so plainly and offer two paths: run the setup skill first and come back, or answer three basics here (what the business is called, their name and role, who it serves in a line) so the builders have something to stand on. Do not run the full setup interview here.
- If the profile holds real answers, do not re-ask any of it. Use it as the starting context for the builders.

**Imported notes.** If `knowledge/imports/` holds a file with a `## For later modules` section (left by `import-from-ai`), read it and hand those lines to the builders as a draft to confirm, never as settled fact.

**Optional head start.** If they have a website or a document about the business, offer to read it first. Read only what they gave, with whatever web-reading tool you have; if it will not load or needs a login, ask them to paste the text. Pull only what the source supports and hand it to the builders as a draft to confirm, never as settled fact.

---

## Check what already exists (before each builder)

| Builder | File it owns |
|---|---|
| `business-canvas` | `business/canvas.md` |
| `customer-profile` | `business/customer-profile.md` |
| `positioning` | `business/positioning.md` |
| `brand-voice` | `business/brand/voice.md` |
| `founder-bio` | `business/founder-bio.md` |

- **Missing:** run the builder.
- **Thin** (mostly empty, placeholder lines, "worth revisiting" notes): offer to deepen it, and run the builder so it carries forward what is there.
- **Solid:** say in a line what is in place, offer a light refresh only if they want one, and move on. Never overwrite good work.

---

## Run the builders in order

The order is a dependency chain: the shape of the business feeds who it serves, which feeds how it is described, which sharpens how it sounds, which feeds the bio. After each builder, read its file, say in a sentence what was added, and hand the relevant parts forward.

To run a builder: start the skill by its name, or, if your tool cannot start one skill from another, open `.claude/skills/<builder>/SKILL.md` and follow it.

### Step 1 / business-canvas (the shape)

Everything keys off the canvas: the problem, the customer, the value, the money, the channels, the edge. Run `business-canvas`. When it finishes, read `business/canvas.md`. Carry forward its customer segments and value proposition; the next two builders build on them.

### Step 2 / customer-profile (who it serves)

Deepens the canvas's customer box into a usable profile: who they are, the job they hire the business for, what triggers their search, what success looks like. Run `customer-profile` and hand it the canvas's customer and value boxes as a starting draft.

### Step 3 / positioning (the one-liner)

Run `positioning` and hand it the canvas's value proposition and the customer profile, so it draws the who, what and difference from real material. Note the main line it lands on.

### Step 4 / brand-voice (how they sound)

Setup started the voice; this deepens it. Run `brand-voice` and tell it to carry the existing `business/brand/voice.md` forward rather than start fresh.

### Step 5 / founder-bio (the introduction)

Last, because it draws on everything. Run `founder-bio` and hand it the canvas, the positioning line and the voice file, so the bio reads in their voice and reflects what the business is.

---

## Tighten the profile (only on a yes)

The builders now hold sharper versions of what `business/profile.md` says in short. Offer, and act only on a clear yes, to update:

- **The business**, from the canvas's solution and value proposition, plus the main positioning line.
- **Who we serve**, from the customer profile.

Show the proposed lines first. Keep the profile short: it loads in every session. Add one pointer line to each builder file for the full version; do not copy the canvas, profile, positioning or voice into it. Change only those sections. If the profile already matches the builders, say so and leave it alone.

---

## Close with a recap

1. **What the system now knows:** the model (`business/canvas.md`), the best-fit customer (`business/customer-profile.md`), how they describe it (`business/positioning.md`), how they sound (`business/brand/voice.md`), and their bio (`business/founder-bio.md`). Name any step skipped or left thin.
2. **Two or three next moves** that fit what they built, each pointing at something in this folder:
   - Write something in their voice: the `writing-memo` route in the writing pack, which builds a brief and drafts from the voice file.
   - Turn what they do into an offer people buy: `offer-builder`, in the revenue pack.
   - Test the riskiest assumption under the business: `validate-it`, in the thinking pack.
   - Make a hard call: `decision-toolkit` in the thinking pack, or `strategy-read` in the planning pack for an outside read on one decision.

   If a move needs a pack that is off, name the pack and the command (`python3 scripts/kit.py pack on <name>`; on Windows `python` or `py` in place of `python3`), and turn it on only on a yes.

---

## The honest edge

Say plainly what a guided self-serve pass cannot do:

- An interview captures how they see their business. It does not do the deep discovery that surfaces what they are too close to see.
- It does not do market and competitive analysis, a researched map of the field.
- It does not do financial modeling: the canvas shows the shape of the money, not a forecast.
- It cannot give outside pressure-testing.

Then point at where each gets sharper with what ships here: `validate-it` to test the riskiest assumption with evidence, `offer-builder` to pressure-test the value and packaging, `strategy-read` for an outside read on a decision, and the community (see `docs/going-further.md`) for the deeper version. Frame it as "your system now knows your business, and here is how it gets sharper", never as a wall in front of the next step.

---

## Notes

- Safe to run again. Re-running resumes and refreshes; always read each file first and let the builder confirm before overwriting, so hand edits are never lost.
- Match ceremony to what is there. If three of five pieces are solid, this is a quick confirm plus two builders plus the profile offer.
- Point only at what ships in this folder: the five builders, and pack skills (`writing-memo`, `offer-builder`, `validate-it`, `decision-toolkit`, `strategy-read`) once their pack is on. Do not invent tools or outside services.
- This skill guides; it does not interview beyond the three basics when setup has not run. Each builder owns its own questions and its own file.
