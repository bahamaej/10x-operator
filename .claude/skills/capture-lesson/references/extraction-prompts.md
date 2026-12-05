# Extraction Questions

The three Phase 1 sections. The main session answers each from the current conversation, as structured markdown.

## A: Context

1. What was the problem? (exact error messages, symptoms, what broke)
2. What was tried that did not work? (failed approaches, dead ends)
3. Which files and systems were involved?
4. How was the problem discovered?

Be specific: exact error text, file paths and tool names.

## B: Solution

1. What was the root cause?
2. What was the fix? (exact changes made, commands run)
3. Why did the fix work? (the underlying mechanism)
4. Are there caveats or edge cases with the fix?

Include code snippets or config changes where they matter.

## C: Prevention

1. What check, gate or test would have caught this earlier?
2. What pattern or rule avoids this class of problem?
3. Which related systems might have the same weakness?
4. Should an existing rule, skill or agent spec change?

Propose specific checks or rules.

## Where each section lands

| Section | Fills in the lesson file |
|---|---|
| A | Problem, Failed Approaches |
| B | Root Cause, Solution |
| C | Prevention, Related Systems, Action Items |

If the conversation is too short to answer these, ask the operator to describe the problem rather than filing a thin lesson.
