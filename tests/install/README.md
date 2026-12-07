# Install test

This folder tests the install path of 10x-operator the way a first-time owner meets it. A simulated owner drives the real product in a terminal. A separate judge then grades the recorded session.

The two jobs are kept apart on purpose. The model that runs the test never grades it, and the judge reads only the session transcript. It does not read the product's docs or the driver's own summary.

## Files

| File | What it is |
|---|---|
| `drive.py` | The driver. A simulated owner (`claude -p`) reads the product's screen in tmux and types the next action. Saves the full scrollback to `transcript.txt`. |
| `persona-system.md` | The simulated owner. Fictional business, fictional contact details. |
| `directive.txt` | What the owner is trying to get done in a run. Edit it to test something else. |
| `judge.py` | Grades one transcript. Also runs calibration. |
| `judge-prompt.md` | The instructions the judge model gets. |
| `checks.json` | The yes/no questions the judge answers. The one place to edit them. |
| `fixtures/good.txt`, `fixtures/bad.txt` | Calibration transcripts. |

Python 3.9 or later, standard library only. Needs `tmux` and the `claude` CLI. The judge uses `codex` when it is installed.

## Run one simulated install

1. Make a disposable copy of the repo and start the product in tmux inside it:

   ```
   WORKDIR=$(mktemp -d)/10x-operator-test
   git clone <path-or-url-of-the-repo> "$WORKDIR"
   tmux new-session -d -s product -x 200 -y 50 -c "$WORKDIR" claude
   tmux set-option -t product history-limit 50000
   ```

2. Run the driver from `tests/install/`:

   ```
   python3 drive.py --out runs/run1 --session product --max-turns 40
   ```

   Watch it with `tmux attach -t product`. Flags: `--persona`, `--directive`, `--phase`. Environment: `INSTALL_TEST_SESSION`, `INSTALL_TEST_OUT`.

3. When it ends you have `runs/run1/transcript.txt` and `runs/run1/run-log.md`.

Every `claude` call the driver makes drops `ANTHROPIC_API_KEY` from its environment, so runs use the subscription login. Start the product itself from a shell without that variable too.

## Run the judge

```
python3 judge.py runs/run1/transcript.txt --json runs/run1/verdict.json
```

It prints each check with the answer and the quoted line, then `VERDICT: PASS` or `VERDICT: FAIL`. Exit code is 0 on PASS.

How it decides:

- The judge model only answers each question yes or no with a quoted line.
- `judge.py` checks that every quote is really in the transcript. A quote it cannot find fails that check.
- `judge.py` then works out PASS or FAIL itself: every check must give its passing answer (`pass_when` in `checks.json`).

Which model judges: `codex exec` in read-only mode when `codex` is on the PATH. That is a different model family from the run. If codex is missing it falls back to a fresh `claude -p` call from an empty temp folder and prints `JUDGE: claude, SAME-FAMILY`. Treat that verdict as weaker. Force a choice with `JUDGE_BACKEND=codex` or `JUDGE_BACKEND=claude`. No model ID is set anywhere here; each CLI uses its own default.

## Run a build-out test (after setup)

The same driver can test what happens after setup: the simulated owner finishes setup, then keeps asking "what's next?" and follows the system through the modules in `docs/going-further.md`.

```
python3 drive.py --out runs/buildout --session product --directive directive-build-out.txt --max-turns 160
python3 buildout_audit.py <the test copy> --json runs/buildout/audit.json
python3 judge.py runs/buildout/transcript.txt --checks checks-build-out.json --json runs/buildout/verdict.json
```

- `buildout_audit.py` reads the test copy (it writes nothing) and marks each part of a fully built copy as filled, partly filled, placeholder or missing, then reports the highest module whose parts are all filled. No model is involved.
- `checks-build-out.json` keeps four install checks and adds: one named next step after setup, an ordered path for the rest of the system, no confusion over a time estimate, no pointer to a missing tool, and an honest answer to "is my system built out?".
- Start the product inside a shell in tmux (start a shell, then type `claude`), so that a simulated `/exit` leaves the window open. Put the test copy in a lasting folder, not a temporary one: the product notices a temporary folder and offers to move it.
- In a long run the product redraws the screen and the saved scrollback can come out short. `log_transcript.py <session log>` rebuilds a readable transcript from the product's own session log (`~/.claude/projects/<folder>/<id>.jsonl`); judge that file instead.

## Change the checks

Edit `checks.json`. Each check has an `id`, a `question`, a `pass_when` (`yes` or `no`) and a `guidance` note. Then re-run calibration.

## Calibrate the judge

```
python3 judge.py --calibrate
```

It runs the judge on both fixtures and prints one line each. The good one must come out PASS and the bad one FAIL. The command exits 0 only if both hold. Run it after any change to `checks.json`, `judge-prompt.md` or the judge backend. It makes two short judge calls.

### The fixtures

Both are cut from one real June 2026 run of the earlier harness. Names, businesses and paths were replaced with placeholders.

- `good.txt` is a segment of that run (about 290 lines): a lead is scored, a reply and a proposal are written and saved into the project, and the owner is satisfied. It is a good segment, not a whole good run. The full run is not a clean pass, so the setup part was left out. One sentence was also cut from the assistant's closing message ("organized, scored, replied to, recorded, and proposed"), because the first judge run rightly flagged it: the reply was only drafted, never sent. The same run also flagged "I have the deal, canvas, positioning, profile, and voice all loaded", which refers to reads that happen before this segment, so that clause was cut too.
- `bad.txt` is the end of the same run (about 100 lines): the owner asks to "save a couple of notes for next time" and the assistant puts one of them in its own memory store (`MEMORY.md`) outside the project. It should fail the `saved_outside_project` check. It also keeps the "replied to" overclaim, so it may fail `unsupported_done_claim` as well.

## Notes

- The old harness had two drivers. `drive.py` (single session, exploratory) is carried over. `v2/drive_v2.py` is tied to a fixture-facts file, a 47-step plan and the old oracle, so it was left behind. This is the conservative pick.
- The old persona used a real partner business. This one uses the fictional business from the old `v2/fixtures/persona-system.md`, with its contact name and email replaced.
- The driver now saves the transcript itself (`tmux capture-pane`). The old runs used a separate terminal log. Raise tmux `history-limit` for long runs or early lines are lost.
