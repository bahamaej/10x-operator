---
name: follow-up-writer
description: "Drafts a short follow-up sequence for a deal that has gone quiet, where each touch adds something (a resource, an insight, a specific question, an honest deadline) instead of just checking in. Reads the deal's real history and writes in your voice. Use for a follow-up, a quiet deal, a stalled proposal, or when you are about to write "just checking in"."
license: MIT
metadata:
  pack: revenue
---

# Follow-Up Writer

Ask for it in plain words ("write follow-ups for the bakery deal") or run it as `/follow-up-writer` in Claude Code.

Writes follow-ups for a deal that has gone quiet, where each touch carries something new (a useful resource, a fresh insight, a specific question, an honest deadline) rather than nagging. It reads the deal's real history so the follow-ups reference what was actually discussed, not a generic template.

It never sends anything, by any channel.

## When to Use

Use it when:
- A deal has not moved in a while and you want to re-open the conversation
- You catch yourself about to write "just checking in" and want something better
- A proposal is out and you need a follow-up cadence that keeps adding value
- You want a sequence drafted in your voice, ready to edit and send by hand

---

## Required Inputs

1. **The deal record** at `business/crm/deals/<slug>.md`, including its touch log, stage, value, and last contact date. If you do not know the slug, check `business/crm/pipeline.md` or list `business/crm/deals/` and confirm which deal this is for. Client history, if any, is in the folder under `business/clients/`.
2. **Your brand voice** from `business/brand/voice.md`, so the drafts sound like you.
3. **Your contact details** from `business/brand/contact.md` for the sign-off name and any email/phone/booking link the follow-up needs.

If the deal record is missing or empty, ask for it (or the key facts: what was discussed, the open question, the value on the table).

Take the sign-off name, email, phone, and booking link only from `business/brand/contact.md`. If a detail there is a `[CUSTOMIZE]` placeholder or the file is missing, leave a clearly-marked blank (`[your email]`, `[your name]`) and tell the operator to fill it.

---

## Operations

### 1. Read the deal's real context

Open the deal record and pull the facts the follow-ups will lean on:

- **What was actually discussed** in the touch log (their words, the specific topic, any objection raised).
- **The open question** that the conversation was waiting on (a decision on their side, a scope question, a missing piece of information).
- **The value on the table** (the `value` field and what the work would change for them).
- **Where it stalled and when** (the last touch date and stage tell you how warm the thread still is).

### 2. Draft a sequence of touches, each with a distinct angle

Draft a short sequence. The count is `[CUSTOMIZE: default 3]` touches. Each touch must earn its place by adding something, not by repeating the last one. Pull each angle from a different bucket:

- **A relevant resource.** Something genuinely useful tied to what they care about (a relevant example, a short guide, a teardown). The follow-up is the delivery, not the ask.
- **A new insight.** A thought you have had since the last contact that bears on their situation. Shows the problem stayed on your mind.
- **A specific question.** One concrete question that advances the open item, easy for them to answer in a sentence. Not "any thoughts?"
- **An honest deadline or scarcity.** Only if it is real (a capacity window closing, a price that changes, a date that matters). Never a manufactured one. If nothing honest applies, skip this bucket.

Each touch references the actual context from Operation 1, so it reads as a continuation of a real conversation, not a fresh cold open.

### 3. Suggest spacing between touches

Propose a spacing for the sequence (for example, a few days after silence, then a week, then a longer gap) and say why. Tighter spacing for a hot, time-bound deal; longer for a slow-burn relationship.

### 4. Write in your voice

Apply `business/brand/voice.md`: tone, sentence length, words to use and avoid, and any punctuation rules. Keep each touch short. A follow-up that runs long reads as trying too hard.

---

## Output

Present the sequence with the suggested spacing and the angle named for each touch:

```markdown
## Follow-up sequence: [deal title]

**Deal:** business/crm/deals/<slug>.md
**Stage:** [stage] · **Last contact:** [date] · **Value:** [value]
**Open question this sequence is working toward:** [the thing the conversation was waiting on]

### Touch 1: [angle: resource / insight / question / honest deadline]
**Send after:** [spacing]

[Draft copy, in your voice.]

### Touch 2: [angle]
**Send after:** [spacing]

[Draft copy.]

### Touch 3: [angle]
**Send after:** [spacing]

[Draft copy.]
```

Then save both, and say where they went:

- Append a dated line to the deal's touch log at `business/crm/deals/<slug>.md` noting the sequence was drafted, and update `next_step` / `next_step_date` to the first send.
- Save the full sequence to `business/content/YYYY-MM-DD_<slug>-followups.md` for reuse and editing.

