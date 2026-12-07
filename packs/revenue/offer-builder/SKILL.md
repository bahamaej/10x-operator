---
name: offer-builder
description: "Turns what you do into an offer people actually want to buy: sharpens who an offer is for, uncovers the real job a customer is hiring you for, translates features into benefits, pressure-tests the value and packaging of an offer, or packages one offer as a three-tier Good / Better / Best ladder. Five operations (define-customer, find-the-job, shape-offer, package-and-position, package-tiers), each producing a structured, editable draft. Focuses on value over features. Use for \"shape my offer\", \"who is this for\", \"package this service\", or \"set up tiers\"."
argument-hint: "[define-customer|find-the-job|shape-offer|package-and-position|package-tiers] [topic]"
license: MIT
metadata:
  pack: revenue
---

# Offer Builder

Ask for it in plain words ("help me shape this offer") or run it as `/offer-builder` in Claude Code.

Five operations for turning a capability into an offer people actually want. Each one moves you from "here is what I can do" to "here is what someone will pay for," and ends in something you can act on, not just a diagram.

The trap this skill exists to break is describing offers by their features. Buyers do not buy features; they buy a better version of their situation. Every operation here pushes the description back toward the buyer's world: who they are, what they are trying to get done, and what changes for them when they say yes.

The five operations answer five different questions:

| Operation | The question it answers | Use when |
|---|---|---|
| **define-customer** | "Who is this actually for?" | You are describing the offer to "everyone" and it lands with no one. |
| **find-the-job** | "What are they really hiring me to do?" | You know what you sell but not the progress the buyer wants. |
| **shape-offer** | "Why would they choose this?" | You have a capability and need to turn it into a compelling offer. |
| **package-and-position** | "Does the whole thing hang together?" | You have an offer and need a fast coherence check before launch. |
| **package-tiers** | "How do I offer it as a choice of levels?" | You want one offer as a Good / Better / Best ladder the buyer picks from. |

This is the structured, repeatable set of instruments for shaping an offer. For a live back-and-forth on a hard call, use `strategy-read` (planning pack, which must be on); reach for this skill when you want a worksheet. Everything it produces is a draft for you to edit. It helps you set your own prices; it never sets them, and nothing is sent anywhere.

**Imported notes.** If `knowledge/imports/` holds a file with a `## For later modules` section (left by `import-from-ai`), read any offers, packages or prices in it and use them as the starting draft to confirm.

**Customize freely.** Every operation ships with default prompts and lenses. They are starting points, not law. The `[CUSTOMIZE]` markers below show where to tune the instrument to your market. The output is yours to edit.

---

## How to invoke

Parse the operation and topic from `$ARGUMENTS` (if your tool does not fill it in, use what the person asked for). The first word selects the operation; the rest is the topic.

- `define-customer the freelance designer who keeps undercharging`
- `find-the-job` (then describe what you sell when asked)
- `shape-offer a guided positioning sprint`
- `package-and-position the paid community before launch`
- `package-tiers a three-tier ladder for the website offer`

If no operation is named, ask which of the five fits, using the question-it-answers column above. The operations also chain: a sharp `define-customer` feeds `find-the-job`, which feeds `shape-offer`, which `package-and-position` stress-tests. Run them in that order for a cold offer, or jump straight to the one you are stuck on. If the topic is missing, ask one or two questions to get it, then proceed. Do not over-interview; these are fast instruments.

---

## Operation 1: define-customer

**Goal:** replace "anyone who needs X" with a sharp, specific picture of one buyer, so every later choice has someone real to answer to.

### Method

1. **Name one buyer, not a market.** Pick a single person the offer is for. If you cannot picture one human, the offer is too broad to position. Give them a one-line label (role, situation, stage).
2. **Sketch the persona.** Capture the few facts that change how you would sell: their role or stage, what they are responsible for, what success looks like in their world, and what budget or authority they have. Keep it to what affects the offer; skip demographic trivia that does not.
3. **Walk the empathy map.** This is the core of the operation. For your one buyer, fill four quadrants from their point of view, not yours:
   - **See:** what is in their environment, what competitors and options they notice, what they read.
   - **Say and do:** what they say out loud about the problem, and how they actually behave (often different).
   - **Think and feel:** what worries them, what they want, what they would not admit publicly.
   - **Hear:** who and what influences them (peers, sources, voices they trust).
