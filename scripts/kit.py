#!/usr/bin/env python3
"""Kit tool: versions, the kit file list, the pack switch and the updater.

Standard library only. Runs on Python 3.9 and later, on macOS, Linux and Windows.
Run from anywhere: paths are relative to the repo root, found from this file.

    python3 scripts/kit.py version
    python3 scripts/kit.py release-manifest
    python3 scripts/kit.py verify
    python3 scripts/kit.py pack list | on <name> | off <name>
    python3 scripts/kit.py mirror
    python3 scripts/kit.py update --plan --from <folder|archive|https url>
    python3 scripts/kit.py update --apply --from <...>
    python3 scripts/kit.py update --undo

The rule: anything the kit did not ship is yours, and the kit never writes it.
Every write and removal goes through WriteGuard, which refuses seed files that
are present and every user file.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
import zipfile
from pathlib import Path
from typing import Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parent.parent

# Which paths are which. First match wins. Mirrors the "Which paths are which"
# table in the ownership spec. Classes:
#   kit      shipped and kept current by releases
#   seed     shipped once, the person's from then on (created only when missing)
#   user     the person's; never listed, never written
#   machine  written only by this script; never listed in owned.json
#   never    not part of the tree at all (git internals, caches)
PATH_CLASSES = [
    (".git/**", "never"),
    ("**/__pycache__/**", "never"),
    ("**/*.pyc", "never"),
    ("**/.DS_Store", "never"),
    ("kit/state.json", "machine"),
    ("kit/backups/**", "machine"),
    ("kit/owned.json", "machine"),
    (".agents/skills/**", "machine"),  # generated mirror; whether it ships is open
    (".env.example", "seed"),
    (".gitignore", "seed"),
    (".env", "user"),
    (".env.*", "user"),
    (".claude/settings.local.json", "user"),
    (".claude/skills/*/references/*-setup.md", "seed"),
    ("packs/*/*/references/*-setup.md", "seed"),
    ("business/clients/AGENTS.md", "kit"),
    ("business/projects/AGENTS.md", "kit"),
    ("business/clients/CLAUDE.md", "kit"),
    ("business/projects/CLAUDE.md", "kit"),
    ("business/profile.md", "seed"),
    ("business/brand/voice.md", "seed"),
    ("business/brand/contact.md", "seed"),
    ("business/brand/billing.md", "seed"),
    ("business/offers/tiers.md", "seed"),
    ("business/crm/pipeline.md", "seed"),
    ("business/**/README.md", "seed"),
    ("knowledge/README.md", "seed"),
    ("knowledge/MEMORY.md", "seed"),
    ("business/**", "user"),
    ("knowledge/**", "user"),
    ("**", "kit"),
]

# Where an edited kit file's change belongs, by path prefix. First match wins.
WHERE_IT_BELONGS = [
    ("AGENTS.md", "Your own instructions belong in business/profile.md."),
    ("CLAUDE.md", "Your own instructions belong in business/profile.md."),
    (".claude/settings.json", "Your own settings belong in .claude/settings.local.json."),
    (".claude/skills/", "To change a kit skill for your business, use business/profile.md, the skill's setup file, or a skill of your own with a new name."),
    ("packs/", "To change a pack skill for your business, use business/profile.md, the skill's setup file, or a skill of your own with a new name."),
    ("templates/", "To keep your own version of a template, copy it into business/."),
    ("", "A change like this belongs in a file of your own. The kit never writes files it did not ship."),
]

STATE = "kit/state.json"
OWNED = "kit/owned.json"
VERSION = "kit/VERSION"
PACKS = "kit/packs.json"
BACKUPS = "kit/backups"
MIRROR = ".agents/skills"
SKILLS = ".claude/skills"
AGENTS_DIR = ".claude/agents"
PACK_DESCRIPTION_MISSING = "Description to be written."


class KitError(Exception):
    """A plain-language error that stops the command."""


class ProtectedPathError(KitError):
    """Raised when something asks to write a seed file that is present, or a user file."""


# ---------------------------------------------------------------- helpers

def _glob_to_regex(pattern: str) -> "re.Pattern[str]":
    out, i = "", 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out += "(?:.*/)?"
            i += 3
        elif pattern.startswith("**", i):
            out += ".*"
            i += 2
        elif pattern[i] == "*":
            out += "[^/]*"
            i += 1
        elif pattern[i] == "?":
            out += "[^/]"
            i += 1
        else:
            out += re.escape(pattern[i])
            i += 1
    return re.compile("^" + out + "$")


_CLASS_RULES = [(_glob_to_regex(p.casefold()), c) for p, c in PATH_CLASSES]


def classify(rel: str) -> str:
    """Class of a repo-relative path by the table above, ignoring letter case."""
    low = rel.casefold()
    for rx, cls in _CLASS_RULES:
        if rx.match(low):
            return cls
    return "kit"


class UnsafePathError(KitError):
    """A path or name from a release or from saved state that could leave the copy."""


class CreateConflictError(KitError):
    """A file appeared at a path the update was about to add."""


class ChangedSincePlanError(KitError):
    """A file the update was about to replace or remove changed after the plan was made."""


_RESERVED = ({"con", "prn", "aux", "nul"} | {"com%d" % i for i in range(1, 10)}
             | {"lpt%d" % i for i in range(1, 10)})

# Each part of a path may hold only these characters. Plain ASCII closes the look-alike
# names: Unicode spellings that one file system treats as the same name (NFC and NFD on
# macOS, characters HFS+ ignores, non-ASCII device names) and Windows short names (~).
_PART_OK = re.compile(r"[A-Za-z0-9._-]+\Z")


def safe_rel(path, single: bool = False) -> str:
    """Return path if it is a plain relative path inside the copy; raise UnsafePathError if not.

    single=True also requires one part (pack, skill and agent names).
    """
    if not isinstance(path, str) or not path:
        raise UnsafePathError("Refused an empty or broken path: %r. Nothing was changed." % (path,))
    parts = path.split("/")
    bad = (path.startswith("/") or chr(92) in path or ":" in path
           or any(ord(c) < 32 or ord(c) == 127 for c in path)
           or (single and len(parts) != 1))
    for part in parts:
        if (part in ("", ".", "..") or part != part.rstrip(". ") or not _PART_OK.match(part)
                or part.split(".")[0].casefold() in _RESERVED or part.casefold() == ".git"):
            bad = True
    if bad:
        raise UnsafePathError("Refused the unsafe path %r. Nothing was changed." % path)
    return path


def file_hash(path: Path) -> str:
    """sha256 of a file with CRLF normalized to LF (binary files hashed as is)."""
    data = path.read_bytes()
    if b"\0" not in data[:8000]:
        data = data.replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def rel_of(root: Path, path: Path) -> str:
    return path.relative_to(root).as_posix()


def abs_of(root: Path, rel: str) -> Path:
    return root.joinpath(*rel.split("/"))


def read_json(path: Path, default=None):
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def dump_json(data) -> bytes:
    return (json.dumps(data, indent=2, sort_keys=False) + "\n").encode("utf-8")


def where_it_belongs(rel: str) -> str:
    for prefix, line in WHERE_IT_BELONGS:
        if rel.startswith(prefix):
            return line
    return WHERE_IT_BELONGS[-1][1]


def _gitignore_rules(root: Path) -> List[str]:
    gi = root / ".gitignore"
    if not gi.exists():
        return []
    rules = []
    for line in gi.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and not line.startswith("!"):
            rules.append(line)
    return rules


def _ignored(rel: str, rules: List[str]) -> bool:
    parts = rel.split("/")
    for rule in rules:
        dir_only = rule.endswith("/")
        pat = rule.rstrip("/")
        if "/" in pat:
            rx = _glob_to_regex(pat.lstrip("/"))
            for n in range(1, len(parts) + 1):
                if rx.match("/".join(parts[:n])) and (not dir_only or n < len(parts)):
                    return True
        else:
            rx = _glob_to_regex(pat)
            candidates = parts[:-1] if dir_only else parts
            if any(rx.match(p) for p in candidates):
                return True
    return False


def list_files(root: Path) -> List[str]:
    """Every file in the tree that is not git-ignored, as sorted posix paths.

    Uses git when the root is a git work tree; otherwise walks the folder and
    applies the root .gitignore.
    """
    files = None
    if not os.environ.get("KIT_NO_GIT") and (root / ".git").exists():
        try:
            top = subprocess.run(["git", "-C", str(root), "rev-parse", "--show-toplevel"],
                                 capture_output=True, text=True, check=True).stdout.strip()
            if Path(top).resolve() == root.resolve():
                out = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--cached",
                                      "--others", "--exclude-standard"],
                                     capture_output=True, check=True).stdout
                files = [p for p in out.decode("utf-8").split("\0") if p]
        except (OSError, subprocess.CalledProcessError):
            files = None
    if files is None:
        rules = _gitignore_rules(root)
        files = []
        for dirpath, dirnames, filenames in os.walk(root):
            d = Path(dirpath)
            dirnames[:] = [n for n in dirnames if n != ".git"]
            for name in filenames:
                rel = rel_of(root, d / name)
                if not _ignored(rel, rules):
                    files.append(rel)
    keep = []
    for rel in files:
        if classify(rel) == "never" or not abs_of(root, rel).is_file():
            continue
        keep.append(rel)
    return sorted(set(keep))


def _prune_empty_dirs(root: Path, rel_dirs: List[str]) -> None:
    """Remove each listed folder that is empty, deepest first.

    A folder is skipped, not refused, when its path is unsafe, it or a parent is a
    link, or it resolves outside the copy.
    """
    guard = WriteGuard(root)
    rels = {r for r in rel_dirs if isinstance(r, str)}
    for rel in sorted(rels, key=lambda r: r.count("/"), reverse=True):
        try:
            p = guard.target(rel)
        except KitError:
            continue
        if os.path.islink(str(p)):
            continue
        try:
            if p.is_dir() and not any(p.iterdir()):
                p.rmdir()
        except OSError:
            pass


def _parents(rel: str) -> List[str]:
    parts = rel.split("/")[:-1]
    return ["/".join(parts[:n]) for n in range(1, len(parts) + 1)]


# ---------------------------------------------------------------- the write guard

class WriteGuard:
    """The one door every write and removal goes through.

    Refuses, always: user paths (business/ and knowledge/ outside the seed and
    kit rows, .env, .claude/settings.local.json) and any seed file that is
    present. A present seed may be removed only when it is byte-identical to a
    hash the caller recorded when it wrote that file itself (pack off, undo).
    Everything else must be a machine path or a path the kit knows it ships.
    """

    def __init__(self, root: Path, kit_paths=None, seed_paths=None):
        self.root = root
        self.kit_paths = set(kit_paths or ())
        self.seed_paths = set(seed_paths or ())

    def target(self, rel: str) -> Path:
        """Absolute path for rel. Refused if it leaves the copy or passes through a linked folder."""
        safe_rel(rel)
        cur = self.root
        for part in rel.split("/")[:-1]:
            cur = cur / part
            if os.path.islink(str(cur)):
                raise ProtectedPathError("Refused to write %s. The folder %s is a link." % (rel, rel_of(self.root, cur)))
        target = abs_of(self.root, rel)
        try:
            target.resolve().relative_to(self.root.resolve())
        except ValueError:
            raise ProtectedPathError("Refused to write %s. It is outside this copy." % rel)
        return target

    def check(self, rel: str, removing: bool = False, expected_hash: Optional[str] = None) -> None:
        safe_rel(rel)
        cls = classify(rel)
        target = abs_of(self.root, rel)
        if cls in ("user", "never"):
            raise ProtectedPathError("Refused to write %s. It is your file." % rel)
        if cls == "seed" or rel in self.seed_paths:
            if not target.exists():
                if removing:
                    return
                return  # a missing seed may be created
            if removing and expected_hash and target.is_file() and file_hash(target) == expected_hash:
                return
            raise ProtectedPathError("Refused to write %s. It is a starter file that is yours now." % rel)
        if cls == "machine":
            return
        if rel in self.kit_paths:
            return
        raise ProtectedPathError("Refused to write %s. The kit did not ship it, so it is yours." % rel)

    @staticmethod
    def _require_hash(rel: str, target: Path, expected_hash: Optional[str]) -> None:
        """Refuse if the file at target is not the one the caller saw (expected_hash)."""
        if expected_hash is None:
            return
        if not os.path.lexists(str(target)) or not target.is_file() or file_hash(target) != expected_hash:
            raise ChangedSincePlanError("Refused to change %s. It changed after the plan was made, "
                                        "so it may be yours now." % rel)

    def write_bytes(self, rel: str, data: bytes, create: bool = False,
                    expected_hash: Optional[str] = None) -> None:
        """Write rel. With create=True, refuse if anything is at that path now.

        With expected_hash, refuse unless the file there now has that hash.
        """
        self.check(rel)
        target = self.target(rel)
        if create and os.path.lexists(str(target)):
            raise CreateConflictError("Refused to add %s. A file appeared there after the plan was made." % rel)
        self._require_hash(rel, target, expected_hash)
        target.parent.mkdir(parents=True, exist_ok=True)
        if create:
            try:
                _write_new_file(target, data)
            except FileExistsError:
                raise CreateConflictError("Refused to add %s. A file appeared there after the plan was made." % rel)
            return
        tmp = target.with_name(target.name + ".kit-tmp")
        if os.path.islink(str(tmp)):
            raise ProtectedPathError("Refused to write %s. A link sits at %s.kit-tmp." % (rel, rel))
        if os.path.lexists(str(tmp)):
            os.unlink(str(tmp))
        _write_new_file(tmp, data)
        os.replace(str(tmp), str(target))

    def copy(self, src: Path, rel: str, create: bool = False, expected_hash: Optional[str] = None) -> None:
        self.write_bytes(rel, src.read_bytes(), create=create, expected_hash=expected_hash)

    def remove(self, rel: str, expected_hash: Optional[str] = None) -> None:
        """Remove rel. With expected_hash, refuse unless the file there now has that hash."""
        self.check(rel, removing=True, expected_hash=expected_hash)
        target = self.target(rel)
        if os.path.lexists(str(target)):
            self._require_hash(rel, target, expected_hash)
            target.unlink()


def _write_new_file(path: Path, data: bytes) -> None:
    """Create path and write data. Fails if anything, a link included, is already there."""
    flags = (os.O_WRONLY | os.O_CREAT | os.O_EXCL
             | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0))
    fd = os.open(str(path), flags, 0o644)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
    except BaseException:
        try:
            os.unlink(str(path))
        except OSError:
            pass
        raise


# ---------------------------------------------------------------- kit model

class Kit:
    """One copy of the kit on disk."""

    def __init__(self, root: Path):
        self.root = root

    # reading
    def version(self) -> str:
        p = abs_of(self.root, VERSION)
        return p.read_text(encoding="utf-8").strip() if p.exists() else "unknown"

    def owned(self) -> Optional[dict]:
        return read_json(abs_of(self.root, OWNED))

    def packs(self) -> List[dict]:
        data = read_json(abs_of(self.root, PACKS), {"packs": []})
        return data.get("packs", [])

    def pack(self, name: str) -> Optional[dict]:
        for p in self.packs():
            if p["name"] == name:
                return p
        return None

    def state(self) -> Optional[dict]:
        st = read_json(abs_of(self.root, STATE))
        if st:
            for key in ("installed_files", "pack_copies", "mirror_files"):
                for p in st.get(key) or {}:
                    safe_rel(p)
            for n in st.get("packs_on") or []:
                safe_rel(n, single=True)
            b = (st.get("last_update") or {}).get("backup")
            if b:
                safe_rel(b)
        return st

    def new_state(self) -> dict:
        owned = self.owned() or {"files": {}}
        return {
            "installed_version": self.version(),
            "packs_on": [],
            "installed_files": {p: e["sha256"] for p, e in owned["files"].items() if e["class"] == "kit"},
            "pack_copies": {},
            "mirror_files": {},
            "last_update": None,
        }

    def state_or_new(self) -> dict:
        return self.state() or self.new_state()

    def received(self) -> Dict[str, str]:
        """Hash of every kit file as this copy received it."""
        st = self.state()
        if st is not None:
            return dict(st.get("installed_files", {}))
        owned = self.owned() or {"files": {}}
        return {p: e["sha256"] for p, e in owned["files"].items() if e["class"] == "kit"}

    def guard(self, extra_kit=(), state: Optional[dict] = None) -> WriteGuard:
        owned = self.owned() or {"files": {}}
        st = state if state is not None else (self.state() or {})
        kit_paths = {p for p, e in owned["files"].items() if e["class"] == "kit"}
        kit_paths |= set(st.get("installed_files", {}))
        kit_paths |= {VERSION, OWNED}
        kit_paths |= set(extra_kit)
        seeds = {p for p, e in owned["files"].items() if e["class"] == "seed"}
        return WriteGuard(self.root, kit_paths, seeds)

    def write_state(self, state: dict, guard: WriteGuard) -> None:
        guard.write_bytes(STATE, dump_json(state))

    def pack_skill_files(self, pack: dict) -> Dict[str, str]:
        """Map of copy target under .claude/skills to source path under packs/."""
        out = {}
        safe_rel(pack.get("name"), single=True)
        for n in list(pack.get("skills", [])) + list(pack.get("agents", [])):
            safe_rel(n, single=True)
        for skill in pack.get("skills", []):
            src_dir = abs_of(self.root, "packs/%s/%s" % (pack["name"], skill))
            if not src_dir.is_dir():
                continue
            for f in sorted(src_dir.rglob("*")):
                if f.is_file() and classify(rel_of(self.root, f)) != "never":
                    rest = rel_of(src_dir, f)
                    out["%s/%s/%s" % (SKILLS, skill, rest)] = rel_of(self.root, f)
        for agent in pack.get("agents", []):
            src = "packs/%s/agents/%s.md" % (pack["name"], agent)
            if abs_of(self.root, src).is_file():
                out["%s/%s.md" % (AGENTS_DIR, agent)] = src
        return out


# ---------------------------------------------------------------- packs.json and owned.json

def scan_packs(root: Path) -> List[dict]:
    """Regenerate the pack catalogue: descriptions and needs kept, skill lists from the tree."""
    old = {p["name"]: p for p in read_json(abs_of(root, PACKS), {"packs": []}).get("packs", [])}
    packs = []
    packs_dir = abs_of(root, "packs")
    if packs_dir.is_dir():
        for d in sorted(packs_dir.iterdir()):
            if not d.is_dir() or d.name.startswith((".", "_")):
                continue
            skills = sorted(s.name for s in d.iterdir()
                            if s.is_dir() and (s / "SKILL.md").is_file())
            agents_dir = d / "agents"
            agents = sorted(a.stem for a in agents_dir.glob("*.md")) if agents_dir.is_dir() else []
            prev = old.get(d.name, {})
            packs.append({
                "name": d.name,
                "description": prev.get("description", PACK_DESCRIPTION_MISSING),
                "skills": skills,
                "agents": agents,
                "needs": prev.get("needs", []),
            })
    return packs


def write_packs_manifest(root: Path) -> List[dict]:
    packs = scan_packs(root)
    guard = WriteGuard(root, {PACKS})
    guard.write_bytes(PACKS, dump_json({"packs": packs}))
    return packs


def build_owned(root: Path, packs: List[dict]) -> dict:
    kit = Kit(root)
    st = kit.state() or {}
    copies = set(st.get("pack_copies", {}))
    pack_skill_names = {}
    for p in packs:
        for s in p["skills"]:
            pack_skill_names[s] = p["name"]
    files = {}
    for rel in list_files(root):
        if rel in copies:
            continue
        cls = classify(rel)
        if cls not in ("kit", "seed"):
            continue
        parts = rel.split("/")
        if rel.startswith(SKILLS + "/") and len(parts) > 3 and parts[2] in pack_skill_names:
            raise KitError("%s/%s is in the pack %s but is not a recorded pack copy. Turn the pack off or move the folder."
                           % (SKILLS, parts[2], pack_skill_names[parts[2]]))
        entry = {"class": cls, "sha256": file_hash(abs_of(root, rel))}
        if parts[0] == "packs" and len(parts) > 2:
            entry["pack"] = parts[1]
        files[rel] = entry
    return {"version": kit.version(), "files": files}


def cmd_release_manifest(root: Path) -> int:
    packs = write_packs_manifest(root)
    owned = build_owned(root, packs)
    WriteGuard(root, {OWNED}).write_bytes(OWNED, dump_json(owned))
    kinds = {}
    for e in owned["files"].values():
        kinds[e["class"]] = kinds.get(e["class"], 0) + 1
    print("Wrote kit/packs.json: %d packs." % len(packs))
    print("Wrote kit/owned.json for version %s: %d kit files, %d starter files."
          % (owned["version"], kinds.get("kit", 0), kinds.get("seed", 0)))
    return 0


# ---------------------------------------------------------------- verify

def cmd_verify(root: Path, strict: bool = False) -> int:
    kit = Kit(root)
    owned = kit.owned()
    problems: List[str] = []
    notes: List[str] = []
    if owned is None:
        print("kit/owned.json is missing. Run: python3 scripts/kit.py release-manifest")
        return 1
    st = kit.state()
    copies = (st or {}).get("pack_copies", {})
    if owned.get("version") != kit.version():
        problems.append("kit/VERSION says %s but kit/owned.json says %s." % (kit.version(), owned.get("version")))
    for rel, e in sorted(owned["files"].items()):
        p = abs_of(root, rel)
        if not p.is_file():
            problems.append("Listed but missing: %s" % rel)
        elif e["class"] == "kit" and file_hash(p) != e["sha256"]:
            if strict:
                problems.append("Changed since the list was made: %s" % rel)
            else:
                notes.append("You changed the kit file %s." % rel)
    for rel in list_files(root):
        if rel in owned["files"] or rel in copies:
            continue
        cls = classify(rel)
        if cls in ("kit", "seed"):
            if strict:
                problems.append("Not in the kit list: %s" % rel)
            elif cls == "kit":
                notes.append("Treated as yours: %s" % rel)
    on_disk = {p["name"]: p for p in scan_packs(root)}
    listed = {p["name"]: p for p in kit.packs()}
    for name in sorted(set(on_disk) | set(listed)):
        a, b = on_disk.get(name), listed.get(name)
        if a is None:
            problems.append("kit/packs.json lists the pack %s but packs/%s is missing." % (name, name))
        elif b is None:
            problems.append("packs/%s is not in kit/packs.json." % name)
        elif a["skills"] != b["skills"] or a["agents"] != b["agents"]:
            problems.append("kit/packs.json is out of date for the pack %s." % name)
    for name in (st or {}).get("packs_on", []):
        pack = kit.pack(name)
        if pack is None:
            problems.append("The pack %s is on but is not in kit/packs.json." % name)
            continue
        for target, src in kit.pack_skill_files(pack).items():
            t = abs_of(root, target)
            if classify(target) == "seed":
                continue
            if not t.is_file():
                problems.append("Pack copy missing: %s" % target)
            elif file_hash(t) != file_hash(abs_of(root, src)):
                received = (st or {}).get("installed_files", {}).get(target)
                if not strict and received and file_hash(t) != received:
                    notes.append("You changed your copy of the pack file %s." % target)
                else:
                    problems.append("Pack copy differs from packs/: %s" % target)
    mirror = abs_of(root, MIRROR)
    if mirror.is_dir():
        src_root = abs_of(root, SKILLS)
        for f in sorted(src_root.rglob("*")):
            if f.is_file() and classify(rel_of(root, f)) != "never":
                m = mirror / f.relative_to(src_root)
                if not m.is_file() or file_hash(m) != file_hash(f):
                    problems.append("Mirror out of date: %s" % rel_of(root, m))
        for d in sorted(mirror.iterdir()):
            if d.is_dir() and not (src_root / d.name).is_dir():
                problems.append("Mirror has a skill that is gone: %s" % rel_of(root, d))
    for n in notes:
        print(n)
    if problems:
        print("Verify found %d problem%s:" % (len(problems), "" if len(problems) == 1 else "s"))
        for p in problems:
            print("  " + p)
        return 1
    print("Verify passed: %d listed files checked." % len(owned["files"]))
    return 0


# ---------------------------------------------------------------- packs

def _missing_needs(pack: dict) -> List[str]:
    out = []
    for need in pack.get("needs", []):
        kind, name = need.get("kind"), need.get("name", "")
        why = need.get("why", "")
        if kind == "command" and shutil.which(name) is None:
            out.append("This pack needs the command %s, which was not found. %s" % (name, why))
        elif kind == "env" and not os.environ.get(name):
            out.append("This pack needs %s, which is not set in your environment. If it is in .env, ignore this. %s" % (name, why))
        elif kind not in ("command", "env"):
            out.append("This pack needs %s. %s" % (name, why))
    return [o.strip() for o in out]


def cmd_pack_list(root: Path) -> int:
    kit = Kit(root)
    on = set((kit.state() or {}).get("packs_on", []))
    packs = kit.packs()
    if not packs:
        print("No packs found in kit/packs.json.")
        return 0
    for p in packs:
        n = len(p["skills"])
        line = "%-10s %-3s  %d skill%s. %s" % (p["name"], "on" if p["name"] in on else "off",
                                                n, "" if n == 1 else "s", p["description"])
        needs = [n.get("name", "") for n in p.get("needs", [])]
        if needs:
            line += " Needs: %s." % ", ".join(needs)
        print(line)
    return 0


def _mirror_target(target: str) -> Optional[str]:
    if target.startswith(SKILLS + "/"):
        return MIRROR + target[len(SKILLS):]
    return None


def cmd_pack_on(root: Path, name: str) -> int:
    kit = Kit(root)
    pack = kit.pack(name)
    if pack is None:
        print("There is no pack called %s. Run: python3 scripts/kit.py pack list" % name)
        return 1
    st = kit.state_or_new()
    if name in st["packs_on"]:
        print("The pack %s is already on." % name)
        return 0
    files = kit.pack_skill_files(pack)
    owned = kit.owned() or {"files": {}}
    # name clash check: a folder or agent already there that is not ours to write
    for skill in pack["skills"]:
        folder = abs_of(root, "%s/%s" % (SKILLS, skill))
        if not folder.exists():
            continue
        for f in folder.rglob("*"):
            if not f.is_file():
                continue
            rel = rel_of(root, f)
            if rel in st.get("pack_copies", {}):
                continue
            if classify(rel) == "seed" and rel in files:
                continue  # their setup file from an earlier time the pack was on
            print("Refused: %s/%s already exists and is not a copy from this pack. "
                  "Rename that folder, then turn the pack on again." % (SKILLS, skill))
            return 1
    for agent in pack.get("agents", []):
        rel = "%s/%s.md" % (AGENTS_DIR, agent)
        if abs_of(root, rel).exists() and rel not in st.get("pack_copies", {}):
            print("Refused: %s already exists and is not a copy from this pack." % rel)
            return 1
    mirror_on = abs_of(root, MIRROR).is_dir()
    extra = set(files)
    if mirror_on:
        extra |= {m for m in (_mirror_target(t) for t in files) if m}
    guard = kit.guard(extra_kit=extra, state=st)
    for target, src in sorted(files.items()):
        t = abs_of(root, target)
        if classify(target) == "seed" and t.exists():
            print("Kept your %s." % target)
            continue
        guard.copy(abs_of(root, src), target)
        h = file_hash(t)
        st["installed_files"][target] = h
        st.setdefault("pack_copies", {})[target] = name
        m = _mirror_target(target) if mirror_on else None
        if m:
            guard.copy(t, m)
            st.setdefault("mirror_files", {})[m] = h
    st["packs_on"] = sorted(set(st["packs_on"]) | {name})
    kit.write_state(st, guard)
    for skill in pack["skills"]:
        print("Added the skill %s." % skill)
    for agent in pack.get("agents", []):
        print("Added the agent %s." % agent)
    for line in _missing_needs(pack):
        print(line)
    print("The pack %s is on." % name)
    return 0


def cmd_pack_off(root: Path, name: str) -> int:
    kit = Kit(root)
    st = kit.state()
    if st is None or name not in st.get("packs_on", []):
        print("The pack %s is not on." % name)
        return 0
    copies = st.get("pack_copies", {})
    mine = sorted(p for p, n in copies.items() if n == name)
    guard = kit.guard(extra_kit=set(st.get("mirror_files", {})), state=st)
    kept, dirs = [], []
    for rel in mine:
        t = abs_of(root, rel)
        recorded = st["installed_files"].get(rel)
        if t.is_file() and file_hash(t) != recorded:
            kept.append(rel)
        elif t.exists():
            guard.remove(rel, expected_hash=recorded)
            dirs.extend(_parents(rel))
        m = _mirror_target(rel)
        if m and m in st.get("mirror_files", {}):
            mp = abs_of(root, m)
            if mp.is_file() and file_hash(mp) == st["mirror_files"][m]:
                guard.remove(m, expected_hash=st["mirror_files"][m])
                dirs.extend(_parents(m))
            st["mirror_files"].pop(m, None)
        copies.pop(rel, None)
        st["installed_files"].pop(rel, None)
    _prune_empty_dirs(root, [d for d in dirs if d.count("/") >= 2])
    st["packs_on"] = [p for p in st["packs_on"] if p != name]
    kit.write_state(st, guard)
    pack = kit.pack(name) or {"skills": [], "agents": []}
    for skill in pack.get("skills", []):
        if not any(k.startswith("%s/%s/" % (SKILLS, skill)) for k in kept):
            print("Removed the skill %s." % skill)
    for rel in kept:
        print("Left %s because you changed it. It is yours now." % rel)
    print("The pack %s is off." % name)
    return 0


def cmd_mirror(root: Path) -> int:
    kit = Kit(root)
    st = kit.state_or_new()
    recorded = st.setdefault("mirror_files", {})
    src_root = abs_of(root, SKILLS)
    wanted = {}
    for f in sorted(src_root.rglob("*")):
        rel = rel_of(root, f)
        if f.is_file() and classify(rel) != "never":
            try:
                safe_rel(rel)
            except UnsafePathError:
                print("Left %s out of the mirror. Rename it with letters, digits, dots, dashes "
                      "and underscores only, then run the mirror again."
                      % rel.encode("ascii", "backslashreplace").decode("ascii"))
                continue
            wanted[MIRROR + "/" + rel_of(src_root, f)] = f
    guard = kit.guard(extra_kit=set(wanted) | set(recorded), state=st)
    written, removed, dirs = 0, 0, []
    for m, src in wanted.items():
        mp = abs_of(root, m)
        if mp.is_file() and m not in recorded and file_hash(mp) != file_hash(src):
            print("Left %s. It is not a copy this tool made." % m)
            continue
        if not mp.is_file() or file_hash(mp) != file_hash(src):
            guard.copy(src, m)
            written += 1
        recorded[m] = file_hash(mp)
    for m in sorted(set(recorded) - set(wanted)):
        mp = abs_of(root, m)
        if mp.is_file() and file_hash(mp) == recorded[m]:
            guard.remove(m, expected_hash=recorded[m])
            dirs.extend(_parents(m))
            removed += 1
        recorded.pop(m, None)
    _prune_empty_dirs(root, [d for d in dirs if d.count("/") >= 2])
    kit.write_state(st, guard)
    print("Mirror refreshed in %s: %d written, %d removed." % (MIRROR, written, removed))
    return 0


# ---------------------------------------------------------------- update

MAX_DOWNLOAD = 50 * 1024 * 1024
MAX_EXTRACT = 200 * 1024 * 1024
MAX_FILES = 20000


def _too_big() -> KitError:
    return KitError("The release is larger than this tool accepts (%d MB or %d files). Nothing was changed."
                    % (MAX_EXTRACT // (1024 * 1024), MAX_FILES))


def _member_name(name: str, dest: Path) -> str:
    """The checked name of an archive entry, or "" for the archive's own top entry."""
    n = name
    while n.startswith("./"):
        n = n[2:]
    n = n.rstrip("/")
    if n in ("", "."):
        return ""
    try:
        safe_rel(n)
        dest.joinpath(*n.split("/")).resolve().relative_to(dest.resolve())
    except (UnsafePathError, ValueError):
        raise KitError("The archive has an unsafe path: %s. Nothing was changed." % name)
    return n


