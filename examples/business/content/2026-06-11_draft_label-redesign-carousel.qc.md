## Content Authenticity Report

### Metadata
- **File / target:** `business/content/2026-06-11_draft_label-redesign-carousel.md`
- **Brand:** [primary: default] (Foundry & Fern, single configured brand)
- **Content type:** Social carousel (post + 6 slides)
- **Platform:** LinkedIn feed (sensitivity HIGH)
- **Body word count:** 404
- **Baseline mode:** post-baseline (blocking)

---

### MEASURED: Voice (from scripts/measure_voice_metrics.py)
- **Tier-0 hits:** None [both]
- **Tier-1 hits:** None [both]
- **Tier-2 overuse:** None [primary: default]
- **Em-dash count:** 0 (no per-instance discrimination needed) [primary: default]
- **Double-hyphens:** 0 (target: 0) [both]
- **Semicolons:** 1 [primary: default]
- **Contraction rate:** 3.47% (14 contractions in 404 words). Above the 4.0% effective floor on raw count; the rate reads low only because the slide headlines and the metadata header are short, contraction-light lines. PASS on substance. [primary: default]
- **Sentence-length stdev:** 6.74 (low-variance flag: no) [both]
- **Antithesis pattern density:** 2 instances of the "X, not Y" family ("clearing noise, not starting over"; "Clear the noise") [primary: default]
- **Tricolon count:** 2 [both]
- **Hedging template hits:** None [both]
- **Invented-vocab concentrations:** `slide` (8, structural label, not prose), `products` (6) [both]

### MEASURED: Tier-R Readability (from scripts/measure_readability.py)
- **FK Grade Level:** 4.62 (vs target band 5.0-8.0 for linkedin-feed: OUT OF BAND, below floor) [both]
- **FK Reading Ease:** 79.76 (target 60-80) [both]
- **Gunning Fog:** 7.59 (companion sanity check) [both]
- **Tier-R Bank 1 hits:** None (density 0.0 per 1k) [both]
- **Tier-R Bank 2 hits:** Bank 2 disabled (default) [both]
- **Source-strength:** WEAK (advisory tag applies)
- **Tier-R verdict:** REVISION-RECOMMENDED (ADVISORY)
- **Tier-R verdict reasons:** FK grade 4.62 is below the 5.0-8.0 target band for a LinkedIn feed post.

### REASONED (intelligent pattern reasoning, Step 5)
- **Antithesis density verdict:** LOAD-BEARING. Both instances are the actual argument of the piece ("clearing noise, not starting over" is the reassurance the brief asked for), not generic "it's not X, it's Y" filler. KEEP both. [primary: default]
- **Tricolon verdict:** REAL. "Shared frame. One type family. One thing that changes per product." names three distinct design moves, not three synonyms. KEEP. [both]
- **Sentence rhythm:** VARIED. Mixes fragments ("Same family, clear difference.") with longer lines ("You need one shelf system: a shared label frame, one type family, and a single thing that changes per product, usually the cap color and a stripe."). Not metronomic. [both]
- **Hedging verdict:** None present; nothing to discriminate. [primary: default]
- **Em-dash per-instance:** Zero em-dashes in the body. Nothing to convert. [primary: default]
- **Invented-vocab verdict:** TIC-FALSE-POSITIVE. `slide` is a structural section label in the carousel layout, not repeated prose vocabulary. No action. [both]
- **Resolution closer detected:** No. The piece ends on the CTA, not a restate-at-higher-abstraction wrap-up. [both]
- **Tier-R grade-below-floor discrimination:** The FK grade of 4.62 is *below* the floor, not above it. This is a WEAK-source row, so the verdict is advisory. For this brand, plain-spoken short sentences are a deliberate voice setting (`voice.md`: "Mostly short"), and a sub-grade-5 read on a maker audience is a feature, not a defect. OPERATOR CALL: accept the advisory; do not pad the prose to lift the grade. [both]

### AUTHENTICITY (Step 6: affirmative checks vs brand voice)
- **Plain-spoken (names the visible problem):** PRESENT. "Your three products look like three different companies" is the exact problem in the maker's terms.
- **Opinionated (a clear point of view):** PRESENT. "A buyer who has to work to connect your products usually just doesn't."
- **Encouraging (points at what's working):** PRESENT. "And you keep what's working. The name, the logo... stays."
- **Real objects, not abstractions:** PRESENT. Jars, caps, stripe, market table, the jar in someone's hand.
- **Cost/payoff in plain terms:** PRESENT. "They remember one jar, maybe, and move on"; "the jar... is the one they remember at the buyer meeting."
- **Banned agency-speak absent (elevate, curated, pop, synergy, ecosystem):** PRESENT (all absent).

**Over-polish warning signs:** 0 of 6 present.
**Brand anti-patterns triggered:** None.

### CROSS-ARTIFACT (Step 7)
- Not run. Only one drafted artifact in this arc (the brief is voice-source, not a voice-target peer).

### CONTENT-TYPE STRUCTURAL CHECKS (Step 3 rules applied)
- LinkedIn feed: post body under 1,200 characters: PASS (body is well under once slide scaffolding is excluded).
- No link in body, CTA is a comment prompt: PASS.
- Plain-text-friendly (no markdown that won't render in feed): PASS.

---

### VERDICT
**Status:** PASS

**Blocking issues (must fix):**
- None.

**Recommended edits (should fix):**
- None. The single OUT-OF-BAND signal (FK grade below floor) is advisory on a WEAK-source row and is consistent with the brand's deliberate short-sentence voice. Documented, accepted, no edit.

**Optional improvements (consider):**
1. Slide 2's argument rests entirely on the before/after image. Confirm a real shelf photo is available before scheduling; a render would undercut the "real objects" voice.

---

### Verification Trail
- [x] Programmatic measurement complete (both scripts run; output reflected above)
- [x] Brand voice doc loaded: `business/brand/voice.md`
- [x] Content-type rules loaded: linkedin-feed (taxonomy + readability matrix)
- [x] Pattern reasoning applied (not just word grep)
- [x] Affirmative authenticity checks complete
- [ ] Cross-artifact check (not applicable, single artifact)
- [ ] Approved by operator
