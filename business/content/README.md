# business/content/

Dated content work lives here: briefs, drafts, and the QC record for each draft. Plain Markdown, one file per piece, named so the date sorts them and the slug tells you what they are.

## What goes here

- **Briefs** from `brief-generation`: `YYYY-MM-DD_<slug>_brief.md`.
- **Drafts** from `content-drafting` or the `content-writer` agent: `YYYY-MM-DD_<slug>.md`.
- **QC records** as siblings of each draft: `YYYY-MM-DD_<slug>.qc.md`. The draft file holds only paste-ready content; the authenticity report, headline reasoning, and process notes live in the sibling.
- **Offers** from `offer-builder`: `YYYY-MM-DD_offer_<slug>.md` (unless the offer is tied to a project, in which case it goes to `business/projects/<project>/offer.md`).

## Convention

- One file per piece. Name dated entries `YYYY-MM-DD_<slug>.*`.
- Keep the content file clean: no QC noise inside it. The `.qc.md` sibling carries that.

The `.gitkeep` file just keeps the empty folder in version control; delete it once you have real entries.
