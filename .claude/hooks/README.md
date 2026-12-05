# Hooks

Small Python scripts Claude Code runs on its own at set moments. Standard library only, Python 3.9 or later. Every hook fails open: if Python, a file or a folder is missing, the session carries on without it.

| Hook | When it runs | What it does |
|---|---|---|
| `session-prime.py` | Session start | Loads the memory index (150 lines), the newest handoff's first 20 lines and git state; notes when the copy is not set up yet |
| `handoff-resume.py` | Session end and start | After `/clear`, names the handoff the cleared conversation saved |
| `transcript-archive.py` | Session end and start | Copies this project's transcripts to an archive. Off unless `KIT_TRANSCRIPT_ARCHIVE` is set |
| `memory-redirect.py` | Before Write or Edit | Denies writes to Claude Code's own memory folder and points to `knowledge/MEMORY.md` |
| `pretool-bash-guard.py` | Before a Bash command | Denies commands shaped like an attack |
| `context-warning.py` | After each tool call | Tells the model once when the context is about 85% full, again at 95% |
| `context-monitor.py` | Status line | Shows how full the context is |
| `precompact-capture.py` | Before compaction | Saves a stub handoff from the transcript |
| `status-staleness.py` | When the model stops | One line when a project or client folder changed without its `STATUS.md` |
| `session-compile.py` | Session end | Writes a short digest to `knowledge/summaries/daily/` |

`hooklib.py` holds shared helpers. Runtime markers go in the system temp folder under `kit-hooks/`, never here.

## How they are started

Every hook goes through `run.py`, registered in `.claude/settings.json` like this:

```
python3 "${CLAUDE_PROJECT_DIR}/.claude/hooks/run.py" <hook> || python "${CLAUDE_PROJECT_DIR}/.claude/hooks/run.py" <hook> || exit 0
```

`run.py` always exits 0, so the `||` steps run only when an interpreter cannot start. On macOS and Linux the string runs in `sh`; `python3` is the usual name there. On Windows, Claude Code runs it in Git Bash when Git for Windows is installed, where `python3` is often the Microsoft Store placeholder that runs nothing, so the second step uses `python`. Without Git Bash, Claude Code uses PowerShell: PowerShell 7 understands `||`, Windows PowerShell 5.1 does not, and there the hooks do not run (`onFailure: continue` on the two guards keeps tool calls working). Installing Git for Windows, or PowerShell 7, fixes that.

Run the tests with `python3 -m unittest discover -s tests/hooks -v`.
