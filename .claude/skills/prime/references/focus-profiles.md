# Focus Profiles

Maps focus keywords to context sources. The prime skill reads this reference to determine what to gather based on the user's stated focus. Edit it freely -- add, remove, or rename profiles to match how you actually work. No code changes are needed.

## Universal Context (Always Gathered)

These sources are checked regardless of focus area:

| Source | How to Gather | Why |
|--------|--------------|-----|
| Recent handoffs | `ls -t knowledge/handoffs/ \| head -3` then read most recent | Resume context from prior sessions |
| Session intelligence | `python3 .claude/skills/session-intelligence/scripts/generate-summary.py --daily --stdout` | What happened today/yesterday (only if a session journal exists) |
| Git log | `git log --oneline -15` | Recent work trajectory |
| Uncommitted changes | `git status --short` | Work in progress |
| Recent decisions | `ls -t knowledge/decisions/ \| head -3` | Settled calls worth not re-litigating |

## Focus: client <name>

Context for a specific client engagement.

| Source | Path/Command | Priority |
|--------|-------------|----------|
| Client folder | Search `business/clients/<name>/` (and any top-level `clients/<name>/`) | HIGH |
| STATUS.md | Read the client's STATUS.md if it exists | HIGH |
| Discovery / notes | Look for meeting notes, briefs, or discovery docs in the client folder | HIGH |
| Recent comms | Check for proposal drafts or message drafts in the folder | MEDIUM |
| Related decisions/lessons | `knowledge/decisions/` and `knowledge/lessons/` mentioning the client | MEDIUM |

## Focus: content

Context for content creation, editorial planning, and publishing.

| Source | Path/Command | Priority |
|--------|-------------|----------|
| Brand voice | `business/brand/voice.md` (skim, don't full-read) | HIGH |
| Recent content | `ls -t business/content/ \| head -10` | MEDIUM |
| Recent summaries | `ls -t logs/summaries/ \| head -3` (if present) -- content fodder from recent activity | LOW |

## Focus: projects

Context for internal project / build work.

| Source | Path/Command | Priority |
|--------|-------------|----------|
| Project folders | `ls business/projects/` then read the relevant STATUS.md / PRD.md | HIGH |
| In-flight plan | Look for a `plan.md` in the active project folder | MEDIUM |
| Related decisions | `knowledge/decisions/` entries touching the project | MEDIUM |

## Adding New Profiles

To add a new focus profile:
1. Add a new `## Focus: <keyword>` section below
2. List sources with Path/Command and Priority (HIGH/MEDIUM/LOW)
3. HIGH = always read, MEDIUM = read if context budget allows, LOW = skim or skip
4. The prime skill will adapt -- no code changes needed
