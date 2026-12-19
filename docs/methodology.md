# The four levels

There are four ways to work with an AI tool. Each one keeps more of your business than the one before it. This page says what each level is, how to tell which one you are on, and what moves you up. Extensions, the packs and connections you add on top, come at the end.

This kit is built to take you to levels 3 and 4. The setup skill starts by asking a few questions to place you, then moves you up in about fifteen minutes. Modules after setup build out the rest ([`going-further.md`](going-further.md)).

---

## Level 1: Chatbot

**What it is.** You open a chat, ask a question, get an answer, and close the tab. Nothing is kept. The next chat starts from zero, so you re-explain who you are and paste the same context every time.

**How to tell you are here.** You have no saved instructions, no projects and no memory turned on in your AI tool. You copy and paste your background into chats.

**What moves you up.** Tell the tool who you are once and have it keep that: saved instructions, a project with your files, or its memory feature.

---

## Level 2: Assistant

**What it is.** The tool knows you. Saved instructions, a project or its memory carry your name, your business and how you like to work into each chat.

**How to tell you are here.** You rarely re-explain yourself, but the work itself still lives somewhere else: in your documents, your inbox, your head. When a chat ends, what it made stays in the chat. What the tool knows about you lives inside that one app.

**What moves you up.** Give your business a home in files the AI reads and writes, so work done today is there tomorrow, in a folder you own.

---

## Level 3: Workspace

**What it is.** Your business lives in a folder of plain files: who you are, what you sell, who you serve, your voice, your clients, your drafts, what you decided and why. The AI works inside that folder. It reads the files before it works and saves what it makes back into them.

**How to tell you are here.** You can close the session and open a new one tomorrow, and the AI already knows your business and can find yesterday's work. You can open the files yourself and edit them. They are yours, and they work with more than one AI tool.

**What moves you up.** Notice the work you do the same way each time, and turn it into saved steps the system follows, with checks that catch mistakes before anything leaves the folder.

In this kit: `business/profile.md` is read at the start of every session. Your voice is in `business/brand/voice.md`. Your work goes in `business/`. What the system learns goes in `knowledge/`: a short memory index, decisions, lessons, and handoffs that say where work stopped.

---

## Level 4: Operating system

**What it is.** Skills, checks and routines run the work the same way each time. A skill is a saved set of steps for one kind of work: writing a brief, scoring a lead, capturing a lesson. Checks are the standing rules: what needs your yes before it happens, what gets verified before it reaches a client. Routines are what runs at the start and end of a session, such as loading your memory and writing a handoff.

**How to tell you are here.** When a familiar task comes up, you ask for the skill, not retype the instructions. Things that cannot be undone (a message sent, money spent, a post published) wait for you. Decisions and lessons are written down as you go, so the next session starts ahead of the last one.

**What moves you up.** Nothing; this is the top level. From here you keep it current: add a skill when a new kind of repeat work shows up (`build-skill`), keep a lesson when something goes wrong (`capture-lesson`), and turn on extensions as the business needs them.

In this kit: the core skills are in `.claude/skills/`. The checks are in `docs/principles/`, with a short always-on form for Claude Code in `.claude/rules/`. `AGENTS.md` holds the operating guidance any AI tool reads.

---

## Extensions

Extensions sit on top of any level. They are most useful at level 4, where there is a system for them to plug into.

- **Packs** are groups of skills that are off until you turn one on. `python3 scripts/kit.py pack list` shows them and `python3 scripts/kit.py pack on <name>` turns one on. On Windows, type `python` or `py` in place of `python3`. The packs are `writing` (anything another person reads), `revenue` (finding, winning and billing customers), `thinking` (decisions, problems, negotiation), `planning` (bigger builds and an outside read on a decision) and `research` (a question that needs many sources weighed against each other).
- **Connections** link the system to the tools your business already uses, such as your calendar, email or files online. `docs/integrations/` covers adding one safely.

Add an extension when you have a use for it, not before.

---

## Moving between levels

You do not have to work at one level all the time. A quick question can still go to a chatbot. The levels describe how much of your business the system holds and how much of the repeat work it carries.

The setup skill places you in a few questions, fills in your profile, offers the packs that fit what you said, and ends with one real piece of your own work saved in your folder. The checkup skill tells you later where you stand and what is still thin.
