# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pages2 import T, run
from money import price, fmt_ar

VARS = """
  --pg-ink:#F1F1FC; --pg-bg:#0D1020; --pg-card:#101528; --pg-soft:#1A2038; --pg-line:#242B48;
  --pg-accent:#BAA7FF; --pg-on-accent:#1B1039; --pg-muted:#ADB8DB;
  --pg-display:var(--family-display); --pg-ui:var(--family-ui); --pg-weight:800;
  --pg-radius:10px; --pg-radius-btn:8px;
  --pg-bar:#0D1020; --pg-barline:#242B48; --pg-bartext:#F1F1FC;
"""

PAGEBAR = """  <a href="index.html"><span data-ar="الرئيسية" data-en="Home">الرئيسية</span></a>
  <a href="catalog.html"><span data-ar="الحلول" data-en="Solutions">الحلول</span></a>
  <a href="details.html"><span data-ar="توجيه المستندات" data-en="Document routing">توجيه المستندات</span></a>
  <a href="about.html"><span data-ar="الشركة" data-en="Company">الشركة</span></a>
  <a href="cart.html"><span data-ar="السلة" data-en="Cart">السلة</span></a>
"""

def card(tag_ar, tag_en, name_ar, name_en, pr, unit_ar, unit_en, desc_ar, desc_en, link):
    return """
    <article class="pg-card" style="padding:22px 24px 24px">
      <p class="pg-tag">%s</p>
      <div class="pg-row"><h2>%s</h2><span class="pg-price">%s</span></div>
      <p class="pg-unit">%s</p>
      <p>%s</p>
      <a class="pg-go" href="%s">%s</a>
    </article>""" % (T(tag_ar, tag_en), T(name_ar, name_en), price(pr), T(unit_ar, unit_en),
                     T(desc_ar, desc_en), link, T('تفاصيل الحل ←', 'Solution details →'))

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
    T('الحلول / 01–03', 'Solutions / 01–03'),
    T('ثلاثة حلول، مسار واحد.', 'Three solutions, one workflow.'),
    T('تبدأ كل خطة بمسار عمل واحد يعمل فعليًا على مستنداتك، ثم نوسّع من هناك. الأسعار بالجنيه المصري، وتُحسب الضريبة عند الدفع.',
      'Every plan starts with one workflow running on your own documents, and we widen from there. Prices in Egyptian pounds, tax added at checkout.'),
    card('01 / استقبال', '01 / Intake', 'تصنيف الطلبات', 'Intake triage', 3200,
         'لكل مقعد / شهر', 'Per seat / month',
         'يقرأ الطلب الوارد، ويستخرج الحقول المطلوبة، ويضع له نوعًا وأولوية قبل أن يصل إلى أحد.',
         'Reads the incoming request, extracts the required fields, and gives it a type and a priority before it reaches anyone.', 'details.html')
  + card('02 / توجيه', '02 / Routing', 'توجيه المستندات', 'Document routing', 3200,
         'لكل مقعد / شهر', 'Per seat / month',
         'يوجّه المستند إلى الفريق المناسب حسب النوع واللغة والعميل، ويتوقف للمراجعة البشرية عند الشك.',
         'Routes the document to the right team by type, language and client, and stops for human review when unsure.', 'details.html')
  + card('03 / مراجعة', '03 / Review', 'مراجعة بشرية', 'Human review', 900,
         'لكل تدقيق', 'Per audit',
         'سجل كامل لكل قرار آلي: ما قرأه النظام، وما قرره، ومن وافق عليه في النهاية.',
         'A full record of every automated decision: what the system read, what it decided, and who signed off.', 'details.html'),
    T('التشغيل', 'Deployment'), T('سحابي أو داخلي', 'Cloud or on-premise'),
    T('التكامل', 'Integrations'), T('بريد، تخزين، وERP', 'Email, storage and ERP'),
    T('التأهيل', 'Onboarding'), T('أسبوعان مع فريقنا', 'Two weeks with our team'),
    T('المراجعة', 'Review'), T('سجل قرارات كامل', 'Full decision log'),
)

