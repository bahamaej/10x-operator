---
name: meeting-capture
description: "Processes meeting notes or a transcript file you provide and structures the insights across three lenses: Technical, Process, and Organizational. Use for \"process these meeting notes\", \"summarize this discovery call\", \"capture this call\", or when preparing intelligence for a proposal."
license: MIT
metadata:
  pack: revenue
---

# Meeting Capture

Ask for it in plain words ("capture this call") or run it as `/meeting-capture` in Claude Code.

Processes and synthesizes meeting notes using a three-lens capture approach. Transforms raw conversation notes into structured, actionable intelligence for proposals and follow-up.

## When to Use

Use this skill when:
- Processing notes after a meeting
- Synthesizing insights from a discovery call
- User asks to "summarize" or "process" meeting notes
- Preparing intelligence for a proposal
- Updating a project record after a conversation

## The Three Lenses

| Lens | Focus | Key Question |
|-------|-------|--------------|
| **1. Technical & Systems** | The "what" and "where" | What tools, data, and technology do they use? |
| **2. Process & Workflow** | The "how" and "why" | What are the steps and sequences of their work? |
| **3. Organizational & Human** | The "who" and "why now" | Who are the people, and what's driving this change? |

---

## Lens Details

### Lens 1: Technical & Systems

Capture the technology landscape and data infrastructure.

| Category | What to Capture |
|----------|-----------------|
| **Core Tech Stack** | Tools, platforms, applications mentioned |
| **Data Systems** | Where data lives, key sources, databases |
| **API & Integration** | System connectivity, API availability |
| **Constraints** | Technical limitations, blockers, debt |

### Lens 2: Process & Workflow

Capture how work gets done and where it breaks.

| Category | What to Capture |
|----------|-----------------|
| **Current Workflow** | Step-by-step process as it exists |
| **Key Bottlenecks** | Where work slows down or breaks |
| **Pain Points** | Their exact words describing frustration |
| **Quick Wins** | Immediate, high-impact opportunities |

### Lens 3: Organizational & Human

Capture the people, motivations, and landscape.

| Category | What to Capture |
|----------|-----------------|
| **Key Stakeholders** | Decision-makers, influencers, roles |
| **Motivations** | What's driving change, compelling event |
| **Success Criteria** | How they'll measure success |
| **Risks** | Internal risks, political factors |

---

## Instructions

### 0. Load References
Before processing, load:
- `references/three-lens-capture.md` - Complete method with capture template

### 1. Gather Raw Notes
The kit does not record calls or pull transcripts from a recording service. The input is notes or a transcript that you provide, as a file in your workspace or pasted in. Accept meeting notes in any format:
- Bullet points
- Transcript excerpts
- A summary you wrote or got from your own recording tool
- Quick shorthand

### 2. Extract Three Lenses
Parse notes into the three lenses:
- Technical & Systems insights
- Process & Workflow insights
- Organizational & Human insights

### 3. Synthesize Intelligence
Create the synthesis:
- **Surface Problem:** What they SAID was the problem
- **Root Problem:** What you DISCOVERED is actually happening
- **Quantified Impact:** The cost of inaction (hours, dollars, risk)

### 4. Generate Outputs
Produce:
- Structured capture document
- Project-record update notes
- Proposal input (if appropriate)
- Follow-up action items

Choose the destination by who the meeting was with:

- **Existing client:** offer to save the synthesis to `business/clients/<client>/YYYY-MM-DD_meeting-capture.md`, then update the project record (see After Capture below).
- **Prospect who is not yet a client:** offer instead to append the key points and the next step to the matching deal's touch log at `business/crm/deals/<slug>.md`, and to update that deal's `next_step` and `next_step_date`. This keeps prospect conversations in the pipeline (the company brain) until the deal closes-won and graduates to a client folder.

Keep both as offers; do not write without confirmation.

---

## Output Format

