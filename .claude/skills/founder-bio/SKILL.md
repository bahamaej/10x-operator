---
name: founder-bio
description: "Interviews you briefly and writes a real bio of you, the person behind the business, in your own voice at three lengths (a one-liner, a short bio of about 50 words and a longer one of about 150) to business/founder-bio.md. Use when you need your founder, about, speaker or author bio, a byline, or a personal profile intro for a website, social profile, proposal or directory. Re-runnable."
license: MIT
argument-hint: "[skip-to: basics|what|credibility|human]"
---

# Founder bio

Ask for it in plain words ("write my founder bio") or run it as `/founder-bio` in Claude Code.

A short, friendly interview that turns "who are you and what do you do" into a real bio of you, the founder, that you can use anywhere, written in your own voice at three lengths:

- a **one-liner** for a profile headline, an email signature, or a byline,
- a **short bio** of about fifty words for an About blurb, a social profile, or a speaker intro,
- a **longer bio** of about a hundred and fifty words for a website page, a proposal, or a directory listing.

This is your bio as the person behind the business, not a description of the business itself. It introduces you: your story, what you do, your background and credibility, and the human detail that makes it sound like a real person.

It reads your `business/canvas.md` and `business/brand/voice.md` if they exist, so the bio reflects what you actually do and sounds like you rather than like generic AI. If those files are not there yet, the interview still works on its own; it just asks you the few things it would otherwise have pulled from them.

The output is a first-pass founder bio written to `business/founder-bio.md`, populated from your answers, yours to edit by hand any time after. Running this skill again refreshes it.

On the four levels (`docs/methodology.md`), this is part of the **workspace** level: getting a clean, reusable way to introduce yourself, the founder, in your words, that the rest of the system can draw on.

---

## How to run this

You (the assistant running this skill) interview the operator about themselves, the founder, then write their answers into `business/founder-bio.md`. Follow the flow below.

**Tone for the whole interview:** warm, plain, unhurried. One small batch of questions at a time, never a wall of them. After each batch, reflect back what you heard in a sentence or two, in your own words, so they can correct you before anything is written. No jargon. If a question could be read two ways, ask the simpler version.

**Question design matters.** Ask open questions that do not hint at the answer you expect. "What do you want someone to know about you in one line?" gets a real answer. "You're a seasoned expert who helps clients win, right?" puts inflated words in their mouth that then leak into the bio. Keep every question neutral, and write the bio in your own clean words, never lifted from a template and never dressed up beyond what they actually told you.

**The honesty rule that governs this whole skill:** never invent a credential, a number, a result, a title, or a client. A bio that overstates is worse than a plain one, because the first time a reader checks, trust is gone. If an answer is thin, write the honest short version and mark what would strengthen it; do not manufacture proof to fill the space.

**First, read what already exists.** Before the opening, check three files:
1. If `business/founder-bio.md` already exists, read it. This is a refresh, not a blank start. Acknowledge what is there, carry forward any hand-written line the interview does not touch, and confirm before you overwrite.
2. If `business/canvas.md` exists, read it. Pull what you do, who you serve, and your value from it as a starting draft, so you confirm rather than ask cold.
3. If `business/brand/voice.md` exists, read it before writing a single word of the bio. It carries how the operator sounds; the bio must match it. If it does not exist, lean on the voice you hear in their interview answers.

**If a `skip-to` word was given** (the argument; if your tool does not fill it in, use what the person asked for), jump straight to that part (`basics`, `what`, `credibility`, or `human`) and skip the opening. Otherwise open with the short framing below, then run all four parts in order.

---

## Opening / What you are building

Before the first question, give the operator a brief, plain picture of what this produces. Keep it to a few lines, not a lecture. Say it in your own warm words, covering about this much:

- This is a bio of you, the person behind the business, not a write-up of the business itself. By the end you will have three lengths of it.
- You will end up with three bios, not one: a single line, a short paragraph, and a longer paragraph. Different places need different lengths, and writing all three at once keeps them consistent.
- It will sound like you, because it reads your voice guide and your own answers, not a generic template.
- It will be honest. It uses only what you actually tell it; it never inflates a background or invents a result. Wherever something is thin, it marks the spot to strengthen rather than papering over it.

Close the framing with a plain transition: a few questions, in small batches, and at the end they get three bios of themselves they own. Then begin Part 1.

---

## Part 1 / Basics

The goal is the spine of every version: your name, and what you call yourself.

Ask, in one batch:

1. "What is your name as you want it to read here? This is your own bio, so it is usually your personal name; add the business name only if a reader needs it for context."
2. "What do you call yourself, your role or title, in the words you actually use? If you have a few hats, name the one that matters most here."

Reflect back the name and role in a line and let them adjust. People often have a more honest title than the one they think they should use; take the honest one.

**Feeds:** the opening of all three bios.

---

## Part 2 / What you do, and who for

The goal is the heart of the bio: what you do and the people you do it for.

**If `business/canvas.md` exists**, draft this from it first (the Problem, Customer, Solution, and Value boxes), then ask them to confirm or sharpen rather than asking cold:

1. "Here is how your canvas describes what you do and who you do it for: [reflect it back in a line or two]. Does that hold for a bio, or would you say it differently when introducing yourself?"

**If there is no canvas**, ask plainly, in one batch:

1. "In one plain line, what do you do? The way you would say it to someone at a dinner, not the way a brochure would."
2. "Who do you do it for? The kind of person or business that is the best fit for what you offer."

Either way, reflect it back and let them sharpen. The line they land on here is the load-bearing sentence of the whole bio.

