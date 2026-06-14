# AI Content Authenticity Checklist (Universal)

The single canonical source for the cliche word banks and structural editing rules the `content-authenticity` skill reads at runtime. The Tier-0/1/2/3/R word banks and structural rules apply across all brands. Brand-specific pillars, affirmative checks, and words-to-use/avoid live in each brand's voice doc (`business/brand/voice.md`, or a per-brand doc).

---

## Purpose

Ensure all content is:
- **Authentic** -- Sounds human, relatable, avoids robotic phrasing
- **On-Brand** -- Aligns with the loaded brand voice doc
- **Accurate** -- Factually correct and reliable
- **Engaging** -- Connects with the intended audience per the brand's persona

---

## Core Principle

> AI is an Assistant, Not the Author. Treat AI-generated text as a first draft. You own the final output.

---

## Cliche Banks

### Tier-0: High-Risk Detection Words (Critical)

These terms are primary signals used by AI detection systems and human readers. They are statistical anomalies in human speech but extremely common in LLM output.

| Word | Safer Alternative | Why It's Flagged |
|------|-------------------|------------------|
| delve | explore, look at, dig into | 10x more common in LLM output than human writing |
| augment | improve, boost, add to | Corporate filler word over-indexed in training data |
| facilitate | help, make easier, enable | Academic tone that signals machine generation |
| landscape (metaphor) | market, space, situation | Abstract metaphor that creates distance |
| moreover | also, and, plus | Academic transition rarely used in conversation |
| furthermore | also, and, what's more | Same - screams "essay not human" |
| in conclusion | so, bottom line, the takeaway | Template closing that triggers detection |
| it is worth noting | note that, one thing | Formal hedging pattern |
| transformative | big, significant, major | Over-hyped corporate speak |
| underscore | highlight, show, emphasize | Academic verb pattern |

### Tier-1: Strictly Avoid

These are strong signals of AI writing. **Search and replace or delete.**

| Word/Phrase | Word/Phrase | Word/Phrase |
|-------------|-------------|-------------|
| delve / dive into | tapestry | realm |
| unleash / unlock / unveil | game-changer | in today's fast-paced world |
| in the ever-evolving landscape | it is crucial to | play a significant role |
| look no further | unique blend | embark on a journey |
| plethora / myriad | synergy / synergistic | revolutionary / cutting-edge |
| unprecedented / unparalleled | seamless experience | paradigm shift |
| empower / empowering | groundbreaking | enthusiastic greetings ("Hey there, savvy entrepreneurs!") |
| embark | align (as verb) | nuanced |

### Tier-2: Use With Caution

Flag for review if term appears **more than twice per 500 words.**

| Word/Phrase | Word/Phrase | Word/Phrase |
|-------------|-------------|-------------|
| seamless | leverage | harness |
| facilitate | utilize | robust |
| pivotal | landscape (metaphor) | foster |
| elevate | showcase | ensure |
| testament to | furthermore / moreover | additionally / consequently |
| thus / indeed | in conclusion / in summary | it is important to note |

### Tier-3: Academic Transitions (Avoid in Social)

These formal transitions are acceptable in long-form blog content but flag as AI in social media:

| Avoid in Social | Use Instead |
|-----------------|-------------|
| Moreover | Also, And, Plus |
| Furthermore | And, What's more |
| Additionally | Also, On top of that |
| Consequently | So, As a result |
| Nevertheless | But, Still, Even so |
| In conclusion | So, Bottom line |

---

## Tier-R: Readability Layer

The Tier-R layer pairs reading-level calibration per content type (lookup at `.claude/skills/content-authenticity/references/readability-targets.md`) with two additional word banks that the `content-authenticity` skill flags during QC.

The grade-level matrix lives in the readability-targets.md reference. The word banks live below.

### Tier-R Bank 1: Universal Editorial Jargon (GOV.UK + plainlanguage.gov sourced)

These words come out regardless of brand or content type. The source is the GOV.UK Service Manual "Words not to use" page plus the US plainlanguage.gov guidelines. Each row: the word, why it's flagged, the plain alternative.

