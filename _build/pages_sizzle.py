# -*- coding: utf-8 -*-
import re, html, io

SRC = '/downloads/bundle/templates/sizzle/index.html'
s = io.open(SRC, encoding='utf-8').read()

head = s[:s.find('</head>') + 7]
header = s[s.find('<header'):s.find('</header>') + 9]
footer_and_script = s[s.find('<footer'):]

# header for subpages: absolute links back to the home anchors
sub_header = (header
    .replace('href="#" aria-current="page"', 'href="index.html"')
    .replace('href="#menu"', 'href="menu.html"')
    .replace('href="#visit"', 'href="index.html#visit"'))

PAGEBAR = '''
<div class="pagebar" role="navigation" aria-label="Pages / الصفحات">
  <a href="index.html"><span data-ar="الرئيسية" data-en="Home">الرئيسية</span></a>
  <a href="menu.html"><span data-ar="القائمة" data-en="Menu">القائمة</span></a>
  <a href="dish.html"><span data-ar="الطبق" data-en="Dish">الطبق</span></a>
  <a href="about.html"><span data-ar="من نحن" data-en="About">من نحن</span></a>
</div>
<script>(function(){var h=location.hash;if(!h)return;document.querySelectorAll('a[href$=".html"],a[href*=".html#"]').forEach(function(a){var u=a.getAttribute('href').split('#')[0];a.setAttribute('href',u+h);});})();</script>
'''

EXTRA_CSS = '''
<style id="pages">
  html{padding-bottom:58px}
  body{padding-bottom:58px}
  .foot{margin-bottom:58px;height:auto}
  .sheet{max-width:1180px;margin:0 auto;padding:56px 40px 120px}
  .kicker{font-family:var(--mono);font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:var(--red)}
  .sheet h1{font-family:var(--display);font-weight:900;font-size:clamp(38px,6vw,76px);line-height:1;margin:14px 0 0;color:var(--ink);text-transform:uppercase}
  .sheet .lead{max-width:62ch;margin:18px 0 0;font-size:17px;line-height:1.7;color:var(--ink)}
  .grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:26px;margin-top:44px}
  .dishcard{background:var(--paper);border:2px solid var(--ink);display:flex;flex-direction:column}
  .dishcard .ph{aspect-ratio:4/3;overflow:hidden;background:#eee}
  .dishcard .ph img{width:100%;height:100%;object-fit:cover;display:block}
  .dishcard .body{padding:16px 18px 20px}
  .dishcard h2{font-family:var(--display);font-weight:900;font-size:26px;margin:0;color:var(--ink);text-transform:uppercase}
  .dishcard .price{font-family:var(--mono);font-weight:700;color:var(--red);margin-inline-start:10px}
  .dishcard p{margin:10px 0 0;font-size:14px;line-height:1.7;color:#4a3c36}
  .dishcard .go{margin-top:14px;display:inline-block;font-family:var(--mono);font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--ink);text-decoration:none;border-bottom:2px solid var(--yellow);padding-bottom:2px}
  .dishwrap{display:grid;grid-template-columns:1.05fr .95fr;gap:52px;align-items:start;margin-top:40px}
  .dishwrap .shot{border:2px solid var(--ink);background:#eee;aspect-ratio:1/1;overflow:hidden}
  .dishwrap .shot img{width:100%;height:100%;object-fit:cover;display:block}
  .dishwrap h2{font-family:var(--display);font-weight:900;font-size:clamp(34px,4.4vw,58px);line-height:1;margin:0;text-transform:uppercase}
  .dishwrap .money{font-family:var(--mono);font-size:22px;color:var(--red);margin-top:12px}
  .dishwrap p{font-size:16px;line-height:1.8;color:#4a3c36;margin:18px 0 0}
  .chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px;list-style:none;padding:0}
  .chips li{font-family:var(--mono);font-size:11px;letter-spacing:.08em;text-transform:uppercase;border:1.5px solid var(--ink);padding:6px 10px;background:var(--soft)}
  .facts{list-style:none;padding:0;margin:34px 0 0;border-top:2px solid var(--ink)}
  .facts li{display:grid;grid-template-columns:1fr 1fr;gap:20px;padding:12px 0;border-bottom:1px solid rgba(35,26,23,.25);font-family:var(--mono);font-size:13px}
  .facts li > span:first-child{text-align:start;font-weight:700;color:var(--ink)}
  .facts li > span:last-child{text-align:end;color:#4a3c36}
  .cta{display:inline-flex;align-items:center;gap:10px;margin-top:26px;background:var(--red);color:#fff;font-family:var(--mono);font-weight:700;font-size:13px;letter-spacing:.08em;text-transform:uppercase;padding:14px 22px;text-decoration:none;border:2px solid var(--ink)}
  .ghost{display:inline-flex;align-items:center;gap:8px;margin-top:26px;margin-inline-start:14px;background:var(--paper);color:var(--ink);font-family:var(--mono);font-weight:700;font-size:13px;letter-spacing:.08em;text-transform:uppercase;padding:14px 22px;text-decoration:none;border:2px solid var(--ink)}
  .twocol{display:grid;grid-template-columns:1fr 1fr;gap:48px;margin-top:40px}
  .box{background:var(--paper);border:2px solid var(--ink);padding:26px 28px}
  .box h3{font-family:var(--display);font-weight:900;font-size:24px;margin:0 0 12px;text-transform:uppercase}
  .box p{margin:0;font-size:15px;line-height:1.8;color:#4a3c36}
  .pagebar{position:fixed;inset-inline:0;bottom:0;z-index:60;display:flex;justify-content:center;gap:6px;padding:10px 12px;background:var(--ink);border-top:2px solid var(--yellow)}
  .pagebar a{font-family:var(--mono);font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--cream);text-decoration:none;padding:8px 14px;border:1.5px solid transparent}
  .pagebar a:hover,.pagebar a[aria-current]{border-color:var(--yellow);color:var(--yellow)}
  @media (max-width:820px){
    .sheet{padding:32px 18px 110px}
    .grid3{grid-template-columns:1fr;gap:18px}
    .dishwrap{grid-template-columns:1fr;gap:24px}
    .twocol{grid-template-columns:1fr;gap:20px}
  }
</style>
'''

