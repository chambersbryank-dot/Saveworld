/* Earth-centered orbit diagram. Rings follow NASA's LEO / MEO / GEO / HEO order.
   Markers show the orbit type, not a live position. No account and no tracker. */
(function () {
  var root = document.querySelector('.sat-view');
  var stage = document.getElementById('sat-stage');
  var card = document.getElementById('sat-card');
  var list = document.getElementById('sat-list-ul');
  if (!root || !stage || !card) return;
  var rtl = (document.documentElement.getAttribute('dir') || '') === 'rtl';
  var SAT = '<svg viewBox="0 0 16 16" aria-hidden="true"><rect x="6.2" y="6.2" width="3.6" height="3.6" rx=".4" fill="#fff"/><rect x="1" y="7" width="4.2" height="2" rx=".3" fill="#fff"/><rect x="10.8" y="7" width="4.2" height="2" rx=".3" fill="#fff"/></svg>';
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function openOrbit(id) {
    var d = document.getElementById('orbit-' + id);
    if (!d) { location.hash = 'orbit-' + id; return; }
    d.open = true;
    if (d.scrollIntoView) d.scrollIntoView({ block: 'start' });
  }
  function lagCopy(lang) {
    var pages = { soho: 'SOHO.html', dscovr: 'DSCOVR_EPIC.html', aditya: 'Aditya_L1.html', imap: 'IMAP.html', webb: 'Webb_2024_YR4.html', roman: 'Nancy_Grace_Roman.html' };
    var pack = {
      en: {
        l1: { name: 'L1', who: 'SOHO, DSCOVR, Aditya-L1, IMAP, ACE', about: 'L1 sits between the Sun and Earth, about 1.5 million km sunward, so a craft there watches the Sun all the time.', bluf: 'These missions watch the Sun and the solar wind from L1.', missions: [['SOHO','soho'],['DSCOVR','dscovr'],['Aditya-L1','aditya'],['IMAP','imap'],['ACE','']] },
        l2: { name: 'L2', who: 'Webb, Euclid, Roman', about: 'L2 is on the night side, about 1.5 million km past Earth, a cold steady place for telescopes. Webb is here, not at L1.', bluf: 'Webb and Euclid work at L2. Roman is still being commissioned. Gaia finished its survey and left L2.', missions: [['Webb','webb'],['Euclid',''],['Roman','roman']] },
        l3: { name: 'L3', who: 'No active mission', about: 'L3 sits on the far side of the Sun, about as far from the Sun as Earth is, and Earth cannot see it.', bluf: 'No spacecraft stays at L3.', missions: [] },
        l4: { name: 'L4', who: 'No active mission', about: 'L4 leads Earth by 60 degrees. It is a stable point of the Sun–Earth pair.', bluf: 'No Earth mission works at L4.', missions: [] },
        l5: { name: 'L5', who: 'No active mission', about: 'L5 follows Earth by 60 degrees. It is a stable point of the Sun–Earth pair.', bluf: 'No Earth mission works at L5.', missions: [] }
      },
      fr: {
        l1: { name: 'L1', who: 'SOHO, DSCOVR, Aditya-L1, IMAP, ACE', about: 'L1 est entre le Soleil et la Terre, à environ 1,5 million de km vers le Soleil, donc un engin y voit le Soleil en continu.', bluf: 'Ces missions observent le Soleil et le vent solaire depuis L1.', missions: [['SOHO','soho'],['DSCOVR','dscovr'],['Aditya-L1','aditya'],['IMAP','imap'],['ACE','']] },
        l2: { name: 'L2', who: 'Webb, Euclid, Roman', about: 'L2 est du côté nuit, à environ 1,5 million de km au-delà de la Terre, un endroit froid et stable pour les télescopes. Webb est ici, pas en L1.', bluf: 'Webb et Euclid travaillent en L2. Roman est encore en mise en service. Gaia a fini son relevé et a quitté L2.', missions: [['Webb','webb'],['Euclid',''],['Roman','roman']] },
        l3: { name: 'L3', who: 'Aucune mission active', about: 'L3 est de l’autre côté du Soleil, à peu près aussi loin du Soleil que la Terre, et la Terre ne le voit pas.', bluf: 'Aucun engin ne reste en L3.', missions: [] },
        l4: { name: 'L4', who: 'Aucune mission active', about: 'L4 précède la Terre de 60 degrés. C’est un point stable du couple Soleil–Terre.', bluf: 'Aucune mission terrestre ne travaille en L4.', missions: [] },
        l5: { name: 'L5', who: 'Aucune mission active', about: 'L5 suit la Terre de 60 degrés. C’est un point stable du couple Soleil–Terre.', bluf: 'Aucune mission terrestre ne travaille en L5.', missions: [] }
      },
      es: {
        l1: { name: 'L1', who: 'SOHO, DSCOVR, Aditya-L1, IMAP, ACE', about: 'L1 está entre el Sol y la Tierra, a unos 1,5 millones de km hacia el Sol, así que una nave allí ve el Sol todo el tiempo.', bluf: 'Estas misiones vigilan el Sol y el viento solar desde L1.', missions: [['SOHO','soho'],['DSCOVR','dscovr'],['Aditya-L1','aditya'],['IMAP','imap'],['ACE','']] },
        l2: { name: 'L2', who: 'Webb, Euclid, Roman', about: 'L2 está en el lado nocturno, a unos 1,5 millones de km más allá de la Tierra, un lugar frío y estable para telescopios. Webb está aquí, no en L1.', bluf: 'Webb y Euclid trabajan en L2. Roman sigue en puesta en marcha. Gaia terminó su censo y dejó L2.', missions: [['Webb','webb'],['Euclid',''],['Roman','roman']] },
        l3: { name: 'L3', who: 'Ninguna misión activa', about: 'L3 está al otro lado del Sol, más o menos tan lejos del Sol como la Tierra, y la Tierra no lo ve.', bluf: 'Ninguna nave permanece en L3.', missions: [] },
        l4: { name: 'L4', who: 'Ninguna misión activa', about: 'L4 va 60 grados por delante de la Tierra. Es un punto estable del par Sol–Tierra.', bluf: 'Ninguna misión de la Tierra trabaja en L4.', missions: [] },
        l5: { name: 'L5', who: 'Ninguna misión activa', about: 'L5 va 60 grados por detrás de la Tierra. Es un punto estable del par Sol–Tierra.', bluf: 'Ninguna misión de la Tierra trabaja en L5.', missions: [] }
      },
      ar: {
        l1: { name: 'L1', who: 'SOHO، DSCOVR، Aditya-L1، IMAP، ACE', about: 'يقع L1 بين الشمس والأرض، على بعد نحو 1.5 مليون كم باتجاه الشمس، فترى المركبة الشمس طوال الوقت.', bluf: 'تراقب هذه المهام الشمس والرياح الشمسية من L1.', missions: [['SOHO','soho'],['DSCOVR','dscovr'],['Aditya-L1','aditya'],['IMAP','imap'],['ACE','']] },
        l2: { name: 'L2', who: 'Webb، Euclid، Roman', about: 'يقع L2 في جهة الليل، على بعد نحو 1.5 مليون كم أبعد من الأرض، وهو مكان بارد وثابت للتلسكوبات. ويب هنا وليس في L1.', bluf: 'يعمل ويب وإقليدس عند L2. رومان ما يزال في التشغيل التجريبي. أنهى غايا مسحه وغادر L2.', missions: [['Webb','webb'],['Euclid',''],['Roman','roman']] },
        l3: { name: 'L3', who: 'لا مهمة نشطة', about: 'يقع L3 في الجهة البعيدة من الشمس، على بعد يقارب بعد الأرض عن الشمس، والأرض لا تراه.', bluf: 'لا تبقى مركبة عند L3.', missions: [] },
        l4: { name: 'L4', who: 'لا مهمة نشطة', about: 'يتقدم L4 الأرض بستين درجة. وهو نقطة مستقرة لزوج الشمس والأرض.', bluf: 'لا تعمل مهمة أرضية عند L4.', missions: [] },
        l5: { name: 'L5', who: 'لا مهمة نشطة', about: 'يتبع L5 الأرض بستين درجة. وهو نقطة مستقرة لزوج الشمس والأرض.', bluf: 'لا تعمل مهمة أرضية عند L5.', missions: [] }
      },
      it: {
        l1: { name: 'L1', who: 'SOHO, DSCOVR, Aditya-L1, IMAP, ACE', about: 'L1 sta tra il Sole e la Terra, a circa 1,5 milioni di km verso il Sole, così una sonda lì vede il Sole di continuo.', bluf: 'Queste missioni osservano il Sole e il vento solare da L1.', missions: [['SOHO','soho'],['DSCOVR','dscovr'],['Aditya-L1','aditya'],['IMAP','imap'],['ACE','']] },
        l2: { name: 'L2', who: 'Webb, Euclid, Roman', about: 'L2 è dal lato notte, a circa 1,5 milioni di km oltre la Terra, un posto freddo e stabile per i telescopi. Webb è qui, non in L1.', bluf: 'Webb ed Euclid lavorano in L2. Roman è ancora in commissioning. Gaia ha finito il rilievo e ha lasciato L2.', missions: [['Webb','webb'],['Euclid',''],['Roman','roman']] },
        l3: { name: 'L3', who: 'Nessuna missione attiva', about: 'L3 sta dall’altra parte del Sole, circa alla stessa distanza dal Sole della Terra, e la Terra non lo vede.', bluf: 'Nessuna sonda resta in L3.', missions: [] },
        l4: { name: 'L4', who: 'Nessuna missione attiva', about: 'L4 precede la Terra di 60 gradi. È un punto stabile della coppia Sole–Terra.', bluf: 'Nessuna missione terrestre lavora in L4.', missions: [] },
        l5: { name: 'L5', who: 'Nessuna missione attiva', about: 'L5 segue la Terra di 60 gradi. È un punto stabile della coppia Sole–Terra.', bluf: 'Nessuna missione terrestre lavora in L5.', missions: [] }
      },
      he: {
        l1: { name: 'L1', who: 'SOHO, DSCOVR, Aditya-L1, IMAP, ACE', about: 'L1 נמצא בין השמש לכדור הארץ, כ-1.5 מיליון ק״מ לכיוון השמש, ולכן חללית שם רואה את השמש כל הזמן.', bluf: 'המשימות האלה צופות בשמש וברוח השמש מ-L1.', missions: [['SOHO','soho'],['DSCOVR','dscovr'],['Aditya-L1','aditya'],['IMAP','imap'],['ACE','']] },
        l2: { name: 'L2', who: 'Webb, Euclid, Roman', about: 'L2 בצד הלילה, כ-1.5 מיליון ק״מ מעבר לכדור הארץ, מקום קר ויציב לטלסקופים. ווב כאן, לא ב-L1.', bluf: 'ווב ואוקלידס עובדים ב-L2. רומן עדיין בהרצה. גאיה סיימה את הסקר ועזבה את L2.', missions: [['Webb','webb'],['Euclid',''],['Roman','roman']] },
        l3: { name: 'L3', who: 'אין משימה פעילה', about: 'L3 בצד הרחוק של השמש, בערך באותו מרחק מהשמש כמו כדור הארץ, וכדור הארץ לא רואה אותו.', bluf: 'אף חללית לא נשארת ב-L3.', missions: [] },
        l4: { name: 'L4', who: 'אין משימה פעילה', about: 'L4 מקדים את כדור הארץ ב-60 מעלות. זו נקודה יציבה של זוג השמש–ארץ.', bluf: 'אין משימת ארץ שעובדת ב-L4.', missions: [] },
        l5: { name: 'L5', who: 'אין משימה פעילה', about: 'L5 עוקב אחרי כדור הארץ ב-60 מעלות. זו נקודה יציבה של זוג השמש–ארץ.', bluf: 'אין משימת ארץ שעובדת ב-L5.', missions: [] }
      }
    };
    var copy = pack[lang] || pack.en;
    Object.keys(copy).forEach(function (id) {
      copy[id].pages = pages;
    });
    return copy;
  }
  var started = false;
  function wantNow() {
    var h = (location.hash || '').replace(/^#/, '');
    return h === 'satmap' || h === 'beyond' || h === 'lagrange' || h.indexOf('sat-') === 0;
  }
  function start() {
    if (started) return;
    started = true;
    fetch(root.getAttribute('data-src'), { credentials: 'omit' }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(boot).catch(function () {
      stage.innerHTML = '<p class="wm-err">The orbit view could not load. The mission list below still works when data is available.</p>';
    });
  }
  root.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('button[data-cat]');
    if (!b || !root.contains(b)) return;
    root.setAttribute('data-pending-cat', b.getAttribute('data-cat') || '');
    start();
  });
  if (wantNow()) start();
  else if (window.IntersectionObserver) {
    var io = new IntersectionObserver(function (ents) {
      if (ents.some(function (en) { return en.isIntersecting; })) { io.disconnect(); start(); }
    }, { rootMargin: '240px 0px' });
    io.observe(root);
  } else start();
  window.addEventListener('hashchange', function () { if (wantNow()) start(); });
  function boot(D) {
    var ui = D.ui || {}, sats = D.sats || [], byId = {}, mode = '', cat = 'weather', lastBtn = null;
    var geom = null, zoomT = 0, selectedLg = '', orbitFilter = '';
    sats.forEach(function (s) { byId[s.id] = s; });
    var pre = (root.getAttribute('data-src') || '').indexOf('../') === 0 ? '../' : '';
    var cut = pre + 'assets/earth/cut/';
    var earth = cut + 'earth.webp';
    var earthLg = earth;
    var openId = '';
    var popPin = false;
    var pop = document.createElement('div');
    pop.className = 'sat-pop';
    pop.hidden = true;
    pop.setAttribute('role', 'dialog');
    pop.setAttribute('aria-modal', 'false');
    stage.appendChild(pop);
    pop.addEventListener('mouseleave', function (e) {
      if (popPin) return;
      if (e.relatedTarget && e.relatedTarget.closest && e.relatedTarget.closest('.lag-pt')) return;
      closeLag(false);
    });
    var LAG = lagCopy((document.documentElement.getAttribute('lang') || 'en').slice(0, 2));
    var canvas = document.createElement('div');
    canvas.className = 'sat-canvas';
    stage.appendChild(canvas);
    function closeLag(unpin) {
      pop.hidden = true;
      pop.innerHTML = '';
      if (unpin) popPin = false;
    }
    function placePop(btn) {
      var sr = stage.getBoundingClientRect();
      var br = btn.getBoundingClientRect();
      var gap = 16;
      var pw = pop.offsetWidth || 220;
      var ph = pop.offsetHeight || 120;
      var left = (br.right - sr.left) + gap;
      if (rtl) left = (br.left - sr.left) - gap - pw;
      if (left + pw > sr.width - 8) left = (br.left - sr.left) - gap - pw;
      if (left < 8) left = (br.right - sr.left) + gap;
      if (left < 8) left = 8;
      var top = (br.top - sr.top) + (br.height / 2) - (ph / 2);
      if (top < 8) top = 8;
      if (top + ph > sr.height - 8) top = Math.max(8, sr.height - 8 - ph);
      pop.style.left = left + 'px';
      pop.style.top = top + 'px';
    }
    function openLag(id, btn, pin) {
      var info = LAG[id];
      if (!info) return;
      if (pin) popPin = true;
      selectedLg = id;
      [].forEach.call(canvas.querySelectorAll('.lag-pt'), function (el) {
        var on = el.getAttribute('data-lg') === id;
        el.classList.toggle('is-on', on);
        el.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
      var links = (info.missions || []).map(function (pair) {
        var name = pair[0], key = pair[1], href = key && info.pages[key];
        if (!href) return esc(name);
        return '<a href="' + esc(pre + href) + '">' + esc(name) + '</a>';
      }).join(' · ');
      pop.innerHTML = '<button type="button" class="sat-pop-x" aria-label="' + esc(ui.close || 'Close') + '">×</button>' +
        '<p class="sat-pop-h"><b>' + esc(info.name) + '</b> · ' + (links || esc(info.who || '')) + '</p>' +
        '<p>' + esc(info.about) + '</p>' +
        '<p class="sat-pop-bluf">' + esc(info.bluf) + '</p>';
      pop.hidden = false;
      pop.querySelector('.sat-pop-x').addEventListener('click', function () { closeLag(true); if (btn && btn.focus) btn.focus(); });
      placePop(btn);
      if (pin) pop.querySelector('.sat-pop-x').focus();
    }
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !pop.hidden) { closeLag(true); }
    });

    function craft(s) { return s.regime === 'l1' || s.regime === 'l2' || s.regime === 'l5' || s.regime === 'cruise'; }
    function kindWord(s) { return craft(s) ? (ui.kindCraft || 'Spacecraft') : (ui.kindSat || 'Satellite'); }
    function shortName(s) {
      var n = String(s.name || '').replace(/\s*\([^)]*\)/g, ' ').replace(/\s+/g, ' ').trim();
      n = n.replace(/\s+(Space Telescope|Satellite|Spacecraft)$/i, '').trim();
      return n || s.name || '';
    }
    function show(s) {
      if (cat === 'all') return true;
      if (cat === 'lagrange' || cat === 'beyond') return s.regime === 'l1' || s.regime === 'l2' || s.regime === 'l5' || s.regime === 'cruise';
      return s.fn === cat;
    }
    function stageAspect() {
      var r = stage.getBoundingClientRect();
      return Math.max(0.45, (r.width || 800) / Math.max(r.height || 520, 1));
    }
    function contentBox() {
      var minX = 1e9, minY = 1e9, maxX = -1e9, maxY = -1e9, n = 0;
      function add(x, y) { minX = Math.min(minX, x); maxX = Math.max(maxX, x); minY = Math.min(minY, y); maxY = Math.max(maxY, y); n++; }
      [].forEach.call(canvas.querySelectorAll('.orb-btn,.lag-pt'), function (el) { add(+el.getAttribute('data-x'), +el.getAttribute('data-y')); });
      if (mode === 'near') {
        add(328, 196); add(472, 340);
        add(400 - 178, 268 - 74); add(400 + 178, 268 + 74);
        if (cat === 'all' || orbitFilter === 'geo' || selectedBand === 'geo') {
          add(400 - 246, 268 - 102); add(400 + 246, 268 + 102);
        }
        if (cat === 'all' || orbitFilter === 'heo' || selectedBand === 'heo') {
          add(440 - 196, 268 - 118); add(440 + 196, 268 + 118);
        }
      }
      if (!n) { minX = 0; minY = 0; maxX = geom.W; maxY = geom.H; }
      return { minX: minX, minY: minY, maxX: maxX, maxY: maxY };
    }
    function mapRect(W, H) {
      return { x: gut.l, y: gut.t, w: Math.max(48, W - gut.l - gut.r), h: Math.max(48, H - gut.t - gut.b) };
    }
    function viewFrom(cx, cy, bw, bh, map, W, H) {
      var scale = Math.max(bw / map.w, bh / map.h);
      var viewW = scale * W, viewH = scale * H;
      var mx = map.x + map.w / 2, my = map.y + map.h / 2;
      return { x: cx - mx * scale, y: cy - my * scale, w: viewW, h: viewH };
    }
    function fitView(W, H) {
      if (mode === 'near' && geom) {
        var reach = 190, outer = cat === 'all' || orbitFilter === 'geo' || orbitFilter === 'heo' || selectedBand === 'geo' || selectedBand === 'heo';
        if (!outer) {
          var nodes = canvas.querySelectorAll('.orb-btn');
          for (var i = 0; i < nodes.length; i++) {
            var reg = nodes[i].getAttribute('data-reg');
            if (reg === 'geo' || reg === 'heo') { outer = true; break; }
          }
        }
        if (outer) reach = 268;
        var side = W < 560 ? 8 : Math.min(Math.max(gut.l, gut.r, 8), W * 0.24);
        var lane = W < 560 ? Math.max(48, W - 16) : Math.max(W * 0.52, W - side * 2);
        lane = Math.min(lane, W - 12);
        var map = { x: (W - lane) / 2, y: Math.max(10, gut.t), w: lane, h: Math.max(48, H - Math.max(10, gut.t) - Math.max(10, gut.b)) };
        var bw = reach * 2;
        return viewFrom(geom.cx, geom.cy, bw, bw * (map.h / map.w), map, W, H);
      }
      var b = contentBox(), map2 = mapRect(W, H);
      var bw2 = Math.max(40, (b.maxX - b.minX) * 1.08), bh2 = Math.max(40, (b.maxY - b.minY) * 1.08);
      return viewFrom((b.minX + b.maxX) / 2, (b.minY + b.maxY) / 2, bw2, bh2, map2, W, H);
    }
    function closeView(W, H) {
      var map = mapRect(W, H), span = geom.r * 2 / 0.725, aspect = map.w / map.h, vw, vh;
      if (aspect >= 1) { vh = span; vw = vh * aspect; }
      else { vw = span; vh = vw / aspect; }
      return viewFrom(geom.cx, geom.cy, vw, vh, map, W, H);
    }
    function currentView() {
      var box = canvas.getBoundingClientRect();
      var W = box.width || 800, H = box.height || 520;
      var a = fitView(W, H), b = closeView(W, H), t = Math.max(0, Math.min(1, zoomT));
      return { x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t, w: a.w + (b.w - a.w) * t, h: a.h + (b.h - a.h) * t };
    }
    var gut = { l: 8, r: 8, t: 8, b: 8 };
    function applyView() {
      if (!geom) return;
      placeLabels();
    }
    function regimeOf(s) { return !s ? '' : (s.regime === 'sso' ? 'leo' : s.regime); }
    function placeLabels() {
      var box = canvas.getBoundingClientRect();
      var W = box.width, H = box.height;
      if (W < 80 || H < 80) return;
      var labs = [].slice.call(canvas.querySelectorAll('.orb-lab'));
      var maxW = Math.max(72, Math.min(W * 0.34, 168));
      labs.forEach(function (el) {
        el.hidden = false;
        el.style.maxWidth = maxW + 'px';
        el.style.position = 'absolute';
        el.style.margin = '0';
        el.style.transform = 'none';
        el.style.left = '0px';
        el.style.top = '0px';
      });
      var view0 = (function () {
        var b = contentBox();
        var bw = Math.max(40, b.maxX - b.minX), bh = Math.max(40, b.maxY - b.minY);
        return { cx: (b.minX + b.maxX) / 2, cy: (b.minY + b.maxY) / 2, bw: bw, bh: bh };
      })();
      function anchor(el) {
        var x = +el.getAttribute('data-x'), y = +el.getAttribute('data-y');
        var mid = geom ? geom.cx : view0.cx;
        return { el: el, x: x, y: y, side: x < mid ? 'l' : 'r', ny: y };
      }
      var items = labs.map(anchor);
      function pack(list, avail) {
        var gap = 3, guard = 0;
        while (guard < 4) {
          var h = 0;
          list.forEach(function (it) { h += it.el.offsetHeight; });
          h += Math.max(0, list.length - 1) * gap;
          if (h <= avail || guard === 3) return { h: h, gap: gap };
          gap = 1;
          canvas.style.setProperty('--lab-size', (0.74 - guard * 0.04) + 'rem');
          guard++;
        }
        return { h: avail, gap: 1 };
      }
      var left = items.filter(function (it) { return it.side === 'l'; }).sort(function (a, b) { return a.ny - b.ny; });
      var right = items.filter(function (it) { return it.side === 'r'; }).sort(function (a, b) { return a.ny - b.ny; });
      var avail = H - 8;
      pack(left, avail); pack(right, avail);
      var lw = 0, rw = 0;
      left.forEach(function (it) { lw = Math.max(lw, it.el.offsetWidth); });
      right.forEach(function (it) { rw = Math.max(rw, it.el.offsetWidth); });
      lw = Math.min(maxW, Math.max(lw, left.length ? 48 : 0));
      rw = Math.min(maxW, Math.max(rw, right.length ? 48 : 0));
      function colsFor(list) {
        var h = 0;
        list.forEach(function (it) { h += it.el.offsetHeight; });
        h += Math.max(0, list.length - 1) * 2;
        return h > H - 4 ? 2 : 1;
      }
      var nL = left.length ? colsFor(left) : 0, nR = right.length ? colsFor(right) : 0;
      gut.l = nL ? nL * lw + Math.max(0, nL - 1) * 4 + 18 : 8;
      gut.r = nR ? nR * rw + Math.max(0, nR - 1) * 4 + 18 : 8;
      gut.t = 18; gut.b = 18;
      if (W < 560 && labs.length) {
        var phoneCol = Math.max(100, Math.floor((W - 16) / 2));
        labs.forEach(function (el) { el.style.maxWidth = phoneCol + 'px'; });
        var rowH = 44;
        labs.forEach(function (el) { rowH = Math.max(rowH, el.offsetHeight); });
        var nrows = Math.ceil(labs.length / 2);
        gut.l = 8; gut.r = 8; gut.t = 8;
        gut.b = nrows * rowH + Math.max(0, nrows - 1) * 4 + 10;
      }
      var capG = W * (W < 560 ? 0.3 : 0.28);
      if (gut.l > capG) gut.l = capG;
      if (gut.r > capG) gut.r = capG;
      if (gut.l + gut.r > W * 0.78) {
        var share = W * 0.78, scale = share / (gut.l + gut.r);
        gut.l *= scale; gut.r *= scale;
        lw = nL ? Math.max(36, (gut.l - 18 - Math.max(0, nL - 1) * 4) / nL) : lw;
        rw = nR ? Math.max(36, (gut.r - 18 - Math.max(0, nR - 1) * 4) / nR) : rw;
        labs.forEach(function (el) { el.style.maxWidth = Math.min(lw, rw) + 'px'; });
      }
      var view = currentView();
      var svg = canvas.querySelector('svg.orb-svg');
      if (svg) {
        svg.setAttribute('viewBox', view.x + ' ' + view.y + ' ' + view.w + ' ' + view.h);
        svg.setAttribute('preserveAspectRatio', 'none');
      }
      [].forEach.call(canvas.querySelectorAll('.orb-btn,.lag-pt,.sso-mark'), function (el) {
        var x = +el.getAttribute('data-x'), y = +el.getAttribute('data-y');
        var px = (x - view.x) / view.w * W, py = (y - view.y) / view.h * H;
        el.style.left = px + 'px';
        el.style.top = py + 'px';
        var bottomLimit = W < 560 ? H - gut.b + 6 : H + 8;
        var inside = px >= (W < 560 ? -8 : gut.l - 20) && px <= (W < 560 ? W + 8 : W - gut.r + 20) && py >= -8 && py <= bottomLimit;
        if (!el.classList.contains('sso-mark')) el.classList.toggle('is-off', !inside);
      });
      function placeCol(list, side, slot, slots, colW) {
        var gap = 2, heights = list.map(function (it) { return it.el.offsetHeight; });
        var total = heights.reduce(function (s, h) { return s + h; }, 0) + Math.max(0, list.length - 1) * gap;
        var y = Math.max(3, (H - total) / 2);
        if (y + total > H - 2) y = 3;
        list.forEach(function (it, i) {
          var w = it.el.offsetWidth;
          var x = side === 'l' ? 3 + slot * (colW + 4) : W - 3 - (slot + 1) * colW - slot * 4 + (colW - w);
          it.el.style.left = x + 'px';
          it.el.style.top = y + 'px';
          it.el.hidden = false;
          it.box = { x: x, y: y, w: w, h: heights[i] };
          y += heights[i] + gap;
        });
      }
      function stack(list, side, colW) {
        if (!list.length) return;
        var gap = 2, heights = list.map(function (it) { return it.el.offsetHeight; });
        var total = heights.reduce(function (s, h) { return s + h; }, 0) + Math.max(0, list.length - 1) * gap;
        if (total <= H - 4) { placeCol(list, side, 0, 1, colW); return; }
        var mid = Math.ceil(list.length / 2);
        placeCol(list.slice(0, mid), side, 0, 2, colW);
        placeCol(list.slice(mid), side, 1, 2, colW);
      }
      if (W < 560 && labs.length) {
        var pCol = Math.max(100, Math.floor((W - 16) / 2));
        var pH = 44, pGap = 4;
        labs.forEach(function (el) { pH = Math.max(pH, el.offsetHeight); });
        var pRows = Math.ceil(items.length / 2);
        var pBlock = pRows * pH + Math.max(0, pRows - 1) * pGap + 10;
        items.forEach(function (it, i) {
          var col = i % 2, row = Math.floor(i / 2);
          var w = Math.min(it.el.offsetWidth, pCol);
          var x = 4 + col * (pCol + 4);
          var y = H - pBlock + 4 + row * (pH + pGap);
          it.el.style.left = x + 'px';
          it.el.style.top = y + 'px';
          it.el.hidden = false;
          it.side = col === 0 ? 'l' : 'r';
          it.box = { x: x, y: y, w: w, h: it.el.offsetHeight };
        });
      } else {
        stack(left, 'l', lw); stack(right, 'r', rw);
      }
      if (mode === 'near' && geom) {
        var ecx = (geom.cx - view.x) / view.w * W, ecy = (geom.cy - view.y) / view.h * H;
        var earthR = 78 * (W / view.w);
        items.forEach(function (it) {
          var b = it.box;
          if (!b) return;
          var cx0 = Math.max(b.x, Math.min(ecx, b.x + b.w));
          var cy0 = Math.max(b.y, Math.min(ecy, b.y + b.h));
          var dx = cx0 - ecx, dy = cy0 - ecy;
          if (dx * dx + dy * dy >= (earthR + 8) * (earthR + 8)) return;
          var nx = it.side === 'l' ? Math.max(2, ecx - earthR - 10 - b.w) : Math.min(W - b.w - 2, ecx + earthR + 10);
          it.el.style.left = nx + 'px';
          b.x = nx;
        });
      }
      var lead = canvas.querySelector('.sat-leaders');
      if (!lead) {
        lead = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
        lead.setAttribute('class', 'sat-leaders');
        lead.setAttribute('aria-hidden', 'true');
        canvas.appendChild(lead);
      }
      lead.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
      lead.innerHTML = '';
      items.forEach(function (it) {
        var px = (it.x - view.x) / view.w * W, py = (it.y - view.y) / view.h * H;
        var b = it.box;
        if (!b) return;
        var tx = it.side === 'l' ? b.x + b.w : b.x;
        var ty = b.y + b.h / 2;
        var reg = it.el.getAttribute('data-reg') || '';
        var ln = document.createElementNS('http://www.w3.org/2000/svg', 'line');
        ln.setAttribute('x1', px); ln.setAttribute('y1', py); ln.setAttribute('x2', tx); ln.setAttribute('y2', ty);
        ln.setAttribute('class', 'sat-leader');
        ln.setAttribute('data-reg', reg);
        lead.appendChild(ln);
      });
      applyDim();
    }
    function bandCopy(id) {
      var bands = D.bands || {};
      return bands[id] || null;
    }
        var selectedBand = '';
    var bandBox = document.createElement('div');
    bandBox.id = 'sat-band';
    bandBox.className = 'sat-band';
    bandBox.hidden = true;
    bandBox.setAttribute('role', 'dialog');
    stage.appendChild(bandBox);
    function edge(svg, cx, cy, rx, ry, label, lx, ly) {
      var el = document.createElementNS('http://www.w3.org/2000/svg', 'ellipse');
      el.setAttribute('class', 'band-edge');
      el.setAttribute('cx', cx); el.setAttribute('cy', cy); el.setAttribute('rx', rx); el.setAttribute('ry', ry);
      svg.appendChild(el);
      if (!label) return;
      var t = document.createElementNS('http://www.w3.org/2000/svg', 'text');
      t.setAttribute('class', 'band-edge-label');
      t.setAttribute('x', lx); t.setAttribute('y', ly);
      t.textContent = label;
      svg.appendChild(t);
    }
    function paintBand(id) {
      var svg = canvas.querySelector('svg');
      if (!svg) return;
      [].forEach.call(svg.querySelectorAll('.band-edge,.band-edge-label'), function (n) { n.remove(); });
      var mark = {
        leo: [[400,268,96,40,'180 km',400,228],[400,268,136,62,'2,000 km',400,206]],
        sso: [[400,268,108,46,'600 km',330,250],[400,268,124,54,'800 km',330,214]],
        meo: [[400,268,150,64,'2,000 km',560,230],[400,268,220,92,'35,786 km',620,176]],
        geo: [[400,268,246,102,'35,786 km',620,150],[400,268,246,102,'35,786 km',180,380]],
        heo: [[440,268,196,118,'',0,0]]
      }[id];
      if (!mark) return;
      mark.forEach(function (e) { edge(svg, e[0], e[1], e[2], e[3], e[4], e[5], e[6]); });
    }
    function selectBand(id) {
      if (selectedBand === id) { selectedBand = ''; bandBox.hidden = true; paintBand(''); }
      else {
        selectedBand = id;
        if (!bandCopy(id)) { bandBox.hidden = true; return; }
        bandBox.hidden = true;
        paintBand(id);
      }
      [].forEach.call(canvas.querySelectorAll('.band-btn'), function (b) {
        b.setAttribute('aria-pressed', b.getAttribute('data-band') === selectedBand ? 'true' : 'false');
      });
      showOrbitNote();
    }
    function addBand(x, y, id, label) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'band-btn';
      b.textContent = label;
      b.setAttribute('data-band', id);
      b.setAttribute('data-x', x);
      b.setAttribute('data-y', y);
      b.setAttribute('aria-pressed', selectedBand === id ? 'true' : 'false');
      b.addEventListener('click', function () { selectBand(id); });
      canvas.appendChild(b);
    }
    function addLabel(x, y, text, reg, onClick) {
      var lab = document.createElement('button');
      lab.type = 'button';
      lab.className = 'orb-lab is-' + (reg || 'x');
      lab.textContent = text;
      lab.setAttribute('data-x', x);
      lab.setAttribute('data-y', y);
      lab.setAttribute('data-reg', reg || '');
      lab.setAttribute('aria-label', text);
      if (onClick) lab.addEventListener('click', function () { onClick(lab); });
      canvas.appendChild(lab);
    }
    function applyDim() {
      var on = orbitFilter;
      [].forEach.call(canvas.querySelectorAll('.orb-btn,.orb-lab'), function (el) {
        var reg = el.getAttribute('data-reg') || '';
        el.classList.toggle('is-hot', !!(on && reg === on));
        el.classList.toggle('is-dim', !!(on && reg && reg !== on));
      });
      var svg = canvas.querySelector('svg.orb-svg');
      if (svg) svg.setAttribute('data-orbit', on || '');
      [].forEach.call(canvas.querySelectorAll('.sat-leader'), function (ln) {
        var dim = !!(on && ln.getAttribute('data-reg') !== on);
        ln.classList.toggle('is-dim', dim);
      });
    }
    function showBandInfo(id) {
      bandBox.hidden = true;
      if (!bandCopy(id)) return;
    }
    function syncOrbit() {
      [].forEach.call(root.querySelectorAll('.sat-orbits button'), function (b) {
        var id = b.getAttribute('data-band');
        var pressed = (id === 'leo' || id === 'meo' || id === 'geo') ? orbitFilter === id : selectedBand === id;
        b.setAttribute('aria-pressed', pressed ? 'true' : 'false');
      });
      var badge = canvas.querySelector('.sso-mark');
      if (badge) badge.setAttribute('aria-pressed', selectedBand === 'sso' ? 'true' : 'false');
    }
    function clearOrbit() {
      orbitFilter = '';
      selectedBand = '';
      bandBox.hidden = true;
      paintBand('');
      syncOrbit();
      applyDim();
      showOrbitNote();
    }
    function toggleOrbit(id) {
      if (orbitFilter === id) { clearOrbit(); return; }
      orbitFilter = id;
      selectedBand = id;
      showBandInfo(id);
      paintBand(id);
      syncOrbit();
      applyDim();
      showOrbitNote();
      if (id === 'meo' && byId.galileo) openCard(byId.galileo);
    }
    function pickBand(id) {
      if (id === 'leo' || id === 'meo' || id === 'geo') { toggleOrbit(id); return; }
      if (selectedBand === id) { selectedBand = ''; bandBox.hidden = true; paintBand(''); syncOrbit(); showOrbitNote(); return; }
      selectedBand = id;
      showBandInfo(id);
      paintBand(id);
      syncOrbit();
      showOrbitNote();
    }
    function layout(which) {
      closeLag(true);
      var poster = document.getElementById('sat-poster');
      if (poster) poster.remove();
      var groups = { leo: [], meo: [], geo: [], heo: [], l1: [], l2: [], l5: [], cruise: [] };
      sats.forEach(function (s) { if (show(s) && groups[s.regime === 'sso' ? 'leo' : s.regime]) groups[s.regime === 'sso' ? 'leo' : s.regime].push(s); });
      var W = 900, H = 520, pts = [], cx = 400, cy = 268, er = 72;
      function onEllipse(list, ecx, ecy, rx, ry) {
        var n = list.length;
        list.forEach(function (s, i) {
          var a = -Math.PI / 2 + (i + 0.5) * (2 * Math.PI) / Math.max(n, 1);
          pts.push({ s: s, x: ecx + rx * Math.cos(a), y: ecy + ry * Math.sin(a) });
        });
      }
      function stack(list, x, y0, gap) {
        var n = list.length, top = y0 - ((n - 1) * gap) / 2;
        list.forEach(function (s, i) { pts.push({ s: s, x: x, y: top + i * gap }); });
      }
      var svg, lgs = [];
      if (which === 'near') {
        onEllipse(groups.leo, cx, cy, 118, 50);
        onEllipse(groups.meo, cx, cy, 178, 74);
        onEllipse(groups.geo, cx, cy, 246, 102);
        onEllipse(groups.heo, cx, cy, 210, 88);
        svg = '<svg class="orb-svg" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + esc(ui.diagram || '') + '">' +
          '<defs></defs>' +
          '<ellipse class="ring-hit" data-band="leo" cx="400" cy="268" rx="118" ry="50" fill="none" stroke="transparent" stroke-width="18"/>' +
          '<ellipse class="ring-hit" data-band="meo" cx="400" cy="268" rx="178" ry="74" fill="none" stroke="transparent" stroke-width="18"/>' +
          '<ellipse class="ring-hit" data-band="geo" cx="400" cy="268" rx="246" ry="102" fill="none" stroke="transparent" stroke-width="18"/>' +
          '<ellipse class="ring ring-leo" cx="400" cy="268" rx="118" ry="50" fill="none" stroke="#7ad7ff" stroke-width="3"/>' +
          '<ellipse class="ring ring-meo" cx="400" cy="268" rx="178" ry="74" fill="none" stroke="#ffb703" stroke-width="3"/>' +
          '<ellipse class="ring ring-geo" cx="400" cy="268" rx="246" ry="102" fill="none" stroke="#e2b6ff" stroke-width="3"/>' +
          '<image href="' + esc(earth) + '" x="328" y="196" width="144" height="144"/>' +
          '</svg>';
        /* band names are the buttons added after the svg */
      } else {
        W = 1000; H = 640;
        var EX = 620, EY = 330, ER = 148, SR = 72, SX = 108, SY = 300;
        cx = EX; cy = EY; er = ER;
        onEllipse(groups.leo.concat(groups.meo, groups.geo, groups.heo), EX, EY, 230, 86);
        stack(groups.l1, 250, 150, 36);
        stack(groups.l2, 900, 150, 36);
        stack(groups.cruise, 900, 470, 36);
        var moon = cut + 'moon.webp';
        var sun = cut + 'sun.webp';
        lgs = [
          { id: 'l1', x: 250, y: 78, name: 'L1' },
          { id: 'l2', x: 860, y: 78, name: 'L2' },
          { id: 'l3', x: 108, y: 150, name: 'L3' },
          { id: 'l4', x: 500, y: 48, name: 'L4' },
          { id: 'l5', x: 500, y: 600, name: 'L5' }
        ];
        svg = '<svg class="orb-svg" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + esc(ui.farDiagram || '') + '">' +
          '<defs>' +
          '<radialGradient id="sun-glow" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="rgba(255,170,60,0)"/><stop offset="42%" stop-color="rgba(255,120,40,.28)"/><stop offset="100%" stop-color="rgba(255,60,20,0)"/></radialGradient>' +
          '<radialGradient id="earth-air" cx="50%" cy="50%" r="50%"><stop offset="72%" stop-color="rgba(150,205,255,0)"/><stop offset="88%" stop-color="rgba(150,205,255,.2)"/><stop offset="100%" stop-color="rgba(150,205,255,0)"/></radialGradient>' +
          '</defs>' +
          '<circle class="sun-glow" cx="' + SX + '" cy="' + SY + '" r="' + (SR + 46) + '" fill="url(#sun-glow)"/>' +
          '<image class="sun-base" href="' + esc(sun) + '" x="' + (SX - SR - 18) + '" y="' + (SY - SR - 18) + '" width="' + ((SR + 18) * 2) + '" height="' + ((SR + 18) * 2) + '"/>' +
          '<circle class="earth-air" cx="' + EX + '" cy="' + EY + '" r="' + (ER + 22) + '" fill="url(#earth-air)"/>' +
          '<image href="' + esc(earthLg) + '" x="' + (EX - ER) + '" y="' + (EY - ER) + '" width="' + (ER * 2) + '" height="' + (ER * 2) + '"/>' +
          (moon ? '<image href="' + esc(moon) + '" x="758" y="182" width="64" height="64"/>' : '') +
          '</svg>';
      }
      geom = { W: W, H: H, cx: cx, cy: cy, r: er };
      canvas.innerHTML = svg;
      [].forEach.call(canvas.querySelectorAll('.ring-hit'), function (el) {
        var id = el.getAttribute('data-band');
        var info = bandCopy(id) || {};
        el.setAttribute('tabindex', '0');
        el.setAttribute('role', 'button');
        el.setAttribute('aria-label', info.t || id.toUpperCase());
        function go(ev) {
          if (ev.type === 'keydown' && ev.key !== 'Enter' && ev.key !== ' ') return;
          ev.preventDefault();
          openOrbit(id);
        }
        el.addEventListener('click', go);
        el.addEventListener('keydown', go);
      });
      if (which === 'near') {
        var badge = document.createElement('button');
        badge.type = 'button';
        badge.className = 'sso-mark';
        badge.textContent = 'SSO';
        badge.setAttribute('data-x', '400');
        badge.setAttribute('data-y', '210');
        badge.setAttribute('aria-pressed', selectedBand === 'sso' ? 'true' : 'false');
        var ssoInfo = bandCopy('sso') || {};
        badge.setAttribute('aria-label', (ui.ssoMark || 'SSO') + (ssoInfo.t ? '. ' + ssoInfo.t : ''));
        badge.addEventListener('click', function () { openOrbit('sso'); });
        canvas.appendChild(badge);
      }
      pts.forEach(function (p) {
        var b = document.createElement('button');
        b.type = 'button';
        var reg = regimeOf(p.s);
        b.className = 'orb-btn is-' + reg;
        b.innerHTML = SAT;
        b.setAttribute('data-id', p.s.id);
        b.setAttribute('data-reg', reg);
        b.setAttribute('data-x', p.x);
        b.setAttribute('data-y', p.y);
        b.id = 'sat-' + p.s.id;
        b.setAttribute('aria-label', shortName(p.s) + '. ' + (p.s.regime === 'sso' ? (ui.ssoMark || 'SSO') + '. ' : '') + kindWord(p.s));
        b.setAttribute('aria-pressed', openId === p.s.id ? 'true' : 'false');
        b.addEventListener('click', function () { openCard(p.s, b); });
        canvas.appendChild(b);
        if (which !== 'far') addLabel(p.x, p.y, shortName(p.s), reg, function () { openCard(p.s, b); });
      });
      lgs.forEach(function (g) {
        var info = LAG[g.id] || { name: g.name, missions: [], about: '', bluf: '' };
        var b = document.createElement('button');
        b.type = 'button';
        b.className = 'lag-pt' + (selectedLg === g.id ? ' is-on' : '');
        b.innerHTML = '<span class="lag-name">' + esc(g.name) + '</span>';
        b.setAttribute('data-lg', g.id);
        b.setAttribute('data-x', g.x);
        b.setAttribute('data-y', g.y);
        b.setAttribute('aria-pressed', selectedLg === g.id ? 'true' : 'false');
        b.setAttribute('aria-label', info.name + (info.who ? '. ' + info.who : ''));
        b.addEventListener('click', function (ev) { ev.stopPropagation(); openLag(g.id, b, true); });
        b.addEventListener('mouseenter', function () { if (!popPin) openLag(g.id, b, false); });
        b.addEventListener('mouseleave', function (e) {
          if (popPin) return;
          if (e.relatedTarget && pop.contains(e.relatedTarget)) return;
          closeLag(false);
        });
        b.addEventListener('focus', function () { openLag(g.id, b, false); });
        canvas.appendChild(b);
      });
      applyView();
      if (selectedBand) paintBand(selectedBand);
    }
    function markLagrange(s) {
      var id = (s && (s.regime === 'l1' || s.regime === 'l2' || s.regime === 'l5')) ? s.regime : '';
      selectedLg = id;
      [].forEach.call(canvas.querySelectorAll('.lag-pt'), function (el) {
        var on = !!(id && el.getAttribute('data-lg') === id);
        el.classList.toggle('is-sat', on);
        el.classList.toggle('is-on', on);
        el.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
    }
    function eyesUrl(s) {
      var u = s && s.eyes;
      return (typeof u === 'string' && u.indexOf('https://eyes.nasa.gov/') === 0) ? u : '';
    }
    function openCard(s, btn) {
      lastBtn = btn || lastBtn;
      openId = s.id;
      markLagrange(s);
      [].forEach.call(canvas.querySelectorAll('.orb-btn'), function (el) {
        el.setAttribute('aria-pressed', el.getAttribute('data-id') === s.id ? 'true' : 'false');
      });
      root.querySelector('.sat-layout').classList.add('has-card');
      card.hidden = false;
      var photo = '';
      if (s.photo) {
        var b = pre + s.photo;
        photo = '<img class="sat-shot" src="' + esc(b) + '-800.jpg" alt="" width="800" height="450" loading="lazy" decoding="async">' +
          '<p class="sat-photo-credit">' + esc(s.credit || '') + '</p>';
      } else if (s.shot) {
        photo = '<img class="sat-shot" src="' + esc(pre + s.shot) + '" alt="" loading="lazy" decoding="async">' +
          '<p class="sat-photo-credit">' + esc(s.credit || '') + '</p>';
      }
      var brief = (s.brief || []).slice(0, 5).map(function (line) { return '<p>' + esc(line) + '</p>'; }).join('');
      var whyInfo = bandCopy(s.regime);
      var why = whyInfo ? '<p class="sat-why"><strong>' + esc(whyInfo.t) + '.</strong> ' + esc(whyInfo.alt) + ' ' + esc(whyInfo.use) +
        ' <a href="' + esc(whyInfo.url) + '" target="_blank" rel="noopener">' + esc(whyInfo.src) + '</a></p>' : '';
      var more = s.official ? '<p class="sat-more-row"><a class="sat-more" href="' + esc(s.official) + '" target="_blank" rel="noopener">' + esc(ui.more || 'Click here for more information') + '</a></p>' : '';
      var eyes = eyesUrl(s);
      if (eyes) more += '<p class="sat-more-row"><a class="sat-more" href="' + esc(eyes) + '" target="_blank" rel="noopener">' + esc(ui.eyes || 'NASA Eyes') + '</a></p>';
      var kind = s.regime === 'sso' ? (ui.ssoMark || 'SSO') : kindWord(s);
      card.innerHTML = '<button type="button" class="sat-close" aria-label="' + esc(ui.close || 'Close') + '">×</button>' +
        '<h3 id="sat-card-title" class="sat-title">' + esc(shortName(s)) + '</h3>' +
        '<p class="sat-kind">' + esc(kind) + '</p>' + photo + brief + why + more;
      card.querySelector('.sat-close').addEventListener('click', closeCard);
      card.querySelector('.sat-close').focus();
    }
    function closeCard() {
      card.hidden = true;
      card.innerHTML = '';
      openId = '';
      root.querySelector('.sat-layout').classList.remove('has-card');
      markLagrange(null);
      [].forEach.call(canvas.querySelectorAll('.orb-btn'), function (el) { el.setAttribute('aria-pressed', 'false'); });
      if (lastBtn && lastBtn.focus) lastBtn.focus();
    }
    function needsFar() {
      if (cat === 'lagrange' || cat === 'beyond' || cat === 'science') return true;
      for (var i = 0; i < sats.length; i++) {
        var s = sats[i];
        if (!show(s)) continue;
        var r = s.regime;
        if (r === 'l1' || r === 'l2' || r === 'l5' || r === 'cruise') return true;
      }
      return false;
    }
    function draw() {
      var next = needsFar() ? 'far' : 'near';
      if (next !== mode) zoomT = 0;
      mode = next;
      layout(mode);
    }
    function showOrbitNote() {
      var note = document.getElementById('sat-orbit-note');
      if (!note) return;
      var order = ['leo', 'sso', 'meo', 'geo', 'heo', 'l1', 'l2'];
      var near = !(cat === 'lagrange' || cat === 'beyond' || cat === 'science');
      var drawn = near ? { leo: 1, sso: 1, meo: 1, geo: 1, heo: 1 } : { leo: 1, sso: 1, meo: 1, geo: 1, heo: 1, l1: 1, l2: 1, l5: 1 };
      var seen = [];
      sats.forEach(function (s) {
        if (!show(s)) return;
        var r = s.regime || '';
        if (drawn[r] && order.indexOf(r) >= 0 && seen.indexOf(r) < 0) seen.push(r);
      });
      var focusId = selectedBand || orbitFilter || '';
      if (focusId && seen.indexOf(focusId) < 0 && bandCopy(focusId)) seen.unshift(focusId);
      seen.sort(function (a, b) { return (a === focusId ? -1 : order.indexOf(a)) - (b === focusId ? -1 : order.indexOf(b)); });
      note.innerHTML = seen.map(function (id) {
        var info = bandCopy(id);
        if (!info) return '';
        return '<p><strong>' + esc(info.t) + '.</strong> ' + esc(info.alt) + ' ' + esc(info.use) +
          ' <a href="' + esc(info.url) + '" target="_blank" rel="noopener">' + esc(info.src) + '</a></p>';
      }).join('');
      if (!near && (ui.dL12 || ui.dL3 || ui.dL4 || ui.dL5)) {
        var missions = sats.filter(show);
        note.innerHTML += '<ul class="sat-legend">' +
          '<li>L1 / L2. ' + esc(ui.dL12 || '') + '</li>' +
          '<li>L3. ' + esc(ui.dL3 || '') + '</li>' +
          '<li>L4. ' + esc(ui.dL4 || '') + '</li>' +
          '<li>L5. ' + esc(ui.dL5 || '') + '</li></ul>' +
          '<div class="sat-mission-list">' + missions.map(function (s) {
            return '<button type="button" class="sat-mission" data-id="' + esc(s.id) + '">' + esc(shortName(s)) + '</button>';
          }).join('') + '</div>';
        [].forEach.call(note.querySelectorAll('.sat-mission'), function (b) {
          b.addEventListener('click', function () {
            var s = byId[b.getAttribute('data-id')];
            if (!s) return;
            var icon = canvas.querySelector('.orb-btn[data-id="' + s.id + '"]');
            openCard(s, icon || b);
          });
        });
      }
      var lg = '<ul class="sat-lg-key">' + ['l1', 'l2', 'l3', 'l4', 'l5'].map(function (id) {
        var info = LAG[id];
        if (!info) return '';
        return '<li><button type="button" class="sat-mission" data-lg="' + id + '">' + esc(info.name) + ' · ' + esc(info.who) + '</button></li>';
      }).join('') + '</ul>';
      note.innerHTML = lg + note.innerHTML;
      [].forEach.call(note.querySelectorAll('.sat-lg-key button'), function (b) {
        b.addEventListener('click', function () {
          var id = b.getAttribute('data-lg');
          setCat('beyond');
          var pt = canvas.querySelector('.lag-pt[data-lg="' + id + '"]');
          if (pt) openLag(id, pt, true);
        });
      });
      note.hidden = false;
    }
    function setCat(next) {
      cat = next === 'lagrange' ? 'beyond' : (next === 'all' ? 'weather' : next);
      if (cat === 'all') clearOrbit();
      [].forEach.call(root.querySelectorAll('button.wm-cat'), function (b) {
        b.setAttribute('aria-pressed', b.getAttribute('data-cat') === cat ? 'true' : 'false');
      });
      var cruise = document.getElementById('sat-cruise');
      if (cruise) cruise.hidden = cat !== 'beyond';
      draw();
      showOrbitNote();
      announce();
    }
    function announce() {
      var live = document.getElementById('sat-count');
      if (!live) return;
      var n = 0;
      sats.forEach(function (s) { if (show(s)) n++; });
      live.textContent = String(ui.count || '{n}').replace('{n}', String(n));
    }
    var zbar = document.createElement('div');
    zbar.className = 'wm-zoom';
    zbar.setAttribute('role', 'group');
    function zbtn(label, aria) {
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = label;
      b.setAttribute('aria-label', aria);
      return b;
    }
    var zin = zbtn('+', ui.zoomIn || 'Zoom in');
    var zout = zbtn('−', ui.zoomOut || 'Zoom out');
    var zfit = zbtn('⌂', ui.zoomFit || 'Fit the planet');
    [zin, zout, zfit].forEach(function (b) { zbar.appendChild(b); });
    stage.parentNode.insertBefore(zbar, stage);
    zin.addEventListener('click', function () { zoomT = Math.min(1, zoomT + 0.22); applyView(); });
    zout.addEventListener('click', function () { zoomT = Math.max(0, zoomT - 0.22); applyView(); });
    zfit.addEventListener('click', function () { zoomT = 0; applyView(); });
    var orbits = document.getElementById('sat-orbits');
    if (!orbits) {
      orbits = document.createElement('div');
      orbits.className = 'sat-orbits';
      orbits.setAttribute('role', 'group');
      orbits.setAttribute('aria-label', 'LEO MEO GEO');
      stage.parentNode.insertBefore(orbits, stage);
    }
    ['leo', 'meo', 'geo', 'heo', 'sso'].forEach(function (id, i, all) {
      var b = document.createElement('a');
      b.className = 'band-btn is-' + id;
      b.href = '#orbit-' + id;
      b.textContent = id.toUpperCase();
      if (id === 'sso') b.setAttribute('aria-label', (ui.ssoMark || 'SSO') + '. SSO');
      b.setAttribute('data-band', id);
      b.addEventListener('keydown', function (e) {
        var dir = e.key === 'ArrowRight' ? (rtl ? -1 : 1) : e.key === 'ArrowLeft' ? (rtl ? 1 : -1) : 0;
        if (!dir) return;
        e.preventDefault();
        all[(i + dir + all.length) % all.length] && orbits.querySelectorAll('a.band-btn')[(i + dir + all.length) % all.length].focus();
      });
      orbits.appendChild(b);
    });
    stage.parentNode.insertBefore(orbits, stage);
    [].forEach.call(root.querySelectorAll('button.wm-cat'), function (b, i, all) {
      b.addEventListener('click', function () { setCat(b.getAttribute('data-cat')); });
      b.addEventListener('keydown', function (e) {
        var dir = e.key === 'ArrowDown' ? 1 : e.key === 'ArrowUp' ? -1 : e.key === 'ArrowRight' ? (rtl ? -1 : 1) : e.key === 'ArrowLeft' ? (rtl ? 1 : -1) : 0;
        if (!dir) return;
        e.preventDefault();
        all[(i + dir + all.length) % all.length].focus();
      });
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !card.hidden) closeCard(); });
    var rz;
    window.addEventListener('resize', function () { clearTimeout(rz); rz = setTimeout(applyView, 80); });
    if (window.ResizeObserver) {
      var ro = new ResizeObserver(function () { applyView(); });
      ro.observe(stage);
    }
    if (list) {
      ['l1', 'l2', 'l3', 'l4', 'l5'].forEach(function (id) {
        var info = LAG[id];
        if (!info) return;
        var li = document.createElement('li');
        var b = document.createElement('button');
        b.type = 'button';
        b.className = 'sat-mission';
        b.textContent = info.name + ' · ' + info.who;
        b.addEventListener('click', function () {
          setCat('beyond');
          var pt = canvas.querySelector('.lag-pt[data-lg="' + id + '"]');
          if (pt) openLag(id, pt, true);
        });
        li.appendChild(b);
        list.appendChild(li);
      });
      sats.forEach(function (s) {
        var li = document.createElement('li');
        var b = document.createElement('button');
        b.type = 'button';
        b.textContent = s.name;
        b.addEventListener('click', function () { openCard(s, b); });
        li.appendChild(b);
        list.appendChild(li);
      });
    }
    function satFromHash() {
      var h = (location.hash || '').replace(/^#/, '');
      return h.indexOf('sat-') === 0 ? h.slice(4) : '';
    }
    function focusFromHash() {
      var h = (location.hash || '').replace(/^#/, '');
      if (h === 'lagrange' || h === 'beyond') { setCat('beyond'); return; }
      var id = satFromHash();
      var s = id && byId[id];
      if (!s) return;
      var next = 'weather';
      if (s.regime === 'l1' || s.regime === 'l2' || s.regime === 'l5' || s.regime === 'cruise') next = 'beyond';
      else if (s.fn && s.fn !== 'nav') next = s.fn;
      setCat(next);
      if (s.regime === 'meo' && orbitFilter !== 'meo') toggleOrbit('meo');
      var btn = canvas.querySelector('.orb-btn[data-id="' + id + '"]');
      if (btn) { btn.classList.add('is-focus'); btn.focus(); }
      var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
      if (root.scrollIntoView) root.scrollIntoView({ block: 'start', behavior: reduce ? 'auto' : 'smooth' });
      openCard(s, btn || null);
    }
    window.addEventListener('hashchange', focusFromHash);
    var pend = root.getAttribute('data-pending-cat');
    root.removeAttribute('data-pending-cat');
    if (pend) setCat(pend);
    else { draw(); showOrbitNote(); announce(); }
    focusFromHash();
  }
})();
