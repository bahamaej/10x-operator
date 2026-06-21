---
name: content-drafting
description: This skill should be used when drafting content from a brief for blog posts, social media (LinkedIn, Twitter/X), or email (newsletter, sequence, promotional). Takes a content brief as input and produces a platform-formatted draft with headline options.
---

# Content Drafting

Transforms content briefs into polished drafts ready for review. Handles blog posts, social media, and email with platform-specific formatting and voice alignment. Loads your brand voice from `business/brand/voice.md` so drafts sound like you, not like generic AI.

## When to Use

This skill should be used when:
- A content brief exists and a draft is needed
- The user asks to "draft," "write," or "create" content from a brief
- Following brief-generation in the content pipeline
- Repurposing existing content to a new platform

---

## Required Inputs

1. **Content brief** (from the `brief-generation` skill or user-provided)
2. **Platform**: blog, LinkedIn, Twitter/X, Instagram, or email (newsletter / sequence / promotional)

If no brief exists, recommend running `brief-generation` first or gather the minimum inputs: topic, audience, goal, platform.

**Contact details in a draft (CTAs, sign-offs, email addresses):** take them only from `business/brand/contact.md`. If a needed detail is still a `[CUSTOMIZE]` placeholder or the file is missing, leave a clearly-marked blank (`[your email]`, `[your booking link]`, `[your name]`) for the operator to fill — never invent one and never borrow an identity from the environment (the logged-in account, the machine's user, or a name in a file path).

---

## Core Principle

> **Authenticity > SEO**
>
> Write authentic content first. SEO considerations go in the SEO Review Box for you to decide on, never auto-embedded. Over-polish reads as synthetic; a little imperfection reads as human.

---

## Output Convention: Content File Holds Content Only

The published content file contains ONLY the paste-ready content. The QC record, the "why this works" rationale, voice notes, and any process notes live in a SIBLING file named `<content-file-basename>.qc.md`, never inside the content file itself.

- The content file is what gets pasted into LinkedIn / X / your email tool. A reader with no context should not be able to tell a tool was involved.
- The sibling `.qc.md` holds the authenticity report, the headline-option reasoning, the SEO Review Box, and any process notes.
- **Multi-file deliverables (a carousel, a series):** one `<primary-deliverable-name>.qc.md` per primary deliverable, not one per asset.

This is a convention, not an enforced gate.

---

## Instructions

### 1. Load Context

1. Read the content brief thoroughly.
2. **Verify source ingestion:** if the brief references external articles or studies, look for a `Source Material Digest` section. If it's missing or flagged partial, fetch and read the full source before proceeding. Never draft an angle from only a headline. If ingestion fails after all fallbacks, flag it and do not proceed.
3. Load platform format from `references/platform-formats.md`.
4. **Load your brand voice** from `business/brand/voice.md`. If you maintain more than one brand, the brief names which brand this piece is for; load that brand's voice doc instead. If the brand is unset and you have more than one, STOP and ASK; do not guess.
5. Run the authenticity check via the `content-authenticity` skill (Section 6 below). It carries the canonical word banks and pattern detection.

### 2. Structure the Draft

Start with the purpose: one line stating what this piece is for and who reads it. That purpose selects the shape. The per-platform elements below are a **menu of what's available**, not slots you must all fill. Borrow the ones the purpose calls for. See `references/platform-formats.md` for full details.

**Blog:**
- Hook paragraph addressing the reader's situation
- 3-5 H2 sections with practical content
- Conclusion with a clear CTA
- 800-1500 words
- Keywords in natural text (not keyword stuffing)

**LinkedIn:**
- PDF carousel format tends to out-engage images
- If a text post: hook in the first line; 1,200+ characters favors the algorithm
- Generous whitespace; max 3 hashtags; links in comments only
- One post per day max

**Twitter/X:**
- A Premium account meaningfully boosts reach
- NO hashtags in the post body
- Links in replies only (penalty in the main post)
- Value-escalation threads (strongest insight at the END)
- Bold opening statement with a real opinion

**Instagram:**
- Caption SEO (keywords in the first two lines), not hashtag stuffing
- Alt text with keywords
- Reels for reach (hook in 3 sec), carousels for retention
- DM-automation CTAs ("comment GUIDE for the link") convert well

**Email:**
- Subject line + preview text
- Personal opener
- Core value content
- Single primary CTA
- 200-800 words depending on type

### 3. Apply Brand Voice

Embody the register defined in the loaded voice doc (`business/brand/voice.md`). The voice doc is canonical for tone, signature patterns, words to use and avoid, and any punctuation rules. Do not improvise a voice. If the doc is empty or missing, ask the user to fill it in (or run `/setup`).

If you maintain multiple brands: no brand inherits another's voice. Load the right doc for the piece and stay in that register.

### 4. Write the Draft

1. **Open with the reader's situation**, not your announcement.
2. **Front-load value**: best content early.
3. **Use transitions** to guide the reader through.
4. **Include specifics**: numbers, examples, scenarios.
5. **End with a clear action**. What should they do next?

### 5. Generate Headlines / Hooks

Provide 3-5 options with variety (curiosity, benefit-driven, problem-solution, question, bold statement). Mark the recommended option with reasoning.

### 6. QC via the `content-authenticity` skill (critical)

After drafting, run the `content-authenticity` skill against the draft. It is the canonical QC engine: it measures the draft programmatically and reasons about AI-tell patterns rather than eyeballing for clichés.

The check:
1. Identifies the content target + metadata (brand, content type, platform)
2. Loads the brand voice doc (the one identified in Section 1)
3. Loads content-type structural rules (X / LinkedIn / blog / email / etc.)
4. Runs programmatic measurement (script-driven)
5. Applies pattern reasoning (em-dash density, template-vs-genuine structure, hedging, sentence-length variance, formulaic closers, invented-vocabulary creep)
6. Runs brand-specific affirmative checks
7. Produces a structured QC report (measured metrics + reasoned findings)

**Punctuation rule:** follow the policy in your loaded voice doc. If your voice doc bans em-dashes, convert them to commas / periods. **Universal:** zero double-hyphens (`--`) in published content.

**If issues are found:** the skill returns a report with edit recommendations; fix per the report before proceeding to Section 7.

### 7. Authenticity Pass

The `content-authenticity` skill verifies the draft carries the human signals your voice calls for:

**Human signal injection (check at least 2):**
- [ ] Personal perspective or opinion ("I think...", "In my experience...")
- [ ] A specific non-round number (37% not "about 40%")
- [ ] A conversational transition ("Look," "Here's the thing," "So," "But")
- [ ] Platform-appropriate imperfection (casual phrasing is fine in social)

**Optional (adds authenticity):**
- [ ] A moment of vulnerability ("I'm still figuring this out...")
- [ ] A specific anecdote or example from real experience
- [ ] A strong opinion with stakes (not balanced into saying nothing)

**Over-polish warning signs (if 3+ present, add rough edges):**
- Every sentence about the same length
- No contractions anywhere
- Zero informal language
- Perfect parallel structure throughout
- No first-person perspective
- Balanced to the point of neutrality

**Platform detection sensitivity:**

| Platform | Sensitivity | Watch for |
|----------|-------------|-----------|
| LinkedIn | HIGH | Broetry fatigue, engagement bait, generic thought leadership |
| Twitter/X | VERY HIGH | Academic transitions, perfect polish, hedged opinions |
| Instagram | MEDIUM | Template captions, hashtag stuffing |
| Blog | LOWER | Clichés still flagged, but audiences are more forgiving |
| Email | LOWER | Personal tone is expected anyway |

### 8. Quality Check

Before presenting the draft:

- [ ] Brand context identified (when you maintain more than one)
- [ ] Opens with the reader's situation, not a topic announcement
- [ ] Platform format correctly applied
- [ ] `content-authenticity` skill run; clichés removed and voice-doc bans applied
- [ ] Punctuation rules applied per the loaded voice doc
- [ ] Zero double-hyphens (`--`) in published content
- [ ] CTA is specific and clear (or a platform-appropriate no-CTA design)
- [ ] Tone matches the loaded voice doc
- [ ] Length within platform guidelines
- [ ] 3-5 headline options provided
- [ ] Authenticity pass complete (human signals verified)
- [ ] Over-polish check complete
- [ ] SEO Review Box populated (parked, not embedded)

---

## Output Format

The structure below is a **menu**, not a required form. Include the sections the piece's purpose calls for; omit the rest. Most short pieces need only Title + Draft Content + Headline Options. Per the output convention above, the QC record is NOT part of the content file; it lives in the sibling `<name>.qc.md`.

Offer to save the draft to `business/content/YYYY-MM-DD_<slug>.md`, with the `.qc.md` sibling in the same folder named `YYYY-MM-DD_<slug>.qc.md`.

```markdown
## Draft: [Working Title]

**Platform:** [Platform]
**Brief:** [Reference to the brief or a summary]
**Date:** [YYYY-MM-DD]
**Status:** Draft, Ready for Review

---

### Headline / Hook Options

1. **[Option 1]** (Recommended: [reason])
2. [Option 2]
3. [Option 3]

---

### Draft Content

[Full draft formatted for the target platform]

---

### Discoverability Strategy (optional, when discoverability matters)

**LinkedIn:** keywords naturally in caption; max 3 hashtags
**Twitter/X:** keywords in natural text; no hashtags; link in a reply
**Instagram:** caption SEO (first 2 lines); alt-text keywords; DM-automation CTA

---

### SEO Review Box (optional, parked for your decision)

> **Reminder: Authenticity > SEO.** Review these and decide what fits naturally.

**Keywords from the brief:** [keyword 1] · [keyword 2]
**Suggested incorporations:**
- [ ] Paragraph 2: consider adding "[keyword]" naturally
- [ ] Hook: could reference "[keyword]" if it fits

**Decision:** Incorporate / Skip / Partial

---

### Next Steps

1. Review and select a headline
2. Approve or request revisions
3. [Platform-specific publishing steps]
```

---

## Examples

### Example 1: Blog from a Brief
**Input:** brief for "5 AI Tools for Solo Operators."
**Process:** load the brief, extract the audience; apply the blog format (hook + 5 sections + CTA); write in your loaded voice; generate 5 headline options; run the authenticity check; output the full draft with SEO notes.

### Example 2: LinkedIn from a Topic
**Input:** "Write a LinkedIn post about why automation isn't about replacing people."
**Process:** no brief, so gather quick inputs or make a mini-brief; apply the LinkedIn format (hook line + insight + takeaway); write a personal, insightful angle; generate 3 hook options; run the authenticity check (watch "leverage," "harness"); output with an engagement prompt.

---

## Common Pitfalls

| Pitfall | Prevention |
|---------|------------|
| Starting with "In today's..." | Always open with the reader's situation |
| Using cliché words (delve, augment, facilitate) | The authenticity check flags these; replace immediately |
| Using "leverage" as a verb | Use "use" or "apply." ("harness" as a noun is fine; only the verb form is the tell.) |
| Em-dashes creeping in | Apply your voice doc's policy; the authenticity check tells load-bearing from filler |
| Generic CTAs | Be specific: "Download your template," not "click here" |
| Missing platform format | Always check `references/platform-formats.md` |
| Overly long paragraphs | Max 3-4 sentences per paragraph |
| Hashtags on Twitter/X | No hashtags; clutter, banned in ads |
| Links in the main post | LinkedIn / Twitter: links in comments / replies only |
| Too polished | Add rough edges; perfect reads synthetic |
| Academic transitions | Replace "Moreover / Furthermore" with "Also / And / So" |

---

## Consolidated Output Rule (Posts with Images)

When drafting a social post that includes an image, keep the post copy AND the image-generation prompt in a single file. Never split posts and image prompts apart. For a post series (e.g. a launch sequence), all posts and all image prompts go in ONE file with a posting-schedule table at the top.

---

## Downstream Handoffs

After drafting:
- **content-authenticity skill**: run the authenticity check before approval.
- (Optional) your own image-generation step: if visuals are needed, keep prompts inline.

---

## Bundled Resources

### references/
- `platform-formats.md`: structure and formatting rules per platform

### Loaded as needed
- `business/brand/voice.md`: your voice guide
- `.claude/skills/content-authenticity/SKILL.md`: the canonical QC engine
