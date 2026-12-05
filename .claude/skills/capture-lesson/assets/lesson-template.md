# Lesson File Template

The structure written to `{lessons folder}/YYYY-MM-DD_{slug}.md` in Phase 2. The lessons folder, the category list, the classification lists and the link style all come from `references/lesson-setup.md`. Bracketed placeholders are filled from the three Phase 1 sections.

```markdown
---
title: [Descriptive title]
date: YYYY-MM-DD
category: [from the category list]
severity: [critical|high|medium|low]
problem_type: [from the list]
root_cause: [from the list]
resolution_type: [from the list]
tags: [tag1, tag2, tag3]
files_involved: [file1.md, file2.py]
currency: current
# Optional companions to currency (only when the lesson has been superseded):
# superseded_by: <path-or-slug of the lesson/decision that replaces this one>
# superseded_date: YYYY-MM-DD
---

# [Title]

## Problem

[From section A: what broke, symptoms, exact errors]

## Failed Approaches

[From section A: what didn't work and why]

## Root Cause

[From section B: why this happened]

## Solution

[From section B: what fixed it, with code/config if relevant]

## Prevention

[From section C: how to avoid this class of problem]

## Related Systems

[From section C: other areas that might be vulnerable]

## Action Items

- [ ] [Specific follow-up actions from section C]

## Related

- [Links to related records, in the link style named in references/lesson-setup.md]
```

## Phase 3 report

Displayed to the person after the file is written.

```markdown
## Lesson Captured: [title]

**File:** `{lessons folder}/YYYY-MM-DD_{slug}.md`
**Severity:** [level] | **Type:** [problem_type] | **Root Cause:** [root_cause]
**Tags:** [tag list]

### Summary
[2-3 sentence summary of the lesson]

### Follow-Up Actions
- [ ] [Any recommended rule/skill/agent updates from prevention analysis]
```
