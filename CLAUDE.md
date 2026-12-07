@AGENTS.md
@business/profile.md

# Claude Code notes

The two lines above load the operating guidance and the person's business profile into every session. Everything below applies only in Claude Code. This file belongs to the kit and is replaced by updates; the person's own instructions go in `business/profile.md`.

- **Skills** run by name with a slash (`/setup`, `/remember`) or when asked in plain words. Skills from a pack appear once the pack is on: `python3 scripts/kit.py pack list` shows the packs, `python3 scripts/kit.py pack on <name>` turns one on.
- **Checks** in `.claude/rules/` load on their own. They are the short form of the pages in `docs/principles/`.
- **Hooks** in `.claude/hooks/` run on their own and fail open: if one cannot run, the session carries on without it. They load the memory index at the start of a session, refuse a few common shapes of dangerous shell command (and miss many others), show how full the context is, and save where work stood before the context is compacted, and name the saved handoff after a `/clear`.
- **Memory.** Claude Code keeps its own memory as it normally does, outside this folder, and loads it each session. The business record is in this folder: `business/profile.md` and `knowledge/`. When the person asks to remember something, use the remember skill so it lands in their files.
- **Agents** in `.claude/agents/` do focused work in their own context. Name a model on any agent you start when the result depends on it: a cheaper one for gathering and reading, the strongest for judgment.
- **Commands.** Every shell command can show the person an approval box they may not be able to read, so keep commands few and plain. Read, create and edit files with the file tools, not with `cat`, `sed` or a Python script. Run a script by its path from this folder, with no `cd` first: a `cd` makes Claude Code warn about the blocked `.env` file. One job per command, and before a command the person may need to approve, say in one sentence what it does.
- **Settings.** `.claude/settings.json` belongs to the kit. Personal settings go in `.claude/settings.local.json`.
- **Updates.** `python3 scripts/kit.py update --plan --from <the new release>` shows what a new release would change before anything is written. It never changes or removes a file of the person's in `business/` or `knowledge/`.
