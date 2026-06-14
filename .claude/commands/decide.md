---
description: Make a hard call, rank competing work, stress-test a plan, or audit where your time is going -- via the decision-toolkit skill.
argument-hint: "[decide|prioritize|premortem|focus-audit] [topic]"
---

# /decide

Front-end for the `decision-toolkit` skill. Four thinking instruments, each producing a structured output you can act on and edit.

Invoke the **decision-toolkit** skill, passing `$ARGUMENTS` through as the operation and topic.

- The first word of `$ARGUMENTS` selects the operation: `decide`, `prioritize`, `premortem`, or `focus-audit`. (With no first word, `/decide` defaults to the `decide` operation.)
- The rest of `$ARGUMENTS` is the topic.
- If the operation or topic is unclear, the skill asks; do not re-ask here.

Examples:

```
/decide should I take the retainer or keep chasing projects
/decide prioritize     (then list the items when asked)
/decide premortem launching the paid community next month
/decide focus-audit    (then describe last week, or paste your calendar)
```

The skill owns the method and the output format. This command only routes to it.
