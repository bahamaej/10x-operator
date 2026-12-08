---
name: goals
description: Writes and keeps the person's goals and monthly numbers in business/goals.md, so weekly reviews can check work against them. Use when the person says "set my goals", "what are my goals", "update my goals", "log this month's numbers", "how did the month go", or "am I on track".
license: MIT
---

# Goals

Keep the person's goals and their monthly numbers in one file, `business/goals.md`. The file is theirs; the kit does not ship one. The weekly summary in `session-intelligence` reads it to show which goals got work and which got none.

## Setting goals

1. Ask what they want the business to have done by the end of this quarter, in their words. Two to four goals is a working list; more is fine if they want it.
2. For each goal, ask how they will know it is done. A goal with a number ("three new monthly clients") gets the number they give.
3. Write the file in the shape below. Group goals under short headings that fit their business. Use `- [ ]` for open goals and `- [x]` for done ones, because the weekly summary reads those marks.

```markdown
# Goals

## Q1 2027 Goals

### Clients
- [ ] Three new monthly bookkeeping clients - done when three agreements are signed

### Offer
- [ ] Publish the catch-up package - done when it is on the website

## Monthly numbers

| Month | Revenue | New clients | Hours on client work | Note |
|---|---|---|---|---|
| 2027-01 | | | | |
```

The number columns are the ones they care about. Ask which they track and use those; the four above are a starting set.

## Logging the month

When they give the month's numbers, add one row with the figures they said. A figure they do not have stays blank. Then say in two or three lines how the month compares with the last one and with the goals.

## Checking progress

For "am I on track", read the goals, the numbers table and the recent work (client `STATUS.md` files, `business/crm/`, the latest weekly summary if one exists). Say which goals moved, which did not, and the one thing that would move the slowest goal this week.

## Changing goals

Mark a finished goal `[x]`. A dropped goal moves under a `## Dropped` heading at the bottom of the file as a plain bullet (no checkbox), with the date and the reason. A new quarter gets a new heading ("## Q2 2027 Goals") above the old one; the weekly summary reads only the newest quarter.
