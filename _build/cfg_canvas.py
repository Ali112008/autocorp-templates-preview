# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pages2 import T, run
from money import price, fmt_ar

VARS = """
  --pg-ink:#231F3D; --pg-bg:#FCF9F1; --pg-card:#FFFDF7; --pg-soft:#E7DEF8; --pg-line:#E4DEDB;
  --pg-accent:#403490; --pg-on-accent:#FFFDF7; --pg-muted:#5B586E;
  --pg-display:var(--family-serif); --pg-ui:var(--family-ui); --pg-weight:400;
  --pg-radius:12px; --pg-radius-btn:999px;
  --pg-bar:#231F3D; --pg-barline:#231F3D; --pg-bartext:#FFFDF7;
"""

PAGEBAR = """  <a href="index.html"><span data-ar="الرئيسية" data-en="Home">الرئيسية</span></a>
  <a href="catalog.html"><span data-ar="الدورات" data-en="Courses">الدورات</span></a>
  <a href="details.html"><span data-ar="الدورة" data-en="Course">الدورة</span></a>
  <a href="about.html"><span data-ar="طريقتنا" data-en="Our approach">طريقتنا</span></a>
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
                     link, T('شاهد المنهج ←', 'View syllabus →'))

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
    <li><span>%s</span><span>%s</span></li>
  </ul>
</section>
""" % (
    T('مكتبة الدورات', 'The course library'),
    T('ثلاث دورات هذا الفصل.', 'Three courses this term.'),
    T('كل دورة في دفعة صغيرة لا تزيد عن ستة عشر متعلمًا، بمشروع عملي واحد يُسلَّم في النهاية، ومراجعة مكتوبة من المعلّم. الأسعار بالجنيه المصري، والضريبة تُحسب عند الدفع.',
      'Every course runs in a small cohort of no more than sixteen learners, with one practical project delivered at the end and written feedback from the educator. Prices in Egyptian pounds, tax added at checkout.'),
    card('canvas-ed-hands-cards-planning-f512e18d.jpg', 'Hands arranging cards on a planning wall',
         'تصميم وبحث · 01', 'Design & Research · 01', 'أساسيات بحث المستخدم', 'User Research Foundations', 2400,
         'تعلّم إجراء المقابلات، وتجميع الأدلة، وبناء حجة واضحة لقرارك التصميمي القادم.',
         'Learn to interview, synthesize evidence, and make a clear case for your next design decision.', 'details.html')
  + card('canvas-ed-workshop-table-bc667c36.jpg', 'A workshop table with notes and printed material',
         'بيانات وتحليل · 02', 'Data & Analysis · 02', 'قصص بيانات مؤثرة', 'Data Stories That Work', 2400,
         'حوّل مجموعة بيانات غير مرتبة إلى رسم بياني وقصة يستطيع جمهورك متابعتها.',
         'Turn a messy dataset into a chart and a story your audience can follow.', 'details.html')
  + card('canvas-ed-hero-desk-flatlay-1efa43cc.jpg', 'A desk flatlay with notebooks and a keyboard',
         'كتابة ومحتوى · 03', 'Writing & Content · 03', 'الكتابة للمنتجات الرقمية', 'Writing for Digital Products', 2400,
         'أضف الوضوح إلى شاشات البدء والنماذج واللحظات التي يتخذ فيها المستخدم قرارًا.',
         'Bring clarity to onboarding, forms, and moments when users need to make a decision.', 'details.html'),
    T('مدة الدورة', 'Course length'), T('3 إلى 4 أسابيع', '3 to 4 weeks'),
    T('حجم الدفعة', 'Cohort size'), T('16 متعلمًا كحد أقصى', '16 learners at most'),
    T('التسليم', 'Delivery'), T('أونلاين مباشر', 'Live online'),
    T('المشروع', 'Project'), T('مشروع واحد يُراجَع', 'One reviewed project'),
)