```markdown
## Meeting Capture: [Name]

**Date:** [YYYY-MM-DD]
**Meeting Type:** [Discovery / Strategy / Kickoff]
**Attendees:** [Names and roles]

---

### Lens 1: Technical & Systems

**Core Tech Stack:**
- [Tool/Platform]

**Data Systems:**
- [Where data lives]

**API & Integration:**
- [Integration status]

**Constraints:**
- [Technical limitation]

---

### Lens 2: Process & Workflow

**Current Workflow:**
1. [Step 1]
2. [Step 2]

**Key Bottlenecks:**
- [Where work slows]

**Pain Points (Verbatim):**
- "[Exact quote about frustration]"

**Quick Wins:**
- [Immediate opportunity]

---

### Lens 3: Organizational & Human

**Key Stakeholders:**
| Name | Role | Type | Notes |
|------|------|------|-------|
| [Name] | [Role] | Champion/Economic Buyer/Technical | [Notes] |

**Motivations / Compelling Event:**
- [What's driving the change]

**Success Criteria:**
- [How they'll measure success]

**Risks:**
- [Internal risk]

---

## Intelligence Synthesis

**Surface Problem:**
[What they said was the problem]

**Root Problem:**
[What you discovered is actually happening]

**Quantified Impact:**
[Cost of inaction - hours, dollars, risk]

---

## Follow-Up Actions

- [ ] [Action item with owner and date]
- [ ] [Action item with owner and date]
```

---

## Examples

### Example: Processing Discovery Call Notes

**Input (Raw Notes):**
```
Call with Sarah - Acme Corp
- They use Salesforce, Airtable, bunch of spreadsheets
- Data all over the place - "nightmare to find anything"
- Lead enrichment takes forever - 3 hrs per prospect
- She said "we're buried in admin work"
- CEO wants to scale but can't hire fast enough
- Just raised Series B
- Success = hours saved, faster deal velocity
- CTO is skeptical of AI tools
```

**Output:**

```markdown
## Meeting Capture: Acme Corp

**Date:** 2025-12-02
**Meeting Type:** Discovery
**Attendees:** Sarah Chen (VP Operations)

---

### Lens 1: Technical & Systems

**Core Tech Stack:**
- Salesforce (CRM)
- Airtable (data + docs)
- Multiple spreadsheets (data silos)

**Data Systems:**
- Data scattered across multiple locations
- No single source of truth

**Constraints:**
- Data fragmentation
- No in-house technical resources mentioned

---

### Lens 2: Process & Workflow

**Current Workflow:**
1. Lead comes in
2. Manual enrichment (3 hours per prospect)
3. Data entry across systems
4. Manual follow-up

**Key Bottlenecks:**
- Lead enrichment taking 3 hours per prospect
- Data scattered - "nightmare to find anything"

**Pain Points (Verbatim):**
- "nightmare to find anything"
- "we're buried in admin work"

**Quick Wins:**
- Automate lead enrichment
- Centralize data access

---

### Lens 3: Organizational & Human

**Key Stakeholders:**
| Name | Role | Type | Notes |
|------|------|------|-------|
| Sarah Chen | VP Operations | Champion | Driving this initiative |
| CEO | CEO | Economic Buyer | Wants to scale |
| CTO | CTO | Technical Evaluator | Skeptical of AI |

**Motivations / Compelling Event:**
- Just raised Series B
- Need to scale without proportional hiring

**Success Criteria:**
- Hours saved per week
- Faster deal velocity

**Risks:**
- CTO skeptical of AI tools
- May need to prove value before broader adoption

---

## Intelligence Synthesis

**Surface Problem:**
"Our processes are slow and we're buried in admin work."

**Root Problem:**
Fragmented data infrastructure and manual enrichment process creating a rate-limiting bottleneck on lead processing.

**Quantified Impact:**
- 3 hours per prospect on enrichment alone
- Team capacity constrained by admin work
- Unable to scale with current headcount
```

---

## Best Practices

### During Capture
- Use shorthand - full sentences not needed
- Capture exact words in quotes for pain points
- Note non-verbal cues (hesitation, enthusiasm)
- Mark items to clarify with `[?]`

### After Capture
- Complete synthesis within 24 hours
- Update the project record immediately
- Use Quantified Impact for proposal ROI

### Common Mistakes
- Focusing only on the Technical lens
- Missing the "why now" / compelling event
- Not quantifying the impact
- Forgetting stakeholder dynamics

---

## Bundled Resources

### references/
- `three-lens-capture.md` - Complete method with capture template, lens details, post-meeting synthesis guide