4. **Surface pains and gains.** From the map, pull the two or three sharpest pains (frustrations, risks, things that block them) and the two or three gains they most want (outcomes, wins, things that would make them look good).
5. **Mark guesses as guesses.** Anything you are inferring rather than know is a hypothesis to test, not a fact. Flag it so you go check it later.
6. **End with one thing to validate.** Name the single assumption most worth confirming with a real conversation before you build around it.

### Structured output

```markdown
# Customer: [one-line buyer label]

**Date:** YYYY-MM-DD

## Persona (only what affects the offer)
- **Role / stage:** [what they do, where they are]
- **Responsible for:** [what is on their plate]
- **Success looks like:** [their definition, not yours]
- **Budget / authority:** [can they actually buy?]

## Empathy map
| Quadrant | What is true for them |
|---|---|
| **See** | [environment, options, what they notice] |
| **Say & do** | [stated vs actual behavior] |
| **Think & feel** | [worries, wants, the unspoken] |
| **Hear** | [who and what influences them] |

## Sharpest pains
- [pain] [(guess) if inferred]

## Most-wanted gains
- [gain] [(guess) if inferred]

## The one thing to validate
**[The single assumption to confirm with a real conversation before building on it.]**
```

---

## Operation 2: find-the-job

**Goal:** uncover the real progress the customer is trying to make, so the offer sells the outcome they want instead of the thing you happen to make.

### Method

1. **State what you currently sell.** Write the offer as you describe it today. This is the "before"; the operation pulls it toward the buyer's intent.
2. **Find the job behind the purchase.** People hire a product to make progress in a situation. Ask: when the customer last reached for something like this, what were they actually trying to get done, and what would "done" feel like? The job is the progress, not the product.
3. **Separate the three layers of the job.** A good job statement has more than the functional task:
   - **Functional:** the practical task to accomplish.
   - **Emotional:** how they want to feel while doing it, or stop feeling.
   - **Social:** how they want to be seen by others as a result.
4. **Name the struggling moment.** What pushed them to look for a solution now? People buy when the pain of staying put beats the friction of switching. Pin the trigger.
5. **List what they would otherwise hire.** The real competition is every alternative for that job, including a spreadsheet, a workaround, a competitor, or doing nothing. Name them; this is where differentiation will have to come from.
6. **Write the job statement.** One sentence in the buyer's voice: "Help me [make this progress] so that I can [emotional or social payoff]." End by naming how this should change the offer's headline.

### Structured output

```markdown
# Job To Be Done: [the offer]

**Date:** YYYY-MM-DD

## What I sell today (the "before")
[The offer as currently described.]

## The job, in three layers
- **Functional:** [the practical task]
- **Emotional:** [how they want to feel]
- **Social:** [how they want to be seen]

## The struggling moment
[What triggered the search for a solution now.]

## What they would otherwise hire
- [alternative, including "do nothing" and "DIY workaround"]

## Job statement (buyer's voice)
> Help me [make this progress] so that I can [payoff].

## So the offer should...
**[The one change to the headline or framing this implies.]**
```

---

## Operation 3: shape-offer

**Goal:** turn a capability into an offer a specific buyer would choose, by mapping what removes their pains and delivers their gains, translating features into benefits, and pressure-testing the offer's perceived value.

### Method

1. **Restate buyer and job.** Pull in the one buyer and the job statement (from the prior operations, or capture them quickly). The offer answers to them.
2. **List your features plainly.** Write what the offer includes: deliverables, sessions, access, assets. Raw, no spin. This is the supply side.
3. **Translate every feature into a benefit.** For each feature, answer "so what, for this buyer?" until you reach a change in their situation. A feature is what it is; a benefit is what changes for them. Drop any feature that cannot be translated into a benefit they care about.
4. **Map what each part does for the buyer.** Against the buyer's pains and gains:
   - **Pain removed:** which parts of the offer remove or reduce a specific pain?
   - **Gain delivered:** which parts produce a specific gain?
   - A feature that does neither is a candidate to cut. Coverage of the sharpest pains and gains is the test of fit.
5. **Run the four-lever value check.** An offer feels more valuable when two things go up and two go down. Rate the current offer on each lever, then name one move per lever:
   - **The result they want:** how big and desirable is the result they get? (Raise it: aim at the outcome they actually want, not a smaller proxy.)
   - **How sure they are it will work for them:** (Raise it: proof, guarantees, track record, removing their risk.)
   - **How long until they see it:** how long until they feel the win? (Lower it: faster first result, quick early milestone.)
   - **What it costs them in effort:** how much work or giving-up does it take? (Lower it: do more for them, remove steps, reduce what they must change.)