def T(ar, en):
    return '<span data-ar="%s" data-en="%s">%s</span>' % (html.escape(ar, quote=True), html.escape(en, quote=True), ar)

def page(name, title_ar, title_en, body):
    h = head.replace('<title>SIZZLE — Brooklyn smash burgers</title>', '<title>%s</title>' % html.escape(title_en))
    h = re.sub(r'data-title-ar="[^"]*"', 'data-title-ar="%s"' % html.escape(title_ar, quote=True), h, count=1)
    h = re.sub(r'data-title-en="[^"]*"', 'data-title-en="%s"' % html.escape(title_en, quote=True), h, count=1)
    if '<style id="pages">' not in h:
        h = h.replace('</head>', EXTRA_CSS + '</head>')
    out = h + '<body>\n' + sub_header + '\n<main>\n' + body + '\n</main>\n' + PAGEBAR + '\n' + footer_and_script
    io.open('/downloads/bundle/templates/sizzle/%s' % name, 'w', encoding='utf-8').write(out)

# ---------- menu ----------
menu_body = '''
<section class="sheet">
  <p class="kicker">%s</p>
  <h1>%s</h1>
  <p class="lead">%s</p>
  <div class="grid3">
    <article class="dishcard">
      <div class="ph"><img src="img/double-smash.jpg" alt="The Double Smash burger in checkered paper"></div>
      <div class="body">
        <h2>%s<span class="price">$12</span></h2>
        <p>%s</p>
        <a class="go" href="dish.html">%s</a>
      </div>
    </article>
    <article class="dishcard">
      <div class="ph"><img src="img/hot-bird.jpg" alt="The Hot Bird fried chicken sandwich"></div>
      <div class="body">
        <h2>%s<span class="price">$11</span></h2>
        <p>%s</p>
        <a class="go" href="dish.html">%s</a>
      </div>
    </article>
    <article class="dishcard">
      <div class="ph"><img src="img/loaded-fries.jpg" alt="Loaded fries in a paper tray"></div>
      <div class="body">
        <h2>%s<span class="price">$7</span></h2>
        <p>%s</p>
        <a class="go" href="dish.html">%s</a>
      </div>
    </article>
  </div>
</section>
''' % (
  T('القائمة', 'The menu'),
  T('ثلاثة أطباق، كلها تخرج من الصاج ساخنة.', 'Three plates, all off the griddle hot.'),
  T('كل شيء يُعدّ عند الطلب على الصاج الساخن، ولا شيء يُجهَّز مسبقًا. الأسعار بالجنيه المصري، والضريبة تُحسب عند الدفع.', 'Everything is made to order on the hot griddle, nothing prepped ahead. Prices in dollars, tax added at checkout.'),
  T('برغر مزدوج', 'THE DOUBLE SMASH'),
  T('قطعتا لحم مضغوطتان على الصاج، وجبن أمريكي سائح، ومخلل، وصوص البيت في خبز بريوش.', 'Two patties pressed on the griddle, melted American cheese, pickles and house sauce in a brioche bun.'),
  T('شوف الطبق ←', 'See the dish →'),
  T('دجاج حار', 'THE HOT BIRD'),
  T('صدور دجاج مقرمشة ببهارات حارة، وسلاو بارد، ومخلل في خبز بريوش.', 'Crispy buttermilk chicken with hot spice, cool slaw and pickles in a brioche bun.'),
  T('شوف الطبق ←', 'See the dish →'),
  T('بطاطس محمّلة', 'LOADED FRIES'),
  T('بطاطس مقلية مقرمشة، وجبن شيدر سائح، وبصل أخضر، وصوص خاص.', 'Crispy fries under melted cheddar, spring onion and our own sauce.'),
  T('شوف الطبق ←', 'See the dish →'),
)

