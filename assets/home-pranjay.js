/* Homepage shoreline loop. The file is waves at Wangerooge only. A 2.5s
   crossfade joins two matching moments, and the last frame is the first
   frame. Reduced motion holds one beach frame. */
(function () {
  if (!document.body || !document.body.classList.contains('toc-home')) return;
  var v = document.querySelector('video.hero-video');
  if (!v || v.classList.contains('hero-video-off')) return;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function arm() { v.classList.add('is-coast'); }
  v.addEventListener('loadeddata', arm);
  if (reduce) {
    v.loop = false;
    v.removeAttribute('loop');
    v.pause();
    function hold() {
      try { v.currentTime = 0.4; } catch (e) {}
      arm();
    }
    if (v.readyState >= 1) hold();
    else v.addEventListener('loadedmetadata', hold, { once: true });
    return;
  }
  v.loop = true;
  v.setAttribute('loop', '');
  var p = v.play && v.play();
  if (p && p.catch) p.catch(function () {});
})();
/* On a phone the two hero gaps stay equal, and the first one is tall enough
   that Vision starts below the screen. The Donate button then sits on the
   waves, clear of the title, the buttons, and the credit. */
(function () {
  if (!document.body || !document.body.classList.contains('toc-home')) return;
  var hero = document.querySelector('.hero.space-hero');
  var narrow = window.matchMedia('(max-width:430px)');
  function place() {
    if (!hero) return;
    if (!narrow.matches) { hero.style.removeProperty('--hero-gap'); return; }
    var last = hero.querySelector('.hero-ctas .hero-cta:last-of-type');
    if (!last) return;
    var gap = Math.max(20, Math.ceil(window.innerHeight - last.getBoundingClientRect().bottom + 16));
    if (hero.style.getPropertyValue('--hero-gap') !== gap + 'px') hero.style.setProperty('--hero-gap', gap + 'px');
  }
  place();
  window.addEventListener('resize', place);
  window.addEventListener('load', place);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(place);
  if (window.ResizeObserver) {
    var box = hero.querySelector('.hero-content');
    if (box) new ResizeObserver(place).observe(box);
  }
  setTimeout(place, 500);
})();
