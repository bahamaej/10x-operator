---
name: build-skill
description: This skill should be used when creating a new skill for your workspace. Guides through interview, invocation mode, isolation decisions, skill structure creation, and content generation.
argument-hint: "[skill-name]"
user-invocable: true
---

# Build Skill

Create a new skill for your workspace. Skills are instruction packages that Claude auto-loads when relevant, NOT agents (though with `context: fork`, skills can run as isolated subagents).

---

## Critical Distinction: Skills vs Agents

| Aspect | Agent | Skill (inline) | Skill (context: fork) |
|--------|-------|----------------|----------------------|
| What | Autonomous worker | Instruction package | Isolated subagent |
| Model/Tools | Has own settings | Inherits from caller | Can override model, grant tools |
| Invocation | Explicit delegation | Auto-loaded or `/name` | Auto-loaded or `/name` |
| Structure | Single `.md` in `agents/` | Folder with SKILL.md + resources | Same folder structure |
| Frontmatter | name, description, model, tools, etc. | name, description + up to 8 more fields | Same 10 fields available |

**Key:** Skills support 10 frontmatter fields (name, description, argument-hint, user-invocable, disable-model-invocation, allowed-tools, model, context, agent, hooks). Most skills only need name + description.

---

## Input

Parse from `$ARGUMENTS` or gather via questions:

1. **Skill Name** (required) - kebab-case identifier (e.g., `lead-scoring`, `pdf-editor`)
2. **Purpose** (required) - What capability does this skill provide?
3. **Use Cases** (required) - Concrete examples of how this skill would be used
4. **Bundled Resources** (optional) - scripts, references, assets needed

If any required information is missing, ask the user before proceeding.

---

## Workflow

### Phase 1: Understand the Skill with Concrete Examples

**Goal:** Gain clear understanding of skill functionality through concrete usage examples.

1. **Parse user input** for skill name and initial purpose
2. **Ask clarifying questions** focused on USE CASES:
   - "What specific capability should this skill provide?"
   - "Can you give 2-3 examples of how this skill would be used?"
   - "What would a user say that should trigger this skill?"
3. **Conclude** when clear sense of functionality is established
4. **Security assessment:**
   - "Does this skill process external or untrusted data (web content, API responses, client documents)?"
   - If YES: generated SKILL.md must include a "## Security Considerations" section
   - If YES for scripts: scripts must use environment variables for credentials

**Example Questions:**
```
For a lead-scoring skill:
- "What criteria determine lead quality?"
- "What data points are available for scoring?"
- "What format should scored leads be returned in?"
```

### Phase 1.5: Determine Invocation Mode

**Goal:** Decide who can invoke this skill and how it appears.

**Ask one question:** "Who triggers this skill: the user explicitly, Claude automatically, or both?"

Then apply pattern-matching to recommend the right setting:

| Signal from Phase 1 | Recommended Setting | Why |
|---|---|---|
| Calls paid APIs (OpenAI, external services) | `disable-model-invocation: true` | Prevents accidental cost from auto-loading |
| Destructive or irreversible actions (deploy, delete, migrate) | `disable-model-invocation: true` | User must opt in |
| Provides reference knowledge (schemas, policies, checklists) | `user-invocable: false` | Background knowledge agents load automatically |
| Security/compliance rules loaded by all agents | `user-invocable: false` | Never manually invoked, always auto-loaded |
| General-purpose capability (scoring, formatting, analysis) | No extra fields (defaults) | Available everywhere |

If `disable-model-invocation: true`, ask: "What arguments does the user pass?" to set `argument-hint`.

### Phase 2: Plan Reusable Contents

**Goal:** Identify what bundled resources would be helpful for repeated execution.

For each use case example, analyze:
1. How would you execute this from scratch?
2. What would be helpful when doing this repeatedly?
3. What edge cases, fragile dependencies, or silent-failure modes commonly trip this up? (Seeds the generated `## Gotchas` section; ask the user if none are obvious.)

**Identify needed resources:**

