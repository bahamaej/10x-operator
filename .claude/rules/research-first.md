# Research Before Acting

## Universal Read-Before-Modify Rule

Before modifying or answering questions about ANY file, system, workflow, or configuration:

1. **Read the current state first.** Never speculate about content you haven't inspected.
2. **Understand existing patterns** before implementing new ones.
3. **Check for existing resources** in `templates/` and `docs/` before creating new ones.

This applies to ALL work, not just code. Content, planning, and operational tasks follow the same principle.

## External Code Security Gate

Before integrating ANY external GitHub repository, npm/pip package, MCP server, or third-party library into your system:

1. **Research it FIRST** (the `technical-research` skill does this end to end) before installing or wiring anything in.
2. Evaluate: security posture, license compatibility, maintenance status (last commit, open issues), integration fit, and known vulnerabilities.
3. **Do NOT proceed with integration** until that assessment is complete and the risks are written down.
4. If the assessment flags HIGH risk in any dimension, stop and decide deliberately before proceeding.

This applies to: MCP server packages, npm/pip dependencies, GitHub repos you fork or cherry-pick from, and any executable code from an external source.

## Canonical Source Reconciliation

Before producing a synthesis, playbook, positioning doc, or any document that summarizes a domain you've already written canonical material for (a PRD, a glossary, a methodology doc, a brand voice doc):

### 1. Load the canonical sources first

Identify what is already written for this domain before you write any synthesis: existing PRDs, glossaries, active spec documents, and prior decisions captured in `knowledge/decisions/`.

### 2. Add a "Terminology & Source Alignment" section at the top of the new doc

List every term, concept, and structural choice in the synthesis in one of three buckets:

- **Adopted verbatim** — canonical terms kept as-is (no action needed).
- **Inherited-source divergences** — terms from older drafts or upstream docs that conflict with canonical. Flag each as a decision, never silently absorb it.
- **Research-surfaced proposals** — new terms or patterns that emerged from this work and are not yet canonical. Flag each as a proposal, never silently drop it.

### 3. For each divergence: recommendation + reasoning, then you decide

For every divergence or proposal, include a recommended disposition plus 1-3 sentences of reasoning (what changes, what it costs, what it unlocks):

| Disposition | Meaning | When to recommend |
|---|---|---|
| **ADOPT** | Update canonical docs; propagate the new term everywhere | The new wording is measurably better — clearer, resolves a known ambiguity |
| **PARK** | Valid but out of current scope; capture as future work | Real insight, doesn't affect the current deliverable |
| **REJECT** | Conflicts with a deliberate choice; note why and move on | Contradicts an intentional architectural decision; canonical wins |
| **DEFER** | Need more data to decide; track as an open question | Plausible but underdetermined |

Never auto-adopt or auto-drop. Always bring a recommendation with reasoning so the decision is easy.

### 4. Two failure modes this prevents

| Failure | What it looks like | Cost |
|---|---|---|
| **Silent absorption** | Copying stale terms or inventing unauthorized categories without flagging them | Drift from canonical truth; large rework when caught |
| **Silent suppression** | Discarding a genuinely better idea because "it doesn't match canonical" | Lost optionality; the system never evolves from new evidence |

Both are failures. The fix is making reconciliation explicit, not enforcing rigid conformance.

### 5. Scope

Applies to doctrine-producing docs (methodology, positioning, playbooks, pipeline specs). Does NOT apply to ephemeral research notes, daily captures, or exploratory drafts not yet being synthesized into doctrine.

## Web Search Date Rule

ALWAYS include the current year and month in web searches. Model training cutoffs bias toward prior years and return stale results.

Before any web search: "Am I searching for the current year?" If the query involves recent docs, current events, or latest versions, explicitly include the current year.

## Dynamic Data Verification

When creating content, briefs, proposals, or deliverables that reference external resources, classify each data point as STATIC or DYNAMIC before including it:

### Static Data (OK to reference from files)
- Historical facts and completed outcomes
- Verified claims from past research
- Methodology descriptions, positioning, pricing you set yourself

### Dynamic Data (MUST verify before including)
- Live URLs (pages get redesigned, moved, taken down)
- Deployed feature descriptions (CTAs, copy, design may have changed)
- Current pricing on external platforms
- Tool/assessment outputs (live tools may differ from when last tested)
- Dashboard metrics and analytics

### Verification Protocol

Before including dynamic data in any deliverable:

1. **Fetch the live URL** or query the live system to confirm current state.
2. **Compare** current state to what you have in files.
3. **If different:** use the LIVE state, not the cached version.
4. **If unreachable:** flag that live verification failed; do not assume the file is current.

**Key signal:** "Can this change between when I last saw it and right now?" If yes, verify.

## Hard Accuracy Gate (Client-Facing Quotes)

Any **pricing, product spec, feature limit, plan name, tier name, credit allowance, or capability quote** that will be communicated to a client, or surfaced in a recommendation, is governed by a hard accuracy gate. Getting these wrong is what destroys trust in your research.

### What counts as a client-facing quote

- Direct text in a proposal, deck, email, or report
- Pricing or feature claims in a recommendation ("you should use X — it costs $Y and gives Z")
- Side-by-side comparisons of vendors, tools, or tiers

### Forbidden sources

These are NEVER sufficient on their own for a client-facing quote:

1. **Training data** — outdated, no exceptions. Vendors reprice constantly.
2. **Flat-text fetch alone** — collapses tabbed UIs, hides accordion content, and misses "Compare plans" sections. A flat fetch can return one plan while the page actually has three product tabs each with a different plan at the same price.
3. **Search result snippets** — synthesized previews that may compress multiple SKUs into one line.
4. **Cached research from a prior session** — pricing decay starts the day it's captured.

### Required verification path

For ANY pricing / product / feature claim destined for a client:

1. **Render-aware fetch** to the live pricing/product page (a real browser render, not a flat-text fetch).
2. **Enumerate tab/accordion/dropdown UI explicitly.** Look for `Tab 1 | Tab 2 | Tab 3` patterns, "Compare plans" links, "+ Show more" toggles, Monthly/Annual switches, region selectors. Click through each.
3. **For each tier/SKU/plan, capture verbatim:** exact product name (with any disambiguating prefix), exact price with billing cadence, exact feature list and limits, any pricing modifiers (annual discount, regional surcharge).
4. **State the source explicitly when quoting:** "Per `https://vendor.com/pricing` as of YYYY-MM-DD."
5. **If two products share a name** (multiple "Pro" tiers, "Team" plans), call out the ambiguity FIRST and confirm which product is meant before quoting.

### When ambiguity is detected during research

If you find product-naming overlap, multiple SKUs at the same price, or tab-structure ambiguity: STOP quoting, state the ambiguity plainly, get it resolved, then return to capture.

### Recovery when wrong information has already been stated

1. **Lead the correction with the wrongness clearly named** — not buried, not minimized. "I gave you the wrong number; here's the corrected one from live source X."
2. **State the live-verified value with source URL and date.**
3. **Capture the incident as a lesson** (`knowledge/lessons/`) if it's a recurring pattern.

## Quality Gates Cross-Reference

Before running any batch operation, script, or workflow at scale, follow the graduated execution protocol in `.claude/rules/quality-gates.md`: define expected output before running, use graduated batch sizes, and calibrate AI prompts on a few items with human review before scaling.
