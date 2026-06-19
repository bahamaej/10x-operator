---
name: guide
description: "Explains what this operating system is and how its parts fit together, in plain language. Use when the user is new, confused, asks what something is (an agent, a skill, the memory, the methodology), or says they are stuck or do not know what to do next."
argument-hint: "[topic] e.g. agents, skills, memory, methodology, files"
---

# Guide

A plain-language tour of the user's own operating system. The goal is to make the system legible to a non-technical owner: what the pieces are, why they exist, and what to do with them. This reads the live repo so the explanation matches what is actually installed, not a generic description.

## When to Use

- The user is new and asks "what is all this?" or "where do I start?"
- The user asks what a specific part is (an agent, a skill, a rule, the `knowledge/` folder, P.H.A.).
- The user seems stuck or unsure what to do next.
- The user wants a refresher on how the system fits together.

## When NOT to Use

- For personalizing the system from scratch, use `/setup`.
- For checking whether setup is done and what to do next, use `/checkup`.

## Instructions

**Tone:** warm, plain, concrete. Lead with the outcome ("this drafts in your voice"), name the system term second ("we call that an agent"). Never dump jargon. Keep it short and scannable; offer to go deeper rather than explaining everything at once.

### Step 1: Read the focus

Parse `$ARGUMENTS`. If empty, give the whole-system orientation (Step 2). If it names a topic (agents, skills, memory, methodology, files, a specific skill name), explain just that, in plain terms, then offer the rest.

### Step 2: Ground the explanation in the live repo

Before explaining, look at what actually ships so the tour is accurate:

- Agents: list `.claude/agents/` and read each one's first lines for its one-line purpose.
- Skills: list `.claude/skills/` (these are the things the user can run by name, like `/setup`).
- The map and methodology: skim `CLAUDE.md` (the "Codebase Map" and "Workflow Model" sections) and `docs/methodology.md`.

### Step 3: Explain in plain language

Cover, briefly and only as deep as asked:

- **The big idea:** this is a system that does real work for the user's business and remembers what it learns, in files they own.
- **Agents:** specialists the system hands focused work to (name the ones that ship and what each is for, in one line).
- **Skills:** things the user can run by name to get a job done (point at a few high-value ones; mention `/setup`, `/checkup`, `/first-three-wins`).
- **Memory:** the system remembers across sessions. The durable record (decisions, lessons, handoffs, session digests) lives in `knowledge/`, in files they own and can carry anywhere. Lightweight preferences use Claude Code's built-in memory.
- **The methodology (P.H.A.):** Personalization, Hub, Automation. Personalize the system to you, make it the one hub for your work, then automate the repeatable parts.
- **The files:** their work lives in `business/`; the system's record lives in `knowledge/`. Both are theirs to read and edit.

### Step 4: Offer one concrete next step

End by pointing at a single useful next action that fits where they are (for example: "Want to run `/checkup` to see what is set up and what is next?" or "Want me to draft something in your voice?"). One invitation, not a list.

## Examples

**Input:** `/guide`
**Expected:** A short whole-system tour grounded in the installed agents and skills, ending with one suggested next step.

**Input:** `/guide memory`
**Expected:** A plain explanation of the two memory layers (owned `knowledge/` record vs built-in preferences) and how the session hooks keep it working, then an offer to explain anything else.

**Input:** `/guide agents`
**Expected:** A one-line plain description of each agent that ships, framed by what it does for the user, then an offer to show how to use one.
