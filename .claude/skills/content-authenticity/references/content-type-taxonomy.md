# Content Type Taxonomy

Reference table for the `content-authenticity` skill's Step 3 (load content-type structural rules). Identifies what type a piece of content is, maps the type to its rule sources, and specifies the type-conditional modifiers the skill applies on top of the brand-voice override values from `brand-voice-routing.md`.

Like brand-voice-routing, this file is a lookup, not a tutorial.

## 1. Content Type Detection

Apply rules in order. First match wins. A piece may match multiple types -- section 5 handles composite content.

| Priority | Rule | Result |
|---|---|---|
| 1 | Operator explicitly stated the content type | Use stated type |
| 2 | Frontmatter `content_type:` field is set | Use frontmatter value |
| 3 | `.html` with multi-page / PDF-render structure | Type = `multi-page-dossier` |
| 4 | `.html` with deck-class structure (slide divs, deck CSS) | Type = `deck` |
| 5 | Filename / path signals a client communication (`proposal_`, `kickoff_`, `status_`, `scope-`, `sow_`) | Subtype-resolved per prefix: `client-proposal`, `client-kickoff`, `client-status-update`, `client-scope-doc`, `client-sow`. Suffix `_email.md` refines to `client-email`. If indeterminate -> `client-communication` and ASK. |
| 6 | Filename prefix `x-` OR frontmatter `platform: x` OR numbered-thread body (`T1.`, `T2.`) | Type = `x-content` (subtype `x-post`, `x-thread`, `x-long-form-article` -- disambiguate by length: <280 chars = post; multi-post numbered = thread; >2000 chars single = long-form-article) |
| 7 | Filename prefix `linkedin-` OR frontmatter `platform: linkedin` | Type = `linkedin-content` (subtype `linkedin-feed`, `linkedin-long-form`, `linkedin-carousel` -- by length + structure) |
| 8 | Filename prefix `newsletter-` / `email-` / `sequence-` OR frontmatter `platform: email` | Type = `email` (subtype `newsletter`, `sequence`, `direct`) |
| 9 | Frontmatter `platform: blog` OR filename prefix `blog-` | Type = `blog-post` |
| 10 | Path / filename signals a build artifact (`*-dossier-*`, `excerpt-`, `lab-note-`) | Subtype `build-dossier`, `build-excerpt`, or `lab-note`. If indeterminate -> ASK. |
| 11 | Filename prefix `lead-magnet-` OR frontmatter `content_type: lead-magnet` | Type = `lead-magnet` |
| 12 | Path / filename signals a founder/about bio | Type = `founder-bio` |
| 13 | Instructional module structure | Type = `pathway-content` (subtype `pathway-lesson`, `pathway-exercise`, `pathway-assessment`) |
| 14 | None of the above resolve | ASK the operator. The type drives which rule sources load. |

Record the resolved content type and the detection rule that fired alongside the brand metadata at the top of the QC report.

## 2. Content Type -> Rule Source Mapping

Each row lists the rule sources to load at Step 3 and the platform sensitivity. The brand voice doc (`business/brand/voice.md` or your per-brand doc) loads for every type.

