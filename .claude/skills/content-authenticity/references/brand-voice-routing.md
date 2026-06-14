# Brand Voice Routing

Reference table for the `content-authenticity` skill's Step 2 (load brand voice). Routes a piece of content to its brand context, the voice doc that owns the canonical specification, and the brand-specific override values the skill needs at runtime (em-dash policy, contraction floor, words to avoid, etc.).

This file is a lookup, not a tutorial. The brand voice document itself remains the canonical source for direction and tone; this file extracts the operational values the skill consumes at QC time.

**Single-brand by default.** This template ships with one brand whose voice lives at `business/brand/voice.md`. If you run more than one brand, add a per-brand voice doc and a matching `### <brand-slug>` section in Section 3 below, and extend the threshold tables in `measure_voice_metrics.py`.

## 1. Brand Detection

Apply rules in order. First match wins.

| Priority | Rule | Result |
|---|---|---|
| 1 | Operator explicitly stated the brand in the invocation | Use stated brand |
| 2 | Frontmatter `brand:` field is set | Use frontmatter value (explicit author intent) |
| 3 | File path or filename contains a brand slug you have defined (e.g. `/clients/{name}/`) | Use that brand's profile |
| 4 | Only one brand is configured | Use the single default brand (`business/brand/voice.md`) |
| 5 | More than one brand is configured and none of the above resolve | ASK the operator. Do NOT guess. |

Record the resolved brand and the detection rule that fired at the top of the QC report.

## 2. Routing Table

| Brand | Voice doc (canonical) | Notes |
|---|---|---|
| `default` | `business/brand/voice.md` | Your single configured brand. Edit the voice doc to define register, words to use/avoid, and punctuation rules. |

To add a brand, give it a row here pointing at its own voice doc and a Section 3 override block.

## 3. Per-Brand Override Values

The skill loads these values at Step 2 and applies them at Steps 4 (measurement thresholds), 5 (pattern discrimination), and 6 (affirmative checks).

### 3.0 Threshold-enforcement disclaimer

The numeric thresholds (em-dash density, contraction floor, hard caps) are computed by `scripts/measure_voice_metrics.py` (Step 4a). Tier-R readability thresholds are computed by `scripts/measure_readability.py` (Step 4b). Both scripts are stdlib-only and run via `python3`. If a script fails to run (parse error in a reference doc, etc.), the skill falls back to inline grep + manual heuristic counts and flags the verdict as MANUAL-MODE in the QC report.

### 3.0.1 No numeric targets in briefs or drafting instructions

Agents reading this file at briefing time MUST NOT surface numeric em-dash density targets, contraction floors, or punctuation-rate ceilings to the drafting LLM as targets. Any quantitative threshold the drafting LLM sees becomes a budget to fill, not a ceiling to stay under.

The qualitative briefing-time rules below (DEFAULT ZERO; each em-dash must individually earn a load-bearing use; default to comma/period when in doubt) are what the LLM should see. The numeric thresholds the script enforces live in `brand-voice-thresholds.json` (NOT auto-loaded into agent context) and are surfaced only at QC time in the MEASURED section.

### 3.0.2 Pre-baseline content grandfather convention (optional)

If you adopt this measurement floor after already publishing content, you can grandfather older pieces into ADVISORY mode rather than failing the whole back-catalog. Set the `QC_BASELINE_DATE` environment variable to your adoption date (ISO `YYYY-MM-DD`). Content created before that date (per frontmatter `created:` / `date:` or git first-commit date) runs in informational mode; newer content gets hard verdicts. When `QC_BASELINE_DATE` is unset, every piece defaults to post-baseline (hard verdicts).

### 3.1 default

| Setting | Value | Source |
|---|---|---|
| Em-dash policy | **DEFAULT ZERO** -- each em-dash must individually earn a load-bearing use (acronym definition, sharp contrast where the dash does the work, emphatic parenthetical with genuine rhythm purpose). If a period or comma works without losing meaning, use it. The skill counts em-dashes and surfaces each instance for per-instance discrimination at the REASONED step. Numeric density targets live in `brand-voice-thresholds.json` (script-only); they are NOT briefing-time guidance. | Universal AI-tell discipline |
| Double-hyphen (`--`) policy | Zero in published content. Convert to an em-dash equivalent (which then triggers the em-dash discrimination above). | Universal AI-tell |
| Semicolon policy | Acceptable when load-bearing; flag if more than one per 200 words (rhythm tic). | Universal |
| Contraction floor | Conversational content (blog / social / email): >= 4%, applied at full-piece aggregate. Formal long-form (proposal / dossier / deck / case study): >= 2%, applied per piece. Instructional content: >= 2%, applied per module. | Inferred from a conversational, human-readable register |
| Word swaps | Replace `leverage` with `use / apply / draw on`; replace `utilize` with `use`; replace `robust` with a concrete descriptor | Universal Tier-1/2 + voice doc |
| Brand-specific bans (in addition to universal Tier-0/1/2) | `paradigm shift`, `synergy`, `mission-critical`, `next-generation`, `cutting-edge` (overused filler) | Define your own in `business/brand/voice.md` |

Edit these to match your brand. The em-dash policy keyword (`DEFAULT ZERO`, `HARD BAN`, `RARE-USE`) and the Word-swaps / Brand-specific-bans rows are parsed by the script as qualitative guidance; the numeric values come from `brand-voice-thresholds.json`.

## 4. Multi-Brand Content (Cross-Posts, Amplifications)

A piece can carry one primary brand and one or more secondary brand contexts (e.g., a post in one brand amplifying work done under another).

### 4.1 Ownership split

- **Primary brand** owns voice register: contraction floor, em-dash policy, structural rules, pronoun pattern.
- **Secondary brand** owns vocabulary AND off-limits set: appropriate technical vocabulary appears in the piece, AND the secondary brand's banned terms still apply.
- The skill loads both voice docs in Section 2 and applies the primary's register values from Section 3.
- Conflicts on register resolve to the **primary** brand's rule.

### 4.2 Verdict tagging

When running multi-brand QC, the report tags each MEASURED metric and REASONED finding with the brand whose rule produced the verdict: `[primary: <brand>]` for register/structural verdicts, `[secondary: <brand>-vocab]` for vocabulary verdicts, `[both]` for universal Tier-0/1/2 violations.

## 5. Cross-References

| Resource | Purpose |
|---|---|
| `business/brand/voice.md` | Your canonical brand voice doc |
| `docs/reference/shared/authenticity-checklist.md` | Universal Tier-0/1/2/3/R word banks + structural editing checklist |
| `.claude/skills/content-authenticity/references/content-type-taxonomy.md` | Content-type to rule-source mapping (Step 3 reference) |
| `.claude/skills/content-authenticity/references/tier-s-structural-patterns.md` | Seven structural patterns + discrimination criteria (Step 5 reference) |
| `.claude/skills/content-authenticity/references/flow-and-authenticity-checks.md` | Per-brand affirmative checklist (Step 6 reference) |

## 6. Reconciliation Discipline

When this routing table conflicts with the brand voice doc OR with operator direction in the active session, the brand voice doc is canonical for direction and this file is canonical for the skill's runtime values. Flag the divergence in the QC report rather than silently absorbing or suppressing it. When the voice doc updates, re-verify the values in Section 3 in the same change.
