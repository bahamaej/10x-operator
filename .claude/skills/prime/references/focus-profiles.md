# Focus profiles

Maps a focus word to the sources the prime skill reads for it. Edit freely: add, remove or rename profiles to match how you work. No code changes are needed.

## Baseline (always read)

The same files the session-start hook loads.

| Source | How to read it | Why |
|--------|----------------|-----|
| Setup state | First line of `business/profile.md`: the comment `kit:not-set-up-yet` means not set up yet | Whether the business is recorded at all |
| Memory index | `knowledge/MEMORY.md`, up to 150 lines | What was decided and learned |
| Newest handoff | The newest file in `knowledge/handoffs/` (latest date in its name), opening lines | Where work stopped |
| Git state | `git log --oneline -8` and `git status --short` (skip if not a git repository) | Recent work and uncommitted changes |

## Focus: client <name>

| Source | Path | Priority |
|--------|------|----------|
| Client folder | `business/clients/<name>/` | HIGH |
| Status | `business/clients/<name>/STATUS.md` | HIGH |
| Notes and briefs | Meeting notes, briefs or discovery notes in that folder | HIGH |
| Drafts | Proposal or message drafts in that folder | MEDIUM |
| Related decisions and lessons | `knowledge/decisions/` and `knowledge/lessons/` entries that name the client | MEDIUM |

Read only this client's folder. Each client's material stays apart from every other client's.

## Focus: content

| Source | Path | Priority |
|--------|------|----------|
| Brand voice | `business/brand/voice.md` (skim) | HIGH |
| Recent pieces | The newest files in `business/content/` | MEDIUM |
| Recent session summaries | The newest files in `knowledge/summaries/daily/` | LOW |

## Focus: projects

| Source | Path | Priority |
|--------|------|----------|
| Project folders | `business/projects/`, then the relevant `STATUS.md` | HIGH |
| Plan in flight | A `plan.md` in the active project folder | MEDIUM |
| Related decisions | `knowledge/decisions/` entries that touch the project | MEDIUM |

## Adding a profile

1. Add a `## Focus: <word>` section.
2. List each source with its path and a priority (HIGH, MEDIUM or LOW).
3. HIGH is always read, MEDIUM when it looks relevant, LOW skimmed or skipped.
