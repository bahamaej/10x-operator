---
name: status-reporting
description: "Produces a weekly client status report with a green/yellow/red health signal. It reads the project's tracking artifacts (STATUS.md, progress.md, PRD.md) and turns them into a concise report for you to review and send, instead of a from-scratch write-up. Use at your weekly reporting cadence, before any client check-in, or for \"write the status report for this project\"."
argument-hint: "[project name or path under business/projects/ or business/clients/]"
license: MIT
metadata:
  pack: revenue
---

# Status Reporting

Ask for it in plain words ("status report for the website project") or run it as `/status-reporting` in Claude Code.

Turns the tracking artifacts you already keep into a clean, sendable weekly client report with a clear green / yellow / red health signal. The report writes itself from the project's state; you review, adjust the framing, and send.

The skill reads the **3-artifact tracking convention** that this workspace uses for tracked projects (see `.claude/rules/planning.md`, long form in `docs/principles/planning.md`). It does not invent status; it summarizes what the artifacts already say, and flags where they are silent so you can fill the gap before a client sees it.

---

## The convention this skill reads

A tracked project carries up to three artifacts. The skill reads whichever exist:

| Artifact | What the skill pulls from it |
|---|---|
| **`STATUS.md`** | The snapshot: current phase, what is next, when it was last touched. This sets the health signal. |
| **`progress.md`** | The append-only log of what actually got done. This becomes "Progress this week." |
| **`PRD.md`** | The requirements and the task checklist. Checked items become evidence of progress; the open ones frame what is next. |

Projects live under `business/projects/<project>/` or, for client engagements, `business/clients/<client>/<project>/`. If the operator names a project, find its folder; if they give a path, read it directly; if neither, ask which project, then list the folders you can see so they can pick.

---

## How to invoke

Parse the project from `$ARGUMENTS` (a name or a path; if your tool does not fill it in, use what the person asked for). Then:

1. **Locate the project folder** under `business/projects/` or `business/clients/`. If you cannot find it, list what is there and ask.
2. **Read the artifacts that exist.** Missing artifacts are normal for lighter projects; note which were absent so the report's gaps are honest rather than fabricated.
3. **Set the reporting period.** Default to the last 7 days ending today. If `progress.md` entries are dated, use them to bound "this week."
4. **Derive the health signal** (next section).
5. **Assemble the report** in the structured output below.
6. **Run the quality bar**, then present the report for review. Never send it; surface it for the operator to approve and send (the workspace never sends client communications without approval).
7. **Offer to save the report** to `business/clients/<client>/reports/YYYY-MM-DD_status.md`. Saving keeps a dated record per client; sending still waits for operator approval.

---

## Deriving the health signal

The green / yellow / red signal is the most-read line in the report, so derive it deliberately rather than defaulting to green.

| Signal | Meaning | Derive it when |
|---|---|---|
| **Green** | On track. Proceeding as planned. | `STATUS.md` shows the project on or ahead of its expected phase, no open blocker, recent `progress.md` activity. |
| **Yellow** | Minor risk or slip, being managed. | A blocker is noted but has an owner and a path; a milestone slipped but is recoverable; activity has gone quiet without explanation. |
| **Red** | Significant risk. Needs a conversation. | A blocker has no path forward, a committed date will be missed, or the project is stalled and the client is waiting on something. |

Rules for an honest signal:

- **Read the signal from STATUS.md first**; if STATUS.md states a status, start there and only override it with a reason.
- **A blocker with no owner or path is at least yellow, usually red.** Do not paint over it.
- **A stale STATUS.md is itself a yellow flag.** If "last touched" is well outside the reporting cadence, say so; silence is not green.
- **When the artifacts disagree** (progress.md busy but STATUS.md says blocked), report the conflict to the operator rather than guessing which is true.

---

## Structured output

```markdown
# Weekly Status: [Project Name]
**Period:** [start] to [end]   **Prepared:** YYYY-MM-DD

## Overall: [GREEN / YELLOW / RED]
[One sentence on why this color. For yellow/red, name the specific risk and what is being done about it.]

## Progress this week
- [Accomplishment pulled from progress.md / checked PRD items]
- [...]

## Focus next week
- [What is next, pulled from STATUS.md and the open PRD items]
- [...]

## Needs from you
- [Any client action, approval, or input that unblocks the next step. Omit the section if there is none.]

## Risks & blockers
- [Each blocker, its impact, and the current path. "None this week." if clear.]

## Key metrics (optional)
| Metric | Now | Goal | Status |
|---|---|---|---|
| [metric] | [value] | [goal] | [on track / at risk / behind] |
```

Keep it short enough to read on a phone. A client status report earns trust by being consistent and honest, not by being long.

---

## Sample output

Reading a fictional project whose `STATUS.md` shows phase "build", a noted-but-owned API blocker, and a recent `progress.md`:

```markdown
# Weekly Status: Lead Intake Automation
**Period:** Jun 7 to Jun 14   **Prepared:** 2026-06-14

## Overall: YELLOW
On track on the build, with one managed risk: your CRM's API is older than expected, so the connector needs a custom step. It is scoped and underway, no change to the end date yet.

## Progress this week
- Mapped the intake form fields to the CRM contact record.
- Built and tested the form-to-CRM handoff on sample data.
- Confirmed the weekly summary email format with your team.

## Focus next week
- Build the custom connector step for the older CRM API.
- Run the full intake flow end to end on real submissions.
- Send a draft of the summary email for your sign-off.

## Needs from you
- API credentials for the CRM (read/write) by Monday, so the connector work is not delayed.
- A quick review of the summary email draft when it lands midweek.

## Risks & blockers
- Older CRM API requires a custom connector. Impact: a few extra build hours, already absorbed in the current week. Path: building now; will confirm by Wednesday it is solved.

## Key metrics
| Metric | Now | Goal | Status |
|---|---|---|---|
| Intake steps automated | 4 of 6 | 6 of 6 | on track |
| Manual entry time saved | ~2 hrs/wk | ~5 hrs/wk | on track |
```

---

## Quality bar

Before presenting the report, check:

- [ ] The health signal is derived from the artifacts, not defaulted to green, and yellow/red names a specific risk plus its path.
- [ ] Every claim of progress traces to `progress.md` or a checked `PRD.md` item. Nothing is invented.
- [ ] Gaps are honest: if an artifact was missing or stale, that is reflected, not papered over.
- [ ] No internal-only detail leaks (raw file paths, agent names, private notes meant for the operator, not the client).
- [ ] The report reads in the brand voice and is short enough to read on a phone.
- [ ] No AI cliches (delve, tapestry, realm, unleash, seamless, robust).

## Notes

- This skill summarizes; it does not assess. If the project's real health is unclear from the artifacts, that is a signal to update `STATUS.md` first, then report, not to guess in the report.
- For a project with no tracking artifacts at all, say so and offer to start a `STATUS.md` from `templates/status-report.md` rather than fabricating a report.
- The report is always presented for review, never sent. Sending client communications is an approval boundary the workspace does not cross on its own.
