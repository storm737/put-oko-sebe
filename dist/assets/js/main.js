/* ============================================================================
   PUT OKO SEBE — main.js
   Header, mobilni meni, otkrivanje pri skrolu, ručno crtane oznake, forme.
   ========================================================================== */
(function () {
  'use strict';

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Header: senka kad se skroluje ------------------------------ */
  var header = document.querySelector('.header');
  if (header) {
    var ticking = false;
    var onScroll = function () {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(function () {
        header.classList.toggle('is-stuck', window.scrollY > 8);
        ticking = false;
      });
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* ---------- Mobilni meni ----------------------------------------------- */
  var burger = document.querySelector('.burger');
  var drawer = document.querySelector('.drawer');
  if (burger && drawer) {
    var setMenu = function (open) {
      document.body.classList.toggle('menu-open', open);
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      drawer.setAttribute('aria-hidden', open ? 'false' : 'true');
    };
    burger.addEventListener('click', function () {
      setMenu(!document.body.classList.contains('menu-open'));
    });
    drawer.addEventListener('click', function (e) {
      if (e.target.closest('a')) setMenu(false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && document.body.classList.contains('menu-open')) {
        setMenu(false);
        burger.focus();
      }
    });
    setMenu(false);
  }

  /* ---------- Padajuća grupa u meniju ------------------------------------ */
  document.querySelectorAll('.nav__group').forEach(function (group) {
    var btn = group.querySelector('.nav__btn');
    var menu = group.querySelector('.nav__menu');
    if (!btn || !menu) return;

    var open = function (state) {
      group.classList.toggle('is-open', state);
      btn.setAttribute('aria-expanded', state ? 'true' : 'false');
    };

    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      open(!group.classList.contains('is-open'));
    });

    // na mišu se otvara i prelaskom, na dodiru samo klikom
    if (window.matchMedia('(hover: hover)').matches) {
      group.addEventListener('mouseenter', function () { open(true); });
      group.addEventListener('mouseleave', function () { open(false); });
    }

    // zatvori na Escape, na klik izvan i kada fokus napusti grupu
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && group.classList.contains('is-open')) { open(false); btn.focus(); }
    });
    document.addEventListener('click', function (e) {
      if (!group.contains(e.target)) open(false);
    });
    group.addEventListener('focusout', function (e) {
      if (!group.contains(e.relatedTarget)) open(false);
    });
    // strelica nadole otvara i skače na prvu stavku
    btn.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') {
        e.preventDefault();
        open(true);
        var first = menu.querySelector('a');
        if (first) first.focus();
      }
    });
  });

  /* ---------- Otkrivanje pri skrolu -------------------------------------- */
  var revealables = document.querySelectorAll('.reveal');
  if (revealables.length) {
    if (reduce || !('IntersectionObserver' in window)) {
      revealables.forEach(function (el) { el.classList.add('is-in'); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) {
            en.target.classList.add('is-in');
            io.unobserve(en.target);
          }
        });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
      revealables.forEach(function (el) { io.observe(el); });
    }
  }

  /* ---------- Ručno crtane oznake (podvlačenje / krug) -------------------- */
  function squigglePath() {
    // blaga nepravilnost da izgleda kao potez markerom
    var w = 300, y = 18;
    var d = 'M4 ' + (y + rnd(2)) +
            ' C ' + (w * 0.22) + ' ' + (y - 8 + rnd(3)) +
            ', ' + (w * 0.38) + ' ' + (y + 7 + rnd(3)) +
            ', ' + (w * 0.56) + ' ' + (y + rnd(3)) +
            ' S ' + (w * 0.84) + ' ' + (y - 7 + rnd(3)) +
            ', ' + (w - 4) + ' ' + (y + 1 + rnd(2));
    return { d: d, vb: '0 0 ' + w + ' 36' };
  }
  function circlePath() {
    var w = 300, h = 120, cx = w / 2, cy = h / 2, rx = w / 2 - 8, ry = h / 2 - 8;
    // otvoren ovalni potez koji se malo preklapa, kao markerom
    var d = 'M ' + (cx + rx * 0.72) + ' ' + (cy - ry * 0.68) +
            ' C ' + (cx - rx * 0.30) + ' ' + (cy - ry * 1.16) +
            ', ' + (cx - rx * 1.18) + ' ' + (cy - ry * 0.42) +
            ', ' + (cx - rx * 0.96) + ' ' + (cy + ry * 0.24) +
            ' C ' + (cx - rx * 0.76) + ' ' + (cy + ry * 1.08) +
            ', ' + (cx + rx * 0.62) + ' ' + (cy + ry * 1.14) +
            ', ' + (cx + rx * 0.98) + ' ' + (cy + ry * 0.30) +
            ' C ' + (cx + rx * 1.14) + ' ' + (cy - ry * 0.40) +
            ', ' + (cx + rx * 0.44) + ' ' + (cy - ry * 1.02) +
            ', ' + (cx - rx * 0.36) + ' ' + (cy - ry * 0.86);
    return { d: d, vb: '0 0 ' + w + ' ' + h };
  }
  function rnd(n) { return (Math.random() * 2 - 1) * n; }

  function drawMark(el, maker) {
    if (el.querySelector('svg')) return;
    var spec = maker();
    var ns = 'http://www.w3.org/2000/svg';
    var svg = document.createElementNS(ns, 'svg');
    svg.setAttribute('viewBox', spec.vb);
    svg.setAttribute('preserveAspectRatio', 'none');
    svg.setAttribute('aria-hidden', 'true');
    svg.setAttribute('focusable', 'false');
    var p = document.createElementNS(ns, 'path');
    p.setAttribute('d', spec.d);
    svg.appendChild(p);
    el.appendChild(svg);
    var len = Math.ceil(p.getTotalLength()) + 4;
    el.style.setProperty('--len', len);
  }

  document.querySelectorAll('.squiggle').forEach(function (el) { drawMark(el, squigglePath); });
  document.querySelectorAll('.circled').forEach(function (el) { drawMark(el, circlePath); });

  // Kada se tekst prelomi u vise redova, podvlacenje prati samo poslednji red.
  function placeSquiggles() {
    document.querySelectorAll('.squiggle').forEach(function (el) {
      var svg = el.querySelector('svg');
      if (!svg) return;
      var rects = el.getClientRects();
      if (rects.length < 2) { svg.style.left = ''; svg.style.width = ''; return; }
      var er = el.getBoundingClientRect();
      var last = rects[rects.length - 1];
      svg.style.left = (last.left - er.left) + 'px';
      svg.style.width = last.width + 'px';
    });
  }
  placeSquiggles();
  if (document.fonts && document.fonts.ready) { document.fonts.ready.then(placeSquiggles); }
  var rt;
  window.addEventListener('resize', function () {
    clearTimeout(rt);
    rt = setTimeout(placeSquiggles, 150);
  }, { passive: true });

  // oznake koje nisu unutar .reveal bloka animiraj sopstvenim posmatračem
  var marks = [].slice.call(document.querySelectorAll('.squiggle, .circled'))
    .filter(function (el) { return !el.closest('.reveal'); });
  if (marks.length) {
    if (reduce || !('IntersectionObserver' in window)) {
      marks.forEach(function (el) { el.classList.add('is-in'); });
    } else {
      var io2 = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) { en.target.classList.add('is-in'); io2.unobserve(en.target); }
        });
      }, { threshold: 0.4 });
      marks.forEach(function (el) { io2.observe(el); });
    }
  }

  /* ---------- Kvačice se upisuju jedna po jedna ------------------------- */
  var NS = 'http://www.w3.org/2000/svg';

  document.querySelectorAll('.check').forEach(function (list) {
    var items = [].slice.call(list.children).filter(function (el) { return el.tagName === 'LI'; });
    if (!items.length) return;

    // duži spisak tikuje brže da celina ne traje predugo
    var step = Math.max(90, Math.min(240, Math.round(1700 / items.length)));
    list.style.setProperty('--tick-step', step + 'ms');

    items.forEach(function (li, i) {
      li.style.setProperty('--i', i);
      if (li.querySelector('.check-tick')) return;
      var svg = document.createElementNS(NS, 'svg');
      svg.setAttribute('class', 'check-tick');
      svg.setAttribute('viewBox', '0 0 20 20');
      svg.setAttribute('aria-hidden', 'true');
      svg.setAttribute('focusable', 'false');
      var path = document.createElementNS(NS, 'path');
      path.setAttribute('d', 'M5.5 10.4l3 3 6-6.4');
      svg.appendChild(path);
      li.appendChild(svg);
      li.style.setProperty('--tick-len', Math.ceil(path.getTotalLength()) + 1);
    });
    list.classList.add('js-tick');

    if (reduce || !('IntersectionObserver' in window)) { list.classList.add('is-ticking'); return; }

    var io3 = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        io3.unobserve(en.target);
        en.target.classList.add('is-ticking');
      });
    }, { threshold: 0.2, rootMargin: '0px 0px -5% 0px' });
    io3.observe(list);
  });

  /* ---------- Traka tema: udvostruči sadržaj za beskonačan tok ----------- */
  var track = document.querySelector('.ticker__track');
  if (track) {
    var group = track.querySelector('.ticker__group');
    if (group && track.children.length === 1) {
      var clone = group.cloneNode(true);
      clone.setAttribute('aria-hidden', 'true');
      track.appendChild(clone);
    }
  }

  /* ---------- Forme: Netlify Forms (slanje bez otvaranja mejl programa) ------ */
  /* Netlify pri objavi nalazi <form data-netlify> u HTML-u; ovde se isti podaci šalju
     u pozadini (POST na "/"), a posetilac ostaje na strani i vidi potvrdu.
     Primalac se podešava u Netlify panelu (Forms > Notifications), ne u kodu. */
  var FALLBACK_MAIL = 'putokosebeprijava@gmail.com';

  /* Web3Forms (radi bez Netlify-jevog „Form detection“): besplatan pristupni ključ se dobija na web3forms.com
     unosom adrese primaoca (putokosebeprijava@gmail.com); ključ je JAVAN po dizajnu i sme da stoji u kodu.
     Dok je prazan, koristi se samo Netlify Forms. Kad se upiše, forma prvo šalje ovde, a Netlify je rezerva. */
  var WEB3FORMS_KEY = '';

  function encode(form) {
    var pairs = [];
    [].slice.call(form.elements).forEach(function (el) {
      if (!el.name || el.disabled || el.type === 'submit' || el.type === 'button') return;
      if ((el.type === 'checkbox' || el.type === 'radio') && !el.checked) return;
      pairs.push(encodeURIComponent(el.name) + '=' + encodeURIComponent(el.value));
    });
    return pairs.join('&');
  }

  /* Dijagnostika: tačan status i odgovor servera idu u konzolu (DevTools > Console). */
  function logFail(form, url, res, bodyText, err) {
    if (!window.console || !console.error) return;
    console.error('[forma "' + (form.getAttribute('name') || '?') + '"] slanje nije uspelo', {
      url: url,
      status: res ? res.status : null,
      statusText: res ? res.statusText : null,
      redirected: res ? res.redirected : null,
      responseUrl: res ? res.url : null,
      body: bodyText ? bodyText.slice(0, 400) : null,
      error: err ? String(err) : null,
      hint: res && res.status === 404
        ? 'Netlify ne prepoznaje formu: Site configuration > Forms > uključiti Form detection, pa ponovo objaviti dist.'
        : (res && res.status >= 500 ? 'Greška na Netlify strani; probati kasnije.' : undefined)
    });
  }

  /* Ako ništa ne uspe, poruka se ne gubi: nudi se mejl sa već popunjenim tekstom (klik je izbor posetioca). */
  function mailtoFallback(form) {
    var lines = [];
    [].slice.call(form.elements).forEach(function (el) {
      if (!el.name || el.type === 'hidden' || el.type === 'submit' || el.type === 'button' || el.name === 'bot-field') return;
      var v = (el.value || '').trim();
      if (v) lines.push(el.name + ': ' + v);
    });
    var subj = (form.querySelector('input[name="subject"]') || {}).value || 'Upit sa sajta';
    return 'mailto:' + FALLBACK_MAIL + '?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(lines.join('\n'));
  }

  /* Pokušaj slanja na jednu adresu; vraća {ok, res, text} ili baca grešku mreže. */
  function post(url, body) {
    return fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded', 'Accept': 'text/html,application/json,*/*' },
      body: body
    }).then(function (res) {
      return res.text().catch(function () { return ''; }).then(function (text) {
        return { ok: res.ok, res: res, text: text };
      });
    });
  }

  /* Web3Forms: JSON POST; polja se šalju pod svojim nazivima, "Email" postaje reply-to. */
  function sendWeb3(form) {
    var data = { access_key: WEB3FORMS_KEY, from_name: 'Sajt Put oko sebe', botcheck: '' };
    [].slice.call(form.elements).forEach(function (el) {
      if (!el.name || el.disabled || el.type === 'submit' || el.type === 'button') return;
      if (el.name === 'form-name' || el.name === 'bot-field') return;
      var v = (el.value || '').trim();
      if (!v) return;
      if (el.name === 'subject') data.subject = v;
      else if (el.name.toLowerCase() === 'email') data.email = v;
      else data[el.name] = v;
    });
    var hp = form.querySelector('input[name="bot-field"]');
    if (hp && hp.value) return Promise.resolve({ ok: true, res: null, text: 'honeypot' });   // bot: tiho odbaci
    return fetch('https://api.web3forms.com/submit', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body: JSON.stringify(data)
    }).then(function (res) {
      return res.text().catch(function () { return ''; }).then(function (text) {
        var ok = res.ok;
        try { ok = ok && JSON.parse(text).success !== false; } catch (e) {}
        return { ok: ok, res: res, text: text };
      });
    });
  }

  document.querySelectorAll('form[data-ajax]').forEach(function (form) {
    var msg = form.querySelector('.form__msg');
    var btn = form.querySelector('button[type="submit"]');

    function show(html, isError) {
      if (!msg) return;
      msg.innerHTML = html;
      msg.classList.toggle('is-error', !!isError);
      msg.hidden = false;
    }

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (typeof form.reportValidity === 'function' && !form.reportValidity()) return;

      var label = btn ? btn.innerHTML : '';
      if (btn) { btn.disabled = true; btn.textContent = 'Šaljem…'; }
      if (msg) msg.hidden = true;

      var body = encode(form);
      // Netlify prima POST na "/" i na adresu same strane; ako prva ne uspe, pokušava se druga.
      var targets = ['/'];
      var here = window.location.pathname.replace(/\/+$/, '');
      if (here && targets.indexOf(here) < 0) targets.push(here);

      // Lanac pokušaja: [Web3Forms ako je ključ upisan] -> Netlify "/" -> Netlify adresa strane
      var steps = [];
      if (WEB3FORMS_KEY) steps.push({ name: 'web3forms', run: function () { return sendWeb3(form); } });
      targets.forEach(function (t) { steps.push({ name: 'netlify ' + t, run: function () { return post(t, body); } }); });

      var attempt = function (i) {
        var st = steps[i];
        return st.run().then(function (r) {
          if (r.ok) return true;
          logFail(form, st.name, r.res, r.text, null);
          return i + 1 < steps.length ? attempt(i + 1) : false;
        }, function (err) {
          logFail(form, st.name, null, '', err);
          return i + 1 < steps.length ? attempt(i + 1) : false;
        });
      };

      attempt(0).then(function (sent) {
        if (sent) {
          show(form.getAttribute('data-success') || 'Hvala, poruka je poslata. Javiću vam se u najkraćem roku.', false);
          form.reset();
        } else {
          show('Nešto nije uspelo i poruka nije poslata. Pokušajte ponovo, ili je pošaljite mejlom — ' +
            '<a href="' + mailtoFallback(form) + '">otvori mejl sa već popunjenom porukom</a> (' + FALLBACK_MAIL + ').', true);
        }
      }).then(function () {
        if (btn) { btn.disabled = false; btn.innerHTML = label; }
      });
    });
  });

  /* ---------- Godina u podnožju ------------------------------------------ */
  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });
})();
