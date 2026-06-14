---
name: build-command
description: This skill should be used when creating a new command for your workspace. Guides through interview, complexity tier determination, command generation with size enforcement, delegation guidelines, and registration.
argument-hint: "[command-name]"
user-invocable: true
---

# Build Command

Create a new command for your workspace using a guided interview process. Enforces size limits, delegation guidelines, context budgets, and single-source-of-truth rules.

---

## Input

Parse from `$ARGUMENTS` or gather via interview:

1. **Command Name** (required) -- kebab-case identifier
2. **Purpose** (required) -- What the command produces and why
3. **Complexity Tier** (infer from interview)
4. **Agents Involved** (discovered during interview)

If name is not provided, begin interview immediately.

---

## Workflow

### Phase 1: Interview -- Understand the Command

**Goal:** Determine what the command does, who does the work, and how complex it is.

Ask these questions in order. Stop when you have enough to determine the tier.

**Core Questions (always ask):**

1. "What does this command produce? What's the end deliverable?"
2. "Who is the primary user and when would they invoke it?"
3. "What inputs does the command need? (arguments, files, URLs, etc.)"

**Routing Questions (ask based on answers):**

4. "Does this involve a single agent or multiple agents?"
   - Single agent -> likely Minimal or Standard
   - Multiple agents -> likely Standard or Complex

5. "Are there conditional paths? (e.g., skip Phase 2 if score < 20)"
   - No branching -> simpler tier
   - Conditional phases -> Standard or Complex

6. "Does it process multiple items? (batch of records, list of pages, etc.)"
   - Yes -> needs batch limits and per-item writes
   - No -> simpler context management

7. "Does it involve browser automation or web research?"
   - Yes -> heavy context pressure, needs strict tool enforcement
   - No -> lighter context budget

8. "How long should execution take? (minutes vs. an hour+)"
   - Long-running -> needs checkpoint protocol
   - Quick -> simpler structure

**Validation Questions (ask to prevent anti-patterns):**

9. "Is there existing skill content this command should reference instead of embedding?"
   - Read `.claude/skills/` to check for relevant skills
   - Flag if the user describes logic that already exists in a skill

10. "Does an existing command already do something similar?"
    - Read `.claude/commands/` to check for overlap
    - Suggest extending an existing command vs. creating a new one

11. "Does this command process external data? (web pages, API responses, client documents, MCP tool results)"
    - Yes -> generated command needs a Security Notes section
    - No -> skip security section

### Phase 2: Determine Configuration

Based on interview answers, determine:

**1. Complexity Tier:**

| Signal | Tier |
|--------|------|
| 0-1 agents, no branching, simple output | **Minimal** (50-100 lines) |
| 2-4 phases, 1-2 agents, linear flow | **Standard** (100-200 lines) |
| 5-7 phases, 2-4 agents, conditional paths or batching | **Complex** (200-350 lines) |

**2. Agent Assignments:**

For each identified phase, determine:
- Which agent handles it (consult the routing table in `CLAUDE.md`)
- What skill(s) the agent will use
- What tools are needed vs. restricted

**3. Context Budget (Complex tier only):**

Estimate tokens per phase:
- Command instructions: ~4 tokens/line * line count
- Browser phases: +10-50K tokens per page visit
- Agent delegation + results: ~2-5K per call
- Temp file reads: ~500-2K per file

**4. Prerequisites Check:**

Verify all referenced agents and skills exist:
```
Read .claude/agents/{agent-name}.md  -- confirm exists
Read .claude/skills/{skill-name}/SKILL.md  -- confirm exists
```

If a referenced agent or skill doesn't exist, inform the user:
- "Agent `{name}` doesn't exist yet. Create with `/new-agent {name}` first?"
- "Skill `{name}` doesn't exist yet. Create with `/build-skill {name}` first?"

### Phase 3: Generate Command File

**1. Create file** at `.claude/commands/{command-name}.md`

**2. Apply tier-appropriate template:**

**Minimal Tier (50-100 lines):**
```markdown
---
description: [one-line]
arguments:
  - name: [arg]
    description: [desc]
    required: [true/false]
---

# /[command-name] Command

[Purpose statement]

## Process

1. [Agent delegation or direct action]
2. [Output formatting]
3. [Present results]

## Output

[What gets delivered]

## Examples

[Invocation examples]
```

**Standard Tier (100-200 lines):**
```markdown
---
description: [one-line]
arguments: [...]
---

# /[command-name] Command

[Purpose statement]

## Agent Routing

| Phase | Agent | Responsibility |
|-------|-------|----------------|

## Workflow

### Phase 0: Setup (Main Session)
### Phase N: [Name] ([agent])
### Phase N+1: Present (Main Session)

## Error Handling

| Phase | Failure Mode | Recovery |
|-------|-------------|----------|

## Output

[Deliverable format]

## Validation Checklist

- [ ] [Criterion]

## Examples
```

