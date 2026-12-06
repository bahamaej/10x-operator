---
name: writing-memo
description: Builds the brief for any piece another person reads (report, proposal, briefing, case study, page copy, post, pitch answer, email, deck), then runs it through a fresh writer, one set of checks and one fix list. Use for "write a brief for", "draft the report", "write the page copy", "turn this into a post", or any skill that reaches its writing step. The steps: curate the sources register, write the two-tier memo, check the memo, start a fresh writer with its four inputs, run the one set of checks, sort the findings, write the fix list, confirm the fixes, fold the operator's notes.
license: MIT
metadata:
  pack: writing
---

# Writing memo: the brief-builder's method

One method for every piece another person reads. The facts live in a sources register beside the piece. The brief-builder writes a short memo that says who the reader is, what this piece's angle is and which few points must land. A fresh writer drafts from the writer page, the voice file, the memo and the register. One planned set of checks runs once; the writer fixes once; scripts and the brief-builder confirm the fixes landed, with no reviewer on a fix; the operator approves.

Everything true only of this business (who the operator is, where the voice files live, which files hold shared facts, how pieces are rendered, which routes call this skill, which models run each role) is in `references/our-setup.md`. Read it once before the first step. Where this page says "our-setup", it means that file.

The writer works in a clean room: clean room means no rules, no history, no neighbours; it never means fewer facts. The register and the sources its rows point to are the writer's to open, other than decision and ruling documents.

## The six steps

| Step | Who | Produces | Gate |
|---|---|---|---|
| 1. Register | Gather steps write rows; the brief-builder curates | `sources.md` beside the piece, with its change log | Rows carry an ID, a source and a Use flag |
| 2. Memo | Brief-builder | `memo.md` from `assets/memo-template.md` (site and page variants below) | The operator approves the memo on flagships: sites, reports, case studies |
| 3. Memo check | `content-authenticity` (`.claude/skills/content-authenticity/SKILL.md`), memo mode, once; the brief-builder itself on a short piece | Flag table on the memo | Factual slips fixed in the memo before any writer is started; no re-check |
| 4. Writer | A fresh writer, from `writing-standards` | `outline.md` first, then `draft.md` with row markers and `draft-notes.md` | The operator sees the outline on flagships: site pages, reports, case studies |
| 5. Checks | Scripts, then the one set of checks for the type, run once | `draft.qc.md` (and a cold-read note where the type has one); the brief-builder sorts them into one fix list | Fixes confirmed by scripts and the brief-builder's read, never by a reviewer |
| 6. Operator | The operator | The verdict | Every send, publish or submit is theirs |

**The voice file is a standing input, not a step.** One short file per voice, read by the writer beside the memo. our-setup § Voice files says which file serves which brand, platform or partner.

**Files beside the piece**, each with one job: `sources.md`, its change log, `memo.md`, `outline.md`, `draft.md`, `draft-notes.md`, `draft.qc.md`, `cold-read.md`, `fix-list-N.md`, and `packet.md`, the record of exactly what each writer and checker received (file list, model, task text) and of each correction made to the memo. The draft file holds the piece alone, with its row markers; notes, options and checks live in the sibling files. An engagement keeps one register across its deliverables and one folder per piece. our-setup § Where pieces live names the folders.

## Step 1: Register curation

The register is the single list of what is true today for the piece. Its full shape, columns and vocabularies are in `references/register-format.md`; the change log format is in `references/changes-format.md`.

