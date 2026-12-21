# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pages2 import T, run
from money import price, fmt_ar

VARS = """
  --pg-ink:#24211F; --pg-bg:#F0EDE7; --pg-card:#FAF8F3; --pg-soft:#E7E2D9; --pg-line:#CDC5BA;
  --pg-accent:#24211F; --pg-on-accent:#F0EDE7; --pg-muted:#5C5650;
  --pg-display:var(--family-serif); --pg-ui:var(--family-ui); --pg-weight:400;
  --pg-radius:0px; --pg-radius-btn:0px;
  --pg-bar:#24211F; --pg-barline:#24211F; --pg-bartext:#F0EDE7;
"""

PAGEBAR = """  <a href="index.html"><span data-ar="الرئيسية" data-en="Home">الرئيسية</span></a>
  <a href="catalog.html"><span data-ar="المجموعة" data-en="Collection">المجموعة</span></a>
  <a href="details.html"><span data-ar="القطعة" data-en="Piece">القطعة</span></a>
  <a href="about.html"><span data-ar="من نحن" data-en="About">من نحن</span></a>
  <a href="cart.html"><span data-ar="السلة" data-en="Cart">السلة</span></a>
"""

def card(img, alt, tag_ar, tag_en, name_ar, name_en, pr, desc_ar, desc_en, link):
    return """
    <article class="pg-card">
      <div class="pg-ph"><img src="img/%s" alt="%s"></div>
      <div class="pg-cardbody">
        <p class="pg-tag">%s</p>
        <div class="pg-row"><h2>%s</h2><span class="pg-price">%s</span></div>
        <p>%s</p>
        <a class="pg-go" href="%s">%s</a>
      </div>
    </article>""" % (img, alt, T(tag_ar, tag_en), T(name_ar, name_en), price(pr), T(desc_ar, desc_en),
                     link, T('تفاصيل القطعة ←', 'Piece details →'))

CATALOG = """
<section class="pg-sheet">
  <p class="pg-kicker">%s</p>
  <h1 class="pg-h1">%s</h1>
  <p class="pg-lead">%s</p>
  <div class="pg-cards">%s
  </div>
  <ul class="pg-facts" style="margin-top:44px">
    <li><span>%s</span><span>%s</span></li>
    <li><span>%s</span><span>%s</span></li>
    <li><span>%s</span><span>%s</span></li>
  </ul>
</section>
""" % (
    T('فهرس المجموعة / 01–03', 'Collection index / 01–03'),
    T('ثلاث قطع، خزانة واحدة.', 'Three pieces, one wardrobe.'),
    T('المجموعة كاملة مصنوعة من الصوف والقطن الطبيعي، ومقصوصة بمساحة كافية للحركة. الأسعار بالجنيه المصري، والضريبة تُحسب عند الدفع.',
      'The whole collection is cut from natural wool and cotton, with room enough to move. Prices in Egyptian pounds, tax added at checkout.'),
    card('maison-form-woman-coat-concrete-862e1883.jpg', 'The Line Coat worn against a concrete wall',
         '01 / معطف', '01 / Coat', 'معطف بقصة نظيفة', 'The Line Coat', 4800,
         'صوف فحمي بقصة مستقيمة، وطول يغطي الركبة، وجيبان داخليان.',
         'Charcoal wool in a straight cut, knee length, with two inside pockets.', 'details.html')
  + card('maison-form-trousers-detail-35488821.jpg', 'The Column Trouser photographed from the waist down',
         '02 / بنطال', '02 / Trouser', 'بنطال بقصة مستقيمة', 'The Column Trouser', 1900,
         'مبرد أسود بثنية أمامية واحدة، وخصر مرتفع، وطول يلامس الحذاء.',
         'Black twill with a single front pleat, a high waist, and a length that meets the shoe.', 'details.html')
  + card('maison-form-woman-white-shirt-f143f732.jpg', 'The Fold Shirt in bone poplin',
         '03 / قميص', '03 / Shirt', 'قميص الطيّة', 'The Fold Shirt', 1250,
         'بوبلين عاجي بقبة واسعة، وأكمام كاملة، وطول يسمح بالارتداء خارج البنطال.',
         'Bone poplin with a wide collar, full sleeves, and a length that works untucked.', 'details.html'),
    T('الخامات', 'Materials'), T('صوف وقطن طبيعي', 'Natural wool and cotton'),
    T('المقاسات', 'Sizes'), T('36 إلى 46', '36 to 46'),
    T('القياس', 'Fittings'), T('بموعد مسبق', 'By appointment'),
)

