---
name: capture-lesson
description: Captures a solved problem as a structured lesson in the lessons folder so future sessions avoid the same mistake. Use after fixing a tricky bug, discovering a gotcha, or solving something that took several attempts, or when asked to "capture this as a lesson".
---

# Capture a lesson

Capture a non-trivial problem and its solution as a structured lesson file. The main session extracts context, solution and prevention from the current conversation, since it is the only party that holds it. Where lessons are filed, how they are found later, and the lists used to label them are all in **`references/lesson-setup.md`**. Read it first.

**When to use:** after fixing a tricky bug, discovering a gotcha, or solving something that took multiple attempts. The lesson should be worth remembering across sessions. Asked in plain words ("capture this as a lesson", "save what we learned") or by name with an optional topic and category.

**When NOT to use:** for trivial fixes, one-off tasks, or things already written in the memory index or a rules file.

---

## Workflow

### Phase 0: Setup (main session)

1. If no topic was given, ask: "What problem did you just solve?"
2. If no category was given, infer one from the topic using the category list in `references/lesson-setup.md` and its picking rule. If ambiguous, ask.
3. Resolve the output path: `{lessons folder}/YYYY-MM-DD_{slugified-topic}.md`, with the lessons folder from `references/lesson-setup.md`.
4. Create the folder if it is missing.

### Phase 1: Extract (main session)

The main session writes the three sections itself, because it is the only party that holds the conversation. The questions each section answers are in **`references/extraction-prompts.md`**.

| Section | Extracts |
|----------|----------|
| A: Context | The problem, failed approaches, systems involved, how it surfaced |
| B: Solution | Root cause, the fix, why it worked, caveats |
| C: Prevention | Preventive check or rule, related vulnerable systems, spec updates to make |

### Phase 2: Assemble and write (main session)

1. Combine the three sections into a single lesson file.
2. Classify with the controlled lists in `references/lesson-setup.md`: pick one `problem_type`, one `root_cause`, one `resolution_type`.
3. Set **severity**: `critical` | `high` | `medium` | `low`.
4. Generate up to 5 searchable tags from the content.
5. Set `currency: current` on every new lesson. It marks whether the lesson still applies, separate from `severity` and `resolution_type`, which describe the problem. Set `superseded_by` and `superseded_date` only when this lesson is written to replace an earlier one.
6. Write the lesson file using the structure in **`assets/lesson-template.md`** (frontmatter plus the Problem, Failed Approaches, Root Cause, Solution, Prevention, Related Systems, Action Items and Related sections, each mapped to the section that fills it). Write the Related section in the link style named in `references/lesson-setup.md`.
7. Index pointer: follow the rule in `references/lesson-setup.md`.

### Phase 3: Report (main session)

Display the capture summary using the report block at the end of **`assets/lesson-template.md`**: file path, severity, problem type, root cause, tags, a 2-3 sentence summary, and any follow-up actions the prevention analysis surfaced.

---

## Error Handling

| Phase | Failure Mode | Recovery |
|-------|-------------|----------|
| 1 | A section comes out vague | Rewrite it naming the exact files, errors and tools from the conversation |
| 1 | Conversation context too short to extract from | Ask the person to describe the problem |
| 2 | Category can't be inferred | Ask the person to pick from the category list in `references/lesson-setup.md` |
| 2 | Output file already exists | Append `-2`, `-3` suffix |

---

## Validation Checklist

Before presenting the lesson:

- [ ] YAML frontmatter complete (all required fields populated)
- [ ] `category` is a name on the list in `references/lesson-setup.md`
- [ ] `currency: current` is set (and `superseded_by`/`superseded_date` are set only if this lesson supersedes an earlier one)
- [ ] Problem section has specific details (not vague descriptions)
- [ ] Solution section has actionable steps (not just "fixed it")
- [ ] Prevention section proposes concrete checks or rules
- [ ] Tags are searchable and specific (not "bug" or "fix")
- [ ] No AI cliches in the lesson text

---

## Bundled Resources

### references/
- `lesson-setup.md`: the one file that holds this setup's details. Where lessons are filed, how they are found later, the link style, the index-pointer rule, the category list and its contract with the search skill, the three classification lists, and examples
- `extraction-prompts.md`: the questions each Phase 1 section answers and where each section lands in the lesson file

### assets/
- `lesson-template.md`: the lesson file structure written in Phase 2, plus the Phase 3 report block

## Examples

See the Examples section of `references/lesson-setup.md`.
