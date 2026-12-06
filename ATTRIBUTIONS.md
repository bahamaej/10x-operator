# Attributions

10x-operator stands on a lot of prior thinking. This file credits the frameworks, methods, and ideas the system draws on.

A few honest notes up front:

- None of the third-party frameworks below are original to this project. Where a skill operationalizes one of them, the contribution is the implementation (turning a good idea into a repeatable tool you can run inside your operating system), not the idea itself.
- Everything here is referenced and described in original wording. This project does not reproduce the text, diagrams, or training material of any source. To go deep on any of these, read the originals; they are worth it.
- Listing a source here does not imply its author endorses, sponsors, or is affiliated with this project. These are one-directional credits.
- This file credits ideas and frameworks. The `10x-operator` name itself is covered separately in `TRADEMARK.md`.

## The methodology

**The four levels** (chatbot, assistant, workspace, operating system) are this project's own framing (`docs/methodology.md`). They are the spine the first hour is organized around.

## Decision toolkit (`packs/thinking/decision-toolkit/`)

- **Weighted decision matrices** come from multi-criteria decision analysis, a long-standing practice in decision science.
- **One-way and two-way door decisions** (the reversible-versus-irreversible distinction): Jeff Bezos, in Amazon shareholder letters.
- **The Eisenhower matrix** (urgent versus important): attributed to Dwight D. Eisenhower, popularized by Stephen R. Covey in "The 7 Habits of Highly Effective People."
- **The premortem**: Gary Klein, "Performing a Project Premortem," Harvard Business Review, 2007. The same technique appears as a risk step in `packs/planning/new-prd/`, `packs/planning/strategy-read/` and `.claude/skills/interview/`.
- **The Pareto principle** (the "vital few," often phrased as 80/20): Vilfredo Pareto, developed into a management tool by Joseph M. Juran.

## Business canvas (`.claude/skills/business-canvas/`)

- **The lean canvas**, the one-page, nine-box business model format this skill interviews toward, is Ash Maurya's adaptation, introduced in his book "Running Lean."
- That format is itself an adaptation of **the Business Model Canvas**, created by Alexander Osterwalder and Yves Pigneur (Strategyzer) and introduced in "Business Model Generation."

The skill is named generically and describes both formats in its own words; it reproduces neither their text nor their diagrams, and claims authorship of neither idea.

## Positioning (`.claude/skills/positioning/`)

- **The discipline of positioning**, the idea that you win by owning a clear place in the customer's mind rather than by being better at everything, was popularized by Al Ries and Jack Trout in "Positioning: The Battle for Your Mind."

The skill is named generically and describes the idea in its own words; it claims authorship of neither the concept nor their text.

## Customer profile (`.claude/skills/customer-profile/`)

- This skill draws on Jobs To Be Done and on customer personas. Both are credited under offer-builder below, so it adds no new source.

## Brand voice (`.claude/skills/brand-voice/`)

- A brand voice guide, also called a tone-of-voice guide, is standard practice in content strategy. It has no single owner and no source is credited.

## Library skills (`packs/thinking/` and `packs/revenue/`)

Each library skill credits the frameworks it draws on in its own "Inspired by" section; this is the consolidated list. The thinking skills live in `packs/thinking/` and the revenue skills in `packs/revenue/`. None of these frameworks are original to this project. Each skill describes them in original wording and never claims authorship of an idea it did not originate.

### problem-solver

