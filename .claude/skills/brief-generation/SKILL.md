---
name: brief-generation
description: This skill should be used when creating a content brief for any content type (blog, social, email). Produces a structured brief that the content-drafting skill or a human writer can work from. Always include visual direction when the piece has a visual.
---

# Brief Generation

Creates content briefs that serve as the foundation for content creation. A good brief gives clear direction, so the draft comes out aligned to your voice and goal regardless of who (or what) writes it.

## Core Principle

> **Authenticity > SEO**
>
> Briefs capture keywords in an "SEO Parking Lot" for you to decide on during drafting, never auto-embedded. Authenticity is baked in from the start via the "Authenticity Anchors" section.

## When to Use

This skill should be used when:
- Starting any new piece of content
- The user asks to "brief" or "plan" content
- Before invoking the `content-drafting` skill
- Preparing a content assignment for a human writer

## Brief Types

| Type | Template | Use When |
|------|----------|----------|
| Blog | `assets/blog-brief.md` | Long-form educational content, articles |
| Social | `assets/social-brief.md` | LinkedIn, Twitter/X, Instagram posts |
| Email | `assets/email-brief.md` | Newsletters, sequences, promotions |

For detailed specs on each type, see `references/content-types.md`.

---

## Instructions

### 1. Determine Content Type

Ask or infer:
- What format? (blog, social, email)
- What platform? (LinkedIn, newsletter, etc.)
- What goal? (educate, convert, engage, retain)

If unclear, ask: "What type of content are we creating?"

### 2. Gather Required Inputs

**Minimum required:**
- Topic or subject
- Target audience (define your own audience segments in `business/brand/voice.md`; reference them here)
- Primary goal

**Recommended:**
- A specific angle or hook
- The CTA destination
- Timing/urgency context
- Related content to reference

### 2b. Source Content Ingestion (MANDATORY when referencing external content)

**When the brief references an external article, report, study, or news signal, ingest the full source before writing the brief.** Headlines and summaries are insufficient; an angle built on a headline risks misrepresenting the source.

**Protocol:**

1. **Identify all source URLs** from the inputs.
2. **Fetch the full content** for each: try `WebFetch` first; if it returns incomplete content (paywall, JS-rendered), fall back to a render-aware fetch. If all methods fail, **STOP and flag to the user**; do not write a headline-only brief.
3. **Extract the key claims:** what the source actually says (not what the headline implies), the specific data or quotes it contains, and its actual thesis versus your angle on it.
4. **Save a source digest** in the brief:
   ```markdown
   ### Source Material Digest

   **[Source Title]** ([URL])
   - **Ingestion method:** WebFetch / render-aware fetch
   - **Ingestion depth:** Full article / Landing page only / Partial (explain)
   - **Key claims:** [2-5 bullets of what the source actually says]
   - **Relevant quotes:** [direct quotes you may reference]
   - **Your angle vs source thesis:** [how your take differs from or builds on the source]
   ```
5. **If ingestion is partial**, flag it clearly in the digest and note the limitation under Risk Notes.

**Exceptions:** pure thought-leadership content that references no external source can skip this step.

### 3. Load the Appropriate Template

```
.claude/skills/brief-generation/assets/[type]-brief.md
```

### 4. Generate the Brief

**Phase A: Core Content**
- Start with the purpose: one line stating what this content is for and who reads it. That purpose selects which brief elements matter for this piece.
- Populate the elements the purpose calls for. A brief is a menu of useful direction, not a form where every field must be filled.
- Infer reasonable defaults; mark genuine gaps with `[NEEDS INPUT]`. Don't manufacture content for a field just because the template lists it.

**Phase B: Voice & Tone**
- Reference your voice guide at `business/brand/voice.md`.
- Note the tone for this specific piece and any voice considerations.
- If you maintain more than one brand, point at that brand's voice doc instead and note which brand this brief is for.

