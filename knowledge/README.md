# knowledge/ (your accrual layer)

This is where your system remembers. Five folders, each a different kind of durable record, all plain Markdown that you own, can read, can edit, and can carry anywhere. Claude Code's built-in memory is a convenience layer on top; these files are the canonical record, and files win when the two disagree.

This is the part that makes the difference between "a chat that forgets you" and "a system that compounds." The more you capture here, the more every future session already knows.

## The folders

| Folder | What goes here | Written by |
|---|---|---|
| `decisions/` | Choices you made and *why*: the reasoning, the options you weighed, what you'd revisit. So future-you (and your agents) don't re-litigate settled calls. | `decision-toolkit` skill, or by hand |
| `lessons/` | Things you learned the hard way: a mistake, its cause, and how to avoid it next time. Searched automatically before similar work. | `/capture-lesson`, or by hand |
| `handoffs/` | Where you left off: what was in progress, key context, what's next. So a new session (or a break) doesn't lose the thread. | `session-handoff`, or by hand |
| `summaries/` | Daily and weekly rollups of what actually happened: accomplishments, decisions, content fodder. So a review never starts from a blank page. | the SessionEnd hook (writes a digest to `summaries/daily/` from the transcript), the `session-intelligence` skill, or by hand |
| `research/` | Cited research summaries on a topic: what you found, where it came from, what it means for the work. So a question researched once stays answered. | `web-researcher` agent, or by hand |

## How it gets used

- At the start of every session, a hook auto-loads a lean baseline: the `MEMORY.md` index, the most recent handoff, and current git state. For a deeper, focus-scoped load, run `/prime <focus>`.
- At the end of a session, a hook writes a short digest into `summaries/daily/` from the transcript, so work compounds on its own.
- Before similar work, past lessons surface automatically so you don't repeat a mistake.
- Decisions are linked context an agent can read when a related question comes up again.

Built-in Claude Code memory lives outside this repo and is keyed to its path, so it does not travel when the repo moves or is cloned. That is why these files, which do travel with the repo, are the canonical record.

## Conventions

- One file per entry. Name dated entries `YYYY-MM-DD_short-title.md`.
- Write for a reader six months from now who's forgotten the context. State the *why*, not just the *what*.
- Nothing here is precious. Edit, merge, or delete entries as your thinking changes.

The `.gitkeep` files just keep the empty folders in version control; delete them once you have real entries.