- **Place.** `sources.md` in the piece's or engagement's own folder, so client names stay out of shared skill folders, with `changes.md` beside it. When no register exists, building one is the first move.
- **Who writes rows.** The gather steps named in our-setup § Who writes rows write rows at the moment they gather. The brief-builder adds the rest: a price, date or deliverable someone agreed becomes a `C-` row pointing at the message or document that agreed it; a data pull becomes `N-` rows with the query saved beside the register; one relevant view from the operator's own record of views (our-setup names where it lives) becomes one `V-` row with the file and heading as its source; a record of past work gets a pointer row plus an `N-` row for any figure the piece quotes.
- **Shared facts are pointed to.** The files our-setup § Shared facts names (the bio, proof of past work, prices) stay canonical; the register holds a pointer row and a row for each figure the piece uses. A price or package row is written from the offer sheet or price grid itself, opened for this register; a status line or planning note that restates a price points the way to the sheet and is never the row's source.
- **A row is read from the whole source.** A row drawn from an article, report or study is written from its full text, never from a headline, a summary or a search snippet. When the full text cannot be read, the row says so in its Note and its status stays `reported`.
- **A row is a fact.** It would be true whoever wrote the piece: a number, a quote, a price, a date, what someone said or agreed. What the operator decides about a piece changes the memo or the piece itself, and their words stay in the session record, where a search finds them. A commercial fact they set (a price, a date, a name that may print) is a `C-` row whose Source is their message and whose Verbatim quotes it. What else they say while working is a working note: act on it in the piece at hand.
- **Current rows only.** A correction rewrites the row in place under its ID and logs the old statement, date, who and why in `changes.md`. A refuted claim or retired figure leaves the register and lives in `changes.md`. What was not measured, why a choice was made and the limits of the data are plain `M-` rows of kind `method`. Each row carries current context only (its base and scope). The Note column is for the brief-builder and the checker and is not copied to the writer; earlier wording, corrections, retired figures, who changed what, and pointers to `changes.md` stay in `changes.md`.
- **Use flags.** Where the piece's folder carries a client's or partner's standard for what may print (our-setup § Print standards says where it sits), read it before setting flags. The brief-builder sets `ok`, `internal`, `sensitive` or `hold` on every row and settles each `hold` before the memo is written. The writer copy is made by `python3 .claude/skills/writing-memo/scripts/writer_copy.py sources.md`, which keeps `ok` and `internal` rows (method rows among them), leaves out decision rows (`D-`), and writes `sources.writer.md`. Read the notes it lists once and move any fact into its row. Run it once per separate inventory file too.
- **The change log stays with the brief-builder and the checker.** The checker reads `changes.md` to catch a retired figure that has come back; the memo is written from the register alone.

## Step 2: The two-tier memo

Template: `assets/memo-template.md`. The memo carries this piece's perspective; the register carries the depth. Memo rules are about facts and the reader; the writer's craft comes from the writer page and the voice file.

| Tier | Holds | How the writer uses it |
|---|---|---|
| **Must land** | The reader and how they read, described as a person ("a busy owner reading on a phone between jobs"), with the words and sentence sizes that fit them left to the writer. The job. This piece's angle and perspective: which standing views it leans on and from where. What the key findings mean, in plain prose. Three to five points the reader leaves with, each with its row ID and what it means for this reader. What the reader does first. The medium facts, which other skills call the format facts (the platform's character cap, the fields the form owns, whether formatting renders, a delivery date) stated as facts. | Each point reaches the reader where the story needs it |
| **Available** | The rest of the register, as the writer copy, with the rows most likely to serve each part of the piece named by ID. Method rows (`M-`) sit here and only here; they serve the section that explains how the work was done. | The writer pulls rows as the story develops and opens a source by path when a row is not enough |

The memo names rows by ID and says what each means for this reader; it leaves the row's statement in the register, so each fact has one version and the writer reads it there. A point with no row behind it stays out of the memo. The outline belongs to the writer: the memo gives the writer what it needs to build one and leaves the section order, the argument and the hook to the writer.

## Formats

The six steps, the row format, the writer page, the fix list and the rule on the operator's notes are the same for every type; the checks scale with the type (Step 3 and Step 5). The table shows what changes. The default output for a document another person reads, and the route each type is rendered or built through, are in our-setup § Output and rendering.

