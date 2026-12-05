# Lesson setup

Everything about lessons that belongs to your setup rather than to the method. The method in `SKILL.md`, `references/extraction-prompts.md` and `assets/lesson-template.md` reads its specifics from here. This file is yours: change the lists to fit your work, or replace the file whole.

## Lessons folder

`knowledge/lessons/` in this repo. Create it if it is missing.

## How lessons are found later

- The `learnings-researcher` skill searches this folder when a problem comes up again, or when you ask "have we seen this before?".
- They are plain Markdown files, so you can also open and search them by hand.

## Link style for the Related section

Relative Markdown links to other files in `knowledge/`, for example `[the pricing decision](../decisions/2026-01-15_pricing-call.md)` or another lesson in this folder.

## Index pointer

When a lesson is `critical` or `high`, add one line to `knowledge/MEMORY.md` under "Decisions, lessons, and where you left off": the date, the title and the file path. Lower severities are found by search and need no pointer, which keeps the index short.

## Category list

The names the `category` field may take. The `learnings-researcher` skill filters on these exact names, so add new ones freely, but rename or remove one only after updating the lessons already filed under it.

| Category | Covers |
|---|---|
| `tooling` | A tool, integration or command behaving unexpectedly; setup and settings gotchas |
| `process` | A way-of-working lesson: the order to do things in, a missing step |
| `client-work` | Delivery, scope and communication lessons from work for customers |
| `content` | What landed or flopped; voice and channel lessons |
| `decisions` | A call that went wrong and what the early warning sign was |
| `system` | The workspace itself: an agent, skill, rule or setting that misbehaved |

### Picking a category

Infer it from the topic. If two fit, pick the one where the fix landed, not where the symptom showed. If none fits, ask the person. A new category is added to the table above before it is used.

## Classification lists

**problem_type** (pick one):
`config-error` | `integration-failure` | `data-loss` | `performance` | `permission-gap` | `logic-bug` | `process-gap` | `tooling`

**root_cause** (pick one):
`misconfiguration` | `missing-validation` | `external-change` | `permission-gap` | `wrong-assumption` | `documentation-gap` | `tool-limitation` | `human-error`

**resolution_type** (pick one):
`config-fix` | `change` | `workaround` | `process-change` | `documentation` | `escalation`

## Examples

In plain words:

- "Capture this as a lesson: the weekly report script skipped archived clients."
- "Save what we learned about calendar invites going out in the wrong timezone. File it under tooling."

As a command: `/capture-lesson "the weekly report script skipped archived clients"`, or `/capture-lesson` alone, which asks what was solved.
