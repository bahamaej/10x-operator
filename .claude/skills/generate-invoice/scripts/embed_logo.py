#!/usr/bin/env python3
"""Embed a logo image into an HTML document as a base64 data URI.

Why: a generated invoice or terms document may be saved in any folder and then
opened in a browser or rendered to PDF. A relative or absolute logo path can
break depending on where the file ends up. Embedding the logo inline makes the
document self-contained: the logo always renders, anywhere, with no path to fix.

Replaces the first `<img ... src="...">` in the file with the data URI. Run it
after filling the template, before rendering.

Usage: python3 embed_logo.py <html_file> <logo_file>
"""
import base64
import mimetypes
import re
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: python3 embed_logo.py <html_file> <logo_file>")
        return 2
    html_path = Path(sys.argv[1])
    logo_path = Path(sys.argv[2])
    if not html_path.exists():
        print(f"HTML not found: {html_path}")
        return 2
    if not logo_path.exists():
        print(f"Logo not found: {logo_path}. Leaving the document's logo as-is.")
        return 1

    mime = mimetypes.guess_type(str(logo_path))[0] or "image/png"
    data = base64.b64encode(logo_path.read_bytes()).decode("ascii")
    uri = f"data:{mime};base64,{data}"

    html = html_path.read_text()
    new, n = re.subn(
        r'(<img[^>]*\bsrc=")[^"]*(")',
        lambda m: m.group(1) + uri + m.group(2),
        html,
        count=1,
    )
    if n == 0:
        print("No <img src> found to embed.")
        return 1
    html_path.write_text(new)
    print(f"Embedded {logo_path.name} into {html_path.name} (self-contained).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
