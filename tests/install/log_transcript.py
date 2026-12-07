#!/usr/bin/env python3
"""Rebuild a readable transcript from a Claude Code session log (.jsonl).
Used when the tmux scrollback is short (the product redraws the screen)."""
import json, sys
for line in open(sys.argv[1]):
    d = json.loads(line)
    if d.get("type") not in ("user", "assistant") or d.get("isMeta"):
        continue
    c = d["message"]["content"]
    if isinstance(c, str):
        if "<command-" in c or "<local-command" in c:
            continue
        print("> " + c + "\n"); continue
    for b in c:
        t = b.get("type")
        if t == "text":
            if d["type"] == "user" and b["text"].startswith("Base directory for this skill"):
                print("  ⎿ (skill instructions loaded)\n"); continue
            print(("> " if d["type"] == "user" else "● ") + b["text"] + "\n")
        elif t == "tool_use":
            print("● %s(%s)" % (b["name"], json.dumps(b["input"])[:300]))
        elif t == "tool_result":
            r = b.get("content")
            if isinstance(r, list):
                r = " ".join(x.get("text", "") for x in r if isinstance(x, dict))
            print("  ⎿ " + str(r)[:300].replace("\n", "\n    ") + "\n")
