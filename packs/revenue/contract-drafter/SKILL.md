---
name: contract-drafter
description: "Turns agreed terms into a draft engagement letter or simple statement of work, drafts the terms for handing a client access, licenses or files, and flags what is missing. Use for a draft contract, an engagement letter, a statement of work, a client agreement, or handover terms."
argument-hint: "[client name or a short description of the engagement]"
license: MIT
metadata:
  pack: revenue
---

# Contract Drafter

Ask for it in plain words ("draft the agreement for...") or run it as `/contract-drafter` in Claude Code.

Turns terms you have already agreed with a client into a draft engagement letter or simple statement of work, and flags what looks off-standard or missing. You supply the terms; the skill assembles them into a draft and tells you where the gaps are.

This sits downstream of the proposal-builder skill (same pack) and the negotiate-it skill (thinking pack, which must be on): once the deal is agreed, this gets the paperwork started.

---

## How to invoke

Take the engagement from `$ARGUMENTS` (if your tool does not fill it in, use what the person asked for). It is either a client name or a short description of the work.

- "Draft the agreement for mara-quist"
- "Draft the contract for the booking system build for the bakery"

If no engagement is named, ask which client this is for and whether a related deal or proposal exists. Then gather the agreed terms (below) before drafting.

---

## Inputs (the operator supplies the terms)

Collect these from the operator. Optionally read the related deal at `business/crm/deals/<slug>.md` or a proposal in the client's folder under `business/clients/` to pre-fill what is already written down, but treat the operator's stated terms as authoritative.

1. **Parties:** legal names of both sides (the operator's business entity and the client).
2. **Scope:** what is being delivered, bounded. The clearer the scope, the fewer disputes later.
3. **Timeline:** start, milestones, and end or review date.
4. **Fee structure:** how much and on what model (fixed, hourly, retainer). This is the operator's number.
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

---

## Structured output

```markdown
# [Engagement Letter / Statement of Work]: [Client name]

**Between:** [CUSTOMIZE: operator's legal entity] ("Provider") and [CUSTOMIZE: client legal name] ("Client")
**Date:** YYYY-MM-DD

## 1. Scope of work
[What the Provider will deliver, bounded. What is included.]
**Out of scope:** [What this does not cover.]

## 2. Timeline
[Start, milestones, end or review date. [CUSTOMIZE] where not supplied.]

## 3. Fees
**[CUSTOMIZE: fee and model, e.g. fixed / hourly / retainer. The operator's figure.]**

## 4. Payment terms
[When payment is due, installments, late-payment handling. [CUSTOMIZE] where not supplied.]

## 5. Intellectual property
[Who owns the work product and any licensing. [CUSTOMIZE] where not supplied.]

## 6. Confidentiality
[How each side handles the other's sensitive information. [CUSTOMIZE] where not supplied.]

## 7. Termination
[How either side ends the engagement and what is owed on termination. [CUSTOMIZE] where not supplied.]

## Open items
- [Every gap or off-standard term found in the Method step, listed plainly.]
```

Save the draft to `business/clients/<client>/YYYY-MM-DD_agreement-draft.md` and say where it went. Sending and signing are the operator's.

---

## Variant: access release & handover terms

Some handovers are not a bilateral engagement but a one-sided release: handing a client admin access to a site you built, sharing license information, or transferring files to a new provider. For these, fill `templates/terms-and-release.md` instead of the engagement letter. The same rules apply: no fee or term is invented. The jurisdiction-specific clauses (governing law, the liability cap, the data-protection statute) stay `[CUSTOMIZE]` unless the operator supplied them. Save to `business/clients/<client>/YYYY-MM-DD_access-release.md`.

---

## Quality bar

Before showing the draft, check:

- [ ] Every missing or off-standard term from the checklist is surfaced as a visible flag, not silently dropped.
- [ ] Plain prose, no filler or hype words.

## Inspired by

The structure follows the common shape of a professional-services engagement letter and statement of work (parties, scope, timeline, fees, payment, IP, confidentiality, termination), which is standard practice across consulting and freelance contracting. For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root.

## Bundled resources

### Loaded as needed
- `business/crm/deals/<slug>.md`: the related deal, to pre-fill known terms (optional)
- `templates/agreement-draft.md`: the engagement-letter / SOW skeleton this skill fills in
- `templates/terms-and-release.md`: the access-release / handover-terms skeleton (the variant above)
```
