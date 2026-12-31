/* Print this unit / Print whole course (owner approved Dec 15 2026; Calculus I first).
   A unit's "Print this unit" button builds a print copy of that unit (#crs-pu) and prints only it:
   header (course, unit, address, review date, licence), the unit in page order with films as title + address,
   practice answers and the Try it solution moved to "Answers" at the end, the quiz with an answer key, the
   flashcards, and the sources that unit cites (same numbers as on the page). "Print whole course" (Download menu)
   prints the whole page as before. Labels come from <script id="crs-pu-i18n"> (built by scripts/course_ux.py). */
(function () {
  'use strict';
  var cfgEl = document.getElementById('crs-pu-i18n');
  if (!cfgEl) return;
  var T = JSON.parse(cfgEl.textContent);
  var root = document.documentElement, banks = {}, ours = false;

  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  // Dec 16 2026: quiz and card text may hold <sub>/<sup>; only those two tags become elements
  function txt(tag, cls, t) {
    var e = document.createElement(tag); if (cls) e.className = cls;
    var cur = e, stk = [];
    String(t).split(/(<\/?su[bp]>)/).forEach(function (p) {
      var m = /^<(\/?)(su[bp])>$/.exec(p);
      if (m) { if (m[1]) { if (stk.length) cur = stk.pop(); } else { var x = document.createElement(m[2] === 'sub' ? 'sub' : 'sup'); cur.appendChild(x); stk.push(cur); cur = x; } }
      else if (p) cur.appendChild(document.createTextNode(p));
    });
    return e;
  }
  function bdi(t) { var b = document.createElement('bdi'); b.dir = 'ltr'; b.textContent = t; return b; }

  function bank(unit) {  // the unit's quiz + flashcard file (prefetched so the print dialog opens straight from the tap)
    var q = unit.querySelector('[data-src]');
    if (!q) return Promise.resolve(null);
    var src = q.getAttribute('data-src');
    if (!banks[src]) banks[src] = fetch(src).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; });
    return banks[src];
  }

  function cleanup() {
    var old = document.getElementById('crs-pu');
    if (old) old.remove();
    root.classList.remove('crs-pu-on');
    ours = false;
  }

  function filmLine(fig) {  // a film prints as its caption and address
    var cap = fig.querySelector('figcaption'), a = fig.querySelector('a.crs-film-poster, a[href*="youtube.com"]');
    var t = fig.querySelector('.crs-film-time');
    var p = el('p', 'crs-pu-film');
    if (cap) p.innerHTML = cap.innerHTML;
    if (t) { p.appendChild(document.createTextNode(' (')); p.appendChild(bdi(t.textContent.trim())); p.appendChild(document.createTextNode(')')); }
    if (a) { p.appendChild(el('br')); p.appendChild(document.createTextNode(T.watch + ' ')); p.appendChild(bdi(a.href)); }
    return p;
  }

  function build(unit, data) {
    var n = unit.id.replace(/^u/, '');
    var box = el('div', 'crs-pu');
    box.id = 'crs-pu';
    box.setAttribute('lang', document.documentElement.lang || 'en');
    // header
    var h1 = document.querySelector('h1'), uh = document.getElementById(unit.id + '-h');
    var time = document.querySelector('#authorship time, .crs-review time, dl time');
    var head = el('header', 'crs-pu-head');
    head.appendChild(txt('p', 'crs-pu-course', h1 ? h1.textContent.replace(/\s+/g, ' ').trim() : document.title));
    head.appendChild(txt('h1', 'crs-pu-unit', uh ? uh.textContent.replace(/\s+/g, ' ').trim() : ''));
    var meta = el('p', 'crs-pu-meta');
    meta.appendChild(bdi(location.origin + location.pathname + '#' + unit.id));
    if (time) meta.appendChild(document.createTextNode(' · ' + T.reviewed + ' ' + time.textContent.trim()));
    meta.appendChild(el('br'));
    meta.appendChild(document.createTextNode(T.licence));
    head.appendChild(meta);
    box.appendChild(head);

    // the unit, cleaned for paper
    var body = unit.cloneNode(true);
    body.removeAttribute('id');
    body.querySelectorAll('[id]').forEach(function (e) { e.removeAttribute('id'); });
    body.querySelectorAll('.crs-film-feature, .crs-film-more, .crs-watch').forEach(function (w) {
      var films = w.querySelectorAll('figure.crs-film');
      var keep = el('div', 'crs-pu-films');
      films.forEach(function (f) { keep.appendChild(filmLine(f)); });
      var h = w.querySelector('h3,h4');
      if (h && w.classList.contains('crs-watch')) keep.insertBefore(h.cloneNode(true), keep.firstChild);
      w.replaceWith(keep);
    });
    body.querySelectorAll('figure.crs-film').forEach(function (f) { f.replaceWith(filmLine(f)); });
    body.querySelectorAll('.crs-quizapp, .crs-deck').forEach(function (w) {  // their own headings print with the printed quiz and cards
      var h = w.previousElementSibling; if (h && /^H[2-4]$/.test(h.tagName)) h.remove();
    });
    body.querySelectorAll('.crs-print-row, .crs-quizapp, .crs-deck, .gc-slot, .sol-top, .crs-film-tools, button, .crs-refresh, script, template').forEach(function (e) { e.remove(); });

    var answers = [];
    // Try it: hint stays, full solution goes to Answers
    body.querySelectorAll('.crs-tryit').forEach(function (c) {
      var ds = c.querySelectorAll('details');
      ds.forEach(function (d, i) {
        var sm = d.querySelector('summary'); if (sm) sm.remove();
        if (i === ds.length - 1 && ds.length > 1) {
          var a = el('div', 'crs-pu-ans'); a.appendChild(txt('h3', '', T.tryit_sol)); a.innerHTML += d.innerHTML; answers.push(a); d.remove();
        } else {
          var hp = el('div', 'crs-pu-hint'); hp.appendChild(txt('strong', '', T.hint + ': ')); hp.innerHTML += d.innerHTML; d.replaceWith(hp);
        }
      });
    });
    // practice: each answer to Answers, numbered like the problem
    body.querySelectorAll('ol.crs-prac').forEach(function (ol) {
      var list = el('ol', 'crs-pu-anslist');
      ol.querySelectorAll(':scope > li').forEach(function (li) {
        var ds = li.querySelectorAll('details');
        var item = el('li');
        ds.forEach(function (d, i) {
          var sm = d.querySelector('summary'); if (sm) sm.remove();
          if (i === ds.length - 1) { item.innerHTML = d.innerHTML; d.remove(); }
          else { var hp = el('div', 'crs-pu-hint'); hp.appendChild(txt('strong', '', T.hint + ': ')); hp.innerHTML += d.innerHTML; d.replaceWith(hp); }
        });
        list.appendChild(item);
      });
      var a = el('div', 'crs-pu-ans'); a.appendChild(txt('h3', '', T.practice)); a.appendChild(list); answers.push(a);
    });
    // everything else that was folded (worked-example steps, Go Deeper) prints open
    body.querySelectorAll('details').forEach(function (d) {
      var sm = d.querySelector(':scope > summary');
      if (sm) { var h = sm.querySelector('h2,h3,h4'); if (h) sm.replaceWith(h); else sm.remove(); }
      var div = el('div', d.className); while (d.firstChild) div.appendChild(d.firstChild); d.replaceWith(div);
    });
    box.appendChild(body);

    // flashcards and quiz from the unit's bank
    if (data) {
      var heads = unit.querySelectorAll('h3');
      function label(cls, fallback) {
        var w = unit.querySelector(cls);
        var h = w && w.previousElementSibling && /^H[2-4]$/.test(w.previousElementSibling.tagName) ? w.previousElementSibling : null;
        return h ? h.textContent.trim() : fallback;
      }
      if (data.cards && data.cards.length) {
        var fc = el('section', 'crs-pu-cards'); fc.appendChild(txt('h3', '', label('.crs-deck', T.cards)));
        var dl = el('dl');
        data.cards.forEach(function (c) { dl.appendChild(txt('dt', '', c.f)); dl.appendChild(txt('dd', '', c.b)); });
        fc.appendChild(dl); box.appendChild(fc);
      }
      if (data.quiz && data.quiz.length) {
        var qz = el('section', 'crs-pu-quiz'); qz.appendChild(txt('h3', '', label('.crs-quizapp', T.quiz)));
        var ol = el('ol'), key = el('ol', 'crs-pu-anslist');
        data.quiz.forEach(function (q) {
          var li = el('li'); li.appendChild(txt('p', '', q.q));
          var right;
          if (q.type === 'tf') {
            li.appendChild(txt('p', 'crs-pu-opts', T.truth + ' / ' + T.fals));
            right = q.ok ? T.truth : T.fals;
          } else {
            var opts = el('ol', 'crs-pu-opts'); opts.type = 'a';
            (q.opts || []).forEach(function (o) { opts.appendChild(txt('li', '', o)); });
            li.appendChild(opts);
            right = String.fromCharCode(97 + q.ok) + ') ' + (q.opts || [])[q.ok];
          }
          ol.appendChild(li);
          key.appendChild(txt('li', '', right + (q.why ? ' · ' + q.why : '')));
        });
        qz.appendChild(ol); box.appendChild(qz);
        var ak = el('div', 'crs-pu-ans'); ak.appendChild(txt('h3', '', T.key)); ak.appendChild(key); answers.push(ak);
      }
    }
    // Answers
    if (answers.length) {
      var as = el('section', 'crs-pu-answers'); as.appendChild(txt('h2', '', T.answers));
      answers.forEach(function (a) { as.appendChild(a); });
      box.appendChild(as);
    }
    // the sources this unit cites, with the page's numbers
    var nums = [];
    box.querySelectorAll('sup.crs-cite a[href^="#src-"]').forEach(function (a) {
      var k = parseInt(a.getAttribute('href').slice(5), 10);
      if (nums.indexOf(k) < 0) nums.push(k);
    });
    nums.sort(function (a, b) { return a - b; });
    if (nums.length) {
      var ss = el('section', 'crs-pu-src'); ss.appendChild(txt('h2', '', T.sources));
      var sl = el('ul');
      nums.forEach(function (k) {
        var s = document.getElementById('src-' + k);
        if (!s) return;
        var li = el('li'); li.appendChild(txt('span', 'crs-pu-n', k + '. '));
        var c = s.cloneNode(true); c.querySelectorAll('.crs-backs, .crs-back').forEach(function (b) { b.remove(); });
        var span = el('span'); span.innerHTML = c.innerHTML; li.appendChild(span); sl.appendChild(li);
      });
      ss.appendChild(sl); box.appendChild(ss);
    }
    box.querySelectorAll('a[href^="#"]').forEach(function (a) { a.removeAttribute('href'); });
    return box;
  }

  var busy = 0;
  function printUnit(btn) {
    var unit = document.getElementById(btn.getAttribute('data-unit'));
    if (!unit || Date.now() - busy < 1500) return;  // one print per tap (the page can pass a tap on twice)
    busy = Date.now();
    var fold = unit.closest('details');
    if (fold && !fold.open) fold.open = true;  // also starts the unit's equations rendering
    bank(unit).then(function (data) {
      cleanup();
      setTimeout(function () {  // one tick for the equations to render
        document.body.appendChild(build(unit, data));
        root.classList.add('crs-pu-on');
        ours = true;
        window.print();
      }, 60);
    });
  }

  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.crs-print-unit');
    if (b) { e.preventDefault(); printUnit(b); return; }
    var c = e.target.closest && e.target.closest('[data-print-course]');
    if (c) {
      e.preventDefault(); cleanup();
      var pop = c.closest('[hidden], .crs-dl-pop'); if (pop) pop.hidden = true;
      window.print();
    }
  });
  // prefetch on approach so the dialog opens without a wait (iPhone and iPad need the print to follow the tap)
  ['pointerover', 'focusin', 'touchstart'].forEach(function (ev) {
    document.addEventListener(ev, function (e) {
      var b = e.target.closest && e.target.closest('.crs-print-unit');
      if (b) { var u = document.getElementById(b.getAttribute('data-unit')); if (u) bank(u); }
    }, { passive: true });
  });
  document.querySelectorAll('details.crs-urow').forEach(function (d) {
    d.addEventListener('toggle', function () { if (d.open) { var u = d.querySelector('section.crs-unit'); if (u) bank(u); } });
  });
  // the browser's own Print menu always prints the whole course
  window.addEventListener('beforeprint', function () { if (!ours) cleanup(); });
  window.addEventListener('afterprint', function () { if (ours) cleanup(); });
})();
