# -*- coding: utf-8 -*-
"""Mobile buy bar: price + add to cart + buy now, on the product page only.

Ali, 21 Dec 7:17 pm: the seven-link bottom bar is gone; the only bottom bar is
this buy bar, and it lives on the product page. Idempotent.
Run after mobile_nav.py.
"""
import io, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mobile_nav import T as NAV

ROOT = '/downloads/bundle/templates'

# slug: product page
PAGE = {
    'atelier-estates': 'residence.html',
    'canvas-ed': 'details.html',
    'cartpulse': 'product.html',
    'greenroot': 'box.html',
    'lumina-care': 'visit.html',
    'maison-form': 'details.html',
    'pulse-lab': 'details.html',
    'roastline': 'item.html',
    'sizzle': 'dish.html',
    'vectorflow': 'details.html',
}

# selectors hidden on mobile because the buy bar replaces them
HIDE = {'cartpulse': '.cp-buyrow'}

CSS = '''<style id="buybar-css">
  .shbuy{display:none}
  @media (max-width:1100px){
    body{padding-bottom:96px !important}
    .shbuy{display:flex;align-items:center;gap:8px;position:fixed;inset-inline:0;bottom:0;z-index:80;
      padding:9px 12px;background:%(card)s;border-top:1px solid %(line)s;box-sizing:border-box;
      font-family:var(--ui, system-ui)}
    .shbuy .shbuy-price{font-family:var(--ui, system-ui);font-weight:700;font-size:13px;color:%(text)s;
      white-space:nowrap;direction:ltr;unicode-bidi:isolate;flex:0 0 auto}
    .shbuy button{flex:1 1 0;min-width:0;font-family:var(--ui, system-ui);font-weight:600;font-size:12px;
      line-height:1.2;padding:11px 8px;border-radius:999px;cursor:pointer;white-space:nowrap;
      overflow:hidden;text-overflow:ellipsis;border:1px solid %(accent)s}
    .shbuy .shbuy-add{background:transparent;color:%(accent)s}
    .shbuy .shbuy-buy{background:%(accent)s;color:%(onaccent)s;border-color:%(accent)s}
%(hide)s  }
</style>'''

BAR = '''<div class="shbuy" role="group" aria-label="Buy / الشراء">
  <span class="shbuy-price">EGP 0</span>
  <button class="shbuy-add js-add" type="button"><span data-ar="أضف إلى السلة" data-en="Add to cart">أضف إلى السلة</span></button>
  <button class="shbuy-buy js-buy" type="button"><span data-ar="اشترِ الآن" data-en="Buy now">اشترِ الآن</span></button>
</div>'''


def run(slug):
    cfg = NAV[slug]
    p = os.path.join(ROOT, slug, PAGE[slug])
    h = io.open(p, encoding='utf-8').read()
    h = re.sub(r'<style id="buybar-css">[\s\S]*?</style>\s*', '', h)
    h = re.sub(r'<div class="shbuy"[\s\S]*?</div>\s*', '', h)
    hide = ''
    if slug in HIDE:
        hide = '    %s{display:none !important}\n' % HIDE[slug]
    css = CSS % dict(cfg, hide=hide)
    h = h.replace('</body>', css + '\n' + BAR + '\n</body>')
    io.open(p, 'w', encoding='utf-8').write(h)
    print('buy bar ->', slug, PAGE[slug])


if __name__ == '__main__':
    for slug in (sys.argv[1:] or list(PAGE)):
        run(slug)
