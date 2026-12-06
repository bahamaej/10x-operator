---
name: contract-drafter
description: "Turns agreed terms into a draft engagement letter or simple statement of work, drafts a one-sided access-release or handover-terms document, and flags what is missing before a lawyer sees it. Produces a clearly labeled DRAFT for a lawyer's review only: not legal advice, and it never sends, files or signs anything. Use for a draft contract, an engagement letter, a statement of work, a client agreement, or handover terms."
argument-hint: "[client name or a short description of the engagement]"
license: MIT
metadata:
  pack: revenue
---

# Contract Drafter

Ask for it in plain words ("draft the agreement for...") or run it as `/contract-drafter` in Claude Code.

> **THIS SKILL DOES NOT GIVE LEGAL ADVICE.** Everything it produces is a draft for a lawyer's review, a starting point to save you blank-page time, not a legal opinion and not a contract you should rely on. A qualified attorney must review any draft before it is sent, signed, or used. The skill is not your lawyer and must never present itself as one. It never sends, files, signs or submits anything; sending and signing are your steps, after a lawyer has read it.

Turns terms you have already agreed with a client into a draft engagement letter or simple statement of work, and flags what looks off-standard or missing before it goes to an attorney. You supply the terms; the skill assembles them into a conservative draft and tells you where the gaps are.

This sits downstream of the proposal-builder skill (same pack) and the negotiate-it skill (thinking pack, which must be on): once the deal is agreed, this gets the paperwork started. It does not decide terms, set prices, or replace legal review.

**Customize freely.** The structure below is a standard skeleton, not law for your situation. Every specific term is yours to set, and a lawyer has the final word.

---

## How to invoke

Take the engagement from `$ARGUMENTS` (if your tool does not fill it in, use what the person asked for). It is either a client name or a short description of the work.

- "Draft the agreement for mara-quist"
- "Draft the contract for the booking system build for the bakery"

If no engagement is named, ask which client this is for and whether a related deal or proposal exists. Then gather the agreed terms (below) before drafting. Never fill an agreed term with a guess; an unsupplied term is a flag, not an invention.

---

## Inputs (the operator supplies the terms)

Collect these from the operator. Optionally read the related deal at `business/crm/deals/<slug>.md` or a proposal in the client's folder under `business/clients/` to pre-fill what is already written down, but treat the operator's stated terms as authoritative.

