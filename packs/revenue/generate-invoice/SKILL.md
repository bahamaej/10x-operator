---
name: generate-invoice
description: "Turns an agreed engagement into a clean, branded sales or VAT invoice: bills a deposit or an installment, fills your invoice template from your billing details and the figures you supply, computes VAT and the installment split, and renders a one-page PDF. Produces a draft for you to review. It never invents an amount and never sends, files or charges anything. Use for an invoice, billing a deposit, or paperwork after a proposal is accepted."
argument-hint: "[client name or a short description of what you are billing]"
license: MIT
metadata:
  pack: revenue
---

# Generate Invoice

Ask for it in plain words ("invoice the bakery for the deposit") or run it as `/generate-invoice` in Claude Code.

> **THIS SKILL PRODUCES A DRAFT FOR YOU TO REVIEW. IT NEVER SENDS, FILES OR CHARGES ANYTHING, AND IT NEVER INVENTS A NUMBER.** It assembles an invoice from your own billing details and the figures you give it, and shows you the math to confirm. The amounts must reconcile with the agreement they bill against. You check it and you send it; the skill does not.

Turns an engagement you have already agreed into a one-page, branded invoice (HTML plus a rendered PDF). Your seller details (entity, address, bank, brand colors) come from `business/brand/billing.md`, filled once. The per-invoice details (the client, what you are billing, and the amounts) you supply each time. The skill computes VAT and the installment split from the numbers you give, never from a guess.

This sits downstream of the proposal-builder and contract-drafter skills (same pack): once the deal is agreed and the terms are set, this bills it.

---

## How to invoke

Take the engagement from `$ARGUMENTS` (if your tool does not fill it in, use what the person asked for). It is either a client name or a short description of what is being billed.

- "Invoice mara-quist"
- "Invoice the deposit on the bakery website build"

If no client is named, ask who this invoice is for and whether a related deal exists at `business/crm/deals/<slug>.md` (open deals are listed in `business/crm/pipeline.md`). Read the deal and any proposal to pre-fill what is already written, but treat the figures the operator confirms as authoritative.

---

## Inputs

**Seller side (read, do not ask):** load `business/brand/billing.md` for the entity, address, phone, billing email, logo path, bank block, brand colors, and default VAT rate. If a needed seller field is still a `[CUSTOMIZE]` placeholder, ask the person for it in chat as a plain question ("What name and address should the invoice show as yours?", "Which bank account should clients pay into?"), all the missing ones in one message. Do not send them to edit the file themselves. Write what they give into `business/brand/billing.md` so the next invoice does not ask again, and tell them you did. If they do not have a detail to hand, leave a clearly-marked blank in the invoice and say which one it is. Never guess a seller detail.

**Per-invoice (the operator supplies):**