6. **Recommend the shaped offer.** State the offer in one line aimed at the buyer, the single strongest reason they would choose it, and the weakest lever you still need to fix.

### Structured output

```markdown
# Shaped Offer: [working name]

**For:** [one buyer]   **Job:** [job statement, short]
**Date:** YYYY-MM-DD

## Features to benefits
| Feature (what it is) | Benefit (what changes for them) |
|---|---|
| [feature] | [the change in their situation] |

## Fit check: what each part does for them
| Offer element | Removes which pain / delivers which gain |
|---|---|
| [element] | [pain it removes or gain it makes] |
| [element to cut] | [neither -> candidate to drop] |

## Four-lever value check
| Lever | Now (1-5) | One move to improve it |
|---|---|---|
| The result they want (raise) | [1-5] | [concrete move] |
| How sure they are it will work (raise) | [1-5] | [proof / guarantee / risk removal] |
| How long until they see it (lower) | [1-5] | [faster first win] |
| What it costs them in effort (lower) | [1-5] | [remove a step / do it for them] |

## The shaped offer
**[One line, aimed at the buyer.]**

**Strongest reason to choose it:** [the one thing].
**Weakest lever still to fix:** [the gap and what would close it].
```

Offer to save a strong result to `business/content/YYYY-MM-DD_offer_<slug>.md` (or, if the offer is tied to a specific project, to `business/projects/<project>/offer.md`) so you can build copy from it.

---

## Operation 4: package-and-position

**Goal:** check that the offer holds together as a whole, by running it through the four classic marketing levers and catching where they contradict each other.

### Method

