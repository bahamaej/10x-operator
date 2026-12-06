---
name: prime
description: Loads working context at the start of a session or when switching focus, reading the same files the session-start hook reads (profile, memory index, newest handoff, git state) plus focus-specific sources such as one client or the content folder. Use when starting work, returning after time away, or asked to "prime for <focus>".
license: MIT
argument-hint: "[focus] e.g. content, client <name>, projects"
context: fork
agent: Explore
---

# Prime

Ask for it in plain words ("prime me for client work") or run it as `/prime` in Claude Code.

Gather the context for the work at hand and return a short brief. The baseline is the same set of files the session-start hook loads, so a tool without hooks gets the same starting point. A focus adds the sources that matter for that kind of work.

## When to use

- Starting a session ("prime for today's work")
- Returning after time away ("what was I working on?")
- Switching focus mid-session ("now I need to work on content")
- Before planning a larger task ("prime me for client work on acme")

Not for writing a handoff (use the session-handoff skill) or summarising a finished session (use the session-intelligence skill).

## Step 1: Pick the focus

Read the focus from `$ARGUMENTS` (if your tool does not fill it in, use what the person asked for).

| Input | Focus profile |
|-------|---------------|
| *(empty)* | Baseline only |
| `content` | Content and publishing |
| `client <name>` | One client |
| `projects` | Internal project work |

An input that matches no profile is a keyword: look for project or client folders and `STATUS.md` files that mention it. Profiles live in `${CLAUDE_SKILL_DIR}/references/focus-profiles.md` (this skill's own folder, if your tool does not fill it in); the person can add their own there.

## Step 2: Read the baseline

These are the files the session-start hook reads. Read them every time.

1. **Setup state.** If the first line of `business/profile.md` is the comment `kit:not-set-up-yet`, the copy is not set up yet. Say so in the brief and mention the setup skill (`/setup` in Claude Code). Otherwise skim the profile for who the business serves and how the person likes to work.
2. **Memory index.** `knowledge/MEMORY.md`, up to 150 lines. If it is longer, note how many lines were left out. Open a file an entry points to only when the focus needs it.
3. **Newest handoff.** The newest file in `knowledge/handoffs/` (latest date in its name). Read its opening lines for where work stood and what comes next. A file ending in `-auto.md` is a stub saved before compaction: it lists requests and changed files, not decisions.
4. **Git state.** `git log --oneline -8` and `git status --short`. Skip quietly if the folder is not a git repository.

## Step 3: Read the focus sources

Open the matching profile in `${CLAUDE_SKILL_DIR}/references/focus-profiles.md`. For each source:

- **HIGH:** always read
- **MEDIUM:** read if it exists and looks relevant
- **LOW:** skim headings, or skip if the brief is getting long

For `client <name>`, look in `business/clients/<name>/` only. Never read another client's folder for this brief.

## Step 4: Return the brief

Keep it to roughly 300 to 1,000 words.

```
## Prime brief: <focus>

### Where things stand
<2-3 sentences: the last session's work and any handoff to pick up>

### In progress
<bullets from the handoff, git log and uncommitted changes>

### For this focus
<what the focus sources showed: status, open items, relevant decisions>

### Possible first steps
<2-3 options drawn from the handoff, open items or uncommitted work>
```

Report what the files say. Do not guess at work the files do not show.

## Examples

**Prime with no focus**: baseline only. "The last handoff covers the onboarding email; its next step is a review pass. Three files are uncommitted."

**Prime for content** (`/prime content` in Claude Code): baseline, then the voice guide and the newest pieces in `business/content/`.

**Prime for client acme** (`/prime client acme`): baseline, then `business/clients/acme/STATUS.md` and the newest notes in that folder.
