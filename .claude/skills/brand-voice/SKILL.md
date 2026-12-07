---
name: brand-voice
description: "Interviews you and writes a deep brand voice guide to business/brand/voice.md so everything written for you sounds like you. Use when building or deepening your brand voice, voice guide or tone of voice, capturing how you sound, the words that sound like you and the ones to ban, or making writing read like you wrote it instead of generic AI. Re-runnable."
license: MIT
argument-hint: "[skip-to: three-words|dials|tics|vocab|sample]"
---

# Brand voice

A focused, friendly interview that turns "how do you sound" into a real voice guide the rest of the system writes from. It captures the feel of your writing in your own words: the three words that describe your sound, the dials you write at, the one thing you always do and the one you never do, the words that sound like you and the ones to keep out, and a real sample of your voice on the page.

This is the deep, standalone version of the voice pass. The setup skill writes a thin first draft of `business/brand/voice.md` during onboarding; this skill takes that draft and deepens it, or builds a full one from scratch if setup was skipped. The output is the single file every writing task reads before it writes a word. When the writing pack is on, `writing-memo` hands it to the writer and `content-authenticity` checks drafts against it. The better this file, the less your content sounds like generic AI and the more it sounds like you.

On the four levels (`docs/methodology.md`), this is part of the **workspace** level: teaching the system your actual voice so everything it writes for you starts from your reality, not a default.

---

## When to Use

This skill should be used when:
- The operator wants to build or deepen their brand voice, voice guide, or tone of voice.
- Drafts are coming out sounding generic and the voice file needs to be richer.
- Setup wrote a thin `business/brand/voice.md` and it is time for the full pass.
- The voice profile needs to be filled in before writing work starts.
- The operator says things like "make it sound like me," "capture how I write," or "my voice guide is too thin."

## When NOT to Use

- Drafting or rewriting a specific piece of writing. That goes through the writing pack's `writing-memo` skill, which drafts from this file. The pack must be on: `python3 scripts/kit.py pack on writing`.
- Checking an existing draft for AI tells or off-voice phrasing. That is `content-authenticity`, also in the writing pack.
- First-time, end-to-end onboarding of the whole system. That is the setup skill, which writes a thin voice draft this skill later deepens.

---

## How to run this

You (the assistant running this skill) interview the operator, then deepen `business/brand/voice.md` with their answers. Follow the flow below.

**Tone for the whole interview:** warm, plain, unhurried. One small batch of questions at a time, never a wall of them. After each batch, reflect back what you heard in a sentence or two, in your own words, so they can correct you before anything is written. No jargon. If a question could be read two ways, ask the simpler version.

**Question design matters.** Ask open questions that do not hint at the answer you expect. "How would you describe the way you sound to someone who reads your work?" gets a real answer. "You sound warm and direct, right?" puts words in their mouth that then leak straight into the voice guide, which is the one place that does the most damage. Keep every question neutral.

**First, read what already exists.** Before the opening, read `business/brand/voice.md`. It almost always exists, because the kit ships a template and setup writes a thin version. Your job is to deepen it: carry forward everything already in the file. If a section already has a real answer, read it back to the operator and ask what they would add or sharpen, rather than asking cold as if the file were blank. Only sections still holding `[CUSTOMIZE]` markers are truly empty. Also read `business/profile.md` if it is filled in, so the "Who you are" paragraph stays consistent with what the operator already told the system, and you do not re-ask it.

**If a `skip-to` word was given**, jump straight to that part (`three-words`, `dials`, `tics`, `vocab`, or `sample`) and skip the opening. Otherwise open with the short framing below, then run all five parts in order.

---

## Opening / What you are building

Before the first question, give the operator a brief, plain picture of what a voice guide is and why it earns the time. Keep it to a few lines, not a lecture. Say it in your own warm words, covering about this much:

- A voice guide is a short, honest description of how you sound on the page: your words, your habits, the feel a reader gets.
- It is the one file every writing task here reads before it writes. Get it right and drafts start in your voice instead of needing a rewrite.
- This is a deeper pass than onboarding. You will go past adjectives into what your voice actually looks like in a real sentence, and you will end with a sample of your own writing, which teaches the system more than any list.

Close the framing with a plain transition: a handful of questions, in small batches, and at the end the voice guide is richer and still entirely theirs. Then begin Part 1.

---

## Part 1 / The three words and what they look like

The goal is the **Voice in three words** section: three words for how you sound, and what each one actually looks like in your writing. (skip-to: `three-words`)

Ask, in one batch:

1. "If three words had to describe how you sound to someone who reads your work, what would they be?"
2. "For each one, what does it actually look like in something you would write? Give me a real example, not a definition. If 'direct' is one of them, what does a direct sentence of yours look like?"

The second question is where the value is. An adjective alone teaches the system almost nothing; an adjective tied to a real sentence teaches it a lot. Ask for the example on each word. If they can only show one or two, capture what they give.

**Writes to the file:** the Voice in three words section, each word followed by a plain line of what it looks like in practice, in their words where they gave a sentence.

---

## Part 2 / The dials

The goal is the **How you sound** table: where you sit on a few simple dials. (skip-to: `dials`)

Ask, in one batch:

1. "Are you more casual or more formal?"
2. "More calm and measured, or more high-energy?"
3. "Short and punchy sentences, or longer and more considered?"
4. "Do you write as 'I', as 'we', or speaking straight to 'you'?"

Keep this quick; these are settings, not essays. If they say "it depends," ask what it depends on, since that itself is useful (for example, calm in long-form, punchy on social). Capture the nuance in a short line rather than forcing one answer.

**Writes to the file:** the How you sound table (Formality, Energy, Sentence length, Person), with any "it depends" nuance noted beside the setting.

---

## Part 3 / Your tics: one thing you always do, one you never do

The goal is the **Do** and **Don't** sections. (skip-to: `tics`)

Ask, in one batch:

1. "Name one thing you always do in your writing. A habit a reader could count on, like opening with the takeaway, or always using a concrete example."
2. "And one thing you never do. A line you will not cross, like no hype words, or never more than one exclamation point."

Start with one strong each; do not pad the lists. If more come naturally as they talk, capture them, but a short honest list beats a long invented one. If something they say maps better to a banned word than a habit, hold it for Part 4.

**Writes to the file:** the Do section and the Don't section, kept to what they actually named.

---

## Part 4 / Your words: the ones that sound like you, the ones to ban

The goal is the **Words and phrases** section: a use list and an avoid list. (skip-to: `vocab`)

Ask, in one batch:

1. "Are there words or phrases that sound like you? The ones a reader who knows your work would recognize."
2. "And any you can't stand and want kept out? This is the place to ban the obvious AI tells, words like delve, tapestry, realm, unleash, seamless, robust, leverage, harness, elevate, dive in. Add any of those you dislike, plus your own."

The avoid list does real work: with the writing pack on, `content-authenticity` checks drafts against banned words, so anything they name here gets caught automatically later. Offer the common AI tells as a starting point, but let them choose; do not force words onto their list they did not object to.

**Writes to the file:** the Words and phrases section, with a Use list and an Avoid list. Seed the Avoid list only with AI tells they actually endorsed banning.

---

## Part 5 / The sample: a few lines in your real voice

The goal is the **Example** section, and it is the single most valuable answer in this whole interview. (skip-to: `sample`)

Ask, in one batch:

1. "Could you paste a few sentences you actually wrote, in your real voice? An email, a post, a note, anything that sounds like you."
2. "If nothing is handy, just say a few lines the way you would say them out loud, about your work or to a customer, and I'll write them down."

A real sample teaches the system more than every adjective combined, because it shows rhythm, word choice, and habit all at once. When you have a sample, read it back and point out one or two patterns you notice in it (a short opener, a dry aside, a habit of one-line paragraphs), and confirm those patterns belong in the guide. Those observations sharpen the other sections too. If they cannot give a sample today, capture whatever lines they will say out loud.

