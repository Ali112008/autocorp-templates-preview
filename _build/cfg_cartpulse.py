# -*- coding: utf-8 -*-
"""CARTPULSE — copy taken verbatim from Ramy's Figma board (AR + EN)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pages2 import T, run

VARS = """
  --pg-ink:#173D30; --pg-bg:#FAFAFA; --pg-card:#FFFFFF; --pg-soft:#EAF4EA; --pg-line:#DDE5DD;
  --pg-accent:#173D30; --pg-on-accent:#FFFFFF; --pg-muted:#567260;
  --pg-display:var(--serif); --pg-ui:var(--ui); --pg-weight:400;
  --pg-radius:14px; --pg-radius-btn:999px;
  --pg-bar:#0E2B22; --pg-barline:#0E2B22; --pg-bartext:#FFFFFF;
"""

PAGEBAR = """  <a href="index.html"><span data-ar="البورد" data-en="Board">البورد</span></a>
  <a href="aisles.html"><span data-ar="الأقسام" data-en="Aisles">الأقسام</span></a>
  <a href="product.html"><span data-ar="المنتج" data-en="Product">المنتج</span></a>
  <a href="about.html"><span data-ar="من نحن" data-en="About">من نحن</span></a>
  <a href="cart.html"><span data-ar="السلة" data-en="Cart">السلة</span></a>
