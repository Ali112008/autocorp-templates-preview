# -*- coding: utf-8 -*-
"""Working cart, checkout and receipt for the nine templates (CARTPULSE is the model).

Ali, 21 Dec 7:14 pm: the purchase flow CARTPULSE got has to run in all nine, each
with its own products, prices, delivery fee and order prefix. This script:

  1. writes templates/<slug>/shop.js (cart in localStorage, order number, validation);
  2. rewrites <main> on cart.html / payment.html / receipt.html to host it;
  3. adds «أضف إلى السلة» + «اشترِ الآن» to every shop card and to the detail page,
     with ?p=<id> variants on the detail page.

Idempotent. Run after mobile_nav.py, then buybar.py.
"""
import io, os, re, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mobile_nav import T as NAV

ROOT = '/downloads/bundle/templates'

# slug: shop page, detail page, order prefix, delivery, products
C = {
 'roastline': dict(shop='menu.html', detail='item.html', prefix='RL', delivery=40, kind='menu',
   products=[
     dict(id='flatwhite', img='img/roastline-flat-white-coffee-b54c5f60.jpg', price=95,
          ar='فلات وايت', en='Flat white', note_ar='قهوة محمّصة عندنا', note_en='Our own roast'),
     dict(id='croissant', img='img/roastline-croissant-closeup-9d4f5919.jpg', price=140,
          ar='كرواسون بالزبدة', en='Butter croissant', note_ar='مخبوز هذا الصباح', note_en='Baked this morning'),
     dict(id='choc', img='img/roastline-croissant-board-coffee-1a0ed7ad.jpg', price=180,
          ar='خبز بالشوكولاتة الداكنة', en='Dark chocolate bread', note_ar='يُقدَّم دافئًا', note_en='Served warm'),
   ]),
 'greenroot': dict(shop='shop.html', detail='box.html', prefix='GR', delivery=30, kind='grocery',
   products=[
     dict(id='harvest', img='img/harvest-box.jpg', price=165, ar='صندوق المحصول', en='The Harvest Box',
          note_ar='من 7 إلى 9 أصناف موسمية', note_en='7 to 9 seasonal items'),
     dict(id='carrots', img='img/rainbow-carrots.jpg', price=35, ar='جزر بألوان قوس قزح', en='Rainbow carrots',
          note_ar='حلو المذاق ومقرمش', note_en='Sweet and crisp'),
     dict(id='greens', img='img/garden-greens.jpg', price=30, ar='خضرة البستان', en='Garden greens',
          note_ar='تُقطف باكرًا', note_en='Picked early'),
     dict(id='basket', img='img/harvest-basket.jpg', price=95, ar='سلة الحصاد', en='Harvest basket',
          note_ar='5 أصناف', note_en='5 items'),
   ]),
 'sizzle': dict(shop='menu.html', detail='dish.html', prefix='SZ', delivery=45, kind='menu',
   products=[
     dict(id='double', img='img/double-smash.jpg', price=265, ar='برغر مزدوج', en='The Double Smash',
          note_ar='قطعتا لحم وجبن أمريكي', note_en='Two patties, American cheese'),
     dict(id='hotbird', img='img/hot-bird.jpg', price=215, ar='دجاج حار', en='The Hot Bird',
          note_ar='دجاج مقرمش وسلاو بارد', note_en='Crispy chicken, cool slaw'),
     dict(id='fries', img='img/loaded-fries.jpg', price=130, ar='بطاطس محمّلة', en='Loaded fries',
          note_ar='جبن شيدر وصوص خاص', note_en='Cheddar and our own sauce'),
   ]),
 'maison-form': dict(shop='catalog.html', detail='details.html', prefix='MF', delivery=90, kind='catalog',
   products=[
     dict(id='coat', img='img/maison-form-woman-coat-concrete-862e1883.jpg', price=4800, ar='معطف بقصة نظيفة', en='The Line Coat',
          note_ar='صوف فحمي · مقاس 38', note_en='Charcoal wool · size 38'),
     dict(id='trouser', img='img/maison-form-trousers-detail-35488821.jpg', price=1900, ar='بنطال بقصة مستقيمة', en='The Column Trouser',
          note_ar='مبرد أسود · مقاس 38', note_en='Black twill · size 38'),
     dict(id='shirt', img='img/maison-form-woman-white-shirt-f143f732.jpg', price=1250, ar='قميص الطيّة', en='The Fold Shirt',
          note_ar='بوبلين عاجي', note_en='Ivory poplin'),
   ]),
 'canvas-ed': dict(shop='catalog.html', detail='details.html', prefix='CE', delivery=0, kind='catalog',
   products=[
     dict(id='research', img='img/canvas-ed-hands-cards-planning-f512e18d.jpg', price=2400, ar='أساسيات بحث المستخدم', en='User Research Foundations',
          note_ar='تبدأ 12 يناير', note_en='Starts 12 January'),
     dict(id='data', img='img/canvas-ed-workshop-table-bc667c36.jpg', price=2400, ar='قصص بيانات مؤثرة', en='Data Stories That Work',
          note_ar='دفعة صغيرة', note_en='Small cohort'),
     dict(id='writing', img='img/canvas-ed-hero-desk-flatlay-1efa43cc.jpg', price=2400, ar='الكتابة للمنتجات الرقمية', en='Writing for Digital Products',
          note_ar='مشروع واحد يُراجَع', note_en='One reviewed project'),
   ]),
 'pulse-lab': dict(shop='catalog.html', detail='details.html', prefix='PL', delivery=0, kind='catalog',
   products=[
     dict(id='strength', img='img/pulse-lab-gym-interior-cb5f8a8b.jpg', price=300, ar='القوة', en='Strength',
          note_ar='تمارين مركبة مع مدرب', note_en='Compound work with a coach'),
     dict(id='engine', img='img/pulse-lab-group-class-bikes-326b7d17.jpg', price=300, ar='التحمّل', en='Engine',
          note_ar='فواصل محسوبة على الدراجة', note_en='Measured intervals on the bike'),
     dict(id='reset', img='img/pulse-lab-treatment-room-47e17a6a.jpg', price=300, ar='الاستشفاء', en='Reset',
          note_ar='حركة وتنفس واستشفاء', note_en='Movement, breath and recovery'),
   ]),
 'lumina-care': dict(shop='services.html', detail='visit.html', prefix='LC', delivery=0, kind='clinic',
   products=[
     dict(id='primary', img='img/lumina-care-consultation-two-people-9d635ebc.jpg', price=450, ar='زيارة رعاية أولية', en='Primary care visit',
          note_ar='فحص كامل ومراجعة التحاليل', note_en='Full check and lab review'),
     dict(id='dental', img='img/lumina-care-treatment-room-6fedffec.jpg', price=300, ar='فحص أسنان', en='Dental check',
          note_ar='فحص وتنظيف', note_en='Check and clean'),
     dict(id='followup', img='img/lumina-care-clinical-team-8510dce8.jpg', price=700, ar='متابعة بعد العلاج', en='Follow-up visit',
          note_ar='بعد أسبوعين مع الطبيب نفسه', note_en='Two weeks later, same doctor'),
   ]),
 'atelier-estates': dict(shop='residences.html', detail='residence.html', prefix='AE', delivery=150, kind='viewing',
   products=[
     dict(id='laurel', img='img/atelier-estates-architecture-house-day-aa384625.jpg', price=1500, ar='معاينة خاصة — بيت الغار', en='Private viewing — The Laurel House',
          note_ar='زيارة ساعة مع شريك المكتب', note_en='One hour with the studio partner'),
     dict(id='courtyard', img='img/atelier-estates-architecture-house-dusk-a4796885.jpg', price=1500, ar='معاينة خاصة — الفناء رقم 7', en='Private viewing — Courtyard No. 7',
          note_ar='زيارة ساعة مع شريك المكتب', note_en='One hour with the studio partner'),
     dict(id='ridge', img='img/atelier-estates-architecture-house-pool-da32fb4b.jpg', price=1500, ar='معاينة خاصة — بيت حافة الجبل', en='Private viewing — The Ridge House',
          note_ar='زيارة ساعة مع شريك المكتب', note_en='One hour with the studio partner'),
   ]),
 'vectorflow': dict(shop='catalog.html', detail='details.html', prefix='VF', delivery=0, kind='catalog',
   products=[
     dict(id='triage', img='', price=3200, ar='تصنيف الطلبات', en='Intake triage',
          note_ar='لكل مقعد · شهر', note_en='Per seat · month'),
     dict(id='routing', img='', price=3200, ar='توجيه المستندات', en='Document routing',
          note_ar='لكل مقعد · شهر', note_en='Per seat · month'),
     dict(id='review', img='', price=900, ar='مراجعة بشرية', en='Human review',
          note_ar='لكل تدقيق', note_en='Per audit'),
   ]),
}