1. **Pull the offer forward.** Bring in the shaped offer and its buyer. This operation tests coherence, so it needs something concrete to test.
2. **Lay out the four levers.** Walk product, price, place, and promotion. The goal is not depth on each; it is catching a mismatch between them.
   - **Product:** what they actually get, and the promise it makes.
   - **Price:** the number and the model (one-off, retainer, tiered), and whether it signals what the product claims. Mark any external or competitor price as a guess until verified against a live source.
   - **Place:** where and how they buy it, and whether that channel fits where this buyer already looks (from the empathy map's "see" and "hear").
   - **Promotion:** the core message and where it runs, and whether it speaks the buyer's job back to them.
3. **Hunt for contradictions.** This is the point of the operation. A premium product at a budget price, sold where the buyer never looks, promoted on features instead of the job: each is a coherence break. Name every one you find.
4. **Rate overall coherence.** One line: do the four levers tell one consistent story, or pull in different directions?
5. **Name the one fix.** The single change that most improves coherence. One real fix beats four aspirational ones.

### Structured output

```markdown
# Package & Position: [the offer]

**For:** [one buyer]
**Date:** YYYY-MM-DD

## The four levers
| Lever | Current choice | Fits the buyer & the offer? |
|---|---|---|
| **Product** | [what they get + the promise] | [yes / mismatch: ...] |
| **Price** | [number + model] [(guess) if external] | [yes / mismatch: ...] |
| **Place** | [where they buy] | [yes / mismatch: ...] |
| **Promotion** | [core message + channel] | [yes / mismatch: ...] |

## Contradictions found
- [where two levers pull against each other]

## Coherence
[One line: one story, or pulling apart?]

## The one fix
**[The single change that most improves coherence.]**
```

---

## Operation 5: package-tiers

**Goal:** turn a shaped offer into a three-tier value ladder (a Good / Better / Best the buyer picks one level of), so a proposal offers a clear choice of engagement depth instead of an à-la-carte menu.

### Method

1. **Name the three tiers.** Default to Good / Better / Best, or use your own ladder (Silver / Gold / Platinum, Starter / Growth / Partner). The names should signal a value progression the buyer reads instantly.
2. **Set each tier's job and shape:**
   - **Entry (lowest):** the minimum genuinely worth doing, delivered well. One fixed bundle, static (no within-tier choices), usually one-time. For the cost-sensitive buyer who needs to start somewhere real.
   - **Middle (where you steer most buyers):** the core of what they need plus one element that makes the value obvious, with a light recurring layer so the work stays maintained. A defined core plus two or three optional dials. The default recommendation.
   - **Top:** the full engagement, scoped bespoke (often gated on extra discovery), with full recurring. The "we run and grow this with you" tier.
3. **Scale flexibility with the tier.** None at entry (simplicity is the product), a few curated dials in the middle, fully bespoke at the top. This gives real choice where it helps without a nine-option menu.
4. **Decide recurring per tier.** None at entry, some in the middle (maintenance plus a monthly or quarterly analysis-and-recommendations cadence, so it earns its fee), full at the top. Recurring should carry an analysis component, never bare upkeep.
5. **Hold prices as the operator's to set.** Anchor the entry tier if the operator has a number; leave the middle and top as figures the operator confirms. NEVER invent a price or a band for the operator's real offer. If an example is needed to show the shape, use an invented business (for instance a made-up bakery) and amounts that are plainly made up, never numbers that look like a real firm's price list.
6. **Set the guarantee posture and the anchor.** A "we deliver the work and the clarity; you execute" posture fits a consultative offer. Present to anchor on the middle tier: the entry is the approachable floor, the top is the premium anchor that makes the middle feel right.

### Structured output

```markdown
# Tier ladder: [offer / program name]

**Date:** YYYY-MM-DD
**Anchor on:** [the middle tier]   **Guarantee:** [posture]

| | [Entry tier] | [Middle tier] | [Top tier] |
|---|---|---|---|
| **For** | [the cost-sensitive start] | [most buyers] | [the full partnership] |
| **Shape** | one fixed bundle, static | core + 2-3 dials | bespoke (discovery-gated) |
| **Includes** | [the minimum worth doing] | [entry + core builds + a wow element] | [everything + marquee builds] |
| **Recurring** | none | some (maintenance + analysis) | full (reporting + optimization) |
| **Price** | [CUSTOMIZE: anchor, if set] | [CUSTOMIZE: operator confirms] | [CUSTOMIZE: operator confirms] |
```

Offer to save to `business/offers/tiers.md`, which `proposal-builder` reads to build the proposal's Tier options. Keep one standing ladder per offer line, refined over time.

---

## Quality bar (all operations)

Before showing the output, check:

- [ ] The output ends in an action or a recommendation, not just analysis.
- [ ] Features were translated into benefits in the buyer's terms, never left as raw features (shape-offer).
- [ ] Anything inferred about the buyer or an external price is marked as a guess.
- [ ] The output speaks from the buyer's point of view, not the seller's.
- [ ] Default lenses and prompts were treated as editable, not as the right answer.
- [ ] No AI clichés in the prose (delve, tapestry, realm, unleash, seamless, robust).

## Notes

- These are fast instruments. If an operation is taking more than a handful of questions to set up, simplify it rather than deepen it.
- The operations chain, but each stands alone. If you only have ten minutes, `define-customer` or `find-the-job` alone will sharpen most offers.
- The four levers in `shape-offer` are a lens for spotting the weakest part of an offer, not a scoreboard. A "3" you can raise is worth more than a "5" you cannot explain.
- Any price you quote for a competitor or platform is dynamic data. Verify it against a live source before it reaches a buyer; do not trust a number from memory or an old note.

## Inspired by

These operations operationalize well-established thinking tools into repeatable worksheets. The ideas are not original to this project; the contribution is turning them into instruments you can run in seconds. Credit where it is due:

- **define-customer** draws on customer personas (a long-standing marketing and UX practice) and the Empathy Map (Dave Gray / XPLANE).
- **find-the-job** draws on Jobs To Be Done, the theory that people hire products to make progress, associated with Clayton Christensen and with Tony Ulwick's outcome-driven work.
- **shape-offer** draws on the Value Proposition Canvas (Alexander Osterwalder / Strategyzer) for the pains-and-gains mapping (the canvas calls the offer's side "pain relievers" and "gain creators"), the long-standing features-versus-benefits distinction in selling, and Alex Hormozi's "$100M Offers," whose value equation names the four levers (the dream outcome, perceived likelihood of success, time delay, and effort and sacrifice). This skill describes those levers in its own words in the steps and tables.
- **package-and-position** draws on the 4Ps of the marketing mix (E. Jerome McCarthy).

For the full list of what this project builds on, see `ATTRIBUTIONS.md` at the repo root. Listing a source here does not imply its author endorses this project.
