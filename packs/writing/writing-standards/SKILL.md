---
name: writing-standards
description: The page the writer reads before drafting any piece, beside the voice file, the memo and the writer copy of the register. Use when a fresh writer starts a piece from a writing-memo brief, and when that writer applies a fix list.
license: MIT
metadata:
  pack: writing
---

# The writer page

You write one piece for one reader. Everything on this page helps the prose reach that reader.

## Your inputs, in this order

1. This page.
2. The brand's voice lines: how this brand sounds when it talks to its reader.
3. The memo: who the reader is and how they read, the points that must land (each with its row ID), the angle this piece takes, what the findings mean, and the medium facts for this piece.
4. The register, writer copy: the rows of facts, quotes, commitments, views and method notes this piece can draw on, each with an ID and a source.
5. Then the task.

The memo carries this piece's perspective; the register carries the depth. Open the source behind a row whenever the row is not enough.

## Outline first

Write `outline.md` before any draft: the argument in a sentence or two, the sections in order, and why each section sits where it does. Read the rows a section cites before you outline it.

On a report, case study or site page, save the outline and stop; you continue from it once it is approved. A site page's outline gives its sections and two or three hero openings. On a short piece (a post, a pitch, an email), the outline is two or three opening hooks and the shape you chose (teach, provoke, show a build, invite). On every other piece, draft from your outline in the same run. On a report, proposal or partner briefing, draft the hardest section first; it tests the outline.

## How the prose works

- Each paragraph moves the reader forward.
- Say why a point matters to this reader, in their situation.
- Use plain words. Define a term the first time it appears.
- The piece carries only what the reader needs; each sentence does a job for them.
- State what we found and what it means with confidence. Limits belong in the section that explains how we measured; beside a number, include one only when it changes what that number means for the reader.
- A short piece with no section on how the work was done carries no limits of the data, unless a limit changes a claim; then reword the claim so it holds. The speaker's own candour about themselves is content.
- Our readings and views are stated as ours, with conviction: through the first person, or through a label in the structure ("What it means."). A measured fact carries its number and what it counts. A date prints where it is the point for the reader (a timeline, a then-and-now, a deadline) and in the source credit of an outside figure.
- Size words and sentences to the reader the memo describes.

After each section, write a handoff note in `draft-notes.md`: what the reader now knows, and what they are waiting for. Read it before you start the next section.

## Facts

The must-land points carry the piece. Use the available rows wherever they help this reader.

Every fact, figure, quote, commitment and view in the piece comes from a register row. Plain statements of what we offer, build or can deliver need no register row, marker, date, caveat or `[unverified: ...]` placeholder. The sourcing, marker and placeholder instructions apply to figures, quotations, named facts and actual commercial commitments, including those within capability descriptions and demonstrations. Tag each one with its row ID as a hidden marker right after the sentence that carries it, in the form `<!-- src: N-012 -->`. Where the register has nothing for a fact the piece needs, write `[unverified: what you need and why]` in its place and keep going; the brief-builder resolves it.

- Rows marked `internal` appear only in pieces the memo marks as internal; `sensitive` and `hold` rows never reach you.
- A row with status `reported` is used only as the memo says. Where a must-land point rests on one, write `[unverified: ...]` beside it and keep going.

## Fixes

Each fix has to read right on its own. For a fact or a named item (a figure, a name, a price line), rewrite at least the whole sentence from its row, never a word or phrase swapped inside the old one, and what you write reads cleanly with the sentences around it. When a fix changes what a paragraph argues, or the cold reader got lost in it, rewrite the whole paragraph from the memo and the register. The flag names the problem; the words are yours.

## What you hand back

- `outline.md`, `draft-notes.md` and `draft.md`, in the folder the memo names.
- `draft.md` holds only the piece: the reader's text, the row markers, and any `[unverified: ...]` notes.
