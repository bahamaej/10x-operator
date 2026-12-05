# Change log format

`changes.md` sits beside `sources.md` and records every change to a register row. It keeps the register current and clean while preserving the history for audits, reviews, improvements and evals. The checker reads it to catch an old figure that has come back into a draft. The writer works from the register's writer copy alone, and the spawn recipe for a writer names the register and the memo only.

## When to add an entry

Add one entry each time a register row changes:

- A fact is corrected: rewrite the row in place under its ID, and log the old statement.
- A view or decision changes: rewrite the row, and log the old wording.
- A claim is refuted or a figure retired: remove the row from the register, and log its last statement with the reason.
- A row's Use or Status changes in a way that alters what the piece may say: log the old statement with the old flag in the Why column.

## Format

One table, newest entries at the bottom.

| Column | Holds |
|---|---|
| ID | The register row's ID, unchanged |
| Old statement | The row's statement before the change, word for word |
| Date | The date of the change |
| Who | The person or role that made it |
| Why | The reason, in one plain sentence |

## Example

```
# Change log: <piece or engagement>

| ID | Old statement | Date | Who | Why |
|---|---|---|---|---|
| N-012 | 398 of the 1,050 shops we scanned have no working booking link. | 1 Oct 2026 | Analyst | Re-ran the query after removing duplicate listings. |
| D-004 | We lead with the survey results. | 5 Oct 2026 | Operator | The survey base is too small to lead with. |
```
