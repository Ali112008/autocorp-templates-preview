# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pages_gen import T, run
from money import fmt_ar, price

VARS = """
  --pg-ink:#25251F; --pg-bg:#F5F3EE; --pg-card:#FBFAF6; --pg-soft:#EDE9DF; --pg-line:#DFDAD0;
  --pg-accent:#806537; --pg-on-accent:#F5F3EE; --pg-muted:#5F5B51;
  --pg-display:var(--serif); --pg-ui:var(--ui);
  --pg-radius:2px; --pg-radius-btn:0px;
  --pg-bar:#25251F; --pg-barline:#25251F; --pg-bartext:#F5F3EE;
"""

PAGEBAR = """  <a href="index.html"><span data-ar="الرئيسية" data-en="Home">الرئيسية</span></a>
  <a href="residences.html"><span data-ar="الوحدات" data-en="Residences">الوحدات</span></a>
  <a href="residence.html"><span data-ar="بيت الغار" data-en="Residence detail">بيت الغار</span></a>
  <a href="about.html"><span data-ar="من نحن" data-en="About">من نحن</span></a>
  <a href="cart.html"><span data-ar="الحجز" data-en="Cart">الحجز</span></a>
"""

def card(img, alt, kicker_ar, kicker_en, name_ar, name_en, price, desc_ar, desc_en, link):
    return """
    <article class="card">
      <div class="ph"><img src="img/%s" alt="%s"></div>
      <div class="body">
        <p class="kicker" style="margin:0 0 6px">%s</p>
        <div class="row"><h2>%s</h2><span class="price">%s</span></div>
        <p>%s</p>
        <a class="go" href="%s">%s</a>
      </div>
    </article>""" % (img, alt, T(kicker_ar, kicker_en), T(name_ar, name_en), price,
                     T(desc_ar, desc_en), link, T('تفاصيل الوحدة ←', 'Residence details →'))

RESIDENCES = """
<section class="sheet">
  <p class="kicker">%s</p>
  <h1>%s</h1>
  <p class="lead">%s</p>
  <div class="cards">%s
  </div>
</section>
""" % (
    T('الوحدات / ٠١–٠٣', 'Residences / 01–03'),
    T('ثلاث وحدات، كل واحدة على أرضها.', 'Three residences, each on its own ground.'),
    T('نعمل على عدد محدود في السنة، ويُصمَّم كل منزل على مقاس الأرض التي سيقف عليها. الأسعار بالجنيه المصري، والتسليم على مراحل معلنة من اليوم الأول.',
      'We take a limited number of projects a year, and each house is drawn for the ground it stands on. Prices in Egyptian pounds, with the build stages agreed from the first day.'),
    card('atelier-estates-architecture-house-day-aa384625.jpg', 'A low house in daylight, Los Feliz',
         '٠١ / لوس فيليز', '01 / Los Feliz', 'بيت الغار', 'The Laurel House', '$4,850,000',
         'أربع غرف، فناء داخلي، وسقف منخفض يفتح على الحديقة.', 'Four bedrooms, an inner courtyard, and a low roof that opens to the garden.', 'residence.html')
  + card('atelier-estates-architecture-house-dusk-a4796885.jpg', 'A courtyard house at dusk, Pasadena',
         '٠٢ / باسادينا', '02 / Pasadena', 'الفناء رقم ٧', 'Courtyard No. 7', '$3,200,000',
         'بيت حوالين فناء واحد، وكل غرفة بتطل عليه.', 'A house wrapped around a single courtyard, every room looking into it.', 'residence.html')
  + card('atelier-estates-architecture-house-pool-da32fb4b.jpg', 'A hillside house with a pool, Malibu',
         '٠٣ / ماليبو', '03 / Malibu', 'بيت حافة الجبل', 'The Ridge House', '$6,400,000',
         'على الحافة مباشرة، بمسبح طويل يوازي الأفق.', 'Set right on the ridge, with a long pool running level with the horizon.', 'residence.html')
)

