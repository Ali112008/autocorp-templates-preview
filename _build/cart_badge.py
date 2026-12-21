#!/usr/bin/env python3
"""Give every template a cart count that actually shows up.

Adding an item wrote to localStorage, but the only counter in the markup was the
little pill inside the mobile bar - hidden on desktop, and never refreshed on the
page you were standing on. So on a desktop product page or a shop grid the click
produced no visible change at all.

This patch, applied to each template's shop.js:

* one badge() that paints the real count on the mobile bar AND on the desktop
  header's cart link (creating the .cart-count pill when it is missing, removing
  it at zero so nothing stale is left behind),
* a short "added" state on the button that was clicked, so the click itself says
  something even before the eye reaches the header,
* refresh on load, on back/forward (pageshow) and when another tab changes the
  cart (storage).

It also injects the badge stylesheet into every page. Idempotent.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
TPL = ROOT / "templates"
MARK = "/* cart-count */"

BADGE = '''  /* cart-count */
  function badge() {
    var n = cart().reduce(function (s, i) { return s + i.qty; }, 0);
    var links = document.querySelectorAll('header a[href*="cart.html"]');
    for (var i = 0; i < links.length; i++) {
      var el = links[i], b = el.querySelector('.cart-count');
      if (!n) { if (b && b.parentNode) b.parentNode.removeChild(b); }
      else {
        if (!b) { b = document.createElement('span'); b.className = 'cart-count'; el.appendChild(b); }
        b.textContent = String(n);
      }
      el.setAttribute('aria-label', L('السلة (' + n + ')', 'Cart (' + n + ')'));
    }
    var mc = document.querySelector('.mnav .mcart .mcount');
    if (mc) { mc.hidden = !n; mc.textContent = n ? String(n) : ''; }
    var mp = document.querySelector('.mnav .mcart');
    if (mp) mp.setAttribute('aria-label', L('السلة (' + n + ')', 'Cart (' + n + ')'));
  }

  function flash(btn) {
    if (!btn || btn.getAttribute('data-flashing')) return;
    btn.setAttribute('data-flashing', '1');
    var html = btn.innerHTML;
    btn.classList.add('is-added');
    btn.innerHTML = L('أُضيف إلى السلة ✓', 'Added to cart ✓');
    setTimeout(function () {
      btn.classList.remove('is-added');
      btn.innerHTML = html;
      btn.removeAttribute('data-flashing');
    }, 1400);
  }
'''

LISTENERS = '''
  /* cart-count: keep the badge honest across reloads and tabs */
  window.addEventListener('pageshow', function () { badge(); });
  window.addEventListener('storage', function (e) {
    if (!e.key || /cart/i.test(e.key)) badge();
  });
'''

STYLE = (
    '<style id="cart-count-css">'
    '.cart-count{display:inline-flex;align-items:center;justify-content:center;min-width:18px;'
    'height:18px;padding:0 5px;margin-inline-start:6px;border-radius:999px;'
    'background:var(--pg-accent,#BD241C);color:#fff;font-family:var(--pg-ui,inherit);'
    'font-size:11px;font-weight:700;line-height:1;vertical-align:middle;box-sizing:border-box}'
    '.is-added{background:var(--pg-ink,#231A17) !important;color:var(--pg-bg,#FFF9ED) !important;'
    'border-color:var(--pg-ink,#231A17) !important}'
    '</style>'
)

BADGE_RE = re.compile(r"  function badge\(\) \{[\s\S]*?\n  \}\n")



BUYBAR_MARK = "/* buy-bar-wired */"

HELPERS = '''  /* buy-bar-wired */
  function pageProduct() {
    var m = location.search.match(/[?&]p=([a-z0-9-]+)/);
    if (m && PRODUCTS[m[1]]) return PRODUCTS[m[1]];
    var nameEl = document.querySelector('.detail h2, .pg-detail h2, h1');
    var priceEl = document.querySelector('.detail .money, .pg-detail .money, .money, .pg-money, .price');
    var imgEl = document.querySelector('.detail .shot img, .pg-detail .shot img, .shot img, .pg-shot img');
    var raw = priceEl ? (priceEl.textContent || '') : '';
    var n = (raw.match(/\\d[\\d,\\s]*/) || [''])[0].replace(/[^0-9]/g, '');
    var nm = nameEl ? nameEl.textContent.replace(/\\s+/g, ' ').trim() : document.title;
    return { id: 'page-' + (location.pathname.split('/').pop() || 'item').replace(/\\W+/g, '-'),
             ar: nm, en: nm, price: parseInt(n, 10) || 0,
             img: imgEl ? imgEl.getAttribute('src') : '', note_ar: '', note_en: '' };
  }

  function addProduct(t) {
    var id = t.getAttribute('data-id');
    if (!id) return pageProduct();
    return { id: id, ar: t.getAttribute('data-nar') || id, en: t.getAttribute('data-nen') || id,
             price: parseInt(t.getAttribute('data-price'), 10) || 0, img: t.getAttribute('data-img') || '',
             note_ar: t.getAttribute('data-note-ar') || '', note_en: t.getAttribute('data-note-en') || '' };
  }

'''

OLD_CLICK = """      var t = e.target.closest ? e.target.closest('.sh-add,.sh-buy,[data-act]') : null;
      if (!t) return;
      if (t.classList.contains('sh-add') || t.classList.contains('sh-buy')) {
        add({ id: t.getAttribute('data-id'), ar: t.getAttribute('data-nar'), en: t.getAttribute('data-nen'),
              price: parseInt(t.getAttribute('data-price'), 10), img: t.getAttribute('data-img'),
              note_ar: t.getAttribute('data-note-ar'), note_en: t.getAttribute('data-note-en') });
        if (t.classList.contains('sh-buy')) { location.href = 'cart.html'; return; }
        flash(t);
        return;
      }"""

NEW_CLICK = """      var t = e.target.closest ? e.target.closest('.sh-add,.sh-buy,.js-add,.js-buy,[data-act]') : null;
      if (!t) return;
      if (t.classList.contains('sh-add') || t.classList.contains('sh-buy') ||
          t.classList.contains('js-add') || t.classList.contains('js-buy')) {
        var prod = addProduct(t);
        if (!prod || !prod.price) return;
        add(prod);
        if (t.classList.contains('sh-buy') || t.classList.contains('js-buy')) { location.href = 'cart.html'; return; }
        flash(t);
        return;
      }"""


def wire_buybar(path):
    js = path.read_text(encoding="utf-8")
    if BUYBAR_MARK in js:
        return "skip"
    if OLD_CLICK not in js:
        return "NO CLICK BLOCK"
    js = js.replace(OLD_CLICK, NEW_CLICK, 1)
    js = js.replace("document.querySelectorAll('.sh-add,.sh-buy')",
                    "document.querySelectorAll('.sh-add,.sh-buy,.js-add,.js-buy')", 1)
    anchor = "  function productPage()"
    if anchor in js:
        js = js.replace(anchor, HELPERS + anchor, 1)
    path.write_text(js, encoding="utf-8")
    return "wired"


def patch_js(path):
    js = path.read_text(encoding="utf-8")
    if MARK in js:
        return "skip"
    m = BADGE_RE.search(js)
    if not m:
        return "NO BADGE FN"
    js = js[:m.start()] + BADGE + js[m.end():]

    # flash on add, for both naming schemes
    if "if (t.classList.contains('sh-buy')) location.href = 'cart.html';" in js:
        js = js.replace(
            "if (t.classList.contains('sh-buy')) location.href = 'cart.html';",
            "if (t.classList.contains('sh-buy')) { location.href = 'cart.html'; return; }\n        flash(t);")
    if "if (t.classList.contains('js-buy')) location.href = 'cart.html';" in js:
        js = js.replace(
            "if (t.classList.contains('js-buy')) location.href = 'cart.html';",
            "if (t.classList.contains('js-buy')) { location.href = 'cart.html'; return; }\n        flash(t);")

    # listeners just before the boot IIFE tail
    anchor = "  function boot()"
    if anchor in js and "pageshow" not in js:
        js = js.replace(anchor, LISTENERS + "\n" + anchor, 1)
    path.write_text(js, encoding="utf-8")
    return "patched"


def patch_html(path):
    html = path.read_text(encoding="utf-8")
    if '<style id="cart-count-css">' in html:
        return "skip"
    if "</head>" not in html:
        return "no head"
    path.write_text(html.replace("</head>", STYLE + "</head>", 1), encoding="utf-8")
    return "styled"


def main():
    for d in sorted(p for p in TPL.iterdir() if p.is_dir() and p.name != "fonts"):
        js = d / "shop.js"
        print("%-16s shop.js %s" % (d.name, patch_js(js) if js.exists() else "MISSING"))
        print("%-16s buybar %s" % ("", wire_buybar(js) if js.exists() else "MISSING"))
        n = 0
        for page in sorted(d.glob("*.html")):
            if patch_html(page) == "styled":
                n += 1
        print("%-16s %d pages styled" % ("", n))


if __name__ == "__main__":
    main()
