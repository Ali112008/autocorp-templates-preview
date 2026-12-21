# -*- coding: utf-8 -*-
"""Build templates/cartpulse/index.html — the CARTPULSE reference board (GREENROOT style)."""
import io, os, re, shutil

T_ROOT = '/downloads/bundle/templates'
SRC = os.path.join(T_ROOT, 'greenroot', 'index.html')
DST = os.path.join(T_ROOT, 'cartpulse')

os.makedirs(DST, exist_ok=True)
if not os.path.isdir(os.path.join(DST, 'img')):
    shutil.copytree(os.path.join(T_ROOT, 'greenroot', 'img'), os.path.join(DST, 'img'))

g = io.open(SRC, encoding='utf-8').read()
head = g[:g.find('</head>') + 7]

BOARD_CSS = '''
<style id="board">
  html[dir="rtl"] body{font-family:var(--ar-font, var(--ui))}
  .board{--ink:#173D30;--line:#DCD8C6;--card:#FFFDF7;--paper:#FAF6EB;--muted-2:#567260;--soft:#DFE9D7;--accent-2:#173D30;
    max-width:1320px;margin:0 auto;padding:44px 40px 90px}
  .bhead{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:18px;
    border-bottom:2px solid var(--ink);padding-bottom:18px}
  .bhead h1{font-family:var(--serif);font-weight:400;font-size:clamp(40px,5vw,64px);line-height:1;margin:0;color:var(--ink)}
  .bhead .sub{font-family:var(--ui);font-size:14px;line-height:1.7;color:var(--muted-2);margin:8px 0 0;max-width:60ch}
  .bhead .stamp{font-family:var(--ui);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--ink);
    border:1px solid var(--ink);border-radius:999px;padding:8px 14px}
  .grp{margin-top:44px}
  .grp-h{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap}
  .grp-h .num{font-family:var(--ui);font-weight:600;font-size:12px;letter-spacing:.16em;color:var(--accent-2,#173D30);opacity:.7}
  .grp-h h2{font-family:var(--serif);font-weight:400;font-size:28px;margin:0;color:var(--ink)}
  .grp-h .note{font-family:var(--ui);font-size:12px;color:var(--muted-2)}
  .frames{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:18px}
  .frame{border:1px solid var(--line);border-radius:14px;background:var(--card);overflow:hidden}
  .frame .cap{display:flex;justify-content:space-between;gap:12px;padding:10px 14px;border-bottom:1px solid var(--line);
    font-family:var(--ui);font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted-2)}
  .frame .vp{background:#FAF6EB}
  .frame img{display:block;width:100%;height:auto}
  .states{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:18px}
  .st{border:1px solid var(--line);border-radius:14px;background:var(--card);padding:16px 18px}
  .st .m{font-family:var(--ui);font-weight:600;font-size:13px;color:var(--ink);margin:0}
  .st .s{font-family:var(--ui);font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted-2);margin:6px 0 12px}
  .st .ui{border:1px solid var(--line);border-radius:10px;background:var(--soft);padding:12px 14px;font-family:var(--ui);font-size:12px;line-height:1.6;color:var(--ink)}
  .st .btn{display:inline-flex;align-items:center;gap:8px;margin-top:10px;background:var(--ink);color:var(--paper);
    font-family:var(--ui);font-weight:600;font-size:12px;border-radius:999px;padding:9px 14px}
  .st .btn.ghost{background:transparent;color:var(--ink);border:1px solid var(--ink)}
  .st .chip{display:inline-flex;align-items:center;gap:6px;margin-top:10px;font-family:var(--ui);font-size:11px;
    border:1px dashed var(--ink);border-radius:999px;padding:6px 11px;color:var(--ink)}
  .st .err{color:#9B2C2C}
  .st .btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
  .st .btns .btn{margin-top:0}
  .st .ref{font-family:var(--ui);font-size:11px;line-height:1.9;color:var(--muted-2);margin:10px 0 0}
  .st .ltr{direction:ltr;unicode-bidi:isolate;font-weight:600}
  .st .ui .chip{margin-top:0}
  .phones{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:18px}
  .phone{border:1px solid var(--line);border-radius:22px;background:var(--card);padding:12px}
  .phone .vp{border-radius:14px;background:#FAF6EB;overflow:hidden}
  .phone img{display:block;width:100%;height:auto}
  .phone .cap{font-family:var(--ui);font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted-2);padding:10px 4px 2px}
  .spec{margin-top:18px;border:1px solid var(--line);border-radius:14px;background:var(--card);padding:20px 24px}
  .spec ul{margin:0;padding-inline-start:18px;font-family:var(--ui);font-size:13px;line-height:1.9;color:var(--muted-2)}
  .spec li b{color:var(--ink);font-weight:600}
  @media (max-width:900px){
    .frames,.states,.phones{grid-template-columns:1fr}
    .frame .vp{max-height:none}
  }
</style>
'''

