# Resume Checklist

Follow this checklist when loading a handoff document to resume work.

## Pre-Resume Verification

1. **Run staleness check**
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/scripts/check_staleness.py <handoff-file>
   ```
   - FRESH: Proceed directly
   - SLIGHTLY_STALE: Review changes, then proceed
   - STALE: Read changed files carefully before resuming
   - VERY_STALE: Consider creating a fresh handoff instead

2. **Verify branch state**
   - Compare the handoff's `branch:` against the current `git branch --show-current`.
   - If they match (the common case), proceed.
   - If they differ: understand why before proceeding (the previous session may have been on a different branch, or HEAD may have moved).

3. **Check for commits since handoff**
   - Review `git log --oneline <handoff-commit>..HEAD`
   - These represent work done after the handoff was created
   - May have addressed some of the "Immediate Next Steps"

4. **Validate referenced files exist**
   - Staleness check flags missing files
   - If critical files moved or were deleted, update understanding before proceeding

5. **Check blockers status**
   - Review "Blockers & Open Questions" section
   - Ask whether any blockers have been resolved since the handoff

## Resume Protocol

1. Read the handoff document completely
2. If part of a chain (`continues_from`), also read the linked predecessor
3. Optionally run session-intelligence for any activity between handoff and now:
   ```bash
   python3 .claude/skills/session-intelligence/scripts/generate-summary.py --daily --stdout
   ```
   (This only returns data if the session journal substrate is present.)
4. Start with "Immediate Next Steps" item #1
5. Reference "Important Context" and "Potential Gotchas" as you work
6. Mark completed items as you go (strikethrough or checkmark)

## Chain Awareness

If the handoff has `continues_from`, the chain provides context lineage:
- Read the most recent handoff first (it has the current state)
- Reference predecessors only for deep historical context
- If the chain is 3+ deep, consider: do you still need the oldest handoff?
