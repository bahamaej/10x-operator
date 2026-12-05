# [Concept Name]: Product Requirements Document

## Overview

| Field | Value |
|-------|-------|
| **Type** | [Feature / Integration / Automation / Pathway / Tool / Framework / Offer] |
| **Owner** | [Who is responsible] |
| **Status** | [Draft / Review / Approved / In Progress / Phase N/M / Deployed / Complete] |
| **Created** | [Date] |
| **Interview Mode** | [quick / standard / deep / none] |
| **Questions Asked** | [N] |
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
3. **Secondary Objective:** [Supporting goal]

---

## Requirements

### Functional Requirements

What must this do?

- [ ] FR-1: [Requirement 1: specific, measurable behavior]
- [ ] FR-2: [Requirement 2]
- [ ] FR-3: [Requirement 3]
- [ ] FR-4: [Requirement 4]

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
- [Item 3]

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
| [Criterion 3] | [How measured] | [Target value] |

---

## Technical Considerations

### Dependencies

What does this rely on?

- [Dependency 1: existing system, API, tool]
- [Dependency 2]

### Constraints

What limitations exist?

- [Constraint 1: technical, business, or resource limitation]
- [Constraint 2]

### Architecture Notes

[High-level notes on how this might be built. Not detailed design, just enough to validate feasibility.]

---

## Risk Register

What could go wrong and how do we mitigate it?

| Risk | Likelihood | Impact | Mitigation Strategy |
|------|------------|--------|---------------------|
| [Risk 1: from pre-mortem analysis] | H/M/L | H/M/L | [How to prevent or handle] |
| [Risk 2] | H/M/L | H/M/L | [How to prevent or handle] |
| [Risk 3] | H/M/L | H/M/L | [How to prevent or handle] |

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

- [Failure mode 1 -- e.g., "All items get the same score/recommendation"]
- [Failure mode 2 -- e.g., "Required fields are empty or null"]
- [Failure mode 3 -- e.g., "Vague, interchangeable observations instead of actionable insights"]

### Validation Strategy

Specify which validation checks apply to this project (the `new-prd` setup file names where the checks come from):

| Check Type | Applies? | Notes |
|-----------|----------|-------|
| Automation workflow schema validation | Y/N | [Which node or step types are used] |
| Automation antipattern scan | Y/N | [Batch loops? Merges? Conditional branches?] |
| LLM output calibration | Y/N | [Model, expected output format, calibration criteria] |
| Script dry-run validation | Y/N | [Which scripts, what to validate] |
| Database migration dry-run | Y/N | [Schema, tables affected] |

**Pre-deployment checklist type:** [automation workflow / Python script / LLM pipeline / browser automation]

---

## Assumptions

What are we taking for granted that needs validation?

- [ ] [Assumption 1: stated as fact but unverified]
- [ ] [Assumption 2]
- [ ] [Assumption 3]

---

## Open Questions

What needs to be resolved before or during implementation?

1. [ ] [Question 1]
2. [ ] [Question 2]
3. [ ] [Question 3]

---

## Interview Highlights

*(Include only if interview was conducted)*

### Key Insights
1. [Insight that changed our understanding]
2. [Unexpected finding from interview]
3. [Critical requirement surfaced through questioning]

### Notable Quotes
> "[Direct quote from interview that captures key requirement or constraint]"

---

## Implementation Owner

**Primary owner:** [agent or build skill, by PRD type]

Step-level routing (agent, model tier, effort, orchestration) is set in the plan's Routing Preview, not here.

---

## Progress Log

<!-- Append a row each time a milestone, phase, or significant deliverable is completed. -->
<!-- Mark functional requirements above as - [x] when shipped, and reference the date here. -->

| Date | Milestone | Requirements Completed | Notes |
|------|-----------|----------------------|-------|
| [YYYY-MM-DD] | [What shipped or was completed] | [e.g., FR-1, FR-3] | [Scope changes, decisions, handoff notes] |

---

*Generated by the `new-prd` skill*