| Word / phrase | Why flagged | Plain alternative |
|---|---|---|
| advancing | Abstract; doesn't name the specific action | State the specific action |
| collaborate | Overly formal synonym for an everyday action | working with |
| combatting | Aggressive metaphor; usually abstract | stopping, preventing |
| dialogue (as verb) | Overly formal noun used as a verb | spoke to, discussion, talk |
| drive / driven by | Overused metaphor; only vehicles can literally drive | caused by, because of |
| due to (as causation) | Should refer to debt or scheduled time, not causation | because of |
| empower | Abstract corporate speak unless discussing psychological inspiration | allow, give permission |
| facilitate | Fails to describe the actual action taken | help, run, provide, enable, simplify |
| foster (as metaphor) | Metaphorical abstraction; literal use only refers to looking after a child | encourage, help, look after |
| going forward | Redundant corporate cliché; adds no information | from now, from [date] |
| impact (as verb) | Should describe literal physical collision only | have an effect on, influence |
| incentivise / disincentivise | Clunky multi-syllable jargon | encourage, motivate, discourage |
| initiate / commence | Unnecessary formalism | start, begin |
| key (as adjective) | Inaccurate descriptor; "key" is a physical thing | important, significant, critical |
| land (as verb) | Confusing metaphor unless referring to aircraft or earth | achieve |
| leverage | Misused business jargon unless used in strict financial sense | influence, use |
| liaise | Overly formal | work with, talk to |
| one-stop shop | Outdated cliché; fails to specify what's provided | state exactly what the service provides |
| reach out | Multiple meanings cause friction, especially for non-native readers | contact, email, call |
| streamline | Metaphorical abstraction; non-uniform interpretation across readers | simplify, reduce, remove administration |
| tackle | Should only refer to rugby / football | stop, solve, deal with |
| transforming | Vague marketing jargon; doesn't explain the actual change | explain exactly what is changing |
| utilise | Strictly means using something for other-than-intended purpose; nearly always misused | use |
| robust (outside stats / engineering) | Abstract unless referring to statistical estimates or sturdy physical object | well thought out, comprehensive |

**Universal scope:** these flags fire on every content type. The content-authenticity skill emits a REVISION-RECOMMENDED verdict when the count per 1,000 words exceeds the row's jargon-limit threshold per `readability-targets.md`.

### Tier-R Bank 2: Engineering-Metaphor Decoration

These words are NOT enumerated in canonical primary sources, but they have the same shape as the Tier-R Bank 1 words: engineering or financial terms used as editorial decoration in business contexts. The bank lives here as a recognized class but is **OFF by default** in the content-authenticity script (`measure_readability.py`). Operators enable it per-piece via `--enable-bank-2`.

Why this bank exists: writing about technical systems tends to overuse these words. The LLM reads instructions written at that density and reproduces the vocabulary. Flagging the words breaks the loop.

| Word / phrase | When it's load-bearing (KEEP) | When it's decoration (CUT) | Plain alternative |
|---|---|---|---|
| load-bearing | Engineering / structural-engineering context; the term IS the term-being-discussed in discrimination criteria | "The load-bearing argument is..." (decoration) | main, central, the one that matters |
| substrate | Materials science / biology / database "substrate" | "The substrate of the platform is..." (decoration) | foundation, base |
| compounding | Finance / interest-rate compounding | "Compounding lessons over time" (decoration) | adding up over time, stacking |
| downstream (as metaphor) | Water-systems / hardware-pipeline literal | "Downstream consequences" (decoration) | later, after, in the next step |
| cascade (as metaphor) | CSS / waterfall systems / cascading failures in distributed systems | "A cascade of decisions" (decoration) | spread, propagate, knock-on |
| lens (as metaphor) | Optical / photographic / camera literal | "Through the lens of brand voice" (decoration) | view, angle, perspective |
| anchor (as metaphor) | Maritime / HTML-anchor / glossary-anchor literal | "This anchors the reader" (decoration) | ties to, grounds in, points back to |
| predicated on | Formal logic discussion of predicates | "Our approach is predicated on..." (decoration) | depends on, needs, rests on |
| trace to | Debugging / code-tracing literal | "These claims trace to a 2023 paper" (decoration) | come from, rely on |
| drift (as metaphor) | Boat / wind / numerical-drift in measurement | "Voice drift over time" (decoration) | shift, change over time |
| conflate | Strict logical-fallacy context | "The team conflated two issues" (decoration -- almost always) | mix up, confuse, treat as the same |
| codify (when not referring to actual code) | Software / legal-code literal | "We codified the rule" (decoration) | write down, set the rule, establish |

