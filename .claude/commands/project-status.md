---
description: Report the current phase and health of your tracked projects by reading their STATUS.md / progress.md / PRD.md artifacts.
argument-hint: "[project name or path, or blank for all]"
---

# /project-status

A thin reader of the **3-artifact tracking convention** (`.claude/rules/planning-lifecycle.md`): `STATUS.md` (the snapshot), `progress.md` (what got done), `PRD.md` (what was asked). It reports current state; it does not change it.

## What it does

1. **Scope the read from `$ARGUMENTS`:**
   - A project name or path -> report that one project.
   - Blank -> scan every project under `business/projects/` and, if present, `business/clients/<client>/`.
2. **For each project, read the artifacts that exist** (any of the three may be absent on a lighter project; that is fine, just note it).
3. **Report, do not assess.** Pull the phase and status straight from `STATUS.md`; pull "last touched" from its timestamp; pull the next step from `STATUS.md` and the open `PRD.md` checklist items. Do not invent status the artifacts do not state.

## Output

For a single project, a short snapshot:

```markdown
## [Project Name]
- **Status:** [from STATUS.md, or "untracked" if no STATUS.md]
- **Phase:** [current phase]
- **Last touched:** [date]
- **Next:** [the next step]
- **Open items:** [count of unchecked PRD.md tasks, or "no PRD"]
```

For all projects, one row each, sorted with anything stale or off-track first:

```markdown
| Project | Status | Phase | Last touched | Next |
|---|---|---|---|---|
| [name] | [status] | [phase] | [date] | [next step] |
```

## Notes

- This command reads only. To write a sendable client report with a green/yellow/red signal, use the `status-reporting` skill. To update a project's state, edit its `STATUS.md` directly.
- Flag, do not fix: if a project's `STATUS.md` is missing or its "last touched" is well outside your cadence, note it as stale so it is visible. Surfacing the gap is the job; closing it is a separate, deliberate edit.