DETAIL = """
<section class="sheet">
  <p class="kicker">%s</p>
  <div class="detail">
    <div class="shot"><img src="img/atelier-estates-architecture-house-day-aa384625.jpg" alt="The Laurel House in daylight"></div>
    <div>
      <h2>%s</h2>
      <div class="money">$4,850,000</div>
      <p>%s</p>
      <ul class="chips"><li>%s</li><li>%s</li><li>%s</li></ul>
      <ul class="facts">
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
      </ul>
      <a class="cta" href="cart.html">%s</a>
      <a class="ghost" href="residences.html">%s</a>
    </div>
  </div>
</section>
""" % (
    T('من الوحدات', 'From the residences'),
    T('بيت الغار', 'The Laurel House'),
    T('بيت من دور واحد على تلة في لوس فيليز، مساحته ٣٨٠ متر مربع حوالين فناء داخلي. الجدران من الطين المضغوط بلون الأرض، والسقف منخفض عند المدخل وبيرتفع ناحية الحديقة. الغرف كلها بتفتح على الفناء، وفيه غرفة ضيوف منفصلة عند المدخل.',
      'A single-storey house on a Los Feliz hillside, 380 square metres built around an inner courtyard. Walls are rammed earth in the colour of the ground; the roof sits low at the entrance and lifts toward the garden. Every room opens to the courtyard, with a separate guest room by the door.'),
    T('فناء داخلي', 'Inner courtyard'), T('٤ غرف', '4 bedrooms'), T('حديقة', 'Garden'),
    T('المساحة', 'Area'), T('٣٨٠ م²', '380 m²'),
    T('الأرض', 'Plot'), T('٩٦٠ م²', '960 m²'),
    T('التسليم', 'Delivery'), T('١٨ شهرًا', '18 months'),
    T('الموقع', 'Location'), T('لوس فيليز، كاليفورنيا', 'Los Feliz, California'),
    T('احجز معاينة', 'Book a viewing'),
    T('العودة إلى الوحدات', 'Back to the residences'),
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
    T('مكتب صغير، وبيوت تُبنى على مهل.', 'A small studio, and houses built slowly.'),
    T('أتيليه إستيتس مكتب معماري في لوس أنجلوس، بيشتغل على بيوت خاصة. بناخد مشروعين أو تلاتة في السنة، وبنفضل مع البيت لحد ما يتسلم. لا توجد كتالوج جاهز: كل مشروع بيبدأ من الأرض.',
      'Atelier Estates is an architecture studio in Los Angeles working on private houses. We take two or three projects a year and stay with the house until handover. There is no catalogue: every project starts from the ground.'),
    T('الطريقة', 'How we work'),
    T('نجلس مع صاحب المنزل قبل أي رسم، ونزور الموقع أكثر من مرة. أول مخرج مجسم بسيط بالمقياس، ثم الرسومات التنفيذية.',
      'We sit with the owner before any drawing and walk the site more than once. The first output is a simple scale model, then the construction drawings.'),
    T('الاستشارة الأولى مجانية، وبعدها نتفق على المراحل. نعمل في كاليفورنيا كلها، والمكتب يستقبل بموعد.',
      'The first consultation is free, and the stages are agreed after it. We work across California, and the studio receives by appointment.'),
    T('تواصل', 'Contact'),
    T('للاستفسار عن وحدة أو مشروع، أرسل تفاصيل الأرض والموعد المناسب، ونرد خلال يومي عمل.',
      'For a residence or a project, send the plot details and a time that suits you; we reply within two working days.'),
    T('المكتب', 'Studio'), T('لوس أنجلوس، كاليفورنيا', 'Los Angeles, California'),
    T('المواعيد', 'Hours'), T('الاثنين إلى الجمعة، بموعد', 'Monday to Friday, by appointment'),
    T('الاستشارة', 'Consultation'), T('الأولى مجانية', 'First one free'),
)

