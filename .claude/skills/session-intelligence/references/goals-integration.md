# Goals Integration

The session-intelligence skill checks activity against goals defined in `business/goals.md`. Goals belong to the person, so this file is optional and the kit does not ship one: the person creates it if they want it. If the file is absent, the goal-alignment section is simply skipped and everything else works as normal.

## How It Works

1. Daily and weekly summaries load goals from `business/goals.md`
2. Each goal is compared against project activity
3. Goals with matching activity are marked with progress indicators
4. Goals with no activity are flagged as "No direct activity"

## Goal Format

Goals in `business/goals.md` should follow this structure:

```markdown
## Q1 2026 Goals

### Revenue & Growth
- [ ] Land 2 new consulting clients
- [ ] Launch the lead magnet

### Product & Offerings
- [ ] Complete the new offering and its go-to-market materials
- [x] Completed goal (marked with x)
```

## Matching Logic

Activity is matched to goals by:
- Project folder names (e.g., a folder name matches a goal keyword)
- File paths containing goal keywords

## Updating Goals

When goals change:
1. Edit `business/goals.md` directly
2. Mark completed goals with `[x]`
3. Add new goals under appropriate section
4. Summaries will reflect changes

## Using the alignment data

Whoever is reviewing the week (you, or the assistant on your behalf) can use goal-alignment data to:
- Surface drift from priorities
- Recommend focus areas for the upcoming week
- Note progress toward milestones
