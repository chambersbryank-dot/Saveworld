/* Saving Planets visitor feedback (Dec 19 2026). Native six-language form; never a chat popup.
   Posts JSON to the live sp-feedback Worker. Turnstile loads only when a form is opened or focused,
   reuses window.turnstile if si-helper or the corrections form already loaded it, and keeps one
   widget per form so several instances on a course page can submit independently. */
(function () {
  if (window.__spFb) return;
  window.__spFb = 1;

  var ENDPOINT = 'https://sp-feedback.chambersbryank.workers.dev/feedback';
  var SITEKEY = '0x4AAAAAAFY9fV0YboAn4sqm';
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  var d = document;
  var lang = (d.documentElement.getAttribute('lang') || 'en').slice(0, 2);
  if (!/^(en|fr|es|ar|it|he)$/.test(lang)) lang = 'en';

  var T = {
    en: {
      invite: 'Tell us your ideas or feedback — we listen and will respond. Be the change.',
      note: 'Honest feedback and venting are welcome. Rude, disrespectful, threatening, or degrading comments are not tolerated and are deleted. Submissions are private and never posted publicly.',
      message: 'Your message',
      email: 'Email',
      optional: '(optional)',
      guarantee: 'We guarantee we will never sell your email or use it for any purpose other than exchanging ideas with you and letting you know if we update the site based on your idea.',
      send: 'Send',
      sending: 'Sending…',
      thanks: 'Thank you. We received your note and will read it.',
      rude: 'Thank you for writing. Honest feedback, including venting and criticism, is welcome. Rude, disrespectful, threatening, or degrading comments are not accepted and are deleted. Please send your note again in a respectful way.',
      rate: 'Please wait a few minutes before sending another note.',
      retry: 'Something went wrong. Please try again.',
      short: 'Please write at least a few words.',
      long: 'Please keep your message under 4,000 characters.',
      bademail: 'Please enter a valid email address, or leave the field empty.',
      strip: 'Share ideas or feedback about this unit',
      toc: 'Ideas or feedback',
      close: 'Close'
    },
    fr: {
      invite: 'Dites-nous vos idées ou vos commentaires — nous vous écoutons et nous vous répondrons. Soyez le changement.',
      note: 'Les retours honnêtes, y compris les coups de gueule, sont les bienvenus. Les propos grossiers, irrespectueux, menaçants ou dégradants ne sont pas tolérés et sont supprimés. Les messages restent privés et ne sont jamais publiés.',
      message: 'Votre message',
      email: 'E-mail',
      optional: '(facultatif)',
      guarantee: 'Nous garantissons que nous ne vendrons jamais votre e-mail et que nous ne l’utiliserons à aucune autre fin que d’échanger des idées avec vous et de vous prévenir si nous mettons le site à jour grâce à votre idée.',
      send: 'Envoyer',
      sending: 'Envoi…',
      thanks: 'Merci. Nous avons bien reçu votre message et nous le lirons.',
      rude: 'Merci de nous avoir écrit. Les retours honnêtes, y compris les coups de gueule et les critiques, sont les bienvenus. Les propos grossiers, irrespectueux, menaçants ou dégradants ne sont pas acceptés et sont supprimés. Merci de renvoyer votre message de façon respectueuse.',
      rate: 'Veuillez patienter quelques minutes avant d’envoyer un autre message.',
      retry: 'Une erreur s’est produite. Veuillez réessayer.',
      short: 'Veuillez écrire au moins quelques mots.',
      long: 'Veuillez limiter votre message à 4 000 caractères.',
      bademail: 'Veuillez saisir une adresse e-mail valide, ou laisser le champ vide.',
      strip: 'Idées ou commentaires sur cette unité',
      toc: 'Idées ou commentaires',
      close: 'Fermer'
    },
    es: {
      invite: 'Cuéntanos tus ideas o comentarios: te escuchamos y te responderemos. Sé el cambio.',
      note: 'Los comentarios honestos, incluso el desahogo, son bienvenidos. No se toleran ni se conservan los comentarios groseros, irrespetuosos, amenazantes o degradantes: se eliminan. Los envíos son privados y nunca se publican.',
      message: 'Tu mensaje',
      email: 'Correo electrónico',
      optional: '(opcional)',
      guarantee: 'Garantizamos que nunca venderemos tu correo ni lo usaremos para ningún fin que no sea intercambiar ideas contigo y avisarte si actualizamos el sitio a partir de tu idea.',
      send: 'Enviar',
      sending: 'Enviando…',
      thanks: 'Gracias. Recibimos tu nota y la leeremos.',
      rude: 'Gracias por escribir. Los comentarios honestos, incluso el desahogo y la crítica, son bienvenidos. No se aceptan los comentarios groseros, irrespetuosos, amenazantes o degradantes, y se eliminan. Vuelve a enviar tu nota de forma respetuosa.',
      rate: 'Espera unos minutos antes de enviar otra nota.',
      retry: 'Algo salió mal. Inténtalo de nuevo.',
      short: 'Escribe al menos unas pocas palabras.',
      long: 'Mantén tu mensaje por debajo de 4.000 caracteres.',
      bademail: 'Escribe un correo válido, o deja el campo vacío.',
      strip: 'Ideas o comentarios sobre esta unidad',
      toc: 'Ideas o comentarios',
      close: 'Cerrar'
    },
    ar: {
      invite: 'أخبرونا بأفكاركم أو ملاحظاتكم — نحن نصغي وسنرد. كونوا التغيير.',
      note: 'الملاحظات الصادقة، بما فيها التنفيس، مرحّب بها. لا نقبل التعليقات الفظة أو المهينة أو المهدِّدة أو الحاطّة من الكرامة، وتُحذف. المشاركات خاصة ولا تُنشر للعامة أبدًا.',
      message: 'رسالتكم',
      email: 'البريد الإلكتروني',
      optional: '(اختياري)',
      guarantee: 'نضمن أننا لن نبيع بريدكم الإلكتروني أبدًا ولن نستخدمه لأي غرض سوى تبادل الأفكار معكم وإعلامكم إذا حدّثنا الموقع استنادًا إلى فكرتكم.',
      send: 'إرسال',
      sending: 'جارٍ الإرسال…',
      thanks: 'شكرًا لكم. وصلتنا رسالتكم وسنقرأها.',
      rude: 'شكرًا لكتابتكم. الملاحظات الصادقة، بما فيها التنفيس والنقد، مرحّب بها. لا تُقبل التعليقات الفظة أو المهينة أو المهدِّدة أو الحاطّة من الكرامة، وتُحذف. يُرجى إعادة إرسال رسالتكم بأسلوب محترم.',
      rate: 'يُرجى الانتظار بضع دقائق قبل إرسال ملاحظة أخرى.',
      retry: 'حدث خطأ ما. يُرجى المحاولة مرة أخرى.',
      short: 'يُرجى كتابة بضع كلمات على الأقل.',
      long: 'يُرجى الإبقاء على الرسالة دون 4000 حرف.',
      bademail: 'يُرجى إدخال بريد إلكتروني صالح، أو ترك الحقل فارغًا.',
      strip: 'أفكار أو ملاحظات حول هذه الوحدة',
      toc: 'أفكار أو ملاحظات',
      close: 'إغلاق'
    },
    it: {
      invite: 'Raccontateci le vostre idee o i vostri commenti: vi ascoltiamo e vi risponderemo. Siate il cambiamento.',
      note: 'I commenti sinceri, anche lo sfogo, sono benvenuti. Non sono tollerati e vengono cancellati i commenti scortesi, irrispettosi, minacciosi o degradanti. I messaggi restano privati e non vengono mai pubblicati.',
      message: 'Il vostro messaggio',
      email: 'Email',
      optional: '(facoltativa)',
      guarantee: 'Garantiamo che non venderemo mai la vostra email e che non la useremo per alcuno scopo diverso dallo scambio di idee con voi e dall’avvisarvi se aggiorniamo il sito in base alla vostra idea.',
      send: 'Invia',
      sending: 'Invio…',
      thanks: 'Grazie. Abbiamo ricevuto il vostro messaggio e lo leggeremo.',
      rude: 'Grazie per averci scritto. I commenti sinceri, anche lo sfogo e la critica, sono benvenuti. Non accettiamo commenti scortesi, irrispettosi, minacciosi o degradanti, e li cancelliamo. Vi chiediamo di rinviare il messaggio in modo rispettoso.',
      rate: 'Attendete qualche minuto prima di inviare un altro messaggio.',
      retry: 'Qualcosa è andato storto. Riprovate.',
      short: 'Scrivete almeno qualche parola.',
      long: 'Il messaggio deve restare sotto i 4.000 caratteri.',
      bademail: 'Inserite un indirizzo email valido, oppure lasciate il campo vuoto.',
      strip: 'Idee o commenti su questa unità',
      toc: 'Idee o commenti',
      close: 'Chiudi'
    },
    he: {
      invite: 'ספרו לנו על הרעיונות או המשוב שלכם — אנחנו מקשיבים ונשיב. היו השינוי.',
      note: 'משוב כן, כולל פריקת תסכול, יתקבל בברכה. הערות גסות, פוגעניות, מאיימות או משפילות אינן מתקבלות ונמחקות. הפניות פרטיות ולעולם אינן מתפרסמות.',
      message: 'ההודעה שלכם',
      email: 'דוא״ל',
      optional: '(רשות)',
      guarantee: 'אנחנו מתחייבים שלעולם לא נמכור את כתובת הדוא״ל שלכם ולא נשתמש בה לשום מטרה מלבד החלפת רעיונות אתכם ועדכונכם אם נעדכן את האתר בעקבות הרעיון שלכם.',
      send: 'שליחה',
      sending: 'שולחים…',
      thanks: 'תודה. קיבלנו את ההודעה ונקרא אותה.',
      rude: 'תודה שכתבתם. משוב כן, כולל פריקת תסכול וביקורת, יתקבל בברכה. הערות גסות, פוגעניות, מאיימות או משפילות אינן מתקבלות ונמחקות. אנא שלחו שוב את ההודעה בניסוח מכבד.',
      rate: 'המתינו כמה דקות לפני שליחת הודעה נוספת.',
      retry: 'משהו השתבש. נסו שוב.',
      short: 'כתבו לפחות כמה מילים.',
      long: 'השאירו את ההודעה מתחת ל־4,000 תווים.',
      bademail: 'הזינו כתובת דוא״ל תקינה, או השאירו את השדה ריק.',
      strip: 'רעיונות או משוב על היחידה הזו',
      toc: 'רעיונות או משוב',
      close: 'סגירה'
    }
  };
  var tr = T[lang];
  var seq = 0;
  var tsWait = [];
  var tsLoading = false;

  function flushTs() {
    var q = tsWait; tsWait = [];
    q.forEach(function (fn) { fn(); });
  }
  function whenTurnstile(cb) {
    if (window.turnstile && typeof window.turnstile.render === 'function') return cb();
    tsWait.push(cb);
    if (tsLoading) return;
    tsLoading = true;
    var existing = d.querySelector('script[src*="challenges.cloudflare.com/turnstile"]');
    if (existing) {
      var n = 0;
      (function poll() {
        if (window.turnstile && typeof window.turnstile.render === 'function') return flushTs();
        if (++n > 150) return;
        setTimeout(poll, 100);
      })();
      return;
    }
    var prev = window.spFbTsReady;
    window.spFbTsReady = function () {
      if (typeof prev === 'function') try { prev(); } catch (e) {}
      flushTs();
    };
    var s = d.createElement('script');
    s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=spFbTsReady';
    s.async = true;
    s.defer = true;
    d.head.appendChild(s);
  }

  function el(tag, cls, txt) {
    var n = d.createElement(tag);
    if (cls) n.className = cls;
    if (txt != null) n.textContent = txt;
    return n;
  }

  function formMarkup(unitId, open) {
    seq += 1;
    var id = 'sp-fb-' + seq;
    var wrap = el('div', 'sp-fb');
    wrap.setAttribute('data-unit', unitId || '');
    wrap.setAttribute('data-pagefind-ignore', 'all');
    var h = el('h2', 'sp-fb-h', tr.invite);
    h.id = id + '-h';
    wrap.appendChild(h);
    wrap.appendChild(el('p', 'sp-fb-note', tr.note));

    var form = el('form', 'sp-fb-form');
    form.setAttribute('novalidate', '');
    form.setAttribute('aria-labelledby', h.id);

    var lm = el('label', '', tr.message);
    lm.setAttribute('for', id + '-msg');
    var ta = el('textarea');
    ta.id = id + '-msg';
    ta.name = 'message';
    ta.required = true;
    ta.minLength = 3;
    ta.maxLength = 4000;
    ta.setAttribute('dir', 'auto');
    ta.setAttribute('autocomplete', 'off');
    form.appendChild(lm);
    form.appendChild(ta);

    var le = el('label');
    le.setAttribute('for', id + '-email');
    le.appendChild(d.createTextNode(tr.email + ' '));
    var opt = el('span', 'sp-fb-opt', tr.optional);
    le.appendChild(opt);
    var em = el('input');
    em.id = id + '-email';
    em.name = 'email';
    em.type = 'email';
    em.maxLength = 200;
    em.setAttribute('autocomplete', 'email');
    em.setAttribute('inputmode', 'email');
    em.setAttribute('dir', 'ltr');
    em.setAttribute('aria-describedby', id + '-g');
    form.appendChild(le);
    form.appendChild(em);
    var g = el('p', 'sp-fb-guarantee', tr.guarantee);
    g.id = id + '-g';
    form.appendChild(g);

    var ts = el('div', 'sp-fb-ts');
    ts.setAttribute('aria-hidden', 'true');
    form.appendChild(ts);

    var actions = el('div', 'sp-fb-actions');
    var btn = el('button', '', tr.send);
    btn.type = 'submit';
    actions.appendChild(btn);
    if (unitId === 'toc') {
      var close = el('button', 'sp-fb-close', tr.close);
      close.type = 'button';
      close.addEventListener('click', function () {
        var host = d.getElementById('sp-fb-toc-host');
        var trig = d.querySelector('.sp-fb-toc-btn');
        if (host) host.hidden = true;
        if (trig) { trig.setAttribute('aria-expanded', 'false'); trig.focus(); }
      });
      actions.appendChild(close);
    }
    form.appendChild(actions);

    var status = el('p', 'sp-fb-status');
    status.setAttribute('role', 'status');
    status.setAttribute('aria-live', 'polite');
    form.appendChild(status);

    wrap.appendChild(form);
    bindForm(form, unitId);
    if (open) armTurnstile(form);
    return wrap;
  }

  function say(form, text, ok) {
    var st = form.querySelector('.sp-fb-status');
    st.textContent = text || '';
    st.className = 'sp-fb-status' + (text ? (ok ? ' sp-fb-ok' : ' sp-fb-err') : '');
  }

  function armTurnstile(form) {
    if (form.dataset.tsArmed) return;
    form.dataset.tsArmed = '1';
    whenTurnstile(function () { renderWidget(form); });
  }

  function renderWidget(form) {
    if (form._wid != null || !window.turnstile) return;
    var box = form.querySelector('.sp-fb-ts');
    form._wid = window.turnstile.render(box, {
      sitekey: SITEKEY,
      size: 'invisible',
      execution: 'execute',
      appearance: 'interaction-only',
      language: lang,
      callback: function (tok) {
        if (form._pending) { var p = form._pending; form._pending = null; p(tok); }
      },
      'error-callback': function () {
        if (form._pending) { var p = form._pending; form._pending = null; p(''); }
      }
    });
  }

  function tokenFor(form) {
    return new Promise(function (resolve) {
      armTurnstile(form);
      var tries = 0;
      (function go() {
        if (form._wid == null) {
          if (++tries > 100) return resolve('');
          return setTimeout(go, 100);
        }
        form._pending = resolve;
        try {
          window.turnstile.reset(form._wid);
          window.turnstile.execute(form._wid);
        } catch (e) {
          form._pending = null;
          return resolve('');
        }
        setTimeout(function () {
          if (form._pending === resolve) { form._pending = null; resolve(''); }
        }, 15000);
      })();
    });
  }

  function bindForm(form, unitId) {
    var ta = form.querySelector('textarea');
    var em = form.querySelector('input[type=email]');
    function warm() { armTurnstile(form); }
    ta.addEventListener('focus', warm, { once: true });
    ta.addEventListener('pointerdown', warm, { once: true });
    em.addEventListener('focus', warm, { once: true });

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var message = (ta.value || '').trim();
      var email = (em.value || '').trim();
      ta.removeAttribute('aria-invalid');
      em.removeAttribute('aria-invalid');
      if (message.length < 3) { ta.setAttribute('aria-invalid', 'true'); ta.focus(); return say(form, tr.short); }
      if (message.length > 4000) { ta.setAttribute('aria-invalid', 'true'); ta.focus(); return say(form, tr.long); }
      if (email && !EMAIL_RE.test(email)) { em.setAttribute('aria-invalid', 'true'); em.focus(); return say(form, tr.bademail); }

      var btn = form.querySelector('button[type=submit]');
      btn.disabled = true;
      say(form, tr.sending, true);
      tokenFor(form).then(function (tok) {
        if (!tok) throw new Error('ts');
        var body = {
          message: message,
          page_url: window.location.href,
          page_title: document.title,
          lang: lang,
          turnstile_token: tok
        };
        if (email) body.email = email;
        if (unitId) body.unit_id = unitId;
        return fetch(ENDPOINT, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(body)
        }).then(function (r) {
          return r.json().catch(function () { return {}; }).then(function (data) {
            return { status: r.status, data: data };
          });
        });
      }).then(function (res) {
        if (res.status === 200 && res.data && res.data.ok) {
          form.reset();
          say(form, tr.thanks, true);
          return;
        }
        if (res.status === 400 && res.data && res.data.error === 'disrespectful') {
          say(form, tr.rude);
          return;
        }
        if (res.status === 429) {
          say(form, tr.rate);
          return;
        }
        say(form, tr.retry);
      }).catch(function () {
        say(form, tr.retry);
      }).then(function () {
        btn.disabled = false;
      });
    });
  }

  function mountHub() {
    var slot = d.querySelector('[data-sp-feedback="hub"]');
    if (!slot || slot.querySelector('.sp-fb')) return;
    slot.classList.add('sp-fb-hub');
    slot.appendChild(formMarkup(slot.getAttribute('data-unit') || 'hub', true));
  }

  function unitHost(sec) {
    return sec;
  }

  function mountCourse() {
    var toc = d.getElementById('cux-toc');
    var units = d.querySelectorAll('section.crs-unit[id^="u"]');
    if (!units.length && !toc) return;

    units.forEach(function (sec) {
      var id = sec.id;
      if (!/^u\d+$/.test(id) || sec.querySelector('.sp-fb-strip')) return;
      var strip = el('div', 'sp-fb-strip');
      strip.setAttribute('data-pagefind-ignore', 'all');
      var btn = el('button', 'sp-fb-toggle', tr.strip);
      btn.type = 'button';
      btn.setAttribute('aria-expanded', 'false');
      var panel = el('div', 'sp-fb-panel');
      panel.hidden = true;
      panel.id = 'sp-fb-panel-' + id;
      btn.setAttribute('aria-controls', panel.id);
      strip.appendChild(btn);
      strip.appendChild(panel);
      unitHost(sec).appendChild(strip);
      btn.addEventListener('click', function () {
        var open = btn.getAttribute('aria-expanded') !== 'true';
        btn.setAttribute('aria-expanded', open ? 'true' : 'false');
        panel.hidden = !open;
        if (open && !panel.querySelector('.sp-fb')) {
          panel.appendChild(formMarkup(id, true));
          var ta = panel.querySelector('textarea');
          if (ta) ta.focus();
        } else if (open) {
          armTurnstile(panel.querySelector('form'));
        }
      });
    });

    if (toc && !toc.querySelector('.sp-fb-toc')) {
      var box = el('div', 'sp-fb-toc');
      box.setAttribute('data-pagefind-ignore', 'all');
      var tbtn = el('button', 'sp-fb-toc-btn', tr.toc);
      tbtn.type = 'button';
      tbtn.setAttribute('aria-expanded', 'false');
      var host = d.getElementById('sp-fb-toc-host');
      if (!host) {
        host = el('div', 'sp-fb-toc-host');
        host.id = 'sp-fb-toc-host';
        host.hidden = true;
        host.setAttribute('data-pagefind-ignore', 'all');
        (d.getElementById('main') || d.body).appendChild(host);
      }
      tbtn.setAttribute('aria-controls', host.id);
      box.appendChild(tbtn);
      toc.appendChild(box);
      tbtn.addEventListener('click', function () {
        var open = tbtn.getAttribute('aria-expanded') !== 'true';
        tbtn.setAttribute('aria-expanded', open ? 'true' : 'false');
        host.hidden = !open;
        if (!open) return;
        if (!host.querySelector('.sp-fb')) host.appendChild(formMarkup('toc', true));
        else armTurnstile(host.querySelector('form'));
        if (toc.classList.contains('cux-open')) {
          var contents = d.querySelector('.cux-toc-btn');
          if (contents) contents.click();
        }
        host.scrollIntoView({
          block: 'start',
          behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'
        });
        var ta = host.querySelector('textarea');
        if (ta) ta.focus();
      });
    }
  }

  function boot() {
    mountHub();
    if (d.body && d.body.getAttribute('data-sp-feedback') === 'course') mountCourse();
  }

  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