def _safe_members_zip(zf: zipfile.ZipFile, dest: Path) -> None:
    infos = zf.infolist()
    if len(infos) > MAX_FILES or sum(i.file_size for i in infos) > MAX_EXTRACT:
        raise _too_big()
    total = 0
    for info in infos:
        n = _member_name(info.filename, dest)
        if not n:
            continue
        target = dest.joinpath(*n.split("/"))
        if info.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        with zf.open(info) as src, open(str(target), "wb") as out:
            while True:
                chunk = src.read(1 << 16)
                if not chunk:
                    break
                total += len(chunk)
                if total > MAX_EXTRACT:
                    raise _too_big()
                out.write(chunk)


def _safe_members_tar(tf: tarfile.TarFile, dest: Path) -> None:
    members, total = [], 0
    for m in tf.getmembers():
        if m.issym() or m.islnk() or m.isdev() or not (m.isfile() or m.isdir()):
            raise KitError("The archive has an unsafe entry: %s. Nothing was changed." % m.name)
        if not _member_name(m.name, dest):
            continue
        total += max(m.size, 0)
        members.append(m)
        if len(members) > MAX_FILES or total > MAX_EXTRACT:
            raise _too_big()
    if hasattr(tarfile, "data_filter"):
        tf.extractall(str(dest), members=members, filter="data")
    else:
        tf.extractall(str(dest), members=members)


