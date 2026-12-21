# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pages_gen import T, run
from money import price, fmt_ar

VARS = """
  --pg-ink:#F3F7F1; --pg-bg:#151719; --pg-card:#1B1E1C; --pg-soft:#202321; --pg-line:#303431;
  --pg-accent:#D2FF48; --pg-on-accent:#151719; --pg-muted:#B8C0B9;
  --pg-display:var(--family-display); --pg-ui:var(--family-ui);
  --pg-radius:0px; --pg-radius-btn:0px;
  --pg-bar:#101211; --pg-barline:#303431; --pg-bartext:#F3F7F1;
"""

PAGEBAR = """  <a href="index.html"><span data-ar="الرئيسية" data-en="Home">الرئيسية</span></a>
  <a href="catalog.html"><span data-ar="الحصص" data-en="Catalog">الحصص</span></a>
  <a href="details.html"><span data-ar="الحصة" data-en="Session">الحصة</span></a>
  <a href="about.html"><span data-ar="الاستوديو" data-en="About">الاستوديو</span></a>
  <a href="cart.html"><span data-ar="السلة" data-en="Cart">السلة</span></a>
"""

def card(img, alt, tag_ar, tag_en, name_ar, name_en, pr, desc_ar, desc_en, link, go_ar='تفاصيل الحصة ←', go_en='Session details →'):
    return """
    <article class="card">
      <div class="ph"><img src="img/%s" alt="%s"></div>
      <div class="body">
        <p class="tag">%s</p>
        <div class="row"><h2>%s</h2><span class="price">%s</span></div>
        <p>%s</p>
        <a class="go" href="%s">%s</a>
      </div>
    </article>""" % (img, alt, T(tag_ar, tag_en), T(name_ar, name_en), price(pr), T(desc_ar, desc_en), link, T(go_ar, go_en))

CATALOG = """
<section class="sheet">
  <p class="kicker">%s</p>
  <h1>%s</h1>
  <p class="lead">%s</p>
  <div class="cards">%s
  </div>
  <ul class="facts" style="margin-top:44px">
    <li><span>%s</span><span>%s</span></li>
    <li><span>%s</span><span>%s</span></li>
    <li><span>%s</span><span>%s</span></li>
    <li><span>%s</span><span>%s</span></li>
    <li><span>%s</span><span>%s</span></li>
    <li><span>%s</span><span>%s</span></li>
  </ul>
</section>
""" % (
    T('جدول الأسبوع', 'The week at the lab'),
    T('الحصص المتاحة.', 'Sessions on the board.'),
    T('ثلاثة مسارات، واثنا عشر رياضيًا كحد أقصى في الحصة، ومدرب واحد لكل ستة. الأسعار بالجنيه المصري، والضريبة تُحسب عند الدفع.',
      'Three tracks, twelve athletes at most in a session, and one coach for every six. Prices in Egyptian pounds, tax added at checkout.'),
    card('pulse-lab-gym-interior-cb5f8a8b.jpg', 'The main training floor under green strip lighting',
         'مسار / 01', 'Track / 01', 'القوة', 'Strength', 300,
         'تمارين مركبة وتدرّج أسبوعي مع مدرب على الأرض.', 'Compound lifts with a weekly progression, coached on the floor.', 'details.html')
  + card('pulse-lab-group-class-bikes-326b7d17.jpg', 'A coached interval class on bikes and rowers',
         'مسار / 02', 'Track / 02', 'التحمّل', 'Engine', 300,
         'فواصل محسوبة على الدراجة والصاج، بقياس مباشر للنبض.', 'Timed intervals on the bike and sled, measured live.', 'details.html')
  + card('pulse-lab-treatment-room-47e17a6a.jpg', 'The training floor cleared for mobility and recovery work',
         'مسار / 03', 'Track / 03', 'الاستشفاء', 'Reset', 300,
         'حركة وتمارين تنفس واستشفاء مقصود بعد الحصة.', 'Mobility, breathwork and deliberate recovery after the session.', 'details.html'),
    T('الأحد', 'Sunday'), T('قوة — 07:00', 'Strength — 07:00'),
    T('الاثنين', 'Monday'), T('تحمّل — 18:30', 'Engine — 18:30'),
    T('الثلاثاء', 'Tuesday'), T('استشفاء — 07:00', 'Reset — 07:00'),
    T('الأربعاء', 'Wednesday'), T('قوة — 18:30', 'Strength — 18:30'),
    T('الخميس', 'Thursday'), T('تحمّل — 07:00', 'Engine — 07:00'),
    T('الجمعة', 'Friday'), T('استشفاء — 09:00', 'Reset — 09:00'),
)

