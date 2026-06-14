# Quality Gates

Enforce graduated execution for all automation, scripts, and AI-powered pipelines. Gate cost is proportional to blast radius — not everything needs the same ceremony.

**Core principle:** Define what "correct" looks like BEFORE running anything at scale.

## Graduated Execution by Work Type

Every batch operation follows a graduated pattern. Do NOT skip to full runs.

| Work Type | Pattern | Rationale |
|-----------|---------|-----------|
| **Data / processing scripts** | 5 → 20 → full | 5 catches logic bugs, 20 catches scale bugs |
| **AI / LLM prompts** | 3 → human review → 10 → calibrate → full | Non-deterministic. Must calibrate the prompt before scaling. See AI Output Calibration below. |
| **Browser automation** | 1 → 3 → 10 → full | Fragile (DOM changes, rate limits). Verify the happy path first. |
| **Anything that writes to a shared store** | dry-run → small batch → full | Hard to undo. Always dry-run first. |

**Between each step:** Compare actual output to expected output. Fix issues. Re-run the step if needed. Only proceed when the step passes.

## Gate Cost Proportional to Blast Radius

Not everything needs heavy gates. Match ceremony to risk.

| Blast Radius | Example | Gate |
|-------------|---------|------|
| A file only you use | Research doc, analysis | No gate needed |
| Script runs once, read-only | Report, data export | Quick sanity check (~2 min) |
| Script writes to a shared file/store | Enrichment pipeline, batch updater | Test 5, verify, scale (~15 min) |
| AI prompt generates intelligence | Analysis, scoring, classification | Define expected, test 3, human review, scale (~30 min) |
| Anything on a schedule | Recurring job | Full pipeline test + edge cases |

## AI Output Calibration

AI outputs are non-deterministic. The 5/20/full pattern is not enough — you must calibrate the prompt first.

1. **Define "correct"** in the task spec BEFORE running anything.
2. **Run on 3 items** and save all outputs.
3. **Review ALL 3** against the definition of "correct."
4. If any output fails review → **revise the prompt, repeat step 2.**
5. **Run on 10** after the prompt is calibrated.
6. **Spot-check 3 of 10.** If pass rate < 80% → revise prompt, repeat step 2.
7. **Full run** only after steps 1-6 pass.

**What to check in AI outputs:**
- Are scores/classifications accurate? (Not just syntactically valid.)
- Are extracted insights genuinely useful? (Not generic observations.)
- Is there differentiation? (If every item gets the same answer, the prompt is broken.)
- Are "not a fit" exclusions correct?

## Background / Autonomous Work Governance

**Autonomous work never self-promotes to production.** It produces; you review; you promote.

### Never unsupervised:
- Writes to any shared store
- External paid API calls
- First-time runs of any new script

### OK unsupervised (with guardrails):
- File generation to a temp or project-local directory
- Read-only queries
- Re-running a previously-validated batch with identical parameters

### Protocol:
1. The autonomous run does a **test batch only** (not full production).
2. It saves results to files with a quality summary.
3. You read the results, spot-check, and decide whether to proceed.
4. The full run is queued only after that review.

## Dry-Run / Validate-Only Pattern

Every batch script SHOULD support a dry-run mode:

- A `--dry-run` or `--validate-only` flag that checks output quality without writing to production.
- Dry-run outputs go to a temp directory or stdout.
- Dry-run reports: items processed, pass/fail counts, sample outputs.
- Production writes happen only without the flag, after the dry-run passes.

## Output Verification (Arrange-Act-Assert)

When verifying any batch output, follow this structure:

1. **Arrange:** What was the input? How many items? What was expected?
2. **Act:** What did the script produce?
3. **Assert:** Does actual match expected?
   - Schema: Right shape? Required fields populated?
   - Quality: Values in valid ranges? No empty/null where content was expected?
   - Accuracy: Spot-check 3-5 items — are the values correct?
   - Count: Items processed == items expected?

## Go/No-Go Criteria

Before scaling from test batch to full run:

**PROCEED if:**
- Schema validation pass rate = 100%
- Quality check pass rate >= 90%
- AI evaluation score >= 80% on spot-check (if applicable)
- No new failure modes in the batch
- Error rate < 5%
- Cost per record within budget

**STOP and INVESTIGATE if:**
- Any new failure mode appears
- Error rate > 10%
- AI quality drops from baseline
- Cost per record exceeds 2x projection
- Null/empty rate on required fields > 5%

## Analysis Paralysis Guard

If you (or a sub-agent) make **5+ consecutive read-only operations (file reads, searches) without an edit, write, or run**, STOP and self-check:

1. State in one sentence what you're looking for.
2. Either: make the change / run the thing, OR report what's missing and ask.

This prevents research loops where an agent keeps reading without making progress. Research is valuable, but past 5 consecutive read-only operations you're likely stuck and should act or escalate.

## What This Does NOT Require

- No heavyweight test frameworks
- No CI/CD pipelines or automated test suites
- No blocking gates on read-only research or exploration
- No paperwork or sign-off documents
- No performance testing at current scale

The goal is lightweight gates that prevent waste, not bureaucratic overhead that prevents work.
