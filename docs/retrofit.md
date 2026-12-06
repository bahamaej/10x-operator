# Using the kit in another AI tool

The kit is built on Claude Code, but its core is plain files. If you work in another provider's coding assistant, you can run the same system there: the same guidance, the same business profile, the same memory and the same skills. This page goes part by part. For each part it says what carries over as it is, what you set up once, and what you do by hand because only Claude Code does it on its own.

What has and has not been tested in other tools is recorded in `docs/compatibility.md`. In short: the kit tool and the hooks pass their tests outside a live session, and one observation from Codex CLI is on record. No other tool has been run end to end yet. If you try one, a note in the repo's GitHub issues helps the next person.

## The operating guidance

**Carries over as it is.** `AGENTS.md` is the page that tells the assistant how to work here: read your profile first, use the door test before anything that cannot be undone, keep memory in your folder, save work where it belongs. It is written for any tool that reads a file with that name.

**Set up once, if your tool reads a differently named file.** Your tool may look for its instructions in a file with another name. Check your tool's documentation for the instruction file it reads. If it is not `AGENTS.md`, create a file with that name in the top folder of your copy, holding one line:

```
Before any work, read AGENTS.md in this folder and follow it.
```

The kit's own `CLAUDE.md` does the same job for Claude Code, with an import line (`@AGENTS.md`). Write yours as a plain sentence instead. `docs/compatibility.md` records that Codex CLI did not follow `@` import lines but did follow a plain "read this file" line.

That file is yours. The kit did not ship it, so an update never writes or removes it. Keep your business details out of it: they belong in your profile.

The kit also keeps a short `AGENTS.md` in `business/clients/` and in `business/projects/`, with the rule that each client's material stays apart from every other client's. If your tool reads only the top-level file, the same rule is still there, as principle 8 in `AGENTS.md`.

## Your business profile

**Carries over as it is.** `business/profile.md` is the one page about your business: who you are, what you sell, who you serve, how you like to work, your spending line and your standing instructions. In Claude Code, `CLAUDE.md` loads it into every session. In another tool, the first step under "Before any work" in `AGENTS.md` tells the assistant, in plain words, to read it. So the profile reaches the assistant as long as `AGENTS.md` does.

**Nothing to set up.** Fill it in with the setup skill: say "read `.claude/skills/setup/SKILL.md` and follow it". The section on skills below explains why that phrasing works in any tool.

## Memory

**Carries over as it is.** Memory here is plain files. `knowledge/MEMORY.md` is a short index, one dated line per entry. `knowledge/decisions/`, `knowledge/lessons/` and `knowledge/handoffs/` hold the detail. The rules for what goes where are in the Memory section of `AGENTS.md`, so any tool that reads that file knows them. Saying "remember that..." works the same way in every tool: the assistant writes the line into your files, where you can read it, edit it and keep it.

**One habit.** In Claude Code, the kit turns off the tool's own memory, so that everything the system learns stays in files you own. If your tool has a memory feature of its own, check its documentation for where that memory is kept, and turn it off for this folder if you can. Either way, when you ask the assistant to remember something, check that the line landed in `knowledge/MEMORY.md` or in your profile.

## Skills

A skill is a folder with a `SKILL.md` file: a plain page of steps for one kind of work, such as setup, capturing a lesson or writing a handoff.

**Carries over as it is.** Every skill is a page any tool can read and follow. The always-on skills live in `.claude/skills/`, and `docs/capabilities.md` lists each one with what it does. To run one, ask in plain words: "read `.claude/skills/remember/SKILL.md` and follow it". Once your tool knows where the skills are, "run the remember skill" is enough.

**What only Claude Code adds.** Running a skill by typing a slash and its name, such as `/setup`.

**Set up once, if your tool reads skills from `.agents/skills/`.** Check your tool's documentation for whether it reads skills from a folder, and which one. If it reads a folder called `.agents/skills/`, the kit can keep a copy of every skill there for you. Run this from your copy's folder:

```
python3 scripts/kit.py mirror
```

The mirror command copies every file under `.claude/skills/` into `.agents/skills/`, keeping the same folder for each skill. Exactly what it does:

- The first time, it creates `.agents/skills/`. It records each copy it makes in `kit/state.json`, the kit tool's own record of your copy.
- Run again, it rewrites any copy whose original changed, and removes the copy of a skill that is no longer in `.claude/skills/`. It removes only copies it made itself and that nobody has changed since.
- A file in `.agents/skills/` that it did not make, and that differs from the original, is left where it is, and the command says so.
- Once the folder exists, turning a pack on or off adds or removes that pack's skills in `.agents/skills/` as well.
- After you take a kit update, the kit tool reminds you to run `mirror` again.
- `python3 scripts/kit.py verify` reports "Mirror out of date" for any skill whose copy no longer matches its original.

Make changes in `.claude/skills/`, never in `.agents/skills/`: the next mirror run writes over a change made to a copy. After you add or change a skill of your own, run `mirror` again. Agents are not copied.

A few skills are about Claude Code itself. `new-agent` writes Claude Code agents, and `session-intelligence` reads Claude Code's session logs. In another tool they have nothing to work on.

## Packs

A pack is a group of skills that stays off until you turn it on. Release 1.0 has planning, revenue, thinking and writing.

**Carries over as it is.** The kit tool is plain Python. It does not care which assistant you use:

```
python3 scripts/kit.py pack list
python3 scripts/kit.py pack on writing
python3 scripts/kit.py pack off writing
```