| Type | What the memo holds beyond the common tiers | Who approves what | Output |
|---|---|---|---|
| **Website site and page** | Site memo (`assets/site-memo-template.md`): who the business serves, what it offers, the approved position, proof available, the site's next action, the approved page pattern, buyer search phrases. Page memo (`assets/page-memo-template.md`): page type first; the visitor and how they arrive; the claim and its proof; concepts the visitor needs; what separates this page from its neighbours; next step; reader lines from recent contacts; the current page on a redesign | Memo and outline (flagship; the outline gives sections and two or three hero openings); the composed page; the operator's walk | Page copy in the site's design folder, built through the site route in our-setup; cold read on the stripped page text |
| **Report, document, proposal, partner briefing** | One purpose line for each part the piece must cover, saying what that part does for the reader (the writer still builds the outline and orders the sections); the reader's reading need stated as a need ("turns long documents into his own checklist"), with the form of each section left to the composition step in our-setup; definitions "in plain terms" from the reader's side; what the reader does first, by situation; a secondary reader in one back section; quotes with permission. Proposals add price, package, dates, scope, exclusions and the decisions still with the buyer, each by row ID or marked absent. What is not yet known sits in the register as method rows | Memo and outline on reports; proposals and briefings go from memo check to draft, with the hardest section drafted first | Markdown source, rendered per our-setup; full fact trace |
| **Social post** | Your take as the must-land points, in your meaning; material from the operator's record of views as `V-` rows; the angle (verdict, own mistake, operator lesson, strongest opposing view); what shows before "see more"; the character cap as a fact. The writer picks the hook and the shape (teach, provoke, show a build, invite) and writes hook variants as its outline | The operator picks a variant and posts | Plain text, ready to paste |
| **Case study** (data report or lead magnet) | Findings by kind with their meaning; the reader's decision and what they do with each finding; confidence per finding from the row status; method summary from the method rows; anonymisation decisions as `D-` rows | Memo and outline (flagship) | Markdown source, rendered per our-setup; the checker's privacy check before it goes public |
| **Give-first diagnostic** (business profile) | One purpose line per template section; each door's facts with dates; cohort numbers with the query behind them; plain rows for what was not observed; what this owner does first; quotes with permission; the voice our-setup names for it. The template sets the structure, so there is no outline step | The operator's sign-off, through the route our-setup names | The profile template, rendered per our-setup |
| **Pitch or expert-network answer** | The buyer's need or exact questions word for word; what the buyer stresses; proof selected for this need, records of past work by pointer; the scope of your knowledge and your confirmed answers; founder facts from the bio in our-setup § Shared facts; the platform's cap, structure and the fields the form owns; commercial terms where the platform allows. Voice: the one our-setup names for the platform | Screener answers go to the operator before submit; halt before submit | The platform's fields, filled through the route our-setup names, or by hand |
| **Email** | Sender, recipient and relationship; what they last said; purpose; the points; the one ask; real links, attachments and timing | The operator sends | Subject and body, saved as a draft |
| **Deck** | The register of the report it goes with; each slide's purpose and the figure it carries by row ID. The writer proposes the slide list as its outline and drafts from it | The operator sees the slide text | Slide text per slide, visuals per our-setup |

The medium facts for posts, emails and blog pages (character caps, what shows before the fold, whether links and formatting render) are in `references/platform-formats.md`; the memo states the ones the piece relies on, checked against the platform when reach matters.

Adding a format takes one row here, one block in the memo template and the medium's hard limits written as facts.

## Step 3: Memo check

On a report, proposal, partner briefing, case study, site memo or page memo, commission `content-authenticity` in memo mode on the memo, once (`.claude/skills/content-authenticity/SKILL.md` § Memo mode). It confirms every row ID exists, each point matches its row, comparison words match the numbers, method rows sit in the available tier and each must-land point rests on a confirmed row; a must-land point resting on an unconfirmed `reported` row comes back flagged. Fix each factual slip in the memo before any writer is started and log the correction in `packet.md`; the corrected memo is not checked again.

On a short piece (an email, a note, a post, a pitch answer), the brief-builder runs the same checks itself, and reads every money, price, date, commitment or status row the piece states against its direct record (the email, the payment, the agreement, the transcript): a checker reading the register cannot catch a row that is itself wrong. Before starting the writer, confirm with the operator each `reported` row the must-land tier rests on, or move that row to `hold` and take the point out of the tier. When the operator confirms a `reported` row, its status becomes `confirmed` with the operator's name and the date as its base, and the old status goes to `changes.md`. A flagged point that the operator approved goes back to them with the flag.

## Step 4: Start the writer

Record the start in `packet.md`, then start a fresh writer: a new agent or a new session that receives only the inputs below. Name the model as our-setup § Models says; the writer is judgment work. The starting instruction holds exactly these, in this order, each as a path the writer opens:

1. The writer page, `.claude/skills/writing-standards/SKILL.md`.
2. The voice file for this piece (our-setup § Voice files).
3. The memo, `memo.md`.
4. The writer copy of the register, `sources.writer.md`, with any inventory writer copies.
5. Then the task: the piece to produce, the folder to write into, and one short example of a correctly marked quote, for instance `As one owner put it, simple beats clever. <!-- src: Q-001 -->`.

Those four files and the task are the writer's whole starting instruction. The change log, decision and ruling documents, rejection history, earlier drafts, checker files, ban lists, the long brand guide and any other piece stay with the brief-builder and the checker.

The task asks the writer to read each section's cited rows before drafting that section, to open a source by path when a row is not enough, and to produce the piece; the checker does the checking. On a report, proposal or partner briefing, the task names the hardest section as the first to draft, because it tests the outline.

**The outline pause.** On flagships (site pages, reports, case studies) the writer's first run ends when `outline.md` is saved, because the story is where the operator's view shapes the piece and a finished flagship is costly to restructure. Take it to the operator, then continue the same writer with their approval and changes so it drafts from its own outline. When that writer cannot be continued, a fresh writer gets the same four inputs plus the approved outline. Every other type writes outline and draft in one run, and the draft check reads the result.

