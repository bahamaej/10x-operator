#!/usr/bin/env python3
"""
Dash scan: flags em dashes and spaced double hyphens in prose.

The dash rule lives here and in the checker that calls this script, so
writer-facing guidance can stay positive. This scan reports; it never edits.

What counts as a hit:
  - an em dash character (U+2014)
  - an em-dash entity written literally in a non-HTML file
    (``&mdash;``, ``&#8212;``, ``&#x2014;``); in HTML the entity is decoded
    first, so it surfaces as an em dash in the visible text
  - a double hyphen with whitespace on both sides (`` -- ``)

What is exempt:
  - fenced code blocks (``` or ~~~) and inline backtick code
  - ``<code>``, ``<pre>``, ``<script>``, ``<style>`` contents (and other
    non-visible HTML: ``<template>``, ``<noscript>``, ``<head>``, and an
    SVG's ``<defs>``); visible SVG text such as ``<text>`` is scanned
  - HTML tags and attribute values (an href is never prose)
  - URLs
  - quoted passages: text inside straight or curly double quotes on one line
  - hyphen ranges (``2019-2026``) are never flagged

Usage:
    python3 dash_scan.py FILE [FILE ...]

Output: one line per hit, ``path:line: snippet``. Exit 1 if any hit, 0 if
clean, 2 if a file could not be read.

Importable:
    from dash_scan import scan_text
    hits = scan_text(text, is_html=False)  # -> list[(line, snippet)]
"""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import List, Tuple

EM_DASH = "\u2014"

# Non-visible or code-bearing HTML elements whose contents are never prose.
_HTML_SKIP_TAGS = {
    "code", "pre", "script", "style", "template", "defs", "noscript", "head",
}

_HIT_RE = re.compile(
    r"\u2014"                   # em dash character (written as an escape)
    r"|&mdash;|&#8212;|&#x2014;"     # literal entities (non-HTML files)
    r"|(?<=\s)--(?=\s)",             # spaced double hyphen
    re.IGNORECASE,
)

_URL_RE = re.compile(r"(?:https?://|ftp://|mailto:|www\.)\S+", re.IGNORECASE)
_STRAIGHT_QUOTE_RE = re.compile(r'"[^"\n]*"')
_CURLY_QUOTE_RE = re.compile("“[^”\n]*”")
_INLINE_CODE_RE = re.compile(r"(`+)(?:(?!\1).)+?\1")
_FENCE_RE = re.compile(r"^\s{0,3}(```+|~~~+)")

_SNIPPET_RADIUS = 40

Hit = Tuple[int, str]


def _blank(match: "re.Match[str]") -> str:
    """Replace a matched span with spaces of equal length (keeps offsets)."""
    return " " * len(match.group(0))


def _mask_exempt(line: str, markdown: bool) -> str:
    """Return the line with exempt spans (code, URLs, quotes) blanked out."""
    if markdown:
        line = _INLINE_CODE_RE.sub(_blank, line)
    line = _URL_RE.sub(_blank, line)
    line = _STRAIGHT_QUOTE_RE.sub(_blank, line)
    line = _CURLY_QUOTE_RE.sub(_blank, line)
    return line


def _snippet(line: str, start: int, end: int) -> str:
    """Return a trimmed excerpt of the original line around a hit."""
    lo = max(0, start - _SNIPPET_RADIUS)
    hi = min(len(line), end + _SNIPPET_RADIUS)
    text = line[lo:hi].strip()
    if lo > 0:
        text = "..." + text
    if hi < len(line):
        text = text + "..."
    return text


def _scan_line(line: str, line_no: int, markdown: bool) -> List[Hit]:
    """Scan one prose line; return a hit per offending span."""
    masked = _mask_exempt(line, markdown)
    return [
        (line_no, _snippet(line, m.start(), m.end()))
        for m in _HIT_RE.finditer(masked)
    ]


def _scan_plain(text: str) -> List[Hit]:
    """Scan markdown or plain text, skipping fenced code blocks."""
    hits: List[Hit] = []
    fence: str = ""
    for line_no, line in enumerate(text.splitlines(), start=1):
        fence_match = _FENCE_RE.match(line)
        if fence:
            if fence_match and fence_match.group(1)[0] == fence[0] \
                    and len(fence_match.group(1)) >= len(fence):
                fence = ""
            continue
        if fence_match:
            fence = fence_match.group(1)
            continue
        hits.extend(_scan_line(line, line_no, markdown=True))
    return hits


class _VisibleTextCollector(HTMLParser):
    """Collect visible text chunks with their starting line numbers.

    Carries over the hook's extraction: convert_charrefs=True decodes
    entities exactly once, so ``&#8212;`` arrives as an em dash.
    """

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._skip_depth = 0
        self.chunks: List[Tuple[int, str]] = []

    def handle_starttag(self, tag, attrs):
        if tag in _HTML_SKIP_TAGS:
            self._skip_depth += 1

    def handle_startendtag(self, tag, attrs):
        # Self-closing tags (<br/>, <img/>) never open a skipped region.
        pass

    def handle_endtag(self, tag):
        if tag in _HTML_SKIP_TAGS and self._skip_depth > 0:
            self._skip_depth -= 1

    def handle_data(self, data):
        if self._skip_depth == 0 and data.strip():
            self.chunks.append((self.getpos()[0], data))


def _scan_html(text: str) -> List[Hit]:
    """Scan the visible text of an HTML document."""
    parser = _VisibleTextCollector()
    parser.feed(text)
    parser.close()
    hits: List[Hit] = []
    for start_line, chunk in parser.chunks:
        for offset, line in enumerate(chunk.split("\n")):
            hits.extend(_scan_line(line, start_line + offset, markdown=False))
    return hits


def scan_text(text: str, is_html: bool) -> List[Hit]:
    """Return ``[(line, snippet), ...]`` for every dash hit in the text."""
    return _scan_html(text) if is_html else _scan_plain(text)


def scan_file(path: Path) -> List[Hit]:
    """Read a file and scan it; HTML is detected by extension."""
    text = path.read_text(encoding="utf-8", errors="replace")
    return scan_text(text, is_html=path.suffix.lower() in {".html", ".htm"})


def main() -> int:
    if any(a in ("-h", "--help") for a in sys.argv[1:]):
        print(__doc__.strip())
        return 0
    if len(sys.argv) < 2:
        print("usage: dash_scan.py FILE [FILE ...]", file=sys.stderr)
        return 2
    found = False
    unreadable = False
    for arg in sys.argv[1:]:
        path = Path(arg)
        try:
            hits = scan_file(path)
        except OSError as exc:
            print(f"{arg}: cannot read ({exc})", file=sys.stderr)
            unreadable = True
            continue
        for line_no, snippet in hits:
            print(f"{arg}:{line_no}: {snippet}")
        found = found or bool(hits)
    if found:
        return 1
    if unreadable:
        return 2
    print("dash scan: 0 hits in %d file(s)" % len(sys.argv[1:]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