ANNOUNCE = '''<div class="announce"><span data-ar="بورد مرجعي · {n} شاشة · عربي وإنجليزي" data-en="Reference board · {n} screens · EN + AR">بورد مرجعي · {n} شاشة · عربي وإنجليزي</span></div>'''

HEADER = '''<header class="nav"><div class="nav-in">
    <div class="logo"><span data-ar="سلة نبض" data-en="CARTPULSE">سلة نبض</span></div>
    <nav class="links">
      <a href="index.html" aria-current="page"><span data-ar="الرئيسية" data-en="Home">الرئيسية</span></a>
      <a href="aisles.html"><span data-ar="الأقسام" data-en="Aisles">الأقسام</span></a>
      <a href="about.html"><span data-ar="مناطق التوصيل" data-en="Delivery zones">مناطق التوصيل</span></a>
    </nav>
    <div class="nav-actions">
      <a class="pill" href="index.html#app"><span data-ar="استخدم التطبيق" data-en="Use App">استخدم التطبيق</span></a>
      <a class="pill" href="cart.html"><span data-ar="السلة" data-en="Cart">السلة</span></a>
      <div class="lang" role="group" aria-label="Language / اللغة">
        <button type="button" data-lang="ar" aria-pressed="true">عربي</button>
        <button type="button" data-lang="en" aria-pressed="false">EN</button>
      </div>
    </div>
  </div></header>'''

LANG_SCRIPT = '''<script>
(function(){
  var nodes = [].slice.call(document.querySelectorAll('[data-ar]'));
  var buttons = [].slice.call(document.querySelectorAll('.lang button'));
  var root = document.documentElement;
  function set(lang){
    root.lang = lang; root.dir = lang === 'ar' ? 'rtl' : 'ltr';
    nodes.forEach(function(el){ var v = el.getAttribute('data-' + lang); if (v !== null) el.textContent = v; });
    buttons.forEach(function(b){ b.setAttribute('aria-pressed', String(b.getAttribute('data-lang') === lang)); });
    if (root.getAttribute('data-title-' + lang)) document.title = root.getAttribute('data-title-' + lang);
  }
  buttons.forEach(function(b){ b.addEventListener('click', function(){ set(b.getAttribute('data-lang')); }); });
  set((location.hash || '').replace('#','') === 'en' ? 'en' : 'ar');
})();
</script>'''

FOOT = '''<footer class="foot">
    <div class="mark"><span data-ar="سلة نبض / القاهرة" data-en="CARTPULSE / CAIRO">سلة نبض / القاهرة</span></div>
    <div class="mid"><span data-ar="بقالة طازجة، تعبئة بعناية" data-en="Fresh groceries. Thoughtfully packed.">بقالة طازجة، تعبئة بعناية</span></div>
    <div class="right"><span data-ar="يوميًا، 8 ص – 11 م" data-en="Daily, 8 am–11 pm">يوميًا، 8 ص – 11 م</span></div>
  </footer>'''


def frame(cap_en, cap_ar, img):
    return '''      <figure class="frame">
        <div class="cap"><span>%s</span><span>%s</span></div>
        <div class="vp"><img src="board/%s" alt="%s"></div>
      </figure>''' % (cap_en, cap_ar, img, cap_en)


def grp(num, title_ar, title_en, note_ar, note_en, inner):
    return '''  <section class="grp">
    <div class="grp-h"><span class="num">%s</span><h2><span data-ar="%s" data-en="%s">%s</span></h2>
      <span class="note"><span data-ar="%s" data-en="%s">%s</span></span></div>
%s
  </section>''' % (num, title_ar, title_en, title_ar, note_ar, note_en, note_ar, inner)


