/* Build guard: if this page came from a stale cache while a newer build is live,
   reload once so HTML, CSS and JS always belong to the same build.
   Version lives next to this file (static/templates/version.json). */
(function () {
  var script = document.currentScript ||
    (function () { var s = document.querySelectorAll('script[src*="boot.js"]'); return s.length ? s[s.length - 1] : null; })();
  var BASE = script && script.src ? script.src.replace(/\/boot\.js(\?.*)?$/, '') : '';

  function stamp() {
    var m = document.querySelector('meta[name="build"]');
    return m ? m.getAttribute('content') : '';
  }
  function check() {
    var cur = stamp();
    if (!cur) return;
    fetch(BASE + '/version.json?ts=' + Date.now(), { cache: 'no-store' })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (v) {
        if (!v || !v.build || v.build === cur) return;
        var k = 'inst-build-' + v.build;
        try { if (sessionStorage.getItem(k)) return; sessionStorage.setItem(k, '1'); } catch (e) {}
        location.reload();
      })
      .catch(function () {});
  }
  check();
  window.addEventListener('pageshow', function (e) { if (e.persisted) check(); });
})();
