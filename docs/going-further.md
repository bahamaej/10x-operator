# After setup: build out your system

Setup takes about fifteen minutes. It leaves you with a profile, a first pass at your voice, your contact details and one real piece of your own work, saved in your folder. That is the seed. The system is meant to grow as you use it: each module below adds a part of your business to the folder, and every draft after it starts from more of what is true about you.

You do not have to do them all this week, and you can stop any module partway and pick it up later. Work through them in order the first time; after that, come back to whichever one the work in front of you needs.

## The modules

| Module | What it builds | Say this to start | Rough time |
|---|---|---|---|
| 0. Setup | Your profile, voice, contact details and one finished piece of work. If another AI tool already knows your business, setup can bring that in first | "run the setup skill" (or, any time: "bring in what ChatGPT knows about my business") | about 15 minutes |
| 1. Know your business | Your business on one page (`business/canvas.md`), who you serve (`customer-profile.md`), how you describe what you do (`positioning.md`), your voice in depth, your bio (`founder-bio.md`) | "run the personalize skill" | 30 to 45 minutes, in one sitting or five short ones |
| 2. Package what you sell | Your offers and price levels (`business/offers/`) | "help me package and price my offers" (turn on `revenue` first) | 20 to 30 minutes, plus your own numbers |
| 3. Find and win clients | A record of every lead and who you know (`business/crm/`), a quick public look-up of each prospect, first messages, proposals and follow-ups | "qualify this lead", "look up <business> before I reply", "draft outreach to...", "write a proposal for...", "review my pipeline" | 10 to 20 minutes per lead, as they come |
| 4. Deliver and bill | A folder per client with its status, meeting notes and actions, agreement draft, status reports and invoices | "capture this meeting", "draft the agreement", "write this week's status report", "make an invoice for..." | as client work comes in |
| 5. Write for your market | Briefs, drafts and a check of each draft before it goes out (`business/content/`) | "write a brief for a post about..." (turn on `writing` first) | 20 to 40 minutes a piece |
| 6. Keep what you learn | Decisions with their reasons, lessons from solved problems, handoffs between sessions, standing preferences (`knowledge/`) | "remember that...", "write this decision down", "capture this as a lesson", "write a handoff" | a minute at a time, every session |
| 7. Make it yours | Skills of your own for repeat work and for each step of your service, your goals and monthly numbers (`business/goals.md`), bigger builds planned and tracked (`business/projects/`) | "build me a skill that...", "turn how I deliver my service into skills", "set my goals", "write a plan for..." (turn on `planning` for bigger builds) | when the same job comes up a third time |

Modules 3 and 4 are about real leads and real clients, so they fill in as the work arrives, not in one sitting. Module 6 is a habit, not a task.

At any point, ask "what's next?" or run the `checkup` skill. It reads your folder, says which modules are done and which are thin, and names the one to do next. [`methodology.md`](methodology.md) explains the four levels the modules move you through: modules 0 and 1 make the folder a real workspace (level 3); modules 2 to 7 are the operating system (level 4), where saved skills run the repeat work the same way each time.

## Two things to start early: research and your email

**Your first research.** Before you reply to a lead or write a proposal, ask the assistant to look the business up: "look up <the business> in <their town> before I reply". It reads public web pages only, gives a source for each finding, says when it cannot tell whether a page is about the right business, and saves what it found in that contact's file under `business/crm/contacts/`. For a topic rather than a business ("what do owners like my customers complain about most?"), it saves the answer with its sources in `knowledge/research/`. It never contacts anyone or signs in anywhere to look. When a question needs many sources weighed against each other, the `research` pack runs a full sweep (below).

**Your email.** Until you connect your email, the assistant drafts every message and you send it yourself. When you are ready for it to read your inbox and help you sort it, say "help me connect my email, and research the connector first". [`integrations/first-integration.md`](integrations/first-integration.md) walks through it with Gmail in about 20 minutes: the connector is checked before anything is installed, and you approve the sign-in on the email provider's own page. Start with reading only. Connect one tool, use it for a while, then add the next.

## What a fully built copy looks like

When every module has run at least once, your folder holds:

| Where | What is in it |
|---|---|
| `business/profile.md` | Who you are, what you sell, who you serve, how you like to work, your spending line and standing rules. Read at the start of every session |
| `business/brand/` | Your voice, contact details and billing details |
| `business/canvas.md`, `customer-profile.md`, `positioning.md`, `founder-bio.md` | Your business on one page, your best-fit customer, your one line and its variants, your bio at three lengths |
| `business/offers/` | What you sell, packaged in levels with prices you set |
| `business/crm/` | One file per contact and per deal, and a pipeline board with every open deal and its next step |
| `business/clients/<name>/` | For each client: a status page, meeting notes and actions, the agreement draft, status reports and invoices |
| `business/content/` | Briefs, drafts and the check file for each piece |
| `business/projects/<name>/` | For each bigger build: what it is for, the plan and its status |
| `knowledge/` | Decisions, lessons, handoffs, session summaries, research, and a short memory index |
| `.claude/skills/` | The kit's skills, the packs you turned on, and skills of your own |

