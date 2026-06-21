---
name: setup
description: One-time friendly onboarding interview that fills in your CLAUDE.md and brand voice from a short conversation
argument-hint: "[skip-to: identity|business|voice|wins]"
user-invocable: true
disable-model-invocation: true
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

If `skip-to` was passed, jump straight to that part and skip the opening walkthrough below. Otherwise open with the walkthrough, then run all four parts in order.

---

## Opening / The system you're about to make yours

Before the first question, give the operator a brief, friendly tour of what they are personalizing. Keep it to a short pass, not a lecture. The point is that they meet the parts by name once, so the interview feels like it is filling in a system they can already picture. Say it in your own warm words, covering these parts at about one line each:

- **Agents** are teammates that each do a kind of work: `business-advisor` for strategy and hard calls, `content-writer` for drafting in their voice, `web-researcher` for reading and summarizing the public web.
- **Skills** are repeatable capabilities the system reaches for, like `decision-toolkit` for a hard call, `offer-builder` and `validate-it` from the operator library, and content skills like `content-drafting` and `brief-generation`. Some you run by name when you want them: `/setup` to personalize, `/interview` to be asked good questions, `/capture-lesson` to save a lesson.
- **Rules** are the guardrails that keep it safe: it asks before sending anything out, researches external code before wiring it in, and keeps each piece of work separate.
- **The knowledge layer** is the part that remembers: captured decisions, lessons, and handoffs in files they own, so the system gets smarter the more they use it.
- **The methodology** is **P.H.A.** (Personalization, Hub, Automation), the spine it is all organized around. This interview is the first move, Personalization.

Close the walkthrough with a plain transition: the questions that follow personalize it to you.

---

## Optional head start: read what already exists

Before Part 1, offer the operator a shortcut — most people would rather confirm than type from scratch:

> "Quick shortcut before we start: do you have a website, an About page, or another public page that describes your business? Paste the link and I'll read it first, then I'll just confirm what I picked up instead of asking you everything cold. Totally optional — if you'd rather just talk it through, that's fine too."

If they paste a URL:

