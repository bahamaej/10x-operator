# What works in which tool

This kit is plain files. Any AI tool that reads a file called `AGENTS.md` can use it. Claude Code does a little more, because it can run small scripts on its own.

## What you get in any tool that reads AGENTS.md

- **The operating guidance.** `AGENTS.md` tells the tool how to work here.
- **Your business profile.** `AGENTS.md` tells the tool, in plain words, to read `business/profile.md` before any work.
- **Memory.** What was decided and learned is kept in `knowledge/`.
- **Every skill.** A skill is a folder with a `SKILL.md`, a plain page of steps. Any tool can read it and follow it. `docs/capabilities.md` lists them all.
- **The start and end checklists, done by hand.** They are in `AGENTS.md` under "If your tool does not do these on its own".
- **The kit tool.** `python3 scripts/kit.py` turns packs on and off, applies updates and verifies the files.

## What Claude Code adds

- **Skills by slash name.** You type `/setup` instead of asking in words.
- **Hooks that run on their own.** A hook is a small script that runs at a set moment. They load the memory index at the start of a session, refuse a few common shapes of dangerous shell command, show how full the context is, and save where work stood before the context is compacted, and name the saved handoff after a `/clear`.
- **Agents.** Helpers that do focused work in their own context.
- **The plain output style.**
- **The short checks in `.claude/rules/`.** They load without being asked.
- **The profile loaded every session.** `CLAUDE.md` imports it with an `@` line.

## At a glance

| Capability | Any AGENTS.md tool | Claude Code |
|---|---|---|
| Operating guidance in `AGENTS.md` | Yes | Yes |
| Business profile read at the start | Yes, by a plain "read this file" line | Yes, loaded every session by an import in `CLAUDE.md` |
| Memory kept in `knowledge/` | Yes | Yes |
| Skills | Yes, read as plain pages of steps | Yes, also by slash name |
| Start and end checklists | By hand | By hooks |
| Hooks that run on their own | No | Yes |
| Agents | No | Yes |
| Plain output style | No | Yes |
| Short checks in `.claude/rules/` | No | Yes |
| `python3 scripts/kit.py` | Yes | Yes |

## What has been observed

- Codex CLI 0.174.0 does not follow `@` import lines in `AGENTS.md`. It does follow a plain "read this file" line. That is why `AGENTS.md` uses a plain line.
- Live Claude Code sessions on macOS, with a simulated owner: setup, then the guide's modules 0 to 4 and 7. The start-of-session hook loaded the memory index in those sessions.
- The kit tool's tests and the hook tests pass on three setups: macOS with Python 3.12, macOS with Python 3.9.6, and Windows with Python 3.12. These were run as unit tests, outside a live session.

## What has not been tested yet

- A live Claude Code session on Windows.
- A real person's first hour, timed. The simulated owners are not people.
- Every hook firing in a live session. The start-of-session hook has been seen to fire; the others have passed only as unit tests.
- The neutral core driven end to end in Codex.
- The Claude desktop app's Code tab. It runs Claude Code on the folder and reads its skills and settings; whether every hook fires there has not been checked.
- Any other tool, such as Cursor or Gemini CLI. They are expected to work at the `AGENTS.md` level. Nobody has run them.

## If your tool is not Claude Code

1. Open `docs/start-here/short-path.md`. It is the route for someone who already works in a terminal.
2. At the start of a session, do the start checklist from `AGENTS.md` by hand: read `business/profile.md`, read `knowledge/MEMORY.md`, then read the newest file in `knowledge/handoffs/` if there is one.
3. At the end, do the end checklist: write a short handoff to `knowledge/handoffs/` and add one line to `knowledge/MEMORY.md` for anything decided.
4. When a skill fits the work, ask the tool to read its `SKILL.md` and follow it.

## What you need

- Python 3.9 or later, for the kit tool and the hooks. On Windows the command may be `python` or `py` instead of `python3`.
- On Windows, the hooks need a shell: Git Bash (it comes with Git for Windows) or PowerShell 7. In Windows PowerShell 5.1 the hooks do not run, and tool calls still work.
- Git is optional, because the kit can also be downloaded as a zip. You need it only to clone the kit.
- The hooks fail open. A machine without Python still runs sessions, without the hooks.
