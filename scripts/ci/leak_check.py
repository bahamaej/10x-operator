#!/usr/bin/env python3
"""Leak check: keep private names, paths, emails and account IDs out of the public repo.

Allowed on purpose: the brand name "Live Your Hobby" and the founder's name (the kit
names them as its source). Blocked:
  1. Private names (clients, partners, the consulting brand and its internals, the
     parent company). They are NOT written in this repo. The readable list lives in a
     private file; `scripts/ci/leak_hashes.json` holds only salted SHA-256 hashes and
     is git-ignored: it exists on the maintainer's machine, not in the public repo.
  2. Home-folder paths (/Users/<name>/, /home/<name>/, C:\\Users\\<name>\\).
  3. Email addresses, except placeholders (example.com and the like).
  4. Account-style IDs: UUIDs and hex strings of 32 or more characters, outside lock
     files, kit/owned.json, the hash file itself and GitHub Actions pinned to a commit.

How names are matched: each tracked text file is split into lowercase words
([a-z0-9]+), and every 1-, 2- and 3-word window on a line is hashed with the salt.
A term is hashed in its spaced form and, for multi-word terms, its joined form
("two words" and "twowords"). The hyphenated form splits into the same words, so the
spaced hash already covers it. A hit prints path and line, never the term.

HONEST LIMIT: a hash of a short, guessable name can be brute-forced by anyone who
tries candidate names against the file. The hash file hides names from a reader and
from a text search of the repo. It does not hide them from a determined attacker.

Usage:
  python scripts/ci/leak_check.py                      check the repo
  python scripts/ci/leak_check.py --root DIR           check another folder
  python scripts/ci/leak_check.py --hashes FILE        use another hash file
  python scripts/ci/leak_check.py --build-hashes PRIVATE.txt
        write scripts/ci/leak_hashes.json from the private list (one term per line,
        '#' comments, up to 3 words per term)
"""
from __future__ import annotations

import hashlib
import json
import re
import secrets
import sys
from pathlib import Path
from typing import Dict, List, Set

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _common as C  # noqa: E402

HASH_FILE = Path(__file__).resolve().parent / "leak_hashes.json"
WORD = re.compile(r"[a-z0-9]+")
MAX_WORDS = 3

