# Close setup

Everything about your business and your tools that `project-close` needs. The method lives in `SKILL.md` and `references/artifact-templates.md` and is the same for any business. Edit this file, or replace it whole, to match how you keep your files.

"The person" in the method is you, the owner of this business.

## Where projects live

Search in this order: `business/projects/`, then each client's folder under `business/clients/`.

## Where closed projects go

- An internal project: `business/projects/completed/<project>/`.
- A client's project: `business/clients/<client>/completed/<project>/`, inside that client's folder.

Make the parent folder first if it is missing, then move:

- macOS or Linux: `mkdir -p <parent>` then `git mv <project-path> <destination>` (or `mv <project-path> <destination>` if the folder is not in git)
- Windows PowerShell: `New-Item -ItemType Directory -Force <parent>` then `git mv <project-path> <destination>` (or `Move-Item <project-path> <destination>` if the folder is not in git)

## Tier by project type

Read the `type` field of STATUS.md, or the Type row of the PRD if STATUS.md has none.

| Tier | Auto-detect when |
|---|---|
| **Lightweight** | research, evaluation, audit or migration; or no STATUS.md |
| **Standard** | anything else: client work, an offer, content, an internal build |
| **Full** | a project that changed how the business or its system works (type `system`), or a manual override |

## When to ask first

Ask before closing only when the folder holds uncommitted work from another session, sits in a client's folder under `business/clients/`, or has open items in STATUS.md.

## Removing files

Nothing is deleted outright. A file git tracks is removed with git, so it can be restored. A file git does not track goes to the system Trash (macOS) or Recycle Bin (Windows), never a permanent delete.

## Session history

The `session-intelligence` skill's summary script, if it runs on your setup:

- macOS or Linux: `python3 .claude/skills/session-intelligence/scripts/generate-summary.py --project "<project-name>" --stdout`
- Windows PowerShell: `python .claude\skills\session-intelligence\scripts\generate-summary.py --project "<project-name>" --stdout`

If it fails or finds nothing, skip it and read `knowledge/summaries/` for the project name instead.

## Lesson search

The `learnings-researcher` skill's search script:

- macOS or Linux: `python3 .claude/skills/learnings-researcher/scripts/search_lessons.py --query "<project-name>" --limit 10`
- Windows PowerShell: `python .claude\skills\learnings-researcher\scripts\search_lessons.py --query "<project-name>" --limit 10`

If it fails, search `knowledge/lessons/` for the project name with your tool's file search.

## Where decisions go

`knowledge/decisions/`. After writing an ADR, add one dated line to `knowledge/MEMORY.md` pointing to it.

## Project index

None by default. If you keep a list of projects (for example in `business/projects/README.md`), update it.

## Orphaned-reference scan

No scan skill ships with the kit. Run a plain text search for the old path, leaving out the moved folder itself:

- macOS or Linux: `grep -rn --exclude-dir=.git "<old-path>" AGENTS.md CLAUDE.md .claude docs business knowledge`
- Windows PowerShell: `Get-ChildItem -Recurse -File AGENTS.md,CLAUDE.md,.claude,docs,business,knowledge | Select-String -SimpleMatch "<old-path>"`

Locations:

- `AGENTS.md` and `CLAUDE.md`
- `.claude/skills/` and `.claude/agents/`
- `docs/`
- `business/` (other projects' PRDs, plans and status files)
- `knowledge/` (the memory index, decisions, handoffs)

## Worked examples

```
/project-close weekly-digest
/project-close business/projects/onboarding-package tier=full
/project-close business/clients/acme/invoice-reminder tier=lightweight
```
