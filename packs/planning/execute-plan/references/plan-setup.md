# Plan setup

Everything about your business and your tools that `execute-plan` needs. The method lives in `SKILL.md`, `references/packet-standard.md`, `references/lifecycle-handoffs.md` and `assets/plan-template.md` and is the same for any business. Edit this file, or replace it whole, to match how you work.

"The person" in the method is you, the owner of this business.

## Where plans live

- In the project's own folder, next to its PRD: `business/projects/<project>/`. Work for a client lives in that client's folder under `business/clients/<client>/`.
- Name a plan `plan.md`, or `YYYY-MM-DD_<short-name>-plan.md` when a project has more than one.
- The default plan is the newest approved plan file in the project's folder. If no project is named and more than one has an approved plan, ask which.
- Start a new plan from `assets/plan-template.md` in this skill's folder.
- Cost or token estimates, if you keep any, go in the plan for your own read only, never into a packet.

## When this route applies

`docs/principles/planning.md`: Large work runs through this skill by default. Medium work may, when it has several steps worth handing to a builder. Small and Simple work is done in the session, checking each step as it lands.

## Who builds which kind of step

| Step | Builder |
|---|---|
| Any build step with everything decided | the `packet-builder` agent (this pack) |
| Milestone checks | the `packet-builder` agent, given a check packet |
| A research step | the `web-researcher` agent, if you have it |
| Anything else | the `packet-builder` agent |

Add a row when you add an agent of your own for a kind of work.

## Model per step

This kit pins no model, because your plan or tool may not offer a given one.

- Reading, gathering and drafting steps: a mid-size model.
- Mechanical steps with no judgment (counts, exact-string edits, path lists): the smallest model that still reads well.
- Hard judgment steps: the most capable model you have.

If your tool cannot choose a model per subagent, every step runs on the session's model.

## Checks before outside writes

`docs/principles/quality-checks.md`, "What runs without the person" and "Before overwriting an identifier". The door test in `AGENTS.md`, principle 4: a step that sends, spends, posts, deletes without a backup or makes a promise waits for you, whatever the plan says.

QA checks by stage: the test plan comes from the PRD's Test Cases and Quality Gates tables. The checks before anything goes live are in `docs/principles/quality-checks.md`; for AI output, "Calibrate a model before a batch".

## Commits

If this folder is kept in git: stage only the files the step changed (never everything at once), one commit per logical unit, and commit only when the person has asked for commits.

## Calls that stay the person's

`AGENTS.md`, principles 4 and 5: anything that cannot be undone cheaply, a change to approved words, looks or prices, and any line that limits which customers or work you take. Look, words and page builds keep the steps where you give your own input.

## Routes that bring their own checks

`writing-memo` (writing pack), if it is turned on. A step that runs it takes that route's checks in place of a milestone reviewer.

## Cross-model pass

None by default. A second model from a different maker, if you have one, can review a flagship, outward-facing or irreversible change after you have looked: give it the contract, the resolved spec and the changed files, read-only, and do not give it your conclusion.

## Tool for large fan-outs

Many similar items (an audit, a migration over many files) go to your tool's batch or workflow feature, if it has one. Otherwise use a small script that runs a first batch, checks it, then runs the rest (`docs/principles/quality-checks.md`, "The loop").

## Task list tool

Claude Code's task list, if your version has one. Otherwise the plan's own checkboxes are the list.

## Handoff skill

`session-handoff`, which writes to `knowledge/handoffs/`.

## Related pages

- `docs/principles/planning.md`: sizes of work, the tracking files, the deviations log.
- `docs/principles/quality-checks.md`: the graduated checks.
- The `session-handoff` skill: the handoff between sessions.
- `assets/plan-template.md` in this skill: the plan standard.
- The `packet-builder` agent: `.claude/agents/packet-builder.md` once this pack is turned on.

## Where the rules came from

From the system this kit was built from:

- The zero-context plan standard and the one-fresh-builder-per-step loop were kept from trials of two published agent-engineering methods.
- Splitting a large install into plan, execute and validate sessions came from a large reorganization of that system.
- Plan-for-the-plan came from published agent-engineering research: asking for the production plan first reliably got the deep version.
- The checker agent replaced checks in the orchestrating session after a measured run showed the orchestrator was the costliest agent.
- No estimate in a packet: an agent that could see an estimate worked to it as a ceiling.

## Where the numbers came from

Two measured build sessions of one website, a day apart, in the system this kit was built from. The session that settled decisions first and handed builders packets shipped for about a third less than the one that let builders decide. In the same work, a map passed every automated gate while drawing a blank frame, which is why visual checks open a visible browser.

Add your own lines here when a run goes wrong in a way worth remembering.