| Content type | Rule sources | Platform sensitivity |
|---|---|---|
| `multi-page-dossier` | brand voice doc, em-dash discipline (per-page hard cap), per-page composition review | HIGH (client-facing PDF; first-impression artifact) |
| `deck` | brand voice doc, deck conventions, composition discipline | HIGH (presentation context) |
| `client-proposal` | brand voice doc, no-double-dash rule, no-claim-without-signed-agreement rule | VERY HIGH (commercial-decision-influencing) |
| `client-email` | brand voice doc, no-double-dash rule, per-email contraction floor | VERY HIGH (relational stake; subject-line zero-tolerance for AI-tells) |
| `client-kickoff` / `client-status-update` / `client-scope-doc` / `client-sow` | brand voice doc, no-double-dash rule, no-claim-without-signed-agreement rule | VERY HIGH |
| `client-communication` (generic) | brand voice doc, no-double-dash rule | VERY HIGH. Resolve to a specific subtype before final verdict -- ASK if indeterminate. |
| `x-post` / `x-thread` / `x-long-form-article` | brand voice doc, platform algorithm awareness | VERY HIGH (X ranking actively detects AI patterns) |
| `linkedin-feed` / `linkedin-long-form` / `linkedin-carousel` | brand voice doc, template-opener awareness | HIGH (LinkedIn ranking flags template content) |
| `newsletter` / `sequence` / `direct` (email) | brand voice doc, email-specific contraction rule | MEDIUM-HIGH (private inbox = lower AI-detection but high relational stake) |
| `blog-post` | brand voice doc | MEDIUM (long-form tolerates more varied register) |
| `build-dossier` | brand voice doc, composition discipline | HIGH (feeds proposals + content + portfolio) |
| `build-excerpt` / `lab-note` | brand voice doc | MEDIUM (internal-leaning; high precision bar) |
| `founder-bio` | brand voice doc | HIGH (foundational reference; mistakes propagate everywhere) |
| `lead-magnet` | brand voice doc, prose-vs-fabricated-numbers discipline | HIGH (distributed externally; brand-positioning artifact) |
| `pathway-lesson` / `pathway-exercise` / `pathway-assessment` | brand voice doc | MEDIUM (instructional content tolerates plainer register) |

When a type matches multiple subtypes, see section 5 for composition rules.

## 3. Per-Type Structural Modifiers

Per-type adjustments that refine the brand-voice override values. Apply these AFTER loading brand defaults.

### 3.1 X content (any subtype)

- **Platform sensitivity:** VERY HIGH. Treat every measurable AI-tell as a higher-weight finding.
- **Em-dash floor:** zero across all X subtypes. NO em-dashes in single tweets or thread posts.
- **Contraction aggregation:** thread-level for `x-thread`; article-total for `x-long-form-article`; per-post for individual `x-post`.
- **Structural anti-patterns:** thread posts that fail to deliver on the opener's promise; threads that read as bullet-point lists with no narrative arc; reply-bait closers ("What do you think?").

### 3.2 LinkedIn content (any subtype)

- **Platform sensitivity:** HIGH. LinkedIn ranking flags template-formula openers and generic engagement patterns.
- **Em-dash floor:** zero in feed posts; light density in long-form articles with per-instance discrimination.
- **Contraction:** per-post for feed; piece-total for long-form; per-slide for carousel.
- **Template-opener formulas:** the opener formulas flagged in the script (`"I'm humbled to share..."`, `"Excited to announce..."`, `"Grateful to have..."`) are zero-tolerance at the LinkedIn surface.

### 3.3 Client communication -- base rules (all subtypes inherit)

- **Platform sensitivity:** VERY HIGH. Relational stake outweighs algorithmic stake.
- **Double-hyphen floor:** zero. Convert all `--` to em-dash, then apply the brand em-dash policy.
- **Em-dash policy:** strictly per brand value.
- **Engagement claims:** never cite an engagement as "active" / "current" / "ongoing" unless the agreement is signed. Discovery / proposal-stage engagements do not meet the bar. Flag every active-engagement claim for operator confirmation.

#### 3.3.1 `client-email` subtype modifiers

- **Contraction aggregation:** per-email (full body, not subject line).
- **Subject-line rules:** zero em-dashes; zero double-hyphens; specificity discipline still applies.
- **Personalization fields:** if `{first_name}` / `{company}` merge fields are present, sample replacements must read naturally in surrounding prose.

### 3.4 Multi-page dossier / deck

- **Platform sensitivity:** HIGH. Client-facing PDF; first-impression artifact.
- **Em-dash policy (HARD CAP, not average):** per-page hard cap on multi-page artifacts. A dossier can pass an average and still have one overloaded page -- the per-page cap binds.
- **Page count:** content-driven, not arbitrarily capped.
- **Per-page composition review:** review each page for prose-flanked-by-dead-space before lock.
- **Numbers:** authored editorial framing OK; invented quantities / fabricated dates / exaggerated scale NOT OK.

### 3.5 Founder bio

- **Platform sensitivity:** HIGH. Foundational reference; downstream artifacts source from this.
- **Snapshot-point precision:** different figures from different points in time are distinct snapshots; never homogenize them into one number.
- **Engagement claims:** never cite active engagements without a signed agreement.

