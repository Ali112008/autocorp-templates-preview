/* Build guard: if this page came from a stale cache while a newer build is live,
   reload once so HTML, CSS and JS always belong to the same build. */
(function () {
  function stamp() {
    var m = document.querySelector('meta[name="build"]');
    return m ? m.getAttribute('content') : '';
  }
  function check() {
    var cur = stamp();
    if (!cur) return;
    var base = location.pathname.indexOf('/templates/') > -1
      ? location.pathname.split('/templates/')[0] : location.pathname.replace(/\/[^/]*$/, '');
    fetch(base + '/version.json?ts=' + Date.now(), { cache: 'no-store' })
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
