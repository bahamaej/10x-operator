# business/clients/

One folder per client engagement. Each client's work stays inside that client's folder and is never cross-referenced into another client's; isolation is the rule, not a preference.

## What goes in each client folder

A folder named for the client (kebab-case), holding whichever of these the engagement needs:

- `STATUS.md`: the weekly snapshot of where the engagement stands. Read by `status-reporting`.
- `reports/`: dated client status reports, `YYYY-MM-DD_status.md`, generated for check-ins.
- `deliverables/`: the finished work handed to the client.
- `YYYY-MM-DD_meeting-capture.md`: synthesized notes from a call, written by `meeting-capture`.
- Optional nested project folders when an engagement runs as more than one distinct project (same shape as `business/projects/<project>/`).

## Convention

- One folder per client. Name it for the client in kebab-case.
- Never reference one client's files from another's. Keep each engagement sealed.

The `.gitkeep` file just keeps the empty folder in version control; delete it once you have real clients.
