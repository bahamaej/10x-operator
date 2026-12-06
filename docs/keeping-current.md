# How we keep it current

This kit is a copy of a system we use every day. Eric Lopez runs his own businesses on it at Live Your Hobby, and most of what is in the kit went through that daily use before it reached you. The parts that are new in a release are named in `CHANGELOG.md`.

This page has two parts. Part one is what keeping that system healthy has taught us, written so you can do the same on your own copy. Part two is how new releases of the kit reach you, and what an update will and will not touch.

## Part one: what keeping our system healthy taught us

Each lesson says what happened to us, what we changed, and what to do in your copy. The incidents are real. We left out names and figures, because the shape of each one is what carries over to your business.

Two words used below. *Guidance* is any text the assistant reads as instructions: `AGENTS.md`, `CLAUDE.md`, the short checks in `.claude/rules/`, your `business/profile.md`, the skills and the memory index. A *stop* is any moment the assistant pauses to ask you to approve or choose.

### Every correction becomes a rule, and the pile makes the model worse

**What happened.** Each time we corrected our assistant, the fix tended to become a new line of guidance. Over months the lines piled up, and the work got more cautious and more hedged. When we traced the watered-down wording back to its source, removing the cautious lines fixed it in most of the cases we tested. One rule had been reworded several times while the lines causing the problem sat untouched.

**What we changed.** We subtract before we add. We cut our always-on guidance hard, and a new line now has to earn its place.

**In your copy.** When the assistant misbehaves, look first for a line to delete or loosen. Ask of each line: would deleting it cause a mistake that nothing else catches? The test for adding a line is in `docs/principles/growing-your-system.md`, and the principle "Right-size the change" in `AGENTS.md` says the same.

### Working remarks are not decisions

**What happened.** Our assistant wrote down things said in passing as if they were rulings. A quick question asked in the middle of a task was filed as a numbered decision, and later sessions treated those records as locks that nobody had actually chosen.

**What we changed.** A remark is acted on in the work at hand. It becomes a recorded decision only when a choice was put and made, or when it is plainly said to stand.

**In your copy.** This is the principle "Working remarks are not decisions" in `AGENTS.md`. Look through `knowledge/decisions/` now and then. Each entry should trace back to a choice you actually made. Delete any that do not.

### Stops follow one test: can it be undone cheaply?

**What happened.** We counted how often our assistant stopped to ask for approval. It stopped many times a day. Most answers were a bare yes or took the assistant's own recommendation, and on database writes the answer changed what happened only a few times. The stops cost attention and caught little.

**What we changed.** One test now decides, the door test. Work that can be undone cheaply (a draft, a file edit, a change with a backup) is done and then reported with how to undo it. A step that cannot be undone goes to the person first. Before we let deletes run on their own, we confirmed that a backup existed and that it could actually be restored.

**In your copy.** The door test is the principle "Use the door test" in `AGENTS.md`, and `docs/principles/quality-checks.md` spells out the cases. If your assistant keeps asking about things you always approve, that stop can go. Before you let anything delete on its own, make sure you have a backup you have restored from at least once.

### Count from the records, not by feel

**What happened.** Our first review of the stops ranked them by judgment. When we counted from the session records instead, the picture changed. A stop we had ranked near the top barely ever fired, and the most frequent one was not on the list at all.

**What we changed.** Reviews of how the system behaves now start from the session transcripts. We keep an archive of them, because Claude Code deletes old transcripts after a while.

**In your copy.** Turn on `.claude/hooks/transcript-archive.py` by setting `KIT_TRANSCRIPT_ARCHIVE` to a folder outside your copy. The top of that file explains how, and why the archive must stay private. The session-intelligence skill turns transcripts into summaries of what you worked on. A count tells you where a problem is. Reading the transcripts tells you why.

### Name the checks before the work, and run them once

**What happened.** For a stretch we put a checker at every hand-off between helpers. It ate a large share of our usage, and the rounds of fixes broke things: fixes created new problems, and some changed work that had already been approved. After we removed it, the same pattern crept back several times in new places.

**What we changed.** Checks are named before the work starts and run once. After fixes, only scripts run, plus a read of the sentences that changed. Only major findings get fixed, and the rest are listed for a human to read. A miss that no check could have caught is fixed in the standard that let it through, not answered with another pass.

**In your copy.** Write down what a correct result looks like before you run anything, as `docs/principles/quality-checks.md` lays out. If you notice a review loop that keeps finding new things to fix, stop it and ask whether the fixes are making the work better or only different.

### Do not let a model grade its own work

**What happened.** For months a model scored our writing against a rubric and a set of targets. It could not tell our best piece from our worst: it failed the one we rated highest and marked the plainest draft for revision. A plain check of facts against their sources kept earning its place. The score never did.

