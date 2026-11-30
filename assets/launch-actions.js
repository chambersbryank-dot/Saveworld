/* Launch tracker actions: "Ask about this launch" (mailto) + "Add to my calendar" (.ics / Google).
   Enhances the Launch Library 2 widget (#lw-next, #lw-list; assets/launch-tracker.js) without replacing blurbs:
   reads the shared feed (assets/launch-feed.js) and re-attaches on every re-render. */
(function () {
  var nextEl = document.getElementById('lw-next');
  var listEl = document.getElementById('lw-list');
  if (!nextEl || !listEl) return;
  var MAIL = 'hello@savingplanets.com';
  var lang = (document.documentElement.lang || 'en').slice(0, 2).toLowerCase();
  var T = {
    en: { ask: 'Ask about this launch', remind: 'Remind me', cal: 'Add to my calendar', gcal: 'Google Calendar', subj: 'Launch question', body: 'Hi Saving Planets team,\n\nI have a question about this launch:\n\n', may: 'Time may change', askL: 'Email a question about {m}', calL: 'Download a calendar file for {m}', gcalL: 'Add {m} to Google Calendar (opens in a new tab)', note: 'Launch times shift often. Re-add this event to update it. Your calendar uses this time. Watch:', net: 'NET' },
    fr: { ask: 'Poser une question sur ce lancement', remind: 'Me le rappeler', cal: 'Ajouter à mon calendrier', gcal: 'Google Agenda', subj: 'Question sur un lancement', body: 'Bonjour l\u2019équipe Saving Planets,\n\nJ\u2019ai une question sur ce lancement :\n\n', may: 'L\u2019heure peut changer', askL: 'Envoyer une question sur {m}', calL: 'Télécharger un fichier agenda pour {m}', gcalL: 'Ajouter {m} à Google Agenda (nouvel onglet)', note: 'Les horaires de lancement changent souvent. Ajoutez à nouveau cet événement pour le mettre à jour. Calendrier :', net: 'Pas avant' },
    es: { ask: 'Preguntar por este lanzamiento', remind: 'Recuérdame', cal: 'Añadir a mi calendario', gcal: 'Google Calendar', subj: 'Pregunta sobre un lanzamiento', body: 'Hola, equipo de Saving Planets:\n\nTengo una pregunta sobre este lanzamiento:\n\n', may: 'La hora puede cambiar', askL: 'Enviar una pregunta sobre {m}', calL: 'Descargar un archivo de calendario para {m}', gcalL: 'Añadir {m} a Google Calendar (nueva pestaña)', note: 'Los horarios de lanzamiento cambian a menudo. Vuelve a añadir este evento para actualizarlo. Calendario:', net: 'No antes de' },
    it: { ask: 'Chiedi di questo lancio', remind: 'Ricordamelo', cal: 'Aggiungi al mio calendario', gcal: 'Google Calendar', subj: 'Domanda su un lancio', body: 'Ciao team di Saving Planets,\n\nho una domanda su questo lancio:\n\n', may: 'L\u2019orario può cambiare', askL: 'Invia una domanda su {m}', calL: 'Scarica un file calendario per {m}', gcalL: 'Aggiungi {m} a Google Calendar (nuova scheda)', note: 'Gli orari di lancio cambiano spesso. Aggiungi di nuovo questo evento per aggiornarlo. Calendario:', net: 'Non prima del' },
    ar: { ask: 'اسأل عن هذا الإطلاق', remind: 'ذكّرني', cal: 'أضف إلى تقويمي', gcal: 'تقويم Google', subj: 'سؤال عن إطلاق', body: 'مرحبًا فريق Saving Planets،\n\nلدي سؤال عن هذا الإطلاق:\n\n', may: 'قد يتغير الموعد', askL: 'أرسل سؤالًا عن {m}', calL: 'نزّل ملف تقويم لـ {m}', gcalL: 'أضف {m} إلى تقويم Google (علامة تبويب جديدة)', note: 'تتغير مواعيد الإطلاق كثيرًا. أعد إضافة هذا الحدث لتحديثه. الجدول:', net: 'ليس قبل' },
    he: { ask: 'שאלו על השיגור הזה', remind: 'הזכירו לי', cal: 'הוסיפו ליומן שלי', gcal: 'יומן Google', subj: 'שאלה על שיגור', body: 'שלום צוות Saving Planets,\n\nיש לי שאלה על השיגור הזה:\n\n', may: 'השעה עשויה להשתנות', askL: 'שלחו שאלה על {m}', calL: 'הורידו קובץ יומן עבור {m}', gcalL: 'הוסיפו את {m} ליומן Google (כרטיסייה חדשה)', note: 'מועדי שיגור משתנים לעיתים קרובות. הוסיפו את האירוע שוב כדי לעדכן אותו. לוח השיגורים:', net: 'לא לפני' }
  };
  var t = T[lang] || T.en;
  var PAGE = location.origin + location.pathname + '#launches';

  if (!document.getElementById('la-style')) {
    var st = document.createElement('style'); st.id = 'la-style';
    st.textContent = '.la-acts{display:flex;flex-wrap:wrap;gap:.7em;margin:.7em 0 .25rem;align-items:center}' +
      '.la-remind{flex-basis:100%;margin:0;font-size:.95rem;font-weight:400;letter-spacing:0;text-transform:none;color:#171717}' +
      '.la-btn{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:.7em;border-radius:999px;color:#171717;font:500 1.1rem/1.2 inherit;text-decoration:none;cursor:pointer;box-sizing:border-box;background:rgba(255,255,255,.28);border:1.5px solid rgba(255,255,255,.95)}' +
      '.la-btn:focus-visible{outline:3px solid #0a4f78;outline-offset:3px}' +
      '.la-may{font-size:.95rem;color:#171717;font-weight:400}' +
      '#lw-list li.la-row{flex-wrap:wrap}#lw-list li .la-acts{flex-basis:100%}';
    document.head.appendChild(st);
  }

  /* Same list as launch-tracker.js (assets/launch-feed.js keeps launches up for the rest of launch day). */
  var FEED = window.SPLaunchFeed;
  function launches() {
    var r = FEED && FEED.cached();
    return r ? FEED.filter(r, Date.now()) : null;
  }
  function mission(l) { if (l.mission && l.mission.name) return l.mission.name; var p = String(l.name || '').split('|'); return (p[1] || p[0] || 'Launch').trim(); }
  function rocket(l) { return (l.rocket && l.rocket.configuration && l.rocket.configuration.name) || ''; }
  function where(l) { var p = l.pad || {}; return [p.name, p.location && p.location.name].filter(Boolean).join(', '); }
  function uncertain(l) {
    var ab = l.status && l.status.abbrev ? String(l.status.abbrev).toUpperCase() : '';
    var prec = l.net_precision && l.net_precision.name ? String(l.net_precision.name).toLowerCase() : '';
    return ab === 'TBD' || ab === 'TBC' || (prec && prec !== 'second' && prec !== 'minute');
  }
  function stamp(d) { return d.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, ''); }
  function times(l) {
    var s = new Date(l.window_start || l.net), e = new Date(l.window_end || l.net);
    if (isNaN(s)) return null;
    if (isNaN(e) || e - s < 30 * 60000) e = new Date(s.getTime() + 60 * 60000); /* zero/instantaneous window: show 1 hour */
    return { s: s, e: e };
  }
  function icsEsc(s) { return String(s).replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,').replace(/\r?\n/g, '\\n'); }
  function fold(line) { var o = '', b = 0; for (var i = 0; i < line.length; i++) { if (b >= 70) { o += '\r\n '; b = 0; } o += line[i]; b++; } return o; }
  function title(l) { return mission(l) + (rocket(l) ? ' \u2013 ' + rocket(l) : '') + (uncertain(l) ? ' (' + t.may + ')' : ''); }
  function watchOf(l) {
    var id = l && l.id;
    if (!id) return '';
    var node = document.querySelector('[data-lid="' + String(id).replace(/"/g, '') + '"]');
    return (node && node.getAttribute('data-watch')) || '';
  }
  function desc(l) {
    var w = watchOf(l);
    return (uncertain(l) ? t.may + '. ' : '') + t.note + ' ' + (w || PAGE);
  }
  function ics(l, tm) {
    var uid = 'll2-' + (l.id || mission(l).replace(/\W+/g, '-')) + '@savingplanets.com';
    var seq = Math.floor(new Date(l.last_updated || Date.now()).getTime() / 1000) % 2147483647;
    var L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Saving Planets//Launch Tracker//EN', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
      'BEGIN:VEVENT', 'UID:' + uid, 'SEQUENCE:' + seq, 'DTSTAMP:' + stamp(new Date()), 'LAST-MODIFIED:' + stamp(new Date(l.last_updated || Date.now())),
      'DTSTART:' + stamp(tm.s), 'DTEND:' + stamp(tm.e), 'SUMMARY:' + icsEsc(title(l)), 'LOCATION:' + icsEsc(where(l)),
      'DESCRIPTION:' + icsEsc(desc(l)), 'URL:' + PAGE, 'STATUS:' + (uncertain(l) ? 'TENTATIVE' : 'CONFIRMED'), 'END:VEVENT', 'END:VCALENDAR'];
    return L.map(fold).join('\r\n') + '\r\n';
  }
  function dateStr(l) { var d = new Date(l.net); return isNaN(d) ? 'TBD' : d.toISOString().slice(0, 10) + (uncertain(l) ? ' (' + t.net + ')' : ' ' + d.toISOString().slice(11, 16) + ' UTC'); }
  function lab(s, l) { return s.replace('{m}', mission(l)); }
  function el(tag, cls, txt, attrs) { var e = document.createElement(tag); e.className = cls; if (txt) e.textContent = txt; for (var k in attrs || {}) e.setAttribute(k, attrs[k]); return e; }
  var urls = [];
  function actions(l) {
    var box = el('div', 'la-acts', '', { 'data-la': l.id || mission(l) });
    var past = FEED && FEED.isPast(l);
    /* Past T-0: no reminder or calendar buttons; the stream links above stay. */
    if (!past) box.appendChild(el('p', 'la-remind', t.remind || 'Remind me'));
    var subj = t.subj + ': ' + mission(l) + ' \u2013 ' + (rocket(l) || '?') + ' \u2013 ' + dateStr(l);
    var body = t.body + mission(l) + ' / ' + rocket(l) + ' / ' + dateStr(l) + '\n' + PAGE + '\n\n';
    box.appendChild(el('a', 'la-btn la-ask', t.ask, { href: 'mailto:' + MAIL + '?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(body), 'aria-label': lab(t.askL, l) }));
    var tm = past ? null : times(l);
    if (tm) {
      var blob = new Blob([ics(l, tm)], { type: 'text/calendar;charset=utf-8' }), u = URL.createObjectURL(blob); urls.push(u);
      var fn = ('launch-' + mission(l)).replace(/[^\w-]+/g, '-').replace(/-+/g, '-').slice(0, 60) + '.ics';
      box.appendChild(el('a', 'la-btn la-ics', t.cal, { href: u, download: fn, type: 'text/calendar', 'aria-label': lab(t.calL, l) }));
      var g = 'https://calendar.google.com/calendar/render?action=TEMPLATE&text=' + encodeURIComponent(title(l)) + '&dates=' + stamp(tm.s) + '/' + stamp(tm.e) +
        '&details=' + encodeURIComponent(desc(l)) + '&location=' + encodeURIComponent(where(l));
      box.appendChild(el('a', 'la-btn la-gcal', t.gcal, { href: g, target: '_blank', rel: 'noopener noreferrer', 'aria-label': lab(t.gcalL, l) }));
    }
    if (!past && uncertain(l)) box.appendChild(el('span', 'la-may', t.may));
    return box;
  }
  var busy = false;
  function attach() {
    if (busy) return; var r = launches(); if (!r || !r.length) return;
    busy = true;
    try {
      function byId(id) {
        for (var i = 0; i < r.length; i++) if (String(r[i].id || '') === id) return r[i];
        return null;
      }
      if (nextEl.querySelector('.lw-mission') && !nextEl.querySelector('.la-acts')) {
        var hero = byId((nextEl.querySelector('.lw-countdown') || {}).getAttribute ? nextEl.querySelector('.lw-countdown').getAttribute('data-lid') : '') || r[0];
        var slot = nextEl.querySelector('.lw-slot');
        var box = actions(hero);
        if (slot) slot.appendChild(box);
        else nextEl.appendChild(box);
      }
      var lis = listEl.children;
      if (lis.length && !listEl.querySelector('.la-acts')) {
        urls.forEach(function (u) { if (!document.querySelector('a[href="' + u + '"]')) URL.revokeObjectURL(u); });
        for (var i = 0; i < lis.length; i++) {
          var id = lis[i].getAttribute('data-lid') || '';
          var item = byId(id);
          if (!item) continue;
          lis[i].classList.add('la-row');
          var place = lis[i].querySelector('.lw-slot');
          if (place) place.appendChild(actions(item));
          else lis[i].appendChild(actions(item));
        }
      }
    } finally { busy = false; }
  }
  if (window.MutationObserver) { var mo = new MutationObserver(attach); mo.observe(nextEl, { childList: true }); mo.observe(listEl, { childList: true }); }
  attach();
})();