### 3.6 Build artifacts (build-dossier / build-excerpt / lab-note)

- **Platform sensitivity:** HIGH for build-dossier (feeds proposals + content + portfolio); MEDIUM for build-excerpt / lab-note.
- **Artifact distinction:** the dossier is the source-of-truth capture; excerpts and lab-notes derive from it. Don't homogenize voice across the three.

### 3.7 Pathway / instructional content

- **Platform sensitivity:** MEDIUM. Instructional content tolerates plainer register.
- **Tone:** brand pillars apply; contraction floor is lower because instructional formatting requires precision.
- **Learning objectives must be testable.**

### 3.8 Email (newsletter / sequence / marketing, NOT client-email)

- **Platform sensitivity:** MEDIUM-HIGH. Private inbox = lower algorithmic detection, but high relational stake.
- **Subject line:** treat as short-form; apply em-dash policy strictly (zero in subject lines).
- **Personalization:** if merge fields are present, surrounding prose must read naturally with sample replacements.

### 3.9 Lead magnet

- **Platform sensitivity:** HIGH. Distributed externally; brand-positioning artifact. Usually long-form.
- **Substantiation:** authored editorial framing OK; invented quantities NOT OK.

## 4. Type-Conditional Brand-Voice Overrides

A few brand-voice values shift based on content type. These compose ON TOP OF the brand defaults.

| Content type | Override |
|---|---|
| `x-post` (single tweet) | Contraction floor evaluates at thread aggregate (if part of a thread) OR is informational-only for single tweets < 60 words (insufficient sample). |
| `linkedin-feed` | Caps-for-stress convert to italics or bold per section 3.2; otherwise inherit brand defaults. |
| `client-communication` | Em-dash policy strictly enforced; double-hyphen zero-tolerance. |
| `multi-page-dossier` | Composition rules add to brand values (page-count content-driven, per-page composition review). |
| `pathway-content` | Contraction floor drops (instructional precision requirement). |
| `founder-bio` | Resume-context register overrides short-form posture; treat as long-form regardless. |

## 5. Composite Content Types

A piece may be multiple types simultaneously. Examples and resolution:

| Composite | Primary type (drives rules) | Secondary type (adds modifiers) | Resolution |
|---|---|---|---|
| X long-form article that's also a build-excerpt | `x-long-form-article` | `build-excerpt` | X rules + build-excerpt vocabulary appropriateness; X platform sensitivity wins |
| LinkedIn long-form that's a case-study summary | `linkedin-long-form` | case study | LinkedIn rules + case-study claim discipline; LinkedIn platform sensitivity wins |
| Newsletter issue that includes a build-excerpt callout | `newsletter` (email) | `build-excerpt` | Email rules for surrounding prose; build-excerpt rules for the callout section |
| Dossier with embedded social-card preview | `multi-page-dossier` | (social-card is an asset, not a content-type) | Dossier rules for the doc; visual rules for the asset |

When composition is ambiguous, ASK the operator -- getting it wrong silently misroutes the QC.

## 6. Cross-References

| Resource | Purpose |
|---|---|
| `.claude/skills/content-authenticity/references/brand-voice-routing.md` | Brand-context routing + per-brand override values (Step 2 reference) |
| `.claude/skills/content-authenticity/references/tier-s-structural-patterns.md` | Seven structural patterns + discrimination criteria (Step 5 reference) |
| `.claude/skills/content-authenticity/references/flow-and-authenticity-checks.md` | Per-brand affirmative checklist (Step 6 reference) |
| `.claude/skills/content-authenticity/references/readability-targets.md` | Tier-R readability matrix (Step 3 + Step 5 reference) |
| `docs/reference/shared/authenticity-checklist.md` | Universal Tier-0/1/2/3/R word banks |

## 7. Reconciliation Discipline

When this taxonomy conflicts with a rule source it references, the rule source is canonical. This file is a routing index, not a re-definition. When operator direction in the active session conflicts with this taxonomy, flag the divergence in the QC report rather than silently absorbing or suppressing it.