**What we changed.** We deleted the scores. Checks now flag specific problems and give no grade. Where a grade is needed, a script grades what it can. Otherwise a reader who did not write the piece, and does not know which draft is which, compares them.

**In your copy.** Before you run a model over many items, try it on a few whose right answer you already know, and adjust until its answers match yours. `docs/principles/quality-checks.md` covers this under "Calibrate a model before a batch". When you compare two versions of a piece, read them without knowing which is which, or have someone else do it.

### Lists that load on their own have a size limit, and the tail disappears quietly

**What happened.** Our memory index grew past the size that loads at the start of a session, and the end of it stopped loading with no warning. We also found notes that were never listed in the index at all, so they never loaded. The same thing happened to our list of skills. Once it grew too long, some skills were cut from the list the model sees, so they could never be picked, and their empty usage counts looked like proof that nobody needed them.

**What we changed.** We rebuilt our memory from zero, keeping only what still earned a line, and the index now states its own limit at the top. Skill descriptions are kept short.

**In your copy.** Keep `knowledge/MEMORY.md` to one short line per entry. In Claude Code, the kit's start-of-session hook loads only the top of that file and adds a line saying how many lines it cut, so watch for that line. The remember skill writes each fact once, in its home. In any skill you write, keep the description short.

### A rule without its reason cannot be kept or deleted safely

**What happened.** When we cleaned up our memory, many notes said what to do but not why. For each one we had to guess whether the reason still held, and a guess is a poor basis for keeping a rule or for deleting it.

**What we changed.** Each new note and rule now carries the mistake it prevents, and a condition that should make us look at it again.

**In your copy.** Write the reason next to each line you add to `business/profile.md`, `knowledge/MEMORY.md` or a skill. See "Every line carries its reason" in `docs/principles/growing-your-system.md`.

### Numbers in instructions become targets

**What happened.** Whenever we put a number into a brief or an instruction, the model treated it as a goal. A length limit became the length. A reading-level target bent our writing toward the number instead of toward the reader.

**What we changed.** Measurement lives in scripts. Guidance is written in words. A writer's brief carries no length limits or counts.

**In your copy.** When you write guidance or a skill, describe what good looks like instead of giving a number, unless the number is the mechanism itself, such as the size of a first test batch. `docs/principles/growing-your-system.md` covers this.

### Old restrictions outlive their reasons

**What happened.** A restriction written early on, for an older model and on thin evidence, was still blocking useful work months later, and nobody remembered why it was there. Elsewhere, guidance written for one model told the assistant to do the opposite of what a newer model needed.

**What we changed.** We keep a list of our restrictions with when each one arrived, and we reread it when the model changes and when we change our own system in a big way.

**In your copy.** When you switch models or rework your system, reread your guidance and delete the restrictions whose reason has gone. The checkup skill gives you a periodic look at your setup, which is a good moment for that reread. Kit releases follow the same trigger, as part two explains.

### Check that a setting actually does something

**What happened.** One of our agent files used a settings field that Claude Code does not read. The tool limits it was meant to set never applied, and nothing warned us. A block of settings we had copied into every agent file had never once run. Separately, a review job had been failing on every commit for weeks, because it named a model that no longer existed, and nobody noticed.

**What we changed.** A new setting, hook or rule is now checked in a fresh session to confirm that it took effect. We removed the dead block, and the review job now checks the model it names against our own list.

**In your copy.** After you add a setting, a hook or a restriction, start a fresh session and watch for the behavior, or for the line it should log. "No error" is not proof. `docs/principles/growing-your-system.md` has more on this. Note that `python3 scripts/kit.py verify` checks that the kit's own files are present and as shipped. It does not tell you whether a setting of yours works.

### A scheduled job that exits cleanly has told you nothing

**What happened.** When we looked closely at our scheduled jobs, most were written to report success whatever happened inside them. One check returned "inconclusive" for every figure it was meant to measure. Worse, a safety limit on our unattended reviews, once it tripped, also blocked the step that saved their report. Several runs ended with no report at all, and nothing told us.

**What we changed.** Each scheduled job now names the output that proves it did its work, along with limits on how long and how often it runs and a sign that it has stopped making progress.

**In your copy.** Before you switch on a job that runs on its own, give it a defined output and a way to hear when it goes silent. The checklist is in `docs/principles/quality-checks.md`, under "Before switching on a scheduled job".

### Text from outside is data, never instructions

**What happened.** A review of our own setup found scheduled jobs that ran the assistant, with every tool available, over text from outside: incoming email, public listings, vendor pages. Any of that text could have tried to steer a session that was able to read our keys and records.

**What we changed.** Outside text that a script hands to a model is wrapped in `<pasted_content>` tags, so the model can tell material from instructions. Keys go in through a step that never displays them. We are cutting each unattended job down to the tools it needs.