| Resource Type | When to Include | Examples |
|---------------|-----------------|----------|
| **scripts/** | Same code rewritten repeatedly; deterministic reliability needed | `rotate_pdf.py`, `calculate_score.py` |
| **references/** | Documentation needed during execution | `schema.md`, `api_docs.md`, `policies.md` |
| **assets/** | Templates or files used in output | `template.docx`, `logo.png`, `boilerplate/` |

### Phase 2.5: Context & Isolation

**Goal:** Determine whether the skill should run inline or in an isolated subagent.

**Decision tree (apply the first matching rule):**

1. Does the skill need the caller's conversation history to work? -> **Inline** (stop here)
2. Does it do heavy research, web scraping, or multi-file reading? -> **Fork**
3. Does it generate large intermediate artifacts (DOM snapshots, API responses)? -> **Fork**
4. Does it run a multi-step pipeline that produces one final result? -> **Fork**
5. Is it lightweight reference knowledge or a checklist? -> **Inline**
6. Default: **Inline**

If forking, ask two follow-ups:
- "Which agent type?" `Explore` (research/reading), `Plan` (planning), or a custom agent from `.claude/agents/`
- "Should it use a faster/cheaper model?" `haiku` for high-volume tasks, `sonnet` for most, `opus` for complex reasoning

**Critical note for forked skills:** The subagent starts fresh with no conversation history. The SKILL.md content becomes its entire prompt. Ensure the skill body is self-contained: include all necessary context, not references to "the above" or "as discussed."

### Phase 3: Create Skill Structure

1. **Create folder** at `.claude/skills/[skill-name]/`
2. **Create subdirectories** based on Phase 2:
   - `scripts/` (if deterministic code needed)
   - `references/` (if documentation needed)
   - `assets/` (if templates/files for output)
3. **Create SKILL.md** with:
   - YAML frontmatter with applicable fields (always name + description; add others only if needed)
   - "When to Use" section with third-person triggers
   - Imperative instructions
   - Bundled resource references
   - Concrete examples

**SKILL.md Frontmatter (include only applicable fields):**
```yaml
---
name: [skill-name]
description: This skill should be used when [trigger description].
# Include only if determined in Phase 1.5:
# argument-hint: "[expected arguments]"
# disable-model-invocation: true
# user-invocable: false
# Include only if determined in Phase 2.5:
# context: fork
# agent: Explore
# model: sonnet
# Include only if determined in Phase 3.5:
# allowed-tools: ["Read", "Grep", "Glob"]
# hooks:
#   PreToolUse:
#     - matcher: "Bash"
#       hooks:
#         - type: command
#           command: "${CLAUDE_SKILL_DIR}/scripts/validate.sh"
---
```

**Frontmatter validation:**
- `name`: max 64 chars, pattern `^[a-z0-9-]+$`, must not contain "anthropic" or "claude"
- `description`: max 1024 chars, no XML tags

**SKILL.md body:** Follow the detailed structure in Phase 4. The body must include at minimum: `# Title`, `## When to Use`, `## Instructions`, and `## Examples`.

### Phase 3.5: Hooks & Tool Permissions

**Goal:** Determine if the skill needs scoped hooks or explicit tool grants.

**Hooks (apply if the skill matches these patterns):**

| Pattern | Hook Type | Example |
|---|---|---|
| Skill runs shell commands that need safety checks | `PreToolUse` on `Bash` | Validate commands before execution |
| Skill writes files that need format validation | `PostToolUse` on `Write` | Verify output schema after creation |
| Skill needs one-time environment setup | Any hook with `once: true` | Load API keys, check dependencies |

Only ask about hooks if Phase 1 revealed validation or setup needs. Most skills do not need hooks.

**On-demand vs always-on: hooks in skill frontmatter load on-demand.** Hooks declared in a skill's `hooks:` frontmatter are scoped to the skill's lifecycle: they activate only while the skill is loaded and are cleaned up when it finishes. This is the lighter-weight path versus an always-on hook registered in `settings.json` (which fires for every tool call regardless of which skill is active). Prefer skill-frontmatter hooks when the behavior should only apply while the skill is in use. `once: true` (run once per session, then remove) is honored ONLY in skill frontmatter; it is ignored in settings files and agent frontmatter.

When a skill DOES register a hook, command paths must use portable substitution (`${CLAUDE_SKILL_DIR}` for skill-bundled scripts, never a hardcoded absolute path), and any command referencing a script file should use the fail-open wrapper (`test -f <script> && <cmd> || true`) so a missing script never blocks the tool call. Source: [Hooks in skills and agents](https://code.claude.com/docs/en/hooks#hooks-in-skills-and-agents).

**Tool permissions (pattern matching):**

| Pattern | Recommendation |
|---|---|
| Skill is primarily a script runner | `allowed-tools: ["Bash"]` |
| Skill is primarily a codebase scanner | `allowed-tools: ["Read", "Grep", "Glob"]` |
| Skill uses many tools depending on context | Do NOT set `allowed-tools` (inherit from caller) |
| Skill is reference knowledge only | Do NOT set `allowed-tools` |

**CAUTION:** `allowed-tools` is an **additive grant**: it auto-approves listed tools but does NOT restrict access to others. Setting it too narrow creates a false sense of restriction. When in doubt, omit it.

**String substitutions (apply automatically):**
If the skill references its own scripts or assets, use `${CLAUDE_SKILL_DIR}` for portable paths (never hardcode `.claude/skills/name/`):
```markdown
Run: `python3 ${CLAUDE_SKILL_DIR}/scripts/analyze.py $1`
```

Available: `$ARGUMENTS`, `$1`/`$2`/etc., `${CLAUDE_SESSION_ID}`, `${CLAUDE_EFFORT}`, `${CLAUDE_SKILL_DIR}`, and dynamic context injection.

**State persistence across invocations (apply if the skill must remember data between runs)** (caches, installed dependencies, generated artifacts, prior-run output):

| Skill distribution | Where to persist state | Resolves to |
|---|---|---|
| Repo-local skill (`.claude/skills/`), the default | `${CLAUDE_PROJECT_DIR}/...` (e.g. a project-local `/tmp/` or a tracked state dir) | The project root Claude Code launched from |
| Skill distributed as part of an installed plugin | `${CLAUDE_PLUGIN_DATA}` | A persistent dir that survives plugin updates; created automatically on first reference |

`${CLAUDE_PLUGIN_DATA}` is plugin-scoped: it only resolves when the skill ships inside an installed plugin (it is undefined for a bare repo-local skill). Never persist state in `${CLAUDE_SKILL_DIR}`; that path is treated as ephemeral and changes on plugin update. Source: [Plugins reference (Environment variables)](https://code.claude.com/docs/en/plugins-reference).

### Phase 4: Generate Skill Content

**Decision Point:** Does the skill require complex instruction engineering (multi-step workflows, nuanced decision logic, specialized domain knowledge)?

**If YES:** Draft the SKILL.md with extra care, or hand the drafting to a writing-focused agent with the structure and quality rules below.

**If NO:** Generate the SKILL.md directly using the structure and quality rules below.

**SKILL.md Body Structure (strict section order):**

```
# [Skill Name]                          <- H1, matches frontmatter name
[One sentence: what this skill provides]

## When to Use                          <- REQUIRED: triggers for auto-loading
This skill should be used when:
- [Trigger 1: specific, keyword-rich]
- [Trigger 2]
- [Trigger 3]

## When NOT to Use                      <- Include if confusion with other skills is likely
- [Anti-trigger: what this skill does NOT handle]

## Instructions                         <- REQUIRED: imperative, step-by-step
[Core workflow. "Do X" not "You should do X".]
[If multi-step, use numbered lists.]
[If branching logic, use decision tables.]

## Bundled Resources                    <- Include only if skill has scripts/references/assets
### scripts/
- `name`: purpose, invocation: `${CLAUDE_SKILL_DIR}/scripts/name.py $1`
### references/
- `name.md`: what it contains, when to read it
### assets/
- `name`: how to use

## Examples                             <- At least one concrete example
**Input:** "[realistic user request]"
**Expected:** [what Claude does, step by step]

## Gotchas                              <- RECOMMENDED: edge cases, fragile behaviors, things that commonly break
- [Edge case or failure mode: what breaks, and the safe handling]
- [Fragile dependency, e.g. "DOM refs invalidate after navigation; re-snapshot"]
- [Idempotency / re-run note, rate limit, or silent-failure mode worth flagging]

## Security Considerations              <- Include ONLY if skill processes external data
- [Trust boundaries for this skill's data sources]
```

**Approved alternate: operation-based skills.** A skill that exposes several named operations may use `## How to invoke` + `## Operation N` (each with `### Method` and `### Structured output`) + `## Quality bar` + `## Inspired by` in place of the standard `## Instructions` / `## Examples` headers, as long as the `description` carries the trigger keywords. The operator-library skills (`decision-toolkit`, `problem-solver`, `offer-builder`, and the rest) follow this shape; match it when a skill is a toolkit of discrete operations rather than one linear workflow.

**Generation Quality Rules:**

1. **Description is the most important line.** It determines auto-loading. Include domain keywords. Format: "This skill should be used when [specific trigger with keywords]."
2. **"When to Use" must be specific.** Bad: "when working with data." Good: "when scoring job listings against the rubric."
3. **Instructions are imperative and minimal.** Claude is already smart; tell it WHAT to do, not HOW to think. Omit obvious steps.
4. **Progressive disclosure.** Core instructions in SKILL.md. Detailed schemas, policies, edge cases in `references/`. If SKILL.md approaches 400 lines, extract.
5. **Scripts over generation.** If the skill would make Claude write the same code each time, put it in `scripts/` and reference via `${CLAUDE_SKILL_DIR}/scripts/`.
6. **Use `$ARGUMENTS` for input.** If the skill always takes an argument, reference it: "Analyze the target: $ARGUMENTS"
7. **No AI cliches** in generated content (delve, tapestry, realm, unleash, leverage, harness, robust, seamless).
8. **Populate `## Gotchas` from the interview.** Use the edge cases surfaced in Phase 2 step 3. If genuinely none exist, omit the section rather than padding it with generic filler.

### Phase 5: Confirm & Report

Display completion summary including:
- File path created
- Frontmatter fields used (and why)
- Trigger conditions (when skill auto-loads)
- Bundled resources structure
- Example trigger phrase

---

## Output

After successful execution, report:

```markdown
## Skill Created: [skill-name]

**Location:** `.claude/skills/[skill-name]/`

### Structure
```
[skill-name]/
├── SKILL.md
├── scripts/ (if applicable)
├── references/ (if applicable)
└── assets/ (if applicable)
```

### Frontmatter
```yaml
name: [skill-name]
description: [description]
[other fields if applicable]
```

### Triggers (auto-loads when)
- [Trigger condition 1]
- [Trigger condition 2]

### Example Usage
"[Example phrase that would trigger this skill]"

### Next Steps
1. Test skill activation with real tasks
2. Add scripts/references/assets as needed
```

---

## Frontmatter Decision Summary

After all interview phases, select frontmatter fields using this consolidated checklist:

| Field | Include When | Default |
|---|---|---|
| `name` | Always | Required |
| `description` | Always | Required |
| `argument-hint` | Skill takes explicit arguments from user | Omit |
| `disable-model-invocation` | Paid APIs, destructive actions, heavy operations | `false` |
| `user-invocable` | Set `false` for background knowledge skills | `true` |
| `context` | Heavy research, large intermediate artifacts, pipeline skills | Inline |
| `agent` | Only with `context: fork` | Omit |
| `model` | Only with `context: fork` when non-default model needed | Inherited |
| `allowed-tools` | Script-runner or scanner skills with predictable tool usage | Inherited |
| `hooks` | Validation gates or one-time setup needs | Omit |

**Most skills need only `name` + `description`.** Add fields only when a specific interview answer justifies them.

## Description Templates by Skill Type

When generating the `description` field, match the skill's category to a template:

| Skill Type | Description Pattern |
|---|---|
| **Operational** (scoring, qualifying, routing) | "This skill should be used when [action]ing [objects] based on [criteria]." |
| **Integration** (API, MCP, external service) | "This skill should be used when [action]ing with [service] for [purpose]." |
| **Content** (drafting, editing, formatting) | "This skill should be used when [creating/editing] [content type] for [audience/platform]." |
| **Security/Compliance** (validation, auditing) | "This skill should be used when [checking/validating] [target] for [concern]." |
| **Research** (analysis, synthesis, extraction) | "This skill should be used when [researching/analyzing] [domain] to produce [output]." |
| **Tool wrapper** (script runner, CLI wrapper) | "This skill should be used when [action]ing [objects] using [tool/script]." |

## Examples

### Example 1: Minimal (name + description only)
`/build-skill lead-scoring`: Scoring instructions, `scripts/calculate_score.py`

### Example 2: Manual-Only (invocation control)
`/build-skill deploy-production`: `disable-model-invocation: true`, `argument-hint: "[environment]"`

### Example 3: Isolated (context: fork)
`/build-skill codebase-analysis`: `context: fork`, `agent: Explore`, `model: sonnet`

### Example 4: With Hooks
`/build-skill secure-deploy`: `hooks:` with PreToolUse Bash validation

---

## Universal-Skill Pattern (security-baseline)

The `security-baseline` skill is a special skill that ALL agents include via `skills: [security-baseline]` in their frontmatter. This pattern exists because:

1. **Rules files do NOT load for subagents.** Only the main session gets `.claude/rules/` content
2. **Skills listed in frontmatter DO load for subagents.** This is the officially supported mechanism
3. **Single source of truth.** Security content lives in one skill, not duplicated across every agent spec

When creating new skills that should apply universally to all agents (like security), follow this same pattern:
- Create the skill in `.claude/skills/[name]/`
- Add it to ALL agent frontmatter `skills:` lists
- Optionally create a `.claude/rules/[name].md` for main-session coverage

---

## Iteration Workflow

After creating a skill, users may request improvements:

1. **Use the skill** on real tasks
2. **Notice struggles** or inefficiencies
3. **Identify improvements** to SKILL.md or bundled resources
4. **Implement changes** by editing files directly
5. **Test again** with similar tasks

Common iteration patterns:
- Add missing edge case handling to instructions
- Add scripts for repeatedly generated code
- Move verbose details from SKILL.md to references/
- Add concrete examples for unclear behaviors
