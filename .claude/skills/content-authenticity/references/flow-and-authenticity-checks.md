# Flow & Authenticity Checks

Reference for the `content-authenticity` skill's Step 6 (verify flow + authenticity). The companion to `tier-s-structural-patterns.md`: where tier-s checks what should be ABSENT (AI-tells), this doc checks what should be PRESENT (signature voice markers).

A piece can pass every tier-s check (no AI-tells detected) and still fail authenticity -- it reads as inoffensive but generic, because the signature markers are missing. Affirmative checks catch this failure mode: zero first-person operator instances, zero contractions in a long piece, no specific numbers -- none of those are tier-s violations, but the cumulative absence reads as polished-not-human.

## 1. What "Flow" Means

"Flow" is the quality of reading authentically as the named brand. It is not measured by absence-of-bad alone. Three composable layers:

| Layer | What it checks | Failure mode |
|---|---|---|
| Universal flow | Cross-brand markers of human-authored prose (contraction rate, sentence-length variance, specificity discipline) | Reads as generic LLM output regardless of brand |
| Brand-signature | Per-brand identity markers that make the piece read as THIS brand specifically | Reads as competent generic content, not as the specific brand |
| Content-type-conditional | Markers conditional on content type (e.g., dossier per-page composition; X thread reply-chain potential) | Reads correct for prose but wrong for format |

The skill checks each layer at Step 6. A piece needs to PASS all three to read authentically. PARTIAL on any layer is a flag, not a block, unless the partial is on a load-bearing marker.

## 2. Universal Flow Checks

These apply regardless of brand. The thresholds reference `brand-voice-routing.md` section 3 values where applicable.

| Check | What's measured | PASS criteria | ABSENT criteria |
|---|---|---|---|
| Contraction rate | `%` of content words that are contractions | Meets or exceeds the brand floor (aggregated per content-type rules) | Below brand floor; especially zero in pieces > 500 words |
| Sentence-length variance | Standard deviation of sentence lengths | >= 8 words for long-form; >= 5 for short-form (per tier-s section 2.3) | < 5 long-form / < 3 short-form; OR mean clusters in 14-22 word range with low variance |
| Specificity discipline | Density of specific named nouns (numbers, named artifacts, dated events, named persons, specific frictions) | At least one specific-named-noun per ~150 words | Generic abstractions dominate; named specifics rare or absent |
| First-person operator voice (in pieces with operator perspective) | Frequency of `I [verb]` constructions with action verbs | At least one `I built / I tested / I shipped / I tried` per ~250 words in pieces where the author is the protagonist | Zero `I` constructions in a long piece where the author should be present |
| Calibrated soft-takes (signature voice -- NOT to be flagged as anti-pattern) | Frequency of bounded-uncertainty constructions ("I might be wrong here, but...", "I'm biased because...") | Present at least once in long-form pieces where the writer takes a position | Position taken with zero qualification -- reads as overcertain LLM-default |

Universal-flow PASS is necessary but not sufficient. A piece can pass universal flow and still fail brand-signature.

## 3. Brand Affirmative Checks

Pull the affirmative markers from your brand voice doc (`business/brand/voice.md`, or the per-brand doc the routing resolved). The generic set below is the starting point -- replace each row with the markers that make YOUR voice unmistakable.

