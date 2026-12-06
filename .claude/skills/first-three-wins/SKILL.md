---
name: first-three-wins
description: "Turns what the system knows about the person's business into three concrete, do-it-today actions, each done with a skill or agent that ships here and each ending in a saved file. Use when the person asks 'what should I actually do', wants quick wins, or has finished setup and wants momentum."
license: MIT
---

# First three wins

The "I got something useful done today" step. Reads what the system knows about the business and proposes three small actions, each tied to something that ships in this folder and each ending in a real file. The point is finished work, not a plan for later.

Any tool that reads this file can run it: the person may have typed `/first-three-wins` or said "run the first-three-wins skill" or "give me three quick wins". It needs no other input.

## When to use

- Right after setup or the personalize skill, to turn "my system is set up" into "I made something".
- The person asks "what should I actually do with this?"
- They have a few minutes and want one useful thing done.

## When not to use

- To check what is set up, use the checkup skill.
- To learn what the parts are, use the guide skill.

## Instructions

**Tone:** concrete and plain. Each win is small enough to finish now and leaves something real behind (a draft, a recorded decision, a one-page file).

### Step 1: Read what the system knows

Ground the wins in their actual business, not generic advice. Read:

- `business/profile.md` (who they are, what they sell, who they serve, how they work).
- `business/brand/voice.md`.
- Anything else under `business/` (canvas, customer profile, positioning, offers, client folders, earlier work).
- `knowledge/setup-summary.md` if it exists: it records what they said they needed this week and the piece setup already did.

If the first line of the profile is still the comment `kit:not-set-up-yet`, say so and make the first win "run the setup skill" rather than inventing business facts.

### Step 2: Check which packs are on

Run `python3 scripts/kit.py pack list` (on Windows, `python` or `py` in place of `python3`). If you cannot run commands, ask the person to run it, or read `kit/state.json`. A win that needs a pack that is off still counts: name the pack, and turn it on with `python3 scripts/kit.py pack on <name>` only on a yes.

### Step 3: Propose exactly three wins

Each win must be:

- **Specific to their business**, using real facts from Step 1, never invented ones.
- **Doable now**, in this session.
- **Tied to something that ships here**, named explicitly.
- **Saved to its home** when done: writing in `business/content/`, client work in `business/clients/<client-name>/`, a decision in `knowledge/decisions/`.

Draw from what this folder offers:

- Write a real piece in their voice: the `writing-memo` route (writing pack) builds a short brief and drafts from it. For a quick piece with the pack off, draft it directly from `business/profile.md` and `business/brand/voice.md`.
- Write a one-line positioning statement with `positioning`, or a one-page offer summary with `offer-builder` (revenue pack).
- Record a real recent decision and its reasoning with `decision-toolkit` (thinking pack), so the system starts remembering.
- Get an outside read on a call they are weighing with `strategy-read` (planning pack).
- Research one question about their market or a competitor with the `web-researcher` agent.
- Qualify or score a real lead with `lead-qualification` or `lead-scoring` (revenue pack).
- Record a lesson from something that went wrong with `capture-lesson`.

Pick the three that fit their business and where they are.

### Step 4: Offer to start one

Show the three as a short list, each with one line on why it is worth doing. Then offer to do the most useful one now: "Want me to start with the first one?" When it is done, give the file path and show what was made. Nothing is sent or posted; the person does that themselves.

## Examples

**Request:** `/first-three-wins` for a local service business with setup done
**Expected:** Three wins using real facts, for example "Draft a post about [their actual service] in your voice", "Record why you chose [a decision they mentioned]", "Research what two nearby competitors offer", each with where it will be saved, then an offer to start the first.

**Request:** "give me three quick wins" on a copy where setup has not run
**Expected:** Says the system does not know the business yet, makes win one "run the setup skill", and offers two light wins that work with what little is known.
