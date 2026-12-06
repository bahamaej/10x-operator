# Sources register format

The sources register is the single list of what is true today for a piece. Every fact a memo or draft states comes from one row of it. This page defines the file shape, the columns and their values, and the scripts that serve the writer. Copy the vocabulary block below into the header of each new register.

## The file

- **Name and place.** `sources.md`, in the piece's or the engagement's own folder. An engagement keeps one `sources.md` across all its deliverables.
- **The change log** sits beside it as `changes.md` (format: `changes-format.md` in this folder).
- **Header.** The file opens with a short index: the sections of the register, any separate inventory files with the ID letter each uses, and a source key (what a `q-` query name or a relative path points at). After the header, the file holds rows only.
- **Large sources** (a long meeting inventory, a big data extract) stay in their own file in the same table shape. The index of `sources.md` lists each one.
- **Shared facts** (the files `our-setup.md` § Shared facts names: the bio, proof of past work, prices) stay in their canonical file. The register holds a pointer row to that file, plus a row for any figure from it that the piece quotes.

## One row, one current thing

Each row states one current item in plain words, answer first. The register holds only what is true today. When a fact is corrected or a view changes, rewrite the row in place under the same ID and record the old wording in `changes.md`. A refuted claim or a retired figure leaves the register and lives in `changes.md`.

A row and its Note describe the item as it stands today. Earlier wording, corrections, retired figures, who changed what, and any pointer to `changes.md` go in `changes.md` and never into a row or its Note.

What was not measured, why a choice was made, and the limits of the data are rows of kind `method`, written as plain statements ("Instagram was not measured in this scan").

## Columns

| Column | Holds | Values |
|---|---|---|
| ID | A prefix letter for the source type plus a number. The ID stays fixed for the life of the register; a rewritten row keeps its ID, and new rows take the next free number | See ID prefixes |
| Statement | The current item in plain words, answer first | free text |
| Kind | What sort of statement it is | See Kind |
| Status | How sure we are today | `confirmed` · `reported` · `inferred` |
| Base and date | For a number: what it counts, of what, as of when. For a quote: speaker and time. For a decision or commitment: who and when. For a method note: the scope it describes, as of when. For a reading: what it counts, of what, as of when ("4 of 5 captured competitor sites, 2026-10-17"). This is provenance for the checker | Filled on every `measured`, `external`, `quote`, `decision`, `commitment`, `reading` and `method` row |
| Source | Where it came from, copied at the moment of gathering | path and section, timestamp, query name, ledger ID, or URL with the date read |
| Use | Who may see the row | See Use |
| Verbatim | The exact words of a quote, or a source line the writer may quote | free text or blank |
| Note | For the brief-builder and the checker; not copied to the writer. Traps in the data ("this number counts two different things"), quote permission, where a figure was checked | free text or blank |

### ID prefixes

| Prefix | Source type |
|---|---|
| `N-` | Numbers from our own data (scans, database pulls, queries) |
| `R-` | Research: outside facts, studies, laws, published figures |
| `T-` | Transcript items: what was said or agreed in a meeting or call |
| `Q-` | Quotes, word for word, with speaker |
| `D-` | Decisions in force, ours and the client's. Kept for the brief-builder and the checker; not copied to the writer |
| `C-` | Commitments: prices, dates, deliverables |
| `V-` | Our readings and our current views |
| `M-` | Method notes: scope, what was not measured, why a choice was made, data limits |

### Kind

| Kind | Meaning |
|---|---|
| `measured` | A number we counted ourselves |
| `external` | A fact from outside: a law, a study, a published figure |
| `quote` | Someone's exact words |
| `decision` | A choice in force |
| `commitment` | A promise with a price, date or deliverable |
| `reading` | What our data suggests, stated as our reading |
| `view` | Our considered position |
| `method` | Scope, an unmeasured area, the reason for a choice, a data limit. Used only by the section that explains how the work was done, and only as supporting material there |

