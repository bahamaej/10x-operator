# [Concept Name] — Product Requirements Document

## Overview

| Field | Value |
|-------|-------|
| **Type** | [Feature / Integration / Automation / Tool / Offer / Project] |
| **Owner** | [Who is responsible] |
| **Status** | [Draft / Review / Approved / In Progress / Deployed / Complete] |
| **Created** | [Date] |
| **Interview Mode** | [quick / standard / deep / none] |
| **Target Location** | [Output path for deliverables] |

---

## Problem Statement

### What problem does this solve?

[Describe the problem in 2-3 sentences. Focus on the pain point, not the solution.]

### Who has this problem?

[Identify the target user or audience. Be specific about their context.]

### Why does this matter now?

[Explain the urgency or strategic importance.]

---

## Objectives

What are we trying to achieve?

1. **Primary Objective:** [The main goal]
2. **Secondary Objective:** [Supporting goal]

---

## Requirements

### Functional Requirements

What must this do?

- [ ] [Requirement 1 — specific, measurable behavior]
- [ ] [Requirement 2]
- [ ] [Requirement 3]

### Non-Functional Requirements

What qualities must it have?

- [ ] **Performance:** [Speed, scale, reliability expectations]
- [ ] **Security:** [Access control, data handling requirements]
- [ ] **Usability:** [User experience requirements]
- [ ] **Compatibility:** [Integration or platform requirements]

---

## Scope

### In Scope

What we ARE building:

- [Item 1]
- [Item 2]

### Out of Scope

What we are NOT building (to avoid scope creep):

- [Item 1]
- [Item 2]

---

## Success Criteria

How do we know this is complete and successful?

| Criterion | Measurement | Target |
|-----------|-------------|--------|
| [Criterion 1] | [How measured] | [Target value] |
| [Criterion 2] | [How measured] | [Target value] |

---

## Technical Considerations

### Dependencies

What does this rely on?

- [Dependency 1 — existing system, API, tool]
- [Dependency 2]

### Constraints

What limitations exist?

- [Constraint 1 — technical, business, or resource limitation]
- [Constraint 2]

### Architecture Notes

[High-level notes on how this might be built. Not detailed design — just enough to validate feasibility.]

---

## Risk Register

What could go wrong and how do we mitigate it?

| Risk | Likelihood | Impact | Mitigation Strategy |
|------|------------|--------|---------------------|
| [Risk 1 — from pre-mortem analysis] | H/M/L | H/M/L | [How to prevent or handle] |
| [Risk 2] | H/M/L | H/M/L | [How to prevent or handle] |

---

## Test Cases & Quality Gates

### Test Cases

Define expected inputs and outputs for key deliverables. Each test case should specify what "correct" looks like.

| ID | Component | Input | Expected Output | Pass Criteria |
|----|-----------|-------|----------------|---------------|
| TC-1 | [Component] | [Sample input or scenario] | [What correct output looks like] | [How to verify pass/fail] |
| TC-2 | [Component] | [Sample input or scenario] | [What correct output looks like] | [How to verify pass/fail] |
| TC-3 | [Component] | [Edge case or failure scenario] | [Expected behavior on failure] | [How to verify pass/fail] |

### Quality Gates

Define the graduated execution pattern and acceptance criteria before scaling.

| Gate | Stage | Batch Size | Verification | Pass Criteria |
|------|-------|------------|--------------|---------------|
| G-1 | Test batch | [5 items] | [Manual review of all outputs] | [What must be true to proceed] |
| G-2 | Medium batch | [20 items] | [Spot-check N items] | [What must be true to proceed] |
| G-3 | Full run | [All items] | [Aggregate metrics] | [Final acceptance criteria] |

### What Wrong Looks Like

Define failure modes so they can be caught early:

- [Failure mode 1 — e.g., "All items get the same score/recommendation"]
- [Failure mode 2 — e.g., "Required fields are empty or null"]
- [Failure mode 3 — e.g., "Generic observations instead of actionable insights"]

---

## Assumptions

What are we taking for granted that needs validation?

- [ ] [Assumption 1 — stated as fact but unverified]
- [ ] [Assumption 2]

---

## Open Questions

What needs to be resolved before or during implementation?

1. [ ] [Question 1]
2. [ ] [Question 2]

---

## Implementation Routing

**Primary agent:** [Recommended agent — cross-reference the routing table in `CLAUDE.md`]

| # | Deliverable | Agent | Skills/Commands | Depends On | Notes |
|---|-------------|-------|-----------------|------------|-------|
| 1 | [Deliverable from requirements] | [agent-name] | [skill or /command] | -- | |
| 2 | [Deliverable from requirements] | [agent-name] | [skill or /command] | Step 1 | [handoff details] |

---

## Progress Log

<!-- Append a row each time a milestone, phase, or significant deliverable is completed. -->
<!-- Mark functional requirements above as - [x] when shipped, and reference the date here. -->

| Date | Milestone | Requirements Completed | Notes |
|------|-----------|----------------------|-------|
| [YYYY-MM-DD] | [What shipped or was completed] | [e.g., FR-1, FR-3] | [Scope changes, decisions, handoff notes] |