CART = """
<section class="flow">
  <p class="step-k">%s</p>
  <h1>%s</h1>
  <p class="sub">%s</p>
  <div class="cols">
    <div class="panel">
      <div class="line">
        <div class="ph"><img src="img/atelier-estates-architecture-house-day-aa384625.jpg" alt="The Laurel House"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="qty"><button type="button" aria-label="minus">−</button><span class="ltr">1</span><button type="button" aria-label="plus">+</button></div>
        </div>
        <div class="amt">$250.00</div>
      </div>
      <div class="line">
        <div class="ph"><img src="img/atelier-estates-interior-living-room-58d0e1b0.jpg" alt="Printed residence file"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="qty"><button type="button" aria-label="minus">−</button><span class="ltr">1</span><button type="button" aria-label="plus">+</button></div>
        </div>
        <div class="amt">$40.00</div>
      </div>
    </div>
    <div class="panel sum">
      <h2>%s</h2>
      <div class="row"><span>%s</span><span>$290.00</span></div>
      <div class="row"><span>%s</span><span>$15.00</span></div>
      <div class="row total"><span>%s</span><span>$305.00</span></div>
      <a class="pay-btn" href="payment.html">%s</a>
      <p class="demo">%s<br>%s</p>
    </div>
  </div>
</section>
""" % (
    T('الخطوة 01 / 03', 'STEP 01 / 03'),
    T('حجزك', 'Your booking'),
    T('تكون المعاينة بحضور شريك المكتب، وتُؤكَّد بعد اتصالنا بك.', 'Viewings are held with the studio partner and confirmed after we call you.'),
    T('بيت الغار — معاينة خاصة', 'The Laurel House — private viewing'), T('زيارة ساعة مع شريك المكتب', 'One hour with the studio partner'),
    T('ملف الوحدة المطبوع', 'Printed residence file'), T('الرسومات والمجسم والمواصفات', 'Drawings, model and specifications'),
    T('ملخص الحجز', 'Booking summary'),
    T('المجموع الفرعي', 'Subtotal'), T('التوصيل', 'Delivery'), T('الإجمالي', 'Total due'),
    T('الانتقال إلى الدفع', 'Proceed to payment'),
    T('دفع تجريبي مصري — لا تُحوَّل أي مبالغ.', 'Egyptian checkout demo · No money moves.'),
    T('الأسعار بالدولار، والضريبة محسوبة عند الدفع.', 'Listed prices in dollars, tax added at checkout.'),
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
      <div class="row"><span>%s</span><span>$290.00</span></div>
      <div class="row"><span>%s</span><span>$15.00</span></div>
      <div class="row total"><span>%s</span><span>$305.00</span></div>
      <p class="demo">%s<br>%s</p>
    </div>
  </div>
</section>
""" % (
    T('الخطوة 02 / 03', 'STEP 02 / 03'),
    T('اختر طريقة الدفع', 'Choose how to pay'),
    T('المعاينة محجوزة لك حتى يتأكد التحويل.', 'The viewing is held for you until the transfer clears.'),
    T('العودة إلى الحجز', '← Back to cart'),
    T('فودافون كاش', 'Vodafone Cash'), T('إنستاباي', 'InstaPay'), T('بطاقة', 'Card'), T('الدفع عند الاستلام', 'Cash on delivery'),
    T('افتح تطبيق المحفظة واختر «تحويل إلى رقم».', 'Open the wallet app and choose transfer to a number.'),
    T('أرسل المبلغ إلى الرقم أدناه، واحتفظ بصورة التحويل.', 'Send the amount to the number below and keep the transfer receipt.'),
    T('ارفع الصورة هنا، واضغط «ادفع». يُؤكَّد الحجز يدويًا خلال دقائق.', 'Upload the picture here and press pay. The booking is confirmed by hand within minutes.'),
    T('نسخ الرقم', 'Copy number'),
    T('ارفع صورة التحويل', 'Attach sample receipt'),
    T('الدفع لا يتأكد فورًا؛ إن كانت الصورة غير واضحة نتواصل معك على رقمك.', 'Payment is not instant; if the picture is unclear we call the number on your booking.'),
    T('ادفع %s' % fmt_ar(2050), 'Pay EGP 2050'),
    T('ملخص الحجز', 'Booking summary'),
    T('المجموع الفرعي', 'Subtotal'), T('التوصيل', 'Delivery'), T('الإجمالي', 'Total due'),
    T('دفع تجريبي مصري — لا تُحوَّل أي مبالغ.', 'Egyptian checkout demo · No money moves.'),
    T('الأسعار بالدولار، والضريبة محسوبة عند الدفع.', 'Listed prices in dollars, tax added at checkout.'),
)

RECEIPT = """
<section class="flow">
  <p class="step-k">%s</p>
  <h1>%s</h1>
  <p class="sub">%s</p>
  <div class="cols">
    <div class="panel">
      <div class="line">
        <div class="ph"><img src="img/atelier-estates-architecture-house-day-aa384625.jpg" alt="The Laurel House"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="qty"><span class="ltr">1</span></div>
        </div>
        <div class="amt">$250.00</div>
      </div>
      <div class="line">
        <div class="ph"><img src="img/atelier-estates-interior-living-room-58d0e1b0.jpg" alt="Printed residence file"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="qty"><span class="ltr">1</span></div>
        </div>
        <div class="amt">$40.00</div>
      </div>
    </div>
    <div class="panel sum">
      <h2>%s</h2>
      <div class="row"><span>%s</span><span>$290.00</span></div>
      <div class="row"><span>%s</span><span>$15.00</span></div>
      <div class="row total"><span>%s</span><span>$305.00</span></div>
      <div class="row"><span>%s</span><span class="ltr">#AE-1174</span></div>
      <span class="status"><i></i>%s</span>
      <p class="demo">%s</p>
      <a class="pay-btn" href="index.html">%s</a>
    </div>
  </div>
</section>
""" % (
    T('الخطوة 03 / 03', 'STEP 03 / 03'),
    T('تم استلام حجزك', 'Booking received'),
    T('سنتواصل على رقمك لتأكيد الموعد، ويُطبع الملف ويُرسل بعد التأكيد.', 'We call the number on your booking to fix the time; the file is printed and sent after that.'),
    T('بيت الغار — معاينة خاصة', 'The Laurel House — private viewing'), T('زيارة ساعة مع شريك المكتب', 'One hour with the studio partner'),
    T('ملف الوحدة المطبوع', 'Printed residence file'), T('الرسومات والمجسم والمواصفات', 'Drawings, model and specifications'),
    T('ملخص الحجز', 'Booking summary'),
    T('المجموع الفرعي', 'Subtotal'), T('التوصيل', 'Delivery'), T('الإجمالي', 'Total due'),
    T('رقم الحجز', 'Booking number'), T('قيد التأكيد', 'Pending confirmation'),
    T('سنرسل رسالة عند تأكيد التحويل، ويُثبَّت الموعد بعدها.', 'We text you as soon as the transfer is confirmed, and the time is fixed after that.'),
    T('العودة إلى الرئيسية', 'Back to the site'),
)

CFG = dict(
    slug='atelier-estates',
    vars=VARS,
    pagebar=PAGEBAR,
    step_ar=('الحجز', 'الدفع', 'الإيصال'), step_en=('Cart', 'Payment', 'Receipt'),
    checkout_nav=(r'<nav class="links">.*?</nav>', '%s'),
    navmap=[('href="#" aria-current="page"', 'href="index.html" aria-current="page"'),
            ('href="#collection"', 'href="residences.html"'),
            ('href="#contact"', 'href="about.html"')],
    shop='residences.html', detail='residence.html', about='about.html',
    shop_title=('أتيليه إستيتس — الوحدات', 'ATELIER ESTATES — Residences'),
    detail_title=('أتيليه إستيتس — بيت الغار', 'ATELIER ESTATES — The Laurel House'),
    about_title=('أتيليه إستيتس — من نحن والتواصل', 'ATELIER ESTATES — About & contact'),
    cart_title=('أتيليه إستيتس — الحجز', 'ATELIER ESTATES — Your booking'),
    pay_title=('أتيليه إستيتس — الدفع', 'ATELIER ESTATES — Payment'),
    receipt_title=('أتيليه إستيتس — الإيصال', 'ATELIER ESTATES — Receipt'),
    shop_body=RESIDENCES, detail_body=DETAIL, about_body=ABOUT,
    cart_body=CART, pay_body=PAY, receipt_body=RECEIPT,
)

if __name__ == '__main__':
    run(CFG)
