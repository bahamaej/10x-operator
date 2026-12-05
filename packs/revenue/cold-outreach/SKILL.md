---
name: cold-outreach
description: "This skill should be used when you need to reach a prospect you have no prior relationship with: a first cold email, a Facebook or WhatsApp message to a business that does not know you yet, or a short multi-touch outreach sequence. Drafts it in your voice, anchored on something real about the prospect, with a soft reply-based call to action. It never fabricates a claim and never sends anything. In the SELL pillar."
user-invocable: true
argument-hint: "[the prospect, or a segment + channel]"
---

# Cold Outreach

Drafts a short cold-outreach message or a light multi-touch sequence for a prospect who does not know you yet. The difference from `follow-up-writer`: there is no prior relationship and no touch log to build on, so the message has to earn attention from a standing start. It leads with something real about the prospect and their world, offers one concrete idea, and asks for a low-friction reply, never a hard pitch.

This sits in the SELL pillar, upstream of the CRM: a reply turns a cold name into a real `business/crm/` contact and deal. It drafts; you review and send.

**Customize freely.** The cadence and structure below are a sensible default, not law. The output is a draft to sharpen.

---

## How to invoke

Parse the target from `$ARGUMENTS`: a named prospect, or a segment plus a channel.

- `cold-outreach the dive shop on Paradise Island, email`
- `cold-outreach restaurants, WhatsApp` (then point me at the list or describe them)

If the target is unclear, ask who the prospect is, what channel (email, Facebook, WhatsApp), and the one real thing you noticed about them that justifies reaching out. Do not over-interview; a first draft from a real hook beats a generic blast.

---

## Inputs

Read these for voice and fit; do not block on what is missing:

1. **`business/brand/voice.md`** for tone, signature patterns, and punctuation rules. The message sounds like you, not like a template. If it is empty, ask the operator to fill it or run `/setup`; do not improvise a voice.
2. **`business/positioning.md`** for the one-line way you describe what you do, and any signature framing (a diagnostic hook, a journey). Use it so the message says one consistent thing.
3. **`business/customer-profile.md`** for the segment's real pains and what signals trust to them, so the message speaks to their world.
4. **`business/brand/contact.md`** for the sign-off name and any reply destination. Use only what is filled in; never invent a contact detail.
5. **The prospect's real hook:** the observable thing about THEM that justifies the reach (their current site, a gap, a recent post, how they sell today). The operator supplies it. Never invent a fact about the prospect.

---

## Method

1. **Anchor on something real about the prospect.** Open on them, not you: a specific, true observation about how they sell or what is missing. Never a fabricated compliment or an invented detail. If the operator has no real hook, say so and ask for one rather than inventing.
2. **Name one idea, in their language.** A single concrete way their situation could be better, tied to the pain the segment actually feels. One idea, not a service menu.
3. **Make the ask low-friction.** A soft call to action: an easy reply, a yes/no question, or an offer to send something useful. Not "book a call now," not a hard pitch. If the operator's rules avoid sending people to a link, keep the value in the message and ask for a reply or a message back.
4. **Keep it short, and fit the channel.** Email is a few short lines. A Facebook or WhatsApp DM is shorter still, one idea and one question. No long paragraphs, no wall of credentials.
5. **Sequence with new angles, not bumps.** If a multi-touch sequence is wanted, draft a light cadence (for example three touches over a few weeks): an anchor, then a nudge that adds a NEW angle, then a brief, polite final touch. Each touch earns its own open; never just "following up."
6. **Pull the voice through, fabricate nothing.** Apply `business/brand/voice.md` to every line. Every claim, number, or result traces to a real source; no invented stats, no "we helped 100 businesses." Respect the punctuation policy (for some brands, no em-dashes or double-hyphens). No hype, no false urgency ("only 3 spots left").

---

## Structured output

For a single message:

```markdown
# Cold outreach: [prospect] ([channel])

**Hook (the real thing):** [the true observation this is built on]

[Subject: ...]   (email only)

[The message: anchor on them, one idea, a soft reply-based ask. Short.]
```

For a sequence, repeat the message block per touch with its timing (Touch 1 / day 0, Touch 2 / day ~7 with a new angle, Touch 3 / day ~18, brief).

Offer to save to `business/content/YYYY-MM-DD_outreach_<slug>.md`. When a prospect replies, offer to open a `business/crm/contacts/` record and a `business/crm/deals/` entry so the relationship is tracked from the first real touch.

---

## Quality bar

Before showing the draft, check:

- [ ] It opens on the prospect and a real, true hook, not on you and not on an invented detail.
- [ ] One concrete idea, in the prospect's language, not a service menu.
- [ ] The ask is soft and low-friction (a reply or a question), not a hard pitch.
- [ ] It is short and fits the channel; a DM is shorter than an email.
- [ ] Every claim or number traces to a real source; nothing is fabricated, no hype, no false urgency.
- [ ] It reads in the operator's voice per `business/brand/voice.md`, with the punctuation policy applied.
- [ ] This is a draft for review. Nothing is sent.

## Notes

- A reply is the goal, not a sale. The job of a cold message is to earn one real conversation, not to close.
- The strongest cold messages are short and specific. If a draft is getting long, cut it; the prospect owes you nothing yet.

## Bundled resources

- `business/brand/voice.md`: your voice guide
- `business/positioning.md`: how you describe what you do (optional)
- `business/customer-profile.md`: the segment's pains and trust signals (optional)
- `business/brand/contact.md`: sign-off and reply details
