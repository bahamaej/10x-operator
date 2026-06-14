# Batch Operations Rules

When processing multiple items (records, database writes, file operations, API calls):

## Write-Per-Item, Not Batched

1. **Write each item immediately** after processing -- do not accumulate and batch at the end
2. **Save intermediate state** to temp files (`/tmp/{operation}-{date}/item-N.json`) as a checkpoint
3. **If context compaction occurs mid-batch**, temp files preserve what was already processed

## Why This Matters

Browser-heavy and research-heavy workflows consume large amounts of context. By the time batch writes happen at session end, context compaction may have lost extracted data -- field values, names, and details disappear. Per-item writes make the work durable against that loss.

## Blast Radius Match

Before executing any batch update against an external system (a CRM, a spreadsheet, a database):

1. **Compare tool scope to request scope.** If the user asks to update 1 field, the tool must update only that 1 field. A full-sync tool that writes many properties is not a substitute for a targeted field updater.
2. **Check for human co-editors.** If humans actively edit the target system, use surgical updates only -- never full syncs unless explicitly requested.
3. **State the blast radius before executing:** "This will update N properties across M records." Confirm it matches the user's intent.

## Scope Verification Protocol

Before marking a batch operation complete:

1. **Count items processed** vs items expected
2. **List what was done** (not just "updated N records" -- name them)
3. **Flag any skipped items** with reason
4. **If scope was "all X"**, verify the count matches the known total

## Multi-File Operations

When editing multiple files (e.g., propagating a change across several specs):
- List all target files upfront
- Track which files have been modified
- After completion, verify count of modified files matches target count
