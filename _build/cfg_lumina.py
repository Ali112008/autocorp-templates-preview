# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pages_gen import T, run
from money import price, fmt_ar, fmt_en

VARS = """
  --pg-ink:#15333F; --pg-bg:#F6F9FC; --pg-card:#FFFFFF; --pg-soft:#E3EFF9; --pg-line:#DCE7EE;
  --pg-accent:#125A55; --pg-on-accent:#FFFFFF; --pg-muted:#49616B;
  --pg-display:var(--serif); --pg-ui:var(--ui);
  --pg-radius:14px; --pg-radius-btn:10px;
  --pg-bar:#133C40; --pg-barline:#133C40; --pg-bartext:#F6F9FC;
"""

PAGEBAR = """  <a href="index.html"><span data-ar="الرئيسية" data-en="Home">الرئيسية</span></a>
  <a href="services.html"><span data-ar="خدمات الرعاية" data-en="Care services">خدمات الرعاية</span></a>
  <a href="visit.html"><span data-ar="تفاصيل الخدمة" data-en="Service detail">تفاصيل الخدمة</span></a>
  <a href="about.html"><span data-ar="من نحن" data-en="About">من نحن</span></a>
  <a href="cart.html"><span data-ar="الحجز" data-en="Cart">الحجز</span></a>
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
                     T('شوف الخدمة ←', 'See the service →'))

SERVICES = """
<section class="sheet">
  <p class="kicker">%s</p>
  <h1>%s</h1>
  <p class="lead">%s</p>
  <div class="cards">%s
  </div>
</section>
""" % (
    T('خدمات الرعاية', 'Care services'),
    T('الرعاية التي تحتاجها، في مكان واحد.', 'The care you need, in one place.'),
    T('رعاية أولية وطب أسنان تحت سقف واحد. لكل زيارة وقتها المحدد، ويستمع الفريق إليك قبل أن يكتب أي شيء. الأسعار بالجنيه المصري.',
      'Primary care and dentistry under one roof. Every visit gets its own slot, and the team listens before writing anything down. Prices in Egyptian pounds.'),
    card('lumina-care-consultation-two-people-9d635ebc.jpg', 'A consultation between a patient and a doctor',
         'زيارة رعاية أولية', 'Primary care visit', 450,
         'فحص كامل، ومراجعة للتحاليل، وخطة واضحة للخطوة التالية.', 'A full check, a review of your results, and a clear next step.', 'visit.html')
  + card('lumina-care-treatment-room-6fedffec.jpg', 'A clean dental treatment room',
         'فحص أسنان', 'Dental check', 300,
         'فحص لطيف، وتنظيف، وخطة لابتسامة أكثر صحة.', 'A gentle check, a clean, and a plan for a healthier smile.', 'visit.html')
  + card('lumina-care-clinical-team-8510dce8.jpg', 'The clinical team in the corridor',
         'متابعة بعد العلاج', 'Follow-up visit', 700,
         'متابعة مع الطبيب نفسه بعد أسبوعين، وتقرير مكتوب.', 'A follow-up with the same doctor after two weeks, with a written note.', 'visit.html')
)

DETAIL = """
<section class="sheet">
  <p class="kicker">%s</p>
  <div class="detail">
    <div class="shot"><img src="img/lumina-care-consultation-two-people-9d635ebc.jpg" alt="A primary care consultation"></div>
    <div>
      <h2>%s</h2>
      <div class="money">%s</div>
      <p>%s</p>
      <ul class="chips"><li>%s</li><li>%s</li><li>%s</li></ul>
      <ul class="facts">
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
      </ul>
      <a class="cta" href="cart.html">%s</a>
      <a class="ghost" href="services.html">%s</a>
    </div>
  </div>