LABEL = dict(
  cart=('السلة', 'Cart'), pay=('الدفع', 'Payment'), receipt=('الإيصال', 'Receipt'),
  cart_h=('طلبك', 'Your order'), pay_h=('إتمام الطلب', 'Checkout'), receipt_h=('تم استلام طلبك', 'Order received'),
  cart_sub=('راجع الأصناف والكميات، ثم تابع إلى الدفع.', 'Check the items and quantities, then continue to payment.'),
  pay_sub=('أكمل بياناتك، واختر طريقة الدفع، ثم أكّد الطلب.', 'Complete your details, pick a payment method, then confirm the order.'),
  receipt_sub=('احتفظ برقم الطلب. الطلب تجريبي ولا يُحصَّل أي مبلغ.', 'Keep the order number. This is a demo order and no money is taken.'),
)

CSS = '''<style id="shop-css">
  #sh-root{max-width:1180px;margin:0 auto;padding:34px 48px 120px;font-family:var(--pg-ui, system-ui);color:var(--pg-ink)}
  #sh-root .sh-k{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--pg-accent);font-weight:600;margin:0}
  #sh-root h1{font-family:var(--pg-display, var(--pg-ui));font-weight:400;font-size:clamp(30px,4vw,52px);line-height:1.1;margin:10px 0 0}
  #sh-root .sh-sub{margin:10px 0 0;font-size:16px;line-height:1.7;color:var(--pg-muted)}
  #sh-root .sh-grid{display:grid;grid-template-columns:1.55fr 1fr;gap:26px;align-items:start;margin-top:28px}
  #sh-root .sh-panel{background:var(--pg-card);border:1px solid var(--pg-line);border-radius:var(--pg-radius);padding:6px 22px}
  #sh-root .sh-row{display:grid;grid-template-columns:88px 1fr auto;gap:16px;align-items:center;padding:16px 0;border-bottom:1px solid var(--pg-line)}
  #sh-root .sh-row:last-child{border-bottom:0}
  #sh-root .sh-thumb{width:88px;height:66px;border-radius:calc(var(--pg-radius) - 2px);overflow:hidden;background:var(--pg-soft);
    display:flex;align-items:center;justify-content:center;font-size:11px;color:var(--pg-muted)}
  #sh-root .sh-thumb img{width:100%;height:100%;object-fit:cover;display:block}
  #sh-root h3{font-family:var(--pg-display, var(--pg-ui));font-weight:400;font-size:19px;line-height:1.25;margin:0}
  #sh-root .sh-note{margin:4px 0 0;font-size:13px;color:var(--pg-muted)}
  #sh-root .sh-qty{display:inline-flex;align-items:center;gap:10px;margin-top:8px;font-weight:600;font-size:14px}
  #sh-root .sh-qty button{width:28px;height:28px;border:1px solid var(--pg-line);border-radius:var(--pg-radius-btn);
    background:var(--pg-soft);color:var(--pg-ink);font-size:15px;cursor:pointer}
  #sh-root .sh-amt{font-weight:600;font-size:15px;white-space:nowrap;direction:ltr;unicode-bidi:isolate}
  #sh-root .sh-sum h2{font-family:var(--pg-display, var(--pg-ui));font-weight:400;font-size:24px;margin:14px 0 4px}
  #sh-root .sh-line{display:flex;justify-content:space-between;gap:12px;padding:9px 0;font-size:14px;color:var(--pg-muted);border-bottom:1px solid var(--pg-line)}
  #sh-root .sh-line.sh-total{font-weight:600;font-size:16px;color:var(--pg-ink);border-bottom:0;padding-top:12px}
  #sh-root .sh-btn{display:block;width:100%;text-align:center;margin-top:14px;background:var(--pg-accent);color:var(--pg-on-accent);
    font-family:var(--pg-ui);font-weight:600;font-size:15px;padding:14px 20px;border:0;border-radius:var(--pg-radius-btn);cursor:pointer;text-decoration:none}
  #sh-root .sh-btn[disabled]{opacity:.45;cursor:not-allowed}
  #sh-root .sh-demo{margin-top:18px;font-size:12px;line-height:1.7;color:var(--pg-muted);border-top:1px solid var(--pg-line);padding-top:12px}
  #sh-root .sh-empty{text-align:center;padding:40px 10px}
  #sh-root .sh-empty h2{font-family:var(--pg-display, var(--pg-ui));font-weight:400;font-size:26px;margin:0 0 8px}
  #sh-root .sh-empty p{margin:0 0 18px;color:var(--pg-muted)}
  #sh-root .sh-empty a{display:inline-block;background:var(--pg-accent);color:var(--pg-on-accent);font-weight:600;
    padding:12px 22px;border-radius:var(--pg-radius-btn);text-decoration:none}
  #sh-root .sh-field{display:block;margin-top:14px}
  #sh-root .sh-field span{display:block;font-size:13px;font-weight:600;margin-bottom:6px}
  #sh-root .sh-field input{width:100%;box-sizing:border-box;padding:12px 14px;font-family:var(--pg-ui);font-size:15px;
    color:var(--pg-ink);background:var(--pg-bg);border:1px solid var(--pg-line);border-radius:var(--pg-radius-btn)}
  #sh-root .sh-methods{display:grid;gap:8px;margin-top:10px}
  #sh-root .sh-method{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:12px 14px;
    border:1px solid var(--pg-line);border-radius:var(--pg-radius-btn);background:var(--pg-card);font-size:14px;cursor:pointer}
  #sh-root .sh-method:has(input:checked){border-color:var(--pg-accent);color:var(--pg-accent)}
  #sh-root .sh-formnote{margin:12px 0 0;font-size:13px;color:var(--pg-muted);min-height:20px}
  #sh-root .sh-h2{font-family:var(--pg-display, var(--pg-ui));font-weight:400;font-size:22px;margin:16px 0 0}
  #sh-root .sh-receipt{max-width:640px;margin:0 auto;background:var(--pg-card);border:1px solid var(--pg-line);
    border-radius:var(--pg-radius);padding:26px 28px}
  #sh-root .sh-receipt h1{font-size:clamp(26px,3.4vw,38px);margin:0}
  #sh-root .sh-no{font-family:var(--pg-ui);font-weight:600;font-size:14px;color:var(--pg-accent);margin:6px 0 16px;direction:ltr;unicode-bidi:isolate}
  #sh-root .sh-meta{margin:14px 0 0;font-size:13px;line-height:1.8;color:var(--pg-muted)}
  .sh-card-actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
  .sh-card-actions button{font-family:var(--pg-ui);font-weight:600;font-size:13px;padding:10px 16px;cursor:pointer;
    border-radius:var(--pg-radius-btn);border:1px solid var(--pg-accent)}
  .sh-card-actions .sh-add{background:transparent;color:var(--pg-accent)}
  .sh-card-actions .sh-buy{background:var(--pg-accent);color:var(--pg-on-accent)}
  @media (max-width:759px){
    #sh-root{padding:22px 18px 110px}
    #sh-root .sh-grid{grid-template-columns:1fr;gap:18px}
    #sh-root .sh-row{grid-template-columns:64px 1fr auto;gap:12px}
    #sh-root .sh-thumb{width:64px;height:58px}
  }
</style>'''

