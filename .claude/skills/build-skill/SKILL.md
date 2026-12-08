---
name: build-skill
description: "Builds a new skill for your workspace: interviews you about the use case, picks how it is invoked and whether it runs isolated, creates the folder and SKILL.md, and writes a description that says what the skill does and when to use it. Use when you want to create a new skill, a reusable capability, a saved set of steps or a slash command, or wants to turn how they deliver their service into skills (\"turn my process into skills\", \"make skills from how I work with clients\")."
license: MIT
argument-hint: "[skill-name]"
---

# Build skill

Create a new skill for your workspace. A skill is a folder with a `SKILL.md` page of instructions that the assistant loads when the work matches. It is not an agent (though in Claude Code a skill can run as an isolated subagent with `context: fork`). The format is the open Agent Skills format, so the same folder works in any tool that reads it.

---

## Critical Distinction: Skills vs Agents

| Aspect | Agent | Skill (inline) | Skill (context: fork) |
|--------|-------|----------------|----------------------|
| What | Autonomous worker | Instruction package | Isolated subagent |
| Model/Tools | Has own settings | Inherits from caller | Can grant tools |
| Invocation | Explicit delegation | Loaded when relevant, or asked for by name (`/name` in Claude Code) | Same |
| Structure | Single `.md` in `agents/` | Folder with SKILL.md + resources | Same folder structure |
| Frontmatter | name, description, tools, etc. | name, description, license + a few optional fields | Same |

**Key:** The kit's skills use `name`, `description` and `license`, plus `argument-hint` when the skill takes an argument. Claude Code adds a few optional keys (`disable-model-invocation`, `user-invocable`, `allowed-tools`, `context`, `agent`, `hooks`). Most skills need only the first three. Never pin a model in a skill: the person's own tool settings decide.

---

## Input

Parse from the argument (`$ARGUMENTS` in Claude Code) or gather via questions:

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

### Phase 1 (service path): Turn their service into skills

When the person wants their delivery method as skills, start from one real job, not from a skill name.

1. Ask them to walk through their most recent client job from first contact to the last invoice, in their own words. Ask "what happened next?" until the job is done.
2. Read it back as a numbered list of steps. Mark the steps they do the same way for every client; those are the candidates. One-off steps are not.
3. For each candidate, ask what goes in, what comes out, and what they check before calling it done. Their checks become the skill's "how to check the result".
4. Show the candidates and suggest building the one they repeat most first. Steps that always run together become one skill.
5. Build each chosen skill through the phases below, one at a time. Save their method itself, the numbered steps, in `business/offers/` beside the offer it delivers, so the skills and the method point to each other.
6. These skills run when the person asks for the job in plain words, so leave `disable-model-invocation` off. When done, tell them the words that start each skill, not the folder it sits in.

### Phase 1.5: Determine Invocation Mode

**Goal:** Decide who can invoke this skill and how it appears.

**Ask one question:** "Who triggers this skill: the person explicitly, the assistant automatically, or both?"

Then apply pattern-matching to recommend the right setting:

| Signal from Phase 1 | Recommended Setting | Why |
|---|---|---|
| Calls paid services, or does something irreversible (send, deploy, delete) | No extra fields; put a stop in the steps that asks before the paid call or the irreversible step | The assistant can still find and start the skill when the work calls for it; the stop is where the person's yes matters. Use `disable-model-invocation: true` (Claude Code) only when merely starting the skill is itself irreversible |
| Provides reference knowledge (schemas, policies, checklists) | `user-invocable: false` (Claude Code) | Background knowledge loaded automatically |
| Security/compliance rules loaded by all agents | `user-invocable: false` (Claude Code) | Never manually invoked, always auto-loaded |
| General-purpose capability (scoring, formatting, analysis) | No extra fields (defaults) | Available everywhere (a skill is user-invocable by default, so do not write `user-invocable: true`) |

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
| **scripts/** | Same code rewritten repeatedly; deterministic reliability needed | `rotate_pdf.py`, `calculate_score.py` (example names) |
| **references/** | Documentation needed during execution. A business's own details (its names, prices, accounts, preferences) go in one `references/<noun>-setup.md` file, which updates never overwrite | `schema.md`, `api_docs.md`, `<noun>-setup.md` |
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
- Do not ask about or set a model. Skills in this kit carry no model pin.

**Critical note for forked skills:** The subagent starts fresh with no conversation history. The SKILL.md content becomes its entire prompt. Ensure the skill body is self-contained: include all necessary context, not references to "the above" or "as discussed."

### Phase 3: Create Skill Structure

1. **Create folder** at `.claude/skills/[skill-name]/` (the folder name must equal the `name` in the frontmatter)
2. **Create subdirectories** based on Phase 2:
   - `scripts/` (if deterministic code needed)
   - `references/` (if documentation needed)
   - `assets/` (if templates/files for output)
3. **Create SKILL.md** with:
   - YAML frontmatter with applicable fields (always name, description and `license: MIT`; add others only if needed)
   - "When to Use" section with triggers
   - Imperative instructions
   - Bundled resource references
   - Concrete examples

**SKILL.md Frontmatter (include only applicable fields):**
```yaml
---
name: [skill-name]
description: "[What the skill does, in one sentence. Use when [the situations and phrases that should bring it up].]"
license: MIT
# Include only if determined in Phase 1.5:
# argument-hint: "[expected arguments]"
# disable-model-invocation: true
# user-invocable: false
# Include only if determined in Phase 2.5:
# context: fork
# agent: Explore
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
- `name`: max 64 chars, pattern `^[a-z0-9-]+$`, must not contain "anthropic" or "claude", and must equal the folder name
- `description`: one string under 1024 characters, no XML tags. It says what the skill does and when to use it, with the phrases a person would say folded in
- `license: MIT` line present
- No `model` pin, and no keys outside the open Agent Skills format or Claude Code's documented skill keys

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
If the skill references its own scripts or assets, use `${CLAUDE_SKILL_DIR}` for portable paths (never hardcode `.claude/skills/<skill-name>/`). `${CLAUDE_SKILL_DIR}` means this skill's own folder; if your tool does not fill it in, use that folder's path:
```markdown
Run: `python3 ${CLAUDE_SKILL_DIR}/scripts/analyze.py $1`

Scripts must run on Python 3.9 with the standard library only, on macOS, Linux and Windows. Avoid macOS-only commands (`pbcopy`, `open`, `osascript`, `sed -i ''`); do the job in Python or write a plain instruction instead.
```

Available: `$ARGUMENTS`, `$1`/`$2`/etc., `${CLAUDE_SESSION_ID}`, `${CLAUDE_EFFORT}`, `${CLAUDE_SKILL_DIR}`, and dynamic context injection.

**State persistence across invocations (apply if the skill must remember data between runs)** (caches, installed dependencies, generated artifacts, prior-run output):

| Skill distribution | Where to persist state | Resolves to |
|---|---|---|
| Repo-local skill (`.claude/skills/`), the default | `${CLAUDE_PROJECT_DIR}/...` (e.g. a state folder inside the project) | The project root Claude Code launched from |
| Skill distributed as part of an installed plugin | `${CLAUDE_PLUGIN_DATA}` | A persistent dir that survives plugin updates; created automatically on first reference |

`${CLAUDE_PLUGIN_DATA}` is plugin-scoped: it only resolves when the skill ships inside an installed plugin (it is undefined for a bare repo-local skill). Never persist state in `${CLAUDE_SKILL_DIR}`; that path is treated as ephemeral and changes on plugin update. Source: [Plugins reference (Environment variables)](https://code.claude.com/docs/en/plugins-reference).

### Phase 4: Generate Skill Content

Write the SKILL.md using the structure and quality rules below.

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

## Instructions                         <- REQUIRED: imperative; the outcome, the constraints, how to check the result
[Core workflow. "Do X" not "You should do X".]
[Numbered steps only where the order matters.]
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

**Approved alternate: operation-based skills.** A skill that exposes several named operations may use `## How to invoke` + `## Operation N` (each with `### Method` and `### Structured output`) + `## Quality bar` + `## Inspired by` in place of the standard `## Instructions` / `## Examples` headers, as long as the `description` carries the trigger keywords. The operator-library skills in the thinking and revenue packs (`decision-toolkit`, `problem-solver`, `offer-builder`, and the rest) follow this shape; match it when a skill is a toolkit of discrete operations rather than one linear workflow.

**Generation Quality Rules:**

1. **Description is the most important line.** It decides whether the skill is found. Say what the skill does, then when to use it, and fold the phrases a person would say into the same string ("Use when the person says..."). Keep it one string under 1024 characters, and keep every claim true to what the skill does.
2. **"When to Use" must be specific.** Bad: "when working with data." Good: "when scoring job listings against the rubric."
3. **Instructions are imperative and minimal.** Claude is already smart; tell it WHAT to do, not HOW to think. Omit obvious steps.
4. **Progressive disclosure.** Core instructions in SKILL.md. Detailed schemas, policies, edge cases in `references/`. If SKILL.md approaches 400 lines, extract.
5. **Scripts over generation.** If the skill would make Claude write the same code each time, put it in `scripts/` and reference via `${CLAUDE_SKILL_DIR}/scripts/`.
6. **Use `$ARGUMENTS` for input.** If the skill always takes an argument, reference it: "Analyze the target: $ARGUMENTS".
7. **Plain invocation.** Write "run the x skill (`/x` in Claude Code)", never only "run `/x`", and title the page with the skill's plain name. Remove em dashes and spaced double hyphens.
8. **No AI cliches** in generated content (delve, tapestry, realm, unleash, leverage, harness, robust, seamless).
9. **Populate `## Gotchas` from the interview.** Use the edge cases surfaced in Phase 2 step 3. If genuinely none exist, omit the section rather than padding it with generic filler.

### Phase 5: Confirm & Report

Display completion summary including:
- File path created
- Frontmatter fields used (and why)
- Trigger conditions (when the skill is picked up)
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

### Triggers (picked up when)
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
| `license` | Always (`MIT`) | Required |
| `argument-hint` | Skill takes explicit arguments from user | Omit |
| `disable-model-invocation` | Paid APIs, destructive actions, heavy operations | `false` |
| `user-invocable` | Set `false` for background knowledge skills | `true` |
| `context` | Heavy research, large intermediate artifacts, pipeline skills | Inline |
| `agent` | Only with `context: fork` | Omit |
| `allowed-tools` | Script-runner or scanner skills with predictable tool usage | Inherited |
| `hooks` | Validation gates or one-time setup needs | Omit |

**Most skills need only `name`, `description` and `license`.** Add fields only when a specific interview answer justifies them.

## Description Templates by Skill Type

When generating the `description` field, match the skill's category to a template:

| Skill Type | Description Pattern |
|---|---|
| **Operational** (scoring, qualifying, routing) | "[Action]s [objects] based on [criteria]. Use when [situations and phrases]." |
| **Integration** (API, MCP, external service) | "Works with [service] to [purpose]. Use when [situations and phrases]." |
| **Content** (drafting, editing, formatting) | "[Creates/Edits] [content type] for [audience/platform]. Use when [situations and phrases]." |
| **Security/Compliance** (validation, auditing) | "[Checks/Validates] [target] for [concern]. Use when [situations and phrases]." |
| **Research** (analysis, synthesis, extraction) | "[Researches/Analyzes] [domain] to produce [output]. Use when [situations and phrases]." |
| **Tool wrapper** (script runner, CLI wrapper) | "[Action]s [objects] using [tool/script]. Use when [situations and phrases]." |

## Examples

### Example 1: Minimal (name + description only)
"Build a skill called lead-scoring" (or `/build-skill lead-scoring` in Claude Code): scoring instructions, optionally a `scripts/<scoring-script>.py`

### Example 2: Manual-Only (invocation control)
"Build a skill called deploy-production": `disable-model-invocation: true`, `argument-hint: "[environment]"`

### Example 3: Isolated (context: fork)
"Build a skill called codebase-analysis": `context: fork`, `agent: Explore`

### Example 4: With Hooks
"Build a skill called secure-deploy": `hooks:` with PreToolUse Bash validation

---

## Universal-Skill Pattern (security-baseline)

The `security-baseline` skill is a special skill that ALL agents include via `skills: [security-baseline]` in their frontmatter. This pattern exists because:

1. **Do not rely on rules files alone for subagents.** Whether a rules file reaches a subagent depends on the tool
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
