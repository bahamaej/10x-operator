---
name: new-prd
description: This skill should be used when creating a Product Requirements Document for a feature, tool, offer, or project. Uses a short Socratic interview to surface requirements before writing.
argument-hint: "[concept] [--type type]"
user-invocable: true
---

# New PRD

Create a Product Requirements Document (PRD) that specifies requirements before you build. A PRD bridges the gap between "an idea" and "design/build" — it captures WHAT you're making and WHY, so the design and the build don't drift.

**Key feature:** an interview-based approach. The skill asks a focused set of probing questions before writing anything. That produces a more complete, battle-tested spec than writing a PRD from a one-line idea.

---

## When to Use

Use this skill before:
- Building a new feature, tool, or workflow
- Designing a new offer or product
- Spinning up a new project folder

---

## Input

Parse from `$ARGUMENTS` or gather via questions:

1. **Concept** (required) — name or short description of what you're building
2. **Type** (optional) — one of: feature, tool, offer, project. If not provided, ask.

---

## Workflow

### Phase 1: Understand the Concept

**Goal:** Get a clear picture of what's being built and why.

1. **Parse the input** for the concept name and type.
2. **If the type is unclear, ask:**
   - "What kind of thing is this — a feature, a tool, an offer, or a project?"
   - "Who is it for?"
   - "What problem does it solve?"
3. **Load any existing context** the user points you at.

### Phase 2: Socratic Interview

**Goal:** Surface hidden requirements, edge cases, and assumptions through focused questioning.

**Method:** Use the `AskUserQuestion` tool. Ask 2-4 questions at a time, batching related ones. Questions should be:
- **Non-obvious** — not "what color is the button?" but "what happens if this fails overnight?"
- **Probing** — surface second-order consequences and assumptions.

This skill runs a **quick interview** — roughly 5-10 essential questions. Cover Problem, Success, and Testing always, plus 1-2 of the other dimensions where the concept warrants it. Don't over-interrogate a simple idea.

**Interview dimensions (pull the questions that fit):**

#### 1. Problem & Context
- "What's the real problem here — not the symptom, the root cause?"
- "Who feels this pain most? When does it hurt most?"
- "What's the cost of NOT solving it?"
- "Why now?"

#### 2. User & Stakeholder
- "Walk me through where this fits in the user's day."
- "Who else is affected besides the primary user?"
- "If this works perfectly, what does the user do differently tomorrow?"

#### 3. Success & Measurement
- "How will you know this is working in 30 days?"
- "What's the smallest version that proves the concept?"
- "What would 'wildly successful' look like? What would 'failed' look like?"

#### 4. Edge Cases & Failure Modes
- "What's the worst thing that happens if this breaks?"
- "What should happen when bad data comes in?"
- "What are the most likely ways this fails?"

#### 5. Scope & Constraints
- "What are you explicitly NOT trying to solve?"
- "What would you cut if you had half the time?"
- "What's the deadline, and what's driving it?"

#### 6. Devil's Advocate (Pre-Mortem)
- "It's 90 days out and this failed. What went wrong?"
- "What assumption, if wrong, would kill this?"
- "What's the argument for NOT building it at all?"

#### 7. Testing & Quality Gates
- "What does a correct output look like for the first few items? Describe a specific example."
- "What would a WRONG output look like?"
- "What's the smallest batch you can run and check by hand before scaling?"
- "Does this involve AI-generated output? If so, how will you tell good from bad before scaling?"

**Adaptive questioning:**
- Short/vague answer → ask a follow-up probe.
- User seems uncertain → offer options with tradeoffs.
- Unexpected complexity surfaces → explore that branch deeper.

Conclude when you're confident you can write a complete PRD.

### Phase 3: Gather Structured Requirements

**Goal:** Organize the interview into PRD structure.

**Boundary check:** If you find yourself writing step-by-step build instructions (file paths, code snippets), stop — that belongs in a plan, not the PRD. PRDs define WHAT and WHY; plans define HOW. See `.claude/rules/planning-lifecycle.md`.

Populate each section from the interview:

1. **Problem Statement** — synthesize from Problem & Context; include the cost of inaction.
2. **Objectives** — from Success & Measurement; make them specific and measurable.
3. **Requirements** — from User, Edge Case, and Testing answers; cover the happy path AND error handling. Use `- [ ] FR-N: description` format (checked off as features ship).
4. **Scope** — In: core functionality. Out: explicit exclusions plus deferred nice-to-haves.
5. **Success Criteria** — from Success & Measurement; include leading and lagging indicators.
6. **Risks** — from Devil's Advocate and Edge Cases; include mitigations where discussed.
7. **Open Questions** — unresolved items and assumptions to validate.
8. **Test Cases & Quality Gates** — define test cases with input, expected output, and pass/fail criteria; specify the graduated-execution pattern from `.claude/rules/quality-gates.md`. For AI outputs, define what "correct" looks like and the calibration criteria.

### Phase 4: Generate PRD

1. **Load the template** from `templates/prd.md`.
2. **Populate it** with the gathered information.
3. **Include interview highlights** — a few key quotes or insights.
4. **Review for completeness** — every section should have real content.
5. **Add the date and owner.**

### Phase 5: Save and Handoff

1. **Save the PRD** (see Location Logic).
2. **Present a summary** with: PRD location · key requirements · risks identified · recommended next step.

---

## Location Logic

Determine where to save the PRD based on context:

```
If the user named a target folder:
  -> Save to {that folder}/PRD.md

Else if you're working inside a project folder (e.g. business/projects/{name}/):
  -> Save there as PRD.md

Else:
  -> Create business/projects/{concept}/ and save as business/projects/{concept}/PRD.md
```

---

## Output

After generating the PRD, display:

```markdown
## PRD Created: [Concept Name]

**Location:** [Full path to PRD.md]
**Type:** [PRD type]

### Summary
- **Problem:** [1-sentence problem statement]
- **Objectives:** [2-3 main goals]
- **Key Requirements:** [3-5 top requirements]

### Recommended Next Step
[Move to a Plan, or hand off to an agent — name which.]

### Open Questions
[Any unresolved questions that need attention]
```

---

## Examples

### Example 1: A feature
```
/new-prd weekly-digest --type feature
```
Asks: what problem the digest solves, what a correct digest looks like, how success is measured. Creates `business/projects/weekly-digest/PRD.md`.

### Example 2: An offer
```
/new-prd onboarding-package --type offer
```
Asks: who it's for, what's in scope, what "wildly successful" looks like, what to cut under time pressure. Creates `business/projects/onboarding-package/PRD.md`.

---

## Reference Documents

| Document | When to Load |
|----------|--------------|
| `templates/prd.md` | Always — the base template |
| `.claude/rules/planning-lifecycle.md` | When deciding ceremony / next-step routing |
| `.claude/rules/quality-gates.md` | When writing the Test Cases & Quality Gates section |

---

## Quality Checklist

Before finalizing the PRD:

- [ ] Problem statement is clear and specific
- [ ] Objectives are measurable
- [ ] At least 3 requirements defined
- [ ] Scope includes both "in" and "out" items
- [ ] Success criteria are specific and measurable
- [ ] Open questions documented
- [ ] No AI clichés (delve, seamless, leverage, robust, etc.)
- [ ] Test cases defined with expected inputs and outputs
- [ ] Quality gates defined (graduated-execution pattern per `.claude/rules/quality-gates.md`)
- [ ] No "Implementation Plan" section (build detail belongs in a plan, not the PRD)
- [ ] Requirements use the `- [ ] FR-N:` checkbox format for progress tracking
- [ ] Saved to the correct location
