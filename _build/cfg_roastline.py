# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pages_gen import T, run
from money import price, fmt_ar

VARS = """
  --pg-ink:#2A1A12; --pg-bg:#FFF5E5; --pg-card:#FAEFDB; --pg-soft:#F2E4CC; --pg-line:#DCCDB6;
  --pg-accent:#833D29; --pg-on-accent:#FFF5E5; --pg-muted:#603C2C;
  --pg-display:var(--family-display); --pg-ui:var(--family-ui);
  --pg-radius:2px; --pg-radius-btn:2px;
  --pg-bar:#321E16; --pg-barline:#321E16; --pg-bartext:#FFF5E5;
"""

PAGEBAR = """  <a href="index.html"><span data-ar="الرئيسية" data-en="Home">الرئيسية</span></a>
  <a href="menu.html"><span data-ar="القائمة" data-en="Menu">القائمة</span></a>
  <a href="item.html"><span data-ar="الصنف" data-en="Item detail">الصنف</span></a>
  <a href="about.html"><span data-ar="من نحن" data-en="About">من نحن</span></a>
  <a href="cart.html"><span data-ar="السلة" data-en="Cart">السلة</span></a>
"""

def card(img, alt, name_ar, name_en, pr, desc_ar, desc_en, link):
    return """
    <article class="card">
      <div class="ph"><img src="img/%s" alt="%s"></div>
      <div class="body">
        <div class="row"><h2>%s</h2><span class="price">%s</span></div>
        <p>%s</p>
        <a class="go" href="%s">%s</a>
      </div>
    </article>""" % (img, alt, T(name_ar, name_en), price(pr), T(desc_ar, desc_en), link,
                     T('تفاصيل الصنف ←', 'Item details →'))

MENU = """
<section class="sheet">
  <p class="kicker">%s</p>
  <h1>%s</h1>
  <p class="lead">%s</p>
  <div class="cards">%s
  </div>
</section>
""" % (
    T('من المنضدة', 'From the counter'),
    T('ثلاثية اليوم.', 'Today in three.'),
    T('تُحمَّص القهوة على دفعات صغيرة كل أسبوع، وتُخبز المعجنات في الصباح نفسه. الأسعار بالجنيه المصري، والضريبة تُحسب عند الدفع.',
      'Coffee is roasted in small batches every week and the pastry is baked the same morning. Prices in Egyptian pounds, tax added at checkout.'),
    card('roastline-flat-white-coffee-b54c5f60.jpg', 'A flat white on the counter',
         'فلات وايت', 'Flat white', 95,
         'قهوة محمّصة عندنا، وحليب مبخّر بقوام ناعم.', 'Our own roast, with softly steamed milk.', 'item.html')
  + card('roastline-croissant-closeup-9d4f5919.jpg', 'A butter croissant up close',
         'كرواسون بالزبدة', 'Butter croissant', 140,
         'طبقات مورّقة، تُخبز كل صباح قبل السابعة.', 'Laminated layers, baked every morning before seven.', 'item.html')
  + card('roastline-croissant-board-coffee-1a0ed7ad.jpg', 'Croissants on a wooden board with coffee',
         'خبز بالشوكولاتة الداكنة', 'Dark chocolate bread', 180,
         'عجين مخمّر مع شوكولاتة داكنة، ويُقدَّم دافئًا.', 'Leavened dough with dark chocolate, served warm.', 'item.html')
)

ITEM = """
<section class="sheet">
  <p class="kicker">%s</p>
  <div class="detail">
    <div class="shot"><img src="img/roastline-croissant-closeup-9d4f5919.jpg" alt="A butter croissant up close"></div>
    <div>
      <h2>%s</h2>
      <div class="money">%s</div>
      <p>%s</p>
      <ul class="chips"><li>%s</li><li>%s</li><li>%s</li></ul>
      <ul class="facts">
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
      </ul>
      <a class="cta" href="cart.html">%s</a>
      <a class="ghost" href="menu.html">%s</a>
    </div>
  </div>
</section>
""" % (
    T('صنف من القائمة', 'An item from the menu'),
    T('كرواسون بالزبدة', 'Butter croissant'),
    price(140),
    T('عجين مورّق بثلاث طيّات، زبدة بنسبة كاملة، وتخمير بطيء في البراد لليلة كاملة. يُخبز كل صباح قبل السابعة، ويُقدَّم دافئًا على المنضدة أو مع القهوة.',
      'Laminated dough with three folds, full butter, and a slow overnight proof in the cold room. Baked every morning before seven, served warm at the counter or with coffee.'),
    T('زبدة كاملة', 'Full butter'), T('تخمير ليلي', 'Overnight proof'), T('مخبوز صباحًا', 'Baked in the morning'),
    T('الحجم', 'Size'), T('90 جرامًا', '90 grams'),
    T('وقت الخبز', 'Baking'), T('قبل السابعة صباحًا', 'Before 7 am'),
    T('يقدَّم', 'Served'), T('دافئًا على المنضدة', 'Warm at the counter'),
    T('أضف إلى السلة', 'Add to cart'),
    T('العودة إلى القائمة', 'Back to the menu'),
)