**Phase C: Visual Direction**
- Include visual direction when the piece has a visual.
- Describe the visual concept, mood, and any must-include / must-avoid elements.
- If the visual is an infographic or other content-rich graphic, name the **dominant visual element** that will do most of the conveying work (a big stat, a diagram, a comparison, a framework, a timeline) and list the 3-5 facts the visual must convey. If you can't name those, surface that back before the brief locks.

**Phase D: SEO Parking Lot**

Capture SEO considerations WITHOUT embedding them in the content requirements:

```markdown
## SEO Parking Lot (For Review During Drafting)

> **Reminder:** These are opportunities, not requirements. You decide what fits naturally.

**Primary Keywords:** [keywords from research or context]
**Secondary Keywords:** [related terms]
**Discoverability Strategy:**
- LinkedIn: keywords in natural caption text, max 3 hashtags
- Twitter/X: no hashtags, semantic keywords only
- Instagram: caption SEO (first 2 lines) + alt text
- Blog: natural keyword placement, meta description

**Decision:** to be reviewed during content-drafting
```

**Phase E: Authenticity Anchors**

Define human elements to inject during drafting:

```markdown
## Authenticity Anchors

**Personal Perspective Opportunity:** [angle for "I think..." or "In my experience..."]
**Specific Data Point:** [a specific non-round number to include, e.g. "37% of..."]
**Conversational Moment:** [a transition like "Look," "Here's the thing," "So"]
**Vulnerability / Realness Option:** [optional authentic moment]
```

### 5. Quality Check

Before presenting the brief:
- [ ] Purpose stated (what it's for + who reads it), and the elements that purpose calls for are populated
- [ ] Audience clearly identified
- [ ] CTA is specific and actionable
- [ ] Visual direction included (when the piece has a visual)
- [ ] Voice considerations noted
- [ ] SEO Parking Lot populated (parked, not embedded)
- [ ] Authenticity Anchors defined
- [ ] `[NEEDS INPUT]` items flagged clearly

### 6. Present the Brief

Output the brief in markdown. Use the template structure as a menu: include the sections the purpose calls for, omit the ones it doesn't.

Offer to save the result to `business/content/YYYY-MM-DD_<slug>_brief.md`, where `<slug>` is a short kebab-case label for the topic.

---

## Downstream Handoff

| Downstream | Trigger |
|------------|---------|
| `content-drafting` skill | Blog, social, email briefs |
| Human writer | Any brief (export as a standalone doc) |

When handing to the drafting skill, the brief becomes the primary input.

---

## Output Format

A brief should carry everything the piece's purpose needs, never a vague summary. "Complete" means purpose-complete (enough direction to create the content), not slot-complete (every section filled). The brief should be:

1. **Self-contained**: all context needed to create the content
2. **Actionable**: clear direction, not vague guidance
3. **Visual**: visual direction when the piece has a visual

---

## Examples

### Example 1: Blog Brief
**Input:** "Create a blog brief about using AI for customer service."
**Process:** Type = blog; gather topic, infer audience and goal; load `assets/blog-brief.md`; generate the brief with SEO parking lot and visual concept; present with any `[NEEDS INPUT]` flagged.

### Example 2: Social Brief
**Input:** "I want to post about our new launch on LinkedIn."
**Process:** Type = social (LinkedIn); gather topic, infer goal; load `assets/social-brief.md`; generate with hook options and a visual concept; present optimized for LinkedIn.

---

## Error Handling

### Insufficient Information

| Missing | Mitigation |
|---------|------------|
| Topic | Ask: "What topic should this cover?" |
| Audience | Default to the most likely segment, flag for confirmation |
| Goal | Infer from content type, flag for confirmation |

### Ambiguous Requests

If the request could fit multiple types, ask: "Did you want this as a [type A] or [type B]?" or suggest the type that fits best with the reason.

---

## Related

- `references/content-types.md`: detailed specs per type
- `assets/`: brief templates
- `business/brand/voice.md`: your voice guide (load before defining tone)
- `.claude/skills/content-drafting/SKILL.md`: the primary consumer of briefs