</section>
""" % (
    T('من خدمات الرعاية', 'From the care services'),
    T('زيارة رعاية أولية', 'Primary care visit'),
    price(450),
    T('زيارة مدتها 40 دقيقة مع طبيب أسرة. نقيس الضغط والسكر، ونراجع التحاليل إن كانت معك، ونكتب خطة واضحة للخطوة التالية، سواء كانت تحليلًا أو متابعة أو تحويلًا إلى طبيب آخر. إن احتجت شهادة للمدرسة أو العمل نكتبها في الزيارة نفسها.',
      'A 40-minute visit with a family doctor. We take blood pressure and sugar, go through any results you bring, and write a clear next step, whether that is a test, a follow-up or a referral. If you need a note for school or work, we write it in the same visit.'),
    T('40 دقيقة', '40 minutes'), T('دكتور أسرة', 'Family doctor'), T('تحاليل', 'Results review'),
    T('المدة', 'Length'), T('40 دقيقة', '40 minutes'),
    T('التحاليل', 'Results'), T('تُراجع معك في الزيارة', 'Reviewed in the visit'),
    T('الشهادة', 'Note'), T('تُكتب في الزيارة نفسها', 'Written in the same visit'),
    T('الحجز', 'Booking'), T('بموعد مسبق', 'By appointment'),
    T('احجز الزيارة', 'Book the visit'),
    T('العودة إلى الخدمات', 'Back to the services'),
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
    T('عيادة صغيرة، ومواعيد بلا تخمين.', 'A small clinic, and appointments you can count on.'),
    T('لومينا كير عيادة في بورتلاند تجمع الرعاية الأولية وطب الأسنان في مكان واحد. نحجز عددًا محدودًا من الزيارات كل يوم ليأخذ كل زيارة وقته، دون انتظار على الكرسي.',
      'Lumina Care is a clinic in Portland with primary care and dentistry in the same building. We book a limited number of visits a day so every visit gets its time, and nobody waits on a chair.'),
    T('كيف نعمل', 'How we work'),
    T('قبل الزيارة نرسل استمارة قصيرة تُملأ في المنزل، ثم تقابل الطبيب في موعدك بالضبط. تصل النتيجة والخطة التالية إلى بريدك في اليوم نفسه.',
      'Before the visit we send a short form to fill in at home; then you see the doctor exactly at your time. The result and the next step reach your email the same day.'),
    T('إن احتجت زيارة عاجلة، اتصل بنا صباحًا ونحاول الحجز في اليوم نفسه. الاستشارة الأولى على الهاتف مجانية.',
      'If you need a visit urgently, call us early in the morning and we try to fit you in the same day. The first phone consultation is free.'),
    T('تواصل معنا', 'Get in touch'),
    T('العيادة مفتوحة من الاثنين إلى الجمعة. لأي سؤال عن زيارة أو تأمين، اتصل بنا ونرد في يوم العمل نفسه.',
      'The clinic is open Monday to Friday. For anything about a visit or insurance, call us and we answer the same working day.'),
    T('العنوان', 'Address'), T('72 ويلو لين، بورتلاند', '72 Willow Lane, Portland'),
    T('المواعيد', 'Hours'), T('الاثنين–الجمعة 8–6', 'Monday–Friday 8–6'),
    T('التليفون', 'Phone'), T('من 8 صباحًا', 'From 8 in the morning'),
)

CART = """
<section class="flow">
  <p class="step-k">%s</p>
  <h1>%s</h1>
  <p class="sub">%s</p>
  <div class="cols">
    <div class="panel">
      <div class="line">
        <div class="ph"><img src="img/lumina-care-consultation-two-people-9d635ebc.jpg" alt="Primary care visit"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="qty"><button type="button" aria-label="minus">−</button><span class="ltr">1</span><button type="button" aria-label="plus">+</button></div>
        </div>
        <div class="amt">%s</div>
      </div>
      <div class="line">
        <div class="ph"><img src="img/lumina-care-treatment-room-6fedffec.jpg" alt="Dental check"></div>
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
    T('حجزك', 'Your booking'),
    T('نؤكد الموعد هاتفيًا قبل الزيارة بيوم.', 'We confirm the time by phone the day before.'),
    T('زيارة رعاية أولية', 'Primary care visit'), T('40 دقيقة مع دكتور أسرة', '40 minutes with a family doctor'),
    fmt_ar(450),
    T('فحص أسنان', 'Dental check'), T('فحص وتنظيف', 'Check and clean'),
    fmt_ar(300),
    T('ملخص الحجز', 'Booking summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(750),
    T('التوصيل', 'Delivery'), T('لا توجد — الزيارة في العيادة', 'None, the visit is at the clinic'),
    T('الإجمالي', 'Total due'), fmt_ar(750),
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
    T('الموعد محجوز لك حتى نتأكد من التحويل.', 'The time is held for you until the transfer clears.'),
    T('العودة إلى السلة', '← Back to cart'),
    T('فودافون كاش', 'Vodafone Cash'), T('إنستاباي', 'InstaPay'), T('بطاقة', 'Card'), T('الدفع عند الاستلام', 'Cash on delivery'),
    T('افتح تطبيق المحفظة واختر «تحويل إلى رقم».', 'Open the wallet app and choose transfer to a number.'),
    T('أرسل المبلغ إلى الرقم أدناه، واحتفظ بصورة التحويل.', 'Send the amount to the number below and keep the transfer receipt.'),
    T('ارفع الصورة هنا، واضغط «ادفع». يُؤكَّد الحجز يدويًا خلال دقائق.', 'Upload the picture here and press pay. The booking is confirmed by hand within minutes.'),
    T('نسخ الرقم', 'Copy number'),
    T('ارفع صورة التحويل', 'Attach sample receipt'),
    T('الدفع لا يتأكد فورًا؛ إن كانت الصورة غير واضحة نتواصل معك على رقمك.', 'Payment is not instant; if the picture is unclear we call the number on your booking.'),
    T('ادفع %s' % fmt_ar(750), 'Pay EGP 750'),
    T('ملخص الحجز', 'Booking summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(750),
    T('التوصيل', 'Delivery'), T('لا توجد', 'None'),
    T('الإجمالي', 'Total due'), fmt_ar(750),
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
        <div class="ph"><img src="img/lumina-care-consultation-two-people-9d635ebc.jpg" alt="Primary care visit"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="qty"><span class="ltr">1</span></div>
        </div>
        <div class="amt">%s</div>
      </div>
      <div class="line">
        <div class="ph"><img src="img/lumina-care-treatment-room-6fedffec.jpg" alt="Dental check"></div>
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
      <div class="row"><span>%s</span><span class="ltr">#LC-3062</span></div>
      <span class="status"><i></i>%s</span>
      <p class="demo">%s</p>
      <a class="pay-btn" href="index.html">%s</a>
    </div>
  </div>
</section>
""" % (
    T('الخطوة 03 / 03', 'STEP 03 / 03'),
    T('استلمنا حجزك', 'Booking received'),
    T('نتواصل على رقمك لتأكيد الموعد، ثم تثبت الزيارة.', 'We call the number on your booking to confirm, and then the time is set.'),
    T('زيارة رعاية أولية', 'Primary care visit'), T('40 دقيقة مع دكتور أسرة', '40 minutes with a family doctor'), fmt_ar(450),
    T('فحص أسنان', 'Dental check'), T('فحص وتنظيف', 'Check and clean'), fmt_ar(300),
    T('ملخص الحجز', 'Booking summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(750),
    T('التوصيل', 'Delivery'), T('لا توجد', 'None'),
    T('الإجمالي', 'Total due'), fmt_ar(750),
    T('رقم الحجز', 'Booking number'), T('قيد التأكيد', 'Pending confirmation'),
    T('سنرسل رسالة عند تأكيد التحويل، ويُثبَّت الموعد بعدها.', 'We text you as soon as the transfer clears, and the time is set after that.'),
    T('العودة إلى الرئيسية', 'Back to the site'),
)

CFG = dict(
    slug='lumina-care',
    vars=VARS,
    pagebar=PAGEBAR,
    step_ar=('السلة', 'الدفع', 'الإيصال'), step_en=('Cart', 'Payment', 'Receipt'),
    checkout_nav=(r'<nav class="nav">.*?</nav>', '%s'),
    navmap=[('href="#" aria-current="page"', 'href="index.html" aria-current="page"'),
            ('href="#services"', 'href="services.html"'),
            ('href="#contact"', 'href="about.html"')],
    shop='services.html', detail='visit.html', about='about.html',
    shop_title=('لومينا كير — خدمات الرعاية', 'LUMINA CARE — Care services'),
    detail_title=('لومينا كير — زيارة رعاية أولية', 'LUMINA CARE — Primary care visit'),
    about_title=('لومينا كير — من نحن والتواصل', 'LUMINA CARE — About & contact'),
    cart_title=('لومينا كير — الحجز', 'LUMINA CARE — Your booking'),
    pay_title=('لومينا كير — الدفع', 'LUMINA CARE — Payment'),
    receipt_title=('لومينا كير — الإيصال', 'LUMINA CARE — Receipt'),
    shop_body=SERVICES, detail_body=DETAIL, about_body=ABOUT,
    cart_body=CART, pay_body=PAY, receipt_body=RECEIPT,
)

if __name__ == '__main__':
    run(CFG)
