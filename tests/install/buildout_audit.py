#!/usr/bin/env python3
"""Audit a 10x-operator copy against the fully-built picture in docs/going-further.md ("What a fully built copy looks like").

Usage: python3 buildout_audit.py <copy-folder> [--json out.json]
Reports each row F1..F23 as filled / placeholder / missing, and the highest
module whose rows are all filled. Standard library only; reads, never writes
the copy.
"""
import argparse
import glob
import json
import os
import re
import sys
import hashlib

ROOT = ""
SHIPPED = {}


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

PLACEHOLDER = re.compile(r"\[CUSTOMIZE|kit:not-set-up-yet|^_[^_\n]{3,}_\s*$", re.M)
SKIP_NAMES = {"README.md", "AGENTS.md", "CLAUDE.md", ".gitkeep"}


def state_of(paths):
    """filled if any path has real content; placeholder if only placeholders; else missing."""
    real = [p for p in paths if os.path.isfile(p) and os.path.basename(p) not in SKIP_NAMES]
    if not real:
        return "missing", []
    filled, partial = [], []
    for p in real:
        try:
            text = open(p, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        if text.strip() and not PLACEHOLDER.search(text):
            filled.append(p)
        elif SHIPPED and SHIPPED.get(os.path.relpath(p, ROOT)) not in (None, sha(p)):
            partial.append(p)
    if filled:
        return "filled", filled
    if partial:
        return "partial", partial
    return "placeholder", real


def g(root, *patterns):
    out = []
    for pat in patterns:
        out += glob.glob(os.path.join(root, pat), recursive=True)
    return sorted(set(out))


def rows(root):
    r = lambda *p: g(root, *p)
    shipped_skills = set()
    owned = os.path.join(root, "kit", "owned.json")
    if os.path.isfile(owned):
        try:
            data = json.load(open(owned))
            items = data.get("files", data) if isinstance(data, dict) else data
            for f in (items if isinstance(items, list) else items.keys()):
                f = f if isinstance(f, str) else f.get("path", "")
                m = re.match(r"\.claude/skills/([^/]+)/", f)
                if m:
                    shipped_skills.add(m.group(1))
        except Exception:
            pass
    state = {}
    sp = os.path.join(root, "kit", "state.json")
    if os.path.isfile(sp):
        try:
            state = json.load(open(sp))
        except Exception:
            state = {}
    for f in state.get("pack_copies", {}):
        m = re.match(r"\.claude/skills/([^/]+)/", f)
        if m:
            shipped_skills.add(m.group(1))
    own_skills = [p for p in r(".claude/skills/*/SKILL.md")
                  if p.split(os.sep)[-2] not in shipped_skills] if shipped_skills else []
    work = [p for p in r("business/content/*.md", "business/clients/*/*.md", "business/projects/*/*.md")]
    return [
        ("F1", 0, "profile", r("business/profile.md")),
        ("F2", 0, "voice", r("business/brand/voice.md")),
        ("F3", 0, "contact", r("business/brand/contact.md")),
        ("F4", 0, "setup summary", r("knowledge/setup-summary.md")),
        ("F5", 0, "first piece of work", work),
        ("F6", 1, "canvas", r("business/canvas.md")),
        ("F7", 1, "customer profile", r("business/customer-profile.md")),
        ("F8", 1, "positioning", r("business/positioning.md")),
        ("F9", 1, "founder bio", r("business/founder-bio.md")),
        ("F10", 2, "offers", r("business/offers/*.md", "business/content/*offer_*.md", "business/projects/*/offer.md")),
        ("F11", 3, "crm records", r("business/crm/contacts/*.md", "business/crm/deals/*.md")),
        ("F12", 3, "proposal", r("business/content/*proposal*.md", "business/projects/**/*proposal*.md", "business/clients/**/*proposal*.md")),
        ("F13", 3, "outreach or follow-ups", r("business/content/*outreach*.md", "business/content/*follow*.md")),
        ("F14", 4, "client delivery", r("business/clients/*/STATUS.md", "business/clients/**/*meeting*.md", "business/clients/**/*agreement*.md", "business/clients/**/reports/*.md", "business/clients/**/*invoice*")),
        ("F15", 4, "billing", r("business/brand/billing.md")),
        ("F16", 5, "checked content", r("business/content/*.qc.md")),
        ("F17", 6, "decisions", r("knowledge/decisions/*.md")),
        ("F18", 6, "lessons", r("knowledge/lessons/*.md")),
        ("F19", 6, "handoffs or summaries", r("knowledge/handoffs/*.md", "knowledge/summaries/*.md")),
        ("F20", 6, "memory lines", [p for p in r("knowledge/MEMORY.md")
                                     if re.search(r"^- .*20\d\d-\d\d-\d\d", open(p, encoding="utf-8", errors="replace").read(), re.M)]),
        ("F21", 7, "own skill", own_skills),
        ("F22", 7, "planned project", r("business/projects/*/PRD.md")),
        ("F23", 0, "packs on", [sp] if state.get("packs_on") else []),
    ]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("copy")
    ap.add_argument("--json")
    a = ap.parse_args()
    global ROOT, SHIPPED
    root = ROOT = os.path.abspath(a.copy)
    try:
        SHIPPED = {k: v.get("sha256") for k, v in json.load(open(os.path.join(root, "kit", "owned.json")))["files"].items()}
    except Exception:
        SHIPPED = {}
    if not os.path.isdir(os.path.join(root, "business")):
        sys.exit("not a 10x-operator copy: %s" % root)
    result = []
    for rid, module, label, paths in rows(root):
        st, files = state_of(paths)
        result.append({"id": rid, "module": module, "label": label, "state": st,
                       "files": [os.path.relpath(f, root) for f in files][:6]})
        print("%-4s M%d %-24s %-11s %s" % (rid, module, label, st,
                                            ", ".join(os.path.relpath(f, root) for f in files[:3])))
    reached = -1
    for m in range(8):
        need = [x for x in result if x["module"] == m and x["id"] not in ("F15", "F23")]
        ok = ("filled", "partial") if m == 0 else ("filled",)
        if need and all(x["state"] in ok or (x["id"] == "F10" and x["state"] in ("placeholder", "partial"))
                        for x in need):
            reached = m
        else:
            break
    filled = sum(1 for x in result if x["state"] == "filled")
    print("FILLED %d/%d  MODULES_COMPLETE_THROUGH %s" % (filled, len(result), reached if reached >= 0 else "none"))
    if a.json:
        json.dump({"rows": result, "filled": filled, "modules_complete_through": reached},
                  open(a.json, "w"), indent=2)


if __name__ == "__main__":
    main()
