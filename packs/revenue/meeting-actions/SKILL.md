---
name: meeting-actions
description: "Turns a meeting capture, transcript file or notes file into tracked action items, each with an owner and due date, routed to the right deal, project, or client record. Complements meeting-capture, which produces the synthesis; this one extracts and routes the commitments. Use for \"pull the action items from this call\", \"what did we commit to\", or \"file the follow-ups\"."
license: MIT
metadata:
  pack: revenue
---

# Meeting Actions

Ask for it in plain words ("pull the action items from this meeting") or run it as `/meeting-actions` in Claude Code.

Turns a meeting into tracked action items, routed to the record that should carry each one. Where `meeting-capture` produces the synthesis of what a conversation meant, this skill extracts the actionable commitments and files them where the work actually lives, so nothing agreed-to falls through the gap between the call and the system.

## Handoff with meeting-capture

Run this **after** `meeting-capture` on the same conversation (capture first for the synthesis, then this for the commitments), or **standalone** on a raw transcript when all you need is the action items. The two are complementary, not duplicative: capture answers "what did this mean," this answers "what now, who, by when, and where does it live."

## When to Use

Use this skill when:
- A meeting just happened and you need the commitments tracked before they evaporate
- You have a transcript and want the action items pulled out and routed
- You ran `meeting-capture` and now want the actionable layer filed to the right records
- You want one consolidated action list plus the updates written back to deals, projects, and clients

---

## Required Inputs

1. **A meeting source:** a capture file (for example `business/clients/<client>/YYYY-MM-DD_meeting-capture.md`), or a transcript or notes file you provide (or paste in). The kit does not record calls or fetch transcripts from a recording service; the text comes from you.

If the source is missing, ask for it.

---

## Operations

### 1. Extract each action item with owner and due date

Read the source and pull every commitment that implies someone will do something. For each one capture:

- **The action**, in a concrete verb-first line.
- **The owner:** who agreed to do it.
- **The due date:** when it is expected.

**Flag the gaps.** Any action that lacks an owner, or lacks a due date, gets marked `[needs owner]` or `[needs date]` rather than guessed at. An unowned action is the single most common way a commitment dies; surfacing it is the point.

### 2. Classify each action

Tag each action by where it belongs:

- **Deal-related:** advances an opportunity still in the pipeline.
- **Project-related:** part of an active piece of tracked work.
- **Client-related:** belongs to a live client engagement.

If an action does not clearly fit any of these, list it under "Unrouted" for you to place.

### 3. Route each action to its record

Write back each classified action:

- **Deal actions** append to the matching deal at `business/crm/deals/<slug>.md` (a dated line in the touch log), and update that deal's `next_step` and `next_step_date` to the nearest upcoming action.
- **Project actions** append to the relevant project record under `business/projects/<project>/` (the `progress.md` log, or the `PRD.md` checklist where the action is a requirement).
- **Client actions** append to the relevant client engagement under `business/clients/<client>/`.

If you cannot identify which deal, project, or client a routed action maps to, say so and ask, rather than writing to the wrong record.

### 4. Produce one consolidated action list

Pull every action into a single list for you, sorted by due date, with owner and destination shown. This is the at-a-glance view; the routed write-backs are the durable record.

---

## Output

Present the consolidated list and the routed updates:

```markdown
## Meeting actions: [meeting name / date]

**Source:** [path to capture file or "pasted transcript"]
**Date:** YYYY-MM-DD

### Consolidated action list
| Action | Owner | Due | Routes to |
|---|---|---|---|
| [verb-first action] | [name or `[needs owner]`] | [date or `[needs date]`] | [deal: <slug> / project: <name> / client: <name> / unrouted] |

### Flagged gaps
- [action with no owner or no date, and what to confirm]

### Write-backs
- **Deal `<slug>`:** append touch-log line; set next_step / next_step_date
- **Project `<name>`:** append to progress.md (or PRD checklist)
- **Client `<name>`:** append to the engagement record
```

Write the routed updates back to the relevant records and say what went where. Where a meeting yields a stand-alone capture worth keeping, also save the consolidated list to `business/clients/<client>/YYYY-MM-DD_meeting-actions.md` (for a client) or alongside the deal record.