HOME_PATH = re.compile(
    r"(?:/Users/|/home/)([A-Za-z0-9._-]+)/|[A-Za-z]:\\Users\\([A-Za-z0-9._-]+)\\"
)
PLACEHOLDER_USERS = {
    "you", "your", "yourname", "your-name", "name", "username", "user", "me", "example",
    "someone", "person", "owner", "shared", "runner", "me", "foo", "bar", "alice", "bob",
    "xxx", "x", "home", "default", "public",
}
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")
PLACEHOLDER_EMAIL_DOMAINS = {"example.com", "example.org", "example.net", "localhost", "users.noreply.github.com"}
PLACEHOLDER_EMAILS = {"noreply@anthropic.com", "noreply@github.com"}
PLACEHOLDER_LOCALS = {"you", "your", "yourname", "name", "user", "username", "me", "email", "someone", "name.surname", "first.last"}
HEXID = re.compile(r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b|\b[0-9a-fA-F]{32,}\b")
ID_EXEMPT_NAMES = ("package-lock.json", "yarn.lock", "pnpm-lock.yaml", "poetry.lock", "Cargo.lock", "Pipfile.lock", "uv.lock", "composer.lock")
ID_EXEMPT_PATHS = {"kit/owned.json", "scripts/ci/leak_hashes.json"}
# A GitHub Action pinned to a commit (`uses: owner/repo@<40 hex>`) in a workflow file.
ACTION_PIN = re.compile(r"^\s*(?:-\s*)?uses:\s*[\w.-]+/[\w./-]+@[0-9a-f]{40}(?:\s*#.*)?\s*$")


def words(text: str) -> List[str]:
    return WORD.findall(text.lower())


def digest(salt: str, form: str) -> str:
    return hashlib.sha256((salt + ":" + form).encode("utf-8")).hexdigest()


def build_hashes(private_file: Path, out: Path) -> int:
    salt = secrets.token_hex(16)
    entries: Dict[str, int] = {}
    for n, raw in enumerate(private_file.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        w = words(line)
        if not w or len(w) > MAX_WORDS:
            print("%s:%d: term must be 1 to %d words" % (private_file.name, n, MAX_WORDS), file=sys.stderr)
            return 1
        entries[digest(salt, " ".join(w))] = len(w)
        if len(w) > 1:
            entries[digest(salt, "".join(w))] = 1
    doc = {
        "about": "Salted SHA-256 of private terms: sha256(salt + ':' + form). Hides names from readers, not from brute force.",
        "salt": salt,
        "entries": [{"h": h, "words": c} for h, c in sorted(entries.items())],
    }
    out.write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")
    print("wrote %s (%d hashes)" % (out, len(entries)))
    return 0


def load_hashes(path: Path):
    doc = json.loads(path.read_text(encoding="utf-8"))
    by_size: Dict[int, Set[str]] = {1: set(), 2: set(), 3: set()}
    for e in doc["entries"]:
        by_size[int(e["words"])].add(e["h"])
    return doc["salt"], by_size


def name_hits(line: str, salt: str, by_size: Dict[int, Set[str]]) -> bool:
    w = words(line)
    for size in (1, 2, 3):
        hs = by_size.get(size)
        if not hs:
            continue
        for i in range(len(w) - size + 1):
            if digest(salt, " ".join(w[i:i + size])) in hs:
                return True
    return False


def check(root: Path, hash_file: Path) -> List[str]:
    findings: List[str] = []
    if hash_file.is_file():
        salt, by_size = load_hashes(hash_file)
    else:
        # The hash file is kept out of the public repo (a short name can be guessed and
        # confirmed against its hash). CI runs the pattern checks; the maintainer runs
        # the name check locally before a push, with the hash file present.
        print("note: no hash file here, so private names were not checked (patterns only)")
        salt, by_size = "", {1: set(), 2: set(), 3: set()}
    have_names = any(by_size.values())
    for rel, text in C.text_files(root):
        if rel == "scripts/ci/leak_hashes.json":
            continue
        id_exempt = rel in ID_EXEMPT_PATHS or rel.rsplit("/", 1)[-1] in ID_EXEMPT_NAMES
        for n, line in enumerate(text.splitlines(), 1):
            if have_names and name_hits(line, salt, by_size):
                findings.append("%s:%d: private name (hashed list)" % (rel, n))
            for m in HOME_PATH.finditer(line):
                user = (m.group(1) or m.group(2) or "").lower()
                if user not in PLACEHOLDER_USERS:
                    findings.append("%s:%d: home-folder path" % (rel, n))
            for m in EMAIL.finditer(line):
                addr = m.group(0).lower()
                local, _, domain = addr.rpartition("@")
                if addr in PLACEHOLDER_EMAILS or domain in PLACEHOLDER_EMAIL_DOMAINS or local in PLACEHOLDER_LOCALS:
                    continue
                findings.append("%s:%d: email address" % (rel, n))
            if (not id_exempt and HEXID.search(line)
                    and not (rel.startswith(".github/workflows/") and ACTION_PIN.match(line))):
                findings.append("%s:%d: account-style ID (UUID or long hex string)" % (rel, n))
    return findings


def main(argv: List[str]) -> int:
    if "--build-hashes" in argv:
        src = Path(argv[argv.index("--build-hashes") + 1])
        return build_hashes(src, HASH_FILE)
    root = C.parse_root(argv)
    hash_file = Path(argv[argv.index("--hashes") + 1]) if "--hashes" in argv else HASH_FILE
    return C.finish(check(root, hash_file), "leak_check")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
