---
name: project-close
description: Closes out a finished project. It writes COMPLETION.md, surfaces the project's lessons and decisions, marks STATUS.md completed, moves the folder to the closed-projects folder, and scans for references still pointing at the old path. Use for "close out this project", "project close", "wrap up this project", or "this project is done".
argument-hint: "[project] [tier=lightweight|standard|full]"
license: MIT
metadata:
  pack: planning
---

# Project Close

## Arguments

$ARGUMENTS

If the line above is empty or still shows a placeholder, take the project from what the person asked for; if none is named, ask which project.

| Argument | Required | Meaning |
|---|---|---|
| `project` | yes | Project path or name, for example `weekly-digest` or a full path to its folder |
| `tier` | no | Override the auto-detected tier: `lightweight`, `standard`, or `full` |

## Load the setup file first

`references/close-setup.md` holds everything about this business and its tools that the close needs: where projects live, where closed projects go, the tier by project type, when to ask first, removing files, session history, lesson search, where decisions go, the project index, the orphaned-reference scan, and worked examples. Where this page says "the setup file", look there. If it is missing, close in place (COMPLETION.md and STATUS.md only, no move) and say so.

## Tier model

| Tier | Produces |
|---|---|
| **Lightweight** | COMPLETION.md only |
| **Standard** | COMPLETION.md plus `capture-lesson` |
| **Full** | COMPLETION.md plus `capture-lesson` plus ADR entries |

Which project types map to which tier: the setup file, "Tier by project type".

## Agent routing

| Phase | Who | Responsibility |
|---|---|---|
| 0 | Main session | Locate project, parse STATUS.md, detect tier |
| 1 | Main session | Generate COMPLETION.md from project artifacts and session history |
| 2 | Main session | Surface existing lessons, invoke `capture-lesson` (Standard and Full tiers) |
| 3 | Main session | Move project, update STATUS.md and the project index |
| 4 | The orphaned-reference scan the setup file names | Post-close orphaned-reference scan |

**The close runs without a confirmation step:** the session closes, writes COMPLETION.md, moves the folder and reports after, since a move keeps every file and one revert undoes it. It asks first only in the cases the setup file lists under "When to ask first": always when the folder holds another session's uncommitted work, sits in a client's or partner's folder, or has open items in STATUS.md. A file that would be deleted rather than moved follows the setup file's "Removing files".

Artifact shapes (COMPLETION.md, ADR entry, final report) live in `references/artifact-templates.md`. Read it before writing anything in Phases 1 through 4.

## Workflow

### Phase 0: Setup

1. **Resolve the project path.** Try in order: the exact path if one was provided; then a search of the folders the setup file lists under "Where projects live" for a folder matching the name argument. If multiple match, ask the person to disambiguate.
2. **Read STATUS.md** if it exists. Extract the YAML frontmatter fields `status`, `brand`, `type`, `lifecycle`, and `last_active` (whichever it has).
3. **Auto-detect the tier** using the setup file's "Tier by project type". If a `tier` argument was provided, use that instead.
4. **State the close and carry on:** one line naming the project, its path, the tier (and the type and lifecycle it was detected from) and the destination from the setup file's "Where closed projects go". Ask instead only when one of the cases above applies.

### Phase 1: Generate COMPLETION.md

Scan the project directory and session history to gather context.

1. **Read existing artifacts** in priority order, stopping once there is enough context: `STATUS.md` for description, brand, and type; `PRD.md` for goals, requirements, and scope; `README.md` for the overview; then any `*report*`, `*synthesis*`, or `*summary*` files, skimmed for outcomes.
2. **Pull session history** for the project with the command the setup file names under "Session history". It surfaces the agents used, files modified, time invested, requests made, and decisions made across every session that touched the project. Skip if none is set up.
3. **Check the git log** for the project directory (the same command works in bash and PowerShell):

   ```
   git log --oneline --since="6 months ago" -n 20 -- {project-path}/
   ```

4. **List key artifacts**, meaning files in the project directory excluding `.DS_Store` and `node_modules`.
5. **Draft COMPLETION.md** using the template in `references/artifact-templates.md`; it is written in Phase 3 and goes into the report after the move.

### Phase 2: Lessons and ADRs (Standard and Full only)

Skip this phase entirely when the tier is Lightweight.

**2a. Surface existing lessons** (all non-Lightweight tiers). Search for lessons already captured during the project's lifetime, with the command the setup file names under "Lesson search".

If there are results, present them as "These lessons were captured during this project's lifetime" with titles and file paths. They get referenced in the COMPLETION.md Lessons Learned section.

**2b. Capture new lessons** (Standard tier). Ask the person: "Are there additional lessons worth capturing? If yes, describe the key insight." If they provide input, invoke the `capture-lesson` skill with `{project-name}: {lesson as the person described it}`. If they say no, skip.

**2c. ADR entries** (Full tier, in addition to 2a and 2b). Ask the person: "Were there architectural decisions made during this project that should be recorded as ADRs?" For each decision they name, write an ADR file to the decisions folder the setup file names under "Where decisions go", as `YYYY-MM-DD_{decision-slug}.md`, using the ADR format in `references/artifact-templates.md`.

### Phase 3: Move and update

1. **Write COMPLETION.md** to the project directory, if it is not already written.
2. **Update STATUS.md**, changing `status: active` to `status: completed` and setting `last_active` to today.
3. **Move the project directory** to the destination the setup file names, with the move command it gives.
4. **Update the project index** the setup file names under "Project index", if the project is listed there: remove its row from the active list, add a row to the completed list, and update any count.
5. **Report the move**, then continue to Phase 4.

### Phase 4: Post-close health scan

Run the orphaned-reference scan the setup file names, with this brief:

```
Scan for orphaned references to the project that was just moved.

Old path: {original-path}
New path: {destination}

Search these locations for stale references:
{the locations the setup file lists under "Orphaned-reference scan"}

Report: number of stale references found, files affected, and suggested fixes.
```

Present the findings. If orphaned references were found, fix them or flag them for the person. Then display the final report from `references/artifact-templates.md`.

## Error handling

| Phase | Failure mode | Recovery |
|---|---|---|
| 0 | Project path not found | List available projects, ask the person to pick |
| 0 | No STATUS.md found | Default to Lightweight tier, warn the person |
| 0 | Project already in the closed-projects folder | Report already closed, abort |
| 1 | Session history command fails or returns no data | Continue with file-based context only (git log plus artifacts) |
| 1 | No artifacts to derive COMPLETION.md from | Ask the person to describe the project outcome |
| 2 | Lesson search returns no results | Normal, since not all projects generate captured lessons |
| 2 | `capture-lesson` fails | Log the failure, continue with Phase 3; lesson capture is optional |
| 3 | Destination directory already exists | Ask the person to resolve by rename, merge, or abort |
| 3 | Project index not found | Skip the index update, warn the person |
| 4 | The orphaned-reference scan fails or times out | Report that the scan was skipped, suggest a manual text search |

## Examples

The setup file, "Worked examples".