1. **Read it** with `WebFetch` (a public page; if it needs a login or won't load, say so plainly and fall back to the normal questions). Read only the page they gave (and an obvious About/Services link from it) — do not crawl the wider web.
2. **Pull only what the page actually supports:** business name, what they do, who they serve, how they sound, contact details. Do not infer beyond the page or pad it with generic filler.
3. **Present it back as a draft to confirm, never as settled fact.** Show the handful of things you picked up, each as "here's what I got — right, or fix it?". The operator edits or confirms each. Anything the page did not cover stays a normal question. **Nothing is written from the page until they confirm it.**
4. Then run the Parts below in *confirm mode*: for anything the ingest already filled and they confirmed, reflect it back for a final ok rather than asking cold; only ask in full for what is still missing or thin.

**This same "confirm, do not assume" rule holds for any pre-filled repo.** If the workspace was handed over already partly personalized (a pre-configured copy, an earlier run, a teammate's setup), treat what is there as a draft the operator owns: show it, invite corrections, and never silently overwrite or silently accept it. The operator is always the source of truth about their own business.

---

## Part 1 / Identity

The goal is the top of `CLAUDE.md`: who the system works for, who runs it, and what it is for.

Ask, in one batch:

1. "What is your business or brand called? If it is just you, your own name is fine."
2. "What is your name, and what is your role in it?"
3. "In a sentence or two, what is this business for, and who is it for?"
4. "What email should customers use to reach you? (And, if you want them in your drafts, a phone number or a booking link — otherwise just the email is fine.)"

Reflect back the mission in your own words and let them adjust it. People often sharpen it on the second pass.

**Writes to `CLAUDE.md`:**
- Identity line: business/brand name and the operator's name + role.
- Mission line: the one-or-two-sentence purpose.

**Writes to `business/brand/contact.md`:**
- Fill the name, business name, and email from their answers; add phone / booking link / website only if they gave them. Leave anything they did not give as its `[CUSTOMIZE]` placeholder — do not guess, and never fill the email from the logged-in account or machine user. This is the file every content and proposal skill reads so a draft never ships the wrong contact detail; if it stays blank, drafts just leave a clear `[your email]` blank for them.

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

## Part 4 / Write the files, propose three first wins, then write the summary

1. **Write both files.** Replace every `[CUSTOMIZE]` marker in `CLAUDE.md` and `business/brand/voice.md` with the operator's answers. Leave the rest of each file's structure intact. Do not invent details they did not give you; if an answer was thin, write what you have and tell them which spot is worth filling in later by hand. Once the markers are filled, remove the `> **First run?** Run /setup ...` banner line near the top of `CLAUDE.md` (or rewrite it to a one-line note that setup is done) so a personalized system no longer greets them as a fresh one.

2. **Confirm.** Show them, briefly, what you wrote into each file and where. Invite edits.

3. **Propose three first wins.** End by suggesting three small, concrete first tasks they can do right now with the system, each using something that ships in this workspace. Frame them as an invitation, not an assignment. Pick three that fit what they told you about their business. Good options to choose from:

   - **Draft your first piece in your own voice.** "Want to try the `content-writer` agent on a short post or email? It reads the voice guide we just built, so it should already sound like you."
   - **Capture your first decision.** "Made a real call about the business lately? Run the `decision-toolkit` skill to record it and the reasoning. It is the first entry in the part of the system that remembers things for you."
   - **Research something you've been meaning to look into.** "Point the `web-researcher` agent at a question about your market or a competitor. It reads the public web and summarizes what it finds."
   - **Turn an idea into a brief.** "Have a piece of content in mind? `brief-generation` turns a topic into a clear brief, then `content-writer` can draft from it."
   - **Spec out something you want to build.** "Thinking about a new offer or tool? `/new-prd` runs a short interview and turns the idea into a real plan before you build it."
   - **Capture a lesson from a past mistake.** "Something that went wrong recently and you don't want repeated? `/capture-lesson` records it so it surfaces before you hit the same wall again."

   Close by pointing them at the methodology: "That's Personalization done, the first move in P.H.A. From here you build your Hub (one home for your work and what the system learns) and add Automation (handing repeatable work to skills and agents). `docs/methodology.md` walks through all three. The more you use the system, the more it already knows when you sit down."

4. **Write `SETUP-SUMMARY.md` at the repo root.** This is the visible artifact the operator can open and keep, a snapshot of what they just made theirs. Build it entirely from their answers in this interview; invent nothing. If an answer was thin, reflect what they gave and note the spot is worth filling in later, the same way you did in the files. Write these sections, in this order:

   - **Title line:** `# Your system, set up for [their business or name]`, using the identity from Part 1.
   - **What you told it:** a short reflection of their identity, what they do, who they serve, and their voice in brief (the three words or the one-line feel), in plain sentences drawn from their answers.
   - **What got personalized:** a short list of what changed, so they can see it: the identity and mission lines and the business-context block in `CLAUDE.md`, the full voice guide in `business/brand/voice.md`, and any constraints they added. Name the `[CUSTOMIZE]` markers you filled.
   - **Your system, annotated for you:** the part-map written for them, not generic. For example: "Your `content-writer` now drafts in your voice," "Your `business-advisor` spars on your business and your boundaries," "Your `web-researcher` reads the public web for you," and "Your knowledge layer will remember the decisions and lessons you capture, so it gets smarter as you go." Keep each to a line.
   - **Your three first wins:** the three you proposed in step 3, as a short checklist (`- [ ]` items).
   - **Closing pointer:** one line sending them to `docs/methodology.md`, and the note that the system compounds the more they use it.

   Then tell them the file is written and that it is theirs: they can open it, edit it, or keep it as is, and re-running `/setup` refreshes it. Show them the path (`SETUP-SUMMARY.md` at the repo root).

---

## Notes

- This is meant to be run once on a fresh clone, but it is safe to run again any time the operator wants to redo a part. Use `skip-to` to jump straight to identity, business, voice, or wins.
- Only ever propose first wins that point at components actually present in this workspace. The agents (`business-advisor`, `content-writer`, `web-researcher`) and the skills (`content-drafting`, `brief-generation`, `new-prd`, `decision-toolkit`, and the rest under `.claude/skills/`, some run by name like `/interview` and `/capture-lesson`) are the real shipping surface. Do not invent tools.
