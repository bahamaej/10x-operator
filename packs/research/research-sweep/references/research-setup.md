# Research setup

Everything in the research sweep that is true only of your business. The method lives in `SKILL.md` beside this folder and is the same for any business. This starter version points at the files setup already made for you. Edit it, or replace it whole, when your setup differs.

## The person

The person is you, the owner named in `business/profile.md`. Every "the person" in this skill means you. Your question is quoted as you asked it and never narrowed. The sweep informs your decision; it never makes it.

## Scopes and where sweeps are saved

A scope is the business itself, or one client or project. It picks the source tiers and the save home. A client's sweep stays inside that client's folder and never reads another client's research.

| Scope | Save home |
|---|---|
| The business (default) | `knowledge/research/sweeps/<YYYY-MM-DD>_<slug>/` |
| One client | `business/clients/<client>/research/sweeps/<YYYY-MM-DD>_<slug>/` |
| One project | `business/projects/<project>/research/sweeps/<YYYY-MM-DD>_<slug>/` |

- A page or piece being written: save beside its other working files, in the same `research/sweeps/` folder.
- Record the sweep: the report's last line holds the synthesis path. Add a line to `knowledge/MEMORY.md` only for something you decided from the sweep. The sweep is evidence, not a decision.

## Source tiers

A starter set. Edit it for your field, and add the trade publications, regulators and communities you trust.

| Tier | What counts | Notes |
|---|---|---|
| Primary | Official filings, regulators, standards bodies, a vendor's own page or changelog for what a product is and when it launched, a named study with its method shown, your own data | A vendor page is primary for dates and product facts only, never for adoption, impact or quality |
| Secondary | Named trade publications, named analysts, named authors writing under their own name, conference proceedings | Date every citation. Prefer the last eighteen months |
| Community signal | Practitioner forums, subreddits, community chats, posts on X | First-class for what an audience says in its own words; never the only support for a statistic. Cite the thread and its date |
| Off the list | Search-optimized blog content, AI-generated summaries, aggregators, anonymous posts with no primary source behind them | Wikipedia is a place to start, never a citation. An off-list source needs a one-line reason in the brief, and the synthesis says it was used |

## Output variants

None ship. A sweep of kind `fit` uses the synthesis template alone. If you want your own sections for comparing your business against a prospect or competitor, write them in `business/` and name the file here.

## Lane surfaces

The method names five lanes. Which ones run depends on what your tools have. A lane that cannot run is skipped, and the report says so in one line.

- **exa (web retrieval):** your tool's built-in web search and page fetch. Run several searches that vary the vocabulary, then open the top pages; a snippet is not a source. The `web-researcher` agent in `.claude/agents/` does this read-only and returns text. It writes no file, so save its answer as the lane file, with the queries at the top, exactly as returned. If an EXA connection is installed, it can replace the built-in search.
- **last30 (thirty-day scan):** the `last30days` skill, a separate plugin the kit does not ship. Run it only if it is already installed (list your skills to check). If not, skip the lane.
- **grok (X-native read):** not shipped. Skip the lane unless you already run a Grok command-line tool. If you do, write its exact invocation here, and make it read-only with every other connection switched off.
- **reddit (community lane):** not shipped. Skip unless you have a Reddit-reading service of your own. It would cost credits and run by Paid calls below.
- **deep (depth lane):** use your AI tool's own deep-research feature, run by hand in its app or browser. Save the report as a file under `<dest>/research/sources/` and give that path to the extraction pass as an extra lane file. Do not feed it straight to the synthesis.
- **Pages the retrieval tool cannot read:** no browser tool ships. Say so in one line and leave the page out, or read it yourself and paste the text into a file the sweep can read.

With only one lane, the sweep still runs the extraction, the fresh synthesis and the cold read. "The floor" then means what several independent sources inside that lane agree on, and the report says it rests on one lane.

## Runner

None ships. Run steps 2a to 6 by hand, in order.

## Paid calls

`business/profile.md`, section Spending line. A paid run (an outside service billed per use) goes ahead only when its estimate is under that line. Over the line, or with the line empty, ask first. State the estimate and log the spend in the report's cost note.

## Models

Name nothing here unless your plan offers a choice.

- Lanes, extraction and the citation check: a fast, inexpensive model if your tool offers one; otherwise the session's model.
- Synthesis and cold read: the most capable model your plan offers, at its higher effort setting if it has one.
- Name the model on every helper you start, so nothing runs on an expensive default by accident.

## Second-model-family check

Optional, and only when the synthesis feeds a decision that is hard to undo. It needs the `codex` command-line tool installed and signed in, and it draws on your own allowance.

1. Run `codex --version`. If it is not found or asks you to sign in, skip this check and say so.
2. Make a new empty folder in your system's temporary folder, outside this repository. Copy in only the synthesis and the brief, never client files.
3. Write `prompt.md` there: the question, the synthesis, and a request for the strongest case against it and what would change it.
4. Run it read-only from that folder.
   - macOS or Linux: `codex exec --cd <folder> --skip-git-repo-check -s read-only -c model_reasoning_effort=high -o <folder>/second-read.md - < <folder>/prompt.md`
   - Windows PowerShell: `Get-Content <folder>\prompt.md -Raw | codex exec --cd <folder> --skip-git-repo-check -s read-only -c model_reasoning_effort=high -o <folder>\second-read.md -`
5. Read `second-read.md`. If it is empty or missing, say the check failed and go on without it. If the flags differ in your version, check `codex exec --help`.

## Rules and canonical documents

- `docs/principles/research-and-verification.md`: "Quoting prices" is the price rule; a plan or spec is checked the same way, on the vendor's own page with every tab and toggle opened. "Fixed or changing?" sorts what to check live.
- When the person resets a direction, earlier decisions on that work are inputs, not locks: the synthesis lists the ones it touches, each with a recommendation to keep, revisit or drop, and the person decides.
- `docs/principles/what-may-leave.md`, before anything from a sweep goes outside the folder.
- `references/prompt-patterns.md` and `references/alignment.md` in this skill.
- Your canonical sources for a sweep that feeds doctrine: `business/profile.md`, `business/brand/voice.md`, `business/offers/tiers.md`, and any requirements page under `business/projects/`.

## Standing checks before the brief

None yet. Add a line here for any file you always check first, such as a competitor-notes file.

## Neighbouring routes

- `technical-research`: the adoption gate for any named repo, package, plugin or tool the sweep turns up.
- `writing-memo` (writing pack): takes the sweep's claims into the sources register (step 8). Without it, step 8 is skipped.
- `session-handoff`: if a sweep is cut off, save where it stood.

## Past misses

None yet. When a sweep goes wrong in a way worth remembering, add one line here.
