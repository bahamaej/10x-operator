---
name: capture-lesson
description: Capture a solved problem as a structured lesson in knowledge/lessons/ so a future session avoids the same mistake.
argument-hint: "[topic] [--category category]"
user-invocable: true
disable-model-invocation: true
---

# /capture-lesson

Capture a non-trivial problem and its solution as a structured lesson in your owned `knowledge/lessons/` layer. Lessons written here surface automatically before similar work in future sessions, so the system stops repeating mistakes.

**When to use:** after fixing a tricky problem, discovering a gotcha, or solving something that took several attempts. The lesson should be worth remembering across sessions.

**When not to use:** for trivial fixes, one-off tasks, or anything already captured in a rule or the README.

---

## Categories

Lessons file into a small, general set of operator categories. Pick the closest; if none fits, name a new one; this list is `[CUSTOMIZE]`-friendly.

| Category | Covers |
|---|---|
| `tooling` | A tool, integration, or command behaving unexpectedly; setup and config gotchas |
| `process` | A workflow or way-of-working lesson: what order to do things in, what step was missing |
| `client-work` | Delivery, scope, and communication lessons from real engagements |
| `content` | What landed or flopped, voice and channel lessons |
| `decisions` | A call that went wrong and what the early warning sign was |
| `system` | The workspace itself: an agent, skill, rule, or setting that misbehaved |

---

## Workflow

### Phase 0: Setup

1. If no `topic` is given, ask: "What problem did you just solve?"
2. If no `category` is given, infer it from the topic using the table above. If ambiguous, ask.
3. Resolve the output path: `knowledge/lessons/YYYY-MM-DD_{slugified-topic}.md`. Create the directory if needed. If the file already exists, append `-2`, `-3`.

### Phase 1: Extract

Pull the lesson from the current conversation. You can do this directly, or spawn parallel sub-agents for a richer extraction on a complex incident. Either way, capture three things:

**Context:** what was the problem (exact errors, symptoms, what broke); what was attempted that did not work; what files or systems were involved; how it was discovered.

**Solution:** the root cause; the fix (exact changes or steps); why the fix works; any caveats or edge cases.

**Prevention:** how this could have been caught earlier (a check, a test, a gate); the rule or pattern that avoids this whole class of problem; related areas that might share the same weakness; whether any rule, skill, or agent should be updated.

### Phase 2: Assemble and write

Classify with these controlled vocabularies:

- **problem_type:** `config-error` | `integration-failure` | `data-loss` | `performance` | `permission-gap` | `logic-bug` | `process-gap` | `tooling`
- **root_cause:** `misconfiguration` | `missing-validation` | `external-change` | `permission-gap` | `wrong-assumption` | `documentation-gap` | `tool-limitation` | `human-error`
- **resolution_type:** `config-fix` | `change` | `workaround` | `process-change` | `documentation` | `escalation`
- **severity:** `critical` | `high` | `medium` | `low`

Write the file:

```markdown
---
title: [Descriptive title]
date: YYYY-MM-DD
category: [from the table]
severity: [critical|high|medium|low]
problem_type: [from enum]
root_cause: [from enum]
resolution_type: [from enum]
tags: [tag1, tag2, tag3]
---

# [Title]

## Problem
[What broke, the symptoms, exact errors.]

## What didn't work
[Failed approaches and why.]

## Root cause
[Why this happened.]

## Solution
[What fixed it, with the concrete steps or config.]

## Prevention
[How to avoid this whole class of problem.]

## Related areas
[Other places that might share the same weakness.]

## Action items
- [ ] [Any follow-up: a rule to add, a skill to update, a check to introduce.]
```

### Phase 3: Report

```markdown
## Lesson captured: [title]

**File:** knowledge/lessons/YYYY-MM-DD_{slug}.md
**Severity:** [level] | **Type:** [problem_type] | **Root cause:** [root_cause]

[2-3 sentence summary.]

### Follow-up
- [ ] [Any recommended rule/skill/agent update.]
```

---

## Quality Checklist

- [ ] Frontmatter complete (all required fields populated)
- [ ] Problem section has specific details, not a generic description
- [ ] Solution section has actionable steps, not just "fixed it"
- [ ] Prevention section proposes a concrete check or rule
- [ ] Tags are searchable and specific (not "bug" or "fix")
- [ ] No AI clichés in the text

## Examples

```
/capture-lesson "the weekly report script silently skipped archived clients"
/capture-lesson "calendar invites went to the wrong timezone" --category tooling
/capture-lesson    # prompts for the topic
```