DETAILS = """
<section class="pg-sheet">
  <p class="pg-kicker">%s</p>
  <div class="pg-detail">
    <div class="pg-dbox">
      <p class="pg-tag">%s</p>
      <div class="pg-nodes">
        <span class="pg-node">%s</span><span class="pg-arrow">←</span>
        <span class="pg-node">%s</span><span class="pg-arrow">←</span>
        <span class="pg-node pg-node-on">%s</span><span class="pg-arrow">←</span>
        <span class="pg-node">%s</span>
      </div>
      <p class="pg-cap">%s</p>
    </div>
    <div>
      <h2>%s</h2>
      <div class="pg-money">%s</div>
      <p>%s</p>
      <ul class="pg-chips"><li>%s</li><li>%s</li><li>%s</li></ul>
      <ul class="pg-facts">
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
    T('حل من المنصة', 'A solution from the platform'),
    T('مسار نموذجي', 'A sample workflow'),
    T('استقبال', 'Intake'), T('تصنيف', 'Classify'), T('توجيه', 'Route'), T('مراجعة', 'Review'),
    T('كل عقدة تعمل على مستندك، والقرار النهائي يبقى بيد الفريق.', 'Every node runs on your document, and the final call stays with the team.'),
    T('توجيه المستندات', 'Document routing'),
    price(3200),
    T('يقرأ النظام المستند الوارد، ويستخرج النوع واللغة والعميل، ثم يوجّهه إلى الفريق المناسب. عند الشك يتوقف الطلب ويُرسل إلى مراجعة بشرية مع سبب التوقف، فلا يمر خطأ صامت.',
      'The system reads the incoming document, extracts type, language and client, then routes it to the right team. When it is unsure the request stops and goes to human review with the reason, so no error passes quietly.'),
    T('سجل قرارات', 'Decision log'), T('مراجعة بشرية', 'Human review'), T('تكامل مع بريدك', 'Works with your email'),
    T('الاستقبال', 'Intake'), T('بريد أو مجلد مشترك', 'Email or shared folder'),
    T('التصنيف', 'Classification'), T('نوع ولغة وعميل', 'Type, language and client'),
    T('التوجيه', 'Routing'), T('إلى فريق أو قائمة', 'To a team or a queue'),
    T('أضف إلى السلة', 'Add to cart'),
    T('العودة إلى الحلول', 'Back to the solutions'),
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
    T('الشركة والتواصل', 'Company & contact'),
    T('نظام يشرح قراره.', 'A system that explains its decision.'),
    T('فيكتورفلو فريق صغير يبني أدوات توجيه للمستندات. نؤمن أن الأتمتة المفيدة هي التي تُظهر سبب كل قرار، وتترك القرار الأخير لإنسان.',
      'Vectorflow is a small team building document routing tools. We believe useful automation shows the reason behind every decision and leaves the last one to a person.'),
    T('كيف نعمل', 'How we work'),
    T('نبدأ بمسار عمل واحد على مستنداتك الحقيقية، ونقيسه لأسبوعين قبل أي توسيع. إن لم يوفّر وقتًا واضحًا، نتوقف ونقول ذلك.',
      'We start with one workflow on your real documents and measure it for two weeks before widening anything. If it does not save clear time, we stop and say so.'),
    T('كل قرار آلي يُسجَّل: ما قرأه النظام، وما استخرجه، وما قرره، ومن راجعه. السجل يبقى عندك حتى لو أوقفت الخدمة.',
      'Every automated decision is logged: what the system read, what it extracted, what it decided, and who reviewed it. The log stays with you even if you stop the service.'),
    T('التشغيل', 'Deployment'),
    T('سحابي أو داخل شبكتك، وبنفس الواجهة في الحالتين.',
      'Cloud or inside your network, with the same interface either way.'),
    T('المكان', 'Where'), T('القاهرة ونيويورك', 'Cairo and New York'),
    T('التواصل', 'Contact'), T('hello@vectorflow.example', 'hello@vectorflow.example'),
    T('العرض التوضيحي', 'Demo'), T('أسبوعان على مستنداتك', 'Two weeks on your documents'),
)

CART = """
<section class="pg-flow">
  <p class="pg-step-k">%s</p>
  <h1>%s</h1>
  <p class="pg-sub">%s</p>
  <div class="pg-cols">
    <div class="pg-panel">
      <div class="pg-line" style="grid-template-columns:1fr auto">
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="pg-qty"><button type="button" aria-label="minus">−</button><span class="pg-ltr">1</span><button type="button" aria-label="plus">+</button></div>
        </div>
        <div class="pg-amt">%s</div>
      </div>
      <div class="pg-line" style="grid-template-columns:1fr auto">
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
      <a class="pg-pay" href="payment.html">%s</a>
      <p class="pg-demo">%s<br>%s</p>
    </div>
  </div>
