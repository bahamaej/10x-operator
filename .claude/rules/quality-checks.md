# Quality checks

Before running anything at scale, write down what a correct result looks like. Run a small batch, check the real output against that, then scale. The effort spent checking matches how much could go wrong.

- **Paid calls.** A paid call whose cost estimate is under the spending line in `business/profile.md` runs, and its cost is logged. Over the line, or when no line is set, it waits for the person.
- **First runs.** A new script or job's first run goes ahead when it only reads, or only writes files in this folder. A first run that writes to a shared system, sends anything, spends over the line or touches something live waits for the person. So does a test batch that fails its own definition of correct.
- **Records with identifiers.** Before a write that could overwrite a field identifying a record (an ID, a matched customer, a key), show a before-and-after report. A record whose own identifier would change stops for the person.
- **Scheduled jobs** are switched on only after the checklist in the full page.
- **A page the person will decide from** is written fresh and read once by a reader with no context before they see it.

Full page: `docs/principles/quality-checks.md`.
