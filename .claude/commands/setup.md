---
description: One-time friendly onboarding interview that fills in your CLAUDE.md and brand voice from a short conversation
arguments:
  - name: skip-to
    description: "Optional. Jump to a part: identity, business, voice, or wins. Default runs the whole flow."
    required: false
---

# /setup

Welcome. This is the one thing to run first on a fresh copy of your operating system.

`/setup` is a short, friendly conversation. You answer a handful of plain questions about your business, and this command writes your answers into the two files the whole system reads every time it works for you:

- `CLAUDE.md`, which carries your identity, mission, and the few facts an agent needs in every session.
- `business/brand/voice.md`, which carries your full voice guide, so content comes out sounding like you and not like generic AI.

Both files ship with `[CUSTOMIZE]` markers. Your job here is to replace those markers with real answers. Nothing you say is locked in. These are your files; you can edit them by hand any time after.

In the P.H.A. methodology (Personalization, Hub, Automation; `docs/methodology.md`), this is **Personalization**: making the system yours before anything else. It is the foundation everything else stands on. Take the questions slowly. The wording of your answers ends up in the voice guide, so answer in your own words rather than the words you think sound impressive.

---

## How to run this

You (the assistant running this command) interview the operator, then write their answers into the two files. Follow the flow below.

**Tone for the whole interview:** warm, plain, unhurried. One small batch of questions at a time, not a wall of them. After each answer, reflect back what you heard in a sentence so they can correct you before you write anything. Never use jargon. If a question could be read two ways, ask the simpler version.

**Question design matters.** Ask open questions that do not hint at the answer you expect. "How would a regular customer describe what you do?" gets a real answer. "You help busy professionals save time, right?" puts words in their mouth that then leak into their voice guide. Keep your questions neutral.

If `skip-to` was passed, jump to that part. Otherwise run all four parts in order.

---

## Part 1 / Identity

The goal is the top of `CLAUDE.md`: who the system works for, who runs it, and what it is for.

Ask, in one batch:

1. "What is your business or brand called? If it is just you, your own name is fine."
2. "What is your name, and what is your role in it?"
3. "In a sentence or two, what is this business for, and who is it for?"

Reflect back the mission in your own words and let them adjust it. People often sharpen it on the second pass.

**Writes to `CLAUDE.md`:**
- Identity line: business/brand name and the operator's name + role.
- Mission line: the one-or-two-sentence purpose.

---

## Part 2 / Business context

The goal is the `Business Context` block in `CLAUDE.md`: the few lines an agent should have in front of it in every single session.

Ask, in one batch:

1. "What do you actually sell or offer? One plain line, the way a customer would hear it."
2. "Who do you serve? Describe the person or company that is the best fit for what you do."
3. "Is there anything the system should never do without checking with you first? For example, sending anything to a client, or spending money."

The third question matters more than it looks. Their answer becomes a real boundary the system respects. The file already ships with sensible defaults (no external messages without approval, no fabricated data, keep each client's work separate). Add whatever they name on top of those; do not remove the defaults.

**Writes to `CLAUDE.md`:**
- "What we do" line.
- "Who we serve" line.
- Any operator-specific constraints appended to the `Key constraints` line (keep the shipped defaults).

---

## Part 3 / Voice

This is the longest part and the one worth slowing down for. The goal is the full `business/brand/voice.md` file. The richer and more honest these answers, the more every future draft sounds like the operator.

Ask in two small batches so it does not feel like a quiz.

**Batch A, the feel:**
1. "If three words had to describe how you sound to your audience, what would they be? And what does each one actually look like in something you would write?"
2. "Are you more casual or more formal? More calm or more high-energy? Short and punchy, or longer and considered?"
3. "Do you write as 'I', as 'we', or speaking straight to 'you'?"

**Batch B, the specifics:**
4. "Name one thing you always do in your writing, and one thing you never do."
5. "Are there words or phrases that sound like you? And any that you can't stand and want kept out? Many people ban the obvious AI tells here, like delve, unleash, seamless, robust."
6. "Could you paste a few sentences you actually wrote, in your real voice? Or just say a few lines the way you'd say them out loud, and I'll write them down."

That last one is the single most valuable answer in the whole interview. A real writing sample teaches the system more than any list of adjectives. Press gently for it.

**Writes to `business/brand/voice.md`:**
- Title (brand or operator name).
- "Who you are" paragraph (built from Part 1 + Part 2 answers, in their voice).
- "Voice in three words" with the meaning of each, from Batch A question 1.
- "How you sound" table (formality, energy, sentence length, person) from Batch A questions 2–3.
- "Do" and "Don't" lists from Batch B question 4.
- "Words and phrases" use/avoid lists from Batch B question 5.
- "Example" passage from Batch B question 6 (their real words, lightly cleaned at most).

---

## Part 4 / Write the files, then propose three first wins

1. **Write both files.** Replace every `[CUSTOMIZE]` marker in `CLAUDE.md` and `business/brand/voice.md` with the operator's answers. Leave the rest of each file's structure intact. Do not invent details they did not give you; if an answer was thin, write what you have and tell them which spot is worth filling in later by hand.

2. **Confirm.** Show them, briefly, what you wrote into each file and where. Invite edits.

3. **Propose three first wins.** End by suggesting three small, concrete first tasks they can do right now with the system, each using something that ships in this workspace. Frame them as an invitation, not an assignment. Pick three that fit what they told you about their business. Good options to choose from:

   - **Draft your first piece in your own voice.** "Want to try the `content-writer` agent on a short post or email? It reads the voice guide we just built, so it should already sound like you."
   - **Capture your first decision.** "Made a real call about the business lately? Run `/decide` to record it and the reasoning. It is the first entry in the part of the system that remembers things for you."
   - **Research something you've been meaning to look into.** "Point the `web-researcher` agent at a question about your market or a competitor. It reads the public web and summarizes what it finds."
   - **Turn an idea into a brief.** "Have a piece of content in mind? `brief-generation` turns a topic into a clear brief, then `content-writer` can draft from it."
   - **Spec out something you want to build.** "Thinking about a new offer or tool? `/new-prd` runs a short interview and turns the idea into a real plan before you build it."
   - **Capture a lesson from a past mistake.** "Something that went wrong recently and you don't want repeated? `/capture-lesson` records it so it surfaces before you hit the same wall again."

   Close by pointing them at the methodology: "That's Personalization done, the first move in P.H.A. From here you build your Hub (one home for your work and what the system learns) and add Automation (handing repeatable work to skills and agents). `docs/methodology.md` walks through all three. The more you use the system, the more it already knows when you sit down."

---

## Notes

- This is meant to be run once on a fresh clone, but it is safe to run again any time the operator wants to redo a part. Use `skip-to` to jump straight to identity, business, voice, or wins.
- Only ever propose first wins that point at components actually present in this workspace. The agents (`business-advisor`, `content-writer`, `web-researcher`), the skills (`content-drafting`, `brief-generation`, `new-prd`, and the rest under `.claude/skills/`), and the commands (`/decide`, `/capture-lesson`, `/interview`) are the real shipping surface. Do not invent tools.
