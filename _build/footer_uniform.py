#!/usr/bin/env python3
"""Give every page of a template the same footer.

Three things made one footer component render differently on every page:

1. The footer sits inside the home page's ``<div class="page">`` frame but is a
   direct child of ``<body>`` everywhere else, so it was 1335px wide on home and
   full width on about/cart.
2. ``--foot-mark-size`` and friends are referenced by the footer rules but never
   defined anywhere, so every footer text size fell back to whatever the page
   inherited - different on every page.
3. Later ``.foot{height:auto}`` patches (including sizzle's payment stylesheet)
   killed the designed footer height on some pages only, shrinking sizzle's cart
   footer to 27px.

This script lifts the footer out of any wrapper so it is always a child of body,
then appends one ``<style id="foot-uniform">`` block built from the values the
home page actually renders (home is the reference), with literal values instead
of the undefined variables. Idempotent.
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
TPL = ROOT / "templates"
VALS = ROOT / "_m" / "footvals_about.json"
MARK = '<style id="foot-uniform">'

VOID = {"br", "img", "input", "meta", "link", "hr", "source", "path", "circle", "rect",
        "use", "area", "base", "col", "embed", "param", "track", "wbr", "ellipse", "line",
        "polygon", "polyline", "stop", "image", "defs", "g", "svg", "symbol"}
TAG = re.compile(r"<(/?)([a-zA-Z][\w:-]*)([^>]*?)(/?)>", re.S)
FOOTER = re.compile(r"<footer\b[\s\S]*?</footer>", re.I)


def stack_at(html, pos):
    stack = []
    for m in TAG.finditer(html, 0, pos):
        closing, name, _, selfclose = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        if name in VOID or selfclose:
            continue
        if closing:
            if stack and stack[-1][0] == name:
                stack.pop()
        else:
            stack.append((name, m.start()))
    return stack


def matching_close(html, open_start, name):
    depth = 0
    for m in TAG.finditer(html, open_start):
        closing, n, _, selfclose = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        if n != name or n in VOID or selfclose:
            continue
        if closing:
            depth -= 1
            if depth == 0:
                return m.end()
        else:
            depth += 1
    return None


def lift_footer(html):
    """Return html with the footer as a direct child of body."""
    m = FOOTER.search(html)
    if not m:
        return html, "no footer"
    stack = stack_at(html, m.start())
    parent = stack[-1] if stack else None
    if not parent or parent[0] == "body":
        return html, "already body-level"
    footer = m.group(0)
    html = html[:m.start()] + html[m.end():]
    close = matching_close(html, parent[1], parent[0])
    if close is None:
        return html, "no wrapper close"
    return html[:close] + "\n" + footer + "\n" + html[close:], "lifted out of %s" % parent[0]


FOOT_PROPS = ["height", "minHeight", "paddingTop", "paddingRight", "paddingBottom", "paddingLeft",
              "display", "flexDirection", "flexWrap", "alignItems", "justifyContent", "gap",
              "gridTemplateColumns", "backgroundColor", "color", "boxSizing"]
KID_PROPS = ["fontSize", "lineHeight", "fontWeight", "letterSpacing", "textTransform", "color", "textAlign"]


def css_decls(style, props):
    out = []
    for k in props:
        v = style.get(k)
        if not v:
            continue
        if k == "alignItems" and v == "flow-start":
            v = "flex-start"
        prop = re.sub(r"([A-Z])", r"-\1", k).lower()
        out.append("%s:%s !important" % (prop, v))
    return ";".join(out)


def block(sel, style, props):
    d = css_decls(style, props)
    return "%s{%s}" % (sel, d) if d else ""


def kids_css(kids):
    seen, out = {}, []
    for k in kids:
        sel = "body " + k["s"]
        seen[sel] = block(sel, k["st"], KID_PROPS)
    for sel, rule in seen.items():
        if rule:
            out.append(rule)
    return "".join(out)


def design_rule(page_html):
    """Pull the designed footer box out of the page CSS: height, padding, grid."""
    out = {}
    for m in re.finditer(r"\.foot\s*\{([^}]*)\}", page_html):
        decl = m.group(1)
        if not re.search(r"(min-)?height\s*:", decl):
            continue
        h = re.search(r"(?:^|;)\s*(?:min-)?height\s*:\s*([0-9.]+)px", decl)
        if h:
            out["height"] = float(h.group(1))
        pad = re.search(r"(?:^|;)\s*padding\s*:\s*([^;]+)", decl)
        if pad:
            out["padding"] = " ".join(pad.group(1).split())
        grid = re.search(r"(?:^|;)\s*grid-template-columns\s*:\s*([^;]+)", decl)
        if grid:
            out["grid"] = " ".join(grid.group(1).split())
        break
    return out


def pad_parts(shorthand):
    v = shorthand.split()
    if len(v) == 1:
        return v[0], v[0]
    if len(v) == 2:
        return v[0], v[1]
    if len(v) == 3:
        return v[0], v[1]
    return v[0], v[3]


def build_css(rec_desktop, rec_mobile, footer_sel, design):
    parts = []
    desk = dict(rec_desktop["footer"])
    try:
        rendered = float(str(rec_desktop["footer"].get("height", "0")).replace("px", ""))
    except ValueError:
        rendered = 0.0
    h = max(design.get("height", 0.0), rendered)
    if h:
        desk["height"] = "%dpx" % round(h)
    desk.pop("minHeight", None)
    if design.get("padding"):
        vt, hz = pad_parts(design["padding"])
        desk["paddingTop"] = vt
        desk["paddingBottom"] = vt
        desk["paddingLeft"] = hz
        desk["paddingRight"] = hz
    if design.get("grid"):
        desk["gridTemplateColumns"] = design["grid"]
    else:
        desk.pop("gridTemplateColumns", None)
    parts.append(block(footer_sel, desk, FOOT_PROPS))
    parts.append("%s{width:100%% !important;max-width:none !important;"
                 "margin-left:0 !important;margin-right:0 !important}" % footer_sel)
    parts.append(kids_css(rec_desktop["kids"]))
    mob = dict(rec_mobile["footer"])
    mob["height"] = "auto"
    mob.pop("minHeight", None)
    inner = [block(footer_sel, mob, FOOT_PROPS),
             "%s{width:100%% !important;max-width:none !important;"
             "margin-left:0 !important;margin-right:0 !important}" % footer_sel,
             kids_css(rec_mobile["kids"])]
    parts.append("@media (max-width:759px){" + "".join(x for x in inner if x) + "}")
    return MARK + "".join(x for x in parts if x) + "</style>"


def main():
    vals = json.loads(VALS.read_text())
    for slug in sorted({k.split("@")[0] for k in vals}):
        d, mo = vals[slug + "@1440"], vals[slug + "@390"]
        if "err" in d or "err" in mo:
            print("SKIP", slug, "measurement failed")
            continue
        pages = sorted(p for p in (TPL / slug).glob("*.html"))
        sample = pages[0].read_text(encoding="utf-8")
        fm = re.search(r"<footer([^>]*)>", sample, re.I)
        cls = re.search(r'class="([^"]+)"', fm.group(1)) if fm else None
        footer_sel = "body ." + cls.group(1).split()[0] if cls else "body footer"
        css = build_css(d, mo, footer_sel, design_rule(sample))
        for p in pages:
            html = p.read_text(encoding="utf-8")
            html, how = lift_footer(html)
            if MARK in html:
                html = re.sub(re.escape(MARK) + r"[\s\S]*?</style>", css, html, count=1)
            elif "</head>" in html:
                html = html.replace("</head>", css + "</head>", 1)
            p.write_text(html, encoding="utf-8")
            print("%-16s %-14s %s" % (slug, p.name, how))


if __name__ == "__main__":
    main()