### Status

| Status | Meaning |
|---|---|
| `confirmed` | Checked against the source and true as stated |
| `reported` | Stated by a source we have not checked further; the Note says what is unchecked. When the operator confirms it, the row becomes `confirmed` with the operator's name and the date as its base, and the old status goes to `changes.md` |
| `inferred` | Our conclusion from other rows |

### Use

| Use | Who sees it |
|---|---|
| `ok` | Anyone. The writer reads it and the piece may print it |
| `internal` | Our side only, as `our-setup.md` § Print standards defines it. An internal piece (the memo says so under medium facts) may print it; a client-facing or public piece leaves it out |
| `sensitive` | Held out of every shareable document and out of the writer copy |
| `hold` | Conflicts with another row or source. Settle the conflict, then set the row to one of the other three |

## Vocabulary block for the register header

```
ID prefixes: N- data numbers · R- research · T- transcript items · Q- quotes · D- decisions · C- commitments · V- readings and views · M- method notes
Kind: measured · external · quote · decision · commitment · reading · view · method
Status: confirmed · reported · inferred
Use: ok · internal · sensitive · hold
```

## Example rows

| ID | Statement | Kind | Status | Base and date | Source | Use | Verbatim | Note |
|---|---|---|---|---|---|---|---|---|
| N-012 | 412 of the 1,050 shops we scanned have no working booking link. | measured | confirmed | 1,050 shops scanned, as of 30 Sep 2026 | Query q-012, saved beside the register | ok | | "Booking link" means a link that opens a booking form. |
| M-001 | Instagram was not measured in this scan. | method | confirmed | Scan scope, 30 Sep 2026 | Scan method note, section 2 | ok | | For the section on how we measured. |
| C-004 | The first draft is delivered five working days after kickoff. | commitment | confirmed | Operator, 5 Oct 2026 | The operator's message in the session of 5 Oct 2026 | ok | The first draft arrives five working days after kickoff. | |

## Older vocabularies

When other skills in this setup use their own words for status or kind, `our-setup.md` § Older vocabularies maps them to the values above.

## The writer copy

The writer works from a filtered copy of the register, made by a script:

```bash
python3 .claude/skills/writing-memo/scripts/writer_copy.py path/to/sources.md
# writes path/to/sources.writer.md
```

The copy holds facts. It keeps the ID, Statement, Base and date, Source and Verbatim of every `ok` and `internal` row, method rows included, and shows Status only where a row is not `confirmed`. It leaves out the Note, Kind and Use columns, every decision row (`D-`), and every `sensitive` and `hold` row. The script prints the IDs of kept rows whose note it left off, for the brief-builder to read once; a fact sitting in a note moves into the row's Statement or Base. A row whose Use is blank or misspelled is left out and reported, so the fix is to correct the flag and rerun. The script reads the register alone; the change log stays with the brief-builder and the checker. Run it once per separate inventory file as well.

## Source markers in a draft

The writer puts a hidden marker beside each figure, quote, name and price, naming the row it came from:

```
412 of the 1,050 shops have no working booking link. <!-- src: N-012 -->
As one owner put it, simple beats clever. <!-- src: Q-001, V-003 -->
```

Where the register has nothing for a needed fact, the writer writes `[unverified: what it needs]` in its place.

Check every marker against the register the writer used, then strip markers before the cold read and before the text leaves the folder:

```bash
python3 .claude/skills/writing-memo/scripts/markers.py check draft.md sources.writer.md
python3 .claude/skills/writing-memo/scripts/markers.py strip draft.md draft.clean.md
```

`check` exits 1 and lists each marker ID that is not a row in the register, plus any `src:` marker it cannot read. It also lists the `[unverified: ...]` placeholders still in the draft. `strip` removes every source marker, and a line that held only markers, and reports any other HTML comment still in the text. The short form `<!--N-012-->` is also accepted by both commands.