# ---------- dish ----------
dish_body = '''
<section class="sheet">
  <p class="kicker">%s</p>
  <div class="dishwrap">
    <div class="shot"><img src="img/double-smash.jpg" alt="The Double Smash burger in checkered paper"></div>
    <div>
      <h2>%s</h2>
      <div class="money">$12</div>
      <p>%s</p>
      <ul class="chips">
        <li>%s</li><li>%s</li><li>%s</li><li>%s</li>
      </ul>
      <ul class="facts">
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
      </ul>
      <a class="cta" href="menu.html">%s</a>
      <a class="ghost" href="menu.html">%s</a>
    </div>
  </div>
</section>
''' % (
  T('طبق من القائمة', 'A dish from the menu'),
  T('برغر مزدوج', 'The Double Smash'),
  T('قطعتا لحم بقري مضغوطتان على الصاج، بينهما جبن أمريكي سائح، وفوقهما مخلل وصوص البيت، في خبز بريوش محمَّص بالزبدة. يؤكل باليد، ويسيل، وهذا هو المقصود.', 'Two beef patties pressed on the griddle, melted American cheese between them, pickles and house sauce on top, in a butter-toasted brioche bun. Eaten by hand, it drips, and that is the point.'),
  T('لحم بقري', 'Beef'), T('جبن أمريكي', 'American cheese'), T('مخلل', 'Pickles'), T('صوص البيت', 'House sauce'),
  T('الحجم', 'Size'), T('قطعتين لحم', 'Two patties'),
  T('وقت التحضير', 'Prep time'), T('٨ دقائق', '8 minutes'),
  T('يقدم مع', 'Served with'), T('بطاطس أو سلاو', 'Fries or slaw'),
  T('أضف إلى السلة', 'Add to cart'),
  T('العودة إلى القائمة', 'Back to the menu'),
)

# ---------- about ----------
about_body = '''
<section class="sheet">
  <p class="kicker">%s</p>
  <h1>%s</h1>
  <p class="lead">%s</p>
  <div class="twocol">
    <div class="box">
      <h3>%s</h3>
      <p>%s</p>
      <p style="margin-top:12px">%s</p>
    </div>
    <div class="box">
      <h3>%s</h3>
      <p>%s</p>
      <ul class="facts" style="margin-top:18px">
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
      </ul>
    </div>
  </div>
</section>
''' % (
  T('من نحن', 'About us'),
  T('بدأت الحكاية بعربة على رصيف في بروكلين.', 'It started with a cart on a Brooklyn sidewalk.'),
  T('سيزل بدأ سنة ٢٠١٩ بعربية صغيرة وصاج واحد. الفكرة كانت بسيطة: لحم طازج، يتضغط على الصاج قدامك، ويتقدم في عيش دافي من غير تعقيد. ما زلنا نفعل الشيء نفسه، لكن صار لدينا مطبخ ثابت وفريق يكبر.', 'Sizzle started in 2019 with one small cart and a single griddle. The idea was simple: fresh beef, pressed in front of you, served in a warm bun with nothing fussy about it. We still do exactly that, only now we have a kitchen and a crew that keeps growing.'),
  T('الصاج', 'The griddle'),
  T('كل برغر يُضغط مرتين: مرة ليُغلق، ومرة ليُغطى بالجبن ويأخذ القشرة التي نحبها.', 'Every burger gets pressed twice: once to seal it, once under the cheese to build the crust we like.'),
  T('مفتوح يوميًا من 11 صباحًا حتى 10 مساءً. آخر طلب 9:45. نستقبل طلبات التطبيق والاستلام من الفرع.', 'Open daily from 11 in the morning until 10 at night. Last order 9:45. App orders and counter pickup both welcome.'),
  T('زورونا', 'Visit us'),
  T('الفرع على ناصية بيدفورد، ومفتوح كل يوم. يمكنك الطلب من التطبيق والاستلام من الفرع دون انتظار.', 'The shop sits on the corner of Bedford and is open every day. Order on the app and pick up at the counter without waiting.'),
  T('العنوان', 'Address'), T('١٢٠ بيدفورد أفينيو، بروكلين', '120 Bedford Avenue, Brooklyn'),
  T('المواعيد', 'Hours'), T('يوميًا ١١–١٠', 'Daily 11–10'),
  T('التوصيل', 'Delivery'), T('من الخميس للسبت', 'Thursday to Saturday'),
)

page('menu.html', 'سيزل — القائمة', 'SIZZLE — The menu', menu_body)
page('dish.html', 'سيزل — برغر مزدوج', 'SIZZLE — The Double Smash', dish_body)
page('about.html', 'سيزل — من نحن', 'SIZZLE — About', about_body)

# add the page bar + css to the home page too
home = io.open(SRC, encoding='utf-8').read()
if '<style id="pages">' not in home:
    home = home.replace('</head>', EXTRA_CSS + '</head>')
if 'class="pagebar"' not in home:
    home = home.replace('</body>', PAGEBAR + '</body>')
io.open(SRC, 'w', encoding='utf-8').write(home)
print('wrote menu.html dish.html about.html and updated index.html')

