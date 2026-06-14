#!/usr/bin/env python3
"""G-8 brand-identity leak gate.

Scans tracked (and not-ignored) text files for private brand-identity terms
that must never appear in the public repo. Third-party framework names and the
public P.H.A. methodology mark are intentionally NOT banned; flagging them would
be a bug.

Exit 0 when clean, 1 when any leak is found. Stdlib only.

The scan excludes scripts/ci/ and .github/ because the detector and the CI
workflow necessarily contain the banned terms as pattern definitions; matching
those would be the detector flagging itself.
"""

import re
import subprocess
import sys

EXCLUDED_PREFIXES = ("scripts/ci/", ".github/")

# Brand-identity terms ONLY. Word-boundary aware, case-insensitive.
# Do NOT add P.H.A. / personalization-hub-automation or any third-party
# framework name (grand slam, value equation, challenger, disss, eisenhower,
# pareto, hormozi, ferriss, ...). Those are adopted methodology and credited
# attribution; banning them is a bug.
PATTERNS = [
    (re.compile(r"\blyh\b", re.IGNORECASE), "lyh"),
    (re.compile(r"\bhbc\b", re.IGNORECASE), "hbc"),
    (re.compile(r"\bhaibrid\b", re.IGNORECASE), "haibrid"),
    (re.compile(r"\blive\s+your\s+hobby\b", re.IGNORECASE), "live your hobby"),
    (re.compile(r"\beasus\b", re.IGNORECASE), "easus"),
]


def repo_root():
    out = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        capture_output=True, text=True, check=True,
    )
    return out.stdout.strip()


def candidate_files(root):
    """Tracked plus untracked-not-ignored files, so a freshly added leak is
    caught before it is ever committed."""
    out = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
        cwd=root, capture_output=True, text=True, check=True,
    )
    seen = set()
    for rel in out.stdout.splitlines():
        rel = rel.strip()
        if not rel or rel in seen:
            continue
        seen.add(rel)
        if rel.startswith(EXCLUDED_PREFIXES):
            continue
        yield rel


def read_text(path):
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return fh.read()
    except (UnicodeDecodeError, OSError):
        return None  # binary or unreadable; skip


def main():
    root = repo_root()
    hits = []
    for rel in candidate_files(root):
        text = read_text(f"{root}/{rel}")
        if text is None:
            continue
        for lineno, line in enumerate(text.splitlines(), start=1):
            for pattern, label in PATTERNS:
                m = pattern.search(line)
                if m:
                    hits.append((rel, lineno, label, m.group(0), line.strip()))

    if hits:
        print("BRAND-IDENTITY LEAK(S) FOUND:\n")
        for rel, lineno, label, matched, line in hits:
            print(f"  {rel}:{lineno}: banned term '{label}' (matched {matched!r})")
            print(f"      | {line}")
        print(f"\n{len(hits)} leak(s). Remove brand-identity terms before merging.")
        return 1

    print("leak_grep: GREEN (no brand-identity terms found).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