def js(cfg):
    prods = json.dumps({p['id']: p for p in cfg['products']}, ensure_ascii=False)
    return '''/* %(slug)s — working cart, checkout and order flow (localStorage).
   Same model as CARTPULSE; products, delivery and the order prefix are this template's own. */
(function () {
  var KEY = '%(slug)s_cart_v1', ORD = '%(slug)s_orders_v1', SEQ = '%(slug)s_seq_v1';
  var PREFIX = '%(prefix)s', DELIVERY = %(delivery)d;
  var PRODUCTS = %(prods)s;
  var METHODS = [
    { id: 'vodafone', ar: 'فودافون كاش', en: 'Vodafone Cash' },
    { id: 'instapay', ar: 'إنستا باي', en: 'InstaPay' },
    { id: 'card', ar: 'بطاقة ائتمان أو خصم', en: 'Credit / debit card' },
    { id: 'wallet', ar: 'آبل باي / جوجل باي', en: 'Apple Pay / Google Pay' },
    { id: 'cod', ar: 'الدفع عند الاستلام', en: 'Cash on delivery' }
  ];
  function isEN() { return document.documentElement.lang === 'en'; }
  function L(ar, en) { return isEN() ? en : ar; }
  function read(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v === null ? d : v; } catch (e) { return d; } }
  function write(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function cart() { return read(KEY, []); }
  function money(n) { return '<span dir="ltr" style="unicode-bidi:isolate">EGP ' + n.toLocaleString('en-US') + '</span>'; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function nm(it) { return isEN() ? it.en : it.ar; }
  function nt(it) { return isEN() ? it.note_en : it.note_ar; }
  function subtotal(c) { return c.reduce(function (s, i) { return s + i.price * i.qty; }, 0); }
  function count() { return cart().reduce(function (s, i) { return s + i.qty; }, 0); }

  function badge() {
    var n = count(), mc = document.querySelector('.mnav .mcart .mcount');
    if (mc) { mc.hidden = !n; mc.textContent = n ? String(n) : ''; }
    var pill = document.querySelector('.mnav .mcart');
    if (pill) pill.setAttribute('aria-label', L('السلة (' + n + ')', 'Cart (' + n + ')'));
  }
  function add(p) {
    var c = cart(), hit = null;
    for (var i = 0; i < c.length; i++) if (c[i].id === p.id) hit = c[i];
    if (hit) hit.qty += 1; else { p.qty = 1; c.push(p); }
    write(KEY, c); badge();
  }
  function setQty(id, d) {
    var c = cart();
    for (var i = 0; i < c.length; i++) if (c[i].id === id) { c[i].qty += d; if (c[i].qty < 1) c.splice(i, 1); break; }
    write(KEY, c); badge(); renderCart();
  }
  function del(id) { write(KEY, cart().filter(function (i) { return i.id !== id; })); badge(); renderCart(); }

  function row(it) {
    return '<div class="sh-row" data-id="' + esc(it.id) + '">' +
      '<div class="sh-thumb">' + (it.img ? '<img src="' + esc(it.img) + '" alt="' + esc(nm(it)) + '">' : esc(nm(it).slice(0, 2))) + '</div>' +
      '<div><h3>' + esc(nm(it)) + '</h3><p class="sh-note">' + esc(nt(it)) + '</p>' +
      '<div class="sh-qty"><button type="button" data-act="minus" aria-label="' + L('إنقاص', 'Decrease') + '">−</button>' +
      '<span dir="ltr">' + it.qty + '</span>' +
      '<button type="button" data-act="plus" aria-label="' + L('زيادة', 'Increase') + '">+</button></div></div>' +
      '<div><div class="sh-amt">' + money(it.price * it.qty) + '</div>' +
      '<button type="button" class="sh-del" data-act="del" style="margin-top:8px;background:none;border:0;padding:0;cursor:pointer;font:inherit;font-size:12px;color:var(--pg-muted);text-decoration:underline">' + L('حذف', 'Remove') + '</button></div>' +
      '</div>';
  }

  function summary(c, withItems) {
    var sub = subtotal(c), del2 = c.length ? DELIVERY : 0, tot = sub + del2;
    var out = '';
    if (withItems) out += c.map(function (it) {
      return '<div class="sh-line"><span>' + esc(nm(it)) + ' × ' + it.qty + '</span><span>' + money(it.price * it.qty) + '</span></div>';
    }).join('');
    out += '<div class="sh-line"><span>' + L('المجموع الفرعي', 'Subtotal') + '</span><span>' + money(sub) + '</span></div>' +
      '<div class="sh-line"><span>' + L('التوصيل', 'Delivery') + '</span><span>' + (del2 ? money(del2) : L('لا توجد رسوم', 'No fee')) + '</span></div>' +
      '<div class="sh-line sh-total"><span>' + L('الإجمالي', 'Total') + '</span><span>' + money(tot) + '</span></div>';
    return { html: out, total: tot };
  }

  function renderCart() {
    var box = document.getElementById('sh-cart');
    if (!box) return;
    var c = cart();
    if (!c.length) {
      box.innerHTML = '<div class="sh-empty"><h2>' + L('سلتك فارغة', 'Your cart is empty') + '</h2>' +
        '<p>' + L('ابدأ من القائمة وأضف ما تحتاجه.', 'Start from the list and add what you need.') + '</p>' +
        '<a href="%(shop)s">' + L('تصفّح المنتجات', 'Browse the products') + '</a></div>';
      return;
    }
    var s = summary(c, false);
    box.innerHTML = '<div class="sh-grid"><div class="sh-panel">' + c.map(row).join('') + '</div>' +
      '<aside class="sh-panel sh-sum"><h2>' + L('ملخص الطلب', 'Order summary') + '</h2>' + s.html +
      '<a class="sh-btn" href="payment.html">' + L('متابعة إلى الدفع', 'Continue to payment') + '</a>' +
      '<p class="sh-demo">' + L('دفع تجريبي — لا يُحصَّل أي مبلغ ولا تُحفظ بيانات شخصية.', 'Demo checkout — no money is taken and no personal data is stored.') + '</p></aside></div>';
  }

  function field(id) { var el = document.getElementById(id); return el ? el.value.trim() : ''; }
  function valid() {
    if (!cart().length) return false;
    var phone = field('sh-phone').replace(/[\\s-]/g, '');
    return field('sh-name').length >= 3 && /^01[0125][0-9]{8}$/.test(phone) &&
      field('sh-addr').length >= 10 && !!document.querySelector('input[name="sh-method"]:checked');
  }
  function validate() {
    var btn = document.getElementById('sh-pay-btn'); if (!btn) return;
    var ok = valid(); btn.disabled = !ok;
    var note = document.getElementById('sh-formnote');
    if (note) note.textContent = ok ? L('البيانات مكتملة، يمكنك تأكيد الطلب.', 'All set — you can confirm the order.')
      : L('املأ الاسم، ورقم موبايل مصري صحيح، وعنوانًا كاملًا، واختر طريقة الدفع.', 'Fill the name, a valid Egyptian mobile, a full address, and pick a payment method.');
  }
  function renderPay() {
    var box = document.getElementById('sh-pay');
    if (!box) return;
    var c = cart();
    if (!c.length) { box.innerHTML = '<div class="sh-empty"><h2>' + L('لا يوجد طلب بعد', 'No order yet') + '</h2><p>' + L('أضف صنفًا أولًا ثم عد إلى الدفع.', 'Add an item first, then come back to payment.') + '</p><a href="%(shop)s">' + L('تصفّح المنتجات', 'Browse the products') + '</a></div>'; return; }
    var s = summary(c, true);
    box.innerHTML = '<div class="sh-grid"><form class="sh-panel" id="sh-form" novalidate>' +
      '<h2 class="sh-h2">' + L('بياناتك', 'Your details') + '</h2>' +
      '<label class="sh-field"><span>' + L('الاسم', 'Name') + '</span><input id="sh-name" type="text" autocomplete="name"></label>' +
      '<label class="sh-field"><span>' + L('الموبايل', 'Mobile') + '</span><input id="sh-phone" type="tel" inputmode="numeric" autocomplete="tel" placeholder="01XXXXXXXXX"></label>' +
      '<label class="sh-field"><span>' + L('العنوان', 'Address') + '</span><input id="sh-addr" type="text" autocomplete="street-address"></label>' +
      '<h2 class="sh-h2">' + L('طريقة الدفع', 'Payment method') + '</h2><div class="sh-methods">' +
      METHODS.map(function (m, i) {
        return '<label class="sh-method"><span>' + L(m.ar, m.en) + '</span><input type="radio" name="sh-method" value="' + m.id + '"' + (i === 0 ? ' checked' : '') + ' data-ar="' + m.ar + '" data-en="' + m.en + '"></label>';
      }).join('') + '</div>' +
      '<p class="sh-formnote" id="sh-formnote"></p>' +
      '<button class="sh-btn" id="sh-pay-btn" type="submit" disabled>' + L('تأكيد الطلب', 'Confirm order') + ' · ' + money(s.total) + '</button>' +
      '<p class="sh-demo">' + L('دفع تجريبي — لا يُحصَّل أي مبلغ.', 'Demo checkout — no money is taken.') + '</p></form>' +
      '<aside class="sh-panel sh-sum"><h2>' + L('ملخص الطلب', 'Order summary') + '</h2>' + s.html + '</aside></div>';
    var form = document.getElementById('sh-form');
    form.addEventListener('input', validate); form.addEventListener('change', validate);
    form.addEventListener('submit', function (e) { e.preventDefault(); placeOrder(); });
    validate();
  }

  function placeOrder() {
    if (!valid()) return;
    var c = cart(), sub = subtotal(c), del2 = DELIVERY, tot = sub + del2;
    var seq = read(SEQ, 0) + 1; write(SEQ, seq);
    var m = document.querySelector('input[name="sh-method"]:checked');
    var order = {
      no: PREFIX + '-2026-' + ('0000' + seq).slice(-4), items: c, subtotal: sub, delivery: del2, total: tot,
      date: new Date().toISOString(), method_ar: m.getAttribute('data-ar'), method_en: m.getAttribute('data-en'),
      name: field('sh-name'), phone: field('sh-phone'), address: field('sh-addr')
    };
    var orders = read(ORD, []); orders.push(order); write(ORD, orders); write(KEY, []);
    try { sessionStorage.setItem('%(slug)s_last_order', JSON.stringify(order)); } catch (e) {}
    badge(); location.href = 'receipt.html';
  }

  function renderReceipt() {
    var box = document.getElementById('sh-receipt');
    if (!box) return;
    var o = null;
    try { o = JSON.parse(sessionStorage.getItem('%(slug)s_last_order')); } catch (e) {}
    if (!o || !o.no) { var os = read(ORD, []); o = os.length ? os[os.length - 1] : null; }
    if (!o) {
      box.innerHTML = '<div class="sh-empty"><h2>' + L('لا يوجد طلب بعد', 'No order yet') + '</h2>' +
        '<p>' + L('لم يُسجَّل أي طلب في هذا المتصفح. ابدأ من القائمة ثم السلة والدفع.', 'No order has been placed in this browser yet. Start from the list, then the cart and checkout.') + '</p>' +
        '<a href="%(shop)s">' + L('العودة إلى المتجر', 'Back to the shop') + '</a></div>';
      return;
    }
    var when = new Date(o.date);
    var dateTxt = when.toLocaleDateString(isEN() ? 'en-GB' : 'ar-EG-u-nu-latn', { year: 'numeric', month: 'long', day: 'numeric' });
    box.innerHTML = '<div class="sh-receipt"><h1>' + L('تم استلام طلبك', 'Order received') + '</h1>' +
      '<p class="sh-no">' + esc(o.no) + '</p>' +
      o.items.map(function (it) { return '<div class="sh-line"><span>' + esc(isEN() ? it.en : it.ar) + ' × ' + it.qty + '</span><span>' + money(it.price * it.qty) + '</span></div>'; }).join('') +
      '<div class="sh-line"><span>' + L('المجموع الفرعي', 'Subtotal') + '</span><span>' + money(o.subtotal) + '</span></div>' +
      '<div class="sh-line"><span>' + L('التوصيل', 'Delivery') + '</span><span>' + (o.delivery ? money(o.delivery) : L('لا توجد رسوم', 'No fee')) + '</span></div>' +
      '<div class="sh-line sh-total"><span>' + L('الإجمالي', 'Total') + '</span><span>' + money(o.total) + '</span></div>' +
      '<p class="sh-meta">' + L('طريقة الدفع', 'Payment method') + ': ' + esc(isEN() ? o.method_en : o.method_ar) + ' · ' + dateTxt + '</p>' +
      '<p class="sh-meta">' + L('التوصيل إلى', 'Deliver to') + ': ' + esc(o.name) + ' · <span dir="ltr">' + esc(o.phone) + '</span> · ' + esc(o.address) + '</p>' +
      '<a class="sh-btn" href="%(shop)s">' + L('العودة إلى المتجر', 'Back to the shop') + '</a></div>';
  }

  function productPage() {
    var m = location.search.match(/[?&]p=([a-z0-9-]+)/);
    if (!m || !PRODUCTS[m[1]]) return;
    var p = PRODUCTS[m[1]];
    var detail = document.querySelector('.detail, .pg-detail');
    if (detail) {
      var shot = detail.querySelector('.shot img, .pg-shot img, .shot picture img');
      if (shot && p.img) shot.src = p.img;
      var h2 = detail.querySelector('h2');
      if (h2) { var sp = h2.querySelector('span[data-ar]'); if (sp) { sp.setAttribute('data-ar', p.ar); sp.setAttribute('data-en', p.en); sp.textContent = isEN() ? p.en : p.ar; } else h2.textContent = isEN() ? p.en : p.ar; }
      var moneyEl = detail.querySelector('.money, .pg-money');
      if (moneyEl) { var ms = moneyEl.querySelector('span[data-ar]'); if (ms) { ms.setAttribute('data-ar', 'EGP ' + p.price); ms.setAttribute('data-en', 'EGP ' + p.price); ms.textContent = 'EGP ' + p.price; } else moneyEl.textContent = 'EGP ' + p.price; }
    }
    var btns = document.querySelectorAll('.sh-add,.sh-buy');
    for (var i = 0; i < btns.length; i++) {
      btns[i].setAttribute('data-id', p.id);
      btns[i].setAttribute('data-nar', p.ar); btns[i].setAttribute('data-nen', p.en);
      btns[i].setAttribute('data-price', p.price); btns[i].setAttribute('data-img', p.img || '');
      btns[i].setAttribute('data-note-ar', p.note_ar); btns[i].setAttribute('data-note-en', p.note_en);
    }
    var bar = document.querySelector('.shbuy .shbuy-price');
    if (bar) bar.textContent = 'EGP ' + p.price.toLocaleString('en-US');
  }

  function wire() {
    document.addEventListener('click', function (e) {
      var t = e.target.closest ? e.target.closest('.sh-add,.sh-buy,[data-act]') : null;
      if (!t) return;
      if (t.classList.contains('sh-add') || t.classList.contains('sh-buy')) {
        add({ id: t.getAttribute('data-id'), ar: t.getAttribute('data-nar'), en: t.getAttribute('data-nen'),
              price: parseInt(t.getAttribute('data-price'), 10), img: t.getAttribute('data-img'),
              note_ar: t.getAttribute('data-note-ar'), note_en: t.getAttribute('data-note-en') });
        if (t.classList.contains('sh-buy')) location.href = 'cart.html';
        return;
      }
      var act = t.getAttribute('data-act'), rowEl = t.closest('.sh-row'), id = rowEl && rowEl.getAttribute('data-id');
      if (!id) return;
      if (act === 'plus') setQty(id, 1);
      if (act === 'minus') setQty(id, -1);
      if (act === 'del') del(id);
    });
    var lb = document.querySelectorAll('.mnav .mlang button, .lang button');
    for (var i = 0; i < lb.length; i++) lb[i].addEventListener('click', function () {
      setTimeout(function () { badge(); renderCart(); renderPay(); renderReceipt(); productPage(); }, 0);
    });
  }

  function seed() {
    var q = location.search;
    if (q.indexOf('seed=order') >= 0) {
      var p0 = PRODUCTS[Object.keys(PRODUCTS)[0]];
      var it = { id: p0.id, ar: p0.ar, en: p0.en, price: p0.price, img: p0.img, note_ar: p0.note_ar, note_en: p0.note_en, qty: 1 };
      write(KEY, []);
      write(ORD, [{ no: PREFIX + '-2026-0001', items: [it], subtotal: p0.price, delivery: DELIVERY, total: p0.price + DELIVERY,
        date: new Date().toISOString(), method_ar: 'فودافون كاش', method_en: 'Vodafone Cash', name: 'Ali Mahmoud', phone: '01000000000', address: 'Cairo' }]);
      try { sessionStorage.removeItem('%(slug)s_last_order'); } catch (e) {}
    } else if (q.indexOf('seed=cart') >= 0 && !cart().length) {
      var p1 = PRODUCTS[Object.keys(PRODUCTS)[0]];
      write(KEY, [{ id: p1.id, ar: p1.ar, en: p1.en, price: p1.price, img: p1.img, note_ar: p1.note_ar, note_en: p1.note_en, qty: 2 }]);
    }
  }

  function boot() { seed(); badge(); renderCart(); renderPay(); renderReceipt(); productPage(); wire(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
''' % dict(slug=cfg['slug'], prefix=cfg['prefix'], delivery=cfg['delivery'],
           prods=prods, shop=cfg['shop'])