| Check | PRESENT looks like | ABSENT looks like | Edit when ABSENT |
|---|---|---|---|
| Register match | Body reads in the register your voice doc defines (formality, energy, person) | Register drifts toward generic corporate or generic-casual | Rewrite the off-register passages to match the voice doc's three-word definition |
| Specific-number / named-artifact discipline | Non-round numbers, named tools / projects / artifacts present (not "thousands", not "the AI tool") | Round-number placeholders; generic referents throughout | Replace generic counts and referents with specific verified numbers and named artifacts |
| First-person operator voice (when the author is the protagonist) | At least one `I built / I tested / I shipped` per ~250 words | Zero first-person operator constructions in long-form | Surface the building / testing / iteration moment in first-person |
| Calibrated soft-take when a position is taken | At least one "I might be wrong here, but [specific scope]" / steel-manning of the opposing view | Position taken with zero calibration | Add one calibrated soft-take where the position has a real boundary (this grounds the position; it does not weaken it) |
| Words-to-use present | The "use" words from your voice doc appear naturally | The voice-doc "use" words are absent; generic synonyms dominate | Substitute generic synonyms with the voice-doc preferred words where natural |
| Words-to-avoid absent | None of your voice-doc banned terms appear | One or more banned terms present | Substitute per your voice doc |
| Punctuation rules met | Em-dash / double-hyphen / semicolon rules from your voice doc applied | Punctuation rules violated | Convert per the brand em-dash policy (see brand-voice-routing.md section 3) |
| No template-opener formulas | Opens with a direct, specific context | Opens with `"I'm humbled to share..."`, `"Excited to announce..."`, `"Grateful to have..."` | Replace with a direct opening that establishes specific context |
| No generic AI-hype framings | Avoids "This changes everything", "the future of X", "revolutionary", "game-changer" applied to incremental work | One or more present | Substitute a concrete claim with measurable scope |

### 3.1 Client / Partner brand affirmative checks

Per-profile. The client's brand-voice doc is canonical for affirmative-check definitions.

| Check | Action |
|---|---|
| Profile present and articulates affirmative checks | Pull checks from the profile; apply per profile structure |
| Profile present but does NOT articulate affirmative checks | FLAG. Apply universal flow checks (section 2). Surface the gap for the operator to populate the profile. Do NOT default to your own brand's checks. |
| Profile absent entirely | ASK the operator. Do not improvise. Folder-isolation applies -- do not look for clues in adjacent client folders. |
| Universal floor | Universal flow checks (section 2) apply regardless of profile. Universal Tier-0/1/2 from `docs/reference/shared/authenticity-checklist.md` apply. |

## 4. Discrimination: PRESENT / ABSENT / PARTIAL

For each check at Step 6, classify as:

| Verdict | Definition | Skill action |
|---|---|---|
| PRESENT | Marker is clearly present with adequate density / specificity / placement | Pass. Note in QC report. |
| ABSENT | Marker is missing entirely OR present in a degenerate form that doesn't satisfy the check | Flag. Surface in the QC report's AUTHENTICITY section. Recommend edit per per-check guidance. |
| PARTIAL | Marker is present but weak (sub-threshold density, partial specificity, or load-bearing-but-rare) | Flag-as-improvement-opportunity. Note in the QC report but do NOT block. Operator can override. |

**Determination rules:**

1. **Check the named threshold first.** If the check has a quantified threshold (`>=1 first-person operator construction per ~250 words`), measure against it. Meeting threshold = PRESENT. Below threshold = ABSENT. Within 50% of threshold = PARTIAL.
2. **Check specificity anchor.** If the marker requires specificity (named-artifact discipline, calibrated soft-take with named scope), confirm the specificity is real. Generic / unanchored markers = PARTIAL or ABSENT.
3. **Check placement.** Some markers depend on placement (first-paragraph hook, closing-line callback). Wrong-placement markers = PARTIAL.
4. **Composite checks.** When a check has multiple sub-criteria, PARTIAL fires if some are present but not all.

The skill never auto-promotes a PARTIAL to PRESENT or auto-demotes to ABSENT. Operator review is the boundary.

## 5. Cross-References

| Resource | Purpose |
|---|---|
| `.claude/skills/content-authenticity/references/brand-voice-routing.md` | Per-brand override values (this file references for thresholds + bans) |
| `.claude/skills/content-authenticity/references/content-type-taxonomy.md` | Content-type modifiers (per-type variations on affirmative checks) |
| `.claude/skills/content-authenticity/references/tier-s-structural-patterns.md` | Negative-check complement (what should be ABSENT) |
| `business/brand/voice.md` | Your canonical voice doc -- pillars / words-to-use / words-to-avoid defined here |
| `docs/reference/shared/authenticity-checklist.md` | Universal Tier-0/1/2/3/R word banks |

## 6. Reconciliation Discipline

When this affirmative-check set conflicts with operator direction in the active session, flag the divergence in the QC report rather than silently absorbing or suppressing it. Operator overrides on the same check across multiple sessions signal recalibration is needed; adjust your voice doc. When the voice doc updates, re-verify the affirmative checks in section 3 in the same change.
