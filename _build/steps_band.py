#!/usr/bin/env python3
"""Move the checkout step chips out of the header into their own band.

Before: cart / payment / receipt pages carried <div class="steps"> (or .pg-steps)
inside the header, so on a phone the three chips shared the nav row with the brand,
the language switch and the cart button. They were either squeezed or dropped
entirely (the header is hidden below 760px).

After: one band directly under the header, chips centred on their own line with
real breathing room, identical on every template and every width.

Idempotent: a page that already has <div class="steps-band"> is skipped.
"""
import re, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TPL = ROOT / "templates"
SLUGS = ["atelier-estates", "canvas-ed", "greenroot", "lumina-care", "maison-form",
         "pulse-lab", "roastline", "sizzle", "vectorflow"]
PAGES = ["cart", "payment", "receipt"]

STYLE = (
    '<style id="steps-band">'
    '.steps-band{position:relative;z-index:2}'
    '.steps-band-in{display:flex;justify-content:center;padding:14px 16px}'
    '.steps-band .steps,.steps-band .pg-steps{display:flex;align-items:center;'
    'justify-content:center;flex-wrap:wrap;gap:8px;margin:0}'
    '@media (min-width:760px){.steps-band-in{padding:18px 24px 16px}}'
    '@media (max-width:400px){.steps-band-in{padding:12px 10px}'
    '.steps-band .steps,.steps-band .pg-steps{gap:6px}'
    '.steps-band .steps>a,.steps-band .steps>span,.steps-band .pg-steps>a{'
    'padding:7px 9px;font-size:11px}}'
    '</style>'
)

BLOCK_RE = re.compile(r'<div class="(steps|pg-steps)">[\s\S]*?</div>')
HEADER_RE = re.compile(r'<header\b[\s\S]*?</header>')
OLD_STYLE_RE = re.compile(r'<style id="steps-row">[\s\S]*?</style>')


def fix(path: pathlib.Path):
    html = path.read_text(encoding="utf-8")
    if 'class="steps-band"' in html:
        return "skip (already banded)"

    m = HEADER_RE.search(html)
    if not m:
        return "no header"
    header = m.group(0)
    b = BLOCK_RE.search(header)
    if not b:
        return "no steps in header"
    block = b.group(0)

    new_header = header.replace(block, "", 1)
    # tidy the gap the removal may leave inside a flex row
    new_header = re.sub(r"[ \t]{2,}", " ", new_header)

    band = '<div class="steps-band"><div class="steps-band-in">' + block + "</div></div>"
    html = html[:m.start()] + new_header + "\n" + band + html[m.end():]

    if OLD_STYLE_RE.search(html):
        html = OLD_STYLE_RE.sub(STYLE, html, count=1)
    elif "</head>" in html:
        html = html.replace("</head>", STYLE + "</head>", 1)
    else:
        return "no </head>"

    path.write_text(html, encoding="utf-8")
    return "moved (%s)" % ("pg-steps" if "pg-steps" in block else "steps")


def main():
    for slug in SLUGS:
        for page in PAGES:
            p = TPL / slug / (page + ".html")
            if not p.exists():
                print("missing", p)
                continue
            print("%-16s %-8s %s" % (slug, page, fix(p)))


if __name__ == "__main__":
    main()