def T(ar, en):
    return '<span data-ar="%s" data-en="%s">%s</span>' % (ar, en, ar)

def main_cart(cfg):
    return '''<main>
<section id="sh-root">
  <p class="sh-k">01 / %s</p>
  <h1>%s</h1>
  <p class="sh-sub">%s</p>
  <div id="sh-cart"></div>
</section>
</main>''' % (T(LABEL['cart'][0], LABEL['cart'][1]), T(LABEL['cart_h'][0], LABEL['cart_h'][1]),
               T(LABEL['cart_sub'][0], LABEL['cart_sub'][1]))

def main_pay(cfg):
    return '''<main>
<section id="sh-root">
  <p class="sh-k">02 / %s</p>
  <h1>%s</h1>
  <p class="sh-sub">%s</p>
  <div id="sh-pay"></div>
</section>
</main>''' % (T(LABEL['pay'][0], LABEL['pay'][1]), T(LABEL['pay_h'][0], LABEL['pay_h'][1]),
               T(LABEL['pay_sub'][0], LABEL['pay_sub'][1]))

def main_receipt(cfg):
    return '''<main>
<section id="sh-root">
  <p class="sh-k">03 / %s</p>
  <div id="sh-receipt"></div>
</section>
</main>''' % T(LABEL['receipt'][0], LABEL['receipt'][1])

