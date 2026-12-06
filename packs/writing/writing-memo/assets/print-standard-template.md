# Print standard: [client or partner name]

What may and may not print in a piece for this client or partner. Save it as `print-standard.md` in their folder, `business/clients/<client>/`. The brief-builder reads it before setting Use flags on the register (`writing-memo` Step 1), and the checker reads it in its privacy check (`content-authenticity`). Write each line as a plain rule with its reason and the date it was agreed.

## May we name them?

[Yes, in public / Yes, only in pieces for them / No. Where they agreed, and when.]

## Never prints

One line per thing that must never appear in a piece a reader outside the business sees, with the reason. For example:

- [Their supplier's name. Reason: they asked, 2026-03-02.]
- [How their service charge is split between the business and staff. Reason: private to the owner.]
- [Our own name, on work we deliver under theirs (white label).]

Each line that a search can catch also goes into `print-patterns.txt` beside this file, so `print_scan.py` catches it on every check. Pattern format, one rule per line:

```
reason :: regex [:: path-glob]
```

For example: `Supplier name :: \bFlourMill\b`

## Prints only with care

Things that may print in some pieces and not others (a rate in a proposal, never on a public page), with where each may appear.

- [What may print, and in which pieces]

## Who may see internal rows

Who counts as "our side" for this engagement, so a piece marked internal may carry `internal` rows: [you, your team, their named contact].

## Changes

When a ruling on what may print arrives, add it here and to `print-patterns.txt` the same day.

| Date | What changed | Who said so |
|---|---|---|
| | | |
