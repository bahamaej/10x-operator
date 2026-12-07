---
name: setup
description: The first run on a fresh copy, about fifteen minutes. Places the person on the four levels of AI use, interviews them for their business profile, voice and contact details, offers the packs that fit what they said, then does one real piece of their own work and saves it. Use when the profile still carries its not-set-up marker, or when the person says "run the setup skill", "set this up for me" or wants to redo part of their profile.
argument-hint: "[optional part to redo: levels | profile | voice | contact | packs | work]"
---

# Setup

The one thing to run first on a fresh copy. It takes about fifteen minutes and ends with two things: a business profile the system reads at the start of every session, and one real piece of the person's own work, finished and saved.

You (the assistant) run the interview, write the answers into the person's own files, and do the piece of work with them. Any tool that reads this file can run it: the person may have typed `/setup`, or said "run the setup skill" in plain words. Treat both the same.

## The files setup writes, and the ones it never writes

Setup writes only the person's own files:

- `business/profile.md` (and removes its first line, the `kit:not-set-up-yet` marker)
- `business/brand/voice.md` and `business/brand/contact.md`, and `business/brand/billing.md` only if they ask for it
- new files under `business/` and `knowledge/`, including the piece of work and `knowledge/setup-summary.md`
- `kit/state.json`, only through `scripts/kit.py` when a pack is turned on

Setup never writes `AGENTS.md`, `CLAUDE.md` or `.claude/settings.json`, and never edits anything under `.claude/`, `docs/`, `templates/`, `packs/` or `scripts/`. Those belong to the kit and are replaced by updates. Everything about the person goes in their profile.

## Before you start

1. Read `business/profile.md`.
   - If its first line is the comment `kit:not-set-up-yet`, this is a first run. Go through every part in order.
   - If the marker is gone, setup ran before. Show the person what the profile says now, in a few lines, and ask which part they want to redo. Change only that part. Never overwrite their words without showing them the change first.
2. If the request named a part (levels, profile, voice, contact, packs, work), go straight to it. If no text came with the request, do not ask about parts on a first run; start at Part 1.
3. Read `business/brand/voice.md` and `business/brand/contact.md` so you know which spots are still placeholders.

**Tone for the whole of setup:** warm, plain, unhurried. Ask a few questions at a time, never a wall of them. After each answer, say back what you heard in one sentence so they can correct you before anything is written. Ask open questions that do not hint at an answer: "How would a regular customer describe what you do?" gets a real answer; "You help busy professionals save time, right?" puts your words in their mouth, and those words end up in their files.

---

**Approval boxes, once, at the start.** Before your first question, tell them in two or three plain sentences: Claude Code will show boxes asking to approve commands while setup writes their files; the ones that work inside this folder are routine; if one would send, spend, delete or reach outside the folder, read it first; and they can always pick No and ask what a command does. Point to "the approval boxes" in `docs/start-here/05-first-session.md` for more. Say it once, not before every box.

## Part 1 / Where you are on the four levels

People use AI at one of four levels. Place the person in two or three questions, then tell them in one line where they are and what setup moves them to.

The levels (the full page is `docs/methodology.md`):

1. **Chatbot.** You ask, it answers, nothing is kept. Every chat starts from zero.
2. **Assistant.** It knows you, through saved instructions, projects or memory in the app.
3. **Workspace.** Your business lives in files it reads and writes. Work done today is there tomorrow.
4. **Operating system.** Skills, checks and routines run the work the same way each time.

Extensions (packs of skills, connections to other tools) sit on top of any level, and are most useful at the fourth.

Ask, in one batch:

1. "Which AI tools do you use today, and what for?"
2. "Have you saved anything in them: custom instructions, a project with your files in it, or memory it keeps about you?"
3. Only if the first two leave it unclear: "Has an AI tool ever worked directly in a folder of your files, or run the same set of steps for you each time?"

Place them by the highest level they use regularly. Then say it in one line, for example: "You are at level 2: your assistant knows you, but your business lives in your head and in chats. Setup moves you to level 3, your business in files this system reads and writes, with the level 4 parts (skills and checks) ready to use on it."

Keep this short. It is orientation, not a lesson.

---

## Optional head start: read what already exists

Before the interview, offer a shortcut:

> "If you have a website, an About page, a LinkedIn profile, or a document that describes your business (a proposal, a one-pager, a pitch), I can read it first and then just confirm what I picked up, instead of asking you everything cold. Optional. We can also just talk it through."

If Part 1 showed that another AI tool already knows their business (level 2 or higher, or they say they have talked to one about the business a lot), add: "Or, since <their tool> already knows your business, I can give you one prompt to run there and you paste the answer back."

