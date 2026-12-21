# -*- coding: utf-8 -*-
"""Generate the 4 site pages + 3 checkout screens for a template, from a config."""
import re, html, io, os, sys

ROOT = '/downloads/bundle/templates'

def T(ar, en):
    return '<span data-ar="%s" data-en="%s">%s</span>' % (
        html.escape(ar, quote=True), html.escape(en, quote=True), ar)

def esc(x):
    return html.escape(x, quote=True)

PAGEBAR = '''<div class="pagebar" role="navigation" aria-label="Pages / الصفحات">
%s
</div>
<script>(function(){var h=location.hash;if(!h)return;document.querySelectorAll('a[href$=".html"],a[href*=".html#"]').forEach(function(a){var u=a.getAttribute('href').split('#')[0];a.setAttribute('href',u+h);});})();</script>
'''

def build_skin(c):
    return '''
<style id="pages">
  html{padding-bottom:58px}
  body{padding-bottom:58px}
  .foot{margin-bottom:58px;height:auto}
  .sheet{max-width:1180px;margin:0 auto;padding:56px 48px 120px}
  .kicker{font-family:var(--pg-ui);font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--pg-accent);font-weight:600}
  .sheet h1{font-family:var(--pg-display);font-weight:400;font-size:clamp(38px,5.6vw,72px);line-height:1.06;margin:14px 0 0;color:var(--pg-ink)}
  .sheet .lead{max-width:64ch;margin:18px 0 0;font-family:var(--pg-ui);font-size:17px;line-height:1.7;color:var(--pg-muted)}
  .cards{display:grid;grid-template-columns:repeat(3,1fr);gap:34px;margin-top:44px}
  .card{display:flex;flex-direction:column;background:var(--pg-card);border:1px solid var(--pg-line);border-radius:var(--pg-radius);overflow:hidden}
  .card .ph{aspect-ratio:4/3;overflow:hidden;background:var(--pg-soft)}
  .card .ph img{width:100%;height:100%;object-fit:cover;display:block}
  .card .body{padding:18px 20px 22px}
  .card .row{display:flex;align-items:baseline;justify-content:space-between;gap:12px}
  .card h2{font-family:var(--pg-display);font-weight:400;font-size:26px;line-height:1.2;margin:0;color:var(--pg-ink)}
  .card .price{font-family:var(--pg-ui);font-weight:600;font-size:15px;color:var(--pg-accent);white-space:nowrap}
  .card p{margin:10px 0 0;font-family:var(--pg-ui);font-size:14px;line-height:1.7;color:var(--pg-muted)}
  .card .go{margin-top:14px;display:inline-block;font-family:var(--pg-ui);font-weight:600;font-size:13px;color:var(--pg-ink);text-decoration:none;border-bottom:1px solid var(--pg-accent);padding-bottom:2px}
  .detail{display:grid;grid-template-columns:1fr 1fr;gap:52px;align-items:start;margin-top:40px}
  .detail .shot{border-radius:var(--pg-radius);overflow:hidden;background:var(--pg-soft);aspect-ratio:1/1}
  .detail .shot img{width:100%;height:100%;object-fit:cover;display:block}
  .detail h2{font-family:var(--pg-display);font-weight:400;font-size:clamp(32px,4vw,54px);line-height:1.1;margin:0;color:var(--pg-ink)}
  .detail .money{font-family:var(--pg-ui);font-weight:600;font-size:20px;color:var(--pg-accent);margin-top:10px}
  .detail p{font-family:var(--pg-ui);font-size:16px;line-height:1.8;color:var(--pg-muted);margin:18px 0 0}
  .chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px;list-style:none;padding:0}
  .chips li{font-family:var(--pg-ui);font-weight:600;font-size:12px;border:1px solid var(--pg-line);border-radius:999px;padding:7px 13px;background:var(--pg-soft);color:var(--pg-ink)}
  .facts{list-style:none;padding:0;margin:32px 0 0;border-top:1px solid var(--pg-line)}
  .facts li{display:grid;grid-template-columns:1fr 1fr;gap:20px;padding:13px 0;border-bottom:1px solid var(--pg-line);font-family:var(--pg-ui);font-size:14px}
  .facts li > span:first-child{text-align:start;font-weight:600;color:var(--pg-ink)}
  .facts li > span:last-child{text-align:end;color:var(--pg-muted)}
  .cta{display:inline-flex;align-items:center;gap:10px;margin-top:26px;background:var(--pg-accent);color:var(--pg-on-accent);font-family:var(--pg-ui);font-weight:600;font-size:14px;padding:14px 24px;text-decoration:none;border-radius:var(--pg-radius-btn)}
  .ghost{display:inline-flex;align-items:center;gap:8px;margin-top:26px;margin-inline-start:14px;background:transparent;color:var(--pg-ink);font-family:var(--pg-ui);font-weight:600;font-size:14px;padding:14px 24px;text-decoration:none;border:1px solid var(--pg-ink);border-radius:var(--pg-radius-btn)}
  .twocol{display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:40px}
  .box{background:var(--pg-card);border:1px solid var(--pg-line);border-radius:var(--pg-radius);padding:26px 28px}
  .box h3{font-family:var(--pg-display);font-weight:400;font-size:24px;margin:0 0 12px;color:var(--pg-ink)}
  .box p{margin:0;font-family:var(--pg-ui);font-size:15px;line-height:1.8;color:var(--pg-muted)}
  /* checkout */
  .flow{max-width:1320px;margin:0 auto;padding:34px 56px 120px}
  .steps{display:flex;align-items:center;gap:8px;font-family:var(--pg-ui);font-weight:600;font-size:12px}
  .steps a,.steps span{display:inline-flex;align-items:center;gap:8px;padding:8px 14px;border:1px solid var(--pg-line);border-radius:var(--pg-radius-btn);color:var(--pg-muted);text-decoration:none;background:var(--pg-card)}
  .steps .on{border-color:var(--pg-accent);color:var(--pg-accent);background:transparent}
  .step-k{font-family:var(--pg-ui);font-weight:600;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--pg-accent);margin:34px 0 0}
  .flow h1{font-family:var(--pg-display);font-weight:400;font-size:clamp(34px,4.4vw,56px);line-height:1.08;margin:12px 0 0;color:var(--pg-ink)}
  .flow .sub{margin:10px 0 0;font-family:var(--pg-ui);font-size:16px;line-height:1.7;color:var(--pg-muted)}
  .back{display:inline-block;margin-top:18px;font-family:var(--pg-ui);font-weight:600;font-size:14px;color:var(--pg-ink);text-decoration:none;border-bottom:1px solid var(--pg-accent);padding-bottom:2px}
  .cols{display:grid;grid-template-columns:1.55fr 1fr;gap:28px;align-items:start;margin-top:32px}
  .panel{background:var(--pg-card);border:1px solid var(--pg-line);border-radius:var(--pg-radius);padding:8px 24px}
  .line{display:grid;grid-template-columns:96px 1fr auto;gap:18px;align-items:center;padding:18px 0;border-bottom:1px solid var(--pg-line)}
  .line:last-child{border-bottom:0}
  .line .ph{width:96px;height:72px;border-radius:calc(var(--pg-radius) - 2px);overflow:hidden;background:var(--pg-soft)}
  .line .ph img{width:100%;height:100%;object-fit:cover;display:block}
  .line h3{font-family:var(--pg-display);font-weight:400;font-size:21px;line-height:1.2;margin:0;color:var(--pg-ink)}
  .line p{margin:4px 0 0;font-family:var(--pg-ui);font-size:13px;line-height:1.6;color:var(--pg-muted)}
  .qty{display:inline-flex;align-items:center;gap:10px;margin-top:10px;font-family:var(--pg-ui);font-weight:600;font-size:14px}
  .qty button{width:30px;height:30px;border:1px solid var(--pg-line);border-radius:var(--pg-radius-btn);background:var(--pg-soft);color:var(--pg-ink);font-size:16px;cursor:pointer}
  .line .amt{font-family:var(--pg-ui);font-weight:600;font-size:16px;color:var(--pg-ink)}
  .sum h2{font-family:var(--pg-display);font-weight:400;font-size:26px;margin:0 0 6px;color:var(--pg-ink)}
  .sum .row{display:flex;justify-content:space-between;gap:12px;padding:10px 0;font-family:var(--pg-ui);font-size:14px;color:var(--pg-muted);border-bottom:1px solid var(--pg-line)}
  .sum .row.total{font-weight:600;font-size:16px;color:var(--pg-ink);border-bottom:0;padding-top:14px}
  .pay-btn{display:block;text-align:center;margin-top:16px;background:var(--pg-accent);color:var(--pg-on-accent);font-family:var(--pg-ui);font-weight:600;font-size:15px;padding:15px 22px;text-decoration:none;border:0;border-radius:var(--pg-radius-btn);width:100%}
  .demo{margin-top:26px;font-family:var(--pg-ui);font-size:12px;line-height:1.7;color:var(--pg-muted);border-top:1px solid var(--pg-line);padding-top:14px}
  .tabs{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
  .tabs button{font-family:var(--pg-ui);font-weight:600;font-size:13px;padding:10px 16px;border:1px solid var(--pg-line);border-radius:var(--pg-radius-btn);background:var(--pg-card);color:var(--pg-muted);cursor:pointer}
  .tabs button[aria-selected="true"]{border-color:var(--pg-accent);color:var(--pg-accent)}
  .howto{margin:16px 0 0;padding-inline-start:20px;font-family:var(--pg-ui);font-size:14px;line-height:1.9;color:var(--pg-muted)}
  .wallet{display:flex;align-items:center;justify-content:space-between;gap:14px;margin-top:16px;border:1px dashed var(--pg-line);border-radius:var(--pg-radius);padding:14px 16px;font-family:var(--pg-ui);font-weight:600;font-size:17px;color:var(--pg-ink)}
  .wallet button{font-family:var(--pg-ui);font-weight:600;font-size:12px;padding:8px 12px;border:1px solid var(--pg-line);border-radius:var(--pg-radius-btn);background:var(--pg-soft);color:var(--pg-ink);cursor:pointer}
  .attach{margin-top:14px;display:inline-block;font-family:var(--pg-ui);font-weight:600;font-size:13px;padding:11px 16px;border:1px solid var(--pg-line);border-radius:var(--pg-radius-btn);background:var(--pg-card);color:var(--pg-ink)}
  .note{margin-top:14px;font-family:var(--pg-ui);font-size:12px;line-height:1.7;color:var(--pg-muted)}
  .ltr{direction:ltr;unicode-bidi:isolate}
  .status{display:inline-flex;align-items:center;gap:8px;margin-top:14px;font-family:var(--pg-ui);font-weight:600;font-size:13px;color:var(--pg-ink);border:1px solid var(--pg-line);border-radius:999px;padding:8px 14px;background:var(--pg-soft)}
  .status i{width:9px;height:9px;border-radius:50%;background:var(--pg-accent);display:inline-block}
  .pagebar{position:fixed;inset-inline:0;bottom:0;z-index:60;display:flex;justify-content:center;gap:4px;padding:9px 12px;background:var(--pg-bar);border-top:1px solid var(--pg-barline)}
  .pagebar a{font-family:var(--pg-ui);font-weight:600;font-size:12px;color:var(--pg-bartext);text-decoration:none;padding:8px 13px;border:1px solid transparent;border-radius:999px}
  .pagebar a:hover,.pagebar a[aria-current]{border-color:var(--pg-accent);color:var(--pg-accent)}
  @media (max-width:820px){
    .sheet{padding:32px 18px 110px}
    .cards{grid-template-columns:1fr;gap:20px}
    .detail{grid-template-columns:1fr;gap:24px}
    .twocol{grid-template-columns:1fr;gap:18px}
    .flow{padding:24px 18px 110px}
    .cols{grid-template-columns:1fr}
  }
</style>
'''

