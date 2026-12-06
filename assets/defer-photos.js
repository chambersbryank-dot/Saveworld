/* Show reserved hero-strip and Teachers hero photos right after first paint
   (window load, then idle or a short timeout) via a class + CSS backgrounds,
   so the heading can stay LCP. The first Amazing Facts image is cloned into
   its reserved slot (it has alt text) with decoding=async and a fade-in. */
(function () {
  function cloneFacts() {
    document.querySelectorAll(".facts-page template.defer-photo").forEach(function (t) {
      var parent = t.parentNode;
      if (!parent) return;
      var frag = t.content.cloneNode(true);
      frag.querySelectorAll("img").forEach(function (img) {
        img.decoding = "async";
        img.classList.add("defer-photo-in");
      });
      parent.insertBefore(frag, t);
      t.remove();
    });
  }
  function arm() {
    if (arm.done) return;
    arm.done = true;
    document.documentElement.classList.add("photos-on");
    cloneFacts();
  }
  function afterPaint() {
    if ("requestIdleCallback" in window) {
      requestIdleCallback(function () { arm(); }, { timeout: 400 });
    } else {
      setTimeout(arm, 200);
    }
  }
  if (document.readyState === "complete") afterPaint();
  else window.addEventListener("load", afterPaint, { once: true });
})();
