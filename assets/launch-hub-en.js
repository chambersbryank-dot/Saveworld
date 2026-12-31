/* English launch science concept tabs; no data fetch, map, filter or tracking behavior. */
(function () {
  'use strict';
  var root = document.getElementById('orbit-climb');
  if (!root) return;
  var steps = root.querySelectorAll('[data-step]');
  var panels = root.querySelectorAll('[data-panel]');
  steps.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var id = btn.getAttribute('data-step');
      steps.forEach(function (b) { b.setAttribute('aria-pressed', String(b === btn)); });
      panels.forEach(function (p) { p.hidden = p.getAttribute('data-panel') !== id; });
    });
  });
})();
