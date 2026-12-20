/* AutoCorp preview bar — one component, mounted by any preview surface.
   window.AutoCorpBar.mount(host, {
     pages:['Home','Menu','Visit us'],   // the template's own pages, from registry.json
     active:'Home',
     onBack, onPage, onUse, onBot        // all optional
   }) */
(function () {
  'use strict';

  function node(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }

  function mount(host, opts) {
    if (!host) return null;
    opts = opts || {};
    var pages = (opts.pages && opts.pages.length) ? opts.pages : ['Home'];

    var bar = node('div', 'ac-bar' + (opts.static ? ' ac-bar--static' : ''));
    bar.setAttribute('role', 'toolbar');
    bar.setAttribute('aria-label', 'Template preview');

    var back = node('button', 'ac-bar-back');
    back.type = 'button';
    back.appendChild(node('span', 'ac-bar-arrow', '\u2190'));
    back.appendChild(node('span', null, 'Back to templates'));
    back.addEventListener('click', function () {
      if (typeof opts.onBack === 'function') opts.onBack();
    });
    bar.appendChild(back);

    var nav = node('nav', 'ac-bar-nav');
    nav.setAttribute('aria-label', 'Template pages');
    pages.forEach(function (label) {
      var a = node('a', 'ac-bar-link', label);
      a.href = '#';
      a.addEventListener('click', function (e) {
        e.preventDefault();
        if (typeof opts.onPage === 'function') opts.onPage(label);
      });
      nav.appendChild(a);
    });
    bar.appendChild(nav);

    var actions = node('div', 'ac-bar-actions');

    var use = node('button', 'ac-bar-use', 'Use this template');
    use.type = 'button';
    use.addEventListener('click', function () {
      if (typeof opts.onUse === 'function') opts.onUse();
    });
    actions.appendChild(use);

    var bot = node('button', 'ac-bar-bot', 'Create via Bot');
    bot.type = 'button';
    bot.disabled = true;
    bot.setAttribute('aria-disabled', 'true');
    bot.title = 'Create via Bot opens once the bot backend is connected';
    actions.appendChild(bot);

    bar.appendChild(actions);
    host.innerHTML = '';
    host.appendChild(bar);
    return bar;
  }

  window.AutoCorpBar = { mount: mount };
})();
