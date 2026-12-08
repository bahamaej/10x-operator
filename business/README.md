# business/ (your working layer)

This is where the work lives: the brand voice your content is written in, the clients you serve, the content you produce, and the projects you run. Plain Markdown that you own, edit, and carry anywhere. Where `knowledge/` is what the system remembers, `business/` is what the system is currently doing.

## The folders

| Folder | What goes here | Written by |
|---|---|---|
| `brand/` | Your voice guide (`voice.md`): tone, signature patterns, words to use and avoid. Loaded before any content is drafted. | `/setup`, or by hand |
| `clients/` | One folder per client engagement: status, reports, deliverables, and any nested projects. Kept isolated, never cross-referenced between clients. | client work, or by hand |
| `crm/` | Your contacts and deals, one file each, plus `pipeline.md`, the one-page list of open deals. See `crm/README.md`. | the revenue pack (`python3 scripts/kit.py pack on revenue`), or by hand |
| `offers/` | What you sell, in levels (`tiers.md`), with the prices you set. | `offer-builder` in the revenue pack, or by hand |
| `content/` | Dated content work: briefs, drafts, and their `.qc.md` check files. | the writing pack (`python3 scripts/kit.py pack on writing`), or by hand |
| `projects/` | One folder per project: requirements, status, progress, and deliverables. | `/new-prd`, status skills, or by hand |

## Filename conventions

- Content briefs: `content/YYYY-MM-DD_<slug>_brief.md`
- Content drafts: `content/YYYY-MM-DD_<slug>.md` plus the sibling `content/YYYY-MM-DD_<slug>.qc.md`
- Offers: `content/YYYY-MM-DD_offer_<slug>.md`, or `projects/<project>/offer.md` if tied to a project
- Client status reports: `clients/<client>/reports/YYYY-MM-DD_status.md`
- Meeting captures: `clients/<client>/YYYY-MM-DD_meeting-capture.md`

The `.gitkeep` files just keep the empty folders in version control; delete them once you have real entries.
