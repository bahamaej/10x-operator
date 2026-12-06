# Our setup

Everything in the writing route that is true only of your business. The method in `SKILL.md`, the templates and the register format read from this page. This starter version fits one business with one voice and points at the files setup already made for you. Edit it when your setup differs: a second voice, a render tool you use, a skill of your own that should call this one.

## The operator

The operator is the person named in `business/profile.md`. They approve memos and outlines on flagships, confirm `reported` rows (base: their name and the date), and do every send, publish and submit.

## Voice files

| Voice | File |
|---|---|
| The business | `business/brand/voice.md` |

Every format uses this voice. To add a voice (a second brand, a partner, a personal voice for pitches), add a row here with its file, and a line saying which formats or platforms use it.

## Where pieces live

Each piece gets its own folder: `business/content/<piece>/`. Work for a client goes in that client's folder under `business/clients/<client>/`, one folder per piece. Two clients' folders never read from each other.

The piece's own file (`draft.md`, then `draft.clean.md`) holds the piece alone: no notes, options, checks or process lines. Those go in the sibling files `SKILL.md` names.

An idea waits in `business/content/ideas.md` until it becomes a piece: one line per idea, with the date and where it came from. When work on it starts, it gets its own folder here and its line is removed from the list.

## Who writes rows

Whoever gathers a fact writes its row at the moment they gather it: meeting notes, an interview, research, a data pull (save the query beside the register). The brief-builder adds the rest, as `SKILL.md` Step 1 says.

The operator's record of views: `business/profile.md` and any notes the operator keeps on their own views. One relevant view becomes one `V-` row with the file and heading as its source.

## Shared facts

- Who the business is, who it serves, what it sells: `business/profile.md`.
- The founder bio: `business/founder-bio.md`, when it exists. Founder facts in any piece come from here.
- Prices and packages: `business/offers/tiers.md`. A row about a price is written from this file, opened for the register.
- Contact details (email, phone, booking link, sign-off name): `business/brand/contact.md`, and only from there. When a detail there is still a placeholder, the piece carries a marked blank such as `[your email]`, never an invented one, and never one taken from the machine, the signed-in account or a name in a file path.
- Records of past work: wherever you keep them; add the path here.

## Print standards

- A client's or partner's standard for what may print sits in `business/clients/<client>/print-standard.md`. Start one from `assets/print-standard-template.md`. Read it before setting Use flags. Lines a search can catch also go into a `print-patterns.txt` beside it, which `content-authenticity`'s `print_scan.py` reads.
- "Our side" for `internal` rows: you and your own team. An internal piece may print `internal` rows; a piece for a client or the public leaves them out.

## Output and rendering

- Default for a document another person reads: markdown as the working source. Render it to HTML or PDF with whatever tool you use; add that tool here.
- The composition step (how each section is laid out: prose, a table, a figure): done by hand or by your design tool, from the reader's reading need in the memo.
- Visuals for documents, decks and images: your design tool, or by hand.
- Website sites and pages (the site route): the page copy goes to whoever builds the site. The composed page and the operator's walk happen there.
- Give-first diagnostic and pitch or expert-network answers: filled by hand from the draft. Halt before any submit.

## Routes that call this skill

None ship with the kit yet. Any skill that produces a written piece may call this one at its writing step. List your own here.

## Models

- The writer: the strongest model you have, with more thinking effort on reports, proposals and partner briefings.
- The cold reader on a report: the strongest model you have.
- A second model family (another vendor's model reading the same draft) is an upgrade for the draft check or the cold read, never a requirement. Leave this line as it is when you have one model.

## Older vocabularies

None.