DETAILS = """
<section class="sheet">
  <p class="kicker">%s</p>
  <div class="detail">
    <div class="shot"><img src="img/pulse-lab-sled-push-4c07f2b0.jpg" alt="An athlete driving a loaded sled down the gym floor"></div>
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
      <a class="ghost" href="catalog.html">%s</a>
    </div>
  </div>
</section>
""" % (
    T('حصة من الجدول', 'A session from the board'),
    T('حصة القوة', 'The strength session'),
    price(300),
    T('خمس وأربعون دقيقة على أرض التدريب: إحماء موجّه، ثم تمرين مركّب رئيسي، ثم عمل مساعد يستهدف ما يحتاجه جسمك. يُسجَّل الحمل في كل حصة، ويُعدَّل الأسبوع التالي على أساسه.',
      'Forty-five minutes on the training floor: a guided warm-up, one main compound lift, then accessory work aimed at what your body needs. Load is logged every session and the following week is built from it.'),
    T('45 دقيقة', '45 minutes'), T('مدرب على الأرض', 'Coach on the floor'), T('حمل مسجَّل', 'Load logged'),
    T('المستوى', 'Level'), T('مبتدئ إلى متقدم', 'Beginner to advanced'),
    T('الحد الأقصى', 'Class size'), T('12 رياضيًا', '12 athletes'),
    T('الأدوات', 'Equipment'), T('بار، أثقال، وصاج', 'Bar, plates and sled'),
    T('احجز الحصة', 'Book a session'),
    T('العودة إلى الجدول', 'Back to the board'),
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
    T('الاستوديو والتواصل', 'The studio & contact'),
    T('أرض تدريب واحدة، وثلاثة مسارات.', 'One floor, three tracks.'),
    T('بولس لاب استوديو أداء في بروكلين. نعمل بحصص محدودة العدد وقياس واضح، لأن التقدّم يحتاج رقمًا يُتابَع لا شعورًا يُوصَف.',
      'Pulse Lab is a performance studio in Brooklyn. We run capped sessions with clear measurement, because progress needs a number to follow, not a feeling to describe.'),
    T('أرض التدريب', 'The floor'),
    T('قاعة واحدة بمساحة مفتوحة، وأثقال حرة، ودراجات، وصاج للدفع. لا مرايا على الجدران: المدرب ينظر إلى الحركة نفسها، والرياضي ينظر إلى الرقم.',
      'One open room with free weights, bikes and a push sled. There are no mirrors on the walls: the coach watches the movement itself, and the athlete watches the number.'),
    T('الحصص تعمل بجدول ثابت أسبوعيًا، ويُفتح الحجز قبل كل حصة بأربعة عشر يومًا.',
      'Sessions run on a fixed weekly board, and booking opens fourteen days before each session.'),
    T('مبادئ التدريب', 'Coaching principles'),
    T('نقيس قبل أن نزيد، ونشرح سبب كل تمرين، وننهي الحصة في وقتها. من يتأخر عن الإحماء ينتظر الحصة التالية.',
      'We measure before we add load, explain the reason for every drill, and finish on time. Anyone who misses the warm-up waits for the next session.'),
    T('الموقع', 'Where'), T('64 وايث أفينيو، بروكلين', '64 Wythe Ave, Brooklyn'),
    T('المواعيد', 'Hours'), T('يوميًا 6–21', 'Daily 6–21'),
    T('الحجز', 'Booking'), T('يُفتح قبل 14 يومًا', 'Opens 14 days ahead'),
)

