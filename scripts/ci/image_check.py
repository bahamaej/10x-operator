#!/usr/bin/env python3
"""Image check: every image a tracked `.md` or `.html` file embeds from a relative path
must exist. Standard library only; Python 3.9 and later.

Looks at markdown `![alt](path)` and HTML `<img src="path">`. Skips web URLs, `data:`
URIs, root-absolute paths, paths with placeholders (`<`, `{`, `$`), and markdown code
fences. A query string or `#fragment` is dropped; `%20` style escapes are decoded.

Usage: python scripts/ci/image_check.py [--root DIR]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Iterator, List, Tuple
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _common as C  # noqa: E402

MD_IMG = re.compile(r"!\[[^\]]*\]\(\s*(<[^>]+>|[^)\s]+)(?:\s+[\"'][^)]*[\"'])?\s*\)")
HTML_IMG = re.compile(r"<img\b[^>]*?\bsrc\s*=\s*[\"']([^\"']+)[\"']", re.IGNORECASE)
REMOTE = re.compile(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|//|#|/)")


def targets(rel: str, text: str) -> Iterator[Tuple[int, str]]:
    if rel.lower().endswith(".md"):
        lines = C.md_lines_outside_fences(text)
    else:
        lines = enumerate(text.splitlines(), 1)
    for n, line in lines:
        for m in MD_IMG.finditer(line):
            yield n, m.group(1).strip("<>")
        for m in HTML_IMG.finditer(line):
            yield n, m.group(1)


def check(root: Path) -> List[str]:
    out: List[str] = []
    for rel, text in C.text_files(root, (".md", ".html", ".htm")):
        base = (root / rel).parent
        for n, raw in targets(rel, text):
            if REMOTE.match(raw) or any(c in raw for c in "<{$"):
                continue
            path = unquote(raw.split("#", 1)[0].split("?", 1)[0])
            if path and not (base / path).exists():
                out.append("%s:%d: image not found: %s" % (rel, n, raw))
    return out


if __name__ == "__main__":
    sys.exit(C.finish(check(C.parse_root(sys.argv[1:])), "image_check"))