**Feeds:** the core of all three bios; the one-liner is mostly this.

---

## Part 3 / Credibility worth including

The goal is the proof that earns trust, kept honest and kept to what matters.

Ask, in one batch:

1. "What is worth a reader knowing that makes you credible at this? It might be a background, years in a field, a kind of result you have produced, a place you have worked, something you built, or who you have done it for."
2. "Of those, which one or two would actually matter to the person reading this bio? A bio is short; we want the proof that lands, not a full resume."

Press gently for specifics, and just as gently against inflation. If they offer a number or a named result, take it as they give it and do not round it up. If they have little formal proof yet, that is common and fine; say so plainly and lean the bio on what they do and who for, rather than borrowing credibility they have not earned. Note the spot as worth strengthening later.

**Feeds:** the short bio (one strong proof point) and the longer bio (one or two).

---

## Part 4 / The human detail

The goal is the line that makes it sound like a person and not a placeholder.

Ask, in one batch:

1. "What is one true thing about you that makes this feel like you and not a generic bio? It could be why you do this work, how you came to it, a way you see the problem that others do not, or something real from outside the work. One honest detail is plenty."

This is the line readers actually remember. Keep it real and keep it theirs; a single genuine detail beats a list of adjectives. If they are stuck, offer the gentle prompt of "what got you into this in the first place," which usually unlocks it. If they would rather keep it strictly professional, that is fine too; do not force a personal note that is not them.

**Feeds:** mostly the longer bio, and the warmth of the short one.

---

## Part 5 / Write the three bios, then the honest edge, then confirm

1. **Write `business/founder-bio.md`.** Create the `business/` folder if it is missing. Produce all three lengths from their answers, in their voice (matched to `business/brand/voice.md` if it exists), using only what they told you. Run each version against the standards below before you save it. Where an answer was thin, write the honest version and add a short `> Worth strengthening:` note saying what would sharpen it; never invent a credential or a number to fill a gap. If this was a refresh, carry forward any hand-written line the interview did not touch. Use this structure:

```markdown
# Founder bio: [their name]

**Last built:** YYYY-MM-DD
*A first-pass founder bio in three lengths, built from a short interview. Yours to edit by hand any time.*

## One-liner
[a single clean line: who they are and what they do]

## Short bio (~50 words)
[one paragraph: who, what, who for, and one strong proof point, in their voice]

## Longer bio (~150 words)
[a fuller paragraph or two: the above, plus one or two credibility points and the human detail]

## What makes this sharper
[written per step 3 below]
```

2. **Confirm.** Show them the three versions and where the file is. Invite edits. Remind them it is theirs and that running this skill again refreshes it. If any `> Worth strengthening:` notes are in there, point them out plainly so they know which spots are thin and why.

3. **Write the honest edge into the file and say it plainly.** End the bio file with a short **"What makes this sharper"** section, and say the same thing out loud to them. Name, without false completeness, what a single pass cannot settle:
   - **Strategic positioning.** This bio describes what you do; it does not work out how you stand apart in a crowded field, or which angle to lead with for which audience. That is a sharper, separate question.
   - **A full founder dossier.** A deep, sourced account of your story, your results, and your proof, the kind a long profile or an investor page needs, goes well beyond what one short interview can build.

   Then point softly, in plain language, at where each gets sharper using what ships in this workspace:
   - `offer-builder` (revenue pack, turned on with `python3 scripts/kit.py pack on revenue`; its package-and-position work) to sharpen how you position what you do, and `business-canvas` if you have not yet mapped the model the bio speaks from.
   - The community (see `docs/going-further.md`) for a researched, pressure-tested founder story rather than a first-pass bio.

   Frame it honestly: "This is a real, usable bio, and here is what makes it sharper." Never "the free one is incomplete," never a wall in front of the next step. It is a real artifact that points at how to go deeper, not a teaser.

4. **Close.** One plain line: this bio is now something the rest of the system can draw on when it writes as you, and the more honestly you filled it in, the better it reads. Point them at `docs/methodology.md` for the four levels.

---

## Standards every version must pass

Before saving, check each of the three bios against these. They are the same quality bar the rest of this workspace holds content to.

- **Honest, always.** No invented credential, number, title, result, or client. Only what the operator gave you, at the size they gave it.
- **Their voice.** Matches `business/brand/voice.md` if it exists, otherwise the voice you heard in their answers. Not generic, not inflated, not a brochure.
- **No AI tells.** None of: delve, tapestry, realm, unleash, seamless, robust, leverage, harness, game-changer, elevate, dive in. No em dashes, and no double hyphens standing in for them in the prose.
- **Right length.** The one-liner is one line. The short bio lands near fifty words. The longer bio lands near a hundred and fifty. Close to those, not exact to the word.
- **Person, consistent.** Written in the person the operator uses elsewhere (first person "I" or third person by name). Match the voice guide; do not mix the two within a version.

---

## Notes

- This is safe to run as many times as they like. Re-running refreshes the founder bio; always read the existing `business/founder-bio.md` first and confirm before overwriting, so hand edits are not lost.
- The founder bio sits downstream of the canvas and the voice guide. If both exist, this skill should feel like it already half-knows the answers; lean on them so the interview is short. If neither exists, the bio still gets built, just with a couple more questions.
- Only ever point at tools that actually ship in this workspace: `offer-builder` (revenue pack), `business-canvas`, and the writing pack's skills. Do not invent tools or external services. This skill needs no API keys and nothing to sign up for.
- Keep all three versions consistent with each other. They are the same person at three lengths, not three different introductions; a fact in the long one should not contradict the short one.
