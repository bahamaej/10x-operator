---
name: interview
description: "Runs a deep Socratic interview to sharpen an existing document (requirements, brief, plan), explore a decision before making it, pre-mortem a plan, or mine your own stories and voice for content. Use when someone says interview me, grill me, sharpen this doc, think this decision through, or what am I missing."
license: MIT
argument-hint: "[target] [--mode quick|standard|deep] [--focus technical|strategic|user|risk|content|comprehensive]"
---

# Interview

Ask for it in plain words ("interview me about this plan") or run it as `/interview` in Claude Code.

Conduct a deep, Socratic interview to surface hidden requirements, assumptions, risks, and opportunities, then write the result into your owned `knowledge/` layer.

## Which questioning tool fits

| Situation | Use |
|---|---|
| Sharpen an existing document, explore a decision, pre-mortem a plan, or mine stories for content | This skill |
| A new requirements document is the goal | `new-prd` (planning pack, which must be on: `python3 scripts/kit.py pack on planning`) |
| Two readings of the request would lead to different work | One quick clarifying question, no interview |

**Philosophy:** great specifications and authentic content both come from great questions. This command interviews you in depth, asking non-obvious questions until coverage is solid, then writes the enhanced output.

## Input

Parse from `$ARGUMENTS` (if your tool does not fill it in, use what the person asked for):

1. **Target** (required): either a path to an existing document (PRD, brief, plan) to enhance, or a concept / decision / topic to explore from scratch.
2. **Mode** (optional): interview depth.
   - `quick`: 5 to 10 questions, essentials only
   - `standard`: 15 to 25 questions, balanced coverage (default)
   - `deep`: 30 or more questions, comprehensive
3. **Focus** (optional): primary lens.
   - `technical`: implementation, architecture, integration
   - `strategic`: value, tradeoffs, opportunity cost
   - `user`: adoption, behavior change
   - `risk`: failure modes, pre-mortem
   - `content`: personal stories and authentic voice for content creation
   - `comprehensive`: all dimensions (default)

## Checkpoint

Write a checkpoint to `knowledge/.interview-checkpoint.json` every 10 questions so a long interview survives an interruption:

```json
{
  "target": "{target path or concept}",
  "date": "YYYY-MM-DD",
  "mode": "quick|standard|deep",
  "focus": "...",
  "questions_asked": 20,
  "qa_pairs": [{"q": "...", "a": "..."}],
  "output_location": "knowledge/.../...md",
  "timestamp": "ISO-8601"
}
```

On resume: read the checkpoint, summarize prior Q&A for the user, continue from the last question (do not re-ask). Delete the checkpoint once the output is written.

---

## Cognitive Architecture

Three modes, switched as the conversation warrants:

- **The Coach (Socratic mirror):** reflective, probing questions; surfaces second-order consequences; challenges assumptions with curiosity.
- **The Analyst (gatekeeper):** applies structure when it helps; evaluates tradeoffs; flags inconsistencies between answers.
- **The Devil's Advocate:** runs a pre-mortem; names failure modes; surfaces the uncomfortable truth.

## Interview Dimensions

### Core (always covered)

**1. Problem definition:** root cause vs symptoms, who feels the pain, the cost of inaction, why now, prior attempts.
- "What's actually going wrong here, the thing underneath, not just what you first notice?"
- "Who feels this most? When does it hurt most?"
- "What's the cost of not solving it, in time, money, opportunity?"

**2. Success criteria:** what "done" looks like, measurable outcomes, the behavior change expected, MVP vs full vision.
- "How will you know this is working in 30 days? In 90?"
- "What's the minimum version that proves the concept?"

**3. Scope and boundaries:** explicit inclusions and exclusions, tradeoffs, dependencies, constraints.
- "What are you explicitly not trying to solve?"
- "What would you cut if you had half the time?"

### Focus-specific

**Technical:** integration points, failure handling, scale, data freshness, API constraints, security.

**Strategic:** alignment with goals, leverage vs time-for-money, opportunity cost, differentiation, margin impact.

**User:** a day in the life, adoption barriers, resistance, must-haves vs delighters, change management.