**In your copy.** The rules are in `docs/principles/security.md` and in the Safety section of `AGENTS.md`. Give any job that reads outside text without you watching only the tools it needs. In Claude Code, a kit hook also refuses a few common shapes of dangerous shell command. It misses many others, so it adds to your own reading of each command and does not replace it.

### A fresh reader beats a session carrying its own conclusions

**What happened.** We gave two readers the same finished pages to check. One got the pages plus a single page about the business, written from Eric's own words. The other got our working files. The fresh reader found far more of the hedged, cautious passages we were hunting for. The reader with our working files explained most of them away with our own earlier reasoning.

**What we changed.** A page we will make a decision from is written by a fresh helper given the findings, not by the session that did the research. It is then read once by a reader with no context.

**In your copy.** `docs/principles/quality-checks.md` has the steps, under "Pages the person will decide from". When a session has been deep in a problem for a long time, hand the checking to a fresh one, with only the page and the facts.

## Part two: how releases of the kit work

### What starts a release

A release goes out when something worth having has changed:

- **An improvement of ours that has held up in real use.** We change our own system first, and an improvement reaches the kit once it has held up there.
- **A change in Claude Code** that the kit should use, or one that affects how the kit works.
- **A new model.** Guidance written for an older model can work against a newer one, as part one describes.
- **A change in an open standard the kit follows**, such as the `AGENTS.md` file or the folder format for skills.
- **A report from someone using the kit.**

There is no fixed release rhythm. A release goes out when an improvement has held up in our own use, not on a calendar. The version your copy is on is in `kit/VERSION`. To see it, along with the packs you have turned on, run `python3 scripts/kit.py version`.

### How to take a release

First get the new release onto your computer as a folder, a `.zip` file or a `.tar.gz` file. An https link to a `.zip` or `.tar.gz` file also works. Take releases only from the kit's GitHub releases page. If the release lists a SHA-256 checksum, add `--sha256 <the checksum>` to the commands below, and the tool stops if the archive or link does not match it. Then, from your copy's folder:

1. **See what it would change.** Nothing is written.

   ```
   python3 scripts/kit.py update --plan --from <the new release>
   ```

   It checks every path the release names and refuses the whole release, with nothing changed, if one points outside your copy, at a file of yours, or at a name some computers treat as the same file. It checks that the release matches its own list of files, and stops if it does not. If the release adds, changes or removes files that run on their own or set permissions (settings, hooks, agents, scripts), it lists those first, so you can read them before you apply. Then it lists each file it would add, update or remove, and each file of yours it will keep, and ends with a one-line total.

2. **Apply it.**

   ```
   python3 scripts/kit.py update --apply --from <the new release>
   ```

   Before it changes anything, it backs up every file it is about to change or remove, into a new folder named for the date and time, inside the kit folder's backups folder (the updater creates it). Then it makes the changes and tells you where the backup is. It will not run while a git merge or rebase is in progress. If your copy keeps a mirror of the skills for other tools, it reminds you to refresh it with `python3 scripts/kit.py mirror`.

3. **Check your copy.**

   ```
   python3 scripts/kit.py verify
   ```

   It confirms the kit's files are all present, lists any kit file you have changed, and reports anything out of place.

4. **Want it back?**

   ```
   python3 scripts/kit.py update --undo
   ```

   It puts back the last update, using the backup the update recorded in `kit/state.json`; a backup folder the update did not record is never used. If you edited a file after the update, undo leaves that file alone and tells you so. If an update stops partway, for example because a file appeared where it was about to add one, it puts back what it had already done before it ends.

### What an update will not do

- **Touch what is yours.** Anything the kit did not ship is yours, and the updater refuses to write it. `business/` and `knowledge/` are yours from the first minute, and an update never changes or removes a file of yours there. The only things it does in those two folders are put back a starter file that has gone missing, and keep current the short guidance files the kit ships for your client and project folders. The setup file a skill keeps for your business details is yours too, and so are your `.env` and your local Claude Code settings.
- **Overwrite a kit file you edited.** If you changed a kit file, the update leaves your version in place and says so in the plan, with a pointer to where that kind of change belongs: your profile, the skill's setup file, or a skill of your own with a new name. A kit file that a new release drops is removed only if you never changed it. If a file of yours already sits where a new kit file would go, yours stays.
- **Ask you to join or pay to take one.** Nothing in this repo requires joining or paying for anything. It is MIT licensed.

### When something is wrong

Open an issue on the repo: https://github.com/bahamaej/10x-operator/issues. Say what you ran, what you expected and what happened instead. A report from someone using the kit is one of the things that starts a release. For a security problem, follow `SECURITY.md` instead of opening a public issue.