1. **Bill to:** client name, contact person, address, phone, email.
2. **For:** the package or work name, and an optional domain or reference line.
3. **Agreement:** the package tier and the agreement date this invoice bills against.
4. **Money (the operator's figures, never invented):**
   - the engagement subtotal (pre-VAT), or the amount of this installment,
   - the VAT rate (defaults from billing.md),
   - the installment schedule: one or more installments (a deposit and balance, or N weekly or monthly payments, plus any care-plan first month), and which installment THIS invoice bills.
5. **Invoice meta:** invoice number, invoice date, payable terms, an optional care note and footer note.

---

## Method

1. **Load the seller block** from `business/brand/billing.md`. Resolve every `{{SELLER_*}}`, `{{BANK_*}}`, `{{BRAND_*}}`, `{{CHEQUE_PAYEE}}`, and `{{BRAND_NAME}}` placeholder from it.
2. **Take the operator's figures and compute, do not invent.** Using the VAT rate and the schedule the operator gives:
   - VAT on any base = base × rate. Total = base + VAT.
   - Build the schedule as one row per installment (a deposit and balance, or N weekly or monthly payments, plus any care-plan first month). The installment bases must sum to the engagement subtotal.
   - The "Total Due Now" is the installment THIS invoice bills, its base plus its VAT.
   - Emit the rows for `{{SCHEDULE_ROWS}}`: a `now` row for the current installment, a plain row for each other, then a `total` row for the engagement total. **Show the operator the full computed schedule and have them confirm before rendering.** Any figure not derivable from what they supplied stays a marked blank, not a guess.
3. **Fill the template** `templates/invoice-template.html` with the resolved seller block and the confirmed per-invoice figures. Every per-invoice value not supplied stays a clearly-marked blank.
4. **Reconcile.** Before rendering, check the arithmetic: the installment bases sum to the engagement subtotal; each base plus its VAT equals its total; the schedule totals match the engagement total. Flag any mismatch; do not silently round it away.
5. **Check the client-facing figures.** If the writing pack is on, run the `content-authenticity` skill over the filled invoice text. If it is off, do a plain by-hand check: every figure on the invoice (each amount, rate, date and term) matches its source, either what the operator supplied or what was computed from it. Nothing on the invoice should be anything other than that.
6. **Embed the logo, then render.** Fill `{{SELLER_LOGO_PATH}}` with the logo path from `billing.md`. Then, if that logo file exists, run `python3 scripts/embed_logo.py <filled.html> <logo>` (from this skill's own folder) to inline it as a data URI, so the document is self-contained and the logo renders the same in a browser or a PDF, from any folder. If there is no logo, the letterhead falls back to the brand name. Then render to PDF (see Rendering). Save both the HTML and the PDF to the client's folder.

---

## Rendering

The invoice is a one-page HTML file. Two ways to get a PDF, in order of preference for a non-technical owner:

1. **Browser print (no install):** open the filled HTML in your browser, then Print and Save as PDF. In the print dialog, enable "Background graphics" and set Margins to None. This is the reliable default.
2. **Automated (optional):** `python3 scripts/render_invoice.py <filled.html> <out.pdf>` (from this skill's own folder). It uses Playwright if installed (best fidelity for this template), then WeasyPrint, and otherwise prints the browser-print instructions above.

If the script prints the browser-print instructions, stop there: no PDF tool is installed, and that is fine. Give the person those steps and the HTML file's location. Do not try another route to make the PDF or a picture of the invoice (no headless browser, no screenshot); each one asks them to approve a command they cannot judge. Check the invoice by reading the filled HTML.

---

## Structured output

Save the filled invoice to the client's folder:

- `business/clients/<client>/YYYY-MM-DD_invoice-<number>.html` (the filled template)
- `business/clients/<client>/YYYY-MM-DD_invoice-<number>.pdf` (the rendered PDF)

Then show the operator the computed breakdown (subtotal, VAT, total, deposit, balance) and remind them, plainly, to check it against the agreement before sending. The skill does not send it.

---

## Quality bar

Before showing the invoice, check:

- [ ] Every amount came from the operator or was computed from their figures; nothing was invented.
- [ ] The arithmetic reconciles: deposit base + balance base = subtotal; base + VAT = total; schedule = engagement total.
- [ ] Seller identity, bank details, and brand colors came from `business/brand/billing.md`, not from a guess or from the session's own identity.
- [ ] No `{{PLACEHOLDER}}` and no `[CUSTOMIZE]` remains visible in the rendered invoice; any genuinely unknown value is a clearly-marked blank the operator can see.
- [ ] No filler or hype words, and the punctuation rules in `business/brand/voice.md` are followed.
- [ ] The invoice was saved to the client's folder as a draft, and nothing was sent, filed or charged.

## Notes

- A figure in a deal record or proposal is the operator's working number. Use it to pre-fill, but have the operator confirm it before it goes on an invoice.
- Any example amounts shown in this skill or in a sample run must be plainly invented and belong to an invented business, never a real client. The skill holds no payment-provider account detail; the bank block comes only from `business/brand/billing.md`.
- The same template serves any business: seller identity and brand colors live in `billing.md`, so an invoice is on-brand the moment that file is filled.

## Bundled resources

- `templates/invoice-template.html`: the one-page invoice this skill fills.
- `business/brand/billing.md`: the seller block (entity, bank, brand colors, default VAT rate).
- `scripts/render_invoice.py`: optional HTML-to-PDF helper (Playwright or WeasyPrint, with a browser-print fallback).
- `scripts/embed_logo.py`: inlines the logo as a data URI so the document is self-contained (the logo renders from any folder).