class _HttpsOnlyRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not newurl.lower().startswith("https://"):
            raise KitError("The link sent the download to %s, which is not https. Nothing was changed." % newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _download(url: str, local: Path) -> None:
    opener = urllib.request.build_opener(_HttpsOnlyRedirect)
    total = 0
    with opener.open(url, timeout=60) as resp, open(str(local), "wb") as out:  # noqa: S310 (https only)
        while True:
            chunk = resp.read(1 << 16)
            if not chunk:
                break
            total += len(chunk)
            if total > MAX_DOWNLOAD:
                raise KitError("The download is larger than %d MB, so it was stopped. Nothing was changed."
                               % (MAX_DOWNLOAD // (1024 * 1024)))
            out.write(chunk)


def _sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(str(path), "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def open_release(source: str, workdir: Path, sha256: Optional[str] = None) -> Path:
    """Return the root folder of the release named by --from."""
    if source.startswith("https://"):
        name = "release-download.zip" if source.endswith(".zip") else "release-download.tar.gz"
        local = workdir / name
        _download(source, local)
        source = str(local)
    elif "://" in source:
        raise KitError("Only https links or local paths are accepted for --from.")
    src = Path(source).expanduser().resolve()
    if src.is_dir():
        if sha256:
            raise KitError("A checksum applies to an archive or a link, not a folder. Nothing was changed.")
        base = src
    elif src.is_file():
        if sha256:
            if _sha256_of(src) != sha256.strip().lower():
                raise KitError("The release does not match the checksum you gave. Nothing was changed.")
            print("The release matches the checksum you gave.")
        else:
            print("This release was not checked against a published checksum.")
        base = workdir / "release"
        base.mkdir()
        if zipfile.is_zipfile(str(src)):
            with zipfile.ZipFile(str(src)) as zf:
                _safe_members_zip(zf, base)
        elif tarfile.is_tarfile(str(src)):
            with tarfile.open(str(src)) as tf:
                _safe_members_tar(tf, base)
        else:
            raise KitError("%s is not a folder, a .zip or a .tar.gz." % source)
    else:
        raise KitError("Could not find %s." % source)
    if (base / "kit" / "owned.json").is_file():
        return base
    subs = [d for d in base.iterdir() if d.is_dir()]
    if len(subs) == 1 and (subs[0] / "kit" / "owned.json").is_file():
        return subs[0]
    raise KitError("The release has no kit/owned.json, so it cannot be applied.")


def _refuse_links(release_root: Path, rel: str) -> None:
    """Refuse the release if rel, or any folder on the way to it, is a link."""
    cur = release_root
    for part in rel.split("/"):
        cur = cur / part
        if os.path.islink(str(cur)):
            raise UnsafePathError("The release has a link at %s, which this tool does not follow. "
                                  "Nothing was changed." % rel_of(release_root, cur))


def validate_release(new: "Kit") -> dict:
    """Refuse the whole release if any path or name in it is unsafe, is a link or claims the wrong class."""
    for rel in (OWNED, PACKS, VERSION):
        _refuse_links(new.root, rel)
    owned = new.owned()
    if not isinstance(owned, dict) or not isinstance(owned.get("files"), dict):
        raise KitError("The release has no usable kit/owned.json. Nothing was changed.")
    folded: Dict[str, str] = {}
    for rel, e in owned["files"].items():
        safe_rel(rel)
        _refuse_links(new.root, rel)
        f = rel.casefold()
        if f in folded:
            raise UnsafePathError("The release lists %s and %s, which are the same path on some systems. "
                                  "Nothing was changed." % (folded[f], rel))
        folded[f] = rel
        cls = classify(rel)
        claimed = e.get("class") if isinstance(e, dict) else None
        if cls not in ("kit", "seed") or claimed != cls:
            raise UnsafePathError("The release lists %s as a %s file, which the kit may not ship. "
                                  "Nothing was changed." % (rel, claimed))
    for pack in new.packs():
        for target, src in new.pack_skill_files(pack).items():
            if src not in owned["files"]:
                raise UnsafePathError("The release has the pack file %s, which its own file list leaves out. "
                                      "Nothing was changed." % src)
    return owned


class Action:
    def __init__(self, kind: str, rel: str, src: Optional[Path] = None, line: str = "",
                 new_hash: Optional[str] = None, keep_hash: Optional[str] = None,
                 seen_hash: Optional[str] = None):
        self.kind = kind        # create, replace, remove, keep, nothing
        self.rel = rel
        self.src = src
        self.line = line
        self.new_hash = new_hash
        self.keep_hash = keep_hash  # received hash to carry forward for a kept file
        self.seen_hash = seen_hash  # hash of the file the plan saw, for replace and remove


def plan_update(root: Path, rel_root: Path) -> Tuple[List[Action], dict]:
    kit = Kit(root)
    new = Kit(rel_root)
    old_owned = kit.owned()
    if old_owned is None:
        raise KitError("This copy has no kit/owned.json, so the updater cannot tell your changes from the kit's files.")
    new_owned = validate_release(new)
    for rel, e in new_owned["files"].items():
        p = abs_of(rel_root, rel)
        if not p.is_file() or file_hash(p) != e["sha256"]:
            raise KitError("The release does not match its own file list at %s, so it may be damaged. "
                           "Nothing was changed." % rel)
    received = kit.received()
    st = kit.state()
    packs_on = list((st or {}).get("packs_on", []))
    old_copies = dict((st or {}).get("pack_copies", {}))
    actions: List[Action] = []

    def judge(rel: str, src: Path, cls: str) -> Action:
        t = abs_of(root, rel)
        new_h = file_hash(src)
        if cls == "seed":
            if t.exists():
                return Action("nothing", rel)
            return Action("create", rel, src, "Add the starter file %s." % rel, new_h)
        if not t.exists():
            return Action("create", rel, src, "Add %s." % rel, new_h)
        cur = file_hash(t)
        if cur == new_h:
            return Action("nothing", rel, new_hash=new_h)
        if rel == VERSION or received.get(rel) == cur:
            return Action("replace", rel, src, "Update %s." % rel, new_h, seen_hash=cur)
        if rel not in received:
            return Action("keep", rel, line="Keep %s. A file of yours is already at that path, so the new kit file was not added." % rel)
        return Action("keep", rel, line="Keep your version of %s. You changed it, so the update leaves it. %s"
                      % (rel, where_it_belongs(rel)), keep_hash=received.get(rel))

    new_paths = set()
    for rel, e in sorted(new_owned["files"].items()):
        new_paths.add(rel)
        actions.append(judge(rel, abs_of(rel_root, rel), e["class"]))
    # pack copies, refreshed from the new packs/
    new_copies: Dict[str, str] = {}
    still_on = []
    for name in packs_on:
        pack = new.pack(name)
        if pack is None:
            print("The pack %s is no longer in the kit. Its copies are treated as removed." % name)
            continue
        still_on.append(name)
        for target, src in sorted(new.pack_skill_files(pack).items()):
            new_copies[target] = name
            new_paths.add(target)
            actions.append(judge(target, abs_of(rel_root, src), classify(src)))
    # files the new release no longer ships
    old_kit = {p for p, e in old_owned["files"].items() if e["class"] == "kit"}
    old_kit |= set(old_copies)
    old_kit |= {p for p in received if classify(p) == "kit"}
    for rel in sorted(old_kit - new_paths):
        if classify(rel) != "kit" or rel in (OWNED,):
            continue
        t = abs_of(root, rel)
        if not t.is_file():
            continue
        cur = file_hash(t)
        if cur == received.get(rel):
            actions.append(Action("remove", rel, line="Remove %s. The new release no longer ships it." % rel,
                                  seen_hash=cur))
        else:
            actions.append(Action("keep", rel, line="Keep %s. The new release no longer ships it, but you changed it, so it stays." % rel))
    info = {"from": kit.version(), "to": new.version(), "packs_on": still_on,
            "new_copies": new_copies, "new_owned": new_owned}
    return actions, info


AUTO_RUN = (".claude/settings.json", ".claude/hooks/", ".claude/agents/", ".mcp.json", "scripts/")


def _runs_on_its_own(rel: str) -> bool:
    low = rel.casefold()
    parts = low.split("/")
    return low.startswith(AUTO_RUN) or (parts[0] == "packs" and len(parts) > 3 and parts[2] == "agents")


def print_plan(actions: List[Action], info: dict) -> None:
    auto = [a for a in actions if a.kind in ("create", "replace", "remove") and _runs_on_its_own(a.rel)]
    if auto:
        print("This release changes files that run on their own or set permissions:")
        for a in auto:
            print("  %s %s" % ({"create": "Add", "replace": "Update", "remove": "Remove"}[a.kind], a.rel))
        print("Take releases only from the kit's GitHub releases page.")
    counts = {}
    for a in actions:
        counts[a.kind] = counts.get(a.kind, 0) + 1
        if a.kind != "nothing":
            print(a.line)
    print("Update from %s to %s: %d to add, %d to update, %d to remove, %d of yours kept, %d already current."
          % (info["from"], info["to"], counts.get("create", 0), counts.get("replace", 0),
             counts.get("remove", 0), counts.get("keep", 0), counts.get("nothing", 0)))


def _merge_in_progress(root: Path) -> bool:
    g = root / ".git"
    return g.is_dir() and any((g / n).exists() for n in ("MERGE_HEAD", "REBASE_HEAD", "rebase-merge", "rebase-apply"))


def cmd_update(root: Path, mode: str, source: Optional[str], sha256: Optional[str] = None) -> int:
    if mode == "undo":
        return cmd_undo(root)
    if not source:
        print("Say where the new release is: --from <folder, .zip, .tar.gz or https link>.")
        return 2
    if mode == "apply" and _merge_in_progress(root):
        print("A git merge or rebase is in progress. Finish it, then run the update again.")
        return 2
    work = Path(tempfile.mkdtemp(prefix="kit-update-"))
    try:
        rel_root = open_release(source, work, sha256)
        actions, info = plan_update(root, rel_root)
        if mode == "plan":
            print("This is a plan. Nothing has been written.")
            print_plan(actions, info)
            return 0
        print_plan(actions, info)
        return apply_update(root, actions, info)
    finally:
        shutil.rmtree(str(work), ignore_errors=True)


def _new_backup_dir(root: Path) -> str:
    stamp = datetime.datetime.now().strftime("%Y-%m-%dT%H%M%S")
    name, n = stamp, 1
    while abs_of(root, "%s/%s" % (BACKUPS, name)).exists():
        n += 1
        name = "%s-%d" % (stamp, n)
    return "%s/%s" % (BACKUPS, name)


def apply_update(root: Path, actions: List[Action], info: dict) -> int:
    kit = Kit(root)
    old_state = kit.state()
    st = json.loads(json.dumps(old_state)) if old_state else kit.new_state()
    touch = [a for a in actions if a.kind in ("create", "replace", "remove")]
    if not touch and old_state and old_state.get("installed_version") == info["to"]:
        # Already on this release: no backup, no state change, so the last real update stays undoable.
        print("Nothing to update. This copy is already on %s. Nothing was written." % info["to"])
        return 0
    backup = _new_backup_dir(root)
    extra = {a.rel for a in touch} | set(info["new_copies"])
    guard = kit.guard(extra_kit=extra, state=st)
    manifest = {"from": info["from"], "to": info["to"], "created": {}, "changed": {}, "removed": [],
                "created_dirs": [], "state_existed": old_state is not None, "undone": False}
    # back up first: every file to be changed or removed, plus the list and state
    for rel in [a.rel for a in touch if a.kind != "create"] + [OWNED, STATE]:
        p = guard.target(rel)
        if p.is_file():
            guard.write_bytes("%s/files/%s" % (backup, rel), p.read_bytes())
    guard.write_bytes(backup + "/manifest.json", dump_json(manifest))
    try:
        for a in touch:
            if a.kind == "create":
                manifest["created_dirs"].extend(d for d in _parents(a.rel) if not abs_of(root, d).exists())
                guard.copy(a.src, a.rel, create=True)
                manifest["created"][a.rel] = file_hash(abs_of(root, a.rel))
            elif a.kind == "replace":
                guard.copy(a.src, a.rel, expected_hash=a.seen_hash)
                manifest["changed"][a.rel] = file_hash(abs_of(root, a.rel))
            else:
                guard.remove(a.rel, expected_hash=a.seen_hash)
                manifest["removed"].append(a.rel)
                st["installed_files"].pop(a.rel, None)
                st.get("pack_copies", {}).pop(a.rel, None)
            guard.write_bytes(backup + "/manifest.json", dump_json(manifest))
    except (KitError, OSError) as e:
        print(str(e))
        left = _restore(root, guard, backup, manifest)
        manifest["undone"] = True
        guard.write_bytes(backup + "/manifest.json", dump_json(manifest))
        for rel in left:
            print("Left %s because it changed while the update ran." % rel)
        print("The update stopped, and what it had already done was put back. Your files were not touched.")
        return 1
    # new state: kit files at the hash received, kept files at their old received hash
    installed = {}
    for a in actions:
        if a.kind == "remove":
            continue
        if a.kind == "keep":
            if a.keep_hash:
                installed[a.rel] = a.keep_hash
            continue
        if classify(a.rel) == "kit" and (a.rel in info["new_owned"]["files"] or a.rel in info["new_copies"]):
            if a.new_hash:
                installed[a.rel] = a.new_hash
    st["installed_files"] = installed
    st["installed_version"] = info["to"]
    st["packs_on"] = info["packs_on"]
    st["pack_copies"] = {p: n for p, n in info["new_copies"].items() if abs_of(root, p).exists()}
    st.setdefault("mirror_files", {})
    st["last_update"] = {"from": info["from"], "to": info["to"], "backup": backup}
    guard.write_bytes(OWNED, dump_json(info["new_owned"]))
    kit.write_state(st, guard)
    print("Update applied. Your files were not touched. Backup: %s" % backup)
    if abs_of(root, MIRROR).is_dir():
        print("Run python3 scripts/kit.py mirror to refresh %s." % MIRROR)
    print("To undo: python3 scripts/kit.py update --undo")
    return 0


def _restore(root: Path, guard: WriteGuard, brel: str, m: dict) -> List[str]:
    """Put back what an update did, per its manifest. Returns the paths left alone."""
    for rel in list(m["created"]) + list(m["changed"]) + list(m["removed"]) + list(m.get("created_dirs", [])):
        safe_rel(rel)
    left = []
    for rel, h in m["created"].items():
        p = guard.target(rel)
        if p.is_file() and not p.is_symlink() and file_hash(p) == h:
            guard.remove(rel, expected_hash=h)
        elif os.path.lexists(str(p)):
            left.append(rel)
    for rel, h in m["changed"].items():
        p = guard.target(rel)
        if p.is_file() and file_hash(p) != h:
            left.append(rel)
            continue
        guard.write_bytes(rel, guard.target("%s/files/%s" % (brel, rel)).read_bytes())
    for rel in m["removed"]:
        if os.path.lexists(str(guard.target(rel))):
            left.append(rel)
            continue
        guard.write_bytes(rel, guard.target("%s/files/%s" % (brel, rel)).read_bytes())
    _prune_empty_dirs(root, m.get("created_dirs", []))
    return left


def cmd_undo(root: Path) -> int:
    kit = Kit(root)
    st = kit.state()
    brel = ((st or {}).get("last_update") or {}).get("backup")
    if not brel:
        print("There is no update to undo.")
        return 1
    if not brel.startswith(BACKUPS + "/") or brel.count("/") != BACKUPS.count("/") + 1:
        raise UnsafePathError("The recorded backup %s is not a folder in %s. Nothing was changed." % (brel, BACKUPS))
    pre = WriteGuard(root)
    mpath = pre.target(brel + "/manifest.json")
    m = read_json(mpath) if mpath.is_file() else None
    if not m:
        print("The backup %s is missing, so the update cannot be undone." % brel)
        return 1
    if m.get("undone"):
        print("The update from %s to %s was already undone." % (m.get("from"), m.get("to")))
        return 1
    extra = set(m["created"]) | set(m["changed"]) | set(m["removed"])
    guard = kit.guard(extra_kit=extra, state=st)
    left = _restore(root, guard, brel, m)
    owned_bak = guard.target(brel + "/files/kit/owned.json")
    if owned_bak.is_file():
        guard.write_bytes(OWNED, owned_bak.read_bytes())
    state_bak = guard.target(brel + "/files/kit/state.json")
    if m.get("state_existed") and state_bak.is_file():
        guard.write_bytes(STATE, state_bak.read_bytes())
    elif abs_of(root, STATE).exists():
        guard.remove(STATE)
    m["undone"] = True
    guard.write_bytes(brel + "/manifest.json", dump_json(m))
    for rel in left:
        print("Left %s because it changed after the update. It may no longer match version %s." % (rel, m["from"]))
    print("Undid the update from %s to %s. The backup it was restored from is %s." % (m["from"], m["to"], brel))
    return 0


# ---------------------------------------------------------------- version and main

def cmd_version(root: Path) -> int:
    kit = Kit(root)
    print("Kit version %s." % kit.version())
    st = kit.state()
    if st is not None:
        on = st.get("packs_on", [])
        print("Installed version %s. Packs on: %s." % (st.get("installed_version"), ", ".join(on) if on else "none"))
    return 0


def main(argv: Optional[List[str]] = None, root: Optional[Path] = None) -> int:
    root = root or ROOT
    ap = argparse.ArgumentParser(prog="kit.py", description="Kit version, packs and updates.")
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("version")
    sub.add_parser("release-manifest")
    sub.add_parser("packs-manifest")
    pv = sub.add_parser("verify")
    pv.add_argument("--strict", action="store_true",
                    help="for the kit's own repo and its checks: fail on any file that is changed or not in the kit list")
    sub.add_parser("mirror")
    pk = sub.add_parser("pack")
    pk.add_argument("action", choices=["list", "on", "off"])
    pk.add_argument("name", nargs="?")
    up = sub.add_parser("update")
    g = up.add_mutually_exclusive_group(required=True)
    g.add_argument("--plan", action="store_true")
    g.add_argument("--apply", action="store_true")
    g.add_argument("--undo", action="store_true")
    up.add_argument("--from", dest="source")
    up.add_argument("--sha256", help="the published SHA-256 of the archive or link given in --from")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "version":
            return cmd_version(root)
        if args.cmd == "release-manifest":
            return cmd_release_manifest(root)
        if args.cmd == "packs-manifest":
            print("Wrote kit/packs.json: %d packs." % len(write_packs_manifest(root)))
            return 0
        if args.cmd == "verify":
            return cmd_verify(root, args.strict)
        if args.cmd == "mirror":
            return cmd_mirror(root)
        if args.cmd == "pack":
            if args.action == "list":
                return cmd_pack_list(root)
            if not args.name:
                print("Name the pack: python3 scripts/kit.py pack %s <name>" % args.action)
                return 2
            return cmd_pack_on(root, args.name) if args.action == "on" else cmd_pack_off(root, args.name)
        if args.cmd == "update":
            mode = "plan" if args.plan else ("apply" if args.apply else "undo")
            return cmd_update(root, mode, args.source, args.sha256)
        ap.print_help()
        return 2
    except KitError as e:
        print(str(e))
        return 2


if __name__ == "__main__":
    sys.exit(main())