DETAILS = """
<section class="pg-sheet">
  <p class="pg-kicker">%s</p>
  <div class="pg-detail">
    <div class="pg-dshot"><img src="img/maison-form-woman-coat-concrete-862e1883.jpg" alt="The Line Coat worn against a concrete wall"></div>
    <div>
      <h2>%s</h2>
      <div class="pg-money">%s</div>
      <p>%s</p>
      <ul class="pg-chips"><li>%s</li><li>%s</li><li>%s</li></ul>
      <ul class="pg-facts">
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
      </ul>
      <a class="pg-cta" href="cart.html">%s</a>
      <a class="pg-ghost" href="catalog.html">%s</a>
    </div>
  </div>
</section>
""" % (
    T('قطعة من المجموعة', 'A piece from the collection'),
    T('معطف بقصة نظيفة', 'The Line Coat'),
    price(4800),
    T('معطف من صوف فحمي ثقيل، بقصة مستقيمة تبدأ من الكتف وتنزل دون أن تضيق عند الوسط. طوله يغطي الركبة، وبه جيبان داخليان وبطانة من الحرير الصناعي. يُخاط في ورشة واحدة في نيويورك.',
      'A coat in heavy charcoal wool, cut straight from the shoulder without narrowing at the waist. It falls to the knee, with two inside pockets and a cupro lining. Made in a single workroom in New York.'),
    T('صوف طبيعي', 'Natural wool'), T('بطانة كاملة', 'Full lining'), T('مخيط في نيويورك', 'Made in New York'),
    T('الخامة', 'Material'), T('صوف فحمي 100%', '100% charcoal wool'),
    T('القصة', 'Cut'), T('مستقيمة، طول الركبة', 'Straight, knee length'),
    T('المقاسات', 'Sizes'), T('36 إلى 46', '36 to 46'),
    T('العناية', 'Care'), T('تنظيف جاف فقط', 'Dry clean only'),
    T('أضف إلى السلة', 'Add to cart'),
    T('العودة إلى المجموعة', 'Back to the collection'),
)

