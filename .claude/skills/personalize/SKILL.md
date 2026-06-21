---
name: personalize
description: "Guided pipeline that runs the personalization builders in dependency order (business-canvas, customer-profile, positioning, brand-voice, founder-bio), carries context between them, and consolidates the result into CLAUDE.md so a fresh session already knows your business. Use to personalize your whole system in one guided pass, to pick up where you left off, or to fill in only the pieces that are still missing or thin."
argument-hint: "[skip-to: canvas|customer|positioning|voice|founder-bio|consolidate]"
user-invocable: true
---

# /personalize

One guided pass that takes your system from generic to "it knows me." It runs the core personalization builders in a sensible order, one after another, carrying what each one learns into the next, and then pulls the results together so a fresh session can act for you without you re-explaining your business every time.

This is the second flagship alongside `/setup`. Where `/setup` lays the foundation (who you are, your mission, a first pass at your voice), `/personalize` builds out the substance on top of it: the shape of your business, who it serves, how you describe it, how you sound, and your bio. You can do the whole thing in one sitting or stop after any piece and resume later. Nothing is locked in; every file it produces is yours to edit by hand.

In the P.H.A. methodology (Personalization, Hub, Automation; `docs/methodology.md`), this is the heart of **Personalization**. It directly attacks the thing that keeps most people on a generic system: the time and friction of making it actually yours. This pass removes that friction by running the builders for you, in order, in one place.

---

## How to run this

You (the assistant running this command) guide the operator through the builders in order, invoking each one, and then offer to consolidate the result into `CLAUDE.md`. Follow the flow below.

**Tone for the whole pass:** warm, plain, unhurried. You are a guide walking them through a sequence, not a form to fill. Between steps, keep your own narration short: a sentence on what was just added and a sentence on what is next. Let the builders do the interviewing; your job is to orient, hand context forward, and keep the thread.

**The golden rule of this skill: never re-ask what is already answered.** Each builder you run produces a file. Before running the next one, read what the earlier ones wrote and hand the relevant pieces forward, so a later builder confirms and sharpens rather than asking cold. The whole value of running these together rather than one at a time is that context flows between them.

**If `skip-to` was passed**, jump straight to that step (`canvas`, `customer`, `positioning`, `voice`, `founder-bio`, or `consolidate`) and run from there. Otherwise start with Orient, then run the steps in order.

---

## Step 0 / Orient

Before the first builder, give the operator a short, warm picture of what this pass is. Keep it to a few lines, not a lecture. Say it in your own words, covering about this much:

- This is a guided pass that builds out the core pieces of their business inside the system, in order, so the whole thing stops being generic and starts working from their reality.
- It runs five short builders back to back: the shape of the business, who it serves, how they describe it, how they sound, and their bio. Each leaves behind a file they own in `business/`.
- They can do it all in one sitting or pause after any piece and come back. Re-running picks up where they left off and refreshes what is already there.

