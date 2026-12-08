# Prompt patterns

Four short addenda that every lane prompt and the synthesis carry. They are one paragraph each, not machinery.

## Recency-window preamble

When the question is recency-sensitive, state the window in the lane prompt:

> "Recency window: prefer sources from the last N days or months (today is YYYY-MM-DD). Older foundational sources are acceptable only where still canonical; say so when used. Date every citation."

## Novelty classification

For "what's new in X" scans, require a label on each item so renamed or re-released things do not pass as new:

> "For each item: classify as NEW / INCREMENTAL / RENAMED / RE-RELEASED, with the evidence for the classification."

## Mandatory self-skepticism section

For capability scans and any research that informs adoption, the synthesis ends with:

> "Self-skepticism section: list (a) capabilities or tools that are state of the art but NOT covered above, (b) claims above most likely to be wrong or hype-driven, (c) what a skeptic with hands-on experience would push back on."

This is the structural substitute for peer review on fast scans. For a high-stakes synthesis, add a check by a second model family when the setup file names a surface for one (section Second-model-family check).

## Self-context contract

Control what the person's own context enters a research run. Identity framing pollutes results even in small doses.

| Self-context type | Disposition |
|---|---|
| **Identity** (the person's bio, role, business story) | Thin or drop. Never in research prompts; pattern and landscape research does not depend on who asks |
| **Operational** (the person's stack, constraints) | Keep only when topic-relevant (a tool evaluation needs the integration target); landscape research stays tool-agnostic |
| **Purpose** (the use case, the decision this feeds) | Keep per task. Purpose framing is the safe, useful context |
| **History** (prior research on this topic) | Keep, scoped. Link earlier outputs for continuity when they exist |

Never include: a preferred outcome (it builds an echo chamber), another client's or partner's data (isolation), or competitive positioning in a landscape question.

Scope stays wide for the same reason: map the whole capability first, and never write an out-of-scope exclusion list into a landscape question. Shape the result to the person's use case in the synthesis.