**The clarity pass.** On every piece that gets a cold read, the writer runs one clarity pass on its finished draft before the checks. Continue the same writer; when it cannot be continued, a fresh writer gets the same four inputs plus the draft. The writer keeps the first draft as `draft.v1.md`, then reads the draft a sentence at a time and rewrites each sentence a reader would have to read twice, so that it carries one thought and its subject does the action. Before: "A chat window answers questions, but it knows little beyond the chat, so each chat starts from nothing and the work still waits for a person." After: "A chat window forgets. Every chat starts from scratch, and a person still does the work." Every fact, figure and marker stays as its row states it. The reader still sees why one sentence follows the last: a "because" or a "so" that carries a reason stays, and can open the new sentence. A sentence that already reads clearly is left alone. On a long report, partner briefing or profile whose prose reads as ideas placed side by side, the pass also rewrites each section to its purpose line. The pass runs before the checks, so the fact check and the cold read read its result and the one fix round stays the last edit. A piece made mostly of tables gains little from it.

## Step 5: Checks and the fix list

Each piece gets one planned set of checks, run once. After the fixes, scripts and the brief-builder confirm the fixes landed and the piece goes to the operator; no checker, cold reader or reviewer reads a fix. A route or plan adds no reviewer of its own on top of these.

1. **Scripts, on every version.** `python3 .claude/skills/writing-memo/scripts/markers.py check draft.md sources.writer.md` fails on any marker naming no row and on any `[unverified: ...]` placeholder; resolve each placeholder from the register or a new row. Then `python3 .claude/skills/content-authenticity/scripts/dash_scan.py draft.md` and `python3 .claude/skills/content-authenticity/scripts/print_scan.py draft.md` on the text.
2. **The one set of checks.** On an email, note, post or pitch answer: one `content-authenticity` draft check (`.claude/skills/content-authenticity/SKILL.md` § Draft mode), a short read, and no cold read. On a report, proposal, partner briefing, case study or composed page: the draft check and the cold read, started together, once, the cold read from the cold-read brief in `.claude/skills/content-authenticity/SKILL.md` (Draft mode, step 6) on the stripped draft (on a report, the cold reader runs on the model our-setup § Models names). The draft check writes `draft.qc.md`; the cold reader's marks come back as a separate note.
3. **Sorting findings.** Reviewers report everything; the brief-builder sorts each finding by what it shows, not by the reviewer's label.

   | Class | What qualifies | What happens |
   |---|---|---|
   | Holds release | A figure, price, date or commitment off its row or the direct record; a privacy hit or a hit on the folder's print standard; a print-scan hit; an unresolved placeholder; a dash-scan hit in text a client or the public reads; a must-land point missing | Fixed before the operator sees the piece. When the fix needs a fact we lack, the piece waits and the operator gets one question |
   | Major | An approved requirement unmet with a visible consequence: the ask is missing, a term goes undefined, the cold reader got lost | On the fix list, when the repair stays inside what the operator approved |
   | Minor | Everything else: rhythm, "could be tighter", a preference with no named requirement | Listed for the operator's read, unfixed |

   A finding holds release or is major only when it names three things: where it is, the row or requirement it breaks, and what goes wrong for the reader. Missing one, it is minor. A reviewer suggestion that contradicts one of the operator's ruling rows is dropped, not fixed. When a finding or a reviewer's note would add a concession, an apology, a caveat, a softer claim or a promise that neither the memo, its rows nor the words of the person the piece speaks for asked for, weigh it against the memo before taking it; it may be left out, listed with the minors for the operator's read with the reason. A fix that would change their approved structure, angle or promise goes to them as a decision, never onto a fix list.
