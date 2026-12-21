/* atelier-estates — working cart, checkout and order flow (localStorage).
   Same model as CARTPULSE; products, delivery and the order prefix are this template's own. */
(function () {
  var KEY = 'atelier-estates_cart_v1', ORD = 'atelier-estates_orders_v1', SEQ = 'atelier-estates_seq_v1';
  var PREFIX = 'AE', DELIVERY = 150;
  var PRODUCTS = {"laurel": {"id": "laurel", "img": "img/atelier-estates-architecture-house-day-aa384625.jpg", "price": 1500, "ar": "معاينة خاصة — بيت الغار", "en": "Private viewing — The Laurel House", "note_ar": "زيارة ساعة مع شريك المكتب", "note_en": "One hour with the studio partner"}, "courtyard": {"id": "courtyard", "img": "img/atelier-estates-architecture-house-dusk-a4796885.jpg", "price": 1500, "ar": "معاينة خاصة — الفناء رقم 7", "en": "Private viewing — Courtyard No. 7", "note_ar": "زيارة ساعة مع شريك المكتب", "note_en": "One hour with the studio partner"}, "ridge": {"id": "ridge", "img": "img/atelier-estates-architecture-house-pool-da32fb4b.jpg", "price": 1500, "ar": "معاينة خاصة — بيت حافة الجبل", "en": "Private viewing — The Ridge House", "note_ar": "زيارة ساعة مع شريك المكتب", "note_en": "One hour with the studio partner"}};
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
  function money(n) { return '<span dir="ltr" style="unicode-bidi:isolate;white-space:nowrap">' + n.toLocaleString('en-US') + ' EGP</span>'; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function nm(it) { return isEN() ? it.en : it.ar; }
  function nt(it) { return isEN() ? it.note_en : it.note_ar; }
  function subtotal(c) { return c.reduce(function (s, i) { return s + i.price * i.qty; }, 0); }
  function count() { return cart().reduce(function (s, i) { return s + i.qty; }, 0); }

  /* cart-count */
  function badge() {
    var n = cart().reduce(function (s, i) { return s + i.qty; }, 0);
    var links = document.querySelectorAll('header a[href*="cart.html"]');
    for (var i = 0; i < links.length; i++) {
      var el = links[i], b = el.querySelector('.cart-count');
      if (!n) { if (b && b.parentNode) b.parentNode.removeChild(b); }
      else {
        if (!b) { b = document.createElement('span'); b.className = 'cart-count'; el.appendChild(b); }
        b.textContent = String(n);
      }
      el.setAttribute('aria-label', L('السلة (' + n + ')', 'Cart (' + n + ')'));
    }
    var mc = document.querySelector('.mnav .mcart .mcount');
    if (mc) { mc.hidden = !n; mc.textContent = n ? String(n) : ''; }
    var mp = document.querySelector('.mnav .mcart');
    if (mp) mp.setAttribute('aria-label', L('السلة (' + n + ')', 'Cart (' + n + ')'));
  }

  function flash(btn) {
    if (!btn || btn.getAttribute('data-flashing')) return;
    btn.setAttribute('data-flashing', '1');
    var html = btn.innerHTML;
    btn.classList.add('is-added');
    btn.innerHTML = L('أُضيف إلى السلة ✓', 'Added to cart ✓');
    setTimeout(function () {
      btn.classList.remove('is-added');
      btn.innerHTML = html;
      btn.removeAttribute('data-flashing');
    }, 1400);
  }
  function add(p) {
    var c = cart(), hit = null;
    for (var i = 0; i < c.length; i++) if (c[i].id === p.id) hit = c[i];
    if (hit) hit.qty += 1; else { p.qty = 1; c.push(p); }
    write(KEY, c); badge();
  }
  function setQty(id, d) {
    var c = cart();
    for (var i = 0; i < c.length; i++) if (c[i].id === id) { c[i].qty = Math.max(1, c[i].qty + d); break; }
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
        '<a href="residences.html">' + L('تصفّح المنتجات', 'Browse the products') + '</a></div>';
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
    var phone = field('sh-phone').replace(/[\s-]/g, '');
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
    if (!c.length) { box.innerHTML = '<div class="sh-empty"><h2>' + L('لا يوجد طلب بعد', 'No order yet') + '</h2><p>' + L('أضف صنفًا أولًا ثم عد إلى الدفع.', 'Add an item first, then come back to payment.') + '</p><a href="residences.html">' + L('تصفّح المنتجات', 'Browse the products') + '</a></div>'; return; }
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
    try { sessionStorage.setItem('atelier-estates_last_order', JSON.stringify(order)); } catch (e) {}
    badge(); location.href = 'receipt.html';
  }

  function renderReceipt() {
    var box = document.getElementById('sh-receipt');
    if (!box) return;
    var o = null;
    try { o = JSON.parse(sessionStorage.getItem('atelier-estates_last_order')); } catch (e) {}
    if (!o || !o.no) { var os = read(ORD, []); o = os.length ? os[os.length - 1] : null; }
    if (!o) {
      box.innerHTML = '<div class="sh-empty"><h2>' + L('لا يوجد طلب بعد', 'No order yet') + '</h2>' +
        '<p>' + L('لم يُسجَّل أي طلب في هذا المتصفح. ابدأ من القائمة ثم السلة والدفع.', 'No order has been placed in this browser yet. Start from the list, then the cart and checkout.') + '</p>' +
        '<a href="residences.html">' + L('العودة إلى المتجر', 'Back to the shop') + '</a></div>';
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
      '<a class="sh-btn" href="residences.html">' + L('العودة إلى المتجر', 'Back to the shop') + '</a></div>';
  }

  /* buy-bar-wired */
  function pageProduct() {
    var m = location.search.match(/[?&]p=([a-z0-9-]+)/);
    if (m && PRODUCTS[m[1]]) return PRODUCTS[m[1]];
    var nameEl = document.querySelector('.detail h2, .pg-detail h2, h1');
    var priceEl = document.querySelector('.detail .money, .pg-detail .money, .money, .pg-money, .price');
    var imgEl = document.querySelector('.detail .shot img, .pg-detail .shot img, .shot img, .pg-shot img');
    var raw = priceEl ? (priceEl.textContent || '') : '';
    var n = (raw.match(/\d[\d,\s]*/) || [''])[0].replace(/[^0-9]/g, '');
    var nm = nameEl ? nameEl.textContent.replace(/\s+/g, ' ').trim() : document.title;
    return { id: 'page-' + (location.pathname.split('/').pop() || 'item').replace(/\W+/g, '-'),
             ar: nm, en: nm, price: parseInt(n, 10) || 0,
             img: imgEl ? imgEl.getAttribute('src') : '', note_ar: '', note_en: '' };
  }

  function addProduct(t) {
    var id = t.getAttribute('data-id');
    if (!id) return pageProduct();
    return { id: id, ar: t.getAttribute('data-nar') || id, en: t.getAttribute('data-nen') || id,
             price: parseInt(t.getAttribute('data-price'), 10) || 0, img: t.getAttribute('data-img') || '',
             note_ar: t.getAttribute('data-note-ar') || '', note_en: t.getAttribute('data-note-en') || '' };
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
      if (moneyEl) { var ms = moneyEl.querySelector('span[data-ar]'); if (ms) { ms.setAttribute('data-ar', p.price + ' EGP'); ms.setAttribute('data-en', p.price + ' EGP'); ms.textContent = p.price + ' EGP'; } else moneyEl.textContent = p.price + ' EGP'; }
    }
    var btns = document.querySelectorAll('.sh-add,.sh-buy,.js-add,.js-buy');
    for (var i = 0; i < btns.length; i++) {
      btns[i].setAttribute('data-id', p.id);
      btns[i].setAttribute('data-nar', p.ar); btns[i].setAttribute('data-nen', p.en);
      btns[i].setAttribute('data-price', p.price); btns[i].setAttribute('data-img', p.img || '');
      btns[i].setAttribute('data-note-ar', p.note_ar); btns[i].setAttribute('data-note-en', p.note_en);
    }
    var bar = document.querySelector('.shbuy .shbuy-price');
    if (bar) bar.textContent = p.price.toLocaleString('en-US') + ' EGP';
  }

  function wire() {
    document.addEventListener('click', function (e) {
      var t = e.target.closest ? e.target.closest('.sh-add,.sh-buy,.js-add,.js-buy,[data-act]') : null;
      if (!t) return;
      if (t.classList.contains('sh-add') || t.classList.contains('sh-buy') ||
          t.classList.contains('js-add') || t.classList.contains('js-buy')) {
        var prod = addProduct(t);
        if (!prod || !prod.price) return;
        add(prod);
        if (t.classList.contains('sh-buy') || t.classList.contains('js-buy')) { location.href = 'cart.html'; return; }
        flash(t);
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
      try { sessionStorage.removeItem('atelier-estates_last_order'); } catch (e) {}
    } else if (q.indexOf('seed=cart') >= 0 && !cart().length) {
      var p1 = PRODUCTS[Object.keys(PRODUCTS)[0]];
      write(KEY, [{ id: p1.id, ar: p1.ar, en: p1.en, price: p1.price, img: p1.img, note_ar: p1.note_ar, note_en: p1.note_en, qty: 2 }]);
    }
  }


  function syncBuyBarPrice() {
    var bar = document.querySelector('.shbuy .shbuy-price');
    if (!bar) return;
    var have = (bar.textContent || '').replace(/[^0-9]/g, '');
    if (have && parseInt(have, 10) > 0) return;
    var src = document.querySelector('.money, .pg-money, .price, .detail .money, .pg-detail .money');
    var raw = src ? (src.textContent || '') : '';
    var n = (raw.match(/\d[\d,\s]*/) || [''])[0].replace(/[^0-9]/g, '');
    if (n && parseInt(n, 10) > 0) { bar.textContent = parseInt(n, 10).toLocaleString('en-US') + ' EGP'; bar.style.display = ''; }
    else { bar.style.display = 'none'; }
  }


  /* cart-count: keep the badge honest across reloads and tabs */
  window.addEventListener('pageshow', function () { badge(); });
  window.addEventListener('storage', function (e) {
    if (!e.key || /cart/i.test(e.key)) badge();
  });

  function boot() { seed(); badge(); renderCart(); renderPay(); renderReceipt(); productPage(); syncBuyBarPrice(); wire(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
