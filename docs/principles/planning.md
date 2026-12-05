# Planning

Planning exists to stop costly mistakes, not to make paperwork. Match it to the size of the work. Requirements come before design, design comes before building, and each stage is checked before the next starts.

## How big is the work?

| Size | What it looks like | How much planning |
|---|---|---|
| Small | One file, well understood, an obvious approach | Just do it |
| Simple | A few files, a clear approach | A short written plan in the project's folder, then build. No sign-off stop |
| Medium | Many files or steps, some unknowns | A short PRD, then a plan, then build |
| Large | A new capability, several sessions, or a change that reaches across the whole business | A full PRD, a plan broken into tasks, then build. When the call is hard to undo, get an outside read first (the strategy-read skill). It informs the plan; it does not decide it |

Work that needs no planning: reading, research and analysis; a fix whose cause and cure are both obvious; tidying files; answering questions about the system.

A PRD (product requirements document) says what is being built, for whom and why, and ends with a checklist of tasks. The new-prd skill writes one with the person. The interview skill sharpens a document that already exists. The execute-plan skill runs a larger plan one step at a time, with a check at each milestone.

Plans live in the project's own folder, next to the work: under `business/projects/`, or in the client's folder under `business/clients/` when the work is for a client.

## The three tracking files

A tracked project keeps up to three files. The number grows with the size of the work: small work has none, a simple project has only the PRD, medium and larger projects have all three.

- `PRD.md`: what and why, plus the task checklist.
- `progress.md`: what was actually done, one entry at a time, never rewritten.
- `STATUS.md`: a snapshot of where things stand now. When the PRD and STATUS disagree about the current state, STATUS wins.

After a milestone, update whichever of the three the project has: the PRD's status line and its finished checkboxes, a new entry in `progress.md`, and the date in `STATUS.md`. Note any change of scope.

## Facts that arrive from outside

Some facts are settled outside your sessions: a contract is signed, an invoice is paid, work is delivered, a customer corrects something. Write each one into the project's `STATUS.md` in the session that learns it. A fact left in the conversation is lost to every later session.

STATUS records what is true in the business, not a diary of the work. Until it catches up, the source records (the signed agreement, the payment, the email) are what count. Before building on a fact that matters, check it against the most direct record you have. When the records contradict STATUS, for example payments arriving on a deal marked unsigned, stop and reconcile before going on.

## When a customer comments on the work

When a customer answers, corrects or comments on the work, read their own words first: what they wrote or said, not a summary of it and not just which of your options they picked. Ask what those words say about what they want. Then list every file the comment touches (drafts, plans, samples, material already sent) with what changes in each. Update them in the same session, or record why one waits.

A pick among your options shows which of your wordings they prefer. What they wrote themselves shows what they mean.

## When the work leaves the plan

Plans meet surprises. When the work has to depart from the plan, take the careful option, write down what changed, why, and what was done instead, and keep going. Write it as it happens, under a `## Deviations` heading in `progress.md`. A change that lives only in the conversation cannot be recovered later.

These count as departures too, and are logged the same way:

- Skipping or replacing a step of a skill, or giving a helper an input the skill does not name. When the skipped step was one where the person gives their own input (a choice, an approval), say so in the message that shows them the result.
- Starting a side investigation. When it reports, write one line on what it changes for the main work, then return to where you were.

## Settings changes

A change to settings files, hooks, environment values or the model in use is logged with what changed and why, even when the plan called for it. A settings change nobody can explain later breaks the person's trust in the system.
