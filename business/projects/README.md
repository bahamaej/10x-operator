# business/projects/

One folder per project. A project is a piece of work big enough to earn its own requirements and tracking, whether it is internal or runs alongside a client engagement.

## What goes in each project folder

A folder named for the project (kebab-case), holding the tracking artifacts the work warrants:

- `PRD.md`: the requirements and the task checklist, written by the new-prd skill (planning pack: `python3 scripts/kit.py pack on planning`).
- `STATUS.md`: the current-state snapshot that `status-reporting` reads.
- `progress.md`: an append-only log of what actually got done.
- `deliverables/`: the finished output of the project.

Scale the artifacts to the work: a small project may carry only a `PRD.md`; a larger one carries all four.

## Convention

- One folder per project. Name it for the project in kebab-case.
- Start requirements with `/new-prd` rather than hand-writing a PRD, so the structure stays consistent.

The `.gitkeep` file just keeps the empty folder in version control; delete it once you have real projects.
