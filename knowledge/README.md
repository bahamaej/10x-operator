# knowledge/

What this system learns, kept in plain files you own. This folder and `business/profile.md` are the record of your business. Claude Code also keeps a short memory of its own outside this folder, as it does in any project.

| File or folder | What goes here |
|---|---|
| `MEMORY.md` | The memory index: one dated line per entry. Loaded at the start of every session |
| `decisions/` | A choice and why it was made, so it is not argued again |
| `lessons/` | A problem that was solved, its cause, and how to avoid it next time |
| `handoffs/` | Where work stopped and what comes next. The newest one is shown at the start of a session. Files ending in `-auto.md` are stubs saved before the context was compacted |
| `summaries/` | Short digests of past sessions, written at the end of each session |
| `research/` | Research on a topic, with its sources |
| `imports/` | What another AI tool said about your business, saved as it came, by the `import-from-ai` skill. A record of what that tool said, not of what is true; only the lines you approved were copied into your files |

## How it is used

- At the start of a session, the memory index, the newest handoff and the git state are loaded. `/prime <focus>` reads more for one area of work.
- "Remember that..." runs the remember skill, which writes the fact in its one place: here, the business profile, or a client or project folder.
- Name dated files `YYYY-MM-DD_short-title.md`. Write for someone who has forgotten the context: say why, not only what.

These files are yours. Edit, merge or delete them as your thinking changes.