- The "five whys" technique (Sakichi Toyoda, developed within the Toyota Production System).
- The fishbone, or Ishikawa, cause-and-effect diagram (Kaoru Ishikawa).
- Occam's razor, the preference for the simplest sufficient explanation (attributed to William of Ockham).
- First-principles reasoning (a long-standing mode of analysis traceable to Aristotle).
- Inversion in decision-making (popularized by Charlie Munger, from Carl Jacobi's "invert, always invert").
- Divide and conquer, the general principle of breaking a problem into independently solvable parts.
- The Phoenix Checklist, a published problem-interrogation question list.

### offer-builder

- Customer personas (a long-standing marketing and UX practice).
- The Empathy Map (Dave Gray / XPLANE).
- Jobs To Be Done (associated with Clayton Christensen and with Tony Ulwick's outcome-driven work).
- The Value Proposition Canvas (Alexander Osterwalder / Strategyzer).
- The features-versus-benefits distinction in selling (long-standing).
- The value-equation way of thinking about offers, and the "grand slam offer" idea (Alex Hormozi, "$100M Offers").
- The 4Ps of the marketing mix (E. Jerome McCarthy).

The value-equation lever names in shape-offer are a close echo of Hormozi's. Read his book for the original.

### validate-it

- The riskiest-assumption-test framing (associated with David Bland's assumptions mapping and the lean experimentation community).
- The scientific method (long-standing).
- The minimum viable product and prototype idea (the MVP term associated with Frank Robinson, popularized by Eric Ries and Steve Blank).
- The Lean Startup and its build-measure-learn loop (Eric Ries), with customer-development thinking (Steve Blank).
- A/B, or split, testing (a standard experimentation practice).

### systems-thinker

- Systems thinking and the stocks, flows, and feedback-loop model (Donella Meadows, "Thinking in Systems").
- Leverage points, the places to intervene in a system (Donella Meadows).
- The systems-over-goals framing (popularized by Scott Adams).
- Compounding, as a general principle.
- Second-order thinking (popularized in investing and decision-making by Howard Marks and Ray Dalio).
- Goodhart's Law (Charles Goodhart, sharpened into its common form by Marilyn Strathern).

### focus-system

- Deep work (Cal Newport).
- The Pomodoro Technique, working in fixed timed intervals (Francesco Cirillo).
- Parkinson's Law, that work expands to fill the time available (Cyril Northcote Parkinson).
- The habit loop of cue, routine, and reward (Charles Duhigg, "The Power of Habit," with related work by James Clear and BJ Fogg).
- Lowering the activation energy needed to start a behavior (popularized by Shawn Achor).
- Temptation bundling (Katherine Milkman).
- The pre-commitment device, also called a Ulysses pact (a long-standing idea named for Ulysses, that is Odysseus).

### persuade-it

- The Minto Pyramid Principle and the SCQA pattern (Barbara Minto).
- The rule of three (a long-standing rhetorical pattern).
- Classical rhetoric and its three appeals, ethos, pathos, and logos (Aristotle).
- The Golden Circle, the start-with-why framing (Simon Sinek).
- Framing effects in judgment and decision-making (Amos Tversky and Daniel Kahneman).
- The six principles of influence (Robert Cialdini, "Influence").
- The challenger selling approach to teaching, tailoring, and taking control of a sale (Matthew Dixon and Brent Adamson, "The Challenger Sale," CEB, now Gartner).

### negotiate-it

- The best alternative to a negotiated agreement (BATNA), from Roger Fisher and William Ury's "Getting to Yes" and the Harvard Negotiation Project, and the zone of possible agreement (ZOPA), a standard concept in negotiation analysis.
- Cost-benefit analysis (a standard method from economics).
- Anchoring (studied by Amos Tversky and Daniel Kahneman).
- Loss aversion, central to prospect theory (Daniel Kahneman and Amos Tversky).

### bias-check

- Confirmation bias, the availability heuristic, and anchoring (the judgment-under-uncertainty work of Amos Tversky and Daniel Kahneman).
- The sunk-cost fallacy (a well-established finding in behavioral economics).
- The halo effect (first described by the psychologist Edward Thorndike).
- The two-system, fast-and-slow account of judgment (Daniel Kahneman, "Thinking, Fast and Slow").
- "The map is not the territory" (Alfred Korzybski).
- Black-box thinking (Matthew Syed).

### learn-it

- The deconstruct, select, sequence, and stake approach to fast skill acquisition (Tim Ferriss, "The 4-Hour Chef").
- Deliberate practice (researched and named by Anders Ericsson).
- The focused-versus-diffuse modes of thinking (popularized by Barbara Oakley).
- The spacing effect (rooted in Hermann Ebbinghaus's work on forgetting) and the box-based review method named for Sebastian Leitner.
- The explain-it-simply technique named for the physicist Richard Feynman.

### call-feedback

- Consultative-selling discovery practice (Mack Hanan, "Consultative Selling").
- Question-led discovery (Neil Rackham, "SPIN Selling"). Listing a source does not imply endorsement.

### lead-qualification

- Speed-to-lead, the practice of answering inbound leads quickly (common in sales operations).
- Giving value before asking, a long-standing relationship-selling practice.

### pipeline-review

- Routine CRM hygiene checks (stale deals, missing next steps, stage progress). These are common sales-operations practice, not a single named framework.

### proposal-builder

- Diagnosis-before-prescription, from consultative and solution-selling practice.
- The features-versus-benefits distinction in selling (long-standing sales practice).

### contract-drafter

- The standard professional-services engagement-letter and statement-of-work structure (parties, scope, timeline, fees, payment, intellectual property, confidentiality, termination). No legal authority is claimed and the skill is not a substitute for an attorney.

## Not shipped in 1.0

These third-party sources were used or studied in the system this kit grew out of. No file from them is in this release, so none is credited above as a source of shipped text.

- **agent-browser**, the command-line browser tool from Vercel Labs (Apache-2.0). Its skill is not in 1.0. If it ships later, the tool will be credited and not bundled.
- **taste-skill**, a published catalogue of design tells (MIT-licensed). Not installed and not shipped. Some design checks in the source system were written after reading it.
- **impeccable**, a visual lint detector (Apache-2.0). Not shipped. A future design pack would credit it.
- **Remotion**, a video library with its own license terms. Not shipped.
- **codex-plugin-cc**, OpenAI's Codex plugin for Claude Code. Not shipped. A cross-model review skill is not in 1.0.
- **The `/last30days` research plugin.** Not shipped.
- **Published coaching methods** behind the source system's business-coaching skill. Not shipped.

## How to read this

If you see an idea here you like, the strongest move is to read the original source and then look at how the skill turns it into something you can run. The skill is not a replacement for the source. It is a way to put the source to work without rebuilding the thinking from scratch every time.
