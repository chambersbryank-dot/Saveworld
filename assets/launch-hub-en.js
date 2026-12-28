/* English Upcoming Launches extras. Runs only when #launch-story is present.
   Reads the shared Launch Library 2 cache from assets/launch-feed.js.
   Does not change launch-tracker.js, so translated pages stay as they are. */
(function () {
  if (!document.getElementById('launch-story')) return;
  var FEED = window.SPLaunchFeed;
  var listEl = document.getElementById('lw-list');
  var nextEl = document.getElementById('lw-next');
  var typeBox = document.getElementById('lw-filter-type');
  var countryBox = document.getElementById('lw-filter-country');
  var countEl = document.getElementById('lw-filter-count');
  var mapStage = document.getElementById('map-stage');
  var mapDetail = document.getElementById('map-detail');
  var typeFilter = 'all';
  var countryFilter = 'all';

  var HUBS = [
    { re: /ocean|sea level|sentinel-6|swot|pace|sargassum/i, href: 'Oceans.html', label: 'Oceans' },
    { re: /river|surface water|swot/i, href: 'Rivers.html', label: 'Rivers' },
    { re: /\blake|surface water|swot/i, href: 'Lakes.html', label: 'Lakes' },
    { re: /forest|biomass|fire|landsat/i, href: 'Deforestation.html', label: 'Forests' },
    { re: /ice|polar|icesat|cryosphere|sea ice/i, href: 'Polar.html', label: 'Polar' },
    { re: /earth science|earth observation|earth science/i, href: 'Earth_Observation.html', label: 'Earth Observation' },
    { re: /space weather|solar|helio/i, href: 'Space_Weather.html', label: 'Space Weather' },
    { re: /planetary defense|asteroid|near.earth/i, href: 'Planetary_Defense.html', label: 'Planetary Defense' }
  ];

  function launches() {
    if (!FEED || !FEED.cached()) return [];
    return FEED.filter(FEED.cached(), Date.now()) || [];
  }
  function byId(id) {
    var rows = launches();
    for (var i = 0; i < rows.length; i++) if (String(rows[i].id || '') === String(id)) return rows[i];
    return null;
  }
  function missionType(l) {
    return (l && l.mission && l.mission.type) ? String(l.mission.type) : 'Unknown';
  }
  function countryOf(l) {
    var c = l && l.pad && l.pad.country;
    return (c && (c.name || c.alpha_3_code)) || 'Unknown';
  }
  function missionName(l) {
    if (l && l.mission && l.mission.name) return l.mission.name;
    return (l && l.name) || 'Launch';
  }
  function blob(l) {
    var m = (l && l.mission) || {};
    return [l && l.name, m.name, m.type, m.description, m.orbit && m.orbit.name].join(' ');
  }
  function hubsFor(l) {
    var text = blob(l);
    var type = missionType(l).toLowerCase();
    var out = [];
    var seen = {};
    function add(h) { if (!seen[h.href]) { seen[h.href] = 1; out.push(h); } }
    if (/earth science|earth observation/.test(type) || /earth science|earth observation/.test(text.toLowerCase())) {
      add({ href: 'Earth_Observation.html', label: 'Earth Observation' });
    }
    HUBS.forEach(function (h) { if (h.re.test(text)) add(h); });
    return out.slice(0, 3);
  }
  function chip(label, value, pressed) {
    var b = document.createElement('button');
    b.type = 'button';
    b.textContent = label;
    b.setAttribute('data-value', value);
    b.setAttribute('aria-pressed', pressed ? 'true' : 'false');
    return b;
  }
  function fillFilters(rows) {
    if (!typeBox || !countryBox) return;
    var types = {}, countries = {};
    rows.forEach(function (l) {
      types[missionType(l)] = 1;
      countries[countryOf(l)] = 1;
    });
    typeBox.innerHTML = '';
    countryBox.innerHTML = '';
    typeBox.appendChild(chip('All mission types', 'all', typeFilter === 'all'));
    Object.keys(types).sort().forEach(function (t) {
      typeBox.appendChild(chip(t, t, typeFilter === t));
    });
    countryBox.appendChild(chip('All countries', 'all', countryFilter === 'all'));
    Object.keys(countries).sort().forEach(function (c) {
      countryBox.appendChild(chip(c, c, countryFilter === c));
    });
  }
  function applyFilters() {
    var rows = launches();
    var shown = 0;
    var cards = document.querySelectorAll('#lw-list .lw-card, #lw-next');
    cards.forEach(function (card) {
      var id = card.id === 'lw-next'
        ? ((card.querySelector('.lw-countdown') || {}).getAttribute && card.querySelector('.lw-countdown').getAttribute('data-lid'))
        : card.getAttribute('data-lid');
      var l = id ? byId(id) : null;
      var ok = true;
      if (l) {
        if (typeFilter !== 'all' && missionType(l) !== typeFilter) ok = false;
        if (countryFilter !== 'all' && countryOf(l) !== countryFilter) ok = false;
      }
      card.hidden = !ok;
      if (ok) shown++;
      if (l) addHubLinks(card, l);
    });
    if (countEl) countEl.textContent = 'Showing ' + shown + ' launch cards for this filter.';
    drawMap(rows.filter(function (l) {
      if (typeFilter !== 'all' && missionType(l) !== typeFilter) return false;
      if (countryFilter !== 'all' && countryOf(l) !== countryFilter) return false;
      return true;
    }));
  }
  function addHubLinks(card, l) {
    if (!card || card.querySelector('.lw-hub-links')) return;
    var hubs = hubsFor(l);
    if (!hubs.length) return;
    var p = document.createElement('p');
    p.className = 'lw-hub-links';
    p.appendChild(document.createTextNode('This Earth-watching flight connects to '));
    hubs.forEach(function (h, i) {
      if (i) p.appendChild(document.createTextNode(i === hubs.length - 1 ? ' and ' : ', '));
      var a = document.createElement('a');
      a.href = h.href;
      a.textContent = h.label;
      p.appendChild(a);
    });
    p.appendChild(document.createTextNode('.'));
    var slot = card.querySelector('.lw-facts') || card;
    slot.appendChild(p);
  }
  function drawMap(rows) {
    if (!mapStage) return;
    mapStage.querySelectorAll('.map-pin').forEach(function (n) { n.remove(); });
    var groups = {};
    rows.forEach(function (l) {
      var pad = l.pad || {};
      var lat = parseFloat(pad.latitude);
      var lon = parseFloat(pad.longitude);
      if (!isFinite(lat) || !isFinite(lon)) return;
      var key = lat.toFixed(2) + ',' + lon.toFixed(2);
      if (!groups[key]) groups[key] = { lat: lat, lon: lon, names: [], place: (pad.location && pad.location.name) || pad.name || 'Launch site' };
      groups[key].names.push(missionName(l));
    });
    Object.keys(groups).forEach(function (key) {
      var g = groups[key];
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'map-pin';
      var left = Math.min(98.5, Math.max(1.5, (g.lon + 180) / 360 * 100));
      var top = Math.min(98.5, Math.max(1.5, (90 - g.lat) / 180 * 100));
      btn.style.left = left + '%';
      btn.style.top = top + '%';
      btn.setAttribute('aria-pressed', 'false');
      btn.setAttribute('aria-label', g.place + ': ' + g.names.join(', '));
      btn.addEventListener('click', function () {
        mapStage.querySelectorAll('.map-pin').forEach(function (n) { n.setAttribute('aria-pressed', 'false'); });
        btn.setAttribute('aria-pressed', 'true');
        if (mapDetail) mapDetail.textContent = g.place + ' — ' + g.names.join('; ');
      });
      mapStage.appendChild(btn);
    });
    if (mapDetail && !mapDetail.textContent) {
      mapDetail.textContent = Object.keys(groups).length
        ? 'Select a launch site on the map to see which listed flights leave from there.'
        : 'Launch-site positions will appear here when the live listing includes pad coordinates.';
    }
  }
  function bindFilters() {
    if (typeBox) typeBox.addEventListener('click', function (e) {
      var b = e.target.closest('button');
      if (!b) return;
      typeFilter = b.getAttribute('data-value');
      typeBox.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      applyFilters();
    });
    if (countryBox) countryBox.addEventListener('click', function (e) {
      var b = e.target.closest('button');
      if (!b) return;
      countryFilter = b.getAttribute('data-value');
      countryBox.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      applyFilters();
    });
  }
  function refresh() {
    var rows = launches();
    if (!rows.length) return;
    fillFilters(rows);
    applyFilters();
  }
  function parkNextCard() {
    var launches = document.getElementById('launches');
    var box = launches && launches.querySelector('.lw-box');
    var next = document.getElementById('lw-next');
    if (box && next && next.parentNode !== box) {
      var pick = box.querySelector('.lw-pick');
      if (pick && pick.nextSibling) box.insertBefore(next, pick.nextSibling);
      else box.appendChild(next);
    }
  }
  bindFilters();
  var busy = false;
  if (window.MutationObserver && listEl) {
    var mo = new MutationObserver(function () {
      if (busy) return;
      busy = true;
      try { parkNextCard(); refresh(); } finally { busy = false; }
    });
    mo.observe(listEl, { childList: true });
    if (nextEl) mo.observe(nextEl, { childList: true });
  }
  if (FEED && FEED.load) FEED.load().then(function () { parkNextCard(); refresh(); }).catch(function () {});
  parkNextCard();
  refresh();

  var steps = document.querySelectorAll('#orbit-climb [data-step]');
  var panels = document.querySelectorAll('#orbit-climb [data-panel]');
  steps.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var id = btn.getAttribute('data-step');
      steps.forEach(function (b) { b.setAttribute('aria-pressed', String(b === btn)); });
      panels.forEach(function (p) { p.hidden = p.getAttribute('data-panel') !== id; });
    });
  });
})();
