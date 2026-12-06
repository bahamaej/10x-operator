#!/usr/bin/env python3
"""Capabilities page: writes docs/capabilities.md from the tree.

Standard library only. Runs on Python 3.9 and later, on macOS, Linux and Windows.
Run from anywhere: paths are relative to the repo root, found from this file.

    python3 scripts/capabilities.py            write docs/capabilities.md
    python3 scripts/capabilities.py --check    write nothing; exit 1 if the page is stale
    python3 scripts/capabilities.py --root DIR use another tree

The page is generated, so a rerun on the same tree gives the same bytes: lists are
sorted, line endings are LF, and there is no date.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = "docs/capabilities.md"
DESCRIPTION_LIMIT = 200
MIN_LENGTH = 40

KEY = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*)\s*:(.*)$")
HOOK_NAME = re.compile(r"run\.py\\?\"?\s+([A-Za-z0-9_-]+)")
SENTENCE_END = re.compile(r"(?<=[.!?])\s")


# ---------------------------------------------------------------- reading

def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n")
    except (OSError, UnicodeDecodeError):
        return ""


def read_json(path: Path, default):
    try:
        return json.loads(read_text(path))
    except ValueError:
        return default


def parse_frontmatter(text: str) -> Dict[str, str]:
    """Top-level `key: value` lines between the two `---` lines; folded and literal
    blocks and indented continuation lines are joined. Same rules as
    scripts/ci/frontmatter_check.py."""
    lines = text.lstrip("\ufeff").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return {}
    data: Dict[str, str] = {}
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
        elif cur is not None and (line[:1].isspace() or not line.strip()):
            data[cur] = (data[cur] + " " + line.strip()).strip()
    for k, v in data.items():
        if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
            data[k] = v[1:-1]
    return data


def short_description(text: str, limit: int = DESCRIPTION_LIMIT) -> str:
    """First sentence, or the text trimmed at a word boundary when that is too long.
    A first sentence under MIN_LENGTH characters is too thin to help, so the next
    sentence joins it, and the whole is trimmed to the limit."""
    text = " ".join(text.split())
    if not text:
        return ""
    sentences = SENTENCE_END.split(text)
    out = sentences[0]
    for nxt in sentences[1:]:
        if len(out) >= MIN_LENGTH:
            break
        out += " " + nxt
    if len(out) <= limit:
        return out
    cut = out[:limit].rsplit(" ", 1)[0].rstrip(",;:")
    return cut + "..."


def cell(text: str) -> str:
    """Make text safe for one table cell."""
    return text.replace("|", "\\|").replace("\n", " ").strip()


def describe(path: Path) -> str:
    return short_description(parse_frontmatter(read_text(path)).get("description", ""))


def first_heading(path: Path) -> str:
    for line in read_text(path).splitlines():
        if line.startswith("#"):
            return line.lstrip("#").strip()
    return ""


def docstring_first_line(path: Path) -> str:
    """First line of the module docstring, without the trailing period."""
    text = read_text(path)
    m = re.search(r'^(?:#!.*\n)?\s*(?:"""|\'\'\')\s*(.*?)\s*(?:\n|"""|\'\'\')', text)
    return m.group(1).strip() if m else ""


# ---------------------------------------------------------------- gathering

def skill_files(root: Path, base: str) -> Dict[str, Path]:
    out: Dict[str, Path] = {}
    folder = root / base
    if folder.is_dir():
        for d in sorted(folder.iterdir()):
            if (d / "SKILL.md").is_file():
                out[d.name] = d / "SKILL.md"
    return out


def agent_files(folder: Path) -> Dict[str, Path]:
    out: Dict[str, Path] = {}
    if folder.is_dir():
        for f in sorted(folder.glob("*.md")):
            out[f.stem] = f
    return out


def load_packs(root: Path) -> List[dict]:
    data = read_json(root / "kit" / "packs.json", {"packs": []})
    packs = data.get("packs", []) if isinstance(data, dict) else []
    return sorted((p for p in packs if isinstance(p, dict) and p.get("name")),
                  key=lambda p: p["name"])


