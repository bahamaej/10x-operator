---
name: proposal-builder
description: "Turns a deal's context into a first-draft proposal: reads the deal record and your business context, then drafts a proposal you edit instead of starting from nothing. Produces a DRAFT for your review, uses the price you give it, never guesses one, and never sends anything. Use for \"write a proposal for this prospect\", \"draft the proposal\", or to get a blank-page proposal started from your notes."
argument-hint: "[deal slug or a short description of the prospect]"
license: MIT
metadata:
  pack: revenue
---

# Proposal Builder

Ask for it in plain words ("draft a proposal for this deal") or run it as `/proposal-builder` in Claude Code.

Turns what you already know about a deal into a first-draft proposal, so you spend your time editing and sharpening instead of staring at a blank page. The draft leads with the prospect's situation and the problem you have diagnosed, because a proposal that proves you understand the problem earns the right to propose a solution. A price you have told it goes in as you said it; any price you have not set stays a placeholder. The skill never invents one.

This sits downstream of `offer-builder`, which shapes the offer; this skill assembles the proposal document from the deal context. For the wording of the prose itself, the writing pack (`writing-memo` builds the brief, `writing-standards` is the page the writer reads, `content-authenticity` is the check before anything ships) applies; that pack must be on. Reach for it once a deal is real enough to put something in writing.

**Customize freely.** The section order below is a sensible default, not law. The `[CUSTOMIZE]` markers show where the words and numbers are yours. The output is a draft to edit.

---

## How to invoke

Parse the deal from `$ARGUMENTS` (if your tool does not fill it in, use what the person asked for). It is either a deal slug under `business/crm/deals/` or a short description of the prospect.

- "draft a proposal for the deal 2026-06-11_example-bakery"
- "draft a proposal for the bakery that wants a booking system" (then point me at notes when asked)

If no deal is named, ask which deal or prospect this is for, and whether a deal record or call notes exist. If neither exists, gather the minimum by hand: who they are, the problem in their words, and what they asked for. Do not over-interview; a first draft from thin context is still a head start.

---

## Inputs (read what exists, do not block on what does not)

Pull context from these, in order. Read the ones present; note the ones missing rather than inventing their content.

1. **The deal record** at `business/crm/deals/<slug>.md` (situation, touch log, value estimate, next step), and any call or meeting notes the operator points at.
2. **`business/customer-profile.md`** if present, for who the work is for and the job they are hiring you to do. (Built by the customer-profile skill, `/customer-profile` in Claude Code.)
3. **`business/positioning.md`** if present, for how you describe what you do, so the proposal speaks in one consistent line. (Built by the positioning skill, `/positioning` in Claude Code.)
4. **`business/brand/voice.md`** for tone, signature patterns, and any punctuation rules. The proposal sounds like the operator, not like generic AI. If it is empty or missing, ask the operator to fill it in or run the setup skill (`/setup` in Claude Code); do not improvise a voice.
5. **A shaped offer from `offer-builder`**, if one exists at `business/content/YYYY-MM-DD_offer_<slug>.md` or `business/projects/<project>/offer.md`. Use its features-to-benefits and value framing rather than re-deriving them.
6. **The closest past win**, if `business/clients/` holds a comparable engagement. Pull one specific, true result to reference. If none exists, omit the reference rather than fabricating one.
7. **`business/brand/contact.md`** for any contact detail the proposal needs (email, phone, booking link, sign-off name). Use only what is filled in there. If a detail is still a `[CUSTOMIZE]` placeholder or the file is missing, leave a clearly-marked blank (`[your email]`, `[your name]`) and tell the operator to fill it. Never invent a contact detail or borrow one from the environment (login, machine user, a name in a file path).
8. **A tier ladder at `business/offers/tiers.md`**, if present (from `offer-builder package-tiers`). Use it to offer the proposal as a choice of engagement depth (a Good / Better / Best the client picks one of).

---

## Method

1. **Restate the situation and the diagnosed problem first.** Open in the prospect's world: what they are dealing with and the underlying problem you have identified, in their language pulled from the deal notes. This section proves understanding before anything is proposed. If the notes are thin, say what you know and mark what still needs confirming; never invent a pain they did not name.
2. **Scope the work and name the deliverables.** What you will do and what they receive, concrete and bounded. State what is out of scope as clearly as what is in, so the proposal sets expectations instead of leaving them open.
3. **Lay out the approach and timeline.** The path from here to done, in phases or milestones a non-expert can follow. Keep dates and durations as `[CUSTOMIZE]` unless the operator has given real ones; do not guess a timeline.
4. **Use their price; mark the rest as a placeholder, and offer tiers if a ladder exists.** A price the operator has stated (in this conversation, in the deal record, or in an offer they wrote) is their decision: put it in the proposal as they gave it, with its terms, and do not ask them to confirm it again. Holding back is for your own guesses, never for their number. With no stated price, the price section is `[CUSTOMIZE]` the operator fills in. NEVER invent a number, a range, or a payment schedule. The skill helps the operator set their own price; it does not set it. Any example amount used to show the format must be plainly invented, for an invented business, and never resemble a real firm's price list. If a shaped offer or the deal record carries a value estimate, surface it as a starting point the operator confirms, clearly labeled as their figure to set, not a quote. If the operator gave one price for this deal, use that price and leave tiers out. Otherwise, if a tier ladder exists at `business/offers/tiers.md`, build the proposal's Tier options from it, adapting each tier's contents to this deal's diagnosed needs and presenting to anchor on the middle tier; tier prices stay `[CUSTOMIZE]` or operator figures. If no ladder exists, omit the Tier options section.
5. **Pull the operator's voice through.** Apply `business/brand/voice.md` to every line: tone, sentence length, words to use and avoid, punctuation policy. A proposal that reads like a template loses the trust the diagnosis just earned.
6. **Reference a comparable past win, if one is real.** One specific result from a similar past engagement, true and verifiable, placed where it backs the approach. If there is no comparable win, leave it out.
7. **End with one clear next step.** A single, concrete action that moves the deal forward (a call to confirm scope, a date to start, a sign-off). One next step beats a menu of options.