def st(method_ar, method_en, state_ar, state_en, ui, extra=''):
    return '''      <div class="st">
        <p class="m"><span data-ar="%s" data-en="%s">%s</span></p>
        <p class="s"><span data-ar="%s" data-en="%s">%s</span></p>
        <div class="ui">%s</div>
        %s
      </div>''' % (method_ar, method_en, method_ar, state_ar, state_en, state_ar, ui, extra)


BODY = []
BODY.append(ANNOUNCE.format(n='14'))
BODY.append(HEADER)
BODY.append('<div class="board">')
BODY.append('''  <div class="bhead">
    <div>
      <h1><span data-ar="سلة نبض" data-en="CARTPULSE">سلة نبض</span></h1>
      <p class="sub"><span data-ar="بورد السلة والدفع المرجعي. ست شاشات، كل واحدة بالعربي والإنجليزي، على ستايل جرينروت، مع شبكة حالات طرق الدفع." data-en="The cart and checkout reference board. Six screens, each in Arabic and English, on the Greenroot style, plus the payment-method state grid.">بورد السلة والدفع المرجعي. ست شاشات، كل واحدة بالعربي والإنجليزي، على ستايل جرينروت، مع شبكة حالات طرق الدفع.</span></p>
    </div>
    <div class="stamp"><span data-ar="مرجع داخلي · لا تُحوَّل مبالغ" data-en="Internal reference · no money moves">مرجع داخلي · لا تُحوَّل مبالغ</span></div>
  </div>''')

BODY.append(grp('01', 'الرئيسية', 'Home', 'شاشتان · EN + AR', 'Two frames · EN + AR',
                '    <div class="frames">\n' + frame('HOME · EN', 'الرئيسية · AR', 'home-en.jpg') + '\n'
                + frame('HOME · AR', 'الرئيسية · AR', 'home-ar.jpg') + '\n    </div>'))

BODY.append(grp('02', 'الأقسام والمنتجات', 'Aisles &amp; catalog', 'شاشتان · EN + AR', 'Two frames · EN + AR',
                '    <div class="frames">\n' + frame('AISLES &amp; CATALOG · EN', 'الأقسام والمنتجات · AR', 'aisles-en.jpg') + '\n'
                + frame('AISLES &amp; CATALOG · AR', 'الأقسام والمنتجات · AR', 'aisles-ar.jpg') + '\n    </div>'))

BODY.append(grp('03', 'تفاصيل المنتج والسلة', 'Product details & cart', 'شاشتان · EN + AR', 'Two frames · EN + AR',
                '    <div class="frames">\n' + frame('PRODUCT DETAILS &amp; CART · EN', 'تفاصيل المنتج والسلة · AR', 'product-en.jpg') + '\n'
                + frame('PRODUCT DETAILS &amp; CART · AR', 'تفاصيل المنتج والسلة · AR', 'product-ar.jpg') + '\n    </div>'))

BODY.append(grp('04', 'من نحن ومناطق التوصيل', 'About & delivery zones', 'شاشتان · EN + AR', 'Two frames · EN + AR',
                '    <div class="frames">\n' + frame('ABOUT &amp; DELIVERY ZONES · EN', 'من نحن ومناطق التوصيل · AR', 'about-en.jpg') + '\n'
                + frame('ABOUT &amp; DELIVERY ZONES · AR', 'من نحن ومناطق التوصيل · AR', 'about-ar.jpg') + '\n    </div>'))

BODY.append(grp('05', 'الدفع وإتمام الطلب', 'Payment & checkout', 'شاشتان · EN + AR', 'Two frames · EN + AR',
                '    <div class="frames">\n' + frame('PAYMENT &amp; CHECKOUT · EN', 'الدفع وإتمام الطلب · AR', 'payment-en.jpg') + '\n'
                + frame('PAYMENT &amp; CHECKOUT · AR', 'الدفع وإتمام الطلب · AR', 'payment-ar.jpg') + '\n    </div>'))

