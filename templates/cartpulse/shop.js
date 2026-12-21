/* CARTPULSE — working cart, checkout and order flow (localStorage).
   Static pages carry the Figma copy; this file only fills the live parts. */
(function () {
  var CART_KEY = 'cp_cart_v1', ORDER_KEY = 'cp_orders_v1', SEQ_KEY = 'cp_seq_v1';
  var DELIVERY = 25;

  function isEN() { return document.documentElement.lang === 'en'; }
  function L(ar, en) { return isEN() ? en : ar; }
  function read(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v === null ? d : v; } catch (e) { return d; } }
  function write(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function cart() { return read(CART_KEY, []); }
  function money(n) { return '<span class="cp-money">' + n + ' EGP</span>'; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function name(it) { return isEN() ? (it.en || it.ar) : (it.ar || it.en); }
  function subtotal(c) { return c.reduce(function (s, i) { return s + i.price * i.qty; }, 0); }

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

  function add(item) {
    var c = cart(), hit = null;
    for (var i = 0; i < c.length; i++) if (c[i].id === item.id) hit = c[i];
    if (hit) hit.qty += 1; else { item.qty = 1; c.push(item); }
    write(CART_KEY, c); badge();
  }

  function setQty(id, delta) {
    var c = cart();
    for (var i = 0; i < c.length; i++) {
      if (c[i].id === id) {
        c[i].qty = Math.max(1, c[i].qty + delta);
        break;
      }
    }
    write(CART_KEY, c); badge(); renderCart();
  }

  function removeItem(id) {
    write(CART_KEY, cart().filter(function (i) { return i.id !== id; }));
    badge(); renderCart();
  }

  /* ---------- cart page ---------- */
  function renderCart() {
    var box = document.getElementById('cp-cart');
    if (!box) return;
    var c = cart();
    if (!c.length) {
      box.innerHTML = '<div class="cp-empty cp-empty-lg"><h2>' + L('سلتك فارغة', 'Your cart is empty') + '</h2>' +
        '<p>' + L('ابدأ من الأقسام وأضف ما تحتاجه.', 'Start from the aisles and add what you need.') + '</p>' +
        '<a class="pg-cta" href="aisles.html">' + L('تسوّق الأقسام', 'Shop the aisles') + '</a></div>';
      return;
    }
    var rows = c.map(function (it) {
      return '<div class="cp-row" data-id="' + esc(it.id) + '">' +
        '<div class="cp-row-img"><img src="' + esc(it.img) + '" alt="' + esc(name(it)) + '"></div>' +
        '<div class="cp-row-main"><h3>' + esc(name(it)) + '</h3>' +
        '<p class="cp-row-price">' + money(it.price) + '</p>' +
        '<div class="cp-qty"><button type="button" data-act="minus" aria-label="' + L('إنقاص', 'Decrease') + '">−</button>' +
        '<span class="cp-ltr">' + it.qty + '</span>' +
        '<button type="button" data-act="plus" aria-label="' + L('زيادة', 'Increase') + '">+</button></div></div>' +
        '<div class="cp-row-side"><span class="cp-amt">' + money(it.price * it.qty) + '</span>' +
        '<button type="button" class="cp-del" data-act="del">' + L('حذف', 'Remove') + '</button></div>' +
        '</div>';
    }).join('');
    var sub = subtotal(c), del = DELIVERY, tot = sub + del;
    box.innerHTML = '<div class="cp-cart-grid"><div class="cp-cart-list">' + rows + '</div>' +
      '<aside class="cp-sum2"><h2>' + L('ملخص الطلب', 'Order summary') + '</h2>' +
      '<div class="cp-line"><span>' + L('المجموع الفرعي', 'Subtotal') + '</span><span>' + money(sub) + '</span></div>' +
      '<div class="cp-line"><span>' + L('التوصيل', 'Delivery') + '</span><span>' + money(del) + '</span></div>' +
      '<div class="cp-line cp-total"><span>' + L('الإجمالي', 'Total') + '</span><span>' + money(tot) + '</span></div>' +
      '<a class="pg-pay cp-go-pay" href="payment.html">' + L('متابعة إلى الدفع', 'Continue to payment') + '</a>' +
      '<p class="pg-demo">' + L('الدفع تجريبي — لا يتم تحصيل أي مبالغ أو حفظ أي بيانات شخصية.',
        'Demo checkout — no money is collected and no personal data is stored.') + '</p></aside></div>';
  }

  /* ---------- payment page ---------- */
  function renderPay() {
    var box = document.getElementById('cp-sum');
    if (!box) return;
    var c = cart(), sub = subtotal(c), del = c.length ? DELIVERY : 0, tot = sub + del;
    box.innerHTML = '<h2>' + L('ملخص الطلب', 'Order summary') + '</h2>' +
      c.map(function (it) {
        return '<div class="cp-line"><span>' + esc(name(it)) + ' × ' + it.qty + '</span><span>' + money(it.price * it.qty) + '</span></div>';
      }).join('') +
      '<div class="cp-line"><span>' + L('المجموع الفرعي', 'Subtotal') + '</span><span>' + money(sub) + '</span></div>' +
      '<div class="cp-line"><span>' + L('التوصيل', 'Delivery') + '</span><span>' + money(del) + '</span></div>' +
      '<div class="cp-line cp-total"><span>' + L('الإجمالي', 'Total') + '</span><span>' + money(tot) + '</span></div>' +
      '<p class="cp-ins"><span aria-hidden="true">❄</span> ' + L('تغليف عازل', 'Insulated packaging') + '</p>';
    var btn = document.getElementById('cp-pay-btn');
    if (btn) {
      btn.textContent = L('تأكيد الدفع', 'Pay now') + ' · ' + tot + ' EGP';
      btn.disabled = !valid();
    }
    validate();
  }

  function field(id) { var el = document.getElementById(id); return el ? el.value.trim() : ''; }

  function valid() {
    if (!cart().length) return false;
    var phone = field('cp-phone').replace(/[\s-]/g, '');
    var okPhone = /^01[0125][0-9]{8}$/.test(phone);
    var okName = field('cp-name').length >= 3;
    var okAddr = field('cp-addr').length >= 10;
    var method = document.querySelector('input[name="cp-method"]:checked');
    return okName && okPhone && okAddr && !!method;
  }

  function validate() {
    var btn = document.getElementById('cp-pay-btn');
    if (!btn) return;
    var ok = valid();
    btn.disabled = !ok;
    var note = document.getElementById('cp-form-note');
    if (note) note.textContent = ok
      ? L('البيانات مكتملة، يمكنك تأكيد الدفع.', 'All set — you can pay now.')
      : L('املأ الاسم، هاتف مصري صحيح، وعنوانًا كاملًا، واختر طريقة دفع.', 'Fill the name, a valid Egyptian mobile, a full address, and pick a payment method.');
  }

  function placeOrder() {
    if (!valid()) return false;
    var c = cart(), sub = subtotal(c), del = DELIVERY, tot = sub + del;
    var seq = read(SEQ_KEY, 0) + 1;
    write(SEQ_KEY, seq);
    var no = 'CP-2026-' + ('0000' + seq).slice(-4);
    var methodEl = document.querySelector('input[name="cp-method"]:checked');
    var order = {
      no: no, items: c, subtotal: sub, delivery: del, total: tot,
      date: new Date().toISOString(),
      method_ar: methodEl.getAttribute('data-ar'),
      method_en: methodEl.getAttribute('data-en'),
      name: field('cp-name'), phone: field('cp-phone'), address: field('cp-addr')
    };
    var orders = read(ORDER_KEY, []);
    orders.push(order);
    write(ORDER_KEY, orders);
    write(CART_KEY, []);
    try { sessionStorage.setItem('cp_last_order', JSON.stringify(order)); } catch (e) {}
    badge();
    location.href = 'receipt.html';
    return false;
  }


  /* ---------- product page variants ---------- */
  var PRODUCTS = {
    fresh: { id: 'vegbox', img: 'img/harvest-box.jpg', price: 165,
      ar: 'صندوق خضار السوق', en: 'Market veg box',
      cat_ar: 'منتجات طازجة', cat_en: 'FRESH PRODUCE',
      d_ar: 'تشكيلة موسمية من الطماطم والخضار الورقية والخيار والفلفل. تُفحص وتُعبأ في اليوم نفسه.',
      d_en: 'A seasonal mix of tomatoes, leafy greens, cucumber and peppers. Hand-checked and packed the same day.',
      m_ar: 'نحو 2 كجم · يكفي 3–4 أشخاص', m_en: 'Approx. 2 kg · Serves 3–4' },
    pantry: { id: 'pantry', img: 'img/prod-pantry.png', price: 220,
      ar: 'طقم مؤونة البداية', en: 'Pantry starter set',
      cat_ar: 'مؤونة المطبخ', cat_en: 'PANTRY STAPLES',
      d_ar: 'عدس ومكرونة وأرز وحبوب في برطمانات محكمة الغلق، تُعبأ من المخزن قبل التوصيل.',
      d_en: 'Lentils, pasta, rice and grains in sealed jars, packed from the store before delivery.',
      m_ar: '', m_en: '' },
    bakery: { id: 'bakery', img: 'img/prod-bakery.png', price: 85,
      ar: 'خبز الساوردو', en: 'Bakery sourdough',
      cat_ar: 'المخبوزات', cat_en: 'THE BAKERY',
      d_ar: 'خبز ساوردو يُخبز في اليوم نفسه، بقشرة مقرمشة ولب طري.',
      d_en: 'Sourdough baked the same day, with a crisp crust and a soft crumb.',
      m_ar: '', m_en: '' },
    chilled: { id: 'chilled', img: 'img/prod-chilled.png', price: 145,
      ar: 'تشكيلة ألبان مبردة', en: 'Chilled dairy selection',
      cat_ar: 'مبردات وألبان', cat_en: 'CHILLED & DAIRY',
      d_ar: 'لبن طازج وزبادي طبيعي، يُبرد من الحلب حتى التوصيل.',
      d_en: 'Fresh milk and natural yoghurt, kept cold from milking to delivery.',
      m_ar: '', m_en: '' }
  };

  function productPage() {
    var wrap = document.querySelector('.cp-detail');
    if (!wrap) return;
    var m = location.search.match(/[?&]p=([a-z]+)/);
    var key = m ? m[1] : 'fresh';
    var pr = PRODUCTS[key] || PRODUCTS.fresh;
    var en = isEN();
    var shotBox = wrap.querySelector('.shot');
    if (shotBox) shotBox.style.background = (key === 'fresh') ? '' : '#fff';
    var shot = wrap.querySelector('.shot img');
    if (shot) { shot.src = pr.img; shot.alt = pr.en; }
    var kick = wrap.querySelector('.pg-kicker span');
    if (kick) kick.textContent = en ? pr.cat_en : pr.cat_ar;
    var h1 = wrap.querySelector('h1 span');
    if (h1) h1.textContent = en ? pr.en : pr.ar;
    var desc = wrap.querySelector('.txt > p:not(.pg-kicker):not(.meta):not(.price) span');
    if (desc) desc.textContent = en ? pr.d_en : pr.d_ar;
    var meta = wrap.querySelector('.meta');
    if (meta) {
      var mt = en ? pr.m_en : pr.m_ar;
      meta.style.display = mt ? '' : 'none';
      var ms = meta.querySelector('span');
      if (ms && mt) ms.textContent = mt;
    }
    var price = wrap.querySelector('.price span');
    if (price) price.textContent = pr.price + ' EGP';
    var barPrice = document.querySelector('.shbuy .shbuy-price');
    if (barPrice) barPrice.textContent = pr.price + ' EGP';
    var btns = wrap.querySelectorAll('.js-add,.js-buy');
    for (var i = 0; i < btns.length; i++) {
      btns[i].setAttribute('data-id', pr.id);
      btns[i].setAttribute('data-ar-name', pr.ar);
      btns[i].setAttribute('data-en-name', pr.en);
      btns[i].setAttribute('data-price', pr.price);
      btns[i].setAttribute('data-img', pr.img);
    }
    var empty = wrap.querySelector('.cp-empty p span');
    if (empty) empty.textContent = L('أضف ' + pr.ar + ' للمتابعة إلى الدفع.', 'Add the ' + pr.en.toLowerCase() + ' to continue to checkout.');
  }

  /* ---------- receipt page ---------- */
  function renderReceipt() {
    var box = document.getElementById('cp-receipt');
    if (!box) return;
    var orders = read(ORDER_KEY, []);
    var o = null;
    try { o = JSON.parse(sessionStorage.getItem('cp_last_order')); } catch (e) {}
    if (!o || !o.no) o = orders.length ? orders[orders.length - 1] : null;
    if (!o) {
      box.innerHTML = '<div class="cp-receipt"><h1>' + L('لا يوجد طلب بعد', 'No order yet') + '</h1>' +
        '<p class="rl">' + L('لم يُسجَّل أي طلب في هذا المتصفح بعد. ابدأ من الأقسام ثم أكمل السلة والدفع.',
          'No order has been placed in this browser yet. Start from the aisles, then the cart and checkout.') + '</p>' +
        '<a class="rb" href="aisles.html">' + L('العودة إلى السوق', 'Back to the market') + '</a></div>';
      return;
    }
    var when = new Date(o.date);
    var dateTxt = when.toLocaleDateString(isEN() ? 'en-GB' : 'ar-EG-u-nu-latn', { year: 'numeric', month: 'long', day: 'numeric' });
    var items = o.items.map(function (it) {
      return '<div class="cp-line"><span>' + esc(isEN() ? it.en : it.ar) + ' × ' + it.qty + '</span><span>' + money(it.price * it.qty) + '</span></div>';
    }).join('');
    box.innerHTML = '<div class="cp-receipt">' +
      '<h1>' + L('✓ تم إرسال الطلب', '✓ Order submitted') + '</h1>' +
      '<p class="rl">' + L('الإيصال', 'Receipt') + ' <bdi dir="ltr" class="cp-ltr">' + o.no + '</bdi> · ' + L('تجريبي', 'Demo') + '</p>' +
      '<div class="cp-receipt-items">' + items + '</div>' +
      '<div class="cp-line"><span>' + L('المجموع الفرعي', 'Subtotal') + '</span><span>' + money(o.subtotal) + '</span></div>' +
      '<div class="cp-line"><span>' + L('التوصيل', 'Delivery') + '</span><span>' + money(o.delivery) + '</span></div>' +
      '<div class="cp-line cp-total"><span>' + L('الإجمالي', 'Total') + '</span><span>' + money(o.total) + '</span></div>' +
      '<p class="rn">' + L('طريقة الدفع', 'Payment method') + ': ' + esc(isEN() ? o.method_en : o.method_ar) + ' · ' + dateTxt + '</p>' +
      '<p class="rn">' + L('التوصيل إلى', 'Deliver to') + ': ' + esc(o.name) + ' · <bdi dir="ltr" class="cp-ltr">' + esc(o.phone) + '</bdi> · ' + esc(o.address) + '</p>' +
      '<p class="rn">' + L('تم تجهيز الدفعة، وفي انتظار تأكيد الطلب من المتجر.',
        'Wallet transfers are verified before dispatch. Cash orders are paid at delivery.') + '</p>' +
      '<a class="rb" href="aisles.html">' + L('العودة إلى السوق', 'Back to the market') + '</a></div>';
  }

  /* ---------- wiring ---------- */
  function wire() {
    document.addEventListener('click', function (e) {
      var t = e.target.closest ? e.target.closest('[data-act],.js-add,.js-buy,.cp-del') : null;
      if (!t) return;
      var act = t.getAttribute('data-act');
      if (t.classList.contains('js-add') || t.classList.contains('js-buy')) {
        add({
          id: t.getAttribute('data-id'), ar: t.getAttribute('data-ar-name'), en: t.getAttribute('data-en-name'),
          price: parseInt(t.getAttribute('data-price'), 10), img: t.getAttribute('data-img')
        });
        if (t.classList.contains('js-buy')) { location.href = 'cart.html'; return; }
        flash(t);
        return;
      }
      if (act) {
        var row = t.closest('.cp-row');
        var id = row ? row.getAttribute('data-id') : null;
        if (!id) return;
        if (act === 'plus') setQty(id, 1);
        if (act === 'minus') setQty(id, -1);
        if (act === 'del') removeItem(id);
      }
    });
    var form = document.getElementById('cp-form');
    if (form) {
      form.addEventListener('input', validate);
      form.addEventListener('change', validate);
      form.addEventListener('submit', function (e) { e.preventDefault(); placeOrder(); });
    }
    var btn = document.getElementById('cp-pay-btn');
    if (btn && !form) btn.addEventListener('click', function (e) { e.preventDefault(); placeOrder(); });
    var langBtns = document.querySelectorAll('.lang button');
    for (var i = 0; i < langBtns.length; i++) {
      langBtns[i].addEventListener('click', function () {
        setTimeout(function () { badge(); renderCart(); renderPay(); renderReceipt(); productPage(); }, 0);
      });
    }
  }

  function seed() {
    var q = location.search;
    if (q.indexOf('seed=order') >= 0) {
      write(CART_KEY, []);
      write(ORDER_KEY, [{
        no: 'CP-2026-0001', subtotal: 165, delivery: 25, total: 190, date: new Date().toISOString(),
        method_ar: 'فودافون كاش', method_en: 'Vodafone Cash', name: 'Ali', phone: '01000000000', address: 'Cairo',
        items: [{ id: 'vegbox', ar: 'صندوق خضار السوق', en: 'Market veg box', price: 165, img: 'img/harvest-box.jpg', qty: 1 }]
      }]);
      try { sessionStorage.removeItem('cp_last_order'); } catch (e) {}
    } else if (q.indexOf('seed=cart') >= 0 && !cart().length) {
      write(CART_KEY, [{ id: 'vegbox', ar: 'صندوق خضار السوق', en: 'Market veg box', price: 165, img: 'img/harvest-box.jpg', qty: 2 }]);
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
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