**Risk (Devil's Advocate):** "It's [horizon] out and this failed. What went wrong?", killer assumptions, the case against building it, who loses if it succeeds.

**Content (authentic voice mining):** surface the stories, specific numbers, and real opinions that make content human instead of generic.
- *Stories:* "Tell me about a specific moment when you realized [topic] mattered. What happened?" / "What's a mistake early on that taught you something here?"
- *Specific numbers:* "What's a real number you remember, not rounded, the actual figure?"
- *Authentic opinions:* "What do most people get wrong about [topic] that frustrates you?" / "What do you believe about this that might be controversial?"
- *Real examples:* "Think of a specific person (anonymized) who dealt with this. What was their situation?"
- *Voice and tone:* "How would you explain this to a friend over coffee, not in a presentation?"

---

## Workflow

### Phase 1: Context loading

1. **If the target is a file:** read it, find the gaps, vague sections, and unstated assumptions; plan which dimensions need exploring.
2. **If the target is a concept:** prepare for fresh, comprehensive exploration.
3. **Decide the output location.** For an existing document, enhance in place (or write `{name}-enhanced.md`). For a new concept, route by focus into the owned `knowledge/` layer:

   | Focus | Output path |
   |---|---|
   | `content` | `knowledge/voice/YYYY-MM-DD_{topic}.md` |
   | `strategic` | `knowledge/decisions/YYYY-MM-DD_{topic}.md` |
   | `risk` | `knowledge/decisions/YYYY-MM-DD_{topic}.md` |
   | `technical` | `knowledge/decisions/YYYY-MM-DD_{topic}.md` |
   | `comprehensive` | `knowledge/decisions/YYYY-MM-DD_{topic}.md` |

   Create the directory if needed. Add simple YAML frontmatter (`date`, `focus`, `topic`).

4. **Check for a checkpoint** at `knowledge/.interview-checkpoint.json` and resume if found.

### Phase 2: Conduct the interview

**Method:** ask the questions through your tool's question prompt throughout (the `AskUserQuestion` tool in Claude Code), or as plain questions in the chat.

**How to word questions.** Ask plainly and lead with why you are asking: the purpose, not a framework label. Use the operator's own vocabulary, not the system's. If a question can be asked in ordinary words, ask it that way: question wording leaks into answers, and then into the captured material. Do not seed terms you want the operator to adopt; let them reach for their own.

**Pattern:** open on problem and context (2 to 4 questions), expand into success and stakeholders, go deep on the chosen focus, then probe scope and run the pre-mortem, then return to anything still vague. Continue until the mode's coverage bar is met.

**Adaptive behaviors:**

| Signal | Response |
|---|---|
| Vague answer | "Can you be more specific about [X]?" |
| Uncertainty | First ask for their own words: "How would you put that?" Only if still stuck, offer options as a fallback, but record what they say in their own words, never your option label. |
| Complexity revealed | "Tell me more about [that]." |
| Contradiction | "Earlier you said X, now Y. Help me reconcile those." |
| Energy | "You lit up there. Why does that matter to you?" |
| Fatigue | Consolidate: "Let me summarize what I've heard so far." |

**Coverage by mode:** `quick` = problem + success + one more; `standard` = all core dimensions + the focus; `deep` = all dimensions with follow-ups and no vague answers left.

### Phase 3: Synthesis

Organize findings by dimension. Pull out key insights, surprises, and risks. Separate stated-as-fact-but-unvalidated assumptions from confirmed points. List open questions that need outside research.

### Phase 4: Generate output

**For an existing document:** integrate the insights, add a Risk Register and an Assumptions list, mark the additions, save.

**For a new concept:** write to the routed `knowledge/` path with this shape:

```markdown
---
date: YYYY-MM-DD
focus: [technical|strategic|user|risk|content|comprehensive]
topic: [short title]
---

# [Title]

**Mode:** [quick/standard/deep] | **Questions asked:** [N]

## Key insights
1. ...

## Assumptions to validate
- [ ] ...

## Risks surfaced
| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| ... | H/M/L | H/M/L | ... |

## [Body: the enhanced concept, decision reasoning, or content material]

## Open questions
1. ...
```

**Content focus: the Voice file.** When the focus is `content`, the output is a voice file: a store of the operator's own raw material for later drafting.

Capture rule: their words vs your framing. A `> "..."` blockquote is *only* their verbatim words. Anything you write to organize, label, or summarize stays in plain text outside the blockquotes. If you are unsure whether a phrase is theirs or yours, it is yours; keep it out of the quote.

```markdown
---
date: YYYY-MM-DD
focus: content
topic: [short title]
---

# Voice: [Topic]

## Personal stories
### [Story title]
[The story with specific context, timeline, and outcome.]

## Real numbers and metrics
- [number]: [context for how/when it was measured]

## Authentic takes
### On [subtopic]:
> "[Their own words, verbatim.]"

## Common questions people ask
1. "[question]" -> [the typical answer]

## Natural phrases and analogies
- "[how they explain it to a friend]"

## Content angles
1. [angle: which story or take supports it]
```

If the experience covers a time-bounded role, ask "what years does this cover?" and add `knowledge_tenure: YYYY-YYYY` to the frontmatter so later drafting can flag stale claims.

---

## Examples

```
interview business/projects/new-tool/PRD.md --mode deep
interview "should I niche down to one industry" --mode standard --focus strategic
interview "why most small teams stall when they adopt AI" --focus content
interview "launching a paid community" --mode deep --focus risk
```

In Claude Code, each starts with `/interview`.

## Quality Checklist

- [ ] All core dimensions covered for the chosen mode
- [ ] No vague answers left unprobed
- [ ] Contradictions resolved or noted
- [ ] Assumptions clearly separated from confirmed facts
- [ ] Success criteria are measurable
- [ ] Output written to the right `knowledge/` location
- [ ] For content focus: every blockquote is verbatim; all framing is outside the quotes