"""

EXTRA = """
  html body{background:var(--pg-bg)}
  @media (min-width:1101px){
    html{padding-bottom:0}
    html body{display:flex;flex-direction:column;min-height:100vh;padding-bottom:0;box-sizing:border-box}
    html main{flex:1 0 auto}
    html body .foot{margin-bottom:58px}
  }
  html body .foot{height:auto;min-height:96px;margin-bottom:64px;padding-block:26px}
  .cp-hero{background:#E7F3E7;padding:34px 72px 30px}
  .cp-hero .pg-kicker{color:#173D30}
  .cp-hero h1{font-family:var(--pg-display);font-weight:400;font-size:clamp(34px,4.4vw,52px);line-height:1.08;margin:10px 0 0;color:var(--pg-ink)}
  .cp-hero p{margin:10px 0 0;font-family:var(--pg-ui);font-size:16px;color:#3D5A4C}
  .cp-chips{display:flex;gap:10px;flex-wrap:wrap;margin-top:20px}
  .cp-chip{display:inline-flex;align-items:center;padding:9px 16px;border-radius:999px;border:1px solid #CBDCCB;
    background:#fff;font-family:var(--pg-ui);font-weight:600;font-size:13px;color:var(--pg-ink);text-decoration:none}
  .cp-chip.on{background:var(--pg-ink);border-color:var(--pg-ink);color:#fff}
  .cp-home{display:grid;grid-template-columns:1fr 520px;gap:40px;align-items:center}
  .cp-home-txt h1{font-size:clamp(34px,4.6vw,56px)}
  .cp-home-btns{display:flex;flex-wrap:wrap;margin-top:18px}
  .cp-home-shot{position:relative;aspect-ratio:16/10;overflow:hidden;border-radius:14px;background:#DDEBDD}
  .cp-home-shot img{width:100%;height:100%;object-fit:cover;display:block}
  .cp-badge{position:absolute;top:14px;inset-inline-end:14px;background:#FFC93C;color:#173D30;
    font-family:var(--pg-ui);font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;
    border-radius:999px;padding:7px 12px}
  .cp-h2{font-family:var(--pg-display);font-weight:400;font-size:clamp(24px,3vw,34px);margin:0;color:var(--pg-ink)}
  .cp-grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:18px}
  .cp-strip{background:var(--pg-ink);color:#fff;display:flex;align-items:center;justify-content:space-between;
    gap:16px;padding:18px 72px;font-family:var(--pg-ui);font-size:14px;font-weight:600}
  .cp-strip p{margin:0;display:flex;align-items:center;gap:8px}
  .cp-strip-btn{background:#FFC93C;color:#173D30;border-radius:999px;padding:11px 18px;font-weight:700;
    font-size:13px;text-decoration:none;white-space:nowrap}
  .cp-count{display:inline-flex;align-items:center;justify-content:center;min-width:18px;height:18px;margin-inline-start:6px;
    padding:0 5px;border-radius:999px;background:var(--pg-ink);color:#fff;font-size:11px;font-weight:700;vertical-align:middle}
  .cp-buyrow{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
  .cp-buyrow .pg-cta,.cp-buyrow .pg-ghost{margin-top:16px;cursor:pointer;font-family:var(--pg-ui)}
  .cp-cart-host{margin-top:22px}
  .cp-cart-grid{display:grid;grid-template-columns:1fr 340px;gap:24px;align-items:start}
  .cp-cart-list{background:#fff;border:1px solid var(--pg-line);border-radius:12px;padding:6px 20px}
  .cp-row{display:grid;grid-template-columns:88px 1fr auto;gap:16px;align-items:center;padding:16px 0;border-bottom:1px solid var(--pg-line)}
  .cp-row:last-child{border-bottom:0}
  .cp-row-img{width:88px;height:72px;border-radius:8px;overflow:hidden;background:#EAF4EA}
  .cp-row-img img{width:100%;height:100%;object-fit:cover;display:block}
  .cp-row-main h3{font-family:var(--pg-ui);font-weight:600;font-size:15px;margin:0;color:var(--pg-ink)}
  .cp-row-price{font-family:var(--pg-ui);font-size:12px;color:#567260;margin:4px 0 0}
  .cp-qty{display:inline-flex;align-items:center;gap:10px;margin-top:10px;font-family:var(--pg-ui);font-weight:600;font-size:14px}
  .cp-qty button{width:30px;height:30px;border:1px solid var(--pg-line);border-radius:999px;background:#EAF4EA;color:var(--pg-ink);font-size:16px;cursor:pointer}
  .cp-row-side{display:flex;flex-direction:column;align-items:flex-end;gap:8px}
  .cp-amt{font-family:var(--pg-ui);font-weight:600;font-size:15px;color:var(--pg-ink);white-space:nowrap}
  .cp-del{background:none;border:0;color:#8A3B2E;font-family:var(--pg-ui);font-size:12px;font-weight:600;cursor:pointer;text-decoration:underline}
  .cp-sum2{background:#fff;border:1px solid var(--pg-line);border-radius:12px;padding:18px 22px}
  .cp-sum2 h2{font-family:var(--pg-ui);font-weight:600;font-size:16px;margin:0 0 6px;color:var(--pg-ink)}
  .cp-line{display:flex;align-items:baseline;justify-content:space-between;gap:12px;padding:9px 0;
    border-bottom:1px solid var(--pg-line);font-family:var(--pg-ui);font-size:13px;color:#567260}
  .cp-line span:last-child{white-space:nowrap}
  .cp-line.cp-total{border-bottom:0;padding-top:14px;font-weight:700;font-size:15px;color:var(--pg-ink)}
  .cp-money{white-space:nowrap;direction:ltr;unicode-bidi:isolate;display:inline-block}
  .cp-go-pay{margin-top:14px}
  .cp-empty-lg{background:#EAF4EA;border:1px solid #D6E7D6;border-radius:12px;padding:34px 28px;text-align:center}
  .cp-empty-lg h2{font-family:var(--pg-display);font-weight:400;font-size:26px;margin:0;color:var(--pg-ink)}
  .cp-empty-lg p{font-family:var(--pg-ui);font-size:14px;color:#3D5A4C;margin:10px 0 0}
  .cp-empty-lg .pg-cta{margin-top:18px}
  .cp-pay-grid{display:grid;grid-template-columns:1fr 340px;gap:24px;align-items:start;margin-top:22px}
  .cp-h2s{font-family:var(--pg-ui);font-weight:600;font-size:17px;margin:0;color:var(--pg-ink)}
  .cp-fields{display:grid;gap:12px;margin-top:14px}
  .cp-field{display:grid;gap:6px;font-family:var(--pg-ui);font-size:13px;font-weight:600;color:#3D5A4C}
  .cp-field input{font-family:var(--pg-ui);font-size:14px;padding:12px 14px;border:1px solid var(--pg-line);
    border-radius:10px;background:#fff;color:var(--pg-ink)}
  .cp-field input:focus{outline:2px solid var(--pg-ink);outline-offset:1px}
  .cp-method input{margin-inline-start:10px}
  .cp-form-note{font-family:var(--pg-ui);font-size:12px;color:#8A3B2E;margin:10px 0 0;min-height:16px}
  .cp-pay-btn{margin-top:12px;max-width:320px;cursor:pointer;border:0;width:100%}
  .cp-pay-btn[disabled]{opacity:.45;cursor:not-allowed}
  .cp-receipt-items{margin:14px 0 0;border-top:1px solid var(--pg-line)}
  .cp-wrap{padding:26px 72px 40px}
  .cp-grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
  .cp-prod{background:#fff;border:1px solid var(--pg-line);border-radius:12px;overflow:hidden;display:flex;flex-direction:column}
  .cp-prod .ph{aspect-ratio:4/3;overflow:hidden;background:#EAF4EA}
  .cp-prod .ph img{width:100%;height:100%;object-fit:cover;display:block}
  .cp-prod .b{padding:14px 16px 18px}
  .cp-prod .cat{font-family:var(--pg-ui);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:#567260;margin:0}
  .cp-prod h3{font-family:var(--pg-ui);font-weight:600;font-size:15px;margin:6px 0 0;color:var(--pg-ink)}
  .cp-prod .pr{font-family:var(--pg-ui);font-weight:600;font-size:14px;color:var(--pg-ink);margin:6px 0 0}
  .cp-prod .go{display:inline-block;margin-top:10px;font-family:var(--pg-ui);font-weight:600;font-size:12px;
    background:var(--pg-ink);color:#fff;border-radius:999px;padding:8px 14px;text-decoration:none}
  .cp-prod .prev{display:inline-block;margin-top:10px;font-family:var(--pg-ui);font-size:12px;color:#567260;text-decoration:none}
  .cp-detail{display:grid;grid-template-columns:470px minmax(0,1fr) 285px;gap:44px;align-items:start;
    padding:26px 66px 30px}
  .cp-detail .txt{max-width:420px;justify-self:start}
  .cp-detail .txt h1{font-family:var(--pg-display);font-weight:400;font-size:clamp(34px,4vw,50px);line-height:1.1;margin:8px 0 0;color:var(--pg-ink)}
  .cp-detail .txt p{font-family:var(--pg-ui);font-size:15px;line-height:1.7;color:#3D5A4C;margin:12px 0 0}
  .cp-detail .meta{font-family:var(--pg-ui);font-size:13px;color:#567260;margin:12px 0 0}
  .cp-detail .price{font-family:var(--pg-ui);font-weight:600;font-size:18px;color:var(--pg-ink);margin:10px 0 0}
  .cp-detail .shot{aspect-ratio:1/1;overflow:hidden;border-radius:12px;background:#EAF4EA}
  .cp-detail .shot img{width:100%;height:100%;object-fit:cover;display:block}
  .cp-empty{background:#EAF4EA;border:1px solid #D6E7D6;border-radius:12px;padding:22px 24px}
  .cp-empty h3{font-family:var(--pg-ui);font-weight:600;font-size:15px;margin:0;color:var(--pg-ink)}
  .cp-empty p{font-family:var(--pg-ui);font-size:13px;line-height:1.6;color:#3D5A4C;margin:8px 0 0}
  .cp-note{background:#F1F8F1;border-top:1px solid #DDE5DD;border-bottom:1px solid #DDE5DD;
    font-family:var(--pg-ui);font-size:13px;color:#3D5A4C;padding:14px 72px;display:flex;align-items:center;gap:8px}
  .cp-zones{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:18px}
  .cp-zone{background:#fff;border:1px solid var(--pg-line);border-radius:12px;padding:20px 22px}
  .cp-zone h3{font-family:var(--pg-ui);font-weight:600;font-size:15px;margin:0;color:var(--pg-ink)}
  .cp-zone p{font-family:var(--pg-ui);font-size:13px;line-height:1.7;color:#567260;margin:8px 0 0}
  .cp-methods{display:grid;gap:10px;margin-top:16px}
  .cp-method{display:flex;align-items:center;justify-content:space-between;gap:12px;background:#EAF4EA;
    border:1px solid #D6E7D6;border-radius:10px;padding:14px 18px;font-family:var(--pg-ui);font-weight:600;font-size:14px;color:var(--pg-ink)}
  .cp-method.on{background:var(--pg-ink);border-color:var(--pg-ink);color:#fff}
  .cp-method .off{font-size:12px;font-weight:600;opacity:.9}
  .cp-ins{font-family:var(--pg-ui);font-size:12px;color:#567260;margin:12px 0 0;padding-top:12px;border-top:1px solid var(--pg-line);display:flex;align-items:center;gap:6px}
  .cp-back{display:inline-flex;align-items:center;gap:8px;margin-top:14px;background:#EAF4EA;border:1px solid #D6E7D6;
    border-radius:999px;padding:9px 16px;font-family:var(--pg-ui);font-weight:600;font-size:12px;color:var(--pg-ink);text-decoration:none}
  .cp-receiptwrap{background:#E7F3E7;padding:56px 72px 72px}
  .cp-receipt{max-width:620px;margin:0 auto;background:#fff;border:1px solid #DDE5DD;border-radius:16px;padding:34px 38px}
  .cp-receipt h1{font-family:var(--pg-display);font-weight:400;font-size:clamp(28px,3.4vw,40px);line-height:1.15;margin:0;color:var(--pg-ink)}
  .cp-receipt .line{font-family:var(--pg-ui);font-size:13px;color:#567260;margin:14px 0 0}
  .cp-receipt .item{font-family:var(--pg-ui);font-weight:600;font-size:15px;color:var(--pg-ink);margin:14px 0 0}
  .cp-receipt .tot{font-family:var(--pg-ui);font-weight:600;font-size:16px;color:var(--pg-ink);margin:8px 0 0}
  .cp-receipt .note{font-family:var(--pg-ui);font-size:13px;line-height:1.7;color:#567260;margin:12px 0 0}
  .cp-receipt .btn{display:inline-flex;margin-top:18px;background:var(--pg-ink);color:#fff;border-radius:999px;
    padding:12px 22px;font-family:var(--pg-ui);font-weight:600;font-size:13px;text-decoration:none}
  @media (max-width:900px){
    .cp-hero{padding:24px 18px 22px}
    .cp-wrap{padding:18px 18px 30px}
    .cp-grid4,.cp-zones,.cp-grid3{grid-template-columns:1fr}
    .cp-home{grid-template-columns:1fr;gap:20px}
    .cp-cart-grid,.cp-pay-grid{grid-template-columns:1fr}
    .cp-row{grid-template-columns:72px 1fr auto;gap:12px}
    .cp-row-img{width:72px;height:64px}
    .cp-strip{flex-direction:column;align-items:flex-start;padding:18px}
    .cp-detail{grid-template-columns:1fr;gap:20px;padding:18px}
    .cp-note{padding:14px 18px}
    .cp-receiptwrap{padding:24px 18px 40px}
  }
"""


def prod(img, cat_ar, cat_en, name_ar, name_en, pr, link, primary=False):
    cta = ('<a class="go" href="%s">%s</a>' % (link, T('عرض المنتج ←', 'View product →'))) if primary \
        else ('<a class="prev" href="%s">%s</a>' % (link, T('معاينة القسم', 'Aisle preview')))
    return """
      <article class="cp-prod">
        <div class="ph"><img src="img/%s" alt="%s"></div>
        <div class="b">
          <p class="cat">%s</p>
          <h3>%s</h3>
          <p class="pr">%s</p>
          %s
        </div>
      </article>""" % (img, name_en, T(cat_ar, cat_en), T(name_ar, name_en), T('EGP %d' % pr, 'EGP %d' % pr), cta)


AISLES = """
<div class="cp-hero">
  <p class="pg-kicker">%s</p>
  <h1>%s</h1>
  <p>%s</p>
  <div class="cp-chips">
    <a class="cp-chip on" href="aisles.html">%s</a>
    <a class="cp-chip" href="aisles.html">%s</a>
    <a class="cp-chip" href="aisles.html">%s</a>
    <a class="cp-chip" href="aisles.html">%s</a>
    <a class="cp-chip" href="aisles.html">%s</a>
  </div>
</div>
<div class="cp-wrap">
  <div class="cp-grid4">%s
  </div>
</div>
""" % (
    T('السوق / كل الأقسام', 'MARKET / ALL AISLES'),
    T('الأقسام مفتوحة.', 'The aisles are open.'),
    T('جهّز المطبخ في زيارة واحدة.', 'Restock the kitchen in one trip.'),
    T('كل الأقسام', 'All aisles'), T('منتجات طازجة', 'Fresh produce'), T('مؤونة المطبخ', 'Pantry staples'),
    T('المخبوزات', 'The bakery'), T('مبردات وألبان', 'Chilled & dairy'),
    prod('card-fresh.png', 'منتجات طازجة', 'Fresh produce', 'صندوق خضار السوق', 'Market veg box', 165, 'product.html?p=fresh', True)
    + prod('card-pantry.png', 'مؤونة المطبخ', 'Pantry staples', 'طقم مؤونة البداية', 'Pantry starter set', 220, 'product.html?p=pantry', True)
    + prod('card-bakery.png', 'المخبوزات', 'The bakery', 'خبز الساوردو', 'Bakery sourdough', 85, 'product.html?p=bakery', True)
    + prod('card-chilled.png', 'مبردات وألبان', 'Chilled & dairy', 'تشكيلة ألبان مبردة', 'Chilled dairy selection', 145, 'product.html?p=chilled', True),
)

DETAIL = """
<div class="cp-wrap" style="padding-top:10px">
  <a class="cp-back" href="aisles.html">%s</a>
</div>
<div class="cp-detail">
  <div class="shot"><img src="img/harvest-box.jpg" alt="A wooden box packed with the week vegetables"></div>
  <div class="txt">
    <p class="pg-kicker">%s</p>
    <h1>%s</h1>
    <p>%s</p>
    <p class="meta">%s</p>
    <p class="price">%s</p>
    <div class="cp-buyrow">
      <button type="button" class="pg-cta js-add" style="margin-top:16px" data-id="vegbox"
        data-ar-name="صندوق خضار السوق" data-en-name="Market veg box" data-price="165" data-img="img/harvest-box.jpg">%s</button>
      <button type="button" class="pg-ghost js-buy" style="margin-top:16px" data-id="vegbox"
        data-ar-name="صندوق خضار السوق" data-en-name="Market veg box" data-price="165" data-img="img/harvest-box.jpg">%s</button>
    </div>
  </div>
  <div class="cp-empty">
    <h3>%s</h3>
    <p>%s</p>
  </div>
</div>
<div class="cp-note"><span aria-hidden="true">❄</span><span>%s</span></div>
""" % (
    T('← العودة إلى الأقسام', '← Back to aisles'),
    T('منتج طازج', 'FRESH PRODUCE'),
    T('صندوق خضار السوق', 'Market veg box'),
    T('تشكيلة موسمية من الطماطم والخضار الورقية والخيار والفلفل. تُفحص وتُعبأ في اليوم نفسه.',
      'A seasonal mix of tomatoes, leafy greens, cucumber and peppers. Hand-checked and packed the same day.'),
    T('نحو 2 كجم · يكفي 3–4 أشخاص', 'Approx. 2 kg · Serves 3–4'),
    T('EGP 165', 'EGP 165'),
    T('أضف إلى السلة', 'Add to cart'),
    T('اشترِ الآن', 'Buy now'),
    T('سلتك فارغة', 'Your cart is empty'),
    T('أضف صندوق خضار السوق للمتابعة إلى الدفع.', 'Add the market veg box to continue to checkout.'),
    T('تغليف عازل يحفظ الطزاجة أثناء التوصيل.', 'Freshness travels in insulated packaging.'),
)

ABOUT = """
<div class="cp-hero" style="display:grid;grid-template-columns:1fr 420px;gap:40px;align-items:center">
  <div>
    <p class="pg-kicker">%s</p>
    <h1>%s</h1>
    <p>%s</p>
    <a class="pg-cta" href="aisles.html" style="margin-top:18px">%s</a>
  </div>
  <div class="shot" style="aspect-ratio:16/10;overflow:hidden;border-radius:12px">
    <img src="img/harvest-basket.jpg" alt="Chilled goods on a shelf" style="width:100%%;height:100%%;object-fit:cover;display:block">
  </div>
</div>
<div class="cp-wrap">
  <h2 style="font-family:var(--pg-display);font-weight:400;font-size:26px;margin:0;color:var(--pg-ink)">%s</h2>
  <div class="cp-zones">
    <div class="cp-zone"><h3>%s</h3><p>%s</p><p>%s</p></div>
    <div class="cp-zone"><h3>%s</h3><p>%s</p><p>%s</p></div>
    <div class="cp-zone"><h3>%s</h3><p>%s</p><p>%s</p></div>
  </div>
</div>
""" % (
    T('من نحن', 'ABOUT US'),
    T('تسوّق احتياجاتك براحة تدوم.', 'Shop what you need, comfortably.'),
    T('منتجات مختارة بعناية من الموردين المحليين، وتُعبأ في اليوم نفسه.', 'Carefully chosen goods from local suppliers, packed the same day.'),
    T('تسوّق الآن', 'Shop now'),
    T('مناطق التوصيل', 'Delivery zones'),
    T('شرق القاهرة', 'East Cairo'), T('القاهرة الجديدة، مصر الجديدة', 'New Cairo, Heliopolis'), T('يوميًا، 8 ص – 10 م', 'Daily, 8 am–10 pm'),
    T('وسط القاهرة', 'Central Cairo'), T('الزمالك، جاردن سيتي', 'Zamalek, Garden City'), T('يوميًا، 8 ص – 10 م', 'Daily, 8 am–10 pm'),
    T('جنوب القاهرة', 'South Cairo'), T('المعادي، دجلة', 'Maadi, Degla'), T('يوميًا، 8 ص – 10 م', 'Daily, 8 am–10 pm'),
)

CART = """
<div class="cp-wrap">
  <p class="pg-kicker">%s</p>
  <h1 style="font-family:var(--pg-display);font-weight:400;font-size:clamp(30px,3.6vw,44px);margin:10px 0 0;color:var(--pg-ink)">%s</h1>
  <a class="cp-back" href="aisles.html">%s</a>
  <div id="cp-cart" class="cp-cart-host"></div>
</div>
""" % (
    T('1 / السلة', '1 / CART'),
    T('سلتك', 'Your cart'),
    T('← العودة إلى الأقسام', '← Back to the aisles'),
)

PAY = """
<div class="cp-wrap">
  <p class="pg-kicker">%s</p>
  <h1 style="font-family:var(--pg-display);font-weight:400;font-size:clamp(30px,3.6vw,44px);margin:10px 0 0;color:var(--pg-ink)">%s</h1>
  <a class="cp-back" href="cart.html">%s</a>
  <div class="cp-pay-grid">
    <form id="cp-form" novalidate>
      <h2 class="cp-h2s">%s</h2>
      <div class="cp-fields">
        <label class="cp-field"><span>%s</span><input id="cp-name" name="name" type="text" autocomplete="name" required></label>
        <label class="cp-field"><span>%s</span><input id="cp-phone" name="phone" type="tel" inputmode="numeric" autocomplete="tel" placeholder="01XXXXXXXXX" required></label>
        <label class="cp-field"><span>%s</span><input id="cp-addr" name="address" type="text" autocomplete="street-address" required></label>
      </div>
      <h2 class="cp-h2s" style="margin-top:22px">%s</h2>
      <div class="cp-methods">
        <label class="cp-method on"><span>%s</span><span class="off">%s</span><input type="radio" name="cp-method" value="vodafone" data-ar="فودافون كاش" data-en="Vodafone Cash" checked></label>
        <label class="cp-method"><span>%s</span><input type="radio" name="cp-method" value="instapay" data-ar="إنستا باي" data-en="InstaPay"></label>
        <label class="cp-method"><span>%s</span><input type="radio" name="cp-method" value="card" data-ar="بطاقة ائتمان أو خصم" data-en="Credit / debit card"></label>
        <label class="cp-method"><span>%s</span><input type="radio" name="cp-method" value="wallet" data-ar="آبل باي / جوجل باي" data-en="Apple Pay / Google Pay"></label>
        <label class="cp-method"><span>%s</span><input type="radio" name="cp-method" value="cod" data-ar="الدفع عند الاستلام" data-en="Cash on delivery"></label>
      </div>
      <p class="pg-note">%s</p>
      <p class="cp-form-note" id="cp-form-note"></p>
      <button class="pg-pay cp-pay-btn" id="cp-pay-btn" type="submit" disabled>%s</button>
    </form>
    <aside class="cp-sum2" id="cp-sum"></aside>
  </div>
</div>
""" % (
    T('02 / طريقة الدفع', '02 / PAYMENT METHOD'),
    T('إتمام الطلب', 'Checkout'),
    T('← العودة إلى السلة', '← Back to cart'),
    T('بيانات التوصيل', 'Delivery details'),
    T('الاسم', 'Name'),
    T('الموبايل', 'Mobile'),
    T('العنوان', 'Address'),
    T('كيف تود الدفع؟', 'How would you like to pay?'),
    T('فودافون كاش', 'Vodafone Cash'), T('موصى به', 'Recommended'),
    T('إنستا باي', 'InstaPay'),
    T('بطاقة ائتمان أو خصم', 'Credit / debit card'),
    T('آبل باي / جوجل باي', 'Apple Pay / Google Pay'),
    T('الدفع عند الاستلام', 'Cash on delivery'),
    T('نموذج أولي فقط — لا تحويلات أو رفع ملفات أو خصم بطاقات فعلي.', 'Prototype only — No live transfers, uploads, or card charges.'),
    T('تأكيد الدفع', 'Pay now'),
)

RECEIPT = """
<div class="cp-receiptwrap">
  <div id="cp-receipt"></div>
</div>
"""

HOME = """
<div class="cp-hero cp-home">
  <div class="cp-home-txt">
    <p class="pg-kicker">%s</p>
    <h1>%s</h1>
    <p>%s</p>
    <div class="cp-home-btns">
      <a class="pg-cta" href="aisles.html" style="margin-top:0">%s</a>
      <a class="pg-ghost" href="about.html" style="margin-top:0;margin-inline-start:10px">%s</a>
    </div>
  </div>
  <div class="cp-home-shot">
    <img src="img/harvest-box.jpg" alt="A crate of market vegetables">
    <span class="cp-badge">%s</span>
  </div>
</div>
<div class="cp-wrap">
  <h2 class="cp-h2">%s</h2>
  <div class="cp-grid3">
    <article class="cp-prod">
      <div class="ph"><img src="img/card-fresh.png" alt="Fresh produce"></div>
      <div class="b"><h3>%s</h3><a class="go" href="aisles.html">%s</a></div>
    </article>
    <article class="cp-prod">
      <div class="ph"><img src="img/card-pantry.png" alt="Pantry staples"></div>
      <div class="b"><h3>%s</h3><a class="go" href="aisles.html">%s</a></div>
    </article>
    <article class="cp-prod">
      <div class="ph"><img src="img/card-bakery.png" alt="The bakery"></div>
      <div class="b"><h3>%s</h3><a class="go" href="aisles.html">%s</a></div>
    </article>
  </div>
</div>
<div class="cp-strip">
  <p><span aria-hidden="true">❄</span> <span data-ar="توصيل مُبرد حتى بابك" data-en="Cold-chain delivery, door to door">توصيل مُبرد حتى بابك</span></p>
  <a class="cp-strip-btn" href="aisles.html"><span data-ar="استخدم تطبيق سلة نبض" data-en="Use the CartPulse app">استخدم تطبيق سلة نبض</span></a>
</div>
""" % (
    T('01 / السوق اليومي', '01 / THE DAILY MARKET'),
    T('طعام طازج. في موعدك.', 'Good food. On your clock.'),
    T('أطزج ما في السوق، من الخضار الورقية إلى المخبوزات الطازجة. تسوّق اليوم واختر موعد التوصيل.',
      "Cairo's freshest aisles, from leafy greens to bakery favorites. Shop today and choose your delivery window."),
    T('تسوّق الأقسام', 'Shop the aisles'),
    T('تحقق من التوصيل', 'Check delivery'),
    T('طازج من السوق', 'MARKET FRESH'),
    T('اختر قسمك', 'Find your aisle'),
    T('خضار وفواكه', 'Fresh produce'), T('استكشف القسم', 'Explore aisle'),
    T('مستلزمات المطبخ', 'Pantry staples'), T('استكشف القسم', 'Explore aisle'),
    T('المخبوزات', 'The bakery'), T('استكشف القسم', 'Explore aisle'),
)

CFG = dict(
    slug='cartpulse',
    extra_css=EXTRA,
    vars=VARS,
    pagebar=PAGEBAR,
    step_ar=('السلة', 'الدفع', 'الإيصال'), step_en=('Cart', 'Payment', 'Receipt'),
    navmap=[('aria-current="page"', '')],
    shop='aisles.html', detail='product.html', about='about.html',
    home_title=('سلة نبض — الرئيسية', 'CARTPULSE — Home'),
    home_body=HOME,
    shop_title=('سلة نبض — الأقسام', 'CARTPULSE — Aisles'),
    detail_title=('سلة نبض — صندوق خضار السوق', 'CARTPULSE — Market veg box'),
    about_title=('سلة نبض — من نحن ومناطق التوصيل', 'CARTPULSE — About & delivery zones'),
    cart_title=('سلة نبض — السلة', 'CARTPULSE — Your cart'),
    pay_title=('سلة نبض — الدفع', 'CARTPULSE — Payment'),
    receipt_title=('سلة نبض — الإيصال', 'CARTPULSE — Receipt'),
    shop_body=AISLES, detail_body=DETAIL, about_body=ABOUT,
    cart_body=CART, pay_body=PAY, receipt_body=RECEIPT,
)

if __name__ == '__main__':
    run(CFG)