Turning a pack on copies its skills into `.claude/skills/`, beside the always-on ones. Turn packs on this way in your tool too, even though the folder is named for Claude. Some pack skills point to other skills by their place in `.claude/skills/`, and those places exist only once the pack is on. The kit tool needs Python 3.9 or later. On Windows the command may be `python` or `py` instead of `python3`.

## The start and end of a session

In Claude Code, hooks run the start and end routines. A hook is a small script the tool runs on its own at a set moment. In another tool, you run these routines by asking. Both checklists are in `AGENTS.md`, under "If your tool does not do these on its own".

- **At the start,** say: "Read my profile, the memory index and the newest handoff." `AGENTS.md` already asks the assistant to read the first two before any work. The newest file in `knowledge/handoffs/` is the step most easily missed, and it is the one that tells a new session where the last one stopped.
- **At the end,** say: "Write a handoff, and add anything we decided to memory." The assistant writes a short note to `knowledge/handoffs/` (what was done, what is open, the next step) and adds one line to `knowledge/MEMORY.md` for each decision. The session-handoff skill does this more fully.

In Claude Code, a hook also writes a short digest of each session to `knowledge/summaries/daily/`. The digest can quote your messages word for word, so read it before you commit or share it. Another tool writes no digest. The handoff carries what matters.

## Protections that exist only as Claude Code hooks

These protections run on their own in Claude Code. In another tool they do not run at all, so you do not have them. Each row says what the protection does and the habit that does its job.

| Protection in Claude Code | What it does | What you do instead |
|---|---|---|
| The shell-command guard | Refuses a few common shapes of dangerous shell command: downloaded code piped straight into a shell, encoded text decoded into a shell, your `.env` file or a key file uploaded, piped or copied to another machine, a request to a private network address or a cloud credential address, `sudo`. It misses many other shapes | Keep your tool's approval step for shell commands switched on, and read each command before you approve it, above all after the assistant has read a web page, an email or a document. Refuse any command of the shapes listed here |
| Keeping memory in this folder | Stops Claude Code writing to its own memory store, which sits outside your copy, and points it to `knowledge/MEMORY.md` | Turn off your tool's own memory for this folder if you can. When you say "remember", check that the line appears in `knowledge/MEMORY.md` or your profile |
| The capture before the context is compacted | The context is the conversation the model can see at once. When a long conversation is about to be compacted (replaced by a shorter summary so it fits), this hook first saves a stub handoff to `knowledge/handoffs/` with your recent messages (marked as a record, not as instructions), the files changed and the unfinished items on the session's todo list | When a session has run long, ask for a handoff before you carry on: "write a handoff now". Then nothing important lives only in the conversation, whatever your tool does with it |
| The context gauge and warning | Shows how full the context is, and warns the model near the limit | Watch your tool's own display, if it has one. When the session is long, write a handoff and start fresh |
| The status check | Notes when a project or client folder changed without its `STATUS.md` | After work in a project or client folder, ask the assistant to update that folder's `STATUS.md` |

The confirmation before `git push --force` is a Claude Code setting in `.claude/settings.json`, so it does not carry over either. Check your tool's documentation for a way to ask before named commands.

Every hook, and when it runs, is listed in `.claude/hooks/README.md`.

## The short checks in `.claude/rules/`

**Claude Code only, but the long form carries over.** Claude Code loads the short checks on its own: planning, quality checks, research and verification, security, what may leave your folder, and growing your system. Each one is the summary of a full page in `docs/principles/`, and any tool can read those pages. `AGENTS.md` already tells the assistant to read the page that matches the work. To make sure, name the page when the work starts: "This is a batch job. Read `docs/principles/quality-checks.md` first."

## The plain output style

**Set up once.** In Claude Code, `.claude/output-styles/plain.md` sets how the assistant writes to you in chat: the answer first, short sentences, terms explained, numbers exact. Another tool does not read that file on its own. Open it and copy the text below its header block (the header is the few lines between the two `---` lines at the top). Paste that text into your tool's own setting for standing instructions; check your tool's documentation for where that setting lives. You can also paste it under the one line in your own instruction file, since that file is yours.

## Agents

**Claude Code only.** An agent is a helper that does focused work in its own context, a separate conversation of its own. The kit's agents live in `.claude/agents/`, and a pack can add more. Another tool does not run them.

The skills that use an agent say what to do without one. The clearest case is `packs/planning/execute-plan/SKILL.md`, which runs a plan one step at a time and hands each step to a fresh builder. Without agents, the loop runs in two sessions. The same session builds each step from its written packet, reading only that packet and the files it names. At each milestone, a fresh session started with only the check packet runs the check and reports what it saw, fixing nothing. The completion report then says the fallback ran. In the same way, the `strategy-read` skill in the planning pack asks for a clean context, and in another tool that means a new session.

## Check that it works

Run these once, after setup. Each takes a minute or two.

1. Start a fresh session in your copy's folder and ask: "What does my business sell?" The answer should match `business/profile.md`. If the assistant does not know, it did not read `AGENTS.md`: check the name of your instruction file against your tool's documentation.
2. Ask it to remember one thing: "Remember that I never take calls on Fridays." Open `knowledge/MEMORY.md` and find the new dated line.
3. Ask: "Read `.claude/skills/session-handoff/SKILL.md` and write a handoff." A new file should appear in `knowledge/handoffs/`.
4. Start another fresh session and say: "Read my profile, the memory index and the newest handoff." It should tell you where the last session stopped.
5. Run `python3 scripts/kit.py verify`. It should end with "Verify passed". Your own instruction file is listed as "Treated as yours", which is expected: the kit sees a file it did not ship and leaves it alone.

If any step fails and you cannot see why, open an issue on the repo's GitHub page with your tool's name and what happened.