ABOUT = """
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
""" % (
    T('من نحن والتواصل', 'About & contact'),
    T('محصول صغير، وأفران لا تهدأ.', 'A small roastery, and ovens that do not rest.'),
    T('بدأ روستلاين في بروكلين سنة 2016 بمحمصة صغيرة على رفّ واحد. اليوم نحمّص على دفعات صغيرة كل أسبوع، ونخبز المعجنات في المكان نفسه قبل الفتح.',
      'Roastline began in Brooklyn in 2016 with a small roaster on a single shelf. Today we roast in small batches every week and bake the pastry in the same room before we open.'),
    T('التحميص', 'The roast'),
    T('نشتري المحصول من مزارعين نعرفهم، ونحمّص كل أسبوع على دفعات لا تزيد عن اثني عشر كيلوغرامًا، ونكتب تاريخ التحميص على الكيس.',
      'We buy from farmers we know, roast every week in batches of no more than twelve kilos, and print the roast date on the bag.'),
    T('المعجنات تُخبز صباحًا، وما يتبقى آخر النهار يُخصَّص للمخبوزات المالحة في اليوم التالي. المنضدة مفتوحة من السابعة حتى الرابعة.',
      'Pastry is baked in the morning, and what is left at the end of the day goes into the next day savoury bakes. The counter is open from seven until four.'),
    T('تواصل معنا', 'Get in touch'),
    T('للاستفسار عن القهوة أو طلبات الكافيه، راسلنا وسنرد في يوم العمل نفسه. الاستلام من المنضدة متاح كل يوم.',
      'For anything about the coffee or cafe orders, write to us and we answer the same working day. Pickup at the counter is available every day.'),
    T('المنضدة', 'The counter'), T('بروكلين، نيويورك', 'Brooklyn, New York'),
    T('المواعيد', 'Hours'), T('يوميًا 7–4', 'Daily 7–4'),
    T('التحميص', 'Roasting'), T('دفعات أسبوعية', 'Weekly batches'),
)