**Writes to the file:** the Example section (their real words, lightly cleaned at most, never rewritten into a different voice), plus any patterns you spotted folded back into the Do or Words sections where they fit.

---

## Part 6 / Write the file

1. **Deepen `business/brand/voice.md`.** Read the existing file first if you have not already, and carry forward everything in it. Replace any remaining `[CUSTOMIZE]` markers with their answers, and enrich sections that were already filled rather than overwriting them. Keep the file's existing structure so the tools that read it keep working. The structure is:

```markdown
# Brand Voice: [their brand or name]

> This file defines how your business sounds. Every content workflow loads it before drafting, so the more honest and specific you make it, the more your drafts sound like you and not like generic AI.

## Who you are

[one short paragraph: what you do, who for, the relationship you want with your audience. Pull from business/profile.md if it already has this; do not re-ask.]

## Voice in three words

[word 1], [word 2], [word 3]. Then what each looks like in practice:

- **[word 1]:** [what it looks like in a real sentence of theirs]
- **[word 2]:** [...]
- **[word 3]:** [...]

## How you sound

| Dimension | Your setting |
|---|---|
| Formality | [casual to formal, with any nuance] |
| Energy | [calm to high-energy] |
| Sentence length | [short and punchy to longer and considered] |
| Person | ["I" / "we" / "you"] |

## Do

- [a thing they always do]

## Don't

- [a thing they never do]

## Words and phrases

- **Use:** [words that sound like them]
- **Avoid:** [words to ban, including the AI tells they endorsed]

## Example

A short passage in their real voice:

> [2-4 sentences in their own words, lightly cleaned at most]
```

2. **Report.** Say where the file is and, briefly, what went into each section.

3. **Point at what comes next**, using what ships in this workspace:
   - `content-authenticity` (writing pack, which must be on) checks any draft against this voice and catches the banned words and off-voice phrasing.
   - Running this skill again after they have written more deepens the guide.
   - The community (see `docs/going-further.md`) for pressure-testing a voice across a body of work.

4. **Close.** One plain line: this file is what every writing task reads before it writes, so the detail in it pays off in every draft from here on. Point them at `docs/methodology.md` for the four levels.

---

## Examples

**Input:** "build my brand voice"
**Expected:** Read the existing `business/brand/voice.md` (and `business/profile.md` for business context). Give the short opening framing. Run Parts 1 through 5 in small batches, reflecting each answer back. Ask for a real writing sample in Part 5. Deepen the file, carrying forward what was there, report, and close.

**Input:** "my voice guide is way too thin, help me flesh it out"
**Expected:** Same flow. Acknowledge what is already in the file, carry it forward, and deepen the thin and `[CUSTOMIZE]` sections rather than starting over.

**Input:** "just do the writing sample part of my voice guide"
**Expected:** Skip the opening and jump straight to Part 5, the writing sample, then write it into the Example section and fold any patterns spotted back into the relevant sections.

## Gotchas

- **Deepen, do not replace.** Setup and prior runs leave real content in `business/brand/voice.md`; carry forward every hand-written line.
- **The writing sample is the highest-value answer.** Offer the say-it-out-loud fallback when they have nothing written.
- **Keep the file structure stable.** The writing pack's `writing-memo` and `content-authenticity` read this file. Deepen the content inside the existing sections; do not rename or remove sections they depend on.
- **The Avoid list feeds a downstream check.** Words banned here are what `content-authenticity` (writing pack) catches later, so capture them precisely and only ban what the operator actually endorsed.

## Inspired by

A brand voice guide (sometimes called a tone-of-voice guide) is a standard practice in content strategy and brand writing; it is not original to this project and has no single owner. The contribution here is turning it into a repeatable interview you can sit down and run inside your own operating system, with output the rest of the system reads automatically. For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root.
