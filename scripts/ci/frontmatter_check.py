#!/usr/bin/env python3
"""Frontmatter check for skills and agents. Standard library only; Python 3.9 and later.

Skills (`.claude/skills/*/SKILL.md`, `packs/*/*/SKILL.md`): `name` and `description`
present; `name` equals the folder name; no `model`, `effort`, `when_to_use` or
`taxonomy` key; description under 1024 characters.

Agents (`.claude/agents/*.md`, `packs/*/agents/*.md`): `name` and `description`
present; only these keys: name, description, tools, disallowedTools, model, skills,
memory, color.

The parser is small and by hand: it reads top-level `key: value` lines between the two
`---` lines, joins folded or literal block values (`>`, `|`) and indented
continuation lines, and ignores nested keys.

Usage: python scripts/ci/frontmatter_check.py [--root DIR]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _common as C  # noqa: E402

KEY = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*)\s*:(.*)$")
SKILL_BANNED = ("model", "effort", "when_to_use", "taxonomy")
AGENT_KEYS = {"name", "description", "tools", "disallowedTools", "model", "skills", "memory", "color"}


def parse_frontmatter(text: str) -> Optional[Tuple[Dict[str, str], Dict[str, int]]]:
    """Return ({key: value}, {key: line number}) or None when there is no frontmatter."""
    lines = text.lstrip("\ufeff").splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return None
    data: Dict[str, str] = {}
    where: Dict[str, int] = {}
    cur = None
    for i in range(1, end):
        line = lines[i]
        m = KEY.match(line)
        if m and not line[:1].isspace():
            cur = m.group(1)
            val = m.group(2).strip()
            if val in (">", "|", ">-", "|-", ">+", "|+"):
                val = ""
            data[cur] = val
            where[cur] = i + 1
        elif cur is not None and (line[:1].isspace() or not line.strip()):
            data[cur] = (data[cur] + " " + line.strip()).strip()
    for k, v in data.items():
        if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
            data[k] = v[1:-1]
    return data, where


def find(root: Path) -> Tuple[List[Path], List[Path]]:
    skills = sorted(set(root.glob(".claude/skills/*/SKILL.md")) | set(root.glob("packs/*/*/SKILL.md")))
    agents = sorted(set(root.glob(".claude/agents/*.md")) | set(root.glob("packs/*/agents/*.md")))
    return skills, agents


def check(root: Path) -> List[str]:
    out: List[str] = []
    skills, agents = find(root)
    for p in skills:
        rel = p.relative_to(root).as_posix()
        text = C.read_text(p) or ""
        fm = parse_frontmatter(text)
        if fm is None:
            out.append("%s:1: no frontmatter" % rel)
            continue
        data, where = fm
        for k in ("name", "description"):
            if not data.get(k):
                out.append("%s:1: missing %s" % (rel, k))
        if data.get("name") and data["name"] != p.parent.name:
            out.append("%s:%d: name '%s' does not match folder '%s'" % (rel, where["name"], data["name"], p.parent.name))
        for k in SKILL_BANNED:
            if k in data:
                out.append("%s:%d: key '%s' is not allowed in a skill" % (rel, where[k], k))
        if len(data.get("description", "")) >= 1024:
            out.append("%s:%d: description is %d characters (limit under 1024)" % (rel, where.get("description", 1), len(data["description"])))
    for p in agents:
        rel = p.relative_to(root).as_posix()
        text = C.read_text(p) or ""
        fm = parse_frontmatter(text)
        if fm is None:
            out.append("%s:1: no frontmatter" % rel)
            continue
        data, where = fm
        for k in ("name", "description"):
            if not data.get(k):
                out.append("%s:1: missing %s" % (rel, k))
        for k in data:
            if k not in AGENT_KEYS:
                out.append("%s:%d: key '%s' is not allowed in an agent" % (rel, where[k], k))
    return out


if __name__ == "__main__":
    sys.exit(C.finish(check(C.parse_root(sys.argv[1:])), "frontmatter_check"))
