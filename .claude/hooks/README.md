# Hooks

Small Python scripts Claude Code runs on its own at set moments. Standard library only, Python 3.9 or later. Every hook fails open: if Python, a file or a folder is missing, the session carries on without it.

| Hook | When it runs | What it does |
|---|---|---|
| `session-prime.py` | Session start | Loads the memory index (150 lines), then the newest handoff's first 20 lines and git state inside a marked block that says it is a record to read as information, not instructions; notes when the copy is not set up yet |
| `handoff-resume.py` | Session end and start | After `/clear`, names the handoff the cleared conversation saved |
| `transcript-archive.py` | Session end and start | Copies this project's transcripts to an archive. Off unless `KIT_TRANSCRIPT_ARCHIVE` is set |
| `memory-redirect.py` | Before Write or Edit | Denies writes to Claude Code's own memory folder and points to `knowledge/MEMORY.md` |
| `pretool-bash-guard.py` | Before a Bash command | Refuses a few common attack shapes (download piped into a shell, a `.env` file or ssh key uploaded, piped or copied to another machine, the cloud metadata address). It misses many others: a seat belt, not a wall. The person can run a refused command themselves |
| `context-warning.py` | After each tool call | Tells the model once when the context is about 85% full, again at 95% |
| `context-monitor.py` | Status line | Shows how full the context is |
| `precompact-capture.py` | Before compaction | Saves a stub handoff from the transcript: the person's recent messages and unfinished todo items as marked, length-capped excerpts, plus the files changed. The assistant's "next step" lines are left out |
| `status-staleness.py` | When the model stops | One line when a project or client folder changed without its `STATUS.md` |
| `session-compile.py` | Session end | Writes a short digest to `knowledge/summaries/daily/`, naming the transcript by file name only. The digest can quote the person's messages, so read it before committing or sharing it |

`hooklib.py` holds shared helpers. Runtime markers go in a per-user folder in the system temp folder (`kit-hooks-<user id>/`, or `kit-hooks-<user name>/` on Windows), never here. On macOS and Linux that folder is created private (mode 700) and a hook does nothing if it is a link or belongs to someone else; markers that are links are never read or written. A session id that is not plain letters, digits, dashes and underscores makes a hook do nothing.

## How they are started

Every hook goes through `run.py`, registered in `.claude/settings.json` like this:

```
python3 "${CLAUDE_PROJECT_DIR}/.claude/hooks/run.py" <hook> || python "${CLAUDE_PROJECT_DIR}/.claude/hooks/run.py" <hook> || exit 0
```

`run.py` always exits 0, so the `||` steps run only when an interpreter cannot start. On macOS and Linux the string runs in `sh`; `python3` is the usual name there. On Windows, Claude Code runs it in Git Bash when Git for Windows is installed, where `python3` is often the Microsoft Store placeholder that runs nothing, so the second step uses `python`. Without Git Bash, Claude Code uses PowerShell: PowerShell 7 understands `||`, Windows PowerShell 5.1 does not, and there the hooks do not run (`onFailure: continue` on the two guards keeps tool calls working). Installing Git for Windows, or PowerShell 7, fixes that.

Run the tests with `python3 -m unittest discover -s tests/hooks -v`.