CART = """
<section class="flow">
  <p class="step-k">%s</p>
  <h1>%s</h1>
  <p class="sub">%s</p>
  <div class="cols">
    <div class="panel">
      <div class="line">
        <div class="ph"><img src="img/pulse-lab-sled-push-4c07f2b0.jpg" alt="The strength session"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="qty"><button type="button" aria-label="minus">−</button><span class="ltr">1</span><button type="button" aria-label="plus">+</button></div>
        </div>
        <div class="amt">%s</div>
      </div>
      <div class="line">
        <div class="ph"><img src="img/pulse-lab-treatment-room-47e17a6a.jpg" alt="The reset session"></div>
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
    T('الحجز يُثبَّت بعد تأكيد الدفع، ويُفتح قبل الحصة بأربعة عشر يومًا.',
      'Your place is held once payment clears, and booking opens fourteen days before the session.'),
    T('حصة القوة', 'Strength session'), T('أربعاء — 18:30', 'Wednesday — 18:30'), fmt_ar(300),
    T('خطة تدريب شهرية', 'Monthly training plan'), T('تُراجع كل أربعة أسابيع', 'Reviewed every four weeks'), fmt_ar(850),
    T('ملخص الطلب', 'Order summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(1150),
    T('التوصيل', 'Delivery'), fmt_ar(0),
    T('الإجمالي', 'Total due'), fmt_ar(1150),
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
    T('الدفع لا يتأكد فورًا؛ إن كانت الصورة غير واضحة نتواصل معك على رقم الطلب.', 'Payment is not instant; if the picture is unclear we call the number on your order.'),
    T('ادفع %s' % fmt_ar(1150), 'Pay EGP 1,150'),
    T('ملخص الطلب', 'Order summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(1150),
    T('التوصيل', 'Delivery'), fmt_ar(0),
    T('الإجمالي', 'Total due'), fmt_ar(1150),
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
        <div class="ph"><img src="img/pulse-lab-sled-push-4c07f2b0.jpg" alt="The strength session"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="qty"><span class="ltr">1</span></div>
        </div>
        <div class="amt">%s</div>
      </div>
      <div class="line">
        <div class="ph"><img src="img/pulse-lab-treatment-room-47e17a6a.jpg" alt="The reset session"></div>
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
      <div class="row"><span>%s</span><span class="ltr">#PL-4412</span></div>
      <span class="status"><i></i>%s</span>
      <p class="demo">%s</p>
      <a class="pay-btn" href="index.html">%s</a>
    </div>
  </div>
</section>
""" % (
    T('الخطوة 03 / 03', 'STEP 03 / 03'),
    T('تم استلام طلبك', 'Order received'),
    T('سنرسل رسالة عند تأكيد التحويل، ويُثبَّت الحجز في الحصة بعدها.',
      'We text you when the transfer clears, and your place in the session is held after that.'),
    T('حصة القوة', 'Strength session'), T('أربعاء — 18:30', 'Wednesday — 18:30'), fmt_ar(300),
    T('خطة تدريب شهرية', 'Monthly training plan'), T('تُراجع كل أربعة أسابيع', 'Reviewed every four weeks'), fmt_ar(850),
    T('ملخص الطلب', 'Order summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(1150),
    T('التوصيل', 'Delivery'), fmt_ar(0),
    T('الإجمالي', 'Total due'), fmt_ar(1150),
    T('رقم الطلب', 'Order number'), T('قيد التأكيد', 'Pending confirmation'),
    T('سنرسل رسالة عند تأكيد التحويل، ويُثبَّت الحجز بعدها.', 'We text you when the transfer clears, and the place is held after that.'),
    T('العودة إلى الرئيسية', 'Back to the site'),
)


EXTRA_CSS = """
  /* the home page styles .card as a fixed-height track tile; the generated pages need a real card */
  html body .sheet .cards .card{height:auto;padding:0;display:flex;flex-direction:column}
  html body .sheet .cards .card .ph{aspect-ratio:4/3;min-height:0}
  /* .cta is the home page lime band; here it is a button */
  html body .sheet .cta{display:inline-flex;align-items:center;gap:10px;width:auto;height:auto;min-height:0;
    padding:14px 24px;background:var(--pg-accent);color:var(--pg-on-accent);justify-content:center}
  html body .sheet .cta h2{display:none}
  /* the home page styles .shot as the hero figure with negative margins; the detail page needs a plain square */
  html body .sheet .detail .shot{margin:0;height:auto;aspect-ratio:1/1;overflow:hidden}
  html body .sheet .cards .card .tag{font-family:var(--pg-ui);font-weight:600;font-size:11px;letter-spacing:.14em;
    text-transform:uppercase;color:var(--pg-accent);margin:0 0 8px}
  html body .sheet .cards .card .row{flex-wrap:nowrap;align-items:baseline}
  html body .sheet .cards .card h2{white-space:nowrap;font-size:24px}
"""

CFG = dict(
    slug='pulse-lab',
    extra_css=EXTRA_CSS,
    vars=VARS,
    pagebar=PAGEBAR,
    step_ar=('السلة', 'الدفع', 'الإيصال'), step_en=('Cart', 'Payment', 'Receipt'),
    checkout_nav=(r'<nav class="nav">.*?</nav>', '%s'),
    navmap=[('href="#top"', 'href="index.html"'),
            ('href="#tracks"', 'href="catalog.html"'),
            ('href="#schedule"', 'href="catalog.html"'),
            ('href="#timetable"', 'href="catalog.html"'),
            ('href="#studio"', 'href="about.html"'),
            ('href="#find"', 'href="catalog.html"')],
    shop='catalog.html', detail='details.html', about='about.html',
    shop_title=('بولس لاب — الحصص', 'PULSE LAB — Sessions'),
    detail_title=('بولس لاب — حصة القوة', 'PULSE LAB — The strength session'),
    about_title=('بولس لاب — الاستوديو والتواصل', 'PULSE LAB — The studio & contact'),
    cart_title=('بولس لاب — السلة', 'PULSE LAB — Your cart'),
    pay_title=('بولس لاب — الدفع', 'PULSE LAB — Payment'),
    receipt_title=('بولس لاب — الإيصال', 'PULSE LAB — Receipt'),
    shop_body=CATALOG, detail_body=DETAILS, about_body=ABOUT,
    cart_body=CART, pay_body=PAY, receipt_body=RECEIPT,
)

if __name__ == '__main__':
    run(CFG)