**Optional head start.** If they have a website or public page, offer to read it first: "Paste a link to your site or About page and I'll pull what I can, so the builders confirm what's there instead of asking you cold." If they paste a URL, read it with `WebFetch` (public page only; fall back to questions if it needs a login or won't load), pull only what the page supports, and hand those facts forward to the builders as a **draft to confirm, never settled fact** — the builders show what was picked up and let the operator correct it before anything is written. Same rule for a repo that was handed over already partly filled: treat what is there as the operator's draft to confirm, never silently overwrite or silently accept.

**Check the foundation first.** `/setup` is the foundation this pass builds on (identity, mission, a first voice pass). Read `CLAUDE.md`:

- If its identity, mission, and Business Context block still hold the shipped `[CUSTOMIZE]` markers, the foundation is not set yet. Tell them plainly that `/setup` comes first, since these builders work best with identity already in place, and offer two paths: run `/setup` now and come back, or fold a light identity check into this pass (ask only the three identity basics: what the business is called, their name and role, and who it serves in a line) so the builders have something to stand on. Do not run the full `/setup` voice interview here; `brand-voice` covers that properly later in this pass.
- If `CLAUDE.md` already carries real business context, do not re-ask any of it. Pull it forward as the starting context for the builders.

Close Orient with a plain transition: five short builders, in order, and at the end their system knows their business. Then go to Step 1.

---

## Check what already exists (before each builder)

This pass is additive, not a reset. Before running any builder, check whether its artifact already exists and how complete it is:

| Builder | Artifact it owns |
|---|---|
| `business-canvas` | `business/canvas.md` |
| `customer-profile` | `business/customer-profile.md` |
| `positioning` | `business/positioning.md` |
| `brand-voice` | `business/brand/voice.md` |
| `founder-bio` | `business/founder-bio.md` |

For each step, apply this rule:

- **Missing:** run the builder.
- **Thin or partial** (mostly empty boxes, `> Worth revisiting:` notes, placeholder lines): offer to deepen it, and run the builder in refresh mode so it carries forward what is already there.
- **Already solid:** do not re-interview it. Say what is already in place in a line, offer a light refresh only if they want it, and move on. Never blindly overwrite good work.

The builders themselves read their own existing file and confirm before overwriting; your job at the orchestration level is to decide whether a step needs running at all, so the operator is never marched through an interview for something they already finished.

---

## Run the builders in order

Run these five in this exact order. The order is a dependency chain: each builder is stronger when the ones before it are done, because the shape of the business feeds who it serves, which feeds how you describe it, which sharpens how you sound, which feeds the bio. After each builder finishes, read its output, reflect in a sentence what was added, hand the relevant pieces to the next one, and move on.

### Step 1 / business-canvas (the shape)

Everything keys off the canvas: the problem, the customer, the value, the money, the channels, the edge. Invoke the `business-canvas` skill. When it finishes, read `business/canvas.md` and note in a line what the model now looks like. Carry forward, especially, its Customer Segments and Unique Value Proposition boxes; the next two builders build directly on them.

### Step 2 / customer-profile (who it serves)

This deepens the canvas's customer box into a usable profile: who they are, the job they are really hiring you for, where their attention is, what triggers their search, what success looks like. Invoke the `customer-profile` skill. Hand it the canvas's customer and value boxes as a starting draft so it sharpens rather than re-asks. When it finishes, read `business/customer-profile.md` and note what was added.

### Step 3 / positioning (the one-liner)

Now the system has both the shape and the customer, which is exactly what a sharp positioning line needs. Invoke the `positioning` skill. Hand it the canvas's value proposition and the customer profile so it draws the "who / what / difference" from real material rather than from a cold prompt. When it finishes, read `business/positioning.md` and note the primary one-liner it landed on.

### Step 4 / brand-voice (how you sound)

`/setup` started the voice; this is where it gets deep and owned. Invoke the `brand-voice` skill. If `/setup` already wrote `business/brand/voice.md`, this is a refresh that deepens it, not a fresh start, so tell the builder to carry the existing voice forward. When it finishes, read the voice file and note in a line how their voice is now captured.

### Step 5 / founder-bio (the introduction)

The founder bio comes last because it draws on everything: the shape of the business, the value, and the voice it should be written in. Invoke the `founder-bio` skill. Hand it the canvas, the positioning line, and the voice guide so the bio reads in their actual voice and reflects what the business actually is. When it finishes, read `business/founder-bio.md` and note that they now have a one-liner, a short bio, and a longer bio.

---

## Consolidate into CLAUDE.md (only on a yes)

When the pieces exist, the system has sharper, fuller versions of what `CLAUDE.md` carries in its Business Context block. Offer, and only act on a clear yes, to update three lines in `CLAUDE.md` from what the builders produced:

- **What we do**, sharpened from the canvas's Solution and Unique Value Proposition.
- **Who we serve**, sharpened from the customer profile.
- **The one-liner**, taken from the primary positioning line.

The point of this step is that a fresh session reads `CLAUDE.md` first and should act for them without re-deriving the basics. So `CLAUDE.md` gets the tightened summary lines and a cross-reference to the `business/` files for the full versions. Do **not** copy the canvas, the profile, the positioning variants, or the voice guide into `CLAUDE.md`; those live in their own files and `CLAUDE.md` points at them. Never silently rewrite `CLAUDE.md`; show the three proposed lines, get the yes, then edit only those lines.

If `CLAUDE.md` already carries strong business context that matches the builders, say so and leave it alone; just confirm the two are aligned and that the `business/` files hold the depth.

---

## Close with a personalized recap

End with a short, specific recap built from what now exists, not a generic sign-off:

1. **What the system now knows**, in plain lines: the model (`business/canvas.md`), the best-fit customer (`business/customer-profile.md`), how they describe it (`business/positioning.md`), how they sound (`business/brand/voice.md`), and their founder bio (`business/founder-bio.md`). Name any step that was skipped or left thin, and where to pick it up.
2. **The natural next moves**, two or three, each pointing at something that ships in this workspace and fits what they just built. Choose from:
   - Draft something in their own voice now that the voice guide is deep: the `content-writer` agent, or the `content-drafting` skill from a brief.
   - Turn what they do into an offer people buy: the `offer-builder` skill, which reads straight from the canvas and customer profile.
   - Test the riskiest assumption under the business before betting on it: the `validate-it` skill.
   - Make a hard call or rank competing work: the `decision-toolkit` skill, or the `business-advisor` agent for sparring.

Frame these as an invitation, not a checklist.

---

## The honest edge

Close by naming plainly, without false completeness, what a guided self-serve pass like this cannot do. Their system now knows their business; this is how it gets sharper. Say it in your own words, covering about this much:

- A guided interview captures **how they see their business**. It does not do the **deep discovery** that surfaces what they are too close to see.
- It does not do **market and competitive analysis**: a researched map of the field, not just their read of it.
- It does not do **financial modeling**: the canvas captures the shape of the money, not a forecast.
- And it cannot give them **outside pressure-testing**, the kind that turns a confident guess into a decision someone has stress-tested against reality.

Then point softly, in plain language, at where each of those gets sharper using what ships here:

- `validate-it` to test the riskiest assumption under the model with evidence instead of opinion.
- `offer-builder` to pressure-test the value and packaging of what they sell.
- the community and the done-with-you path for the deeper version, when they want a researched, outside-pressure-tested business rather than a strong first pass.

Frame it honestly: "Your system now knows your business, and here is how it gets sharper." Never "the free pass is incomplete," never a wall in front of the next step. What they just built is real and usable; this is a map of where the depth is, not a paywall.

---

## Notes

- Safe to run as many times as they like. Re-running resumes the pass and refreshes what exists; always read each existing `business/` file first and let the builder confirm before overwriting, so hand edits are never lost.
- The value of this skill over running the five builders by hand is the **order** and the **carry-forward**: the dependency chain (shape, then customer, then positioning, then voice, then founder bio) and handing each builder what the earlier ones produced. Keep both. A later builder should never re-ask what an earlier one already settled.
- Match ceremony to what is already there. If three of five pieces are solid, this pass is mostly a quick confirm plus two builders plus the consolidate offer, not five full interviews.
- Only ever point at tools that actually ship in this workspace: the builders (`business-canvas`, `customer-profile`, `positioning`, `brand-voice`, `founder-bio`), and the next-move skills and agents (`offer-builder`, `validate-it`, `decision-toolkit`, `content-drafting`, the `content-writer` and `business-advisor` agents). Do not invent tools or external services. This is Claude Code-native, with no API keys and nothing to sign up for.
- This skill orchestrates; it does not interview directly (beyond the optional light identity check when `/setup` has not run). Let each builder own its own questions, its own file, and its own honest-edge note. Your job is the thread between them and the consolidation at the end.
