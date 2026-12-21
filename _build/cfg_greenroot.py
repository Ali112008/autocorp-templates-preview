# -*- coding: utf-8 -*-
import sys, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pages_gen import T, run
from money import fmt_ar, price

VARS = """
  --pg-ink:#173D30; --pg-bg:#FAF6EB; --pg-card:#FFFDF7; --pg-soft:#DFE9D7; --pg-line:#DCD8C6;
  --pg-accent:#173D30; --pg-on-accent:#FFFCF5; --pg-muted:#567260;
  --pg-display:var(--serif); --pg-ui:var(--ui);
  --pg-radius:16px; --pg-radius-btn:999px;
  --pg-bar:#173D30; --pg-barline:#173D30; --pg-bartext:#FFFCF5;
"""

PAGEBAR = """  <a href="index.html"><span data-ar="الرئيسية" data-en="Home">الرئيسية</span></a>
  <a href="shop.html"><span data-ar="متجر المزرعة" data-en="Farm shop">متجر المزرعة</span></a>
  <a href="box.html"><span data-ar="صندوق المحصول" data-en="Harvest box">صندوق المحصول</span></a>
  <a href="about.html"><span data-ar="من نحن" data-en="About">من نحن</span></a>
  <a href="cart.html"><span data-ar="السلة" data-en="Cart">السلة</span></a>
"""

def card(img, alt, name_ar, name_en, price, desc_ar, desc_en, link):
    return """
    <article class="card">
      <div class="ph"><img src="img/%s" alt="%s"></div>
      <div class="body">
        <div class="row"><h2>%s</h2><span class="price">%s</span></div>
        <p>%s</p>
        <a class="go" href="%s">%s</a>
      </div>
    </article>""" % (img, alt, T(name_ar, name_en), price, T(desc_ar, desc_en), link,
                     T('شوف التفاصيل ←', 'See details →'))

SHOP = """
<section class="sheet">
  <p class="kicker">%s</p>
  <h1>%s</h1>
  <p class="lead">%s</p>
  <div class="cards">%s
  </div>
</section>
""" % (
    T('متجر المزرعة', 'Farm shop'),
    T('ما يخرج من الأرض هذا الأسبوع.', 'What is coming out of the ground this week.'),
    T('يُقطف كل شيء صباح اليوم السابق للتسليم، ويُعبَّأ في اليوم نفسه. تتغير الكميات مع الموسم، وتُحدَّث الصفحة كل خميس. الأسعار بالجنيه المصري.',
      'Everything is picked the morning before delivery and packed the same day. Quantities follow the season, so this page updates every Thursday. Prices in dollars.'),
    card('harvest-box.jpg', 'A wooden box packed with the week harvest', 'صندوق المحصول', 'The Harvest Box', '$32',
         'من 7 إلى 9 أصناف موسمية، تكفي أسرة من 3 إلى 4 أفراد.', 'Seven to nine seasonal kinds, enough for a household of three or four.', 'box.html')
  + card('rainbow-carrots.jpg', 'Rainbow carrots with their tops on', 'جزر بألوان قوس قزح', 'Rainbow carrots', '$6',
         'حلو المذاق، مقرمش، وبرائحة الأرض.', 'Sweet, crisp, and still smelling of soil.', 'box.html')
  + card('garden-greens.jpg', 'A bundle of garden greens', 'خضرة البستان', 'Garden greens', '$5',
         'أوراق طرية تُقطف باكرًا قبل أن ترتفع الشمس.', 'Tender leaves picked early, before the sun climbs.', 'box.html')
  + card('harvest-basket.jpg', 'A basket of mixed harvest', 'سلة الحصاد', 'Harvest basket', '$18',
         'تشكيلة أصغر، 5 أصناف، تناسب أسبوعًا خفيفًا.', 'A smaller mix, five kinds, good for a light week.', 'box.html')
)

