# Tier-S Structural Patterns

Reference for the `content-authenticity` skill's Step 5 (intelligent pattern reasoning). Word-level cliche banks (Tier-0/1/2) catch the obvious tells; in 2026 detection has moved from word-level to **structural fingerprint** level. This doc encodes the seven Tier-S patterns the skill discriminates against: load-bearing usage (signature voice, KEEP) vs filler usage (AI-tell, EDIT or REMOVE).

The general discrimination model in section 1 is the paradigm. The seven patterns in section 2 are concrete applications. Pattern composition (section 3) and calibration (section 4) handle the edges.

## 1. General Discrimination Model (Paradigm)

Apply this six-step model to every pattern instance the script measures. The model is the source of truth; the per-pattern criteria in section 2 are calibrated examples of the model.

| Step | Question | What to measure |
|---|---|---|
| 1. Density | How often does the pattern fire across this piece? | Count per 1,000 words. Compare to the brand threshold from `brand-voice-routing.md` section 3 + content-type modifier from `content-type-taxonomy.md` section 3. |
| 2. Specificity anchor | Is each instance tied to a specific, verifiable detail (number, name, dated event, lived experience)? | For each instance, check: does the surrounding sentence contain a specific noun? Generic anchors ("better outcomes," "real results," "transformation") fail this check. |
| 3. Semantic necessity | Does removing the pattern damage the argument? | Rewrite without the pattern. If the rewrite is materially weaker (loses precision, drops a load-bearing distinction, breaks rhythm in a way that hurts comprehension), the pattern is necessary. If the rewrite is equivalent or cleaner, the pattern is filler. |
| 4. Platform risk | Is this pattern algorithmically flagged on the destination platform? | See `content-type-taxonomy.md` section 3 for per-platform sensitivity. X = VERY HIGH; LinkedIn = HIGH; dossier/deck = HIGH; client comms = VERY HIGH; blog = MEDIUM. |
| 5. Classify | Load-bearing / generic / mixed? | Load-bearing: passes density + specificity + necessity. Generic: fails specificity OR necessity. Mixed: some instances pass, others don't. |
| 6. Choose | KEEP / EDIT / REMOVE? | Load-bearing -> KEEP. Generic -> REMOVE (rewrite as direct statement). Mixed -> edit per-instance. Density-overflow -> reduce overall count even if individual instances are load-bearing. |

The model is platform-aware, density-aware, and instance-aware. It does NOT flat-ban any pattern (most patterns have a legitimate load-bearing form). It also does NOT trust isolated instance analysis (density matters; five load-bearing antitheses in a 500-word post is still tic territory).

## 2. The Seven Tier-S Patterns

### 2.1 "Not X, it's Y" antithesis

**Definition:** A negation-affirmation construction. Structural form: `[negation] [false framing], [affirmation] [true framing]`. Variants: "It's not X, it's Y" / "Not just X, but Y" / "Forget X; this is about Y" / "X is not the point; Y is."

**AI-tell version (generic antithesis-template):**
> "It's not just a tool, it's a partner."
> "This isn't just optimization, it's transformation."

The contrast is the whole insight. No specificity backs the framing.

