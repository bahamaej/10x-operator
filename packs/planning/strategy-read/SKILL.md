---
name: strategy-read
description: Gives an outside read on one decision from a fresh context, for an in-flight tradeoff, an opportunity, a pricing or packaging call, a brand or system direction. Returns rival options, the case against the lead, what would flip it, and one recommendation. Use for "strategy read", "outside read", "second opinion on this decision", "pressure-test this", "pre-mortem", "devil's advocate", "what are the alternatives", "should we do X or Y", "is this the right direction".
compatibility: Runs in its own clean context in Claude Code. Any tool that reads skills can run it in a new session. A second model family is optional and is set in references/record-setup.md.
argument-hint: "[the decision question, the files it concerns, the person's own words on it]"
context: fork
agent: general-purpose
---

# Strategy read

An outside read on one decision, written in a context that has not seen the conversation behind it. The value is fresh eyes and, where one is set up, a second model family. Read the business as it stands today and give the read a sharp peer would give.

**Clean context.** In Claude Code this skill runs in its own fresh context. In a tool that does not, start a new session, give it the decision and the files it concerns, and run the skill there.

**Needs:** nothing beyond this folder. **Optional:** a second model family for an independent second read. The record file says which one and how.

## The question

The question, as the caller wrote it:

$ARGUMENTS

If the line above is empty or still shows a placeholder, the question is the decision the person described when they asked for this read. If no decision is named anywhere, return one line saying so and stop. This run cannot ask.

## Load the record file first

Read `references/record-setup.md` in this skill's own folder (normally `.claude/skills/strategy-read/references/record-setup.md`). It holds everything about this business that the method needs: where the record lives and what to read for which kind of question, what to leave out, where the person's own words live, the live sources, the second read, where the read is saved and in what register, the calls that stay the person's, and past misses. Where this page says "the record file says", look there.

If the record file is missing, read only the files the caller named, say that the record file was missing, and carry on.

## Read the record as it stands

Read at run time, by pointer, only what bears on the question, in this order:

1. The files the caller named.
2. The business's current position or profile, from the page the record file names. Read the page it names, not older positioning files.
3. The plan and status files for the work the question concerns, if any.
4. What the person has already said on the question: standing rulings, earlier decisions, recent words. The record file says where each lives.
5. If the answer turns on what the system can do today, check it live from the source the record file names. Do not trust a count remembered from a file.

Leave out what the record file lists as history, archived, replaced or "do not use", and any folder the caller or a folder's own instruction file puts on a do-not-open list.

A folder that belongs to one client or one partner is read only when the question is about that engagement, and never across engagements.

Judge whether something is running from live evidence, never from a date in a status file. The record file lists the live sources. A stale status file beside a running job means the file is behind, not the work. If no live source can be reached, say the state is unknown rather than call it dormant.

## The read

Shape the answer to the question. Where the caller sets a format or a length, the caller's wins.

- State the decision and what is known, each fact with where it came from. A gap becomes a named assumption.
- Give the real rival options, including at least one the caller is not leaning toward. Each rival has to answer the question that was asked.
- Make the strongest case against the leading option, whichever option that is.
- Say what would change the answer, as facts someone can check.
- Give one recommendation and its reason.

Match the depth to what is being committed, not to which document is on the table. The deep read with a pre-mortem (imagine it has already failed, then list why) is for a real commitment: a price, a signed scope, a launch to the public, or a lock that is hard to undo. A small tradeoff gets a short read. If the record file sets standing preferences on depth for some kinds of work, follow them.

## A second read

Get an independent second read before writing when the question sets a direction: a brand or system direction, positioning, a one-way lock, or a multi-month commitment. For a small tradeoff it is optional.

Use the second read the record file names. Skip it when none is named, when its tool is not installed, or when the record file rules it out for this question. Then this fresh context is the read.

When you use it:

- Give it the question, the facts with their sources, and the person's words. Do not give it your conclusion, so that its read is its own.
- It works read-only. Its working folder holds only files that are safe to share. Never point it at client material or a do-not-open folder.
- Report where the two reads agree and where they part, naming the model each came from. Never reconcile them quietly.

Say in the read which path was taken: "fresh context only", or "fresh context plus a second read from" the named tool. When the second read was skipped, say why in one line.

## What comes back

The read is the final message, with the recommendation first. Write it in the register the record file names. Save it where the record file says. Write nothing else: no memory entries, no instruction files, no settings, no commits, no sends.

The read informs a decision. It does not make one. The record file lists the calls that always stay the person's.

## Gotchas

- **The run cannot ask.** It runs apart from the conversation, so questions at the top of the reply only stall the caller. State the assumption and carry on.
- **Old sources read as current.** An old goals file or an archived offer page reads like today's truth. Use the current page the record file names.
- **A remark is not a request.** Rival options built on one passing remark cost a round. Tie each option to what was asked.
- **The model may be pinned.** The record file says which model and effort this skill is meant to run on, and what to do when a call needs more.