ABOUT = """
<section class="pg-sheet">
  <p class="pg-kicker">%s</p>
  <h1 class="pg-h1">%s</h1>
  <p class="pg-lead">%s</p>
  <div class="pg-twocol">
    <div class="pg-box">
      <h3>%s</h3>
      <p>%s</p>
      <p style="margin-top:12px">%s</p>
    </div>
    <div class="pg-box">
      <h3>%s</h3>
      <p>%s</p>
      <ul class="pg-facts" style="margin-top:18px">
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
      </ul>
    </div>
  </div>
</section>
""" % (
    T('الاستوديو والتواصل', 'The studio & contact'),
    T('قصّة واحدة، تُعاد كل موسم.', 'One cut, returned each season.'),
    T('ميزون فورم استوديو صغير في نيويورك، يعمل على مجموعة واحدة في كل موسم. نُبقي عدد القطع صغيرًا حتى نعرف كل قصة ونختبرها قبل أن تُخاط.',
      'Maison Form is a small studio in New York working on one collection a season. We keep the number of pieces small so that we can know every cut and test it before it is made.'),
    T('الاستوديو', 'The studio'),
    T('نعمل مع ورشة واحدة، وننتج على دفعات صغيرة. كل قطعة تُقاس على جسم حقيقي قبل أن تُعتمد، وتُعاد القصة نفسها الموسم التالي بتحسين واحد فقط.',
      'We work with a single workroom and produce in small runs. Every piece is fitted on a real body before it is approved, and the same cut returns the next season with one improvement only.'),
    T('نُبقي على القطع الأساسية فقط: معطف، وبنطال، وقميص. وما هو خارج ذلك يُصنع بطلب خاص.',
      'We keep only the essential pieces: a coat, a trouser, a shirt. Anything outside that is made to order.'),
    T('المواعيد والزيارة', 'Appointments & visits'),
    T('القياس والاستشارة بموعد مسبق فقط، من الثلاثاء إلى السبت. اكتب لنا بالوقت المناسب لك ونؤكده في يوم العمل نفسه.',
      'Fittings and appointments are by booking only, Tuesday to Saturday. Write to us with a time that suits you and we confirm the same working day.'),
    T('المكان', 'Where'), T('نيويورك، بموعد مسبق', 'New York, by appointment'),
    T('المواعيد', 'Hours'), T('الثلاثاء إلى السبت', 'Tuesday to Saturday'),
    T('التواصل', 'Contact'), T('hello@maisonform.example', 'hello@maisonform.example'),
)

