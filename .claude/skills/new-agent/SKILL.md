---
name: new-agent
description: This skill should be used when creating a new agent for your workspace. Guides through requirements gathering, configuration, agent file generation with YAML frontmatter and IWO structure, and registration in the CLAUDE.md routing table.
argument-hint: "[agent-name]"
user-invocable: true
---

# New Agent

Create a new agent for your workspace with proper YAML frontmatter, IWO structure (Inputs / Workflow / Outputs), and a routing entry in `CLAUDE.md`.

---

## Input

Parse from `$ARGUMENTS` or gather via questions:

1. **Agent Name** (required) - kebab-case identifier (e.g., `lead-scorer`, `content-reviewer`)
2. **Agent Purpose** (required) - What the agent does and why
3. **Agent Type** (infer if not provided):
   - `operational` - Project management, client work, deliverables
   - `development` - Code, automation, integrations
   - `research` - Analysis, synthesis, investigation
   - `content` - Writing, editing, content creation
4. **Model Override** (optional) - Default is `opus`, can specify `sonnet` or `haiku`

If any required information is missing, ask the user before proceeding.

---

## Workflow

### Phase 1: Gather Requirements

1. **Parse user input** for agent name and purpose
2. **Ask clarifying questions** if needed:
   - What is the primary function of this agent?
   - What inputs will it receive?
   - What outputs should it produce?
   - Are there any specific boundaries or limitations?
   - Does it process external or untrusted data? (web pages, API responses, client documents)

### Phase 2: Determine Configuration

1. **Assign color** based on agent type (only use available colors: red, blue, green, yellow, purple, orange, pink, cyan):
   | Type | Color |
   |------|-------|
   | operational (project/client) | blue |
   | operational (CRM/leads) | green |
   | content | purple |
   | product | red |
   | development (automation) | orange |
   | development (code) | cyan |
   | research | pink |

2. **Set model** (default: opus, or user-specified override)

3. **Determine `tools`** (a comma-separated list; leaving it out makes the agent inherit every tool) based on agent needs:
   - File operations: `Read`, `Write`, `Edit`
   - Search: `Grep`, `Glob`
   - Execution: `Bash`
   - Delegation: `Task`
   - Web: `WebFetch`, `WebSearch` (only if needed)

4. **Assess maturity level** (for documentation purposes):
   - **Level 3-4**: Single-purpose, straightforward workflow
   - **Level 5**: Multi-step with conditionals
   - **Level 6**: Requires delegation to other agents

### Phase 3: Generate Agent File

1. **Create file** at `.claude/agents/[agent-name].md`

2. **Structure with YAML frontmatter:**
   ```yaml
   ---
   name: [agent-name]
   description: [one-line description]
   tools: Read, Grep, Glob
   model: opus
   memory: project
   skills: [security-baseline]
   color: [assigned color]
   ---
   ```

   > **Note:** Use only keys Claude Code knows: `name`, `description`, `tools`, `disallowedTools`, `model` (`sonnet`, `opus`, `haiku` or `inherit`), plus `skills`, `memory` and `color`. An unknown key, such as `allowed_tools`, is silently ignored and the agent then inherits every tool. A read-only agent must not list `Write`, `Edit` or `Bash`.

   > **Note:** `memory: project` gives the agent persistent memory at `.claude/agent-memory/<name>/`. The agent can read/write files there to accumulate knowledge across sessions.

   > **Note:** `skills: [security-baseline]` is MANDATORY for all agents. This skill provides prompt injection defense, data handling rules, and trust boundaries. Rules files do NOT load for subagents; only skills listed in frontmatter are available. Never omit this field.

   > **Hooks are optional and omitted by default.** If you later want lifecycle hooks (e.g. a `Stop` hook), add them only with a portable, fail-open command (`command: "test -f \"$CLAUDE_PROJECT_DIR/.claude/scripts/your-hook.sh\" && bash \"$CLAUDE_PROJECT_DIR/.claude/scripts/your-hook.sh\" || true"`) so a missing script never blocks the agent. Never hardcode a bare repo-relative script path into generated agents; on a fresh clone that path may not exist.

3. **Include IWO sections:**
   - Purpose with Mission Statement
   - Workflow with phases
   - Inputs (required and optional)
   - Outputs (files, data, triggers)
   - Error Handling
   - Boundaries
   - Validation Checklist

   **Do NOT include a `## Security / ### Prompt Injection Defense` section.** Security is provided by the `security-baseline` skill. Adding it to the spec creates duplication.

### Phase 4: Register in CLAUDE.md

1. **Read current `CLAUDE.md`** to find the "Agents & Routing" table.
2. **Add a routing row** for the new agent following the existing format:
   ```markdown
   | [Task pattern this agent handles] | `[agent-name]` | [trigger keywords] |
   ```
3. **Keep the routing table the single source of truth** for which agent handles which work; the main session reads it to decide delegation.

### Phase 5: Confirm & Report

1. **Check the file:** open the generated file and confirm the key is `tools`, not `allowed_tools`.
2. **Show summary** of what was created
3. **Provide test invocation** example
4. **Note any follow-up actions** needed

---

## Output

After successful execution, report:

```markdown
## Agent Created: [agent-name]

**File:** `.claude/agents/[agent-name].md`
**Color:** [color]
**Model:** [model]
**Maturity Level:** [level]

### Configuration
- **Tools:** [list]
- **Type:** [operational/development/research/content]

### CLAUDE.md Updated
Added a routing row to the Agents & Routing table.

### Test Invocation
```
Use subagent [agent-name] to [example task]
```

### Next Steps
1. Review the generated agent file
2. Test with a sample task
3. Refine workflow as needed
```

---

## Reference Documents

Before generating, consult:
- `CLAUDE.md`: the routing table, existing agents, and operating conventions
- An existing agent in `.claude/agents/`: format reference for IWO structure

---

## Examples

### Example 1: Simple Operational Agent
```
/new-agent lead-scorer - Scores and prioritizes leads based on engagement signals
```
Creates operational agent with green color, opus model, basic workflow.

### Example 2: Development Agent with Model Override
```
/new-agent test-runner model:haiku - Executes test suites and reports results
```
Creates development agent with cyan color, haiku model (for speed).

### Example 3: Research Agent
```
/new-agent market-researcher - Researches market trends and competitive landscape
```
Creates research agent with pink color, opus model, WebFetch/WebSearch enabled.