def registered_hooks(root: Path) -> List[Tuple[str, str]]:
    """(event, hook name) pairs in the order .claude/settings.json lists them."""
    settings = read_json(root / ".claude" / "settings.json", {})
    out: List[Tuple[str, str]] = []
    seen = set()

    def add(event: str, command: str) -> None:
        m = HOOK_NAME.search(command)
        if m and (event, m.group(1)) not in seen:
            seen.add((event, m.group(1)))
            out.append((event, m.group(1)))

    status = settings.get("statusLine")
    if isinstance(status, dict):
        add("StatusLine", str(status.get("command", "")))
    hooks = settings.get("hooks", {})
    if isinstance(hooks, dict):
        for event, groups in hooks.items():
            for group in groups if isinstance(groups, list) else []:
                for h in group.get("hooks", []) if isinstance(group, dict) else []:
                    if isinstance(h, dict):
                        add(event, str(h.get("command", "")))
    return out


def md_files(folder: Path) -> List[Path]:
    return sorted(folder.glob("*.md")) if folder.is_dir() else []


def listing(folder: Path) -> List[str]:
    """Names of the entries directly inside a folder, sorted, without hidden ones."""
    if not folder.is_dir():
        return []
    return sorted(p.name for p in folder.iterdir() if not p.name.startswith("."))


# ---------------------------------------------------------------- building

def skill_table(rows: List[Tuple[str, str]]) -> List[str]:
    out = ["| Skill | What it does and when |", "|---|---|"]
    for name, desc in rows:
        out.append("| `%s` | %s |" % (name, cell(desc)))
    return out