def replace_main(html, new_main):
    return re.sub(r'<main>[\s\S]*?</main>', new_main, html, count=1)

def patch_shop(html, cfg):
    """Add add/buy buttons to every shop card, in card order, and point cards at ?p=<id>."""
    ids = [p['id'] for p in cfg['products']]
    cards = list(re.finditer(r'<article[\s\S]*?</article>', html))
    out, last = [], 0
    for i, m in enumerate(cards):
        if i >= len(ids): break
        p = cfg['products'][i]
        block = m.group(0)
        # detail link carries the variant
        block2 = re.sub(r'(href=")%s(")' % re.escape(cfg['detail']), r'\g<1>%s?p=%s\g<2>' % (cfg['detail'], p['id']), block, count=1)
        btns = ('<div class="sh-card-actions">'
                '<button type="button" class="sh-add" data-id="%s" data-price="%d" data-img="%s" data-nar="%s" data-nen="%s" data-note-ar="%s" data-note-en="%s">%s</button>'
                '<button type="button" class="sh-buy" data-id="%s" data-price="%d" data-img="%s" data-nar="%s" data-nen="%s" data-note-ar="%s" data-note-en="%s">%s</button>'
                '</div>') % (p['id'], p['price'], p['img'], p['ar'], p['en'], p['note_ar'], p['note_en'], T('أضف إلى السلة', 'Add to cart'),
                             p['id'], p['price'], p['img'], p['ar'], p['en'], p['note_ar'], p['note_en'], T('اشترِ الآن', 'Buy now'))
        # insert before the card's last </div> (the card body closes there)
        idx = block2.rfind('</div>')
        block2 = block2[:idx] + btns + block2[idx:]
        out.append(html[last:m.start()] + block2)
        last = m.end()
    out.append(html[last:])
    return ''.join(out)