4. **The fix list.** One list, `fix-list-N.md`, opening with its counts (holds release, majors, minors listed for the operator). Each fix names the passage and the problem, with each row it touches written beneath it, ID and current statement (`> C-012: At four weeks, ...`). It carries no quotes from `changes.md` and no history of earlier wording, and leaves the writer's own words to the writer. Before it goes out, run `python3 .claude/skills/writing-memo/scripts/fixlist_check.py fix-list-N.md sources.writer.md` (`--annotate OUT` writes the row statements in) and settle what it lists; no checker reads the fix list. The writer fixes once, by the fix rule on the writer page (`writing-standards`).
5. **After the fixes.** Rerun the scripts on the whole text. Read every changed sentence inside its paragraph, guided by a diff against the version the checks read, against the rows it touches, and recompute any figure a fix moved. No agent. A holds-release item still standing goes back to the same writer as one line; then the piece goes to the operator.
6. **The operator's notes after their read.** They go out in one pass and never count against a round limit or restart the checks. Before acting on them, compare each note with the memo and the rows. A note that changes something material (a price, scope or commitment, the audience or offer, a must-land point, or anything that contradicts a document the client has already seen) is named to them in one line, with a recommendation, before the writer runs; anything else proceeds and is reported. When their notes call for a clarity pass after the fixes, it runs in suggest mode. The writer gets the applied fix lists as settled wording and returns proposed sentence rewrites, each with its reason. The brief-builder accepts each rewrite that reads clearer and keeps every fact. Scripts rerun and the piece comes back as done. Only a change of audience, offer or page purpose reopens the memo. When they return the same section twice, say so and ask whether the memo is wrong; nothing resets without them.
7. **Release.** Release waits until no `[unverified: ...]` note remains in the draft (`markers.py check` fails while one does). The brief-builder resolves each one first: confirm it against a row, ask the operator, or cut the claim. Then strip markers (`markers.py strip draft.md draft.clean.md`), run `.claude/skills/content-authenticity/scripts/dash_scan.py` and `.claude/skills/content-authenticity/scripts/print_scan.py` on the final text, render per our-setup § Output and rendering with the memo's document name on the cover (a rendered document then takes the checks that render route carries), and take the piece to the operator.

## Gotchas

- A writer that treats the memo as its only source copies its gaps; the task asks it to read each section's cited rows before drafting that section.
- Wrong facts in the memo are the commonest failure; the memo check runs before any draft exists.
- A method row in the must-land tier turns into a disclaimer in the narrative; it sits in the available tier and serves the section on how the work was done.
- A must-land point that answers a charge nobody made (independence, fairness, "we recommend no one") becomes a defensive disclaimer; carry the plain fact it rests on and drop the defence. Old copy and rules files are where these points come from, so read them as evidence, not as points to land.
- Orchestrator wording in a fix list can create a false claim (two did on one fix list in practice); `fixlist_check.py` and each fix carrying its rows' statements catch it without a checker agent.
- Every extra check pass after the first full set is a fresh agent with a full starting load, and each fresh reviewer finds new small things that feed another round; minors sent to fix lists have made new majors. That is why the checks run once and minors wait for the operator's read.
- A memo that sets the form ("mostly tables") turns every section into that form, and nobody chooses a view for the message: one briefing came out as fourteen tables in thirteen pages. State the reader's reading need and leave the form to the composition step.
- A fresh rewrite after the fix round undoes fixes it never saw. So the clarity pass runs before the checks, or in suggest mode after them.
- A pile of quotes from the operator's record of views pushes the writer into imitation; one relevant view becomes one `V-` row, with the file and heading as its source.
- A count or a "once" rule in a brief or a fix list becomes a target the writer fills; describe the reader's need and let the writer size the prose.
- A file written by a shell command skips any check that runs on save; run `.claude/skills/content-authenticity/scripts/dash_scan.py` on the final text yourself.
- When a piece's audience or framing changes, a revision in place keeps the old structure and tone; write a new memo for the new reader and start a fresh writer from the register. Patch in place only for a factual correction within the same framing.
- A client site memo describes the desired end state, with every service presented as offered; what the client must confirm, tweak or drop goes on a separate review list that stays outside the writer's inputs.

## Files

- `references/our-setup.md`: everything true only of this business. The one file to replace when the skill moves to another business.
- `assets/memo-template.md`: the two-tier memo for every type.
- `assets/site-memo-template.md`: the site-level memo a set of page memos hangs from.
- `assets/page-memo-template.md`: the memo for one website page.
- `references/platform-formats.md`: the medium facts for posts, emails and blog pages.
- `assets/print-standard-template.md`: a starting point for a client's `print-standard.md`.
- `references/register-format.md`: the register file, columns, ID prefixes, kinds, statuses, Use flags, markers and the writer copy.
- `references/changes-format.md`: the change log beside the register.
- `scripts/writer_copy.py`: makes `sources.writer.md`. `scripts/markers.py`: `check` and `strip` for source markers. `scripts/fixlist_check.py`: the fix-list check, and `--annotate` to write each fix's row statements beneath it. Tests and fixtures under `scripts/`. The commands above assume this skill sits at `.claude/skills/writing-memo/`; from anywhere else, run the same scripts from this skill's own `scripts/` folder.
