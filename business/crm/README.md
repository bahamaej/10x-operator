# business/crm/ (your company brain)

A lightweight, file-based CRM. The other skills read and write here, so it is the company brain: who you know, and what is in the pipeline. No external tool required. Plain Markdown you own and carry anywhere.

## Two record types

| Type | What it is | Where | Filename |
|---|---|---|---|
| **Contact** | A person or org you deal with. | `contacts/` | `YYYY-MM-DD_<slug>.md` |
| **Deal** | An opportunity moving through the pipeline. | `deals/` | `YYYY-MM-DD_<slug>.md` |

One Markdown file per record, built from the templates in `templates/` (`crm-contact.md`, `crm-deal.md`). `pipeline.md` is the at-a-glance board: one row per open deal.

## Lifecycle

A deal that closes-won graduates to its own engagement folder under `business/clients/<name>/`. A deal that closes-lost stays here, so a future reactivation can revisit it instead of starting cold.

## Integrations

External CRMs (Notion, Airtable, and the like) connect as optional add-ons that mirror these files; the files stay the source of truth. See `docs/integrations/`.

The `.gitkeep` files just keep the empty folders in version control; delete them once you have real records.