</section>
""" % (
    T('الخطوة 01 / 03', 'STEP 01 / 03'),
    T('طلبك', 'Your order'),
    T('يبدأ التشغيل بعد تأكيد الدفع، ويُفتح لك مسار عمل واحد في أول يوم عمل.',
      'Setup starts once payment clears, and one workflow is opened for you on the first working day.'),
    T('مقعد توجيه المستندات', 'Document routing seat'), T('شهري · مستخدم واحد', 'Monthly · one user'), fmt_ar(3200),
    T('تأهيل أولي', 'Initial onboarding'), T('أسبوعان مع فريقنا', 'Two weeks with our team'), fmt_ar(1500),
    T('ملخص الطلب', 'Order summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(4700),
    T('التوصيل', 'Delivery'), fmt_ar(0),
    T('الإجمالي', 'Total due'), fmt_ar(4700),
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
    T('ادفع %s' % fmt_ar(4700), 'Pay EGP 4,700'),
    T('ملخص الطلب', 'Order summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(4700),
    T('التوصيل', 'Delivery'), fmt_ar(0),
    T('الإجمالي', 'Total due'), fmt_ar(4700),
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
      <div class="pg-line" style="grid-template-columns:1fr auto">
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="pg-qty"><span class="pg-ltr">1</span></div>
        </div>
        <div class="pg-amt">%s</div>
      </div>
      <div class="pg-line" style="grid-template-columns:1fr auto">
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
      <div class="pg-row"><span>%s</span><span class="pg-ltr">#VF-6614</span></div>
      <span class="pg-status"><i></i>%s</span>
      <p class="pg-demo">%s</p>
      <a class="pg-pay" href="index.html">%s</a>
    </div>
  </div>
</section>
""" % (
    T('الخطوة 03 / 03', 'STEP 03 / 03'),
    T('تم استلام طلبك', 'Order received'),
    T('سنرسل رسالة عند تأكيد التحويل، ويُفتح المقعد بعدها في أول يوم عمل.',
      'We text you when the transfer clears, and the seat is opened on the first working day.'),
    T('مقعد توجيه المستندات', 'Document routing seat'), T('شهري · مستخدم واحد', 'Monthly · one user'), fmt_ar(3200),
    T('تأهيل أولي', 'Initial onboarding'), T('أسبوعان مع فريقنا', 'Two weeks with our team'), fmt_ar(1500),
    T('ملخص الطلب', 'Order summary'),
    T('المجموع الفرعي', 'Subtotal'), fmt_ar(4700),
    T('التوصيل', 'Delivery'), fmt_ar(0),
    T('الإجمالي', 'Total due'), fmt_ar(4700),
    T('رقم الطلب', 'Order number'), T('قيد التأكيد', 'Pending confirmation'),
    T('سنرسل رسالة عند تأكيد التحويل، ويُفتح المقعد بعدها.', 'We text you when the transfer clears, and the seat is opened after that.'),
    T('العودة إلى الرئيسية', 'Back to the site'),
)

EXTRA_CSS = """
  .pg-unit{margin:6px 0 0;font-family:var(--pg-ui);font-size:12px;color:var(--pg-muted)}
  .pg-dbox{background:var(--pg-card);border:1px solid var(--pg-line);border-radius:var(--pg-radius);padding:26px 24px}
  .pg-nodes{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-top:16px}
  .pg-node{font-family:var(--pg-ui);font-weight:600;font-size:13px;padding:9px 14px;border:1px solid var(--pg-line);border-radius:999px;color:var(--pg-ink);background:var(--pg-soft)}
  .pg-node-on{border-color:var(--pg-accent);color:var(--pg-accent);background:transparent}
  .pg-arrow{color:var(--pg-muted);font-size:14px}
  .pg-cap{margin:16px 0 0;font-family:var(--pg-ui);font-size:13px;line-height:1.7;color:var(--pg-muted)}
  .pg-detail{align-items:center}
"""

CFG = dict(
    slug='vectorflow',
    extra_css=EXTRA_CSS,
    vars=VARS,
    pagebar=PAGEBAR,
    step_ar=('السلة', 'الدفع', 'الإيصال'), step_en=('Cart', 'Payment', 'Receipt'),
    checkout_nav=(r'<nav class="nav">.*?</nav>', '%s'),
    navmap=[('href="#top"', 'href="index.html"'),
            ('href="#solutions"', 'href="catalog.html"'),
            ('href="#routing"', 'href="details.html"'),
            ('href="#company"', 'href="about.html"'),
            ('href="#demo"', 'href="about.html"')],
    shop='catalog.html', detail='details.html', about='about.html',
    shop_title=('فيكتورفلو — الحلول', 'VECTORFLOW — Solutions'),
    detail_title=('فيكتورفلو — توجيه المستندات', 'VECTORFLOW — Document routing'),
    about_title=('فيكتورفلو — الشركة والتواصل', 'VECTORFLOW — Company & contact'),
    cart_title=('فيكتورفلو — السلة', 'VECTORFLOW — Your cart'),
    pay_title=('فيكتورفلو — الدفع', 'VECTORFLOW — Payment'),
    receipt_title=('فيكتورفلو — الإيصال', 'VECTORFLOW — Receipt'),
    shop_body=CATALOG, detail_body=DETAILS, about_body=ABOUT,
    cart_body=CART, pay_body=PAY, receipt_body=RECEIPT,
)

if __name__ == '__main__':
    run(CFG)
