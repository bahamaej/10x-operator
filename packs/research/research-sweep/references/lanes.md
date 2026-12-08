# Research sweep lanes

Five lanes. The first three run by default, in parallel, one fresh helper each on the fast model. The last two run on the person's word. Every lane writes its own file to `<dest>/lanes/<YYYY-MM-DD>_<lane>.md` as it finishes, with the queries it ran at the top and "nothing found" written out when that is the result. Which tool runs each lane, and its exact invocation, is in `references/research-setup.md`, section Lane surfaces. The defects below are the ones seen in use.

## Lane prompt shape (all lanes)

Every lane helper receives: the sweep brief (question, purpose, scope, recency window, what good looks like), the source tiers from the setup file, the recency-window preamble from `references/prompt-patterns.md`, the instruction to include the year and month in every query, the evidence-class tags to apply on capture, and the output path. It receives no founder bio, no business story, no preferred outcome, and no other lane's output.

## 1. exa (default): web retrieval

- **Surface:** the setup file, section Lane surfaces.
- **Good at:** current, clean sources fast; primary reports and named studies; vendor and consultant landscapes.
- **Prompt shape:** queries that vary the vocabulary (the buyer's words, the vendor's words, the practitioner's words), as many as it takes to cover each vocabulary; fetch the top sources that the source tiers rate primary or secondary; capture the claim, the URL, the date, the source class.
- **Defects:** a practitioner quote inside a vendor article is vendor-curated, tag it so; snippets are not sources, fetch the page; never a price or a product spec (the price-and-spec rule).

## 2. last30 (default): the thirty-day multi-platform scan

- **Surface:** the setup file, section Lane surfaces.
- **Good at:** what the conversation is right now, which venues carry it, off-thesis topics the brief did not anticipate.
- **Prompt shape:** the question in the audience's words plus one or two adjacent phrasings; ask for the venue breakdown, not only the top posts.
- **Defects:** its X leg under-samples; run the grok lane alongside when it is available. A negative here is venue discovery, not absence. Engagement weighting favours loud venues; note which venues were quiet rather than empty.

## 3. grok (default): the X-native read

- **Surface:** the setup file, section Lane surfaces. Run it read-only and with every other connected tool switched off (Gotchas in `SKILL.md`).
- **Good at:** where practitioners talk on X, who the loud voices are, the phrasing a market uses; finding the venues the community lane should then mine.
- **Prompt shape:** one prompt asking for recent X posts and accounts on the question, with dates, handles and the post text quoted; a second prompt asking where else (groups, forums, newsletters) those accounts point.
- **Defects:** probabilistic, model-synthesized retrieval, so quotes are verified against the post before they carry a `[practitioner-verbatim]` tag; often thin as direct evidence; exact metrics need an API lane.

## 4. reddit (optional): the community lane

- **Surface:** the setup file, section Lane surfaces. Runs only when the person asks for it or says yes when offered; then it costs credits by the Paid calls rule.
- **Good at:** the decisive practitioner voice when the venue is right; pain in the audience's own words.
- **Prompt shape:** venue discovery first (which communities are practitioner-owned, not vendor rooms), then the anchored mine with the vocabulary the other three lanes surfaced.
- **Defects:** comment attribution can misfire, so hand-verify any quoted comment against its source post; a tool failure can fail clean, so open the real output file before consuming it; no negative before the anchored mine.

## 5. deep (optional, asked first): the depth lane

- **Surface:** the setup file, section Lane surfaces. Its report is captured to a file under `<dest>/research/sources/`.
- **Good at:** one long-form, reasoned report over many sources on a landscape question; cross-engine convergence when both engines run.
- **Prompt shape:** the sweep brief plus any scope overlay the setup file names; the assembled prompt saved before the engine is driven.
- **Defects:** ten to twenty-five minutes; a browser session is a singleton, so nothing else drives that browser meanwhile; the report is an engine output and goes through the extraction pass like every other lane, never straight into the synthesis.

## What the extraction pass does with the lane files

One fresh helper on the fast model, all lane files, verbatim claims only: claim, source, URL or permalink (or "permalink not captured"), source class tag, source tier, as-of date of the source, novelty label (NEW / INCREMENTAL / RENAMED), and `[UNSUPPORTED]` where a statistic's trace ends in vendor content. A claim whose source predates the brief's recency window is kept with its date and marked `[OUT-OF-WINDOW]`; the synthesis lists those separately. The register is the only input the synthesizer sees.