def patch_detail(html, cfg):
    p = cfg['products'][0]
    # the existing primary CTA becomes the add button; a buy button follows it
    def conv(m):
        cls = m.group(1)
        label = m.group(2)
        return ('<button type="button" class="%s sh-add" data-id="%s" data-price="%d" data-img="%s" data-nar="%s" data-nen="%s" data-note-ar="%s" data-note-en="%s">%s</button>'
                '<button type="button" class="%s sh-buy" style="margin-inline-start:12px" data-id="%s" data-price="%d" data-img="%s" data-nar="%s" data-nen="%s" data-note-ar="%s" data-note-en="%s">%s</button>') % (
                cls, p['id'], p['price'], p['img'], p['ar'], p['en'], p['note_ar'], p['note_en'], label,
                cls.replace('cta', 'ghost') if 'cta' in cls else cls, p['id'], p['price'], p['img'], p['ar'], p['en'], p['note_ar'], p['note_en'], T('اشترِ الآن', 'Buy now'))
    return re.sub(r'<a class="((?:pg-)?cta)" href="cart\.html">([\s\S]*?)</a>', conv, html, count=1)

def run(slug):
    cfg = dict(C[slug], slug=slug)
    d = os.path.join(ROOT, slug)
    io.open(os.path.join(d, 'shop.js'), 'w', encoding='utf-8').write(js(cfg))
    for page, new_main in (('cart.html', main_cart(cfg)), ('payment.html', main_pay(cfg)), ('receipt.html', main_receipt(cfg))):
        p = os.path.join(d, page)
        h = io.open(p, encoding='utf-8').read()
        h = re.sub(r'<style id="shop-css">[\s\S]*?</style>\s*', '', h)
        h = replace_main(h, new_main)
        h = h.replace('</head>', CSS + '</head>', 1)
        io.open(p, 'w', encoding='utf-8').write(h)
    for page, fn in ((cfg['shop'], patch_shop), (cfg['detail'], patch_detail)):
        p = os.path.join(d, page)
        h = io.open(p, encoding='utf-8').read()
        h = re.sub(r'<div class="sh-card-actions">[\s\S]*?</div>\s*', '', h)
        h = h.replace('</head>', CSS + '</head>', 1) if 'id="shop-css"' not in h else h
        h = fn(h, cfg)
        io.open(p, 'w', encoding='utf-8').write(h)
    # every page in the template needs the script (badge, cart, payment, receipt)
    for f in sorted(os.listdir(d)):
        if not f.endswith('.html'):
            continue
        fp = os.path.join(d, f)
        h = io.open(fp, encoding='utf-8').read()
        if 'src="shop.js"' in h:
            continue
        h = h.replace('</body>', '<script src="shop.js"></script>\n</body>', 1)
        io.open(fp, 'w', encoding='utf-8').write(h)
    print('shop flow ->', slug)

if __name__ == '__main__':
    for slug in (sys.argv[1:] or list(C)):
        run(slug)
