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
  .cp-detail{display:grid;grid-template-columns:340px 1fr 320px;gap:40px;align-items:start;padding:26px 72px 40px}
  .cp-detail .txt h1{font-family:var(--pg-display);font-weight:400;font-size:clamp(34px,4vw,50px);line-height:1.1;margin:8px 0 0;color:var(--pg-ink)}
  .cp-detail .txt p{font-family:var(--pg-ui);font-size:15px;line-height:1.7;color:#3D5A4C;margin:12px 0 0}
  .cp-detail .meta{font-family:var(--pg-ui);font-size:13px;color:#567260;margin:12px 0 0}
  .cp-detail .price{font-family:var(--pg-ui);font-weight:600;font-size:18px;color:var(--pg-ink);margin:10px 0 0}
  .cp-detail .shot{aspect-ratio:4/3;overflow:hidden;border-radius:12px;background:#EAF4EA}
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
    prod('harvest-box.jpg', 'منتجات طازجة', 'Fresh produce', 'صندوق خضار السوق', 'Market veg box', 165, 'product.html', True)
    + prod('harvest-basket.jpg', 'مؤونة المطبخ', 'Pantry staples', 'طقم مؤونة البداية', 'Pantry starter set', 220, 'product.html')
    + prod('garden-greens.jpg', 'المخبوزات', 'The bakery', 'خبز الساوردو', 'Bakery sourdough', 85, 'product.html')
    + prod('rainbow-carrots.jpg', 'مبردات وألبان', 'Chilled & dairy', 'تشكيلة ألبان مبردة', 'Chilled dairy selection', 145, 'product.html'),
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
    <a class="pg-cta" href="cart.html" style="margin-top:16px">%s</a>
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
  <p class="pg-step-k">%s</p>
  <h1 style="font-family:var(--pg-display);font-weight:400;font-size:clamp(30px,3.6vw,44px);margin:10px 0 0;color:var(--pg-ink)">%s</h1>
  <a class="cp-back" href="product.html">%s</a>
  <div class="pg-cols" style="display:grid;grid-template-columns:1fr 360px;gap:24px;align-items:start;margin-top:22px">
    <div class="pg-panel" style="background:#fff;border:1px solid var(--pg-line);border-radius:12px;padding:8px 22px">
      <div class="pg-line">
        <div class="pg-lph"><img src="img/harvest-box.jpg" alt="Market veg box"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="pg-qty"><button type="button" aria-label="minus">−</button><span class="pg-ltr">1</span><button type="button" aria-label="plus">+</button></div>
        </div>
        <div class="pg-amt">%s</div>
      </div>
    </div>
    <div class="pg-panel pg-sum" style="background:#fff;border:1px solid var(--pg-line);border-radius:12px;padding:8px 22px">
      <h2>%s</h2>
      <div class="pg-row"><span>%s</span><span>%s</span></div>
      <div class="pg-row"><span>%s</span><span>%s</span></div>
      <div class="pg-row total"><span>%s</span><span>%s</span></div>
      <a class="pg-pay" href="payment.html">%s</a>
      <p class="pg-demo">%s</p>
    </div>
  </div>
</div>
""" % (
    T('1 / السلة', '1 / CART'),
    T('سلتك', 'Your cart'),
    T('← العودة إلى المنتج', '← Back to the product'),
    T('صندوق خضار السوق', 'Market veg box'), T('نحو 2 كجم · يكفي 3–4 أشخاص', 'Approx. 2 kg · Serves 3–4'), T('EGP 165', 'EGP 165'),
    T('ملخص الطلب', 'Order summary'),
    T('المجموع الفرعي', 'Subtotal'), T('EGP 165', 'EGP 165'),
    T('التوصيل', 'Delivery'), T('EGP 25', 'EGP 25'),
    T('الإجمالي', 'Total'), T('EGP 190', 'EGP 190'),
    T('متابعة إلى الدفع', 'Continue to payment'),
    T('الدفع تجريبي — لا يتم تحصيل أي مبالغ أو حفظ أي بيانات شخصية.', 'Demo checkout — no money is collected and no personal data is stored.'),
)

PAY = """
<div class="cp-wrap">
  <p class="pg-kicker">%s</p>
  <h1 style="font-family:var(--pg-display);font-weight:400;font-size:clamp(30px,3.6vw,44px);margin:10px 0 0;color:var(--pg-ink)">%s</h1>
  <a class="cp-back" href="cart.html">%s</a>
  <div style="display:grid;grid-template-columns:1fr 340px;gap:24px;align-items:start;margin-top:22px">
    <div>
      <h2 style="font-family:var(--pg-ui);font-weight:600;font-size:17px;margin:0;color:var(--pg-ink)">%s</h2>
      <div class="cp-methods">
        <div class="cp-method on"><span>%s</span><span class="off">%s</span></div>
        <div class="cp-method"><span>%s</span></div>
        <div class="cp-method"><span>%s</span></div>
        <div class="cp-method"><span>%s</span></div>
        <div class="cp-method"><span>%s</span></div>
      </div>
      <p class="pg-note" style="margin-top:14px">%s</p>
      <a class="pg-pay" href="receipt.html" style="max-width:280px">%s</a>
    </div>
    <div class="pg-panel pg-sum" style="background:#fff;border:1px solid var(--pg-line);border-radius:12px;padding:8px 22px">
      <h2>%s</h2>
      <div class="pg-row"><span>%s</span><span>%s</span></div>
      <div class="pg-row"><span>%s</span><span>%s</span></div>
      <div class="pg-row"><span>%s</span><span>%s</span></div>
      <div class="pg-row total"><span>%s</span><span>%s</span></div>
      <p class="cp-ins"><span aria-hidden="true">❄</span> <span data-ar="تغليف عازل" data-en="Insulated packaging">تغليف عازل</span></p>
    </div>
  </div>
</div>
""" % (
    T('02 / طريقة الدفع', '02 / PAYMENT METHOD'),
    T('إتمام الطلب', 'Checkout'),
    T('← العودة إلى السلة', '← Back to cart'),
    T('كيف تود الدفع؟', 'How would you like to pay?'),
    T('فودافون كاش', 'Vodafone Cash'), T('موصى به', 'Recommended'),
    T('إنستا باي', 'InstaPay'),
    T('بطاقة ائتمان أو خصم', 'Credit / debit card'),
    T('آبل باي / جوجل باي', 'Apple Pay / Google Pay'),
    T('الدفع عند الاستلام', 'Cash on delivery'),
    T('نموذج أولي فقط — لا تحويلات أو رفع ملفات أو خصم بطاقات فعلي.', 'Prototype only — No live transfers, uploads, or card charges.'),
    T('تأكيد الدفع', 'Pay now'),
    T('ملخص الطلب', 'Order summary'),
    T('صندوق خضار السوق × 1', 'Market veg box × 1'), T('EGP 165', 'EGP 165'),
    T('المجموع الفرعي', 'Subtotal'), T('EGP 165', 'EGP 165'),
    T('التوصيل', 'Delivery'), T('EGP 25', 'EGP 25'),
    T('الإجمالي', 'Total'), T('EGP 190', 'EGP 190'),
)

RECEIPT = """
<div class="cp-receiptwrap">
  <div class="cp-receipt">
    <h1>%s</h1>
    <p class="line"><span data-ar="الإيصال" data-en="Receipt">الإيصال</span> <bdi dir="ltr" style="white-space:nowrap">CP-01024</bdi> <span data-ar="· تجريبي" data-en="· demo">· تجريبي</span></p>
    <p class="item">%s</p>
    <p class="tot">%s</p>
    <p class="note">%s</p>
    <a class="btn" href="aisles.html">%s</a>
  </div>
</div>
""" % (
    T('✓ تم إرسال الطلب', '✓ Order submitted'),
    T('صندوق خضار السوق × 1', 'Market veg box × 1'),
    T('الإجمالي EGP 190', 'Total EGP 190'),
    T('تم تجهيز الدفعة، وفي انتظار تأكيد الطلب من المتجر.', 'Wallet transfers are verified before dispatch. Cash orders are paid at delivery.'),
    T('العودة إلى السوق', 'Back to the market'),
)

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
      <div class="ph"><img src="img/harvest-box.jpg" alt="Fresh produce"></div>
      <div class="b"><h3>%s</h3><a class="go" href="aisles.html">%s</a></div>
    </article>
    <article class="cp-prod">
      <div class="ph"><img src="img/harvest-basket.jpg" alt="Pantry staples"></div>
      <div class="b"><h3>%s</h3><a class="go" href="aisles.html">%s</a></div>
    </article>
    <article class="cp-prod">
      <div class="ph"><img src="img/garden-greens.jpg" alt="The bakery"></div>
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
