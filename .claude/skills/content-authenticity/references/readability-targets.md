# Readability Targets

Canonical lookup table for the Tier-R Readability layer of the `content-authenticity` skill. The skill's Step 4 (programmatic measurement) and Step 5 (reasoning) read this file at QC time to determine target grade range, jargon density limit, and technical-vocabulary allowance per content type.

This file is a lookup, not a tutorial. Read the matrix for the operational values.

## 1. Why per-content-type calibration

LLM-default prose lands around Grade 11-13 across every surface (social posts through dossiers) -- a college-prose register. That works for technical dossiers but actively damages reach on social platforms and reply rates on email. Per-content-type calibration matches the reading level to where the content lives.

Three forces drive the per-content-type approach:

- **Accessibility floor.** WCAG 2.2 Success Criterion 3.1.5 (Reading Level) sets a Grade-9 ceiling for general-audience web content at AAA conformance; content above that requires a simplified supplemental version.
- **Engagement evidence.** Boomerang data: Grade-3 emails get +36% reply rates vs. college-level. Nielsen Norman Group: Grade-8 web content boosts task-success rates 135% for low-literacy users without hurting expert users.
- **Platform-algorithm signals (directional).** Practitioner analysts report that LinkedIn and X ranking systems reward profile-content semantic coherence and penalize generic editorial jargon as low-entropy noise. Treat as directional, not as a guaranteed mechanism.

## 2. The Matrix

Each row: target Flesch-Kincaid grade range, Flesch Reading Ease range, editorial-jargon density limit per 1,000 words, technical-vocabulary allowance, source-strength rating, and platform/accessibility caveats.

| Content type | FK Grade | Flesch Ease | Jargon limit (per 1k words) | Tech allowance | Source strength | Caveats |
|---|---|---|---|---|---|---|
| Email -- newsletter, sequence, transactional | **3.0 - 6.0** | 80-90 | 0 instances | Extremely low | **STRONG** | Boomerang data: Grade-3 emails get +36% replies. Optimal length 50-125 words. |
| Blog -- educational (general audience) | **7.0 - 9.0** | 60-80 | < 3 instances | Minimal; unpack concepts in plain English | **STRONG** | NN/g + WCAG SC 3.1.5 AAA. Grade > 9 without a simplified summary creates accessibility failure. |
| LinkedIn feed post (1,200+ chars) | **5.0 - 8.0** | 60-80 | 0 instances | Domain terms permitted only if aligned with author expertise | **WEAK** | Practitioner-source data. Generic business jargon penalized as low-entropy noise. Script auto-tags `verdict_advisory: true`. |
| LinkedIn long-form / Newsletter (2,000+ words) | **8.0 - 10.0** | 50-70 | < 2 instances | Deep technical vocabulary expected | **WEAK** | Practitioner-source data. WCAG AAA: provide simplified summary if mean grade > 9. Script auto-tags `verdict_advisory: true`. |
| X / Twitter single post (280-char limit) | **5.0 - 8.0** | 60-80 | 0 instances | Standard acronyms OK; spell out non-obvious ones | **WEAK** | Single-vendor source. Mean-grade computation needs >=150 words; report UNSCORABLE for shorter samples. |
| X / Twitter thread (multi-post) | **5.0 - 8.0** | 60-80 | 0 instances | Allowed for specific technical walk-throughs | **WEAK** | Apply grade-level scoring at thread-aggregate AND conditional on >=150 words total; UNSCORABLE otherwise. |
| X native long-form article | **8.0 - 9.0** | 60-70 | < 2 instances | Technical deep-dives permitted | **WEAK** | Inference from dwell-time ranking; not source-backed. Script auto-tags `verdict_advisory: true`. |
| Blog -- consulting / B2B mid-market | **8.0 - 10.0** | 50-70 | < 2 instances | Permitted for industry-specific operational terms | **WEAK** | Practitioner-marketing sources. Script auto-tags `verdict_advisory: true`. |
| Build Study (technical) | **10.0 - 12.0** | 40-50 | Strictly enforced jargon-vs-tech split | High; engineering vocabulary expected | **MODERATE** | NN/g expert-audience exception. Use checkpoints/summaries to anchor comprehension. |
| Case study (B2B, mid-market+) | **10.0 - 12.0** | 40-50 | < 2 instances | High for implementation details | **MODERATE** | NN/g general expert-audience guidance; not case-study-specific. |
| Dossier / capabilities document | **10.0 - 12.0** | 40-50 | < 2 instances | High for regulatory, legal, operational terminology | **MODERATE** | Same as case study. Must remain scannable for executive reading patterns. |
| Client communication (proposal, scope, status) | **8.0 - 9.0** | 60-70 | 0 instances | Permitted only where technical definitions dictate scope | **WEAK** | ISO Plain Language Standard cited indirectly; treat as tentative. |

## 3. Source-strength ratings -- how to use them

