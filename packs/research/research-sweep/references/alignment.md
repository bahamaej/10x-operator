# Extraction pass and source alignment

Two procedures that keep a sweep honest. The extraction pass (step 4) runs on every sweep. Source alignment (step 5) runs only when the brief names canonical sources: documents the person already treats as settled, such as a requirements page, a glossary, a positioning page, a methodology.

## The extraction pass

Run it on every lane file and on any outside report or engine output that enters the sweep, before any claim reaches a synthesis.

1. **Extract verbatim-faithful.** Pull claims as stated. No smoothing, no rounding, no inferring a cleaner number than the source gives.
2. **Flag the unsupported inline.** Tag every claim with no verifiable source at all (neither Tier 1 nor Tier 2 below) with an explicit `[UNSUPPORTED]` marker. Fabricated-looking sample sizes, laundered citation chains and round "percentage lift" figures are the usual tells. A well-sourced single-source claim is Tier 2, not `[UNSUPPORTED]`.
3. **Keep a source register.** A table of claim, source, tier beside the extract. Tier 1 is independent cross-source convergence; Tier 2 is a well-sourced single source; `[UNSUPPORTED]` is neither.
4. **Quarantine `[UNSUPPORTED]` statistics** from any client-facing or outward use until a primary source confirms them. Same bar as the price-and-spec rule: an unsupported statistic is a forbidden source until a primary source confirms it.

## Source alignment

Applies before a synthesis that integrates or summarizes a domain against existing canonical sources. It does not apply to ephemeral research notes or to exploratory sweeps that are not yet becoming doctrine, playbooks or client-facing work.

1. **Load the canonical sources first.** What is already codified for this domain: requirements pages and their terminology sections, glossaries, active specifications, prior decisions the person has recorded.
2. **Add a "Terminology and source alignment" section to the synthesis.** List every term, concept and structural choice in one of three buckets:
   - **Adopted verbatim.** Canonical terms kept as they are. No action.
   - **Inherited-source divergences.** Terms from older source material that conflict with the canonical ones. Each is flagged as a decision, never silently absorbed.
   - **Research-surfaced proposals.** New terms, concepts or patterns the research produced that are not yet canonical. Each is flagged as a proposal, never silently dropped.
3. **Label each divergence and give the reason, then apply it.** One to three sentences: what changes, what it costs, what it unlocks.

   | Label | Meaning | When to use it |
   |---|---|---|
   | ADOPT | Update the canonical documents; carry the new term everywhere. Words or a look marked approved change only on the person's yes | The new insight is clearly better: a clearer name, a finer distinction, or it resolves a known ambiguity |
   | PARK | Valid but out of current scope; captured as future work | The insight is real but does not affect current deliverables |
   | REJECT | Conflicts with a deliberate choice; note why and move on | The insight contradicts an architectural choice the person made on purpose. The canonical source wins |
   | DEFER | Needs more data; tracked as an open question | Plausible but underdetermined. Flag it for the next research wave |

   The labels are the session's call: most are a reading of the sources, not a decision only the person can make. The page lists every label with its reason, so the person can see them all and change any. A label goes to the person before it applies when it rejects or rewrites a line quoting them, or changes a price, a named client, or which clients the business takes.
4. **The two failures this prevents.** Silent absorption: stale terms or invented tiers from old source material are copied in without a flag, and the drift spreads through everything written after. Silent suppression: a research-surfaced insight is discarded because it does not match the canon, and the canon never improves from new evidence. Both are failures; the fix is making the reconciliation explicit, not rigid conformance.