def build(root: Path) -> str:
    packs = load_packs(root)
    core_skills = skill_files(root, ".claude/skills")
    pack_skill_names = set()
    pack_agent_names = set()
    for p in packs:
        pack_skill_names |= set(p.get("skills", []))
        pack_agent_names |= set(p.get("agents", []))
        pack_skill_names |= set(skill_files(root, "packs/%s" % p["name"]))
        pack_agent_names |= set(agent_files(root / "packs" / p["name"] / "agents"))

    core = {n: f for n, f in core_skills.items() if n not in pack_skill_names}
    agents = {n: f for n, f in agent_files(root / ".claude" / "agents").items()
              if n not in pack_agent_names}

    out: List[str] = ["# Capabilities", ""]
    out.append("This page is generated by `python3 scripts/capabilities.py`. Do not edit it by hand.")
    out.append("Every count below is computed from the folder as it is.")
    out.append("")

    # core skills
    out += ["## Core skills (%d)" % len(core), ""]
    out.append("These are always available. A skill is a folder with a `SKILL.md` that holds the steps for one kind of work.")
    out.append("")
    out += skill_table([(n, describe(f)) for n, f in sorted(core.items())])
    out.append("")

    # packs
    out += ["## Packs (%d)" % len(packs), ""]
    out.append("A pack is a group of skills that stays off until you turn it on.")
    out.append("")
    for p in packs:
        name = p["name"]
        src = skill_files(root, "packs/%s" % name)
        listed = sorted(set(p.get("skills", [])) | set(src))
        pack_agents = agent_files(root / "packs" / name / "agents")
        agent_names = sorted(set(p.get("agents", [])) | set(pack_agents))
        needs = p.get("needs", [])
        out += ["### %s (%d skills)" % (name, len(listed)), ""]
        out.append(p.get("description", "").strip())
        out.append("")
        out.append("- Needs: %s" % ("; ".join(str(n) for n in needs) if needs else "nothing beyond the kit."))
        out.append("- Turn it on: `python3 scripts/kit.py pack on %s`" % name)
        out.append("")
        rows = []
        for s in listed:
            f = src.get(s) or core_skills.get(s)
            rows.append((s, describe(f) if f else ""))
        out += skill_table(rows)
        if agent_names:
            out += ["", "Agents this pack brings:", ""]
            out += ["| Agent | What it does and when |", "|---|---|"]
            for a in agent_names:
                f = pack_agents.get(a) or agent_files(root / ".claude" / "agents").get(a)
                out.append("| `%s` | %s |" % (a, cell(describe(f) if f else "")))
        out.append("")

    # agents
    out += ["## Agents (%d)" % len(agents), ""]
    out.append("An agent does focused work in its own context. These ship with the kit and need no pack.")
    out.append("")
    if agents:
        out += ["| Agent | What it does and when |", "|---|---|"]
        for n, f in sorted(agents.items()):
            out.append("| `%s` | %s |" % (n, cell(describe(f))))
    else:
        out.append("None.")
    out.append("")

    # hooks
    hooks = registered_hooks(root)
    out += ["## Hooks (%d)" % len(hooks), ""]
    out.append("A hook is a small script Claude Code runs on its own at a set moment. These are registered in `.claude/settings.json`. Each fails open: if it cannot run, the session carries on without it.")
    out.append("")
    if hooks:
        out += ["| Event | Hook | What it does |", "|---|---|---|"]
        for event, name in hooks:
            line = docstring_first_line(root / ".claude" / "hooks" / (name + ".py"))
            out.append("| %s | `%s` | %s |" % (event, name, cell(line)))
    else:
        out.append("None.")
    out.append("")

    # checks
    rules = md_files(root / ".claude" / "rules")
    out += ["## Checks (%d)" % len(rules), ""]
    out.append("Short rules in `.claude/rules/` that load on their own. They are the short form of the principle pages below.")
    out.append("")
    if rules:
        out += ["| File | Heading |", "|---|---|"]
        for f in rules:
            out.append("| `.claude/rules/%s` | %s |" % (f.name, cell(first_heading(f))))
    else:
        out.append("None.")
    out.append("")

    # principles
    pages = md_files(root / "docs" / "principles")
    out += ["## Principle pages (%d)" % len(pages), ""]
    out.append("Longer guidance in `docs/principles/`. Read the page that matches the work.")
    out.append("")
    if pages:
        out += ["| Page | Heading |", "|---|---|"]
        for f in pages:
            out.append("| `docs/principles/%s` | %s |" % (f.name, cell(first_heading(f))))
    else:
        out.append("None.")
    out.append("")

    # templates and examples
    templates = [n for n in listing(root / "templates")]
    out += ["## Templates (%d)" % len(templates), ""]
    out.append("Starting points in `templates/`. Copy one into `business/` and fill it in.")
    out.append("")
    out += ["- `%s`" % n for n in templates] or ["None."]
    out.append("")
    examples = listing(root / "examples")
    out += ["## Examples (%d)" % len(examples), ""]
    out.append("A worked example in `examples/`.")
    out.append("")
    out += ["- `%s`" % n for n in examples] or ["None."]
    out.append("")

    text = "\n".join(out).rstrip("\n") + "\n"
    return text


# ---------------------------------------------------------------- main

def main(argv: Optional[List[str]] = None, root: Optional[Path] = None) -> int:
    ap = argparse.ArgumentParser(prog="capabilities.py",
                                 description="Write docs/capabilities.md from the tree.")
    ap.add_argument("--check", action="store_true",
                    help="write nothing; exit 1 when the page on disk is not current")
    ap.add_argument("--root", help="use this folder as the repo root")
    args = ap.parse_args(argv)
    base = Path(args.root).resolve() if args.root else (root or ROOT)
    text = build(base)
    target = base / OUTPUT
    if args.check:
        current = read_text(target) if target.is_file() else None
        if current != text:
            print("%s is out of date. Run: python3 scripts/capabilities.py" % OUTPUT)
            return 1
        print("%s is current." % OUTPUT)
        return 0
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(str(target), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("Wrote %s." % OUTPUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
