# Post-Compact Context Check

After any compaction (manual `/compact` or auto-compact), immediately provide a brief context check:

```
## Post-Compact: What I Remember
- **Session focus:** [what we're working on]
- **Current task:** [what was in progress]
- **Key decisions:** [any decisions made this session]
- **Files touched:** [recent files modified]
- **What may be lost:** [anything uncertain or fuzzy]
```

Keep it to 5-8 lines. The goal is transparency -- let the user spot gaps and correct them before work continues.