**Discrimination test:** if removing the word and substituting plain English keeps the sentence's operational truth, the word was decoration. If removal loses real engineering, medical, or legal precision, the word was load-bearing -- keep it.

### How Tier-R interacts with Tier-0/1/2

- **Tier-0** catches the high-risk AI-detection words (delve, augment, facilitate, etc.). Universal.
- **Tier-1** catches the traditional cliché terms (tapestry, realm, unleash, leverage, etc.). Universal.
- **Tier-2** catches over-used Tier-2 terms when density exceeds threshold (seamless, harness, robust, etc.). Density-conditional.
- **Tier-3** catches academic transitions in social contexts (Moreover, Furthermore, In conclusion). Content-type-conditional.
- **Tier-R** catches grade-level violations + universal editorial jargon + (optionally) engineering-metaphor decoration. Per-content-type-calibrated.

There is intentional overlap. `leverage` appears in both Tier-1 and Tier-R Bank 1. `facilitate` appears in both Tier-0 and Tier-R Bank 1. The deduplication happens at QC-report time -- the skill flags each word once with the strictest applicable rule. The overlap exists because the underlying source guidance from GOV.UK / plainlanguage.gov repeats the same words.

### Operator quick-reference for using Tier-R during content authoring

1. **Before drafting:** read the row for your content type in `readability-targets.md`. Target the grade band.
2. **While drafting:** when you reach for a word from Bank 1 or Bank 2, ask whether plain English keeps the sentence's truth. If yes, use plain English.
3. **After drafting:** run the content-authenticity skill. The Tier-R verdict appears in the QC report alongside Tier-0/1/2 and Tier-S findings.

The "before drafting" step matters more than the "after drafting" check. The LLM matches the register of the instructions it receives. If you brief the LLM at the right grade level with the right vocabulary constraints, the draft lands close to the target on first pass.

---

## Editing Checklist

### 1. Vocabulary & Phrasing

- [ ] Searched for and removed Tier-1 cliches
- [ ] Flagged overused Tier-2 terms
- [ ] Eliminated filler phrases ("the reason is because...")
- [ ] Removed formal hedging ("it is important to note that...")

### 2. Tone & Voice