CART = """
<section class="flow">
  <p class="step-k">%s</p>
  <h1>%s</h1>
  <p class="sub">%s</p>
  <div class="cols">
    <div class="panel">
      <div class="line">
        <div class="ph"><img src="img/roastline-croissant-closeup-9d4f5919.jpg" alt="Butter croissant"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="qty"><button type="button" aria-label="minus">−</button><span class="ltr">1</span><button type="button" aria-label="plus">+</button></div>
        </div>
        <div class="amt">%s</div>
      </div>
      <div class="line">
        <div class="ph"><img src="img/roastline-flat-white-coffee-b54c5f60.jpg" alt="Flat white"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="qty"><button type="button" aria-label="minus">−</button><span class="ltr">1</span><button type="button" aria-label="plus">+</button></div>
        </div>
        <div class="amt">%s</div>
      </div>
    </div>
    <div class="panel sum">
      <h2>%s</h2>
      <div class="row"><span>%s</span><span>%s</span></div>
      <div class="row"><span>%s</span><span>%s</span></div>
      <div class="row total"><span>%s</span><span>%s</span></div>
      <a class="pay-btn" href="payment.html">%s</a>
      <p class="demo">%s<br>%s</p>
    </div>
  </div>
</section>
""" % (
    T('الخطوة 01 / 03', 'STEP 01 / 03'),
    T('طلبك', 'Your order'),
    T('الاستلام من المنضدة يوميًا من السابعة صباحًا حتى الرابعة.',
      'Pickup at the counter daily from seven in the morning until four.'),
    T('كرواسون بالزبدة', 'Butter croissant'), T('مخبوز هذا الصباح', 'Baked this morning'), fmt_ar(140),
    T('فلات وايت', 'Flat white'), T('قهوة محمّصة عندنا', 'Our own roast'), fmt_ar(95),
    T('ملخص الطلب', 'Order summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(235),
    T('التوصيل', 'Delivery'), fmt_ar(40),
    T('الإجمالي', 'Total due'), fmt_ar(275),
    T('الانتقال إلى الدفع', 'Proceed to payment'),
    T('دفع تجريبي مصري — لا تُحوَّل أي مبالغ.', 'Egyptian checkout demo · No money moves.'),
    T('الأسعار بالجنيه المصري، والضريبة تُحسب عند الدفع.', 'Listed prices in Egyptian pounds, tax added at checkout.'),
)

PAY = """
<section class="flow">
  <p class="step-k">%s</p>
  <h1>%s</h1>
  <p class="sub">%s</p>
  <a class="back" href="cart.html">%s</a>
  <div class="tabs" role="tablist">
    <button type="button" role="tab" aria-selected="true">%s</button>
    <button type="button" role="tab" aria-selected="false">%s</button>
    <button type="button" role="tab" aria-selected="false">%s</button>
    <button type="button" role="tab" aria-selected="false">Apple / Google Pay</button>
    <button type="button" role="tab" aria-selected="false">%s</button>
  </div>
  <div class="cols">
    <div class="panel">
      <ol class="howto">
        <li>%s</li>
        <li>%s</li>
        <li>%s</li>
      </ol>
      <div class="wallet"><span class="ltr">0100 123 4567</span><button type="button">%s</button></div>
      <button class="attach" type="button">%s</button>
      <p class="note">%s</p>
      <a class="pay-btn" href="receipt.html">%s</a>
    </div>
    <div class="panel sum">
      <h2>%s</h2>
      <div class="row"><span>%s</span><span>%s</span></div>
      <div class="row"><span>%s</span><span>%s</span></div>
      <div class="row total"><span>%s</span><span>%s</span></div>
      <p class="demo">%s<br>%s</p>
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
    T('الدفع لا يتأكد فورًا؛ إن كانت الصورة غير واضحة نتواصل معك على رقمك.', 'Payment is not instant; if the picture is unclear we call the number on your order.'),
    T('ادفع %s' % fmt_ar(275), 'Pay EGP 275'),
    T('ملخص الطلب', 'Order summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(235),
    T('التوصيل', 'Delivery'), fmt_ar(40),
    T('الإجمالي', 'Total due'), fmt_ar(275),
    T('دفع تجريبي مصري — لا تُحوَّل أي مبالغ.', 'Egyptian checkout demo · No money moves.'),
    T('الأسعار بالجنيه المصري، والضريبة تُحسب عند الدفع.', 'Listed prices in Egyptian pounds, tax added at checkout.'),
)

RECEIPT = """
<section class="flow">
  <p class="step-k">%s</p>
  <h1>%s</h1>
  <p class="sub">%s</p>
  <div class="cols">
    <div class="panel">
      <div class="line">
        <div class="ph"><img src="img/roastline-croissant-closeup-9d4f5919.jpg" alt="Butter croissant"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="qty"><span class="ltr">1</span></div>
        </div>
        <div class="amt">%s</div>
      </div>
      <div class="line">
        <div class="ph"><img src="img/roastline-flat-white-coffee-b54c5f60.jpg" alt="Flat white"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="qty"><span class="ltr">1</span></div>
        </div>
        <div class="amt">%s</div>
      </div>
    </div>
    <div class="panel sum">
      <h2>%s</h2>
      <div class="row"><span>%s</span><span>%s</span></div>
      <div class="row"><span>%s</span><span>%s</span></div>
      <div class="row total"><span>%s</span><span>%s</span></div>
      <div class="row"><span>%s</span><span class="ltr">#RL-7719</span></div>
      <span class="status"><i></i>%s</span>
      <p class="demo">%s</p>
      <a class="pay-btn" href="index.html">%s</a>
    </div>
  </div>
</section>
""" % (
    T('الخطوة 03 / 03', 'STEP 03 / 03'),
    T('تم استلام طلبك', 'Order received'),
    T('سنرسل رسالة عند تأكيد التحويل، ويُجهَّز الطلب بعدها للاستلام من المنضدة.',
      'We text you when the transfer clears, and the order is prepared for pickup at the counter.'),
    T('كرواسون بالزبدة', 'Butter croissant'), T('مخبوز هذا الصباح', 'Baked this morning'), fmt_ar(140),
    T('فلات وايت', 'Flat white'), T('قهوة محمّصة عندنا', 'Our own roast'), fmt_ar(95),
    T('ملخص الطلب', 'Order summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(235),
    T('التوصيل', 'Delivery'), fmt_ar(40),
    T('الإجمالي', 'Total due'), fmt_ar(275),
    T('رقم الطلب', 'Order number'), T('قيد التأكيد', 'Pending confirmation'),
    T('سنرسل رسالة عند تأكيد التحويل، ويُجهَّز الطلب بعدها.', 'We text you when the transfer clears, and the order is prepared after that.'),
    T('العودة إلى الرئيسية', 'Back to the site'),
)

CFG = dict(
    slug='roastline',
    vars=VARS,
    pagebar=PAGEBAR,
    step_ar=('السلة', 'الدفع', 'الإيصال'), step_en=('Cart', 'Payment', 'Receipt'),
    checkout_nav=(r'<nav class="nav">.*?</nav>', '%s'),
    navmap=[('href="#" aria-current="page"', 'href="index.html" aria-current="page"'),
            ('href="#counter"', 'href="menu.html"'),
            ('href="#contact"', 'href="about.html"')],
    shop='menu.html', detail='item.html', about='about.html',
    shop_title=('روستلاين — القائمة', 'ROASTLINE — Menu'),
    detail_title=('روستلاين — كرواسون بالزبدة', 'ROASTLINE — Butter croissant'),
    about_title=('روستلاين — من نحن والتواصل', 'ROASTLINE — About & contact'),
    cart_title=('روستلاين — السلة', 'ROASTLINE — Your cart'),
    pay_title=('روستلاين — الدفع', 'ROASTLINE — Payment'),
    receipt_title=('روستلاين — الإيصال', 'ROASTLINE — Receipt'),
    shop_body=MENU, detail_body=ITEM, about_body=ABOUT,
    cart_body=CART, pay_body=PAY, receipt_body=RECEIPT,
)

if __name__ == '__main__':
    run(CFG)
