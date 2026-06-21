# Changelog

All notable changes to 10x-operator are recorded here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- **Operator's guide.** A self-contained `docs/operator-guide.html`: a branded, plain-language reference covering what the system is (P.H.A.), how to run a session, every capability with copy-paste command blocks, worked examples, the guardrails, and where the business lives. Generic and rebrandable out of the box (swap the wordmark, edit the `:root` colors, replace the placeholder names), with a "Make this guide yours" callout and rebrand instructions in a header comment. Complements `docs/start-here/` (install path) rather than duplicating it.

- **Invoice generation.** A `generate-invoice` skill plus a reusable one-page `templates/invoice-template.html`, driven by a `business/brand/billing.md` seller block (entity, bank details, brand colors, default VAT rate). It computes VAT and a flexible installment schedule from the figures you supply, never invents a number, and renders to PDF (browser-print, with an optional Playwright/WeasyPrint helper). Draft-only: it never sends or charges.

- **Tiered proposals.** `offer-builder` gains a `package-tiers` operation that authors a `business/offers/tiers.md` value ladder (entry / middle / top), and `proposal-builder` reads it to present a proposal as a choice of engagement depth, anchored on the middle tier. Prices stay yours to set; the skill never invents one.

- **Access-release & handover terms.** `contract-drafter` gains an access-release variant for one-sided handovers (releasing admin access, transferring files to a new host), backed by a new `templates/terms-and-release.md`. Draft-only, with jurisdiction-specific clauses (governing law, liability cap, data-protection statute) left for an attorney to set.

- **Cold outreach.** A `cold-outreach` skill for prospects with no prior relationship: a first cold email or a Facebook/WhatsApp message, anchored on something real about the prospect, with a soft reply-based call to action. Drafts in your voice, fabricates no claim, and never sends.

- **Backend-request boundary.** A `request-from-backend` skill for capabilities that need a standing data backend (a database, crawlers, scoring, external APIs) this file-based OS does not run. Instead of faking the result, it names the boundary and produces a structured request to hand to your backend team. The capability list is configurable per instance.

- **Done-for-you handover greeting.** The SessionStart primer detects a `business/DFY-HANDOVER.md` sentinel (a pre-configured, handed-over instance) and, on the first sessions, points the new owner to `SETUP-SUMMARY.md` and `/personalize` instead of the generic greeting. Absent the sentinel, behavior is unchanged. This makes a done-for-you handover a first-class flow.

- **v1.0.0, the first public launch.** The initial open-source release of 10x-operator: a file-based business operating system you run from your terminal.

  At a high level, the launch includes:

  - **The methodology.** P.H.A. (Personalization, Hub, Automation), the lens the whole system is organized around.
  - **The working parts.** The shipped agents, reusable skills (some run by name like `/setup`), and always-on enforcement rules that make the system work day to day.
  - **The documentation.** A start-here path from zero to a first session, plus methodology, integration, and contribution guides.
  - **A worked example.** A fully built fictional workspace so you can see the system in use before you set up your own.
  - **The revenue layer.** A file-based CRM (`business/crm/` with contacts, deals, and a pipeline board) and the Revenue Pack skills that run on it: `call-feedback`, `lead-qualification`, `pipeline-review`, `proposal-builder`, `contract-drafter` (draft-only), `follow-up-writer`, and `meeting-actions`. Every skill writes to a persistent home, and every outbound message is a draft for you to review and send.
  - **Output homes.** Each skill that produces durable work lands it in an organized place (`business/`, `knowledge/`) instead of leaving it in the chat. A continuous-integration check keeps it that way.
