# -*- coding: utf-8 -*-
"""Language choice that survives navigation, in all ten templates.

Ali, 21 Dec 7:43 pm: picking EN was lost on the next page — no storage, and every
link stayed language-less. This script, per page:
  1. dedupes the repeated <script src="shop.js"> tags;
  2. adds a tiny head bootstrap that sets lang/dir before paint (no AR flash);
  3. replaces the inline switcher with one that stores the choice in localStorage,
     reads ?lang= / #en on load (URL wins over storage), keeps the choice until the
     user changes it, and stamps ?lang=<current> onto every internal .html link
     (header, mobile menu, footer, cards) so the choice survives the jump.
Idempotent. Run last, after mobile_nav.py / shopflow.py / buybar.py.
"""
import io, re, glob, sys

KEY = 'ac-lang'
HEAD = ('<script id="lang-boot">(function(){var m=location.search.match(/[?&]lang=(ar|en)/i),'
        'h=(location.hash||"").replace("#","").toLowerCase(),v=null;'
        'if(m)v=m[1].toLowerCase();else if(h==="ar"||h==="en")v=h;'
        'if(!v){try{v=localStorage.getItem("' + KEY + '")}catch(e){}}'
        'if(v!=="ar"&&v!=="en")v="ar";'
        'var r=document.documentElement;r.lang=v;r.dir=v==="ar"?"rtl":"ltr";})();</script>')

BODY = r'''<script id="lang-switch">
(function(){
  var KEY = 'ac-lang';
  var root = document.documentElement;
  var nodes = [].slice.call(document.querySelectorAll('[data-ar]'));
  var buttons = [].slice.call(document.querySelectorAll('[data-lang]'));
  var links = [].slice.call(document.querySelectorAll('a[href]'));
  function original(a){
    if (!a.hasAttribute('data-href0')) a.setAttribute('data-href0', a.getAttribute('href'));
    return a.getAttribute('data-href0');
  }
  function stamp(href, lang){
    var parts = href.split('#'), hash = parts.length > 1 ? '#' + parts.slice(1).join('#') : '';
    var path = parts[0].split('?'), qs = (path[1] || '').split('&').filter(function(kv){
      return kv && !/^lang=/i.test(kv);
    });
    qs.push('lang=' + lang);
    return path[0] + '?' + qs.join('&') + hash;
  }
  function set(lang){
    root.lang = lang; root.dir = lang === 'ar' ? 'rtl' : 'ltr';
    nodes.forEach(function(el){ var v = el.getAttribute('data-' + lang); if (v !== null) el.textContent = v; });
    buttons.forEach(function(b){ b.setAttribute('aria-pressed', String(b.getAttribute('data-lang') === lang)); });
    var t = root.getAttribute('data-title-' + lang); if (t) document.title = t;
    links.forEach(function(a){
      var h = original(a);
      if (!h || /^(https?:|mailto:|tel:|javascript:|data:|#)/i.test(h)) return;
      if (!/\.html(\?|#|$)/i.test(h)) return;
      a.setAttribute('href', stamp(h, lang));
    });
  }
  buttons.forEach(function(b){
    b.addEventListener('click', function(){
      var l = b.getAttribute('data-lang');
      try { localStorage.setItem(KEY, l); } catch (e) {}
      set(l);
    });
  });
  set(root.lang === 'en' ? 'en' : 'ar');
})();
</script>'''

MARK = "var nodes = [].slice.call(document.querySelectorAll('[data-ar]'));"

def swap(s, body):
    i = s.find(MARK)
    if i >= 0:
        a = s.rfind("<script", 0, i)
        b = s.find("</script>", i)
        if a >= 0 and b >= 0:
            s = s[:a] + s[b + len("</script>"):]
    # drop any previous switcher block
    while True:
        j = s.find('<script id="lang-switch">')
        if j < 0:
            break
        k = s.find('</script>', j)
        s = s[:j] + s[k + len('</script>'):]
    # the switcher runs last so it sees header, mobile menu, footer and cards
    if '</body>' in s:
        s = s.replace('</body>', body + '\n</body>', 1)
    else:
        s = s + body
    return s, 1

def run():
    files = sorted(glob.glob('/downloads/bundle/templates/*/*.html'))
    for f in files:
        s = io.open(f, encoding='utf-8').read()
        s = re.sub(r'(?:[ \t]*<script src="shop\.js"></script>\s*)+',
                   '<script src="shop.js"></script>\n', s)
        if 'id="lang-boot"' not in s and '</head>' in s:
            s = s.replace('</head>', HEAD + '</head>', 1)
        s, _ = swap(s, BODY)
        io.open(f, 'w', encoding='utf-8').write(s)
        print('lang ->', f.split('/templates/')[1])

if __name__ == '__main__':
    run()