**Complex Tier (200-350 lines):**
All Standard sections, plus:
```markdown
## Context Management

| Setting | Value |
|---------|-------|

## Tool Enforcement

| Agent | CAN Use | CANNOT Use |
|-------|---------|------------|

## Context Budget (estimate)

| Component | Est. Tokens |
|-----------|------------|

## Checkpoint Protocol (if >4 phases)

[Checkpoint file path and resume instructions]

## Batch Limits (if processing multiple items)

| Setting | Value |
|---------|-------|
```

**3. Apply enforcement rules during generation:**

| Rule | Check |
|------|-------|
| **Size limit** | Count lines. Warn if exceeding tier max. |
| **No inline code** | If code is needed, create a skill script reference instead. |
| **No duplicate knowledge** | If schema/rubric content appears, replace with skill reference. |
| **Delegation prompt length** | Each delegation prompt < 60 lines. If longer, extract detail to skill. |
| **Error handling exists** | At least one failure mode per delegating phase. |
| **Temp dir defined** | If any intermediate files are created. |
| **Batch limits set** | If processing multiple items. |

### Phase 4: Register the Command

Commands placed in `.claude/commands/` are discovered automatically -- no registration file is required for the command to run. For discoverability, keep your `CLAUDE.md` honest:

1. **Read current `CLAUDE.md`.**
2. **If you maintain a commands list there**, add an entry following the existing format:
   ```markdown
   | `/command-name` | [Description] |
   ```
3. **If the command introduces new agents or skills**, confirm those are reflected in `CLAUDE.md`'s routing table and the relevant agent frontmatter.

### Phase 5: Confirm & Report

Display:

```markdown
## Command Created: /[command-name]

**File:** `.claude/commands/[command-name].md`
**Tier:** [Minimal/Standard/Complex] ([N] lines)
**Agents:** [list]
**Phases:** [count]

### Structure
- Frontmatter: description + [N] arguments
- Phases: [list with agent assignments]
- Error handling: [N] failure modes covered
- Context management: [temp dir / batch limits / checkpoint -- as applicable]

### Enforcement Checks
- [ ] Size: [N] lines (tier max: [M]) -- [PASS/WARN]
- [ ] No inline code -- [PASS/extracted to skill]
- [ ] No duplicate knowledge -- [PASS/references only]
- [ ] Delegation prompts within limits -- [PASS/WARN]
- [ ] All agents exist -- [PASS/MISSING: {list}]
- [ ] All skills exist -- [PASS/MISSING: {list}]
- [ ] Security: External data handling addressed -- [PASS/N/A]

### Test Invocation
```
/[command-name] [example args]
```

### Next Steps
1. Review generated command
2. Create missing agents/skills if flagged
3. Test with real data
4. Iterate based on execution
```

---

## Anti-Pattern Prevention

During generation, actively check for and prevent these patterns:

| Anti-Pattern | Detection | Prevention |
|---|---|---|
| **Size ceiling** | Line count > tier max | Warn and suggest extraction targets |
| **Inline code** | JS/Python/SQL blocks in command | Move to skill `scripts/` |
| **Delegation bloat** | Delegation prompt > 60 lines | Trim to WHAT-not-HOW; reference agent spec |
| **Duplicate content** | Schema/rubric text matching existing skill | Replace with skill reference |
| **No checkpoint** | >4 phases and no checkpoint section | Add checkpoint protocol |
| **Missing security context** | Command processes external data with no trust warnings | Add Security Notes section; verify delegated agents have security-baseline |

---

## Decision Framework: Command vs Agent vs Skill

When a user describes something to build, help them determine the right artifact:

| If the user wants... | Build a... | Because... |
|---|---|---|
| A workflow someone invokes with `/name` | **Command** | Orchestrates agents through phases |
| A new domain expert that receives delegated work | **Agent** (`/new-agent`) | Has own context, tools, and boundaries |
| Reusable knowledge or scripts agents reference | **Skill** (`/build-skill`) | Loaded on-demand, reduces duplication |
| A command AND its supporting agent/skill | **All three** | Start with skill, then agent, then command |

---

## Reference Documents

Before generating, consult:
- `CLAUDE.md` -- available agents, routing table, command list
- `.claude/skills/security-baseline/SKILL.md` -- security skill loaded by all agents

---

## Examples

### Example 1: Minimal Command
```
/build-command lead-qualify
```
Interview reveals: single delegation to a content/research agent, simple output. Generates Minimal tier.

### Example 2: Standard Command
```
/build-command generate-report
```
Interview reveals: 3 phases (gather data -> analyze -> format), 2 agents. Generates Standard tier with error handling.

### Example 3: Complex Command
```
/build-command site-rebuild
```
Interview reveals: 6 phases, 4 agents, conditional paths, browser automation. Generates Complex tier with context budget, tool enforcement, and checkpoint protocol.
