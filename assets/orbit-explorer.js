/* Orbit explorer for Space.html #satmap (Dec 13 2026). Data: assets/data/orbit-explorer.<lang>.json, built by
   scripts/build-orbit-explorer.py. Lap time, speed and laps per day come from Kepler's third law unless the data gives the
   lap time. Drawn on one canvas; the same facts are in the card, the lessons and the table, so nothing depends on the canvas.
   Nothing here is a live position. */
(function () {
  'use strict';
  var root = document.getElementById('satmap');
  if (!root || !root.classList.contains('oe')) return;

  var MU = 398600.4418, RE = 6378.137, GEO_ALT = 35786, SIDEREAL = 1436.068, MOON_D = 384400, MOON_T = 27.321661 * 1440;
  var COL = { leo: '#5ad1ff', sso: '#7cf0b2', meo: '#ffc24b', geo: '#c9a2ff', heo: '#ff8fa3', l1: '#ffe08a', l2: '#ffe08a', cruise: '#ffffff' };
  var lang = document.documentElement.lang || 'en';
  var rtl = document.documentElement.dir === 'rtl';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var nf0 = new Intl.NumberFormat(lang, { maximumFractionDigits: 0 });
  var nf1 = new Intl.NumberFormat(lang, { maximumFractionDigits: 1 });
  var nf2 = new Intl.NumberFormat(lang, { maximumFractionDigits: 2 });

  var canvas = root.querySelector('.oe-canvas'), ctx = canvas.getContext('2d');
  var card = root.querySelector('.oe-card'), note = root.querySelector('.oe-note'), clock = root.querySelector('.oe-clock');
  var playBtn = root.querySelector('.oe-play'), input = root.querySelector('#oe-q'), sugg = root.querySelector('#oe-sugg');
  var D, UI, sats = [], byId = {};
  var st = { view: 'near', scale: 'read', cat: 'all', sel: null, hover: null, play: !reduce, t: 0, last: 0, visible: true };
  var S = 600, H = 500, dpr = 1, hits = [], tex = null, globe = null, sunImg = null, moonImg = null;

  function fmt(s, o) { return String(s).replace(/\{(\w+)\}/g, function (m, k) { return o[k] != null ? o[k] : m; }); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function km(x) { return nf1.format(x) + ' ' + UI.km; }
  function norm(s) { return String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); }

  // Guided mission: local state only. The free explorer and its data table are unchanged.
  function initGuided(G) {
    var L = G.strings, ids = G.missionIds, evidence = G.evidence, choice = {}, step = -1, result = null;
    var link = new URL(location.href), share = 'satmap-lesson', prior = null;
    var stage = root.querySelector('.oe-stage'), head = root.querySelector('.oe-head');
    var nav = document.createElement('div'), pane = document.createElement('div');
    var canvasLabel = canvas.getAttribute('aria-label');
    var units = function (unit, x, digits) {
      // Match the Arabic free explorer's minute unit, retaining locale digit formatting.
      if (lang === 'ar' && unit === 'minute') {
        return new Intl.NumberFormat(lang, {maximumFractionDigits:digits}).format(x) + '\u00a0' + UI.min;
      }
      return new Intl.NumberFormat(lang, {style:'unit', unit:unit, unitDisplay:'short', maximumFractionDigits:digits}).format(x);
    };
    var values = {
      geoAltitude: units('kilometer', G.facts.geoAltitudeKm, 0), paceAltitude: units('kilometer', G.facts.paceAltitudeKm, 1),
      pacePeriod: units('minute', G.facts.paceOrbitMinutes, 1), cloudCover: new Intl.NumberFormat(lang, {style:'percent', maximumFractionDigits:2}).format(evidence.matchedAreaCloudCoverPercent/100),
      observationDate: new Intl.DateTimeFormat(lang, {dateStyle:'long', timeZone:'UTC', calendar:'gregory'}).format(new Date(evidence.groundObservationUtc)),
      groundTime: evidence.groundObservationUtc.slice(11,16), satMatchTime: evidence.satelliteMatchUtc.slice(11,16),
      imageTime: evidence.visibleImageStampUtc.slice(11,16), matchOffset: units('minute', evidence.matchOffsetMinutes, 0),
      imageOffset: units('minute', evidence.imageOffsetMinutes, 0)
    };
    var x = function (key) {
      return esc(L[key]).replace(/\{(\w+)\}/g, function (m,k) {
        return Object.prototype.hasOwnProperty.call(values,k) ? '<bdi>' + esc(values[k]) + '</bdi>' : m;
      }).replace(/GOES-(?:16|19)|\bPACE\b|\bUTC\b/g, '<bdi dir="ltr">$&</bdi>');
    };
    var button = function (id, key, extra) {
      return '<button type="button" class="oe-pill" data-guided="' + id + '"' + (extra || '') + '>' + x(key) + '</button>';
    };
    var para = function (k) { return '<p>' + x(k) + '</p>'; };
    var status = '<p class="oe-guide-status" role="status"></p>';
    var stepNames = ['stepPredict','stepCompare','stepEvidence','stepExplain'];
    nav.className = 'oe-guide-nav';
    nav.innerHTML = button('start','start') + button('explore','explore');
    pane.className = 'oe-guide-pane oe-card';
    pane.hidden = true;
    pane.setAttribute('aria-labelledby','oe-guide-heading');
    pane.setAttribute('role','region');
    card.after(pane);
    head.append(nav);
    var model = document.createElement('p');
    model.className = 'oe-guide-model';
    model.textContent = L.modelBadge;
    stage.prepend(model);

    function statusText(key) {
      var e = pane.querySelector('[role=status]');
      if (e) e.innerHTML = key ? x(key) : '';
    }
    function putUrl(active) {
      link = new URL(location.href);
      if (active) link.searchParams.set(share,G.id);
      else link.searchParams.delete(share);
      link.hash = 'satmap';
      history.replaceState(history.state,'',link);
    }
    function moveFocus() {
      var h = pane.querySelector('h3');
      if (!h) return;
      h.focus({preventScroll:true});
      var navTop = (document.getElementById('topnav') || document.querySelector('nav'));
      var n = navTop ? Math.max(0,navTop.getBoundingClientRect().bottom) : 0;
      if (h.getBoundingClientRect().top < n || h.getBoundingClientRect().bottom + 90 > window.innerHeight) {
        root.querySelector('.oe-main').scrollIntoView({block:'start',behavior:'auto'});
      }
    }
    function syncStage() {
      root.classList.toggle('oe-guided',step>=0);
      root.classList.toggle('oe-blind',step===0);
      pane.hidden = step<0; card.hidden = step>=0;
      nav.querySelector('[data-guided=start]').setAttribute('aria-pressed',step>=0?'true':'false');
      nav.querySelector('[data-guided=explore]').setAttribute('aria-pressed',step<0?'true':'false');
      if (step>=0) {
        canvas.setAttribute('aria-label', L.modelBadge + '. ' + (step === 0 ? L.predictIntro : L.comparePrompt));
        st.hover = null;
        if (step===0) st.sel = null;
        else if (st.sel!==ids.orbitA && st.sel!==ids.orbitB) st.sel = ids.orbitA;
        setView('near',true);
        showLesson(st.sel===ids.orbitA?'geo':st.sel===ids.orbitB?'sso':'leo');
      } else {
        canvas.setAttribute('aria-label',canvasLabel);
        if (prior) { st.sel=prior.sel; setView(prior.view,true); setCat(prior.cat); setScale(prior.scale); setPlay(prior.play); showLesson(prior.lesson); prior=null; }
        renderCard();
      }
      resize(); kick();
    }
    function choices(job) {
      return '<label class="oe-guide-job"><span>' + x(job) + '</span><select data-job="' + job + '">' +
        '<option value="">' + x('choose') + '</option>' + ['orbitA','orbitB'].map(function (k) {
          return '<option value="' + k + '"' + (choice[job] === k ? ' selected' : '') + '>' + x(k) + '</option>';
        }).join('') + '</select></label>';
    }
    function revealCard(k, name, why) {
      var s = byId[ids[k]];
      var alt = s.reg === 'geo' ? G.facts.geoAltitudeKm : G.facts.paceAltitudeKm;
      return '<article class="oe-guide-cell"><h4>' + x(k) + ' · ' + x(name) + '</h4>' + para(why) +
        '<dl class="oe-facts">' + row(UI.fAlt,km(alt)) + row(UI.fPeriod,fmtPeriod(periodMin(s))) + '</dl>' +
        button(k,name,' aria-pressed="' + (st.sel===ids[k]?'true':'false') + '"') + '</article>';
    }
    function render(focus) {
      syncStage();
      if (step<0) return;
      var h = '<h3 id="oe-guide-heading" class="oe-card-title" tabindex="-1">' + x('title') + '</h3><ol class="oe-guide-steps" aria-label="' + esc(L.stepsLabel) + '">' +
        stepNames.map(function (k,i) { return '<li' + (step===i?' aria-current="step"':'') + '>' + x(k) + '</li>'; }).join('') + '</ol>';
      if (step===0) {
        h += para('predictIntro') + '<div class="oe-guide-pair"><article class="oe-guide-cell"><h4>' + x('orbitA') + '</h4>' + para('orbitACue') +
          '</article><article class="oe-guide-cell"><h4>' + x('orbitB') + '</h4>' + para('orbitBCue') + '</article></div>' +
          '<div class="oe-guide-pair">' + choices('stormJob') + choices('oceanJob') + '</div>' + status;
      } else if (step===1) {
        h += para('comparePrompt') + '<ul class="oe-guide-choices"><li>' + x('stormJob') + ' <strong>' + x(choice.stormJob) + '</strong></li><li>' + x('oceanJob') + ' <strong>' + x(choice.oceanJob) + '</strong></li></ul><div class="oe-guide-pair">' + revealCard('orbitA','goesName','goesWhy') +
          revealCard('orbitB','paceName','paceWhy') + '</div>' + para('scalePrompt') + para('periodRevisit');
      } else if (step===2) {
        h += '<h4>' + x('evidenceTitle') + '</h4>' + para('evidenceIntro') +
          '<div class="oe-guide-pair"><article class="oe-guide-cell"><h4>' + x('groundLabel') + '</h4>' + para('groundResult') +
          '</article><article class="oe-guide-cell"><h4>' + x('satLabel') + '</h4>' + para('satResult') + '</article></div>' +
          '<figure class="oe-guide-image"><img width="400" height="400" decoding="async" referrerpolicy="no-referrer" src="' + esc(evidence.satelliteImageUrl) + '" alt="' + esc(L.imageAlt) +
          '"><figcaption>' + x('satCredit') + '</figcaption></figure>' + para('offsetNote') + para('groundCredit') +
          '<p><a href="' + esc(evidence.matchRecordUrl) + '">' + x('matchLink') + '</a></p>';
      } else {
        h += '<fieldset class="oe-guide-answers"><legend>' + x('explainPrompt') + '</legend>' + ['choiceA','choiceB','choiceC'].map(function (k) {
          return '<label><input type="radio" name="oe-evidence-answer" value="' + k + '"' + (result===k?' checked':'') + '> ' + x(k) + '</label>';
        }).join('') + '</fieldset>' + status + '<div data-guided-finish hidden><h4>' + x('done') + '</h4>' + para('reflection') +
          '<p><a class="oe-pill" href="' + esc(G.links.orbitLabPath) + '">' + x('nextLab') + '</a></p></div>';
      }
      h += '<div class="oe-guide-actions">' + (step>0?button('back','back'):'') +
        (step===0?button('commit','commit'):step<3?button('next','next'):button('check','checkAnswer')+button('restart','restart')) + '</div>';
      pane.innerHTML = h;
      if (focus) moveFocus();
    }
    function start() {
      var active = root.querySelector('.oe-ltab[aria-selected=true]');
      if (step<0) prior = {view:st.view,sel:st.sel,cat:st.cat,scale:st.scale,play:st.play,lesson:active ? active.dataset.lesson : 'leo'};
      st.cat = 'all'; step = 0; choice = {}; result = null;
      setScale('read'); setPlay(!reduce); putUrl(true); render(true);
    }
    function handle(e) {
      var b = e.target.closest('button[data-guided]');
      if (!b) return;
      var act = b.dataset.guided;
      if (act==='start' || act==='restart') start();
      else if (act==='explore') { step=-1; putUrl(false); render(false); nav.querySelector('[data-guided=start]').focus(); }
      else if (act==='commit' && step===0) {
        if (!choice.stormJob || !choice.oceanJob) { statusText('selectBoth'); return; }
        step=1; render(true);
      } else if (act==='back' || act==='next') { step += act==='back'?-1:1; render(true); }
      else if (act==='orbitA' || act==='orbitB') {
        st.sel=ids[act]; showLesson(act==='orbitA'?'geo':'sso'); draw();
        pane.querySelectorAll('[data-guided=orbitA],[data-guided=orbitB]').forEach(function (p) {
          p.setAttribute('aria-pressed',p===b?'true':'false');
        });
      } else if (act==='check') {
        var answer=pane.querySelector('[name=oe-evidence-answer]:checked');
        if (!answer) { pane.querySelector('[name=oe-evidence-answer]').focus(); return; }
        result=answer.value;
        pane.querySelector('[data-guided-finish]').hidden=result!==G.correctEvidenceChoice;
        statusText(result===G.correctEvidenceChoice?'correct':result==='choiceA'?'retryA':'retryC');
      }
    }
    nav.addEventListener('click',handle); pane.addEventListener('click',handle);
    pane.addEventListener('change',function (e) {
      if(e.target.dataset.job) choice[e.target.dataset.job]=e.target.value;
      if(e.target.name==='oe-evidence-answer') { statusText(''); pane.querySelector('[data-guided-finish]').hidden=true; }
    });
    if (link.searchParams.get(share)===G.id) start();
  }

  // ---------- orbit maths ----------
  function semi(s) {
    if (s.reg === 'geo') return RE + GEO_ALT;
    if (s.reg === 'heo') { var rp = s.peri + (s.centre ? 0 : RE), ra = s.apo + (s.centre ? 0 : RE); return (rp + ra) / 2; }
    return RE + s.alt;
  }
  function periodMin(s) {
    if (s.period) return s.period;
    if (s.reg === 'geo') return SIDEREAL;
    var a = semi(s); return 2 * Math.PI * Math.sqrt(a * a * a / MU) / 60;
  }
  function fmtPeriod(m) {
    if (m < 120) return nf1.format(m) + ' ' + UI.min;
    if (m < 72 * 60) { var h = Math.floor(Math.round(m) / 60), mm = Math.round(m) % 60; return h + ' ' + UI.h + ' ' + mm + ' ' + UI.min; }
    return nf1.format(m / 1440) + ' ' + UI.days;
  }
  function family(s) { return s.reg === 'leo' && s.sso ? 'sso' : s.reg; }
  function viewOf(s) { return { leo: 'near', meo: 'near', geo: 'near', heo: 'high', l1: 'sun', l2: 'sun' }[s.reg] || null; }
  function inCat(s, c) {
    if (c === 'all') return true;
    if (c === 'beyond') return s.reg === 'l1' || s.reg === 'l2' || s.reg === 'cruise';
    return s.fn === c;
  }

  // ---------- data ----------
  fetch(root.getAttribute('data-src')).then(function (r) { return r.json(); }).then(function (d) {
    D = d; UI = d.ui; sats = d.sats;
    var k = 0;
    sats.forEach(function (s, i) {
      byId[s.id] = s;
      s.raan = (k++ * 137.508) * Math.PI / 180;
      s.phase = (i * 0.618034 % 1) * Math.PI * 2;
    });
    init();
  }).catch(function () { root.classList.add('oe-failed'); });

  function loadImg(src, cb) { if (!src) return; var im = new Image(); im.onload = function () { cb(im); }; im.src = src; }

  function init() {
    root.classList.add('oe-ready');
    loadImg(root.getAttribute('data-sun'), function (im) { sunImg = im; });
    loadImg(root.getAttribute('data-moon'), function (im) { moonImg = im; });
    loadImg(root.getAttribute('data-tex'), function (im) {
      var c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight;
      var x = c.getContext('2d'); x.drawImage(im, 0, 0);
      try { tex = { w: c.width, h: c.height, d: x.getImageData(0, 0, c.width, c.height).data }; globe = null; } catch (e) { tex = null; }
    });
    wire();
    resize();
    if ('ResizeObserver' in window) new ResizeObserver(resize).observe(canvas.parentNode); else window.addEventListener('resize', resize);
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { st.visible = es[0].isIntersecting; if (st.visible) kick(); }, { rootMargin: '120px' }).observe(canvas);
    setPlay(st.play);
    applyHash();
    renderCard();
    if (D.guidedLesson) initGuided(D.guidedLesson);
    kick();
  }

  function applyHash() {
    var h = location.hash;
    if (h === '#lagrange') { setView('sun'); showLesson('lp'); }
    else if (h === '#beyond') { setCat('beyond'); showLesson('beyond'); }
  }

  // ---------- controls ----------
  function wire() {
    root.querySelectorAll('.oe-chip').forEach(function (b) { b.addEventListener('click', function () { setCat(b.getAttribute('data-cat')); }); });
    root.querySelectorAll('.oe-view').forEach(function (b) {
      b.addEventListener('click', function () { setView(b.getAttribute('data-view')); });
      b.addEventListener('keydown', function (e) { tabKeys(e, '.oe-view', function (n) { setView(n.getAttribute('data-view')); }); });
    });
    root.querySelectorAll('.oe-scale-btn').forEach(function (b) { b.addEventListener('click', function () { setScale(b.getAttribute('data-scale')); }); });
    playBtn.addEventListener('click', function () { setPlay(!st.play); });
    root.querySelectorAll('.oe-ltab').forEach(function (b) {
      b.addEventListener('click', function () { showLesson(b.getAttribute('data-lesson')); });
      b.addEventListener('keydown', function (e) { tabKeys(e, '.oe-ltab', function (n) { showLesson(n.getAttribute('data-lesson')); }); });
    });
    root.addEventListener('click', function (e) {
      var p = e.target.closest('[data-sat]');
      if (p && root.contains(p)) { select(p.getAttribute('data-sat'), true); }
    });
    canvas.addEventListener('click', function (e) { var h = hitAt(e); if (h) select(h.id, false); });
    canvas.addEventListener('mousemove', function (e) {
      var h = hitAt(e), id = h ? h.id : null;
      canvas.style.cursor = h ? 'pointer' : '';
      if (id !== st.hover) { st.hover = id; if (!st.play) draw(); }
    });
    canvas.addEventListener('mouseleave', function () { st.hover = null; if (!st.play) draw(); });
    // search combobox
    var active = -1, list = [];
    function close() { sugg.hidden = true; input.setAttribute('aria-expanded', 'false'); input.removeAttribute('aria-activedescendant'); active = -1; }
    function show() {
      var q = norm(input.value.trim());
      if (!q) { close(); return; }
      list = sats.filter(function (s) { return norm(s.name + ' ' + s.id + ' ' + (s.agency || '')).indexOf(q) >= 0; }).slice(0, 8);
      sugg.innerHTML = list.length ? list.map(function (s, i) {
        return '<li role="option" id="oe-opt-' + i + '" data-sat="' + esc(s.id) + '"><span class="oe-dot" style="background:' + COL[family(s)] + '"></span><bdi>' + esc(s.name) + '</bdi>' +
          '<small>' + esc(badge(s)) + '</small></li>';
      }).join('') : '<li class="oe-none" role="option" aria-disabled="true">' + esc(UI.noMatch) + '</li>';
      sugg.hidden = false; input.setAttribute('aria-expanded', 'true'); active = -1;
    }
    function mark() {
      sugg.querySelectorAll('[role=option]').forEach(function (li, i) { li.classList.toggle('is-active', i === active); li.setAttribute('aria-selected', i === active ? 'true' : 'false'); });
      if (active >= 0) input.setAttribute('aria-activedescendant', 'oe-opt-' + active);
    }
    input.addEventListener('input', show);
    input.addEventListener('focus', function () { if (input.value) show(); });
    input.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { if (sugg.hidden) show(); active = Math.min(active + 1, list.length - 1); mark(); e.preventDefault(); }
      else if (e.key === 'ArrowUp') { active = Math.max(active - 1, 0); mark(); e.preventDefault(); }
      else if (e.key === 'Enter') { var s = list[active >= 0 ? active : 0]; if (s) { select(s.id, true); input.value = s.name; close(); } e.preventDefault(); }
      else if (e.key === 'Escape') { close(); }
    });
    sugg.addEventListener('mousedown', function (e) { e.preventDefault(); });
    sugg.addEventListener('click', function (e) { var li = e.target.closest('[data-sat]'); if (li) { input.value = byId[li.getAttribute('data-sat')].name; close(); } });
    input.addEventListener('blur', function () { setTimeout(close, 120); });
  }
  function tabKeys(e, sel, go) {
    var tabs = Array.prototype.slice.call(root.querySelectorAll(sel)), i = tabs.indexOf(e.currentTarget), n = null;
    var fwd = rtl ? 'ArrowLeft' : 'ArrowRight', back = rtl ? 'ArrowRight' : 'ArrowLeft';
    if (e.key === fwd) n = tabs[(i + 1) % tabs.length]; else if (e.key === back) n = tabs[(i - 1 + tabs.length) % tabs.length];
    else if (e.key === 'Home') n = tabs[0]; else if (e.key === 'End') n = tabs[tabs.length - 1];
    if (n) { e.preventDefault(); n.focus(); go(n); }
  }
  function setCat(c) {
    st.cat = c;
    root.querySelectorAll('.oe-chip').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-cat') === c ? 'true' : 'false'); });
    if (st.sel && !inCat(byId[st.sel], c)) st.sel = null;
    var counts = { near: 0, high: 0, sun: 0 };
    sats.forEach(function (s) { var v = viewOf(s); if (v && inCat(s, c)) counts[v]++; });
    if (!counts[st.view]) { var best = 'near'; ['near', 'high', 'sun'].forEach(function (v) { if (counts[v] > counts[best]) best = v; }); if (counts[best]) setView(best, true); }
    if (c === 'beyond') showLesson('beyond');
    renderCard(); kick();
  }
  function setView(v, quiet) {
    st.view = v;
    root.querySelectorAll('.oe-view').forEach(function (b) { var on = b.getAttribute('data-view') === v; b.setAttribute('aria-selected', on ? 'true' : 'false'); b.tabIndex = on ? 0 : -1; });
    root.querySelector('.oe-scale').hidden = v !== 'near';
    note.textContent = v === 'near' ? (st.scale === 'read' ? UI.noteRead : UI.noteTrue) + ' ' + UI.spread : v === 'high' ? UI.noteHigh : UI.noteSun;
    if (st.sel && viewOf(byId[st.sel]) !== v) st.sel = null;
    if (!quiet) renderCard();
    kick();
  }
  function setScale(s) {
    st.scale = s;
    root.querySelectorAll('.oe-scale-btn').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-scale') === s ? 'true' : 'false'); });
    globe = null; setView(st.view, true);
  }
  function setPlay(p) {
    st.play = p; playBtn.setAttribute('aria-pressed', p ? 'true' : 'false');
    playBtn.textContent = p ? playBtn.getAttribute('data-pause') : playBtn.getAttribute('data-play');
    st.last = 0; kick();
  }
  function showLesson(k) {
    root.querySelectorAll('.oe-ltab').forEach(function (b) { var on = b.getAttribute('data-lesson') === k; b.setAttribute('aria-selected', on ? 'true' : 'false'); b.tabIndex = on ? 0 : -1; });
    root.querySelectorAll('.oe-lesson').forEach(function (p) { p.hidden = p.id !== 'oe-lesson-' + k; });
  }
  function select(id, scroll) {
    var s = byId[id]; if (!s) return;
    if (!inCat(s, st.cat)) setCat('all');
    st.sel = id;
    var v = viewOf(s);
    if (v) { setView(v, true); showLesson(v === 'sun' ? 'lp' : family(s)); } else showLesson('beyond');
    renderCard();
    kick();
    if (scroll) {
      var tgt = v ? root.querySelector('.oe-stage') : root.querySelector('.oe-lessons'), r = tgt.getBoundingClientRect();
      if (r.top < 0 || r.top > window.innerHeight * 0.6) tgt.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
    }
  }

  // ---------- card ----------
  function badge(s) {
    if (s.reg === 'leo') return s.sso ? 'LEO · SSO' : 'LEO';
    if (s.reg === 'cruise') return UI.c_beyond;
    return s.reg.toUpperCase();
  }
  function row(k, v) { return '<div><dt>' + esc(k) + '</dt><dd><bdi>' + esc(v) + '</bdi></dd></div>'; }
  function renderCard() {
    if (!UI) return;
    var s = st.sel && byId[st.sel];
    if (!s) {
      var n = sats.filter(function (x) { return viewOf(x) === st.view && inCat(x, st.cat); }).length;
      card.innerHTML = '<p class="oe-card-intro">' + esc(UI.pick) + '</p><p class="oe-count">' + esc(fmt(UI.count, { n: nf0.format(n) })) + '</p>' +
        '<ul class="oe-card-list">' + sats.filter(function (x) { return viewOf(x) === st.view && inCat(x, st.cat); }).map(function (x) {
          return '<li><button type="button" class="oe-pill" data-sat="' + esc(x.id) + '"><span class="oe-dot" style="background:' + COL[family(x)] + '"></span><bdi>' + esc(x.name) + '</bdi></button></li>';
        }).join('') + '</ul>';
      return;
    }
    var h = '<p class="oe-badges"><span class="oe-badge" style="--c:' + COL[family(s)] + '">' + esc(badge(s)) + '</span>' +
      (s.when && /^NET|^\d{4}-\d\d$/.test(s.when) ? '<span class="oe-badge oe-badge-plan">' + esc(UI.planned) + '</span>' : '') + '</p>' +
      '<h3 class="oe-card-title"><bdi>' + esc(s.name) + '</bdi></h3><p class="oe-does">' + esc(s.does) + '</p><dl class="oe-facts">';
    var calc = false;
    if (s.reg === 'leo' || s.reg === 'meo') {
      var P = periodMin(s), a = semi(s);
      h += row(UI.fAlt, km(s.alt));
      if (s.inc != null) h += row(UI.fInc, nf2.format(s.inc) + '°' + (s.incCalc ? ' *' : ''));
      h += row(UI.fPeriod, (s.period ? '' : '≈ ') + fmtPeriod(P));
      h += row(UI.fSpeed, '≈ ' + nf1.format(Math.sqrt(MU / a)) + ' ' + UI.kms);
      h += row(UI.fLaps, '≈ ' + nf1.format(1440 / P));
      if (s.time) h += row(UI.fTime, s.time + (s.dir ? ' (' + (s.dir === 'd' ? UI.south : UI.north) + ')' : ''));
      calc = !s.period;
    } else if (s.reg === 'geo') {
      h += row(UI.fAlt, km(GEO_ALT));
      h += row(UI.fLon, fmt(s.lon >= 0 ? UI.lonE : UI.lonW, { n: nf1.format(Math.abs(s.lon)) }));
      h += row(UI.fPeriod, '≈ ' + fmtPeriod(SIDEREAL));
      h += row(UI.fSpeed, '≈ ' + nf1.format(Math.sqrt(MU / (RE + GEO_ALT))) + ' ' + UI.kms);
      calc = true;
    } else if (s.reg === 'heo') {
      h += row(s.centre ? UI.fRangeC : UI.fRange, nf0.format(s.peri) + '–' + nf0.format(s.apo) + ' ' + UI.km);
      h += row(UI.fPeriod, fmtPeriod(s.period));
    } else if (s.reg === 'l1' || s.reg === 'l2') {
      h += row(UI.fDist, UI.lpDist);
    }
    h += '</dl>';
    if (s.reg === 'geo') h += '<p class="oe-explain">' + esc(UI.geoStays) + '</p>';
    if (s.reg === 'l1' || s.reg === 'l2') h += '<p class="oe-explain">' + esc(UI.lpoint) + '</p>';
    if (s.reg === 'cruise') h += '<p class="oe-explain">' + esc(UI.cruise) + '</p>';
    h += '<p class="oe-go"><a class="oe-pill oe-go-a" href="' + esc(s.page) + '">' + esc(UI.read) + '</a></p>';
    if (s.src) h += '<p class="oe-src">' + esc(UI.src) + ' ' + s.src.map(function (x) { return '<a href="' + esc(x.u) + '" rel="noopener">' + esc(x.t) + '</a>'; }).join(' · ') + '</p>';
    if (calc) h += '<p class="oe-calc">' + esc(UI.calc) + (s.incCalc ? ' * ' + esc(UI.calcInc) : '') + '</p>';
    card.innerHTML = h;
  }

  // ---------- canvas ----------
  function resize() {
    var w = canvas.parentNode.clientWidth || 600;
    S = Math.max(280, Math.min(w, 820)); H = Math.round(S * (S < 520 ? (root.classList.contains('oe-guided') ? 0.58 : 0.95) : 0.8));
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.style.width = S + 'px'; canvas.style.height = H + 'px';
    canvas.width = Math.round(S * dpr); canvas.height = Math.round(H * dpr);
    globe = null; draw();
  }
  function hitAt(e) {
    var r = canvas.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top, best = null, bd = 18 * 18;
    hits.forEach(function (h) { var d = (h.x - x) * (h.x - x) + (h.y - y) * (h.y - y); if (d < bd) { bd = d; best = h; } });
    return best;
  }
  var raf = 0;
  function kick() { if (!raf) raf = requestAnimationFrame(frame); }
  function frame(ts) {
    raf = 0;
    if (!D) return;
    if (st.play && st.visible) {
      if (st.last) st.t += Math.min(ts - st.last, 60) / 1000 * (st.view === 'high' ? 240 : 10);
      st.last = ts;
    } else st.last = 0;
    draw();
    if (st.play && st.visible) kick();
  }
  function clockText() {
    if (st.view === 'near') return fmt(UI.clockMin, { n: nf0.format(10) });
    if (st.view === 'high') return fmt(UI.clockHour, { n: nf0.format(4) });
    return '';
  }

  // Earth: an orthographic globe from the Blue Marble map, tilted toward the viewer by the camera elevation.
  var ELEV = 24 * Math.PI / 180, SE = Math.sin(ELEV), CE = Math.cos(ELEV);
  function buildGlobe(R) {
    var n = Math.ceil(R * 2), img = ctx.createImageData(n, n), lat = new Float32Array(n * n), lon = new Float32Array(n * n), sh = new Float32Array(n * n), ok = new Uint8Array(n * n);
    var L = [-0.55, -0.62, 0.56], ll = Math.hypot(L[0], L[1], L[2]); L = [L[0] / ll, L[1] / ll, L[2] / ll];
    for (var j = 0; j < n; j++) for (var i = 0; i < n; i++) {
      var X = (i + 0.5 - n / 2) / R, Y = -(j + 0.5 - n / 2) / R, q = X * X + Y * Y, k = j * n + i;
      if (q > 1) continue;
      var Z = Math.sqrt(1 - q);
      var px = X, py = Y * SE - Z * CE, pz = Y * CE + Z * SE;
      lat[k] = Math.asin(pz); lon[k] = Math.atan2(py, px);
      var lit = X * L[0] + Y * L[1] + Z * L[2];
      sh[k] = (0.42 + 0.68 * Math.max(0, lit)) * (0.72 + 0.28 * Z);
      ok[k] = q > 0.985 ? 2 : 1;
    }
    return { n: n, R: R, img: img, lat: lat, lon: lon, sh: sh, ok: ok, cv: document.createElement('canvas') };
  }
  function drawGlobe(cx, cy, R, rot) {
    if (!tex || R < 6) {
      var g = ctx.createRadialGradient(cx - R * 0.35, cy - R * 0.35, R * 0.1, cx, cy, R);
      g.addColorStop(0, '#5fa8e8'); g.addColorStop(1, '#0b2a55');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(cx, cy, Math.max(R, 3), 0, 7); ctx.fill(); return;
    }
    var Rp = Math.round(R * dpr);
    if (!globe || globe.R !== Rp) globe = buildGlobe(Rp);
    var G = globe, d = G.img.data, t = tex, W = t.w, H = t.h;
    for (var k = 0, N = G.n * G.n; k < N; k++) {
      var o = k * 4;
      if (!G.ok[k]) { d[o + 3] = 0; continue; }
      var lo = G.lon[k] - rot; lo = lo - Math.floor((lo + Math.PI) / (2 * Math.PI)) * 2 * Math.PI;
      var u = ((lo + Math.PI) / (2 * Math.PI) * W) | 0, v = ((Math.PI / 2 - G.lat[k]) / Math.PI * H) | 0;
      if (u >= W) u = W - 1; if (v >= H) v = H - 1;
      var ti = (v * W + u) * 4, s = G.sh[k];
      d[o] = Math.min(255, t.d[ti] * s); d[o + 1] = Math.min(255, t.d[ti + 1] * s); d[o + 2] = Math.min(255, t.d[ti + 2] * s * 1.04);
      d[o + 3] = G.ok[k] === 2 ? 180 : 255;
    }
    G.cv.width = G.n; G.cv.height = G.n;
    G.cv.getContext('2d').putImageData(G.img, 0, 0);
    ctx.save();
    ctx.shadowColor = 'rgba(110,190,255,.55)'; ctx.shadowBlur = R * 0.35;
    ctx.drawImage(G.cv, cx - G.n / dpr / 2, cy - G.n / dpr / 2, G.n / dpr, G.n / dpr);
    ctx.restore();
    var a = ctx.createRadialGradient(cx, cy, R * 0.92, cx, cy, R * 1.12);
    a.addColorStop(0, 'rgba(120,200,255,0)'); a.addColorStop(0.45, 'rgba(120,200,255,.28)'); a.addColorStop(1, 'rgba(120,200,255,0)');
    ctx.fillStyle = a; ctx.beginPath(); ctx.arc(cx, cy, R * 1.12, 0, 7); ctx.fill();
  }

  function stars() {
    var g = ctx.createRadialGradient(S / 2, H * 0.45, S * 0.05, S / 2, H / 2, S * 0.75);
    g.addColorStop(0, '#102a4a'); g.addColorStop(0.6, '#07142a'); g.addColorStop(1, '#030914');
    ctx.fillStyle = g; ctx.fillRect(0, 0, S, H);
    var seed = 7;
    function rnd() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
    for (var i = 0; i < 160; i++) { var x = rnd() * S, y = rnd() * H, r = rnd() * 1.1 + 0.2; ctx.fillStyle = 'rgba(255,255,255,' + (0.25 + rnd() * 0.5) + ')'; ctx.fillRect(x, y, r, r); }
  }
  function label(txt, x, y, col, align, size, weight) {
    ctx.font = (weight || 600) + ' ' + (size || 12) + 'px system-ui, -apple-system, "Segoe UI", sans-serif';
    ctx.direction = rtl ? 'rtl' : 'ltr';
    ctx.textAlign = align || 'center'; ctx.textBaseline = 'middle';
    ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(3,9,20,.85)'; ctx.strokeText(txt, x, y);
    ctx.fillStyle = col || '#fff'; ctx.fillText(txt, x, y);
  }
  function satDot(x, y, col, on) {
    ctx.save();
    ctx.shadowColor = col; ctx.shadowBlur = on ? 16 : 8;
    ctx.fillStyle = col; ctx.beginPath(); ctx.arc(x, y, on ? 5.5 : 3.6, 0, 7); ctx.fill();
    ctx.restore();
    ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(x, y, on ? 2.2 : 1.4, 0, 7); ctx.fill();
    if (on) { ctx.strokeStyle = col; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(x, y, 10, 0, 7); ctx.stroke(); }
  }

  function draw() {
    if (!D) return;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    hits = [];
    stars();
    if (st.view === 'near') drawNear(); else if (st.view === 'high') drawHigh(); else drawSun();
    clock.textContent = st.play ? clockText() : '';
  }

  // Near Earth: LEO, MEO and GEO, with a real tilt for each orbit.
  function drawNear() {
    var cx = S / 2, cy = H / 2, Rmax = S * 0.46, Rp, rad;
    if (st.scale === 'true') { Rp = Rmax * RE / (RE + GEO_ALT); rad = function (alt) { return Rp * (RE + alt) / RE; }; }
    else { Rp = S * 0.12; var K = 900, top = Math.log(1 + 37500 / K); rad = function (alt) { return Rp + (Rmax - Rp) * Math.log(1 + alt / K) / top; }; }
    var rot = 2 * Math.PI * st.t / SIDEREAL;
    // reference rings on the equator plane: top of LEO (2,000 km), Galileo height and GEO
    [[2000, 'LEO', COL.leo, 1], [23222, 'MEO', COL.meo, -1], [GEO_ALT, 'GEO', COL.geo, 1]].forEach(function (b) {
      var r = rad(b[0]);
      ctx.setLineDash([2, 5]); ctx.strokeStyle = 'rgba(255,255,255,.16)'; ctx.lineWidth = 1;
      ctx.beginPath(); ctx.ellipse(cx, cy, r, r * SE, 0, 0, 7); ctx.stroke(); ctx.setLineDash([]);
      if (b[1] === 'GEO') label(b[1], cx, cy - r * SE - 10, b[2], 'center', 11, 700);
      else if (b[1] === 'MEO') label(b[1], cx, cy + r * SE + 10, b[2], 'center', 11, 700);
      else label(b[1], cx + r + 6, cy - 9, b[2], 'left', 11, 700);
    });
    var guided = root.classList.contains('oe-guided') && D.guidedLesson;
    var blind = root.classList.contains('oe-blind');
    var vis = sats.filter(function (s) { return viewOf(s) === 'near' && (!guided || s.id === guided.missionIds.orbitA || s.id === guided.missionIds.orbitB); });
    var paths = vis.map(function (s) { return orbit3d(s, rad, rot); });
    // back halves, then Earth, then front halves and satellites
    paths.forEach(function (p) { strokePath(p, false); });
    drawGlobe(cx, cy, Rp, rot);
    paths.forEach(function (p) { strokePath(p, true); });
    paths.slice().sort(function (a, b) { return a.sat.depth - b.sat.depth; }).forEach(function (p) {
      var s = p.s, on = st.sel === s.id || st.hover === s.id, dim = !inCat(s, st.cat);
      if (p.sat.hidden || blind) return;
      ctx.globalAlpha = dim ? 0.25 : 1;
      satDot(p.sat.x, p.sat.y, COL[family(s)], on);
      ctx.globalAlpha = 1;
      if (!dim && !guided) hits.push({ id: s.id, x: p.sat.x, y: p.sat.y });
      if (on) label(short(s.name), p.sat.x, p.sat.y - 18, '#fff', 'center', 13, 700);
    });
    if (st.sel && viewOf(byId[st.sel]) === 'near' && byId[st.sel].reg === 'geo') {
      // a short line from the GEO satellite down to the spot it stays above
      var s = byId[st.sel], a = s.lon * Math.PI / 180 + rot, r = rad(GEO_ALT);
      var P = proj(r * Math.cos(a), r * Math.sin(a), 0), Q = proj(Rp * Math.cos(a), Rp * Math.sin(a), 0);
      if (P.d > -0.2 * r) { ctx.strokeStyle = 'rgba(201,162,255,.8)'; ctx.setLineDash([3, 4]); ctx.beginPath(); ctx.moveTo(P.x, P.y); ctx.lineTo(Q.x, Q.y); ctx.stroke(); ctx.setLineDash([]); }
    }
    label(UI.earth, cx - Rp - 8, cy, 'rgba(255,255,255,.85)', 'right', 12, 600);
  }
  function proj(x, y, z) { return { x: S / 2 + x, y: H / 2 - (y * SE + z * CE), d: -y * CE + z * SE }; }
  function orbit3d(s, rad, rot) {
    var r = rad(s.reg === 'geo' ? GEO_ALT : s.alt), inc = (s.reg === 'geo' ? 0 : (s.inc != null ? s.inc : 0)) * Math.PI / 180;
    var Om = s.reg === 'geo' ? 0 : s.raan, ci = Math.cos(inc), si = Math.sin(inc), cO = Math.cos(Om), sO = Math.sin(Om);
    var Rp = rad(0), pts = [];
    function at(nu) {
      var x = r * Math.cos(nu), y = r * Math.sin(nu);
      var y1 = y * ci, z1 = y * si;
      var X = x * cO - y1 * sO, Y = x * sO + y1 * cO;
      var P = proj(X, Y, z1);
      P.hidden = P.d < 0 && Math.hypot(P.x - S / 2, P.y - H / 2) < Rp;
      return P;
    }
    for (var k = 0; k <= 160; k++) pts.push(at(k / 160 * Math.PI * 2));
    var nu = s.reg === 'geo' ? s.lon * Math.PI / 180 + rot : s.phase + 2 * Math.PI * st.t / periodMin(s);
    var sat = at(nu); sat.depth = sat.d;
    return { s: s, pts: pts, sat: sat };
  }
  function strokePath(p, front) {
    var s = p.s, on = st.sel === s.id || st.hover === s.id, dim = !inCat(s, st.cat), anySel = !!st.sel;
    var col = COL[family(s)];
    ctx.strokeStyle = col; ctx.lineWidth = on ? 2.4 : 0.9;
    ctx.globalAlpha = (dim ? 0.08 : on ? 1 : anySel ? 0.18 : 0.42) * (front ? 1 : 0.4);
    if (on) { ctx.shadowColor = col; ctx.shadowBlur = 10; }
    ctx.beginPath();
    var pen = false;
    for (var k = 0; k < p.pts.length; k++) {
      var P = p.pts[k], f = P.d >= 0;
      if (f !== front || P.hidden) { pen = false; continue; }
      if (!pen) { ctx.moveTo(P.x, P.y); pen = true; } else ctx.lineTo(P.x, P.y);
    }
    ctx.stroke(); ctx.shadowBlur = 0; ctx.globalAlpha = 1;
  }
  function short(n) { return n.replace(/\s*\([^)]*\)\s*$/, '').replace(/^(.{34}).+$/, '$1…'); }

  // High orbits: HEO and the Moon, true scale, seen from above.
  function kepler(M, e) { var E = M; for (var i = 0; i < 8; i++) E = E - (E - e * Math.sin(E) - M) / (1 - e * Math.cos(E)); return E; }
  function drawHigh() {
    var cx = S * 0.5, cy = H * 0.5, sc = Math.min(S, H) * 0.44 / (MOON_D * 1.04);
    ctx.setLineDash([2, 5]); ctx.strokeStyle = 'rgba(201,162,255,.45)';
    ctx.beginPath(); ctx.arc(cx, cy, (RE + GEO_ALT) * sc, 0, 7); ctx.stroke();
    ctx.strokeStyle = 'rgba(255,255,255,.35)'; ctx.beginPath(); ctx.arc(cx, cy, MOON_D * sc, 0, 7); ctx.stroke(); ctx.setLineDash([]);
    label('GEO', cx + (RE + GEO_ALT) * sc + 4, cy, COL.geo, 'left', 11, 700);
    label(UI.moonPath, cx, cy - MOON_D * sc - 10, 'rgba(255,255,255,.8)', 'center', 11, 600);
    var ma = 2 * Math.PI * st.t / MOON_T + 1.1, mx = cx + Math.cos(ma) * MOON_D * sc, my = cy - Math.sin(ma) * MOON_D * sc, mr = Math.max(5, S * 0.016);
    if (moonImg) ctx.drawImage(moonImg, mx - mr, my - mr, mr * 2, mr * 2); else { ctx.fillStyle = '#cfcfcf'; ctx.beginPath(); ctx.arc(mx, my, mr, 0, 7); ctx.fill(); }
    label(UI.moon, mx, my + mr + 10, '#ddd', 'center', 11, 600);
    var er = Math.max(6, RE * sc);
    drawGlobe(cx, cy, er, 2 * Math.PI * st.t / SIDEREAL);
    label(UI.earth, cx, cy + er + 12, 'rgba(255,255,255,.85)', 'center', 11, 600);
    sats.filter(function (s) { return s.reg === 'heo'; }).forEach(function (s, i) {
      var rp = s.peri + (s.centre ? 0 : RE), ra = s.apo + (s.centre ? 0 : RE), a = (rp + ra) / 2, e = (ra - rp) / (ra + rp), b = a * Math.sqrt(1 - e * e);
      var w = i === 0 ? 3.6 : 0.5, cw = Math.cos(w), sw = Math.sin(w), on = st.sel === s.id || st.hover === s.id, dim = !inCat(s, st.cat), col = COL.heo;
      function pos(E) { var x = a * (Math.cos(E) - e), y = b * Math.sin(E); return { x: cx + (x * cw - y * sw) * sc, y: cy - (x * sw + y * cw) * sc }; }
      ctx.strokeStyle = col; ctx.lineWidth = on ? 2.4 : 1.3; ctx.globalAlpha = dim ? 0.12 : on ? 1 : st.sel ? 0.3 : 0.7;
      ctx.beginPath(); for (var k = 0; k <= 180; k++) { var P = pos(k / 180 * 2 * Math.PI); if (k) ctx.lineTo(P.x, P.y); else ctx.moveTo(P.x, P.y); } ctx.stroke(); ctx.globalAlpha = 1;
      var Q = pos(kepler((s.phase + 2 * Math.PI * st.t / s.period) % (2 * Math.PI), e));
      ctx.globalAlpha = dim ? 0.3 : 1; satDot(Q.x, Q.y, col, on); ctx.globalAlpha = 1;
      if (!dim) hits.push({ id: s.id, x: Q.x, y: Q.y });
      label(short(s.name), Q.x, Q.y - 16, on ? '#fff' : 'rgba(255,255,255,.8)', 'center', on ? 13 : 11, 700);
    });
  }

  // Sun–Earth line: L1 and L2 (not to scale).
  function drawSun() {
    var cy = H * 0.55, sx = S * 0.06, ex = S * 0.64, l1 = S * 0.47, l2 = S * 0.81, R = ex - sx;
    var sr = S * 0.16;
    if (sunImg) ctx.drawImage(sunImg, sx - sr, cy - sr, sr * 2, sr * 2); else { ctx.fillStyle = '#ffb347'; ctx.beginPath(); ctx.arc(sx, cy, sr, 0, 7); ctx.fill(); }
    label(UI.sun, sx + sr * 0.35, cy + sr + 14, '#ffd27a', 'center', 12, 700);
    ctx.setLineDash([2, 6]); ctx.strokeStyle = 'rgba(255,255,255,.22)'; ctx.beginPath(); ctx.arc(sx, cy, R, -1.25, 1.25); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(sx, cy); ctx.lineTo(S, cy); ctx.stroke(); ctx.setLineDash([]);
    label('← L3', 6, cy - sr - 14, '#ffe08a', 'left', 11, 700);
    var er = S * 0.035;
    drawGlobe(ex, cy, er, 2 * Math.PI * st.t / SIDEREAL);
    label(UI.earth, ex, cy + er + 12, 'rgba(255,255,255,.9)', 'center', 12, 600);
    ctx.strokeStyle = 'rgba(255,255,255,.25)'; ctx.beginPath(); ctx.arc(ex, cy, S * 0.07, 0, 7); ctx.stroke();
    var ma = st.t / 600 + 2, mr = Math.max(3, S * 0.01);
    var mx = ex + Math.cos(ma) * S * 0.07, my = cy - Math.sin(ma) * S * 0.07 * 0.95;
    if (moonImg) ctx.drawImage(moonImg, mx - mr, my - mr, mr * 2, mr * 2);
    [['l1', l1], ['l2', l2]].forEach(function (p) {
      var x = p[1], rx = S * 0.04, ry = S * 0.075, list = sats.filter(function (s) { return s.reg === p[0]; });
      ctx.strokeStyle = 'rgba(255,224,138,.55)'; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.ellipse(x, cy, rx, ry, 0, 0, 7); ctx.stroke();
      ctx.fillStyle = '#ffe08a'; ctx.beginPath(); ctx.arc(x, cy, 2.5, 0, 7); ctx.fill();
      label(p[0].toUpperCase(), x, cy - ry - 14, '#ffe08a', 'center', 13, 800);
      list.forEach(function (s, i) {
        var a = st.t / 70 + i * 2 * Math.PI / list.length, X = x + rx * Math.cos(a), Y = cy + ry * Math.sin(a);
        var on = st.sel === s.id || st.hover === s.id, dim = !inCat(s, st.cat);
        ctx.globalAlpha = dim ? 0.3 : 1; satDot(X, Y, COL.l1, on); ctx.globalAlpha = 1;
        if (!dim) hits.push({ id: s.id, x: X, y: Y });
        if (on) label(short(s.name), X, Y - 16, '#fff', 'center', 13, 700);
      });
    });
  }
})();
