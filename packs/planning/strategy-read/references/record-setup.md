# Your record

Everything about your business that `strategy-read` needs. The method lives in `SKILL.md` beside this folder and is the same for any business. Edit this file, or replace it whole, to match how you keep your files.

"The person" in `SKILL.md` is you, the owner of this business. You make the call; the read only informs it.

## Where the record lives, by kind of question

- **Every question.** `business/profile.md`: who you are, what you sell, who you serve, how you work, and your standing instructions. Read it on every run. This is your current position.
- **Brand, voice or positioning.** `business/brand/`, starting with `voice.md`.
- **Pricing, packaging or an offer.** `business/offers/`, starting with `tiers.md`.
- **One project.** Its folder under `business/projects/`, with any status or plan file in it.
- **One client.** Its folder under `business/clients/`, read only when the question is about that client. Never read across clients.
- **What your setup can do.** Look at the skill and agent folders under `.claude/` directly. Do not trust a count written in a file.

## Where your own words live

- **Standing facts and rules.** `knowledge/MEMORY.md` is the index. Open the entries whose line touches the question.
- **Earlier decisions.** `knowledge/decisions/`, including earlier outside reads. If a decision on this question is already there, start from it and say whether this read agrees.
- **Lessons.** `knowledge/lessons/`, for anything learned the hard way that bears on the question.
- **This conversation.** What the caller passed in from the request. Quote your words as given.

## Leave out

- Any page marked archived, replaced or "do not use".
- Any folder whose own instruction file says not to open it.

## Live sources (is it running?)

- Recent commits in its folder: `git log --since=<date> -- <folder>`.
- Anything else you name here, such as a scheduler's log or a dashboard export. None are set yet.

## Standing preferences on depth

None set. Add a line here if you want a kind of work read a certain way. Example: "On my own new projects, read for what this could become, not for what it lacks."

## Second read (optional)

The default is a fresh context only. A second model family is an upgrade, used only when the `codex` command-line tool is installed and signed in. It draws on your own codex allowance.

1. **Check.** Run `codex --version`. If it is not found, or it asks you to sign in, skip the second read and say so.
2. **Prepare.** Make a new empty folder in your system's temporary folder, outside this repository. Copy in only the files that are safe to share. Never copy client files.
3. **Write the prompt** to `prompt.md` in that folder: the question, the facts with their sources, and your words. Ask for rival options, the case against the leading one, what would flip it, and one recommendation. Leave out the conclusion of this read.
4. **Run it read-only** from that folder. Pin the reasoning effort; without it, the answer can come back empty.
   - macOS or Linux: `codex exec --cd <folder> --skip-git-repo-check -s read-only -c model_reasoning_effort=high -o <folder>/second-read.md - < <folder>/prompt.md`
   - Windows PowerShell: `Get-Content <folder>\prompt.md -Raw | codex exec --cd <folder> --skip-git-repo-check -s read-only -c model_reasoning_effort=high -o <folder>\second-read.md -`
5. **Read** `second-read.md`. If it is empty or missing, say the second read failed and go on with the fresh context only.

Never give it write access. If the flags above differ in your version, check `codex exec --help`.

## Where the read goes and how it reads

- Save the read to `knowledge/decisions/YYYY-MM-DD_<short-name>-outside-read.md`. If the caller named a file name, use that name, still inside `knowledge/decisions/`.
- Also return it as the final message, with the saved path on the last line.
- Do not add a line to `knowledge/MEMORY.md`. The read is advice, not a decision. Add a pointer yourself if you act on it.
- Write it plainly: the recommendation first, short sentences, one idea per sentence, each term explained the first time, tables for lists of facts.

## Calls that stay yours

Prices, which customers you take, wording you already approved, and anything that spends money or reaches someone outside the business.

## Model

This skill runs on the model your session uses. For a call that is hard to undo, run it on the most capable model you have.

## Past misses

None yet. When a read goes wrong in a way worth remembering, add one line here.
