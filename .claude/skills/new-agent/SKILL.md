---
name: new-agent
description: "Creates a new agent for your workspace: first checks whether a skill would do instead, then gathers requirements, picks tools, and writes the agent file with verified frontmatter and an Inputs / Workflow / Outputs structure. Use when you want a new agent or subagent, a helper that works in its own context or with restricted tools."
license: MIT
argument-hint: "[agent-name]"
---

# New Agent

Ask for it in plain words ("make me a new agent that scores leads") or run it as `/new-agent` in Claude Code.

Create a new agent for your workspace with proper YAML frontmatter and an Inputs / Workflow / Outputs structure. Agents are a Claude Code feature: they live in `.claude/agents/`.

---

## Input

Parse from `$ARGUMENTS` (if your tool does not fill it in, use what the person asked for) or gather via questions:

1. **Agent Name** (required) - kebab-case identifier (e.g., `lead-scorer`, `content-reviewer`)
2. **Agent Purpose** (required) - What the agent does and why
3. **Agent Type** (infer if not provided):
   - `operational` - Project management, client work, deliverables
   - `development` - Code, automation, integrations
   - `research` - Analysis, synthesis, investigation
   - `content` - Writing, editing, content creation
4. **Model** (optional) - the person's choice. If they name one (`sonnet`, `opus`, `haiku`, or `inherit` to use the session's model), write it. If they name none, leave the line out.

If any required information is missing, ask the user before proceeding.

---

## Workflow

### Phase 0: Does this need an agent at all?

Run this gate before anything is created. Ask plainly:

- **Does the work need its own context window, or restricted tools?** An agent is for work that should run apart from the main conversation (a long read-through that would crowd it out, a gatherer that must not write files) or with a smaller set of tools than the main session has.
- **Or is it a set of steps for one kind of work?** Then it is a skill, not an agent. A skill is a saved set of steps the assistant follows in the main conversation, run by name or by asking in plain words.

If the answer is "steps for one kind of work", stop here, say so in a sentence, and offer the `build-skill` skill (`/build-skill` in Claude Code) instead. Go on to Phase 1 only when the work really needs its own context or restricted tools.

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

2. **Model:** only if the person chose one. Otherwise leave the `model` line out.

3. **Determine `tools`** (a comma-separated list; leaving it out makes the agent inherit every tool) based on agent needs:
   - File operations: `Read`, `Write`, `Edit`
   - Search: `Grep`, `Glob`
   - Execution: `Bash`
   - Delegation: `Agent` (called `Task` in older versions)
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
   skills: [security-baseline]
   color: [assigned color]
   ---
   ```

   > **Note:** Write only these keys: `name`, `description`, `tools`, `disallowedTools`, `model`, `skills`, `memory`, `color`. `model` is optional and the person's choice (`sonnet`, `opus`, `haiku` or `inherit`); add the line only when they named one. An unknown key, such as `allowed_tools`, is silently ignored and the agent then inherits every tool. A read-only agent must not list `Write`, `Edit` or `Bash`.

   > **Note:** `memory: project` is optional and left out by default. It gives the agent its own persistent notes at `.claude/agent-memory/<name>/`. This kit keeps what it learns in `knowledge/`, so add `memory` only when the person asks for it.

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

### Phase 4: Make it findable

1. **Write the `description` so it routes.** Claude Code picks an agent by its `description` line: say what the agent does and when to use it, with the words a person would use to ask for it.
2. **Do not edit `CLAUDE.md` or `AGENTS.md`.** Those belong to the kit and are replaced by updates, and there is no routing table in them to edit. If the person wants a rule about when to use the agent, it goes in `business/profile.md` under Standing instructions, on their say-so.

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
**Model:** [the person's choice, or "session default"]
**Maturity Level:** [level]

### Configuration
- **Tools:** [list]
- **Type:** [operational/development/research/content]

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
- `AGENTS.md` and `business/profile.md`: operating conventions and the business
- An existing agent in `.claude/agents/` (for example `web-researcher`): format reference for the structure

---

## Examples

### Example 1: Simple Operational Agent
```
new-agent lead-scorer - Scores and prioritizes leads based on engagement signals
```
Passes the gate only if the scoring needs its own context or restricted tools; otherwise the answer is a skill. Then creates an operational agent with green color and a basic workflow, with no model line.

### Example 2: Development Agent with Model Override
```
new-agent test-runner model:haiku - Executes test suites and reports results
```
Creates a development agent with cyan color and `model: haiku`, because the person chose it.

### Example 3: Research Agent
```
new-agent market-researcher - Researches market trends and competitive landscape
```
Creates a research agent with pink color and WebFetch/WebSearch enabled.