- [ ] Matches the loaded brand voice doc's pillars / identity markers
- [ ] Uses contractions naturally (it's, you're, we're)
- [ ] Has genuine enthusiasm and empathy
- [ ] No forced poeticism ("symphony of data", "treasure trove")

### 3. Structure & Flow

- [ ] Varied sentence lengths (not monotonous)
- [ ] No more than 2 paragraphs start with same phrase
- [ ] Rewrote predictable openings ("In the world of...")
- [ ] Replaced formal transitions (Moreover, Furthermore) with simpler ones (Also, And, But, So)

### 4. Punctuation Micro-Rules

- [ ] No en dashes or em dashes in authored prose -- use commas, periods, or restructure the sentence
- [ ] No semicolons - use periods instead
- [ ] Minimal parentheses and colons

**Scope & exemptions (em-dash / en-dash ban):** The ban targets em-dashes and en-dashes that you AUTHOR AS PUNCTUATION in audience-facing prose. Three classes are exempt and must never be altered: (1) verbatim quoted external material -- never alter a quote; (2) titles of works, product names, or proper nouns as officially published; (3) code spans / code blocks / CLI flags / file paths / URLs -- `--` inside backticks is not a dash. One safe substitution: numeric or date ranges written with an en-dash (2011-2019) replace with a plain hyphen, never a comma. For full per-instance discrimination criteria and the brand em-dash policy, see `.claude/skills/content-authenticity/SKILL.md` Discrimination 2.

### 5. Clarity & Specificity

- [ ] Less than 15% passive voice
- [ ] Replaced generalizations with concrete examples
- [ ] Added relatable anecdotes or micro-case studies

### 6. Accuracy & Fact-Checking

- [ ] Verified ALL factual claims (statistics, dates, names, technical details)
- [ ] Checked for AI "hallucinations" (plausible but incorrect info)
- [ ] Confirmed tool features, pricing, and trends are current

### 7. Human Signal Injection

After removing AI markers, **ADD these human signals:**

- [ ] At least one personal opinion or perspective ("I think...", "In my experience...")
- [ ] One specific (non-round) number or data point (37% not "about 40%")
- [ ] A conversational transition ("Look," "Here's the thing," "So," "But")
- [ ] A moment of vulnerability or uncertainty (optional - "I'm still figuring this out...")
- [ ] Platform-appropriate imperfection level (casual OK in social, more polished for blog)

### 8. Over-Polish Warning

Flag content that may be **TOO polished** (polish reads as synthetic):

**Warning Signs:**
- [ ] Every sentence is approximately the same length
- [ ] No contractions used anywhere
- [ ] Zero informal language or colloquialisms
- [ ] Perfect parallel structure throughout
- [ ] Lacks any first-person perspective
- [ ] Balanced to the point of saying nothing ("on one hand... on the other hand...")

**If 3+ warning signs:** Intentionally add rough edges - a strong opinion, informal phrasing, or imperfect moment.

---

## Platform-Specific Detection Risks

Different platforms have different authenticity sensitivity:

| Platform | Detection Sensitivity | What Audiences Notice |
|----------|----------------------|----------------------|
| LinkedIn | HIGH | Broetry fatigue, engagement bait, generic thought leadership |
| Twitter/X | VERY HIGH | Academic transitions, perfect polish, hedged opinions |
| TikTok | MEDIUM | Over-produced feel, scripted delivery, generic hooks |
| Instagram | MEDIUM | Caption length mismatch, hashtag stuffing, template captions |
| Blog | LOWER | Tier-0/1 words are still flagged but audiences more forgiving |
| Email | LOWER | Personal tone expected anyway |

---

## Editing Workflow

```
1. Generate AI Draft
   - Use the brand's voice doc as the system prompt, with specific topic inputs

2. Initial Human Review
   - Apply checklist for major tone, structure, accuracy, cliche issues
   - Search for Tier-0 detection words (delve, augment, facilitate, etc.)

3. Substantive Edit & Rewrite
   - Actively rewrite 20-30% of content
   - Add specific examples and insights
   - Infuse the loaded brand's voice (pillars from the brand voice doc)

4. Human Signal Injection
   - Add personal perspective or opinion
   - Include specific (non-round) numbers
   - Add conversational transitions
   - Check for over-polish warning signs

5. Read Aloud Test
   - Catch awkward phrasing
   - Ensure conversational rhythm

6. Final Proofread
   - Grammar, spelling, punctuation
   - Formatting for target platform

7. (Optional) AI Detection Check
   - Use as indicator, not final judge
   - If flagged, add more human signals rather than just removing words
```

---

## Quick QC Questions

Before finalizing any content, ask:

1. Would a real person say this out loud?
2. Does it sound like the brand voice doc, not a distant generic expert?
3. Are there any words from the Tier-0 or Tier-1 cliche bank?
4. Is every fact verifiable?
5. Does it provide a clear "quick win" or action step?
6. **Human Premium:** Is there at least one personal perspective, specific number, or informal moment?
7. **Over-Polish Check:** Is it too perfect? Too balanced? Does every sentence sound the same?

---

## Cliche-to-Human Rewrites

| AI-ish Draft | Humanized Rewrite |
|--------------|-------------------|
| "In today's fast-paced world, businesses must leverage robust tools to achieve success." | "Running a business can feel chaotic. The right tool helps you find calm by trimming hours off your week." |
| "This guide will delve into a plethora of strategies designed to unlock your potential." | "This guide gives you five clear strategies you can use today to get better results." |
| "Our platform offers a unique blend of synergistic features for a seamless experience." | "Use this to shave two hours off your invoicing this week. No coding needed." |
