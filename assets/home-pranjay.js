/* Homepage loop. Ocean and beach from the original hero, with the Earth,
   forest and rocket frames left out. A short crossfade makes the join the
   first frame. Reduced motion holds one beach frame. */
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
/* Keep the hero title below the nav. --spn-h is the bar, and on a wide
   screen it also includes an open dropdown. That height is the first
   row of the hero. The phone menu is an overlay, so it does not move
   the title. */
(function () {
  if (!document.body || !document.body.classList.contains('toc-home')) return;
  var nav = document.getElementById('topnav');
  if (!nav) return;
  function fit() {
    var box = nav.getBoundingClientRect();
    var bottom = box.bottom;
    var open = nav.querySelectorAll('.spn-dd.is-open .spn-sub');
    for (var i = 0; i < open.length; i++) {
      if (getComputedStyle(open[i]).position !== 'absolute') continue;
      var r = open[i].getBoundingClientRect();
      if (r.height > 1 && r.bottom > bottom) bottom = r.bottom;
    }
    document.documentElement.style.setProperty('--spn-h', Math.ceil(bottom - box.top) + 'px');
  }
  fit();
  window.addEventListener('resize', fit);
  window.addEventListener('load', fit);
  if (window.ResizeObserver) new ResizeObserver(fit).observe(nav);
  if (window.MutationObserver) new MutationObserver(fit).observe(nav, {attributes: true, subtree: true, attributeFilter: ['class']});
  nav.addEventListener('click', function () { setTimeout(fit, 240); });
})();
