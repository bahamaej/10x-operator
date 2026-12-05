# PRD setup

Everything about your business and your tools that `new-prd` needs. The method lives in `SKILL.md`, `references/quality-checklist.md` and `assets/` and is the same for any business. Edit this file, or replace it whole, to match how you keep your files.

"The person" in the method is you, the owner of this business.

## Planning rules

- Size tiers and how much planning each gets: `docs/principles/planning.md` (Small, Simple, Medium, Large). The top tier is Large: a PRD for Large work gets a strategy read (the `strategy-read` skill in this pack) before the plan.
- Plans live in the project's own folder, next to the PRD. They start from the `execute-plan` skill's `assets/plan-template.md` (in this pack). Step routing (who builds each step, on which model) is settled in the plan.
- The graduated-execution pattern (define correct, run small, check real output, then scale): `docs/principles/quality-checks.md`.
- Doctrine divergence labels: no separate procedure page. The steps in `SKILL.md` Phase 1.5 are the whole procedure. The calls that go to you first are in `AGENTS.md`, principles 4 and 5.
- After you reset a direction, earlier decisions are inputs, not locks: `docs/principles/research-and-verification.md`, "When the person resets a direction".

## Where to look for existing work

- `business/projects/`: earlier projects and their PRDs.
- `business/clients/<client>/`: only when the PRD is for that client. Never read across clients.
- `templates/` and `docs/`.
- `.claude/skills/` and `.claude/agents/`: what your setup can already do.

No scan skill ships with the kit. Use your tool's file search.

## Where the canon lives

- `business/profile.md`, under Standing instructions.
- `knowledge/MEMORY.md` (the index) and the files it points to.
- `knowledge/decisions/`: earlier decisions and outside reads.
- `knowledge/lessons/`: the `learnings-researcher` skill searches it.

## Tools for the context scan

- **Session history:** the `session-intelligence` skill, and the summaries in `knowledge/summaries/`. Skip this lookup if you have none yet.
- **Technical research:** the `technical-research` skill. Use it before building on any outside tool, package, API or code.
- **Blindspot pass:** no separate page. Ask the three questions in `SKILL.md` Phase 1.5, item 5. When you already have a document and want it sharpened rather than a new PRD written, the `interview` skill is the better tool.

## Question tools

- Option cards: in Claude Code, the `AskUserQuestion` tool. In a tool without one, a short numbered list in the chat.
- Why the question form matters: an option card puts the model's wording in your mouth. Open questions in prose keep your own words, so strategy and positioning questions are asked in prose.

## Validation checks

No validation skill ships with the kit. Fill the template's Validation Strategy table by judgment, using `docs/principles/quality-checks.md`: "Calibrate a model before a batch" for AI output, "Before overwriting an identifier" for data changes, and "Before switching on a scheduled job" for automations.

## Where the PRD is saved

First match wins:

```
If --context-path was given:
  -> {context-path}/PRD.md

Else if you are working inside a client's folder (business/clients/{client}/):
  -> that client's project folder, as PRD.md

Else if you are working inside a project folder (business/projects/{name}/):
  -> that folder, as PRD.md

Else:
  -> create business/projects/{concept}/ and save as business/projects/{concept}/PRD.md
```

A client's PRD stays inside that client's folder and never points into another client's folder.

## Primary owner by type

The PRD names who owns the build, nothing finer.

| PRD type | Primary owner |
|----------|---------------|
| `offer` | the `offer-builder` skill (revenue pack), if it is turned on; otherwise you |
| `integration`, `automation`, `feature`, `tool`, `script` | the session, running the plan through `execute-plan` with the `packet-builder` agent |
| `skill` | the `build-skill` skill |
| `agent` | the `new-agent` skill |
| `framework`, anything else | decide at plan time |

## Reference documents by type

| Document | When to load |
|----------|--------------|
| `business/offers/` | Type is offer |
| `business/brand/` | The PRD touches positioning, voice or what customers see |
| `docs/principles/growing-your-system.md` | The build will be delivered as skills or agents |

## Worked examples

### A feature

```
/new-prd weekly-digest --type feature
```

The interview opens on the real problem the digest solves, what a correct digest looks like, and how success is measured. Saves to `business/projects/weekly-digest/PRD.md`; the owner is the session, through `execute-plan`.

### A client automation

```
/new-prd invoice-reminder --type automation --context-path business/clients/acme/invoice-reminder
```

The interview covers the trigger, the actions taken, and which systems must connect. Saves to `business/clients/acme/invoice-reminder/PRD.md`.

### A new offer

```
/new-prd onboarding-package --type offer
```

The interview covers the buyer, the problem the offer fixes, what is delivered and by when, and how the price is set against the value. Saves to `business/projects/onboarding-package/PRD.md`; the owner is the `offer-builder` skill.

## Where the stances came from

- **Thinking partner, not stenographer:** in the system this kit was built from, a review of sixty days of sessions found that the costliest failure was a direction locked without exploring options, then corrected only after the full build.
- **Ambition default:** the same system's owner asked for bolder designs, sequenced rather than cut, after seeing plans shrink to fit budgets nobody had set.

Add your own lines here when a PRD goes wrong in a way worth remembering.