def steps_html(active, c):
    items = [('cart.html', 1, c['step_ar'][0], c['step_en'][0]),
             ('payment.html', 2, c['step_ar'][1], c['step_en'][1]),
             ('receipt.html', 3, c['step_ar'][2], c['step_en'][2])]
    out = ['<div class="steps">']
    for href, n, ar, en in items:
        cls = ' class="on" aria-current="step"' if n == active else ''
        out.append('<a href="%s"%s><span class="ltr">0%d</span> %s</a>' % (href, cls, n, T(ar, en)))
    out.append('</div>')
    return ''.join(out)

def page(c, name, title_ar, title_en, body, header, footer_script, head, vars_css):
    h = head
    h = re.sub(r'<title>[^<]*</title>', '<title>%s</title>' % html.escape(title_en), h, count=1)
    h = re.sub(r'data-title-ar="[^"]*"', 'data-title-ar="%s"' % esc(title_ar), h, count=1)
    h = re.sub(r'data-title-en="[^"]*"', 'data-title-en="%s"' % esc(title_en), h, count=1)
    extra = ''
    if c.get('extra_css'):
        extra = '<style id="pgfix">%s</style>' % c['extra_css']
    h = re.sub(r'<style id="pgfix">.*?</style>', '', h, flags=re.S)
    if '<style id="pages">' not in h:
        h = h.replace('</head>', vars_css + build_skin(c) + '</head>')
    if extra and 'id="pgfix"' not in h:
        h = h.replace('</head>', extra + '</head>')
    out = h + '<body>\n' + header + '\n<main>\n' + body + '\n</main>\n' + PAGEBAR % c['pagebar'] + '\n' + footer_script
    io.open(os.path.join(ROOT, c['slug'], name), 'w', encoding='utf-8').write(out)