1. **Parties:** legal names of both sides (the operator's business entity and the client).
2. **Scope:** what is being delivered, bounded. The clearer the scope, the fewer disputes later.
3. **Timeline:** start, milestones, and end or review date.
4. **Fee structure:** how much and on what model (fixed, hourly, retainer). This is the operator's number; the skill never invents it.
5. **Payment terms:** when payment is due, in what installments, and what happens on late payment.
6. **Anything else agreed:** revisions, IP ownership, confidentiality, termination, and the like.

---

## Method

1. **Populate the template from the supplied terms.** Fill `templates/agreement-draft.md` with what the operator gave you, in plain language. Every term not supplied stays a `[CUSTOMIZE]` placeholder; do not fill a money figure, a date, or a party name with a guess.
2. **Flag what is off-standard or missing.** Run the checklist below and surface every gap as a visible flag in the draft, not a silent omission. A simple agreement that is missing one of these is the common source of disputes:
   - No payment terms, or payment terms with no due date or late-payment handling.
   - No termination clause (how either side ends the engagement, and what is owed if they do).
   - Vague or open-ended scope (the most common cause of scope-creep disputes).
   - No IP ownership or licensing line (who owns the work product).
   - No confidentiality line, where the work touches sensitive client information.
   - A fee or payment schedule that contradicts the proposal or deal record.
3. **Produce a clearly-labeled draft.** The disclaimer header sits at the top of the output. The status line says DRAFT. Nothing in the draft phrasing implies it is final, vetted, or legally sufficient.
4. **Remind the operator to get attorney review.** Close every run by stating, plainly, that a qualified attorney must review the draft before it is sent or signed.

---

## Structured output

The draft MUST open with the disclaimer header below, verbatim, before any other content.

```markdown
> **DRAFT - NOT LEGAL ADVICE.** This document was assembled from terms you supplied as a
> starting point only. It is not a legal opinion, it is not vetted, and it is not ready to
> send or sign. Have a qualified attorney review and revise it before it is used. The tool
> that generated this is not a lawyer.

# [Engagement Letter / Statement of Work]: [Client name]

**Between:** [CUSTOMIZE: operator's legal entity] ("Provider") and [CUSTOMIZE: client legal name] ("Client")
**Date:** YYYY-MM-DD
**Status:** DRAFT, pending attorney review

## 1. Scope of work
[What the Provider will deliver, bounded. What is included.]
**Out of scope:** [What this does not cover.]

## 2. Timeline
[Start, milestones, end or review date. [CUSTOMIZE] where not supplied.]

## 3. Fees
**[CUSTOMIZE: fee and model, e.g. fixed / hourly / retainer. The operator's figure, never invented.]**

## 4. Payment terms
[When payment is due, installments, late-payment handling. [CUSTOMIZE] where not supplied.]

## 5. Intellectual property
[Who owns the work product and any licensing. [CUSTOMIZE] where not supplied.]

## 6. Confidentiality
[How each side handles the other's sensitive information. [CUSTOMIZE] where not supplied.]

## 7. Termination
[How either side ends the engagement and what is owed on termination. [CUSTOMIZE] where not supplied.]

## Flags for attorney review
- [Every gap or off-standard term found in the Method step, listed plainly.]
```

Offer to save the draft to `business/clients/<client>/YYYY-MM-DD_agreement-draft.md`. After saving, remind the operator once more, in plain words, to get attorney review before the draft is sent or signed.

---

## Variant: access release & handover terms

Some handovers are not a bilateral engagement but a one-sided release: handing a client admin access to a site you built, sharing license information, or transferring files to a new provider. For these, fill `templates/terms-and-release.md` instead of the engagement letter. The same rules apply: the DRAFT disclaimer header sits at the top, no fee or term is invented, and the output ends with the attorney-review reminder. The jurisdiction-specific clauses (governing law, the liability cap, the data-protection statute) stay `[CUSTOMIZE]` for the attorney to set. Save to `business/clients/<client>/YYYY-MM-DD_access-release.md`. This is the most jurisdiction-sensitive document the skill touches; never present it as ready to sign.

---

## Quality bar

Before showing the draft, check:

- [ ] The disclaimer header is present at the very top, verbatim, and the status says DRAFT.
- [ ] No fee, date, party name, or other agreed term was invented; every unsupplied term is a `[CUSTOMIZE]` placeholder.
- [ ] Every missing or off-standard term from the checklist is surfaced as a visible flag, not silently dropped.
- [ ] Nothing in the phrasing implies the draft is final, vetted, or legally sufficient.
- [ ] The output ends with a plain reminder to get attorney review.
- [ ] Plain prose, no filler or hype words.
- [ ] Nothing is sent, filed or signed, and the output says it is for a lawyer's review.

## Notes

- This is a starting draft, deliberately conservative. When in doubt about a clause, flag it for the attorney rather than writing confident language the operator might rely on.
- A fee in a deal record or proposal is the operator's working number. Carry it into the draft as a term to confirm, never as settled legal language. Any example amounts or names in a draft shown as a sample must be plainly invented and belong to an invented business.

## Honest edge

This skill saves you the blank-page time of starting an agreement from scratch and points out the gaps a rushed draft usually has. What it cannot do is be your lawyer. It does not know your jurisdiction, your liability exposure, or the clauses your specific situation needs, and it should never be trusted to. A qualified attorney reviews and revises every draft before anything is signed. For the parts a draft cannot settle, that is the room to be in, not one more pass here.

## Inspired by

The structure follows the common shape of a professional-services engagement letter and statement of work (parties, scope, timeline, fees, payment, IP, confidentiality, termination), which is standard practice across consulting and freelance contracting. The skill claims no legal authority and substitutes for no attorney. For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root. Listing a source here does not imply its author endorses this project.

## Bundled resources

### Loaded as needed
- `business/crm/deals/<slug>.md`: the related deal, to pre-fill known terms (optional)
- `templates/agreement-draft.md`: the engagement-letter / SOW skeleton this skill fills in
- `templates/terms-and-release.md`: the access-release / handover-terms skeleton (the variant above)
```
