/* Reveal reserved hero-strip, first Amazing Facts, and Teachers hero photos
   right after first paint (window load, then idle or a short timeout).
   Pictures live in <template class="defer-photo"> and are cloned into the
   reserved box with decoding=async and a short fade-in. */
(function () {
  function arm() {
    if (arm.done) return;
    arm.done = true;
    document.querySelectorAll('template.defer-photo').forEach(function (t) {
      var parent = t.parentNode;
      if (!parent) return;
      var frag = t.content.cloneNode(true);
      frag.querySelectorAll('img').forEach(function (img) {
        img.decoding = 'async';
        img.classList.add('defer-photo-in');
      });
      parent.insertBefore(frag, t);
      t.remove();
    });
  }
  function afterPaint() {
    if ('requestIdleCallback' in window) {
      requestIdleCallback(function () { arm(); }, { timeout: 400 });
    } else {
      setTimeout(arm, 200);
    }
  }
  if (document.readyState === 'complete') afterPaint();
  else window.addEventListener('load', afterPaint, { once: true });
})();
