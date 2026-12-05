# Quality checks

Every batch, script, scheduled job and run of a model over many items follows the same loop: write down what a correct result looks like, run a small batch, check the real output, then scale. How much checking a step gets depends on how much could go wrong if it is wrong.

## The loop

1. **Define correct first.** Before running anything, write what a good result looks like: the fields that must be filled, the format, what must never appear. Without this, a check has nothing to compare against.
2. **Run small.** A first batch of about five items, then a larger sample, then the rest.
3. **Check the real output.** Open the results and judge them against your definition. A log line that says "done" or "0 errors" is not a check.
4. **Fix and rerun the same batch** until it passes, then scale.

Where a tool offers a dry run or a validate-only mode, use it first.

## Match the checking to what could go wrong

| What the step does | Checking it gets |
|---|---|
| Edits a local file | Read the change |
| Writes many records you own | A small test batch, checked by hand, before the rest |
| Sends, posts, spends or touches something live | The door test: it goes to the person first unless it can be undone cheaply |

## What runs without the person

The door test in `AGENTS.md` decides. Work that can be undone cheaply runs, and is reported with how to undo it. Money leaving, a message reaching a person, a public post, a delete with no backup and a promise made for the person all wait for them.

Two cases need more detail:

- **Paid calls.** The person sets a spending line for a single run in `business/profile.md`. A call whose estimate is under it runs and is logged with its cost. A call over it waits. When no line is set, every paid call waits.
- **First runs of something new.** The first run of a new script or job goes ahead when it only reads, or only writes files in this folder. Judge its test batch against the definition you wrote, then scale. A first run that writes to a shared system other people use, sends anything, spends over the line or touches something live waits for the person. So does a test batch that fails its own definition.

## Save each item as it finishes

Write each finished item to its file (or to a temporary checkpoint file) as it completes. Never hold a whole batch in the conversation for one write at the end: an interruption or a context reset loses everything that lived only there.

## Match the reach of a change to the request

State the scope before running: "this updates two fields across forty records." A request about one field gets a one-field write. Never answer a small request with a full sync, and never run a full sync on a system people also edit by hand, because it overwrites their changes.

## Before overwriting an identifier

Some fields identify a record: an ID, a key, the customer a row was matched to. Before a batch write that could overwrite one, make a before-and-after report:

1. For every row, compare the value it has now with the value about to be written, and say where the current value came from. A source that is still empty passes every row and proves nothing.
2. If a row's own identifier would change, stop. Send that row to the person; never write it automatically.
3. If an unusually large share of other values would flip, stop and find out why before writing.
4. An empty field being filled is not a flip. Count those separately so they do not hide the real changes.
5. Rows left out are never dropped silently. List each one, with the reason, in a review file.

A first fill of empty fields has nothing to flip and needs none of this. A clean small test batch does not prove an identifier write is safe.

## Calibrate a model before a batch

Before running a model over many items, run the prompt on a few items whose right answer you already know. Read the outputs yourself and adjust the prompt until they match. Do not let the model grade its own output: a score that cannot tell good from bad is worse than none.

## Before switching on a scheduled job

A job that runs on its own needs all of these first:

- The whole job tested end to end, not just its parts.
- Every path run, including the error path and the empty-result path.
- Odd input tried: nothing found, malformed data, a service that times out.
- Writes checked: the right place, the right shape, no duplicates.
- Messages it sends checked for how they read.
- A defined output, and a way to hear when the job goes silent. A job that finishes without error has told you nothing about whether it did its work.
- A known way to switch it off.

## Before calling a batch done

Count the items processed against the items expected. Name what was done, not just "updated N records". List anything skipped, with the reason.

## Pages the person will decide from

When a piece of research or analysis ends in a page the person will make a decision from, write that page fresh. Start a new helper on the strongest model, give it the findings rather than the working notes and their shorthand, and tell it who reads the page and that every term is explained before it is used. Do not have the session that did the research write it: that session is the most saturated with its own conclusions.

Then have the page read once by a reader with no context: a fresh helper given only the page. If that reader cannot make the decision from the page alone, fix the gaps in the page once. There is no second read.

A routine approval page (a draft, an outline, a short memo) does not need this. Write it in the session and check that every question on it carries an answer and a recommendation.