DETAIL = """
<section class="sheet">
  <p class="kicker">%s</p>
  <div class="detail">
    <div class="shot"><img src="img/harvest-box.jpg" alt="A wooden box packed with the week harvest"></div>
    <div>
      <h2>%s</h2>
      <div class="money">$32</div>
      <p>%s</p>
      <ul class="chips"><li>%s</li><li>%s</li><li>%s</li></ul>
      <ul class="facts">
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
        <li><span>%s</span><span>%s</span></li>
      </ul>
      <a class="cta" href="cart.html">%s</a>
      <a class="ghost" href="shop.html">%s</a>
    </div>
  </div>
</section>
""" % (
    T('من متجر المزرعة', 'From the farm shop'),
    T('صندوق المحصول', 'The Harvest Box'),
    T('يُجمَّع الصندوق بحسب ما نضج فعلًا في الأسبوع. قد تجد جزرًا بألوانه، وبنجرًا، وكرنبًا، وخضرة، وكوسى صغيرة؛ وقد يحمل الأسبوع التالي بازلاء وباذنجانًا. لا يوجد صنف مضمون، وهذا هو المقصود: الصندوق يتبع الأرض لا القائمة.',
      'The box is put together from whatever actually ripened that week. You may find rainbow carrots, beets, cabbage, greens and baby courgette; the week after it might hold peas and aubergine. Nothing is guaranteed, and that is the point: the box follows the ground, not a list.'),
    T('٧–٩ أصناف', '7–9 kinds'), T('وادي هدسون', 'Hudson Valley'), T('أسبوعي', 'Weekly'),
    T('الوزن', 'Weight'), T('٦ كجم تقريبًا', 'Around 6 kg'),
    T('التوصيل', 'Delivery'), T('الخميس إلى السبت', 'Thursday to Saturday'),
    T('يكفي', 'Serves'), T('بيت من ٣ إلى ٤', 'A household of 3 to 4'),
    T('أضف إلى السلة', 'Add to cart'),
    T('رجوع للمتجر', 'Back to the shop'),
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
    T('من نحن', 'About us'),
    T('مزرعة صغيرة، وحصاد بيتوزّع قريب.', 'A small farm, a harvest that stays close to home.'),
    T('جرينروت مزرعة عائلية في وادي هدسون، تزرع في مساحة صغيرة وتتعامل مع كشك واحد وفريق توصيل واحد. لا يوجد مخزن وسيط: ما يُقطف صباحًا يُعبَّأ بعد الظهر ويصل إلى بيوت المشتركين.',
      'Greenroot is a family farm in the Hudson Valley, growing on a small plot and working with one stall and one delivery run. Nothing sits in a middle warehouse: what is picked in the morning is packed in the afternoon and goes to members homes.'),
    T('الأرض', 'The land'),
    T('نزرع بالتناوب على شرائط ضيقة، ونترك جزءًا من الأرض مستريحًا كل موسم. دون مبيدات حشرية، والسماد من المزرعة نفسها.',
      'We rotate on narrow strips and rest part of the land every season. No insecticides, and the compost comes from the farm itself.'),
    T('الاشتراك مفتوح طوال السنة، ويمكن إيقافه أسبوعًا بأسبوع دون ذكر سبب. نسلّم من الخميس إلى السبت في وادي هدسون وضواحيه.',
      'The share is open all year and you can pause it week by week without giving a reason. We deliver Thursday to Saturday across the Hudson Valley.'),
    T('تواصل معنا', 'Get in touch'),
    T('كشك المزرعة مفتوح من الأربعاء إلى السبت. إن كان لديك سؤال عن الاشتراك أو التوصيل، راسلنا ونرد في اليوم نفسه.',
      'The farm stall is open Wednesday to Saturday. For anything about the share or delivery, write to us and we answer the same day.'),
    T('الكشك', 'The stall'), T('وادي هدسون، نيويورك', 'Hudson Valley, New York'),
    T('المواعيد', 'Hours'), T('الأربع إلى السبت، ٩–٥', 'Wednesday to Saturday, 9–5'),
    T('التوصيل', 'Delivery'), T('الخميس إلى السبت', 'Thursday to Saturday'),
)