def run(c):
    src = os.path.join(ROOT, c['slug'], 'index.html')
    s = io.open(src, encoding='utf-8').read()
    head = s[:s.find('</head>') + 7]
    header = s[s.find('<header'):s.find('</header>') + 9]
    footer_script = s[s.find('<footer'):]
    for old, new in c['navmap']:
        header = header.replace(old, new)
    vars_css = '<style id="pgvars">:root{%s}</style>' % c['vars']

    page(c, c['shop'], c['shop_title'][0], c['shop_title'][1], c['shop_body'], header, footer_script, head, vars_css)
    page(c, c['detail'], c['detail_title'][0], c['detail_title'][1], c['detail_body'], header, footer_script, head, vars_css)
    page(c, c['about'], c['about_title'][0], c['about_title'][1], c['about_body'], header, footer_script, head, vars_css)
    for nm, tt, body, act in (('cart.html', c['cart_title'], c['cart_body'], 1),
                              ('payment.html', c['pay_title'], c['pay_body'], 2),
                              ('receipt.html', c['receipt_title'], c['receipt_body'], 3)):
        hd = header
        if c.get('checkout_nav'):
            hd = re.sub(c['checkout_nav'][0], c['checkout_nav'][1] % steps_html(act, c), header, count=1, flags=re.S)
        page(c, nm, tt[0], tt[1], body, hd, footer_script, head, vars_css)

    # home: add css + pagebar
    home = io.open(src, encoding='utf-8').read()
    if '<style id="pages">' not in home:
        home = home.replace('</head>', vars_css + build_skin(c) + '</head>')
    home = re.sub(r'<style id="pgfix">.*?</style>', '', home, flags=re.S)
    if c.get('extra_css') and 'id="pgfix"' not in home:
        home = home.replace('</head>', '<style id="pgfix">%s</style>' % c['extra_css'] + '</head>')
    if 'class="pagebar"' not in home:
        home = home.replace('</body>', PAGEBAR % c['pagebar'] + '</body>')
    io.open(src, 'w', encoding='utf-8').write(home)
    print('built pages for', c['slug'])
