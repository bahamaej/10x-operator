---
name: settled-sweep
description: Checks something already built (a site's pages, a batch of pieces, a process) against what the person has settled, and hands back one change list, old beside new. Reports only; changes nothing. Use for "sweep the site", "run the sweep", "sweep this against what we settled", "does what we built still match", or when a settled page changes and built work may no longer fit it. Run it in the session that already holds that site's or process's context.
argument-hint: "<site, folder or process to sweep> [settled page; default: every page in the setup file that applies]"
license: MIT
metadata:
  pack: planning
---

# Settled sweep

Asks one thing of work that already exists: does it still match what the person has settled? It is the runner only. The settled items and the questions live in a settled page, and this skill reads that page each time it runs.

**Input:** `$ARGUMENTS`. The first part names what to sweep. The second, when given, names one settled page, by subject or by path. With none given, sweep against every settled page in the setup file's table that applies to the target, and write one change list. If the input is empty or still shows a placeholder, take the target from what the person asked for.

**The settled pages** are listed in `references/sweep-setup.md`, one row per subject: the subject, its settled page, and what it sweeps. A new subject adds a row there and its own settled page. Nothing else in this skill changes. If the setup file is missing or its table is empty, sweep only against a settled page the person names, and say so.

## What a settled page is

A short page that holds what the person has settled on one subject, each item in the person's own words, and a section of sweep questions, each tied to one settled item. Where a subject's rulings live in a brand's own files and keep changing, the settled page points to them and the sweep reads them there. `assets/settled-page-template.md` shows the shape.

If the page named has no settled items in the person's words or no sweep questions, stop and say so. Do not write questions for it.

## Run it

1. **Read the settled page in full, now.** Never work from memory of it or from a copy: it changes as the person settles more.
2. **Settle the scope in one line** before reading anything else: what is being swept, and how many pages or pieces. Say it to the person.
3. **Read what the settled page's sweep section says to read**, and read the built thing as a person meets it. For a site that means the rendered pages (the preview or the live site), with the source as a second look. For a batch of pieces, the pieces as published or as last shown to the person.
4. **Ask each question of each page or piece.** Skip a question the settled page marks as not applying to this kind of target, and say which were skipped and why.
5. **Write one change list** beside the thing swept, in that site's or project's own folder, named `{YYYY-MM-DD}_settled-sweep.md`. Write each page's rows as that page is finished, so a long sweep survives an interruption.
6. **Hand the person the list** with a short summary: how many pages keep, how many have rows, how many rows wait on something not yet settled.

## The change list

One section per page or piece. A page with nothing to change is one line: "keep".

| Column | Holds |
|---|---|
| Where | The page, and the section or element on it |
| Now | The current words or element, quoted |
| Would change to | The proposed words or change. Leave it as a description when new words are a writer's job |
| Why | The settled page, the settled item it answers to by its number there, and the question that raised it |
| When | "Can change now", or "waits on" and what it waits on |

End with what could not be judged and why.

## What it never does

- **It changes nothing.** No page, file, flow or setting is edited by a sweep. A page the person has approved changes only after the person has read its rows, and the fix then runs through that site's normal route.
- **It settles nothing.** Where the built thing raises a choice the settled page does not cover, the row says "not settled" and names where that choice waits. It does not pick.
- **It does not invent.** No package name, price, rung or claim is made up to fill a gap. The gap is the finding.

## Gotchas

- **A partner's or client's sweep stays in that partner's or client's folder**, is judged against that partner's or client's own position, and reads nothing from another partner or client. Only the questions the settled page marks for any site apply to it.
- **A question that depends on something not yet settled gives a thin answer.** Run it anyway when asked, mark every such row "waits on", and say in the summary that a second pass after that thing is settled will be the full one.
- **Source and render disagree more often than expected.** A section can sit in the code and not show on the page. Judge what a visitor sees.
- **Mid-run is the wrong time to sweep a process.** Things still change while a process is being run and tuned. A sweep is asked of finished work or of something built before the settled page existed. (Where this came from: the setup file, "Where the gotchas came from".)
