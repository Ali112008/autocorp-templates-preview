# -*- coding: utf-8 -*-
"""Mobile navigation + full review pagebar for every template page.

Run after the page generators (make_index / cfg_*.py / latin_all / digits_css):
    python3 /downloads/build/mobile_nav.py
Idempotent: re-running replaces the injected blocks.
"""
import io, os, re, sys

ROOT = '/downloads/bundle/templates'

# slug: (palette, pages[(file, ar, en)])
T = {
 'atelier-estates': dict(
    ink='#25251F', card='#FBFAF6', line='#DFDAD0', accent='#806537', text='#25251F', soft='#EDE9DF',
    pages=[('index.html', 'الرئيسية', 'Home'), ('residences.html', 'العقارات', 'Residences'),
           ('residence.html', 'الوحدة', 'Residence'), ('about.html', 'من نحن', 'About'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'canvas-ed': dict(
    ink='#231F3D', card='#FFFDF7', line='#E4DEDB', accent='#403490', text='#231F3D', soft='#E7DEF8',
    pages=[('index.html', 'الرئيسية', 'Home'), ('catalog.html', 'الدورات', 'Courses'),
           ('details.html', 'الدورة', 'Course'), ('about.html', 'طريقتنا', 'Our approach'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'cartpulse': dict(
    ink='#173D30', card='#FFFDF7', line='#DCD8C6', accent='#173D30', text='#173D30', soft='#DFE9D7',
    pages=[('home.html', 'الرئيسية', 'Home'), ('aisles.html', 'الأقسام', 'Aisles'),
           ('product.html', 'المنتج', 'Product'), ('about.html', 'من نحن', 'About'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'greenroot': dict(
    ink='#173D30', card='#FFFDF7', line='#DCD8C6', accent='#173D30', text='#173D30', soft='#DFE9D7',
    pages=[('index.html', 'الرئيسية', 'Home'), ('shop.html', 'المتجر', 'Shop'),
           ('box.html', 'الصندوق', 'Box'), ('about.html', 'من نحن', 'About'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'lumina-care': dict(
    ink='#15333F', card='#FFFFFF', line='#DCE7EE', accent='#125A55', text='#15333F', soft='#E3EFF9',
    pages=[('index.html', 'الرئيسية', 'Home'), ('services.html', 'الخدمات', 'Services'),
           ('visit.html', 'الزيارة', 'Visit'), ('about.html', 'من نحن', 'About'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'maison-form': dict(
    ink='#24211F', card='#FAF8F3', line='#CDC5BA', accent='#24211F', text='#24211F', soft='#E7E2D9',
    pages=[('index.html', 'الرئيسية', 'Home'), ('catalog.html', 'المجموعة', 'Collection'),
           ('details.html', 'القطعة', 'Piece'), ('about.html', 'من نحن', 'About'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'pulse-lab': dict(
    ink='#151719', card='#1B1E1C', line='#303431', accent='#D2FF48', text='#F3F7F1', soft='#202321',
    pages=[('index.html', 'الرئيسية', 'Home'), ('catalog.html', 'الكتالوج', 'Catalog'),
           ('details.html', 'التفاصيل', 'Details'), ('about.html', 'من نحن', 'About'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'roastline': dict(
    ink='#2A1A12', card='#FAEFDB', line='#DCCDB6', accent='#833D29', text='#2A1A12', soft='#F2E4CC',
    pages=[('index.html', 'الرئيسية', 'Home'), ('menu.html', 'المنيو', 'Menu'),
           ('item.html', 'الطبق', 'Dish'), ('about.html', 'من نحن', 'About'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'sizzle': dict(
    ink='#231A17', card='#FFF9ED', line='#E2D2AE', accent='#BD241C', text='#231A17', soft='#FFF1D5',
    pages=[('index.html', 'الرئيسية', 'Home'), ('menu.html', 'المنيو', 'Menu'),
           ('dish.html', 'الطبق', 'Dish'), ('about.html', 'من نحن', 'About'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'vectorflow': dict(
    ink='#0D1020', card='#101528', line='#242B48', accent='#BAA7FF', text='#F1F1FC', soft='#1A2038',
    pages=[('index.html', 'الرئيسية', 'Home'), ('catalog.html', 'الحلول', 'Solutions'),
           ('details.html', 'توجيه المستندات', 'Document routing'), ('about.html', 'الشركة', 'Company'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
}

CSS = '''<style id="mnav-css">
  .pg-bar{position:fixed;inset-inline:0;bottom:0;z-index:60;display:flex;flex-wrap:wrap;justify-content:center;
    gap:4px;padding:9px 12px;background:%(ink)s;border-top:1px solid %(ink)s}
  .pg-bar a{font-family:var(--ui, system-ui);font-weight:600;font-size:12px;color:#FFF;text-decoration:none;
    padding:8px 13px;border:1px solid transparent;border-radius:999px;line-height:1.4}
  .pg-bar a:hover,.pg-bar a[aria-current]{border-color:%(accent)s;color:%(accent)s}
  .mnav{display:none}
  @media (max-width:1100px){
    body{padding-top:58px !important;padding-bottom:132px !important}
    .mnav{display:flex;align-items:center;justify-content:space-between;gap:10px;position:fixed;top:0;
      inset-inline:0;z-index:90;padding:11px 16px;background:%(card)s;border-bottom:1px solid %(line)s;
      font-family:var(--ui, system-ui);box-sizing:border-box}
    .mnav .mbrand{font-family:var(--serif, var(--ui, system-ui));font-weight:600;font-size:15px;
      color:%(text)s;text-decoration:none;letter-spacing:.02em}
    .mnav .mbtn{font-family:var(--ui, system-ui);font-weight:600;font-size:12px;color:%(text)s;background:%(soft)s;
      border:1px solid %(line)s;border-radius:999px;padding:8px 14px;cursor:pointer}
    .mnav .mpanel{display:none;position:fixed;top:57px;inset-inline:0;z-index:89;background:%(card)s;
      border-bottom:1px solid %(line)s;padding:8px 10px 12px;box-shadow:0 14px 28px rgba(0,0,0,.12)}
    .mnav .mpanel[data-open="1"]{display:grid;grid-template-columns:1fr 1fr;gap:6px}
    .mnav .mpanel a{font-family:var(--ui, system-ui);font-weight:600;font-size:13px;color:%(text)s;
      text-decoration:none;padding:11px 12px;border:1px solid %(line)s;border-radius:10px;background:%(card)s;
      text-align:start}
    .mnav .mpanel a[aria-current]{border-color:%(accent)s;color:%(accent)s}
    .pg-bar{padding:7px 8px}
    .pg-bar a{font-size:11px;padding:6px 9px}
    html,body{overflow-x:hidden}
  }
</style>'''

JS = '''<script>(function(){
  var b=document.querySelector('.mnav .mbtn'), p=document.querySelector('.mnav .mpanel');
  if(!b||!p) return;
  b.addEventListener('click', function(){
    var open = p.getAttribute('data-open')==='1';
    p.setAttribute('data-open', open?'0':'1');
    b.setAttribute('aria-expanded', open?'false':'true');
  });
  p.addEventListener('click', function(e){ if(e.target.tagName==='A'){ p.setAttribute('data-open','0'); b.setAttribute('aria-expanded','false'); }});
})();</script>'''


def links(cfg, cur, cls=''):
    out = []
    for f, ar, en in cfg['pages']:
        cur_attr = ' aria-current="page"' if f == cur else ''
        out.append('<a href="%s"%s%s><span data-ar="%s" data-en="%s">%s</span></a>' % (f, cur_attr, cls, ar, en, ar))
    return out


def brand_of(html):
    m = re.search(r'<header[\s\S]{0,5000}?</header>', html)
    scope = m.group(0) if m else html[:9000]
    for pat in (r'class="[^"]*(?:logo|wordmark|brand|mark)[^"]*"[\s\S]{0,700}?data-ar="([^"]+)"',
                r'<header[\s\S]{0,4000}?data-ar="([^"]+)"'):
        mm = re.search(pat, scope)
        if mm:
            return mm.group(1)
    return 'الموقع'


def strip_old(html):
    html = re.sub(r'<style id="mnav-css">[\s\S]*?</style>\s*', '', html)
    html = re.sub(r'<nav class="mnav"[\s\S]*?</nav>\s*', '', html)
    html = re.sub(r'<div class="pg-bar"[\s\S]*?</div>\s*(?:<script>[\s\S]*?</script>)?\s*', '', html)
    html = re.sub(r"<script>\(function\(\)\{\s*var b=document\.querySelector\([\'\"]\.mnav[\s\S]*?</script>\s*", "", html)
    html = re.sub(r'<script>\(function\(\)\{if\(location\.hash[\s\S]*?</script>\s*', '', html)
    return html


def build(slug, cfg):
    d = os.path.join(ROOT, slug)
    files = [f for f in sorted(os.listdir(d)) if f.endswith('.html')]
    brand = None
    for f in files:
        p = os.path.join(d, f)
        html = io.open(p, encoding='utf-8').read()
        if brand is None:
            brand = brand_of(html)
        html = strip_old(html)
        css = CSS % cfg
        nav = ('<nav class="mnav" aria-label="Mobile / الموبايل">'
               '<a class="mbrand" href="%s"><span data-ar="%s" data-en="%s">%s</span></a>'
               '<button class="mbtn" type="button" aria-expanded="false" aria-controls="mpanel"><span data-ar="القائمة" data-en="Menu">القائمة</span></button>'
               '<div class="mpanel" id="mpanel" data-open="0">%s</div></nav>') % (
                   cfg['pages'][0][0], brand, brand, brand, ''.join(links(cfg, f)))
        bar = ('<div class="pg-bar" role="navigation" aria-label="Pages / الصفحات">\n  %s\n</div>\n'
               '<script>(function(){var h=location.hash;if(!h)return;'
               'document.querySelectorAll(\'a[href$=".html"],a[href*=".html#"]\').forEach(function(a){'
               'var u=a.getAttribute(\'href\').split(\'#\')[0];a.setAttribute(\'href\',u+h);});})();</script>') % (
                   '\n  '.join(links(cfg, f))) + (
                   '<script>(function(){if(location.hash.indexOf("en")<0)return;'
                   'document.querySelectorAll(".pg-bar [data-en],.mnav [data-en]").forEach(function(s){'
                   's.textContent=s.getAttribute("data-en");});})();</script>')
        html = html.replace('</head>', css + '</head>', 1) if '</head>' in html else css + html
        extra = '<script src="shop.js"></script>\n' if slug == 'cartpulse' else ''
        if '</body>' in html:
            html = html.replace('</body>', nav + '\n' + bar + '\n' + JS + '\n' + extra + '</body>')
        else:
            html += nav + bar + JS
        io.open(p, 'w', encoding='utf-8').write(html)
    print('%-16s %d pages, brand=%s' % (slug, len(files), brand))


if __name__ == '__main__':
    only = sys.argv[1:] or list(T)
    for slug in only:
        build(slug, T[slug])