DETAILS = """
<section class="pg-sheet">
  <p class="pg-kicker">%s</p>
  <div class="pg-detail">
    <div class="pg-dshot"><img src="img/canvas-ed-hands-cards-planning-f512e18d.jpg" alt="Hands arranging cards on a planning wall"></div>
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
    T('دورة من المكتبة', 'A course from the library'),
    T('أساسيات بحث المستخدم', 'User Research Foundations'),
    price(2400),
    T('أربعة أسابيع، ولقاء مباشر واحد كل أسبوع مدته تسعون دقيقة، ومهمة صغيرة تُسلَّم قبل اللقاء التالي. تنتهي الدورة بمقابلة بحث كاملة تجريها مع مستخدم حقيقي، وتقرير من ست صفحات يشرح ما وجدته.',
      'Four weeks, one ninety-minute live session each week, and a small task due before the next session. The course ends with a full research interview you run with a real user, and a six-page report explaining what you found.'),
    T('4 أسابيع', '4 weeks'), T('لقاء أسبوعي', 'Weekly live session'), T('مراجعة مكتوبة', 'Written feedback'),
    T('المستوى', 'Level'), T('مبتدئ', 'Beginner'),
    T('اللقاء', 'Session'), T('أونلاين مباشر · 90 دقيقة', 'Live online · 90 minutes'),
    T('المشروع', 'Project'), T('مقابلة وتقرير من 6 صفحات', 'Interview and a six-page report'),
    T('الشهادة', 'Certificate'), T('شهادة إتمام', 'Certificate of completion'),
    T('سجّل في الدورة', 'Enrol on the course'),
    T('العودة إلى المكتبة', 'Back to the library'),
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
    T('طريقتنا والتواصل', 'Our approach & contact'),
    T('دفعات صغيرة، وعمل حقيقي.', 'Small cohorts, real work.'),
    T('كانفس إد مدرسة صغيرة للتصميم والكتابة. نُدرّس ما نفعله كل يوم في العمل، ونُراجع كل مشروع بأنفسنا بدل أن نتركه لاختبار آلي.',
      'Canvas Ed is a small school for design and writing. We teach what we do at work every day, and we read every project ourselves instead of leaving it to an automated test.'),
    T('الطريقة', 'The method'),
    T('كل دورة مبنية على مشروع واحد يُبنى أسبوعًا بعد أسبوع، ويُقرأ في النهاية قراءة كاملة. لا محاضرات مسجّلة طويلة: اللقاء المباشر للنقاش، والقراءة في البيت.',
      'Every course is built around one project that grows week by week and is read in full at the end. There are no long recorded lectures: the live session is for discussion, and the reading happens at home.'),
    T('المراجعة مكتوبة: صفحة واحدة عن كل مهمة، تصل قبل اللقاء التالي.',
      'Feedback is written: one page for every task, in your inbox before the next session.'),
    T('من يعلّم', 'Who teaches'),
    T('يُدرّس الدورات ثلاثة ممارسين يعملون في فرق منتجات، ويحضر كل واحد منهم لقاءات دفعته بنفسه.',
      'The courses are taught by three practitioners who work on product teams, and each of them attends their own cohort sessions.'),
    T('المكان', 'Where'), T('أونلاين مباشر', 'Live online'),
    T('الدفعات', 'Cohorts'), T('3 دفعات في السنة', 'Three cohorts a year'),
    T('التواصل', 'Contact'), T('hello@canvased.example', 'hello@canvased.example'),
)

CART = """
<section class="pg-flow">
  <p class="pg-step-k">%s</p>
  <h1>%s</h1>
  <p class="pg-sub">%s</p>
  <div class="pg-cols">
    <div class="pg-panel">
      <div class="pg-line">
        <div class="pg-lph"><img src="img/canvas-ed-hands-cards-planning-f512e18d.jpg" alt="User Research Foundations"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="pg-qty"><button type="button" aria-label="minus">−</button><span class="pg-ltr">1</span><button type="button" aria-label="plus">+</button></div>
        </div>
        <div class="pg-amt">%s</div>
      </div>
      <div class="pg-line">
        <div class="pg-lph"><img src="img/canvas-ed-workshop-table-bc667c36.jpg" alt="Course materials"></div>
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
    T('يُثبَّت مقعدك بعد تأكيد الدفع، ويُرسل لك بريد قبل بداية الدورة بأسبوع.',
      'Your place is held once payment clears, and we email you a week before the course starts.'),
    T('أساسيات بحث المستخدم', 'User Research Foundations'), T('تبدأ 12 يناير', 'Starts 12 January'), fmt_ar(2400),
    T('حزمة مواد الدورة', 'Course materials kit'), T('تُشحن قبل أول لقاء', 'Shipped before the first session'), fmt_ar(600),
    T('ملخص الطلب', 'Order summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(3000),
    T('التوصيل', 'Delivery'), fmt_ar(0),
    T('الإجمالي', 'Total due'), fmt_ar(3000),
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
    T('ادفع %s' % fmt_ar(3000), 'Pay EGP 3,000'),
    T('ملخص الطلب', 'Order summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(3000),
    T('التوصيل', 'Delivery'), fmt_ar(0),
    T('الإجمالي', 'Total due'), fmt_ar(3000),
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
        <div class="pg-lph"><img src="img/canvas-ed-hands-cards-planning-f512e18d.jpg" alt="User Research Foundations"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="pg-qty"><span class="pg-ltr">1</span></div>
        </div>
        <div class="pg-amt">%s</div>
      </div>
      <div class="pg-line">
        <div class="pg-lph"><img src="img/canvas-ed-workshop-table-bc667c36.jpg" alt="Course materials"></div>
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
      <div class="pg-row"><span>%s</span><span class="pg-ltr">#CE-3180</span></div>
      <span class="pg-status"><i></i>%s</span>
      <p class="pg-demo">%s</p>
      <a class="pg-pay" href="index.html">%s</a>
    </div>
  </div>
</section>
""" % (
    T('الخطوة 03 / 03', 'STEP 03 / 03'),
    T('تم استلام طلبك', 'Order received'),
    T('سنرسل رسالة عند تأكيد التحويل، ويُثبَّت مقعدك في الدفعة بعدها.',
      'We text you when the transfer clears, and your place in the cohort is held after that.'),
    T('أساسيات بحث المستخدم', 'User Research Foundations'), T('تبدأ 12 يناير', 'Starts 12 January'), fmt_ar(2400),
    T('حزمة مواد الدورة', 'Course materials kit'), T('تُشحن قبل أول لقاء', 'Shipped before the first session'), fmt_ar(600),
    T('ملخص الطلب', 'Order summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(3000),
    T('التوصيل', 'Delivery'), fmt_ar(0),
    T('الإجمالي', 'Total due'), fmt_ar(3000),
    T('رقم الطلب', 'Order number'), T('قيد التأكيد', 'Pending confirmation'),
    T('سنرسل رسالة عند تأكيد التحويل، ويُثبَّت المقعد بعدها.', 'We text you when the transfer clears, and the place is held after that.'),
    T('العودة إلى الرئيسية', 'Back to the site'),
)

CFG = dict(
    slug='canvas-ed',
    vars=VARS,
    pagebar=PAGEBAR,
    step_ar=('السلة', 'الدفع', 'الإيصال'), step_en=('Cart', 'Payment', 'Receipt'),
    checkout_nav=(r'<nav class="nav">.*?</nav>', '%s'),
    navmap=[('href="#top"', 'href="index.html"'),
            ('href="#library"', 'href="catalog.html"'),
            ('href="#approach"', 'href="about.html"')],
    shop='catalog.html', detail='details.html', about='about.html',
    shop_title=('كانفس إد — الدورات', 'CANVAS ED — Courses'),
    detail_title=('كانفس إد — أساسيات بحث المستخدم', 'CANVAS ED — User Research Foundations'),
    about_title=('كانفس إد — طريقتنا والتواصل', 'CANVAS ED — Our approach & contact'),
    cart_title=('كانفس إد — السلة', 'CANVAS ED — Your cart'),
    pay_title=('كانفس إد — الدفع', 'CANVAS ED — Payment'),
    receipt_title=('كانفس إد — الإيصال', 'CANVAS ED — Receipt'),
    shop_body=CATALOG, detail_body=DETAILS, about_body=ABOUT,
    cart_body=CART, pay_body=PAY, receipt_body=RECEIPT,
)

if __name__ == '__main__':
    run(CFG)