BODY.append(grp('06', 'نجاح الطلب والإيصال', 'Order success & receipt', 'شاشتان · EN + AR', 'Two frames · EN + AR',
                '    <div class="frames">\n' + frame('ORDER SUCCESS &amp; RECEIPT · EN', 'نجاح الطلب والإيصال · AR', 'receipt-en.jpg') + '\n'
                + frame('ORDER SUCCESS &amp; RECEIPT · AR', 'نجاح الطلب والإيصال · AR', 'receipt-ar.jpg') + '\n    </div>'))

def T(ar, en):
    return '<span data-ar="%s" data-en="%s">%s</span>' % (ar.replace('"', '&quot;'), en.replace('"', '&quot;'), ar)


def tile(state_ar, state_en, method_ar, method_en, body_ar, body_en, extra='', lang='en'):
    return '''      <div class="st">
        <p class="s"><span data-ar="%s" data-en="%s">%s</span></p>
        <p class="m"><span data-ar="%s" data-en="%s">%s</span></p>
        <div class="ui">%s</div>
        <div class="btns"><span class="btn">%s</span><span class="btn ghost">%s</span></div>
        %s
      </div>''' % (state_ar, state_en, state_ar, method_ar, method_en, method_ar,
                   body_en if lang == 'en' else body_ar,
                   'Pay now' if lang == 'en' else 'تأكيد الدفع',
                   'Choose another method' if lang == 'en' else 'اختر طريقة أخرى', extra)


REF = 'CP-DEMO-190'
VODA_BODY = ('حوّل EGP 190 إلى المحفظة التجريبية ثم أرفق الإيصال.',
             'Transfer EGP 190 to the example wallet, then attach the receipt.')
INSTA_BODY = ('حوّل EGP 190 إلى الحساب التجريبي ثم أرفق صورة التحويل.',
              'Transfer EGP 190 to the example account, then attach the transfer screenshot.')
CARD_BODY = ('ميزا أو ماستركارد. استخدم بطاقة تجريبية؛ لا تُخصم أي مبالغ.',
             'Visa or Mastercard. Use a test card; nothing is charged.')
WALLET_BODY = ('راجع مبلغ EGP 190 وأكّد بمحفظة جهازك في هذه المعاينة.',
               'Review EGP 190 and confirm with your device wallet in this preview.')
CASH_BODY = ('ادفع للمندوب عند التسليم؛ لا يُخصم شيء في هذه المعاينة.',
             'Pay the courier on delivery; nothing is charged in this preview.')

METHODS = [
    ('فودافون كاش', 'Vodafone Cash', VODA_BODY, ['preview', 'copy', 'receipt']),
    ('إنستا باي', 'InstaPay', INSTA_BODY, ['preview', 'copy', 'receipt']),
    ('بطاقة ائتمان أو خصم', 'Credit / debit card', CARD_BODY, ['preview']),
    ('آبل باي / جوجل باي', 'Apple Pay / Google Pay', WALLET_BODY, ['preview']),
    ('الدفع عند الاستلام', 'Cash on delivery', CASH_BODY, ['preview']),
]
STATE_AR = {'preview': 'معاينة الدفع', 'copy': 'معاينة النسخ', 'receipt': 'تم إرفاق الإيصال'}
STATE_EN = {'preview': 'Payment preview', 'copy': 'Copy feedback', 'receipt': 'Receipt attached'}

states_en, states_ar = [], []
for ar, en, body, sts in METHODS:
    for stt in sts:
        def ref_line(copied, label, chip_text):
            if copied:
                return ('<p class="ref"><span class="ltr">Action 01X XXXX XXXX</span> '
                        '<span class="chip">%s</span></p>' % chip_text)
            return ('<p class="ref"><span class="ltr">Action 01X XXXX XXXX</span> '
                    '<span class="chip">%s</span> &nbsp; %s <span class="ltr">%s</span></p>'
                    % (chip_text, label, REF))
        if stt == 'copy':
            extra_en = ref_line(True, 'Reference', 'Copied')
            extra_ar = ref_line(True, 'المرجع', 'تم النسخ')
        elif stt == 'receipt':
            extra_en = ('<p class="ref">Reference <span class="ltr">%s</span> '
                        '<span class="chip">✓ receipt-demo.jpg</span></p>' % REF)
            extra_ar = ('<p class="ref">المرجع <span class="ltr">%s</span> '
                        '<span class="chip">✓ إيصال-تجريبي.jpg</span></p>' % REF)
        else:
            extra_en = ref_line(False, 'Reference', 'Copy')
            extra_ar = ref_line(False, 'المرجع', 'نسخ')
        states_en.append(tile(STATE_EN[stt], STATE_EN[stt], en, en, body[1], body[1], extra_en, 'en'))
        states_ar.append(tile(STATE_AR[stt], STATE_AR[stt], ar, ar, body[0], body[0], extra_ar, 'ar'))

