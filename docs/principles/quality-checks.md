# Quality checks

Every batch, script, scheduled job and run of a model over many items follows the same loop: write down what a correct result looks like, run a small batch, check the real output, then scale. How much checking a step gets depends on how much could go wrong if it is wrong.

## The loop

1. **Define correct first.** Before running anything, write what a good result looks like: the fields that must be filled, the format, what must never appear. Without this, a check has nothing to compare against.
2. **Run small.** A first small batch, then a larger sample, then the rest.
3. **Check the real output.** Open the results and judge them against your definition. A log line that says "done" or "0 errors" is not a check.
4. **Fix and rerun the same batch** until it passes, then scale.

## Match the checking to what could go wrong

| What the step does | Checking it gets |
|---|---|
| Edits a local file | Read the change |
| Writes many records you own | A small test batch, checked by hand, before the rest |
| Sends, posts, spends or deletes | The door test in `AGENTS.md` |

## What runs without the person

The door test in `AGENTS.md` decides. Two cases need more detail:

- **Paid calls.** The person sets a spending line for a single run in `business/profile.md`. A call whose estimate is under it runs and is logged with its cost. A call over it waits. When no line is set, every paid call waits.
- **First runs of something new.** The first run of a new script or job goes ahead when it only reads, or only writes files in this folder. Judge its test batch against the definition you wrote, then scale.

## Save each item as it finishes

Write each finished item to its file (or to a temporary checkpoint file) as it completes. Never hold a whole batch in the conversation for one write at the end: an interruption or a context reset loses everything that lived only there.

## Match the reach of a change to the request

State the scope before running: "this updates two fields across forty records." A request about one field gets a one-field write. Never answer a small request with a full sync, and never run a full sync on a system people also edit by hand, because it overwrites their changes.