What you can do with it: every draft starts from your canvas, customer, positioning and voice; a lead goes from first message to scored deal to proposal to follow-up in one place; a won client gets an agreement, a status rhythm and an invoice from the same files; decisions and lessons are found again instead of argued again; and the work you repeat is a saved skill.

[`examples/`](../examples/) shows part of a copy in daily use, for a made-up design studio.

## What the kit does not cover yet

The kit runs the business around your service: knowing it, selling it, delivering it, billing it and learning from it. It does not do the service itself, and it has no skill for these: building or editing a website, scheduling and posting to social media, sending email or booking meetings from a calendar, bookkeeping and taxes for your own business, or hiring. For any of these, connect a tool you already use ([`integrations/`](integrations/README.md)) or make a skill of your own (module 7).

## Habits that keep it growing

- **Let work land in `business/`.** Each time the assistant makes something for you, it saves it and tells you where. Client work goes in that client's folder under `business/clients/`.
- **Say "remember" when something should stick.** The `remember` skill writes it in one place: a rule about the business goes in your profile under Standing instructions, and a rule about how you work goes in `knowledge/MEMORY.md` as one dated line.
- **Notice the work you do the same way each time,** and make it a skill (see below).
- **When a problem takes several tries to solve,** say "capture this as a lesson". The `capture-lesson` skill writes it to `knowledge/lessons/`, and the `learnings-researcher` skill finds it the next time the problem comes up.
- **When you make a real decision,** ask for it to be written to `knowledge/decisions/` with the reasoning. Next month, "what did we decide about this?" has an answer.
- **At the end of a session, ask for a handoff.** The `session-handoff` skill writes where the work stopped to `knowledge/handoffs/`, so the next session picks up there. In Claude Code, a hook saves a short one on its own before the context is compacted. After a `/clear`, another hook points the new conversation at the handoff the old one saved.

## Turn on a pack when the work calls for it

A pack is a group of skills that stays off until you turn it on. Take your cue from the work, not the list:

- You are drafting something another person will read: turn on `writing`.
- A lead came in, a proposal is due or an invoice needs to go out: turn on `revenue`.
- You keep circling a decision or a problem that keeps coming back: turn on `thinking`.
- A build has several parts and will run over several sessions: turn on `planning`.
- A question about your market, a competitor or a way of working needs more than one look-up, and a decision rests on the answer: turn on `research`.

```
python3 scripts/kit.py pack list
python3 scripts/kit.py pack on revenue
python3 scripts/kit.py pack off revenue
```

On Windows, type `python` or `py` in place of `python3`. Turning a pack off removes its skills, except any file in them you changed: that one stays, and it is yours from then on. [`capabilities.md`](capabilities.md) lists every skill in every pack with what it does.

A pack you never use is just more to read, so turn one on when you have a use for it.

## Make a skill of your own

When the same kind of job keeps coming up, say "build me a skill that..." or type `/build-skill` in Claude Code. The `build-skill` skill interviews you about the job and the times you would use it, then creates a folder under `.claude/skills/` with a `SKILL.md`: the steps, in plain words, that the assistant follows each time. It uses the open skill format, so the same folder works in any tool that reads skills.

Your skill is yours. The kit did not ship it, so no update ever writes it.

Keep your business detail out of the steps. Names, prices, accounts and preferences go in one setup file in the skill's `references/` folder, named after what it holds in the form `<noun>-setup.md`. The kit's own skills work the same way: `.claude/skills/capture-lesson/references/lesson-setup.md` is where you tell the lesson skill how your lessons work, and it is yours to edit. Updates never overwrite a setup file. To change how a kit skill behaves for your business, edit its setup file or your profile, or make a skill of your own with a new name. Editing a kit skill's steps in place works too, but an update then leaves your edited file as it is, so that file stops getting the kit's improvements.

## Keep your copy current

When a new release comes out, download it (a folder, a `.zip` or a `.tar.gz`, or use its https link) and ask the kit tool what it would change:

```
python3 scripts/kit.py update --plan --from <the new release>
```

The plan lists each kit file it would add, update or remove, and writes nothing. Your files in `business/` and `knowledge/`, your own skills and every setup file are never written. If you edited a kit file, the plan says it will keep your version and where that change belongs. When the plan looks right:

```
python3 scripts/kit.py update --apply --from <the new release>
```

This backs up every file it will touch, then makes the changes. If anything looks wrong afterwards, `python3 scripts/kit.py update --undo` puts the last update back. `python3 scripts/kit.py verify` checks your copy against the kit's file list at any time, and `kit/VERSION` holds the version you have.

## What comes later

Later releases are planned to add more packs, each one taken from the working system after it has held up in real use. Some of them will fill the gaps listed above.

## Ask or report

Open an issue at [github.com/bahamaej/10x-operator/issues](https://github.com/bahamaej/10x-operator/issues). For a problem, say what you ran, what you expected and what happened. For a security problem, use the private route in [`SECURITY.md`](../SECURITY.md) instead.
