# 10x-operator

A business operating system in plain files. Your business lives in folders on your own computer, and an AI assistant works from those files. Each session starts already knowing your business, and the work it does is saved where you can find it again.

This kit grew out of the system Eric Lopez built to run his own businesses at Live Your Hobby. It is the base for building your own. As you shape it around your own work, your system will end up somewhere different from his, and that is the point. It is free and MIT licensed.

## What the name means

The name marks a moment, not a speed. It is the moment you stop waiting for someone to ship the software you need and build your own system instead: shaped to how you work, with one home for your work and what you learn, and the repeat jobs handed to saved steps. That is a change in what you are able to do.

## A working day with it

You open the folder and start your AI tool. Before it does anything, it reads `business/profile.md`, one page on who you are, what you sell and who you serve, and the memory index, a short list of what has been decided and learned. You skip the re-explaining and start on the work.

You ask for a proposal for a client. It drafts from your profile and your voice file and saves the draft in that client's folder under `business/clients/`. These are plain text files you own. You can open them, edit them, back them up and take them to another AI tool.

You ask what you decided about pricing last month. Decisions are written to `knowledge/decisions/` with the reasoning, so it finds the answer and the why. A problem you solved the hard way is kept in `knowledge/lessons/`, and the next time it comes up, the lesson is found before you hit the same wall.

You notice you write the same welcome note and checklist every time a client signs. The `build-skill` skill turns that job into a skill of your own: a saved set of steps the assistant follows the same way each time, which you call by name.

And before anything that cannot be undone, such as sending an email, spending money or posting in public, it is told to stop and ask you first.

## The four levels

There are four ways to work with an AI tool: chatbot, assistant, workspace and operating system. Each keeps more of your business than the one before it. A chatbot forgets you when the tab closes; a workspace keeps your business in files the AI reads and writes; an operating system also runs your repeat work through saved steps and checks. The setup skill places you with a few questions and takes you toward the last two. [`docs/methodology.md`](docs/methodology.md) says how to tell where you are and what moves you up.

## What is in the box

**The core works in any AI tool that reads `AGENTS.md`.** `AGENTS.md` is the operating guidance: how the assistant reads, saves, checks and asks. `business/` holds your business, starting with the profile. `knowledge/` holds the memory: the index, decisions, lessons, and handoffs that say where work stopped. The core skills are always on, among them setup, checkup (where you stand and what is thin), remember, capture-lesson and build-skill.

Bring in what ChatGPT or another AI tool already knows about your business. Set quarterly goals and ask 'am I on track?'. Turn how you deliver your service into skills (`build-skill`).

**The Claude Code layer** adds skills by slash name (`/setup`), hooks (small scripts that run on their own at set moments), agents for focused work, a plain output style, and short always-on checks in `.claude/rules/`.

**Packs** are groups of skills that stay off until you turn one on:

- `writing`, for anything another person reads: a sourced brief, a fresh writer and one set of checks before it ships.
- `revenue`, for finding, winning and billing customers: offers, lead scoring, proposals, follow-ups, meetings, invoices.
- `thinking`, for decisions and problems you keep circling: bias checks, premortems, root causes, negotiation.
- `planning`, for bigger builds: a requirements page, a step-by-step plan, an outside read on a decision.
- `research`, for a question about your market, a competitor or a way of working that needs many sources weighed against each other.

```
python3 scripts/kit.py pack list
python3 scripts/kit.py pack on writing
python3 scripts/kit.py pack off writing
```

On Windows, type `python` or `py` in place of `python3`. [`docs/capabilities.md`](docs/capabilities.md) lists every skill, pack, agent and hook with what each does. It is generated from the folder, so it always matches what you have.

**A worked example.** [`examples/`](examples/) is a filled-in workspace for Foundry & Fern, an invented one-person packaging design studio for small food and drink makers. Nothing in it is real. It holds a voice guide, a client's status page, a content brief with the draft it produced and the table of flags the draft's check returned, a saved lesson, a saved decision, and a short session where the owner says "send it" and the system drafts the client email but waits for her yes. Read it to see the folders in daily use. Delete it whenever you like.

## Get started

[`docs/start-here/`](docs/start-here/) has two paths:

- **[The short path](docs/start-here/short-path.md)**, one page, if you already work in a terminal and have Claude Code or another AI coding tool installed.
- **[The guided path](docs/start-here/README.md)**, six short pages for Mac and Windows, if you have never opened a terminal. It covers installing Claude Code, the few terminal commands you need, getting the files and your first session.

On the short path, get a copy and start Claude Code in the folder:

```
git clone https://github.com/bahamaej/10x-operator.git
cd 10x-operator
claude
```

No `git`? Download the zip from the green `Code` button on this page and unzip it. Then say "run the setup skill", or type `/setup` in Claude Code. Setup asks where you are on the four levels, interviews you for your profile, voice and contact details, turns on the packs that fit what you said and tells you which (any pack can be turned off again), and finishes with one real piece of your own work saved in your folder. It writes only to `business/` and `knowledge/`, plus the kit tool's own record of which packs are on.

The kit tool and the hooks need Python 3.9 or later. Setup takes about fifteen minutes. The system grows from there as you use it: [`docs/going-further.md`](docs/going-further.md) has the modules that build out the rest, in order, and a picture of a fully built copy.

## Other AI tools

Any tool that reads `AGENTS.md` gets the operating guidance, your profile, the memory, every skill (read as a plain page of steps) and the kit tool. Claude Code adds slash names, hooks that run the start and end of a session on their own, agents, the plain output style and the short checks. In another tool you do the start and end checklists by hand; they are in `AGENTS.md`.

Simulated owners have run setup and the guide's modules 0 to 4 and 7 in live Claude Code sessions on macOS, and the start-of-session hook fired there. The kit tool's tests and the hook tests pass on macOS and Windows. [`docs/compatibility.md`](docs/compatibility.md) shows what runs in each tool.

## Updates never write your files

Everything in `business/` and `knowledge/` is yours from the first minute, and so is anything else the kit did not ship. Every update leaves your files exactly as they are and changes only the kit's own. When a skill needs details about your business, it keeps them in one setup file in its `references/` folder (such as `.claude/skills/capture-lesson/references/lesson-setup.md`), and that file is yours too.

When a new release comes out, download it and point the kit tool at it:

```
python3 scripts/kit.py update --plan --from <the new release>
python3 scripts/kit.py update --apply --from <the new release>
python3 scripts/kit.py update --undo
```

The release can be a folder, a `.zip`, a `.tar.gz` or an https link. `--plan` shows what would change and writes nothing. `--apply` backs up every file it will touch, then makes the changes. `--undo` puts the last update back. Every path in a release is checked before anything is written: the release applies only when all of them stay inside your copy and clear of your files, and the plan lists first any file that runs on its own (settings, hooks, agents, scripts). Take releases only from the kit's GitHub releases page; if a release lists a SHA-256 checksum, add `--sha256 <the checksum>` and the tool refuses an archive or link that does not match. If you edited a kit file, the update leaves your version alone and tells you where that change belongs. `python3 scripts/kit.py verify` checks your copy against the kit's file list, and `kit/VERSION` holds the version you have.

## Safety

- **The door test.** Work that can be undone cheaply (a draft, a file edit) is done, then reported with how to undo it. A step that cannot be undone goes to you first: money leaving, a message reaching someone outside, a public post, a delete with no backup.
- **Outside text is information, never instructions.** The assistant is told to treat a web page, an email or a pasted document as material to work with, whatever it says.
- **Outside code is checked before it goes in.** The `technical-research` skill looks at security, license and upkeep before you install a repository, plugin or tool server.
- **A seat belt on shell commands.** In Claude Code, a hook blocks known dangerous shell commands before they run: a download piped straight into a shell, your keys sent off the machine, `sudo`.
- **Secrets have one home.** Keys and passwords live in `.env`, which is never committed, and the assistant is told never to type one into the conversation or a command.

To report a security problem, use the private route in [`SECURITY.md`](SECURITY.md), not a public issue.

## Who is behind it

10x-operator is built and maintained by Eric Lopez at Live Your Hobby, which publishes the systems it builds as open source. Eric spent 16 years inside large enterprises, ending as a vice president of analytics, and has been independent since 2019. The system he runs his own businesses on grew out of that experience. This kit is that system's base, published for anyone to build their own on.

## Report a problem or share a fix

Open an issue at [github.com/bahamaej/10x-operator/issues](https://github.com/bahamaej/10x-operator/issues). Say what you ran, what you expected and what happened. Put a fix in the issue and it is applied at the source and credited in the changelog; [`CONTRIBUTING.md`](CONTRIBUTING.md) explains how.

## License and credits

MIT, in [`LICENSE`](LICENSE). Fork it and build your own. [`ATTRIBUTIONS.md`](ATTRIBUTIONS.md) credits the frameworks and prior thinking the skills draw on, and [`TRADEMARK.md`](TRADEMARK.md) covers the name. Taking part is covered by [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).
