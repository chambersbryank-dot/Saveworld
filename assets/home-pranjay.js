/* Homepage beach loop. The file contains only beach footage and already
   crossfades back to its first frame, so looping shows no forest, Earth,
   or rocket frame. Reduced motion holds one beach frame. */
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