CART = """
<section class="pg-flow">
  <p class="pg-step-k">%s</p>
  <h1>%s</h1>
  <p class="pg-sub">%s</p>
  <div class="pg-cols">
    <div class="pg-panel">
      <div class="pg-line">
        <div class="pg-lph"><img src="img/maison-form-woman-coat-concrete-862e1883.jpg" alt="The Line Coat"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="pg-qty"><button type="button" aria-label="minus">−</button><span class="pg-ltr">1</span><button type="button" aria-label="plus">+</button></div>
        </div>
        <div class="pg-amt">%s</div>
      </div>
      <div class="pg-line">
        <div class="pg-lph"><img src="img/maison-form-trousers-detail-35488821.jpg" alt="The Column Trouser"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="pg-qty"><button type="button" aria-label="minus">−</button><span class="pg-ltr">1</span><button type="button" aria-label="plus">+</button></div>
        </div>
        <div class="pg-amt">%s</div>
      </div>
    </div>
    <div class="pg-panel pg-sum">
      <h2>%s</h2>
      <div class="pg-row"><span>%s</span><span>%s</span></div>
      <div class="pg-row"><span>%s</span><span>%s</span></div>
      <div class="pg-row total"><span>%s</span><span>%s</span></div>
      <a class="pg-pay" href="payment.html">%s</a>
      <p class="pg-demo">%s<br>%s</p>
    </div>
  </div>
</section>
""" % (
    T('الخطوة 01 / 03', 'STEP 01 / 03'),
    T('طلبك', 'Your order'),
    T('يُحجز المقاس عند تأكيد الدفع، ويُرسل لك بريد لتحديد موعد القياس إن رغبت.',
      'Your size is held once payment clears, and we email you to book a fitting if you would like one.'),
    T('معطف بقصة نظيفة', 'The Line Coat'), T('صوف فحمي · مقاس 38', 'Charcoal wool · size 38'), fmt_ar(4800),
    T('بنطال بقصة مستقيمة', 'The Column Trouser'), T('مبرد أسود · مقاس 38', 'Black twill · size 38'), fmt_ar(1900),
    T('ملخص الطلب', 'Order summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(6700),
    T('التوصيل', 'Delivery'), fmt_ar(90),
    T('الإجمالي', 'Total due'), fmt_ar(6790),
    T('الانتقال إلى الدفع', 'Proceed to payment'),
    T('دفع تجريبي مصري — لا تُحوَّل أي مبالغ.', 'Egyptian checkout demo · No money moves.'),
    T('الأسعار بالجنيه المصري، والضريبة تُحسب عند الدفع.', 'Listed prices in Egyptian pounds, tax added at checkout.'),
)

PAY = """
<section class="pg-flow">
  <p class="pg-step-k">%s</p>
  <h1>%s</h1>
  <p class="pg-sub">%s</p>
  <a class="pg-back" href="cart.html">%s</a>
  <div class="pg-tabs" role="tablist">
    <button type="button" role="tab" aria-selected="true">%s</button>
    <button type="button" role="tab" aria-selected="false">%s</button>
    <button type="button" role="tab" aria-selected="false">%s</button>
    <button type="button" role="tab" aria-selected="false">Apple / Google Pay</button>
    <button type="button" role="tab" aria-selected="false">%s</button>
  </div>
  <div class="pg-cols">
    <div class="pg-panel">
      <ol class="pg-howto">
        <li>%s</li>
        <li>%s</li>
        <li>%s</li>
      </ol>
      <div class="pg-wallet"><span class="pg-ltr">0100 123 4567</span><button type="button">%s</button></div>
      <button class="pg-attach" type="button">%s</button>
      <p class="pg-note">%s</p>
      <a class="pg-pay" href="receipt.html">%s</a>
    </div>
    <div class="pg-panel pg-sum">
      <h2>%s</h2>
      <div class="pg-row"><span>%s</span><span>%s</span></div>
      <div class="pg-row"><span>%s</span><span>%s</span></div>
      <div class="pg-row total"><span>%s</span><span>%s</span></div>
      <p class="pg-demo">%s<br>%s</p>
    </div>
  </div>
</section>
""" % (
    T('الخطوة 02 / 03', 'STEP 02 / 03'),
    T('اختر طريقة الدفع', 'Choose how to pay'),
    T('اختر الطريقة التي تناسبك، ثم ارفع صورة التحويل إن دفعت من محفظة.',
      'Pick whichever suits you, then upload a screenshot of the transfer if you paid from a wallet.'),
    T('العودة إلى السلة', '← Back to cart'),
    T('فودافون كاش', 'Vodafone Cash'), T('إنستاباي', 'InstaPay'), T('بطاقة', 'Card'), T('الدفع عند الاستلام', 'Cash on delivery'),
    T('افتح تطبيق المحفظة واختر «تحويل إلى رقم».', 'Open the wallet app and choose transfer to a number.'),
    T('أرسل المبلغ إلى الرقم أدناه، واحتفظ بصورة التحويل.', 'Send the amount to the number below and keep the transfer receipt.'),
    T('ارفع الصورة هنا، واضغط «ادفع». يُؤكَّد الطلب يدويًا خلال دقائق.', 'Upload the picture here and press pay. The order is confirmed by hand within minutes.'),
    T('نسخ الرقم', 'Copy number'),
    T('ارفع صورة التحويل', 'Attach sample receipt'),
    T('الدفع لا يتأكد فورًا؛ إن كانت الصورة غير واضحة نتواصل معك على رقم الطلب.', 'Payment is not instant; if the picture is unclear we call the number on your order.'),
    T('ادفع %s' % fmt_ar(6790), 'Pay EGP 6,790'),
    T('ملخص الطلب', 'Order summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(6700),
    T('التوصيل', 'Delivery'), fmt_ar(90),
    T('الإجمالي', 'Total due'), fmt_ar(6790),
    T('دفع تجريبي مصري — لا تُحوَّل أي مبالغ.', 'Egyptian checkout demo · No money moves.'),
    T('الأسعار بالجنيه المصري، والضريبة تُحسب عند الدفع.', 'Listed prices in Egyptian pounds, tax added at checkout.'),
)

RECEIPT = """
<section class="pg-flow">
  <p class="pg-step-k">%s</p>
  <h1>%s</h1>
  <p class="pg-sub">%s</p>
  <div class="pg-cols">
    <div class="pg-panel">
      <div class="pg-line">
        <div class="pg-lph"><img src="img/maison-form-woman-coat-concrete-862e1883.jpg" alt="The Line Coat"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="pg-qty"><span class="pg-ltr">1</span></div>
        </div>
        <div class="pg-amt">%s</div>
      </div>
      <div class="pg-line">
        <div class="pg-lph"><img src="img/maison-form-trousers-detail-35488821.jpg" alt="The Column Trouser"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="pg-qty"><span class="pg-ltr">1</span></div>
        </div>
        <div class="pg-amt">%s</div>
      </div>
    </div>
    <div class="pg-panel pg-sum">
      <h2>%s</h2>
      <div class="pg-row"><span>%s</span><span>%s</span></div>
      <div class="pg-row"><span>%s</span><span>%s</span></div>
      <div class="pg-row total"><span>%s</span><span>%s</span></div>
      <div class="pg-row"><span>%s</span><span class="pg-ltr">#MF-2207</span></div>
      <span class="pg-status"><i></i>%s</span>
      <p class="pg-demo">%s</p>
      <a class="pg-pay" href="index.html">%s</a>
    </div>
  </div>
</section>
""" % (
    T('الخطوة 03 / 03', 'STEP 03 / 03'),
    T('تم استلام طلبك', 'Order received'),
    T('سنرسل رسالة عند تأكيد التحويل، ويُحجز المقاس بعدها حتى موعد القياس.',
      'We text you when the transfer clears, and your size is held until the fitting.'),
    T('معطف بقصة نظيفة', 'The Line Coat'), T('صوف فحمي · مقاس 38', 'Charcoal wool · size 38'), fmt_ar(4800),
    T('بنطال بقصة مستقيمة', 'The Column Trouser'), T('مبرد أسود · مقاس 38', 'Black twill · size 38'), fmt_ar(1900),
    T('ملخص الطلب', 'Order summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(6700),
    T('التوصيل', 'Delivery'), fmt_ar(90),
    T('الإجمالي', 'Total due'), fmt_ar(6790),
    T('رقم الطلب', 'Order number'), T('قيد التأكيد', 'Pending confirmation'),
    T('سنرسل رسالة عند تأكيد التحويل، ويُحجز المقاس بعدها.', 'We text you when the transfer clears, and the size is held after that.'),
    T('العودة إلى الرئيسية', 'Back to the site'),
)

CFG = dict(
    slug='maison-form',
    vars=VARS,
    pagebar=PAGEBAR,
    step_ar=('السلة', 'الدفع', 'الإيصال'), step_en=('Cart', 'Payment', 'Receipt'),
    checkout_nav=(r'<nav class="nav">.*?</nav>', '%s'),
    navmap=[('href="#top"', 'href="index.html"'),
            ('href="#collection"', 'href="catalog.html"'),
            ('href="#line-coat"', 'href="details.html"'),
            ('href="#contact"', 'href="about.html"')],
    shop='catalog.html', detail='details.html', about='about.html',
    shop_title=('ميزون فورم — المجموعة', 'MAISON FORM — The collection'),
    detail_title=('ميزون فورم — معطف بقصة نظيفة', 'MAISON FORM — The Line Coat'),
    about_title=('ميزون فورم — من نحن والتواصل', 'MAISON FORM — About & contact'),
    cart_title=('ميزون فورم — السلة', 'MAISON FORM — Your cart'),
    pay_title=('ميزون فورم — الدفع', 'MAISON FORM — Payment'),
    receipt_title=('ميزون فورم — الإيصال', 'MAISON FORM — Receipt'),
    shop_body=CATALOG, detail_body=DETAILS, about_body=ABOUT,
    cart_body=CART, pay_body=PAY, receipt_body=RECEIPT,
)

if __name__ == '__main__':
    run(CFG)
