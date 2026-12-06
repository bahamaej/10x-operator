---
name: guide
description: "Explains what this operating system is and how its parts fit together, in plain language. Use when the person is new, confused, asks what something is (a skill, an agent, a pack, the memory, the four levels), or says they are stuck or do not know what to do next."
license: MIT
argument-hint: "[optional topic: levels | skills | agents | packs | memory | files]"
---

# Guide

A plain-language tour of the person's own operating system: what the parts are, why they exist, and what to do with them. It reads the folder as it is, so the tour matches what is installed, not a generic description.

Any tool that reads this file can run it: the person may have typed `/guide` or said "run the guide skill" or "explain this system". If they named a topic, explain that topic. If no text came with the request, give the whole tour.

## When to use

- The person is new and asks "what is all this?" or "where do I start?"
- They ask what one part is: a skill, an agent, a pack, the `knowledge/` folder, the four levels.
- They seem stuck or unsure what to do next.

## When not to use

- To set the system up for their business, use the setup skill.
- To see what is set up and what is next, use the checkup skill.

## Instructions

**Tone:** warm, plain, concrete. Say what a thing does first ("this drafts in your voice"), then its name ("that is a skill"). Keep it short; offer to go deeper rather than explaining everything at once.

### Step 1: Ground the tour in this folder

Before explaining, look at what is actually here:

- `AGENTS.md`, the section "Where things live", for the folder map.
- Skills: list `.claude/skills/`. If you cannot list folders, read `docs/capabilities.md`.
- Agents: list `.claude/agents/` and read each one's description line.
- Packs: run `python3 scripts/kit.py pack list` (on Windows, `python` or `py` in place of `python3`), or read `kit/packs.json`.
- The four levels: `docs/methodology.md`.
- Whether setup has run: the first line of `business/profile.md`. If it is still the comment `kit:not-set-up-yet`, setup has not run.

### Step 2: Explain in plain language

Cover, briefly and only as deep as asked:

- **The big idea:** a system that does real work for the business and keeps what it learns, in plain files the person owns.
- **The four levels:** chatbot (you ask, it answers, nothing kept), assistant (it knows you through saved instructions and memory), workspace (your business lives in files it reads and writes), operating system (skills, checks and routines that run the work the same way each time). This folder is built to put them at the third and fourth. Extensions, the packs and connections added on top, come after.
- **Skills:** saved steps for one kind of work, run by name or by asking in plain words ("run the setup skill"). Point at a few that fit them, such as setup, checkup and first-three-wins.
- **Agents:** helpers that do focused work in their own context. Name the ones that ship, one line each.
- **Packs:** groups of skills that are off until turned on, such as `writing` and `revenue`. One command turns one on.
- **Memory:** the business profile (`business/profile.md`) is read at the start of every session. `knowledge/MEMORY.md` is a short index of what was decided and learned, and `knowledge/` holds the full entries: decisions, lessons, handoffs. All of it is in this folder, in files they can read and edit.
- **The files:** their work lives in `business/`; what the system learns lives in `knowledge/`. Both are theirs, and updates to the kit never touch them.

### Step 3: Offer one next step

End with one invitation that fits where they are: "Want to run the setup skill?" if setup has not run, "Want to run the checkup skill to see what is next?" otherwise, or "Want me to draft something in your voice?" One invitation, not a list.

## Examples

**Request:** `/guide`, or "explain this system to me"
**Expected:** A short tour grounded in the installed skills, agents and packs, ending with one suggested next step.

**Request:** `/guide memory`, or "how does it remember things?"
**Expected:** A plain explanation of the profile, the memory index and the `knowledge/` folders, then an offer to explain anything else.

**Request:** `/guide levels`, or "what are the four levels?"
**Expected:** The four levels in one line each, which one the person is on from what the folder shows, and what moves them up.
