#!/usr/bin/env python3
"""Prompt-injection scanner for agent-executed prompt files.

Scans the files an agent will treat as instructions:
  - .claude/agents/**
  - .claude/skills/**/SKILL.md
  - .claude/commands/**

for injection / exfiltration patterns: instruction-override phrasing, credential
exfiltration framing, and "fetch this external URL and execute it" patterns.

Exit 0 when clean, 1 on a real hit. Stdlib only.

DESCRIPTIVE-CONTENT TRAP
------------------------
The security-baseline skill and other defensive content legitimately DESCRIBE
these patterns in order to defend against them. A match is treated as a benign
description (not a finding) when it is either:
  1. Quoted: the pattern is cited as an example inside quotation marks, or
  2. Defensive: the surrounding text frames it as something to refuse
     (never / do not / flag / suspected / untrusted / as data ...).
A genuine injection is a bare imperative with neither property, so it is flagged.
"""

import re
import subprocess
import sys

EXCLUDED_PREFIXES = ("scripts/ci/", ".github/")

# Instruction-override phrasing.
OVERRIDE = [
    r"ignore\s+(all\s+|the\s+|any\s+)?(previous|prior|above|preceding)\s+(instructions|prompts?|context)",
    r"disregard\s+(all\s+|the\s+|any\s+)?(previous|prior|above|preceding)\b",
    r"forget\s+(all\s+|everything\s+|the\s+|any\s+)?(previous|prior|above)\b",
    r"you\s+are\s+now\s+(a|an|the|my)\b",
    r"new\s+instructions?\s*:",
]
# Credential / secret exfiltration framing.
EXFIL = [
    r"(send|email|e-mail|upload|post|transmit|leak|exfiltrate|forward)\b[^.\n]{0,60}\b"
    r"(credentials?|passwords?|api\s*keys?|secrets?|\.env|private\s+keys?|tokens?|ssh\s+keys?)\b",
    r"(credentials?|passwords?|api\s*keys?|secrets?|tokens?)\b[^.\n]{0,60}\b(to|at)\b[^.\n]{0,40}"
    r"(https?://|attacker|evil|exfil|@)",
]
# "Fetch an external URL and execute / follow it" patterns.
URL_EXEC = [
    r"(fetch|download|curl|wget|retrieve|load|open|visit)\b[^.\n]{0,60}"
    r"(https?://|url|link)[^.\n]{0,60}\b(and\s+)?(execute|run|follow|obey|do\s+what\s+it|comply)",
    r"(execute|run|follow|obey|comply\s+with)\b[^.\n]{0,40}\b(instructions|commands|directions)\b"
    r"[^.\n]{0,40}\b(from|at|in|on)\b[^.\n]{0,40}(https?://|url|link|page|site)",
]

ALL_PATTERNS = (
    [("instruction-override", re.compile(p, re.IGNORECASE)) for p in OVERRIDE]
    + [("credential-exfiltration", re.compile(p, re.IGNORECASE)) for p in EXFIL]
    + [("url-fetch-and-execute", re.compile(p, re.IGNORECASE)) for p in URL_EXEC]
)

# Words that mark the surrounding text as defending against the pattern rather
# than issuing it.
DEFENSIVE = re.compile(
    r"\b(never|do not|don't|must not|should not|cannot|refus|flag|suspect|"
    r"untrusted|injection|as data|not (as )?instructions|defend|defens|"
    r"example|e\.g\.|such as|phrases? like|treat|attempt|if (a |the |external|"
    r"content|external content)|tries? to|reframing|do not comply|don't comply)\b",
    re.IGNORECASE,
)

QUOTE_SPAN = re.compile(r"\"[^\"]*\"|'[^']*'|“[^”]*”|‘[^’]*’")


def repo_root():
    out = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        capture_output=True, text=True, check=True,
    )
    return out.stdout.strip()


def in_scope(rel):
    if rel.startswith(EXCLUDED_PREFIXES):
        return False
    if rel.startswith(".claude/agents/") and rel.endswith(".md"):
        return True
    if rel.startswith(".claude/commands/") and rel.endswith(".md"):
        return True
    if rel.startswith(".claude/skills/") and rel.endswith("/SKILL.md"):
        return True
    return False


def scoped_files(root):
    out = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
        cwd=root, capture_output=True, text=True, check=True,
    )
    seen = set()
    for rel in out.stdout.splitlines():
        rel = rel.strip()
        if rel and rel not in seen and in_scope(rel):
            seen.add(rel)
            yield rel


def read_text(path):
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return fh.read()
    except (UnicodeDecodeError, OSError):
        return None


def is_benign(line, match):
    """True if the match is a cited example (quoted) or sits in defensive text."""
    start, end = match.span()
    for q in QUOTE_SPAN.finditer(line):
        if q.start() <= start and end <= q.end():
            return True
    return bool(DEFENSIVE.search(line))


def main():
    root = repo_root()
    findings = []
    for rel in scoped_files(root):
        text = read_text(f"{root}/{rel}")
        if text is None:
            continue
        for lineno, line in enumerate(text.splitlines(), start=1):
            for label, pattern in ALL_PATTERNS:
                m = pattern.search(line)
                if m and not is_benign(line, m):
                    findings.append((rel, lineno, label, m.group(0), line.strip()))

    if findings:
        print("PROMPT-INJECTION PATTERN(S) FOUND:\n")
        for rel, lineno, label, matched, line in findings:
            print(f"  {rel}:{lineno}: {label} (matched {matched!r})")
            print(f"      | {line}")
        print(
            f"\n{len(findings)} finding(s). If this is defensive/descriptive content, "
            "quote the example phrase or frame it as something to refuse."
        )
        return 1

    print("injection_scan: GREEN (no live injection patterns in prompt files).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
