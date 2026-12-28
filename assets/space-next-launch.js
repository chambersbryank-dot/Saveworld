/* English Space hub only. Next-launch countdown that opens the live tracker.
   Reuses the Upcoming Launches session cache (sp-ll2-feed2, 10 minutes).
   If launch data is unavailable, the plain link stays in place. */
(function () {
  var box = document.getElementById('space-next-launch');
  if (!box) return;
  var CACHE_KEY = 'sp-ll2-feed2';
  var CACHE_MS = 10 * 60 * 1000;
  var UP = 'https://ll.thespacedevs.com/2.3.0/launches/upcoming/?limit=20&mode=detailed';
  var PREV = 'https://ll.thespacedevs.com/2.3.0/launches/previous/?limit=8&mode=detailed';
  var link = box.querySelector('a');
  var status = document.getElementById('space-next-launch-status');

  function readCache() {
    try {
      var c = JSON.parse(sessionStorage.getItem(CACHE_KEY));
      if (c && Date.now() - c.t < CACHE_MS && c.d && c.d.results) return c.d;
    } catch (e) {}
    return null;
  }
  function getJson(url) {
    var ctl = window.AbortController ? new AbortController() : null;
    if (ctl) setTimeout(function () { ctl.abort(); }, 10000);
    return fetch(url, { headers: { Accept: 'application/json' }, signal: ctl ? ctl.signal : undefined })
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); });
  }
  function merge(up, prev) {
    var seen = {}, out = [];
    [].concat((up && up.results) || [], (prev && prev.results) || []).forEach(function (l) {
      var id = l && (l.id || l.name);
      if (!id || seen[id]) return;
      seen[id] = 1;
      out.push(l);
    });
    out.sort(function (a, b) {
      var x = new Date(a.net).getTime(), y = new Date(b.net).getTime();
      if (isNaN(x)) return 1;
      if (isNaN(y)) return -1;
      return x - y;
    });
    return { results: out };
  }
  function load() {
    var cached = readCache();
    if (cached) return Promise.resolve(cached);
    return Promise.all([getJson(UP), getJson(PREV).catch(function () { return { results: [] }; })])
      .then(function (pair) {
        var d = merge(pair[0], pair[1]);
        try { sessionStorage.setItem(CACHE_KEY, JSON.stringify({ t: Date.now(), d: d })); } catch (e) {}
        return d;
      });
  }
  function nextLaunch(rows) {
    var now = Date.now();
    for (var i = 0; i < rows.length; i++) {
      var t = new Date(rows[i].net).getTime();
      if (!isNaN(t) && t > now) return rows[i];
    }
    return null;
  }
  function nameOf(l) {
    if (l.mission && l.mission.name) return l.mission.name;
    var p = String(l.name || '').split('|');
    return (p[1] || p[0] || 'Next launch').trim();
  }
  function fmt(ms) {
    var s = Math.max(0, Math.floor(ms / 1000));
    var d = Math.floor(s / 86400); s -= d * 86400;
    var h = Math.floor(s / 3600); s -= h * 3600;
    var m = Math.floor(s / 60); s -= m * 60;
    return d + 'd ' + h + 'h ' + m + 'm ' + s + 's';
  }
  function show(l) {
    var target = new Date(l.net).getTime();
    if (link) {
      link.href = 'Upcoming_Launches.html#launches';
      link.textContent = 'Next launch: ' + nameOf(l);
    }
    function tick() {
      if (!status) return;
      var left = target - Date.now();
      status.textContent = left > 0
        ? 'Countdown ' + fmt(left) + '. Times can change. Open the tracker for the live list.'
        : 'This launch time has arrived. Open the tracker for the latest status.';
    }
    tick();
    setInterval(tick, 1000);
  }
  load().then(function (d) {
    var l = nextLaunch((d && d.results) || []);
    if (l) show(l);
    else if (status) status.textContent = 'Open the tracker for the live launch list.';
  }).catch(function () {
    if (status) status.textContent = 'Launch times are unavailable right now. The tracker link still works.';
  });
})();
