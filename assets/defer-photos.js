/* Load reserved hero-strip, first Amazing Facts, and Teachers hero photos
   only after a tap or keypress so the heading can be LCP. URLs must be our
   assets or the media.savingplanets.com CDN. */
(function () {
  function ok(v) {
    if (!v || /[<>"']/.test(v) || /(?:^|[\s,])(?:javascript:|data:)/i.test(v)) return false;
    var p = v.split(','), i, u;
    for (i = 0; i < p.length; i++) {
      u = p[i].trim().split(/\s+/)[0];
      if (!/^(https:\/\/media\.savingplanets\.com\/|(?:\.\.\/)?assets\/)/.test(u)) return false;
    }
    return true;
  }
  function apply(el) {
    var v = el.getAttribute('data-srcset');
    if (v && ok(v)) { el.setAttribute('srcset', v); el.removeAttribute('data-srcset'); }
    v = el.getAttribute('data-src');
    if (v && ok(v)) { el.setAttribute('src', v); el.removeAttribute('data-src'); }
    v = el.getAttribute('data-poster');
    if (v && ok(v)) { el.setAttribute('poster', v); el.removeAttribute('data-poster'); }
  }
  function arm() {
    if (arm.done) return;
    arm.done = true;
    document.querySelectorAll(
      '.page-hero.pg-anim source[data-srcset], .page-hero.pg-anim img[data-src], ' +
      '.facts-page .w-card.af-lcp-card source[data-srcset], .facts-page .w-card.af-lcp-card img[data-src], ' +
      '.t-hero-still-pic source[data-srcset], .t-hero-media source[data-srcset], ' +
      'img.t-hero-still[data-src], video.t-hero-video[data-poster], video.t-hero-video source[data-src]'
    ).forEach(apply);
  }
  ['pointerdown', 'keydown', 'touchstart'].forEach(function (ev) {
    window.addEventListener(ev, arm, { once: true, passive: true });
  });
})();