- **A web page:** read it with whatever web-reading tool you have. Read only the page they gave, and an obvious About or Services page linked from it. If it needs a login, will not load, or you have no web tool, say so and ask them to paste the text instead.
- **A LinkedIn profile, or any page they sign in to:** a plain web fetch gets little, because it is not signed in as them. If your tool has their own signed-in browser connected (Claude in Chrome in Claude Code, the browser extension in the ChatGPT app for Codex), open the page there and read it. If not, offer the page `docs/start-here/connect-your-browser.md` for later, and for now ask them to paste their headline, About section and the experience lines that describe this business. Only read; do nothing else on their accounts.
- **Another AI tool:** run the `import-from-ai` skill, then come back here. It writes only the lines they approve; in Part 2, ask only about what it left empty or unclear.
- **A document:** ask them to put it in this folder (anywhere under `business/` is fine) or paste its text. Read it.
- **Pull only what the source supports:** business name, what they do, who they serve, what they sell, how they sound, contact details. Do not infer beyond it or pad it.
- **Show it back as a draft to confirm, never as settled fact.** "Here is what I got. Right, or fix it?" Nothing from the source is written until they confirm it. What the source did not cover stays a normal question.

The same holds for a copy that is already partly filled in (an earlier run, a teammate's setup): show what is there and let them correct it. They are the source of truth about their own business.

---

## Part 2 / The business profile

The goal is `business/profile.md`. It has these sections: Who I am, The business, Who we serve, What we sell, How I like to work, Spending line, Standing instructions. Keep each to a few lines; this page loads in every session.

Ask in small batches.

**Batch A, who and what:**

1. "What is your name, and your role in the business?"
2. "What is the business called, and what is it for? If it is just you, your own name is fine."
3. "Who do you serve? Describe the person or company that is the best fit."
4. "What do you sell? One plain line per offer, the way a customer would hear it."

**Batch B, how you work:**

5. "How do you like to be spoken to, and what do you want asked before it is done?"
6. "Nothing you have set up so far costs extra. Later you may connect a service that charges each time it is used, such as a tool that looks up business listings. Is there a dollar amount one such use can cost before I check with you first? Most people say 'ask me every time', and that is a fine answer."
7. "Anything that is always or never true for this business? For example, a client you never name in public, or a claim you never make. Give me the reason too, if there is one."

**Batch C, contact and this week:**

8. "What email should customers use to reach you? A phone number, booking link or website too, only if you want them in drafts."
9. "What do you need to get done this week? An email, a proposal, a post, a note to a client, anything with words in it."

Keep the answer to question 9. It decides the piece of work in Part 5 and helps pick packs in Part 4.

**Where each answer goes:**

| Answer | File and section |
|---|---|
| 1 | `business/profile.md`, Who I am |
| 2 | `business/profile.md`, The business |
| 3 | `business/profile.md`, Who we serve |
| 4 | `business/profile.md`, What we sell |
| 5 | `business/profile.md`, How I like to work |
| 6 | `business/profile.md`, Spending line. If they gave no amount, write "Ask before every paid call." |
| 7 | `business/profile.md`, Standing instructions, one line each with its reason |
| 8 | `business/brand/contact.md`. Fill only what they gave. Leave every other placeholder as it is. Never take an email from the logged-in account or the computer's user name |

If an answer runs long (a detailed customer description, a full offer list), write the short version in the profile and the long version in its own file under `business/` (for example `business/customer-profile.md`), then point to it from the profile.

---

## Part 3 / Voice

The goal is `business/brand/voice.md`, which every writing skill reads before it drafts. Keep this part to one batch; `brand-voice` goes deeper later if they want.

1. "Three words for how you sound to your audience. What does each look like in something you would write?"
2. "Do you write as 'I', as 'we', or speaking straight to 'you'? More casual or more formal?"
3. "One thing you always do when you write, and one thing you never do. Any words you cannot stand?"
4. "Could you paste a few sentences you actually wrote? Or say a few lines the way you would say them out loud, and I will write them down."

The sample in question 4 teaches the system more than any list of adjectives. Ask for it gently. If they skip it, leave that spot as a placeholder and say it is worth filling later.

Fill the matching sections of `business/brand/voice.md` (who you are, voice in three words, how you sound, do, don't, words and phrases, example). Use their words; clean them lightly at most.

**Billing.** Only if they send invoices and want the invoice skill later, offer to fill `business/brand/billing.md` now or leave it for when they first invoice. Bank details are theirs to type; never guess one.

---

## Write the files, then check them

1. Write `business/profile.md`: replace each section's italic placeholder line with their answer, keep the headings, and delete the first line (`<!-- kit:not-set-up-yet ... -->`).
2. Write `business/brand/voice.md` and `business/brand/contact.md` as above. Do not invent anything they did not say. If an answer was thin, write what you have and tell them which spot is worth filling in later.
3. Read the profile back. Confirm the marker line is gone and every section holds their words, not a placeholder.
4. Show them, briefly, what went into each file. Invite edits. These are their files; they can change them by hand any time.

---

## Part 4 / Packs that fit what they said

Packs are groups of skills that are off until the person turns one on. Before the first offer, tell the person in a sentence what these are: a skill is a saved set of steps for one kind of work (writing a proposal, sending an invoice) that you follow when they ask for it; a pack is a group of skills they can turn on or off. Do not show them as a menu. Offer only the ones that match what they told you, one line each on why, and turn on none without a yes.

| Pack | Offer it when they said they |
|---|---|
| `writing` | write things other people read: emails, posts, proposals, pages, newsletters |
| `revenue` | sell to clients: find leads, write proposals, follow up, run sales calls, send invoices |
| `thinking` | are weighing a hard decision, stuck on a problem, negotiating or persuading |
| `planning` | have a bigger build with several parts, or want an outside read on a decision |

Show the current state with:

```
python3 scripts/kit.py pack list
```

On Windows the command starts with `python` or `py` instead of `python3`. Say this once, the first time you show a command.

On a yes, turn the pack on:

```
python3 scripts/kit.py pack on <name>
```

Run it yourself if your tool can run commands; otherwise ask the person to paste it into their terminal from this folder. The command prints one line per skill it added. If a new skill does not show up in this session, it will in the next one. A pack can be turned off later with `pack off <name>`.

---

## Part 5 / One real piece of their work

Setup ends with something they needed anyway, not a demo. Use their answer to question 9.

1. **Pick one piece** that can be finished in about fifteen minutes: an email, a proposal outline, a post, a note to a client. If they named several, ask which matters most this week. If they named nothing, suggest two that fit their business and let them pick.
2. **Gather what it needs.** Ask the two or three facts the piece depends on (who it is for, what it must say, any deadline or number). Read `business/profile.md`, `business/brand/voice.md` and `business/brand/contact.md`.
3. **Write it.** Draft it in their voice. Anything you do not know (a price, a date, a name) stays a visible blank like `[date]`; never invent a fact, a result or a client. If the writing pack is on and the piece is long or goes to a client, you can run it through `writing-memo` instead; for a short piece, drafting it directly is fine.
4. **Save it to its home**, with a dated file name:
   - a post or general writing: `business/content/YYYY-MM-DD_<short-name>.md`
   - anything for one client: `business/clients/<client-name>/YYYY-MM-DD_<short-name>.md`
   - a proposal or plan for a project: `business/projects/<project-name>/YYYY-MM-DD_<short-name>.md`
   Create the folder if it is missing.
5. **Show it.** Paste the text in the conversation and give the file path. Then say where that is on their computer: the folder's full location from the top of the drive, and how to open it in Finder on a Mac or File Explorer on Windows. A file ending in `.md` is plain text; any text app opens it, and Word opens it if they choose All Files. Ask what to change, and make the changes.
6. **It is a draft.** Nothing is sent, posted or shared. They send it themselves when it is right.

---

## Close: the summary file and where they are now

Write `knowledge/setup-summary.md` from this session only; invent nothing:

- `# Your system, set up for <business or name>`
- **Where you started and where you are now:** the level from Part 1, and the level they are at now (a workspace, with the operating system parts ready).
- **What you told it:** a few plain lines on who they are, what they sell, who they serve, and their voice in brief.
- **What was written:** each file setup wrote or changed, one line each, plus any spot left to fill later.
- **Packs turned on:** names, or "none yet" and how to turn one on.
- **What you need this week:** their answer to question 9, in their words.
- **Your first piece of work:** its file path and one line on what it is.
- **Your system from here:** one line that setup is the seed and the system grows as they use it, then the module list from `docs/going-further.md` (module name and one line each), with module 0 marked done.
- **Next:** module 1, Know your business: the `personalize` skill, 30 to 45 minutes, in one sitting or in short ones. If something in their week is more urgent (a lead to answer, a proposal due), name that first and module 1 after it.

Then tell them, in a short message:

- where they are now on the four levels, in one line
- the files that now hold their business, and the path of the piece of work
- that the summary is at `knowledge/setup-summary.md`, theirs to keep or edit
- that setup is the seed and the system grows as they use it: the summary lists the modules that build out the rest, and module 1 (the `personalize` skill) is next. Any time, "what's next?" or the `checkup` skill names the next module
- how to stop and come back: they can close the session any time; next time they open the tool in this folder, the system reads their profile and picks up from there. If their tool does not do that on its own, they can say "read my profile and the newest handoff" at the start.

## Notes

- Safe to run again. On a re-run, read every file first, show what is there, and change only what they ask for.
- Point only at things that exist in this folder: core skills under `.claude/skills/`, pack skills once their pack is on, and the `web-researcher` agent. Do not invent tools.
- Nothing in setup sends a message, spends money or posts anything.
