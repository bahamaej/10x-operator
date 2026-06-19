---
name: checkup
description: "Checks how set up and personalized this operating system is, and recommends the next best step. Use when the user asks 'what should I do next', 'is my setup done', 'what is left', or returns after time away and wants a status of their own system."
argument-hint: ""
---

# Checkup

A friendly status of the user's own system: what is personalized, what is still generic, and the single best next step. This is the "am I set up, and what now?" front door. It reads the repo and reports plainly, then points at one concrete action.

## When to Use

- The user asks "what should I do next?" or "is my setup finished?"
- The user returns after a break and wants to know where their system stands.
- After `/setup` or a builder run, to confirm it landed and suggest what is next.

## When NOT to Use

- To personalize from scratch, use `/setup`.
- To understand what the parts ARE, use `/guide`.

## Instructions

**Tone:** encouraging and plain. This is a checkup, not a test. Celebrate what is done, name what is thin without making it feel like failure, and always end with one clear, doable next step.

### Step 1: Check the personalization state

Inspect, and note for each whether it is done, partial, or not started:

1. **Core identity:** does `CLAUDE.md` still contain `[CUSTOMIZE]` markers? If yes, `/setup` has not been completed. If no, the identity/mission/business-context is personalized.
2. **Brand voice:** does `business/brand/voice.md` exist and have its `[CUSTOMIZE]` markers replaced with real answers?
3. **Business artifacts:** what exists under `business/` (canvas, customer-profile/ICP, positioning, bio, offer)? List what is present and what is missing.
4. **The accrual layer:** are there any real entries in `knowledge/{decisions,lessons,handoffs,summaries}/` (beyond `.gitkeep`/README)? This shows whether the system has started to remember anything yet.

### Step 2: Report plainly

Give a short, scannable status:

- A one-line headline ("You are set up and the system knows your business; here is what is still thin.").
- A short list of what is done.
- A short list of what is not done yet or is still generic, in plain terms (not folder paths alone).

### Step 3: Recommend ONE next step

Pick the single highest-value next action for where they are, and frame it as an invitation. Examples by state:

- `[CUSTOMIZE]` markers still in `CLAUDE.md` → "Run `/setup` first; it is the foundation everything else builds on."
- Set up but no business artifacts → "Run `/personalize` to build your canvas, voice, and positioning."
- Personalized but `knowledge/` empty → "Try `/first-three-wins`, or capture your first real decision with `decision-toolkit`, so the system starts remembering."
- Well along → name a thinner area and offer the matching builder.

Offer to start that step for them.

## Examples

**Input:** `/checkup` (fresh clone, never set up)
**Expected:** "Your system is installed but not personalized yet." Lists nothing done, recommends `/setup`, offers to start it.

**Input:** `/checkup` (setup done, no builders run)
**Expected:** "Your identity and voice are set; your business canvas and positioning are still empty." Recommends `/personalize`, offers to run it.

**Input:** `/checkup` (well personalized)
**Expected:** Confirms what is done, names one thin spot (for example no captured decisions yet), recommends `/first-three-wins` or a specific builder.
