/* Calculus I design and usability, batch 1 (Dec 14 2026). Loaded only on the six Calculus_I.html pages.
   - Links to a unit or section (outline, Start Unit 1, Previous / Next) open the folded parts that hold the target first.
   - Phones: the Contents button opens and closes the course outline.
   - The outline marks the part of the course on screen ("you are here").
   - Language menu: closes on Escape or a click elsewhere. */
(function () {
  var d = document, root = d.documentElement;
  root.classList.add('c1-js');
  function openTo(el) {
    for (var p = el; p; p = p.parentElement) if (p.tagName === 'DETAILS' && !p.open) p.open = true;
    if (el.tagName === 'DETAILS' && !el.open) el.open = true;
  }
  function go(id, push) {
    var el = d.getElementById(id);
    if (!el) return false;
    var holder = el.closest('details.crs-urow') || el;
    openTo(holder.tagName === 'DETAILS' ? holder : el);
    openTo(el);
    var target = el.closest('details.crs-urow') ? el.closest('details.crs-urow') : el;
    var top = target.getBoundingClientRect().top + window.pageYOffset - (window.innerWidth >= 768 ? 150 : 16);
    window.scrollTo({ top: top, behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    if (push !== false && history.pushState) history.pushState(null, '', '#' + id);
    return true;
  }
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a.c1-go');
    if (!a) return;
    var id = (a.getAttribute('href') || '').replace(/^#/, '');
    if (go(id)) {
      e.preventDefault();
      var toc = d.querySelector('.c1-toc.c1-open');
      if (toc && a.closest('.c1-toc')) toggle(false);
    }
  });
  // outline as a panel on phones
  var btn = d.querySelector('.c1-toc-btn'), toc = d.querySelector('.c1-toc');
  function toggle(on) {
    if (!btn || !toc) return;
    toc.classList.toggle('c1-open', on);
    btn.setAttribute('aria-expanded', on ? 'true' : 'false');
    if (on) { var f = toc.querySelector('a'); if (f) f.focus(); }
  }
  if (btn && toc) {
    btn.addEventListener('click', function () { toggle(!toc.classList.contains('c1-open')); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && toc.classList.contains('c1-open')) { toggle(false); btn.focus(); } });
  }
  // you are here
  if (toc && 'IntersectionObserver' in window) {
    var links = [].slice.call(toc.querySelectorAll('a[href^="#"]')), map = {};
    links.forEach(function (a) { var t = d.getElementById(a.getAttribute('href').slice(1)); if (t) map[a.getAttribute('href').slice(1)] = a; });
    var watch = Object.keys(map).map(function (id) { var t = d.getElementById(id); return t.closest('details.crs-urow, details.crs-fold, section') || t; });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (!en.isIntersecting) return;
        var id = Object.keys(map).filter(function (k) { var t = d.getElementById(k); return en.target === t || en.target.contains(t); })[0];
        if (!id) return;
        links.forEach(function (a) { a.removeAttribute('aria-current'); });
        map[id].setAttribute('aria-current', 'true');
      });
    }, { rootMargin: '-30% 0px -60% 0px' });
    watch.forEach(function (w) { io.observe(w); });
  }
  // wide screens: show the outline once the glance card has scrolled away, so it never covers the banner text
  var gl = d.querySelector('.c1-glance');
  if (gl && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (es) {
      es.forEach(function (en) { root.classList.toggle('c1-past-top', !en.isIntersecting && en.boundingClientRect.top < 0); });
    }).observe(gl);
  } else root.classList.add('c1-past-top');
  // language menu
  var lang = d.querySelector('#topnav .c1-lang');
  if (lang) {
    d.addEventListener('click', function (e) { if (lang.open && !lang.contains(e.target)) lang.open = false; });
    lang.addEventListener('keydown', function (e) { if (e.key === 'Escape' && lang.open) { lang.open = false; lang.querySelector('summary').focus(); } });
  }
  // a page opened at #u3 (or another outline target) shows it open
  var h = location.hash.slice(1);
  if (h && /^(u\d+|units|teachers-h|outcomes|readings|how-to-solve|units-dimensions|precalc-toolkit|design-exercise|lab|exam|formulas|glossary|rubric)$/.test(h)) {
    window.addEventListener('load', function () { go(h, false); });
  }
})();