**Load-bearing version (semantic-contrast-as-thinking-move):**
> "It is not 'I led the project.' It is 'I led the project that became the company's reporting standard.'" (specific factual reframe, names what's actually true)
> A contrast that steel-mans the conventional view first, THEN reframes it.

The contrast does argumentative work. It reframes a specific claim, steel-mans the opposing view, or compresses a load-bearing distinction.

**Discrimination criteria:**

| Test | Load-bearing | Generic AI-tell |
|---|---|---|
| Specificity anchor | Contrast is backed by named noun (number, artifact, person, dated event) | No specificity; the contrast itself IS the substance |
| Steel-manning | False framing being denied is a real, named position someone actually holds | False framing is a strawman generic ("it's not just a tool") |
| Semantic necessity | Removing the antithesis materially weakens the argument | Removing it produces a cleaner direct statement |
| Density | Within the brand x content-type density target | Density exceeds target |

**Edit recommendation:** Convert generic instances to direct statement with the missing specificity. Keep load-bearing instances within the density target. On LinkedIn, the discrimination tightens: even load-bearing instances should be load-bearing-and-rare.

### 2.2 Tricolon / list-of-three

**Definition:** A three-item list, often parallel phrases or clauses. Structural form: `A, B, and C` where the three items carry parallel weight.

**AI-tell version (filler tricolon):**
> "AI is transformative, innovative, and powerful."
> "The solution is fast, flexible, and scalable."

Three synonyms-of-the-same-thing. The list adds no semantic content beyond what one item carries.

**Load-bearing version (real tricolon):**
> Three distinct named phases or concepts, each with its own semantic content. Removing any one changes the meaning.

**Discrimination criteria:**

| Test | Real tricolon | Filler tricolon |
|---|---|---|
| Semantic distinctness | Each of the three items names something semantically distinct | Items are synonyms / near-synonyms / shades of the same concept |
| Specificity anchor | Each item is a concrete noun, named concept, or specific verb-phrase | Items are abstract adjectives or generic descriptors |
| Semantic necessity | Removing one item changes the meaning | Removing one item produces equivalent meaning |
| Density | <= 3 per 1,000 words | Density exceeds target |

**Edit recommendation:** Filler tricolons -> reduce to one specific item OR rewrite as a direct claim. Example: "AI is transformative, innovative, and powerful" -> "AI lets a single operator run workflows that previously required a five-person team."

### 2.3 Sentence-length variance (metronomic rhythm)

**Definition:** The standard deviation of sentence lengths across a piece. LLMs default to 15-25-word average sentences with low variance; humans mix fragments with 40+-word sentences.

**AI-tell version (metronomic):**
> "AI is changing how we work. It enables new workflows. Teams can move faster. The implications are significant."

Each sentence is roughly 5-7 words. Zero variance. Reads as generated.

**Load-bearing version (varied):**
> Fragments mixed with medium-length sentences and an occasional 40+-word sentence with multiple clauses.

**Discrimination criteria (guidance signal, NOT hard threshold):**

| Test | Varied (human-like) | Metronomic (LLM signature) |
|---|---|---|
| Standard deviation | >= 8 words for long-form (> 500 words); >= 5 for short-form | < 5 words for long-form; < 3 for short-form |
| Length range | Mix includes fragments (< 6 words) AND long sentences (> 30 words) | All sentences cluster in 12-22 word range |
| Average length | 14-22 words average is fine if variance is high; < 12 average AND low variance is fragment-pad; > 22 average AND low variance is run-on | Average + low variance combination is the signature |

**Measurement:** The stdev thresholds are guidance signals, not absolute floors. Some content has naturally lower variance (instructional, technical, tight argument). Flag as a signal when `stdev < threshold` so the operator can evaluate whether the rhythm fits the content type. Flag MORE strongly when mean is 15-22 AND stdev is low AND the content type isn't instructional/technical.

**Edit recommendation:** When metronomic detected, insert deliberate fragments (3-5 word punchy sentences) AND combine some neighboring sentences into longer multi-clause structures.

### 2.4 Hedging templates (calibrated vs template)

**Definition:** Constructions that qualify a claim. The pattern is universal in human writing; the AI-tell is template-shaped hedging that softens without committing.

**AI-tell version (template hedging):**
> "While there are certainly benefits, it's also important to consider..."
> "This is just one approach among many..."
> "It's worth noting that..."

The hedge has no specific uncertainty named, just a generic softening template.

**Load-bearing version (calibrated hedging):**
> "I might be wrong here, but the ranking shift looks like it's targeting template-formula content specifically, not AI content broadly." (bounded uncertainty with specific scope)
> "I'm biased because I came up through finance." (names the specific bias source)

**Discrimination criteria:**

| Test | Calibrated (signature) | Template (AI-tell) |
|---|---|---|
| Named uncertainty source | Names what specifically might be wrong (bias source, evidence gap, edge case) | Generic softener with no specific uncertainty named |
| Steel-manning | Acknowledges the opposing view with substance | Generic "many approaches exist" |
| Specificity anchor | Hedge is tied to a specific claim, scope, or boundary | Hedge floats above the prose |
| Semantic necessity | Removing the hedge overstates a real uncertainty | Removing the hedge produces a stronger, cleaner claim |

**Template-hedging signal phrases (density-conditional, NOT flat blocklist):** "While there are certainly benefits...", "This is just one approach among many...", "It's important to note that...", "It's worth noting that...", "Of course, [generic caveat]...", "Your mileage may vary...", "In today's rapidly evolving landscape...", "Needless to say..."

A single instance in a long-form piece is not automatically AI-tell; humans use these too. The signal is **density + lack of named-uncertainty-source**. Flag when: (a) > 3 template-hedging hits per 1,000 words, OR (b) 3+ different template phrases appear in the same piece, OR (c) any single instance has no specific uncertainty backing it.

**Edit recommendation:** Remove or rewrite template instances. If the underlying uncertainty is real, replace with calibrated hedging (name the specific bias / scope / boundary). If no real uncertainty exists, remove and state directly.

### 2.5 Resolution closers (neat wrap-up paragraphs)

**Definition:** A closing paragraph that pats the reader on the back, summarizing what was just said in a way that adds no new information. Often introduced by "In conclusion," "To summarize," "Ultimately," "At the end of the day," "The takeaway is..."

**AI-tell version:**
> "Ultimately, AI is changing how we work. By embracing these new tools, organizations can unlock new levels of productivity. The future belongs to those who adapt."

Restates the body's claims at a higher abstraction level, one notch more generic. Closes the loop without earning the close.

**Load-bearing version (no resolution closer, OR closer that does work):**
> The piece ends where the argument ends. When a closer appears, it names a mechanism, compresses a thesis in usable form, or commits to a next move.

**Discrimination criteria:**

| Test | Load-bearing close | Resolution-closer AI-tell |
|---|---|---|
| Adds new information | Names a mechanism, compresses a thesis, or commits to a next move | Restates what was just said at higher abstraction |
| Specificity anchor | Final sentence references a named noun from the body | Final sentence uses generic abstractions ("the future," "embracing change") |
| Opener phrase | No "Ultimately," "In conclusion," "To summarize," "At the end of the day" | One of those phrases opens the final paragraph |
| Semantic necessity | Removing the closer materially weakens the piece | Removing it produces a stronger, more confident ending |

**Edit recommendation:** A closer opening with "Ultimately," "In conclusion," etc. is a SIGNAL, not a flat ban. If the closer names a specific mechanism / compresses the thesis / commits to a next move -> KEEP (consider dropping the AI-tell opener phrase). If it restates the body at higher abstraction with no new information -> REMOVE. Never close on "What do you think?" / "Let me know in the comments"; reply-bait closer is a separate AI-tell.

### 2.6 Em-dash usage

**Definition:** Use of em-dashes (`--`/em) is brand-conditional. The default profile treats em-dashes as DEFAULT ZERO (each must individually earn one of three load-bearing uses). Density is a measurement-side fact, not a briefing-time target.

**AI-tell version (filler em-dash):** an em-dash dropped between clauses where a period or comma would work. For example, an em-dash flanking the aside "which has been growing rapidly" in "The team [em-dash] which has been growing rapidly [em-dash] is excited about this new direction," or an em-dash introducing the list "every workflow, every role, every business" in "AI changes everything [em-dash] every workflow, every role, every business."

Em-dash used as filler between clauses where a period or comma would work.

**Load-bearing version:**
> Acronym definition on first use. Sharp contrast where the dash is the punctuation that does the work. Emphatic parenthetical with genuine rhythm purpose.

**Discrimination criteria (per-instance):**

| Test | Load-bearing em-dash | Filler em-dash |
|---|---|---|
| Acronym definition | Em-dash defines an acronym on first use | Em-dash floats between clauses without naming anything specific |
| Sharp contrast | Em-dash introduces a deliberate reversal of expectation | Em-dash between independent clauses where a period works |
| Emphatic parenthetical | Em-dash flanks a parenthetical that adds load-bearing rhythm | Em-dash flanks an aside that could be parens or commas |
| Substitution test | Removing the em-dash (period / comma / parens) genuinely changes rhythm or meaning | Period or comma works without loss |

**Verdict semantics:** The script counts em-dashes and surfaces each instance with its line number for per-instance discrimination at the REASONED step. The verdict comes from the discrimination call: load-bearing instances KEEP, filler instances are edit recommendations. No numeric density target is surfaced to the drafting LLM; numbers live in `brand-voice-thresholds.json` (script-only).

**Exemption schema (applies regardless of brand em-dash policy):** Three classes are EXEMPT and must never be altered: (1) verbatim quoted external material; (2) titles of works / product names / proper nouns as officially published; (3) code spans / code blocks / CLI flags / file paths / URLs (`--dry-run` inside backticks is not authored punctuation). One safe substitution: numeric / date ranges written with an en-dash (2011-2019) become a plain hyphen, never a comma.

**Edit recommendation:** Filler em-dashes -> comma, period, or restructure. Pattern-match the three acceptable uses; convert everything else.

### 2.7 Invented-vocabulary creep

**Definition:** Concentration of invented or low-frequency conceptual vocabulary inside a single piece or across pieces in a content arc. Single-piece concentration is a tic; cross-piece concentration is homogenization.

**AI-tell version (single-piece creep):**
> A 2,000-word piece using a coined term 12 times where 3-4 would suffice. The word becomes the structural prop instead of one of several framings.

**Load-bearing version (coined vocabulary):**
> A coined term used 2-3 times in a single piece, tied to a specific framework definition. The term names a concept; the body builds on it.

**Discrimination criteria (single-piece):**

| Test | Load-bearing coined vocab | Tic creep |
|---|---|---|
| Concept anchor | Term names a specific concept that's then built on | Term floats as a prop without a specific definition |
| Single-piece count | <= 6 instances for long-form (> 1,000 words); <= 3 for short-form | > 10 instances for long-form; > 5 for short-form |
| Distribution | Concentrated near the concept's introduction + deliberate callbacks | Scattered evenly throughout, used as filler |

**Discrimination criteria (cross-artifact):**

| Test | Load-bearing arc vocabulary | Cross-artifact creep |
|---|---|---|
| Number of artifacts in arc | >= 3 artifacts in the same content arc | (same threshold) |
| Term appears in | 1-2 artifacts in the arc | >= 4 of 5 artifacts in the arc |
| Cumulative count across arc | < 12 cumulative | > 20 cumulative |
| Semantic necessity | Each artifact's instance does specific work | Term has become a vocabulary tic across the set |

**Edit recommendation (single-piece):** Reduce count to within target. Replace some instances with the underlying noun the coined term references. Keep the highest-value instances (introduction + 1-2 deliberate callbacks).

**Edit recommendation (cross-artifact):** When the same coined term appears in >= 4 of 5 arc artifacts, substitute alternative framings in some artifacts. The arc tells one thesis; each artifact frames it differently.

## 3. Pattern Composition (When Two Patterns Interact)

Some patterns compose. Watch for these compound forms:

| Composition | Description | Discrimination |
|---|---|---|
| Antithesis + tricolon | "Not X, not Y, but Z" | Real if X and Y are distinct named positions and Z is the specific reframe. Tic if all three are vague or synonymic. |
| Hedging + resolution closer | "Of course, your mileage may vary. Ultimately, the future belongs to those who adapt." | Always tic. Two AI-tell patterns reinforcing each other. Remove both. |
| Em-dash + hedging | "While there are certainly benefits [em-dash] and this is critical [em-dash] it's worth noting..." | Always tic. Remove both. |
| Resolution closer + tricolon | "Ultimately, AI is transformative, innovative, and powerful." | Always tic. Remove the closer entirely. |
| Antithesis + sentence-length variance | "It's not just a tool. It's a partner. Powerful. Flexible. Scalable." | Always tic. Restructure entirely. |

Compound tics are stronger signals than individual patterns. When two patterns compose into a recognized tic shape, **FLAG for operator review** even if individual densities are within their per-pattern targets. The skill does NOT auto-block on compound tics; the operator decides per-instance.

## 4. Calibration Notes

The thresholds and discrimination criteria in section 2 are calibrated for current platform reality and current LLM defaults. Both change over time.

### 4.1 Revisit cadence

- **Periodic platform re-scan:** re-check platform algorithm research. Are the density targets still right? Did any pattern stop being an AI-tell because models reduced its use?
- **Periodic voice re-scan:** re-read your own published content. Has your signature shifted? Are new authentic patterns emerging that the discrimination criteria should preserve?

### 4.2 The longitudinal contamination risk

As AI-generated content saturates a register (e.g., the false-modesty register, the generic-antithesis register), structures that read as authentic today may read as AI-template later, because the structure has been pattern-matched into AI-default output by then.

The defense is NOT to widen the anti-pattern coverage to flag every humility-adjacent structure (that flattens authentic voice). The defense is to keep voice-doc specificity tight enough that authentic patterns remain distinguishable: specific bias source named, specific friction named, specific dated event referenced. The discrimination criteria in section 2.4 (named uncertainty source, specificity anchor, steel-manning substance) ARE the longitudinal defense.

### 4.3 Pattern additions

This file lists seven patterns. When new structural patterns surface (from platform research, content re-scans), add them via section 1's general discrimination model. Don't expand the list without applying the model's six steps to the new pattern first.

## 5. Cross-References

| Resource | Purpose |
|---|---|
| `.claude/skills/content-authenticity/references/brand-voice-routing.md` | Brand context routing + per-brand override values (Step 2 reference) |
| `.claude/skills/content-authenticity/references/content-type-taxonomy.md` | Content type to rule-source mapping + per-type modifiers (Step 3 reference) |
| `.claude/skills/content-authenticity/references/flow-and-authenticity-checks.md` | Per-brand affirmative checklist (Step 6 reference) |
| `docs/reference/shared/authenticity-checklist.md` | Universal Tier-0/1/2/3/R word banks |

## 6. Reconciliation Discipline

When this pattern set conflicts with operator direction in the active session (e.g., operator says "the em-dash on line 47 is load-bearing" but the criteria flag it), the operator can override per-instance verdicts; this file flags those overrides for the QC report's "Operator overrides" section. Repeated overrides on the same pattern signal the discrimination criteria need recalibration.
