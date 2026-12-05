# New PRD: Finalization Checklist

Run before handing the PRD back. Anything unchecked is either fixed or stated as an open question in the PRD itself.

## Process was followed

- [ ] Context scan ran BEFORE questioning (existing work, own canon, session history where a tool is set up; blindspot pass offered for unfamiliar domains)
- [ ] 2 to 3 approaches were explored with at least one non-obvious angle, presented before the recommendation, or the skip reason was stated
- [ ] Flawed assumptions were challenged directly during the interview, not silently absorbed
- [ ] Scoping synthesis was confirmed by the person before the PRD was written

## Content holds up

- [ ] Problem statement is clear and specific
- [ ] Objectives are measurable
- [ ] At least 3 functional requirements defined
- [ ] Scope includes both "in" and "out" items
- [ ] Success criteria are specific and measurable
- [ ] Technical dependencies identified
- [ ] Open questions documented
- [ ] No AI cliches (delve, seamless, leverage, robust, etc.)

## Quality gates are specified

- [ ] Test cases defined with expected inputs and outputs
- [ ] Acceptance criteria specified for each deliverable
- [ ] Quality gates defined per the graduated execution pattern (the setup file's "Planning rules" names the full rule)

## The WHAT/HOW boundary held

- [ ] No "Implementation Plan" or "Implementation Phases" section; implementation detail belongs in plan artifacts
- [ ] "Technical Considerations" carries architecture constraints only, not step-by-step build instructions
- [ ] "Recommended Next Steps" routes to the plan or an agent handoff, not a phased roadmap

## Handoff is wired

- [ ] Saved to the correct location (setup file, "Where the PRD is saved")
- [ ] Primary owner named (step-level routing is left to the plan)
- [ ] Functional requirements use the `- [ ] FR-N:` checkbox format for progress tracking
- [ ] Progress Log section present (an empty table is fine; it populates during implementation)
