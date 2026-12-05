---
name: new-prd
description: Writes a Product Requirements Document (what is being built, for whom, and why) for a feature, integration, automation, tool, framework or offer, after a context scan, a set of proposed approaches and a Socratic interview. Use for "write a PRD", "new PRD", "spec this out", "requirements for", "before we build this", or when work is big enough to need requirements before a plan.
argument-hint: "[concept] [--type type] [--mode quick|standard|deep]"
license: MIT
metadata:
  pack: planning
---

# New PRD

Create a Product Requirements Document (PRD) that specifies requirements before implementation. This skill bridges the gap between "concept" and "design/build".

**Key Feature:** Uses an interview-based approach. For complex features, expect an extended run of probing questions before the PRD is written. A PRD for work in the top planning tier then gets a strategy read (`strategy-read`) before the plan; it informs the plan and does not hold it. The setup file's "Planning rules" section names where the tiers are defined.

**Thinking partner, not stenographer (standing stance).** The person's framing is the STARTING point, never the finished requirement. Throughout every phase: bring ideas, alternatives, and challenges; do not only extract. Use the model's full design reasoning: propose approaches the person hasn't considered, name the tradeoffs, and when an answer reveals a flawed assumption, SAY SO with reasoning and a better alternative. Don't quietly note it and write the PRD around it. The dominant expensive failure this stance answers is a direction locked without exploration and corrected only after full production (the evidence is in the setup file, "Where the stances came from").

**Ambition default: almost anything can be built, so be braver.** Design toward the boldest version the evidence supports, then sequence it; never shrink the vision to fit an imagined budget. Sequencing (what ships first) is a fair question; cutting (what we give up) is not, unless the person raises a real constraint. Bravery is not overclaiming: accuracy, verification and the honest limits of the data stay exactly where they are.

## Load the setup file first

Read `references/prd-setup.md` in this skill's folder. It holds everything about this business and its tools that the method needs: the planning rules, where to look for existing work, where the canon lives, the tools for the context scan, the question tools, the validation checks, where the PRD is saved, the primary owner by type, the reference documents by type, worked examples, and where the stances came from. Where this page says "the setup file", look there.

If the setup file is missing, save the PRD in the folder the person named (or the current folder), skip the lookups that need it, and say so.

---

## Input

Parse from the arguments below, or gather via questions:

$ARGUMENTS

If the line above is empty or still shows a placeholder, take the concept from what the person asked for.

1. **Concept** (required): name or brief description of what you're building
2. **Type** (required): one of feature, integration, automation, tool, framework, offer
3. **Context Path** (optional): path to existing context docs or target project folder (use `--context-path path`)
4. **Mode** (optional): interview depth (use `--mode`):
   - `quick`: essentials only (fast iteration)
   - `standard`: balanced probing (default)
   - `deep`: comprehensive, with follow-ups on everything (major features)

If type is not provided, ask clarifying questions to determine it.

---

## Workflow

### Phase 1: Understand the Concept

Settle concept, type, and mode; load anything at `--context-path`; determine the output location from context (setup file, "Where the PRD is saved"). When the type is unclear, the three questions that resolve it are what kind of thing this is, who it is for (the business itself, a client, a partner), and what problem it solves.

### Phase 1.5: Context Scan (BEFORE any questioning: informed questions beat uninformed ones)

Run the lookups FIRST so the approaches and interview are grounded in what already exists:

1. **Codebase/asset search:** search the places the setup file lists under "Where to look for existing work", with the scan tool it names if any, for similar scripts, workflows, templates, or patterns already built, and for prior projects.
2. **Own canon:** check the places the setup file lists under "Where the canon lives" for locked decisions or lessons touching this domain. A PRD that contradicts a locked decision is the known recall failure. When the PRD sets doctrine (terminology, a methodology, a framework lock), the draft lists each divergence from those canonical sources, and each research-surfaced term they lack, with an ADOPT, PARK, REJECT or DEFER label and a short reason, and nothing is absorbed or dropped silently. The session applies the labels; one that rejects or rewrites a line quoting the person, or changes a price, a named client or which clients the business takes, goes to the person first (the setup file's "Planning rules" names the full procedure, if one is written). After a direction reset the old canon is input, not the yardstick.
3. **Session history:** the session-history tool the setup file names under "Tools for the context scan", for related prior work: what was built, what failed, what was corrected. Skip if none is named.
4. **Technical research:** the technical research route the setup file names, if the concept involves external tools, APIs, or code. NON-NEGOTIABLE for external code.
5. **Blindspot pass (unfamiliar domains):** if the person is working in a domain where they can't yet judge what "good" looks like, run the blindspot pass BEFORE framing requirements: "what are the unknown unknowns here, what does good look like, what are the common potholes". The setup file names where the pass is written out in full, and when an interview skill is the better tool than this one. Offer it; don't silently skip it.

Reference findings later in "Technical Considerations" and "Interview Highlights". If prior work exists, build on it; don't rebuild from zero.

### Phase 2: Explore Approaches (the model designs BEFORE it interviews)

**This phase is where the model earns its keep as a designer.** Do not proceed to the interview on the person's initial framing alone.

1. **Generate 2 to 3 concrete approaches** to the problem, grounded in the Phase 1.5 scan. At least one must take a non-obvious angle: inversion (what if we did the opposite?), constraint removal (what if X weren't a limitation?), or analogy (how does another domain solve this?). The first approaches that come to mind are usually variations on the same axis; push past them.
2. **Include a challenger option when warranted:** the adjacent reframing or addition that would most increase value or durability without disproportionate carrying cost, presented as a challenger, not the default. Omit only when the request is already clearly the right move.
3. **Present approaches BEFORE recommending:** brief description, pros/cons, key risks, when it's best suited. Let the person see the option space before hearing a preference (leading with the recommendation anchors the conversation).
4. **Then state the recommendation with reasoning.** Recommend the boldest version the evidence supports, sequenced so the first release delivers real value; call out whether it reuses an existing pattern, extends a capability, or builds net-new.
5. **Challenge duty:** if the person's framing rests on an assumption the scan contradicts, or a materially better shape exists, say so DIRECTLY here. This is the cheapest moment in the entire lifecycle to change direction.

Approaches stay at mechanism/shape level (what is built, for whom, in what form), not implementation detail (schemas, file paths, libraries), which belongs to the plan.

Skip only when the direction is genuinely settled (a locked prior decision, or a re-run of an established pattern), and say that's why.

### Phase 3: Socratic Interview

**Goal:** Surface hidden requirements, edge cases, and assumptions through deep questioning of the CHOSEN approach from Phase 2, not the initial framing.

**Method: question form matters** (the setup file's "Question tools" names the option-card tool and where this routing came from):
- **Strategic/positioning/diagnostic questions → PROSE, one thread at a time.** Option cards pre-frame answers and leak the model's wording into the person's voice. Ask open-ended and let the person talk it through.
- **Clean either/or decisions → option cards** (batching related picks is fine there, under the dependency rule in Interview Flow below: only picks whose answers cannot change each other share a batch). Without an option-card tool, use a short numbered list.
- **Architecture-changing questions FIRST.** Prioritize questions whose answers would change the shape of the build; they're the expensive ones to discover late. Cosmetic/detail questions come last or not at all.
- Questions should be **non-obvious** (not "what color should the button be?" but "what happens if this fails at 3am?"), **probing** (second-order consequences), and **comprehensive** (technical, UX, operational, strategic).
- **Rigor probes (open-ended, never menus):** when the concept asserts demand or need, ask for observable evidence ("what's the most concrete thing someone has already DONE about this: paid, built a workaround, quit a tool over it?") and the counterfactual ("what do they do today when this problem hits, and what does it cost them?"). Uncertain answers become explicit assumptions in the PRD, not silently absorbed claims.

**The nine interview dimensions** (depth per dimension follows the mode, and the type in parentheses is when that dimension applies at all):

1. **Problem and context:** root cause behind the symptom, who feels it most, cost of inaction, why now, what was already tried.
2. **User and stakeholder:** the primary user's day, who else is affected, what would make them resist it.
3. **Success and measurement:** 30/90-day signal, minimum version that proves the concept, what "failed" looks like.
4. **Technical and integration** (features, integrations, automations): systems touched, dependency-failure behavior, volume and 10x scale, rate limits and freshness.
5. **Edge cases and failure modes:** worst case on breakage, likeliest failures, invalid-input behavior, time-dependent and state-dependent variation.
6. **Scope and ambition:** what this explicitly does NOT solve, what the boldest version would look like and what it would take, regulatory and security limits, deadline driver.
7. **Devil's advocate (pre-mortem):** it failed 90 days out, what happened; which assumption would kill it; the case for not building at all.
8. **Strategic fit** (offers, tools): advances which goal, leverage vs time-for-money, opportunity cost, reusable across clients.
9. **Testing and quality gates** (features, integrations, automations, tools): what a correct output looks like for the first 5 items, what a WRONG one looks like, the smallest batch we can validate manually before scaling, per-deliverable acceptance criteria, and LLM calibration if model outputs are involved.

**Interview Flow:**
1. Lead with the architecture-changing questions (prose form); batch only the clean either/or picks as option cards. **What may be batched:** picks whose prerequisites are already settled, so no answer in the batch can reshape another question in the same batch. **What may not:** a pick whose answer depends on another question still open in this batch; it waits for the next one. Recompute what has become unblocked after each batch's answers land, and let that set decide the next batch's size.
2. Continue interviewing until the mode's stop condition holds. Mode sets depth, not a quota: some concepts settle in a handful of questions and some need many more, and asking more because the concept is under-specified is the interview working as intended.
   - `quick`: Problem, Success, and Testing are settled, plus whichever other dimension this concept actually turns on
   - `standard`: all 9 dimensions covered, every architecture-changing question answered, nothing still vague that would change the build
   - `deep`: all 9 dimensions walked with follow-ups, every load-bearing claim stated by the person rather than assumed by you, and the pre-mortem has surfaced failure modes the person has not already dismissed
3. After each batch, identify gaps and probe deeper where answers were vague
4. **Integration check before exiting:** mentally combine everything said so far and surface any non-obvious consequence of the combined answers ("X plus Y means Z downstream"). Probe it now, while still in dialogue, not as a footnote in the PRD
5. Conclude when confident you can write a comprehensive PRD

**Adaptive Questioning:**
- If user gives short/vague answers -> Ask follow-up probes
- If user seems uncertain -> Offer options with tradeoffs
- If user reveals unexpected complexity -> Explore that branch deeper
- If user pushes back on questions -> Note as assumption to validate later
- **If an answer contradicts the Phase 1.5 scan or rests on a flawed assumption -> challenge it directly with the evidence and a better alternative.** Deference here is the expensive failure; flawed thinking is caught at this stage, not discovered after production.

### Phase 4: Gather Structured Requirements

**Goal:** Organize interview insights into PRD structure.

`assets/prd-template.md` defines every section and its prompts, and the nine dimensions map onto them directly (Problem and context feeds Problem Statement, Success and measurement feeds Objectives plus Success Criteria, Technical feeds Technical Considerations, Devil's advocate plus Edge cases feed the Risk Register, Testing feeds Test Cases and Quality Gates). Four things the template does not carry:

**Boundary check:** If you find yourself writing step-by-step implementation instructions (file paths, code snippets, migration scripts), stop: that content belongs in a plan (the setup file's "Planning rules" says where plans live), not the PRD. PRDs define WHAT and WHY; plans define HOW.

- **Functional requirements use `- [ ] FR-N: description`.** The IDs are what plans, verification maps, and progress logs reference back to. Checkboxes flip to `- [x]` as features ship. Cover the happy path AND error handling.
- **Quality gates follow the graduated-execution pattern:** define what correct looks like, run small, check real output, then scale. The setup file's "Planning rules" names the full rule.
- **The Validation Strategy rows come from the validation checks the setup file names.** For automation workflows, name which node types will be used so the right schema validation applies.
- **Unresolved interview items become Open Questions, not silent defaults.** An answer you filled in yourself is an Assumption with a validation owner.

### Phase 4.5: Scoping Synthesis Checkpoint (BEFORE writing: the person's last cheap correction point)

The person agreed to many individual things during the interview but never saw the whole. Before generating the PRD:

1. **Internal draft (not shown):** sort everything into three buckets: **Stated** (the person's words), **Inferred** (the model's bets: scope boundaries never named, success criteria extrapolated, assumptions filled in), **Out of scope** (deliberately excluded). The Inferred bucket is where corrections live.
2. **Present a short scoping synthesis** (conversational, not a doc preview): what we're building in a sentence or two, the key trade-offs made, what's out of scope, and call-outs (the Inferred bets and any residual fork another reasonable designer might scope differently). One line per bullet, short enough to confirm at a glance: the shape two collaborators would confirm before writing a PRD.
3. **Confirm:** "Confirm and I'll write the PRD, or tell me what to change." Only write after confirmation (quick mode with a trivially-scoped concept may announce-and-proceed instead of blocking).

The buckets then route into the doc: Stated → Functional Requirements, Inferred → explicit Assumptions/Open Questions, Out of scope → Scope "Out".

### Phase 5: Generate PRD

Populate `assets/prd-template.md`, stamping date, owner, and the interview mode used. Interview Highlights carries the quotes and insights that actually changed the shape of the build, not a transcript.

### Phase 6: Save and Handoff

1. **Save the PRD** to the location determined by context (setup file, "Where the PRD is saved")
2. **Name the primary owner**: the agent (or build skill) that owns the build, from the setup file's "Primary owner by type" table. Step-level routing (agent, model, effort, and whether a step runs as one agent or several) is not the PRD's job: it is settled in the plan, when the steps exist (the setup file names the plan template)
3. **Run the finalization checklist** (`references/quality-checklist.md`)
4. **Present the completion report** using `assets/prd-output-template.md`: location, summary, primary owner, open questions, and the recommended next step (normally the plan)

---

## Bundled Resources

- `references/prd-setup.md`: everything about this business and its tools that the method reads. Read first.
- `references/quality-checklist.md`: the finalization checklist. Run before handing the PRD back.
- `assets/prd-template.md`: the PRD itself, every section and its prompts.
- `assets/prd-output-template.md`: the completion report shown after the PRD is saved.

## Reference Documents

Load on-demand while generating the PRD:

| Document | When to load |
|----------|--------------|
| `assets/prd-template.md` | Always, the base template |
| The documents the setup file lists under "Reference documents by type" | When the PRD's type matches the row |
