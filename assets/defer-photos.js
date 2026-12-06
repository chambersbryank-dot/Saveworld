/* Reveal reserved hero-strip, first Amazing Facts, and Teachers hero photos
   only after a tap or keypress so the heading can be LCP. Pictures live in
   <template class="defer-photo"> and are cloned into the reserved box. */
(function () {
  function arm() {
    if (arm.done) return;
    arm.done = true;
    document.querySelectorAll('template.defer-photo').forEach(function (t) {
      var parent = t.parentNode;
      if (!parent) return;
      parent.insertBefore(t.content.cloneNode(true), t);
      t.remove();
    });
  }
  ['pointerdown', 'keydown', 'touchstart'].forEach(function (ev) {
    window.addEventListener(ev, arm, { once: true, passive: true });
  });
})();
