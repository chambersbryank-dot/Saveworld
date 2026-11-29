/* The tagline and Vision share the title column. --hero-copy is the
   widest title line, so a wrapped phone title does not leave them wider. */
(function () {
  if (!document.body || !document.body.classList.contains('toc-home')) return;
  var h1 = document.querySelector('.hero-welcome');
  if (!h1) return;
  var root = document.documentElement;
  function copy() {
    var map = new Map();
    var range = document.createRange();
    var walker = document.createTreeWalker(h1, NodeFilter.SHOW_TEXT);
    var node;
    while ((node = walker.nextNode())) {
      if (!String(node.textContent).trim()) continue;
      range.selectNodeContents(node);
      var rects = range.getClientRects();
      for (var i = 0; i < rects.length; i++) {
        var b = rects[i];
        if (b.width < 1 || b.height < 1) continue;
        var k = Math.round(b.top);
        var o = map.get(k);
        if (!o) map.set(k, o = {l: b.left, r: b.right});
        else { if (b.left < o.l) o.l = b.left; if (b.right > o.r) o.r = b.right; }
      }
    }
    var w = 0;
    map.forEach(function (o) { var d = o.r - o.l; if (d > w) w = d; });
    if (w < 1) return;
    var next = Math.ceil(w) + 'px';
    if (root.style.getPropertyValue('--hero-copy') !== next) root.style.setProperty('--hero-copy', next);
  }
  copy();
  window.addEventListener('resize', copy);
  window.addEventListener('load', copy);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(copy);
  if (window.ResizeObserver) new ResizeObserver(copy).observe(h1);
})();
/* --spn-h is only the nav bar. Dropdowns overlay the page, so an open
   menu must not change this value or the hero title moves. */
(function () {
  if (!document.body || !document.body.classList.contains('toc-home')) return;
  var nav = document.getElementById('topnav');
  if (!nav) return;
  function fit() {
    document.documentElement.style.setProperty('--spn-h', nav.offsetHeight + 'px');
  }
  fit();
  window.addEventListener('resize', fit);
  window.addEventListener('load', fit);
  if (window.ResizeObserver) new ResizeObserver(fit).observe(nav);
})();
