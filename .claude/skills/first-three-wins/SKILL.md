---
name: first-three-wins
description: "Turns what the system knows about the user's business into three concrete, do-it-today next actions, each one runnable with a skill or agent that ships here. Use when the user asks 'what should I actually do', wants quick wins, or has just finished setup and wants momentum."
argument-hint: ""
---

# First Three Wins

The "I did something useful today" payoff. Reads what the system knows about the user's business and proposes three small, concrete, do-it-now actions, each tied to a capability that ships in this workspace. The point is momentum and a real artifact in the first session, not a plan for later.

## When to Use

- Right after `/setup` or `/personalize`, to convert "my system is configured" into "I made something."
- The user asks "what should I actually do with this?" or wants quick wins.
- The user has a few minutes and wants one useful thing done.

## When NOT to Use

- To check overall setup state, use `/checkup`.
- To understand the system's parts, use `/guide`.

## Instructions

**Tone:** concrete and energizing. Each win is small enough to finish now and produces something real (a draft, a captured decision, a one-page artifact). Frame as an invitation, then offer to do one immediately.

### Step 1: Read what the system knows

Ground the wins in the user's actual business, not generic advice. Read what exists:

- `CLAUDE.md` (identity, mission, who they serve).
- `business/brand/voice.md` (voice).
- Anything under `business/` (canvas, customer-profile/ICP, positioning, offer).

If little is personalized yet, say so and make the first win "finish personalizing" (point at `/setup` or `/personalize`) rather than inventing business facts.

### Step 2: Propose exactly three wins

Each win must be:
- **Specific to their business** (uses real facts from Step 1, never invented ones).
- **Doable now** in this session.
- **Tied to something that ships here** (a skill or agent), named explicitly.

Draw from what the workspace actually offers, for example:
- Draft a real piece in their voice (the `content-writer` agent / content-drafting).
- Turn an idea into a brief (`brief-generation`), then a draft.
- Write a one-line positioning statement or a single shareable offer summary.
- Capture a real recent decision and its reasoning (`decision-toolkit`) so the system starts remembering.
- Research one question about their market or a competitor (the `web-researcher` agent).
- Qualify or score a real lead if they work with clients (the Revenue Pack skills).

Pick three that fit THEIR business and where they are.

### Step 3: Offer to start one

Present the three as a short, scannable list, each with a one-line "why this is worth it." Then offer to do the most valuable one right now: "Want me to start with the first one?"

## Examples

**Input:** `/first-three-wins` (a local service business, personalized)
**Expected:** Three concrete wins using real facts (for example: "Draft a post about [their actual service] in your voice," "Capture why you chose [a real decision they mentioned]," "Research what two local competitors are charging"), then an offer to start the first.

**Input:** `/first-three-wins` (barely personalized)
**Expected:** Names that the system does not know enough yet, makes win one "finish `/setup` or `/personalize`," and offers two light wins that work with what little is known.