- **STRONG** rows (Email, educational blog) -- encode the numeric targets as hard verdicts. Failure to hit the grade range produces a REVISION-RECOMMENDED verdict.
- **MODERATE** rows (Build Study, case study, dossier) -- encode but mark as needs-validation. The verdict surfaces as REVISION-RECOMMENDED with a note that the target is sample-derived, not source-derived.
- **WEAK** rows (LinkedIn variants, X variants, consulting blog, client communication) -- the script auto-tags these with `verdict_advisory: true` based on the row's `source_strength` field. Verdict surfaces as ADVISORY only (not BLOCKING). Promote to a hard verdict only after you confirm the target fits your audience.

## 4. Verdict shape (Tier-R script output)

The script returns one of five verdicts per content piece:

- **PASS** -- all metrics within target band, zero editorial-jargon flags (per Section 5 Tier-R word banks).
- **FLAG-with-context** -- within band, but contains contextually-suspicious metaphorical use of a flagged word (per Section 6 Metaphoric Isolation Rule). Operator reviews per-instance.
- **REVISION-RECOMMENDED** -- grade level outside target band OR editorial-jargon instances exceed limit on a STRONG/MODERATE row.
- **ACCESSIBILITY-RISK** -- grade > 9 on a general-audience surface without a simplified summary present (WCAG SC 3.1.5 AAA breach).
- **UNSCORABLE** -- content sample too short for stable readability statistics (< 150 words). Surface vocabulary-flag and sentence-length-variance findings only; suppress mean-grade-level scoring.

For WEAK-source rows: the script returns the same verdicts but appends an `(ADVISORY)` tag. Operator decides whether to act on the verdict or treat it as informational.

## 5. Tier-R Word Banks (cross-reference to authenticity-checklist.md)

The two word banks the Tier-R measurement reads against the content live in `docs/reference/shared/authenticity-checklist.md` under "Tier-R: Readability Layer." Summary:

- **Universal jargon bank** -- words from the GOV.UK Service Manual + plainlanguage.gov. Universal across content types. Example: `leverage`, `utilise`, `facilitate`, `streamline`, `going forward`, `liaise`, `incentivise`.
- **Engineering-metaphor decoration bank** -- engineering/finance terms used as editorial decoration. OFF by default in the script; enable per-content-type via `--enable-bank-2`. Example: `load-bearing`, `substrate`, `compounding`, `downstream` (as metaphor), `cascade`, `lens` (as metaphor), `anchor` (as metaphor), `predicated on`, `trace to`, `drift` (as metaphor), `conflate`, `codify` (when not referring to actual code).

See authenticity-checklist.md for the full word list, rationale per word, and plain alternatives.

## 6. Metaphoric Isolation Rule (discrimination criteria)

Several flagged words are technical terms used metaphorically in business contexts. The rule is context, not the word itself:

- `deploy` in "deploy the new authentication service to production" -> load-bearing technical
- `deploy` in "deploy our consultants to the client engagement" -> flagged editorial metaphor
- `bandwidth` in a telecom networking discussion -> load-bearing
- `bandwidth` in "do you have bandwidth for this meeting?" -> flagged
- `throughput` in a manufacturing operations context -> load-bearing
- `throughput` in a generic "team productivity" discussion -> flagged

The Tier-R script does NOT classify load-bearing vs decoration on its own. It surfaces every Tier-R hit as a `metaphoric_context_suspects` entry with a `+/-20-word context` window and a Boolean `is_load_bearing_hint` based on whether the surrounding text contains engineering / finance / legal / medical signal words. The HINT is informational. The skill's Step 5 (reasoning) makes the per-instance call. Reliable context-aware classification in pure regex / dictionary code is hard; manual operator review of the FLAG-with-context verdict is the safety valve.

## 7. How the agent should use this matrix

**When drafting:** Read the row matching the brief's content type before drafting. Set the target grade band as the calibration constraint. Include a target-grade-level commitment in the output header (e.g., "Target: Grade 8.0-10.0, FK Reading Ease 50-70"). After drafting, run the content-authenticity skill to verify.

**When briefing:** Include the target grade-level band in the brief alongside brand voice + platform formatting rules. The brief becomes the source of truth the drafter inherits.

**When running QC:** Read the row, run the measurement script against the content, produce a verdict per Section 4, attach it to the QC report. Surface ADVISORY verdicts for WEAK rows so the operator can choose whether to act.

## 8. Cross-references

- Tier-R word banks (the actual flag lists): `docs/reference/shared/authenticity-checklist.md` section "Tier-R: Readability Layer"
- Brand voice routing: `.claude/skills/content-authenticity/references/brand-voice-routing.md`
- Content-type taxonomy: `.claude/skills/content-authenticity/references/content-type-taxonomy.md`
- Tier-S structural patterns: `.claude/skills/content-authenticity/references/tier-s-structural-patterns.md`

## 9. Reconciliation discipline

When this matrix conflicts with operator direction in the active session (e.g., operator says "ship this LinkedIn post at Grade 11 -- the audience is executives, not generalists"), the operator can override per-piece; the script flags the override in the QC report. If the operator repeatedly overrides on the same content type, the row needs recalibration -- adjust the matrix.

---

*Operational consumer: `.claude/skills/content-authenticity/scripts/measure_readability.py`. This file is the reading-level reference humans and agents consult; the script reads it at runtime via `load_readability_targets()`.*
