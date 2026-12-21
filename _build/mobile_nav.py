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
    ink='#25251F', card='#FBFAF6', line='#DFDAD0', accent='#806537', onaccent='#FBFAF6', text='#25251F', soft='#EDE9DF',
    pages=[('index.html', 'الرئيسية', 'Home'), ('residences.html', 'العقارات', 'Residences'),
           ('residence.html', 'الوحدة', 'Residence'), ('about.html', 'من نحن', 'About'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'canvas-ed': dict(
    ink='#231F3D', card='#FFFDF7', line='#E4DEDB', accent='#403490', onaccent='#FFFDF7', text='#231F3D', soft='#E7DEF8',
    pages=[('index.html', 'الرئيسية', 'Home'), ('catalog.html', 'الدورات', 'Courses'),
           ('details.html', 'الدورة', 'Course'), ('about.html', 'طريقتنا', 'Our approach'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'cartpulse': dict(
    tablet='''    .hero{grid-template-columns:1fr !important;gap:26px !important;padding:34px 32px 54px !important}
    .hero-copy h1{font-size:60px !important}
    .hero-art{width:100% !important;margin-top:0 !important}
    .hero-art .arch{height:420px !important}
    .stand,.strip,.ticker{padding-inline:32px !important}
    .cards,.cp-grid3,.cp-grid4,.cp-zones{grid-template-columns:repeat(2,1fr) !important;gap:24px !important}
    .cp-home,.cp-cart-grid,.cp-pay-grid,.cp-detail{grid-template-columns:1fr 1fr !important;gap:24px !important}
    .cp-hero,.cp-wrap{padding-inline:32px !important}
''',
    ink='#173D30', card='#FFFDF7', line='#DCD8C6', accent='#173D30', onaccent='#FFFCF5', text='#173D30', soft='#DFE9D7',
    pages=[('home.html', 'الرئيسية', 'Home'), ('aisles.html', 'الأقسام', 'Aisles'),
           ('product.html', 'المنتج', 'Product'), ('about.html', 'من نحن', 'About'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'greenroot': dict(
    ink='#173D30', card='#FFFDF7', line='#DCD8C6', accent='#173D30', onaccent='#FFFCF5', text='#173D30', soft='#DFE9D7',
    pages=[('index.html', 'الرئيسية', 'Home'), ('shop.html', 'المتجر', 'Shop'),
           ('box.html', 'الصندوق', 'Box'), ('about.html', 'من نحن', 'About'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'lumina-care': dict(
    ink='#15333F', card='#FFFFFF', line='#DCE7EE', accent='#125A55', onaccent='#FFFFFF', text='#15333F', soft='#E3EFF9',
    pages=[('index.html', 'الرئيسية', 'Home'), ('services.html', 'الخدمات', 'Services'),
           ('visit.html', 'الزيارة', 'Visit'), ('about.html', 'من نحن', 'About'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'maison-form': dict(
    ink='#24211F', card='#FAF8F3', line='#CDC5BA', accent='#24211F', onaccent='#FAF8F3', text='#24211F', soft='#E7E2D9',
    pages=[('index.html', 'الرئيسية', 'Home'), ('catalog.html', 'المجموعة', 'Collection'),
           ('details.html', 'القطعة', 'Piece'), ('about.html', 'من نحن', 'About'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'pulse-lab': dict(
    ink='#151719', card='#1B1E1C', line='#303431', accent='#D2FF48', onaccent='#151719', text='#F3F7F1', soft='#202321',
    pages=[('index.html', 'الرئيسية', 'Home'), ('catalog.html', 'الكتالوج', 'Catalog'),
           ('details.html', 'التفاصيل', 'Details'), ('about.html', 'من نحن', 'About'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'roastline': dict(
    ink='#2A1A12', card='#FAEFDB', line='#DCCDB6', accent='#833D29', onaccent='#FFF5E5', text='#2A1A12', soft='#F2E4CC',
    pages=[('index.html', 'الرئيسية', 'Home'), ('menu.html', 'المنيو', 'Menu'),
           ('item.html', 'الطبق', 'Dish'), ('about.html', 'من نحن', 'About'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'sizzle': dict(
    ink='#231A17', card='#FFF9ED', line='#E2D2AE', accent='#BD241C', onaccent='#FFF9ED', text='#231A17', soft='#FFF1D5',
    pages=[('index.html', 'الرئيسية', 'Home'), ('menu.html', 'المنيو', 'Menu'),
           ('dish.html', 'الطبق', 'Dish'), ('about.html', 'من نحن', 'About'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
 'vectorflow': dict(
    ink='#0D1020', card='#101528', line='#242B48', accent='#BAA7FF', onaccent='#1B1039', text='#F1F1FC', soft='#1A2038',
    pages=[('index.html', 'الرئيسية', 'Home'), ('catalog.html', 'الحلول', 'Solutions'),
           ('details.html', 'توجيه المستندات', 'Document routing'), ('about.html', 'الشركة', 'Company'),
           ('cart.html', 'السلة', 'Cart'), ('payment.html', 'الدفع', 'Payment'),
           ('receipt.html', 'الإيصال', 'Receipt')]),
}

CSS = '''<style id="mnav-css">
  .mnav{display:none}
  @media (max-width:759px){
    html,body{overflow-x:hidden}
    body{padding-top:60px !important;padding-bottom:28px !important}
    body > header, body > .page > header{display:none !important}
    .mnav{display:flex;align-items:center;justify-content:space-between;gap:10px;position:fixed;top:0;
      inset-inline:0;z-index:90;padding:9px 14px;background:%(card)s;border-bottom:1px solid %(line)s;
      font-family:var(--ui, system-ui);box-sizing:border-box}
    .mnav .mbrand{font-family:var(--serif, var(--ui, system-ui));font-weight:600;font-size:15px;
      color:%(text)s;text-decoration:none;letter-spacing:.02em;line-height:1.2;max-width:38%%;
      overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
    .mnav .mact{display:flex;align-items:center;gap:7px}
    .mnav .mlang{display:flex;align-items:center;border:1px solid %(line)s;border-radius:999px;overflow:hidden}
    .mnav .mlang button{font-family:var(--ui, system-ui);font-weight:600;font-size:11px;line-height:1;
      padding:8px 8px;border:0;background:transparent;color:%(text)s;cursor:pointer}
    .mnav .mlang button[aria-pressed="true"]{background:%(soft)s;color:%(accent)s}
    .mnav .mcart{position:relative;display:inline-flex;align-items:center;justify-content:center;width:34px;height:34px;
      border:1px solid %(line)s;border-radius:999px;background:%(card)s;color:%(text)s;text-decoration:none}
    .mnav .mcart svg{width:17px;height:17px;display:block}
    .mnav .mcount{position:absolute;top:-5px;inset-inline-end:-5px;min-width:17px;height:17px;padding:0 4px;
      border-radius:999px;background:%(accent)s;color:%(onaccent)s;font-family:var(--ui, system-ui);
      font-weight:600;font-size:10px;line-height:17px;text-align:center}
    .mnav .mbtn{display:inline-flex;align-items:center;gap:6px;font-family:var(--ui, system-ui);font-weight:600;
      font-size:12px;color:%(text)s;background:%(soft)s;border:1px solid %(line)s;border-radius:999px;
      padding:8px 12px;cursor:pointer}
    .mnav .mbtn svg{width:12px;height:12px;display:block}
    .mnav .mpanel{display:none;position:fixed;top:52px;inset-inline:0;bottom:0;z-index:89;background:%(card)s;
      border-top:1px solid %(line)s;padding:6px 14px 28px;overflow:auto;box-sizing:border-box}
    .mnav .mpanel[data-open="1"]{display:block}
    .mnav .mpanel a{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:15px 4px;
      border-bottom:1px solid %(line)s;font-family:var(--ui, system-ui);font-weight:600;font-size:14px;
      color:%(text)s;text-decoration:none}
    .mnav .mpanel a:last-child{border-bottom:0}
    .mnav .mpanel a[aria-current]{color:%(accent)s}
    .mnav .mpanel a[aria-current]::after{content:"";width:7px;height:7px;border-radius:50%%;background:%(accent)s;display:inline-block;flex:0 0 auto}
  }
  @media (min-width:760px) and (max-width:1100px){
    body > header .nav-in, body > .page > header .nav-in{padding-inline:24px !important;gap:14px !important}
    body > header .logo, body > .page > header .logo, body > header .wordmark, body > .page > header .wordmark{
      font-size:26px !important;line-height:1.1 !important;white-space:nowrap}
    body > header .links, body > .page > header .links, body > .page > header .nav{
      gap:14px !important;font-size:13px !important;flex-wrap:nowrap}
    body > header .pill, body > .page > header .pill{height:36px !important;padding-inline:12px !important;font-size:12px !important}
    body > header .lang button, body > .page > header .lang button{font-size:11px !important;padding-inline:6px !important}
%(tablet)s  }
</style>'''

BAG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" '
       'stroke-linejoin="round" aria-hidden="true"><path d="M6 8h12l-1 12H7L6 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>')
BARS = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
        'aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>')

JS = '''<script id="mnav-js">(function(){
  var n=document.querySelector(".mnav"), b=n&&n.querySelector(".mbtn"), p=n&&n.querySelector(".mpanel");
  if(!n) return;
  function set(open){ if(!b||!p) return; p.setAttribute("data-open", open?"1":"0"); b.setAttribute("aria-expanded", open?"true":"false"); }
  if(b&&p){
    b.addEventListener("click", function(){ set(p.getAttribute("data-open")!=="1"); });
    p.addEventListener("click", function(e){
      var a=e.target.closest&&e.target.closest("a"); if(!a) return;
      if(a.getAttribute("aria-current")==="page"){ e.preventDefault(); }
      set(false);
    });
    document.addEventListener("keydown", function(e){ if(e.key==="Escape") set(false); });
  }
  function apply(lang){
    var root=document.documentElement;
    root.lang=lang; root.dir=(lang==="ar")?"rtl":"ltr";
    [].slice.call(document.querySelectorAll("[data-ar]")).forEach(function(el){
      var v=el.getAttribute("data-"+lang); if(v!==null) el.textContent=v;
    });
    [].slice.call(document.querySelectorAll(".lang button")).forEach(function(x){
      x.setAttribute("aria-pressed", String(x.getAttribute("data-lang")===lang));
    });
    if(root.getAttribute("data-title-"+lang)) document.title=root.getAttribute("data-title-"+lang);
    try{ history.replaceState(null,"",location.pathname+location.search+((lang==="en")?"#en":"")); }catch(err){}
  }
  [].slice.call(n.querySelectorAll(".mlang button")).forEach(function(x){
    x.addEventListener("click", function(){ apply(x.getAttribute("data-lang")); });
  });
  apply(location.hash.indexOf("en")>=0 ? "en" : "ar");
})();</script>
<script id="mnav-hash">(function(){var h=location.hash;if(!h)return;document.querySelectorAll(\'a[href*=".html"]\').forEach(function(a){var u=a.getAttribute("href").split("#")[0];a.setAttribute("href",u+h);});})();</script>'''


def links(cfg, cur):
    out = []
    for f, ar, en in cfg['pages']:
        cur_attr = ' aria-current="page"' if f == cur else ''
        out.append('<a href="%s"%s><span data-ar="%s" data-en="%s">%s</span></a>' % (f, cur_attr, ar, en, ar))
    return out


def brand_of(html):
    m = re.search(r'<header[\s\S]{0,5000}?</header>', html)
    scope = m.group(0) if m else html[:9000]
    for pat in (r'class="[^"]*(?:logo|wordmark|brand|mark)[^"]*"[\s\S]{0,700}?data-ar="([^"]+)"',
                r'<header[\s\S]{0,4000}?data-ar="([^"]+)"'):
        mm = re.search(pat, scope)
        if mm:
            ar = mm.group(1)
            pair = re.search(r'data-ar="%s"[^>]*?data-en="([^"]*)"' % re.escape(ar), scope)
            if not pair:
                pair = re.search(r'data-en="([^"]*)"[^>]*?data-ar="%s"' % re.escape(ar), scope)
            return ar, (pair.group(1) if pair else ar)
    return 'الموقع', 'Site'


def strip_old(html):
    html = re.sub(r'<style id="mnav-css">[\s\S]*?</style>\s*', '', html)
    html = re.sub(r'<nav class="mnav"[\s\S]*?</nav>\s*', '', html)
    html = re.sub(r'<div class="pg-bar"[\s\S]*?</div>\s*(?:<script>[\s\S]*?</script>)?\s*', '', html)
    for i in ('mnav-js', 'mnav-hash', 'mnav-en'):
        html = re.sub(r'<script id="%s">[\s\S]*?</script>\s*' % i, '', html)
    html = re.sub(r"<script>\(function\(\)\{\s*var b=document\.querySelector\([\'\"]\.mnav[\s\S]*?</script>\s*", "", html)
    html = re.sub(r'<script>\(function\(\)\{if\(location\.hash[\s\S]*?</script>\s*', '', html)
    return html


def build(slug, cfg):
    d = os.path.join(ROOT, slug)
    files = [f for f in sorted(os.listdir(d)) if f.endswith('.html')]
    brand = None
    has_shop = os.path.exists(os.path.join(d, 'shop.js'))
    for f in files:
        p = os.path.join(d, f)
        html = io.open(p, encoding='utf-8').read()
        if brand is None:
            brand = brand_of(html)
        html = strip_old(html)
        css = CSS % dict(cfg, tablet=cfg.get('tablet', ''))
        nav = ('<nav class="mnav" aria-label="Mobile / الموبايل">'
               '<a class="mbrand" href="%s"><span data-ar="%s" data-en="%s">%s</span></a>'
               '<div class="mact">'
               '<div class="lang mlang" role="group" aria-label="Language / اللغة">'
               '<button type="button" data-lang="ar" aria-pressed="true">عربي</button>'
               '<button type="button" data-lang="en" aria-pressed="false">EN</button></div>'
               '<a class="mcart" href="cart.html" aria-label="السلة / Cart">%s<span class="mcount" hidden></span></a>'
               '<button class="mbtn" type="button" aria-expanded="false" aria-controls="mpanel">%s'
               '<span data-ar="القائمة" data-en="Menu">القائمة</span></button>'
               '</div>'
               '<div class="mpanel" id="mpanel" data-open="0">%s</div>'
               '</nav>') % (cfg['pages'][0][0], brand[0], brand[1], brand[0], BAG, BARS, ''.join(links(cfg, f)))
        html = html.replace('</head>', css + '</head>', 1) if '</head>' in html else css + html
        extra = '<script src="shop.js"></script>\n' if has_shop else ''
        if '</body>' in html:
            html = html.replace('</body>', nav + '\n' + JS + '\n' + extra + '</body>')
        else:
            html += nav + JS
        io.open(p, 'w', encoding='utf-8').write(html)
    print('%-16s %d pages, brand=%s' % (slug, len(files), brand))


if __name__ == '__main__':
    only = sys.argv[1:] or list(T)
    for slug in only:
        build(slug, T[slug])