states_html = states_en + states_ar

BODY.append(grp('07', 'حالات طرق الدفع', 'Payment method states', '٩ إنجليزي + ٩ عربي = ١٨ بلاطة', 'Nine EN + nine AR = 18 tiles',
                '    <div class="states">\n' + '\n'.join(states_html) + '\n    </div>'))

BODY.append(grp('08', 'معاينات التطبيق وتأكيدات السلة', 'App previews & cart confirmations', 'أربع شاشات موبايل', 'Four mobile screens',
                '''    <div class="phones">
      <figure class="phone"><div class="vp"><img src="board/m-product-ar.jpg" alt="App preview 1"></div><div class="cap">App preview 1 · AR</div></figure>
      <figure class="phone"><div class="vp"><img src="board/m-cart-ar.jpg" alt="App preview 2"></div><div class="cap">App preview 2 · AR</div></figure>
      <figure class="phone"><div class="vp"><img src="board/m-cart-en.jpg" alt="Cart confirmation 1"></div><div class="cap">Cart confirmation 1 · EN</div></figure>
      <figure class="phone"><div class="vp"><img src="board/m-payment-ar.jpg" alt="Cart confirmation 2"></div><div class="cap">Cart confirmation 2 · AR</div></figure>
    </div>'''))

BODY.append(grp('09', 'مواصفة الحركة', 'Motion spec', 'للمرجع فقط · الواجهة ثابتة', 'Reference only · the build does not animate',
                '''    <div class="spec"><ul>
      <li><b><span data-ar="مدة الانتقال" data-en="Transition">مدة الانتقال</span></b> — <span data-ar="220 مللي ثانية · منحنى cubic-bezier(.22,.82,.18,1)" data-en="220ms · cubic-bezier(.22,.82,.18,1)">220 مللي ثانية · منحنى cubic-bezier(.22,.82,.18,1)</span></li>
      <li><b><span data-ar="ظهور الصفوف" data-en="Row reveal">ظهور الصفوف</span></b> — <span data-ar="تتابع 64 مللي ثانية · ارتفاع 8 بكسل" data-en="64ms stagger · 8px rise">تتابع 64 مللي ثانية · ارتفاع 8 بكسل</span></li>
      <li><b><span data-ar="تغذية النسخ" data-en="Copy feedback">تغذية النسخ</span></b> — <span data-ar="ظهور فوري، ثم يختفي بعد 1600 مللي ثانية" data-en="instant, then fades after 1600ms">ظهور فوري، ثم يختفي بعد 1600 مللي ثانية</span></li>
      <li><b><span data-ar="تقليل الحركة" data-en="Reduced motion">تقليل الحركة</span></b> — <span data-ar="تلاشٍ 100 مللي ثانية" data-en="100ms dissolve">تلاشٍ 100 مللي ثانية</span></li>
    </ul></div>'''))

BODY.append('</div>')

html = head.replace('</head>', BOARD_CSS + '</head>')
html = re.sub(r'\sdata-title-(ar|en)="[^"]*"', '', html)
html = re.sub(r'<title>[^<]*</title>', '<title>CARTPULSE — cart &amp; checkout board</title>', html, count=1)
html = html.replace('<html', '<html data-title-ar="سلة نبض — بورد السلة والدفع" data-title-en="CARTPULSE — cart &amp; checkout board"', 1)
html += '<body>\n' + '\n'.join(BODY) + '\n' + FOOT + '\n' + LANG_SCRIPT + '\n</body>\n</html>\n'
io.open(os.path.join(DST, 'index.html'), 'w', encoding='utf-8').write(html)
print('board written', len(html))