---

## Structured output

```markdown
# Proposal: [prospect / project name]

**Prepared for:** [prospect]
**Date:** YYYY-MM-DD
**Status:** Draft, for your review

## The situation
[The prospect's world and the problem you have diagnosed, in their language. Proves understanding first.]

## What we will do
[Scope and deliverables, bounded. What is included.]

**Out of scope:** [What this does not cover, stated plainly.]

## How it works
[Approach and timeline, in phases a non-expert can follow. Dates/durations as [CUSTOMIZE] unless real.]

| Phase / milestone | What happens | Timing |
|---|---|---|
| [phase] | [the work] | [CUSTOMIZE] |

## Tier options
[Optional, from business/offers/tiers.md, adapted to this deal. Anchor on the middle tier. Prices [CUSTOMIZE]. Omit if no ladder exists.]

| | [Entry] | [Middle, recommended] | [Top] |
|---|---|---|---|
| **Includes** | [...] | [...] | [...] |
| **Recurring** | none | some | full |
| **Investment** | [CUSTOMIZE] | [CUSTOMIZE] | [CUSTOMIZE] |

## Investment
**[CUSTOMIZE: your price and terms go here.]** [If a value estimate exists, surface it as the operator's figure to confirm, never as a fixed quote. If using tiers, name the recommended tier here.]

## Why us for this
[One specific, true result from a comparable past engagement, if one exists. Otherwise omit.]

## Next step
**[The single concrete action that moves this forward.]**
```

Offer to save the draft to `business/content/YYYY-MM-DD_<slug>_proposal.md`. Then offer to link it from the deal record at `business/crm/deals/<slug>.md` by adding a line under its "Linked meetings & notes" section, so the proposal is findable from the pipeline.

---

## Quality bar

Before showing the draft, check:

- [ ] The proposal opens with the prospect's situation and the diagnosed problem, not with you.
- [ ] Every price, range, payment schedule, and date is a `[CUSTOMIZE]` placeholder or a clearly-labeled operator figure; nothing is invented.
- [ ] Scope names what is out as clearly as what is in.
- [ ] If tiers are used, they come from `business/offers/tiers.md`, prices are `[CUSTOMIZE]` or operator figures (never invented), and the proposal anchors on the middle tier.
- [ ] Any past-win reference is specific and true, not a generic claim; omitted if none exists.
- [ ] The draft reads in the operator's voice per `business/brand/voice.md`, with its punctuation policy applied.
- [ ] It ends in one clear next step.
- [ ] No AI clichés in the prose (delve, tapestry, realm, unleash, seamless, robust).
- [ ] This is a draft for review. Nothing is sent.

## Notes

- This is a fast first draft, not a finished proposal. If assembling it takes more than a handful of questions, draft from what you have and mark the gaps.
- A value estimate in a deal record is the operator's working number, not a quote. Surface it for them to confirm; do not harden it into a price.

## Honest edge

This skill gets a proposal off the blank page using the context you already have. What it cannot settle for you: the actual price, the terms, and the negotiation. Those depend on your read of the prospect, your costs, and your appetite for the deal, and no single pass from notes can decide them well. Shape the underlying offer with `offer-builder` before you draft, and work the price and pushback with `negotiate-it` (thinking pack, which must be on). For the judgment calls in between, the community (see `docs/going-further.md`) is the better room than one more pass here.

## Inspired by

The "prove you understand the problem before you propose a solution" structure draws on consultative and solution-selling practice, where diagnosis precedes prescription. The features-to-benefits framing it borrows from a shaped offer rests on the long-standing features-versus-benefits distinction in selling. For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root. Listing a source here does not imply its author endorses this project.

## Bundled resources

### Loaded as needed
- `business/crm/deals/<slug>.md`: the deal record and touch log
- `business/customer-profile.md`: who the work is for (optional)
- `business/positioning.md`: how you describe what you do (optional)
- `business/brand/voice.md`: your voice guide
- `templates/proposal.md`: the proposal skeleton this skill fills in
- `business/offers/tiers.md`: a tier ladder to offer the proposal as a choice of levels (optional)
```
