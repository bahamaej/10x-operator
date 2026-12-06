# Check setup

Everything in the checker that is true only of your business. The method in `SKILL.md` reads from this page. This starter version points at the files setup already made for you. Edit it when your setup differs: a save hook you run, a limit you want reported, a second set of privacy rules.

## The operator

The operator is the person named in `business/profile.md`. Every "the operator" in this skill means them.

## Privacy rules

- `docs/principles/what-may-leave.md`, read for the privacy check. Its last section settles capability statements: they need no row, marker, date or caveat.
- Your own standing rules in `business/profile.md` under Standing instructions.
- The register of clients that may be named: the list in `business/clients/README.md`.
- Protected identities: anyone your Standing instructions say must never be named. None by default.
- "A signed agreement" for an active or current engagement claim: a signed contract or statement of work. Talks, scoping and a sent proposal do not count.
- Confidential folders: any folder whose own instructions file says its contents are confidential.

## Shared facts

- The founder bio: `business/founder-bio.md`, when it exists. Biography facts in any piece are checked against it.
- Contact details: `business/brand/contact.md`. An email, phone or link in a piece that is not in that file is a fact with no source.

## Print standards

- A client's or partner's standard for what may print sits in `business/clients/<client>/print-standard.md` (template: `.claude/skills/writing-memo/assets/print-standard-template.md`), with any `print-patterns.txt` beside it for `print_scan.py` to read.

## Upload scan

No separate scan ships. `print_scan.py` already reads the file name as well as the body; read the name against the privacy rules too.

## Save hook

None ships with the kit. If you add a hook that runs on save, it can import `scan_text` from `dash_scan.py` and `scan_path` from `print_scan.py`; name it here.

## Held limits

- Pieces: none yet. List here the pieces (by folder) that should get the held-limits report.
- Limits file: none yet. When you want one, create `business/brand/held-limits.txt` in the format shown in `.claude/skills/content-authenticity/scripts/fixtures/held-limits.example.txt`, and name it here.

## Website pages

No reader-sequence questions ship with the kit; the cold read of a page runs on the brief as it stands. Name a file here if you write one.

## Routes that call this skill

`writing-memo` calls it in memo mode once before drafting and in draft mode once on the finished draft. You can also run it directly on a file as a spot check before anything leaves your folder.

## Past misses

None yet. Add a line when a check misses something, so the reason for a rule stays findable.