CART = """
<section class="flow">
  <p class="step-k">%s</p>
  <h1>%s</h1>
  <p class="sub">%s</p>
  <div class="cols">
    <div class="panel">
      <div class="line">
        <div class="ph"><img src="img/harvest-box.jpg" alt="The Harvest Box"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="qty"><button type="button" aria-label="minus">−</button><span class="ltr">1</span><button type="button" aria-label="plus">+</button></div>
        </div>
        <div class="amt">$32.00</div>
      </div>
      <div class="line">
        <div class="ph"><img src="img/rainbow-carrots.jpg" alt="Rainbow carrots"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="qty"><button type="button" aria-label="minus">−</button><span class="ltr">1</span><button type="button" aria-label="plus">+</button></div>
        </div>
        <div class="amt">$6.00</div>
      </div>
    </div>
    <div class="panel sum">
      <h2>%s</h2>
      <div class="row"><span>%s</span><span>$38.00</span></div>
      <div class="row"><span>%s</span><span>$4.00</span></div>
      <div class="row total"><span>%s</span><span>$42.00</span></div>
      <a class="pay-btn" href="payment.html">%s</a>
      <p class="demo">%s<br>%s</p>
    </div>
  </div>
</section>
""" % (
    T('الخطوة 01 / 03', 'STEP 01 / 03'),
    T('حصادك', 'Your harvest'),
    T('ملاحظة صغيرة قبل المتابعة: يُجمَّع الصندوق صباح الخميس.', 'One small thing before you go on: the box is packed on Thursday morning.'),
    T('صندوق المحصول', 'The Harvest Box'), T('٧–٩ أصناف موسمية · ٦ كجم', '7–9 seasonal kinds · 6 kg'),
    T('جزر بألوان قوس قزح', 'Rainbow carrots'), T('ربطة، تُقطف باكرًا', 'One bunch, picked early'),
    T('ملخص الطلب', 'Order summary'),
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
      <div class="row"><span>%s</span><span>$38.00</span></div>
      <div class="row"><span>%s</span><span>$4.00</span></div>
      <div class="row total"><span>%s</span><span>$42.00</span></div>
      <p class="demo">%s<br>%s</p>
    </div>
  </div>
</section>
""" % (
    T('الخطوة 02 / 03', 'STEP 02 / 03'),
    T('اختر طريقة الدفع', 'Choose how to pay'),
    T('الحصاد محجوز لك لحد ما تأكد الطلب.', 'Your harvest is held until you confirm the order.'),
    T('العودة إلى السلة', '← Back to cart'),
    T('فودافون كاش', 'Vodafone Cash'), T('إنستاباي', 'InstaPay'), T('بطاقة', 'Card'), T('الدفع عند الاستلام', 'Cash on delivery'),
    T('افتح تطبيق المحفظة واختر «تحويل إلى رقم».', 'Open the wallet app and choose transfer to a number.'),
    T('أرسل المبلغ إلى الرقم أدناه، واحتفظ بصورة التحويل.', 'Send the amount to the number below and keep the transfer receipt.'),
    T('ارفع الصورة هنا، واضغط «ادفع». يتأكد الطلب يدويًا خلال دقائق.', 'Upload the picture here and press pay. The order is confirmed by hand within minutes.'),
    T('نسخ الرقم', 'Copy number'),
    T('ارفع صورة التحويل', 'Attach sample receipt'),
    T('الدفع لا يتأكد فورًا؛ إن كانت الصورة غير واضحة نتواصل معك على رقمك.', 'Payment is not instant; if the picture is unclear we call the number on your order.'),
    T('ادفع %s' % fmt_ar(230), 'Pay EGP 230'),
    T('ملخص الطلب', 'Order summary'),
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
        <div class="ph"><img src="img/harvest-box.jpg" alt="The Harvest Box"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="qty"><span class="ltr">1</span></div>
        </div>
        <div class="amt">$32.00</div>
      </div>
      <div class="line">
        <div class="ph"><img src="img/rainbow-carrots.jpg" alt="Rainbow carrots"></div>
        <div>
          <h3>%s</h3>
          <p>%s</p>
          <div class="qty"><span class="ltr">1</span></div>
        </div>
        <div class="amt">$6.00</div>
      </div>
    </div>
    <div class="panel sum">
      <h2>%s</h2>
      <div class="row"><span>%s</span><span>$38.00</span></div>
      <div class="row"><span>%s</span><span>$4.00</span></div>
      <div class="row total"><span>%s</span><span>$42.00</span></div>
      <div class="row"><span>%s</span><span class="ltr">#GR-2048</span></div>
      <span class="status"><i></i>%s</span>
      <p class="demo">%s</p>
      <a class="pay-btn" href="index.html">%s</a>
    </div>
  </div>
</section>
""" % (
    T('الخطوة 03 / 03', 'STEP 03 / 03'),
    T('تم استلام طلبك', 'Order received'),
    T('يُعبَّأ الحصاد صباح الخميس، والتوصيل من الخميس إلى السبت.', 'Your harvest is packed Thursday morning, delivered Thursday to Saturday.'),
    T('صندوق المحصول', 'The Harvest Box'), T('٧–٩ أصناف موسمية · ٦ كجم', '7–9 seasonal kinds · 6 kg'),
    T('جزر بألوان قوس قزح', 'Rainbow carrots'), T('ربطة، تُقطف باكرًا', 'One bunch, picked early'),
    T('ملخص الطلب', 'Order summary'),
    T('المجموع الفرعي', 'Subtotal'), T('التوصيل', 'Delivery'), T('الإجمالي', 'Total due'),
    T('رقم الطلب', 'Order number'), T('قيد التأكيد', 'Pending confirmation'),
    T('هنبعتلك رسالة على رقمك أول ما نأكد التحويل، والطلب يبدأ يتجهز بعدها.', 'We text the number on your order as soon as the transfer is confirmed, and the box goes into packing.'),
    T('العودة إلى الرئيسية', 'Back to the site'),
)

CFG = dict(
    slug='greenroot',
    vars=VARS,
    pagebar=PAGEBAR,
    step_ar=('السلة','الدفع','الإيصال'), step_en=('Cart','Payment','Receipt'),
    checkout_nav=(r'<nav class="links">.*?</nav>', '%s'),
    navmap=[('href="#" aria-current="page"', 'href="index.html" aria-current="page"'),
            ('href="#items"', 'href="shop.html"'),
            ('href="#story"', 'href="about.html"')],
    shop='shop.html', detail='box.html', about='about.html',
    shop_title=('جرينروت — متجر المزرعة', 'GREENROOT — Farm shop'),
    detail_title=('جرينروت — صندوق المحصول', 'GREENROOT — The Harvest Box'),
    about_title=('جرينروت — من نحن', 'GREENROOT — About & contact'),
    cart_title=('جرينروت — السلة', 'GREENROOT — Your cart'),
    pay_title=('جرينروت — الدفع', 'GREENROOT — Payment'),
    receipt_title=('جرينروت — الإيصال', 'GREENROOT — Receipt'),
    shop_body=SHOP, detail_body=DETAIL, about_body=ABOUT,
    cart_body=CART, pay_body=PAY, receipt_body=RECEIPT,
)

if __name__ == '__main__':
    run(CFG)
