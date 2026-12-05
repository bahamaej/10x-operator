#!/usr/bin/env python3
"""Render a filled invoice HTML to PDF.

The reliable path for a non-technical owner is the browser: open the HTML,
then Print -> Save as PDF (enable "Background graphics", set Margins to None).
This script is the optional automated path. It tries Playwright (best fidelity
for this template's CSS), then WeasyPrint, and otherwise prints instructions.

Usage: python3 render_invoice.py <input.html> <output.pdf>
"""
import sys
from pathlib import Path


def render_playwright(html_path: Path, pdf_path: Path) -> bool:
    try:
        from playwright.sync_api import sync_playwright
    except Exception:
        return False
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(html_path.resolve().as_uri())
        page.wait_for_timeout(400)  # let the web fonts settle
        page.pdf(
            path=str(pdf_path),
            width="850px",
            height="1100px",
            print_background=True,
            margin={"top": "0", "bottom": "0", "left": "0", "right": "0"},
        )
        browser.close()
    return True


def render_weasyprint(html_path: Path, pdf_path: Path) -> bool:
    try:
        from weasyprint import HTML
    except Exception:
        return False
    HTML(filename=str(html_path)).write_pdf(str(pdf_path))
    return True


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: python3 render_invoice.py <input.html> <output.pdf>")
        return 2
    html_path = Path(sys.argv[1])
    pdf_path = Path(sys.argv[2])
    if not html_path.exists():
        print(f"Input not found: {html_path}")
        return 2

    for name, fn in (("Playwright", render_playwright), ("WeasyPrint", render_weasyprint)):
        try:
            if fn(html_path, pdf_path):
                print(f"Rendered with {name}: {pdf_path}")
                return 0
        except Exception as e:  # noqa: BLE001
            print(f"{name} failed: {e}")

    print(
        "No PDF renderer found (Playwright or WeasyPrint).\n"
        f"Open this file in your browser and use Print -> Save as PDF:\n  {html_path.resolve()}\n"
        "In the print dialog: enable 'Background graphics', set Margins to None, "
        "and choose Save as PDF. That produces the same result."
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
