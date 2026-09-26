/* ============================================================================
   PUT OKO SEBE — Putokaz
   Interaktivni upitnik: 4 pitanja, rezultat odmah na stranici, bez mejla.
   ========================================================================== */
(function () {
  'use strict';

  var root = document.getElementById('putokaz');
  if (!root) return;

  /* ---------- Pitanja ----------------------------------------------------- */
  var QUESTIONS = [
    {
      q: 'Za koga trenutno tražite podršku?',
      a: [
        { k: 'A', t: 'Za dete do 10 godina', who: 'dete' },
        { k: 'B', t: 'Za dete ili tinejdžera od 11 do 18 godina', who: 'tinejdzer' },
        { k: 'C', t: 'Za sebe / mladu osobu (do 25 godina)', who: 'sebe' }
      ]
    },
    {
      q: 'Šta vas je najviše dovelo ovde?',
      a: [
        { k: 'A', t: 'Desila se jedna konkretna situacija i ne znam kako da reagujem.', w: { sos: 1 } },
        { k: 'B', t: 'Primećujem nešto što traje i volela bih da dobije individualnu podršku.', w: { ind: 1 } },
        { k: 'C', t: 'Želim da razvija veštine, upozna sebe i radi na odnosima zajedno sa vršnjacima.', w: { grp: 1 } },
        { k: 'D', t: 'Nemamo neki veliki problem — samo želim da kod kuće otvorimo više važnih razgovora.', w: { kar: 1 } }
      ]
    },
    {
      q: 'Koliko dugo je ovo tema kod vas?',
      a: [
        { k: 'A', t: 'U pitanju je jedna konkretna situacija koja se dogodila skoro.', w: { sos: 1 } },
        { k: 'B', t: 'Primećujem je već neko vreme ili se ponavlja.', w: { ind: 1 } },
        { k: 'C', t: 'Ne postoji konkretan problem — više me zanima razvoj i prevencija.', w: { grp: 0.5, kar: 0.5 } }
      ]
    },
    {
      q: 'Kada biste mogli da birate, šta biste sada najviše voleli da dobijete?',
      a: [
        { k: 'A', t: 'Konkretno usmerenje: „Šta da uradim sada?“', w: { sos: 1 } },
        { k: 'B', t: 'Prostor jedan na jedan prilagođen baš toj osobi i onome kroz šta prolazi.', w: { ind: 1 } },
        { k: 'C', t: 'Rad, vežbanje i povezivanje sa malom grupom vršnjaka.', w: { grp: 1 } },
        { k: 'D', t: 'Nešto što možemo sami da koristimo kod kuće i kroz šta ćemo se bolje upoznati.', w: { kar: 1 } }
      ]
    }
  ];

  /* ---------- Rezultati --------------------------------------------------- */
  var R = {
    sos: {
      tag: 'SOS za roditelje',
      title: 'Izgleda da vam je trenutno najpotrebniji konkretan odgovor na konkretnu situaciju.',
      body: [
        'Po vašim odgovorima, možda vam najviše odgovara <strong>SOS za roditelje</strong>.',
        'Ne morate odmah ulaziti u duži proces ako je pred vama jedna konkretna roditeljska dilema. Opišete mi situaciju i pitanje, a ja vam šaljem glasovni odgovor do 15 minuta sa konkretnim smernicama. Nakon toga možete postaviti jedno dodatno pitanje.'
      ],
      cta: { href: 'sos-za-roditelje.html', label: 'Pogledaj kako funkcioniše SOS' },
      mini: 'Jedno konkretno pitanje, glasovni odgovor do 15 minuta i smernice šta dalje.'
    },
    ind: {
      tag: 'Individualni rad',
      title: 'Možda ovoj temi treba malo više prostora.',
      body: [
        'Po vašim odgovorima, <strong>individualni rad</strong> bi mogao da bude odgovarajući sledeći korak.',
        'Ne deluje da tražite odgovor samo na jednu situaciju, već prostor da se određenoj temi posvetimo kroz kontinuitet i rad prilagođen baš toj osobi.'
      ],
      cta: { href: 'individualni-rad.html', label: 'Pogledaj kako izgleda individualni rad' },
      mini: 'Online susreti jedan na jedan, prilagođeni uzrastu, tempu i temperamentu deteta.'
    },
    grp: {
      tag: 'Grupni program',
      title: 'Neke stvari najlepše učimo upravo među drugima.',
      body: [
        'Po vašim odgovorima, možda bi odgovarao <strong>grupni rad</strong> — prostor u kojem dete ili tinejdžer kroz aktivnosti, razgovor i odnos sa vršnjacima razvija emocije, komunikaciju, granice, samopouzdanje i kritičko mišljenje.'
      ],
      cta: { href: 'grupni-programi.html', label: 'Pogledaj aktuelne grupne programe' },
      extra: '<p style="margin-top:.8rem"><strong>Trenutno aktuelno:</strong> <a href="domina.html" style="color:var(--butter-2)">DOMINA →</a></p>',
      mini: 'Male online grupe vršnjaka, do osmoro dece, interaktivan rad umesto predavanja.'
    },
    kar: {
      tag: 'Veliki i Mali razgovori',
      title: 'Možda vam trenutno savetovanje uopšte nije potrebno. I to je sasvim u redu.',
      body: [
        'Ako nema konkretnog problema koji zahteva kontinuirani rad, ali želite da se više povezujete, razgovarate i upoznajete svet svog deteta, pogledajte <strong>Male i Velike razgovore</strong>.',
        'Kartice su napravljene upravo da pokrenu one razgovore do kojih u svakodnevnoj gužvi nekada ni ne stignemo.'
      ],
      cta: { href: 'veliki-mali-razgovori.html', label: 'Pogledaj Male i Velike razgovore' },
      mini: 'Kartice sa pitanjima koje otvaraju teme o kojima inače ne biste spontano pričali.'
    },
    sebe: {
      tag: 'Individualni rad sa mladima',
      title: 'Kada tražite prostor za sebe, ima smisla da bude baš vaš.',
      body: [
        'Po vašim odgovorima, najviše bi vam odgovarao <strong>individualni rad sa mladima</strong> — online susreti jedan na jedan, bez grupe i bez publike.',
        'Teme mogu biti samopouzdanje, anksioznost i brige, odnosi, granice, donošenje odluka, motivacija, trema, perfekcionizam, životne promene, fakultet, posao i pronalaženje sopstvenog pravca.'
      ],
      cta: { href: 'individualni-rad.html#mladi', label: 'Pogledaj individualni rad sa mladima' },
      mini: 'Online susreti jedan na jedan za mlade do 25 godina.'
    }
  };

  var LABEL = { sos: 'SOS za roditelje', ind: 'Individualni rad', grp: 'Grupni program', kar: 'Veliki i Mali razgovori' };
  var HREF = { sos: 'sos-za-roditelje.html', ind: 'individualni-rad.html', grp: 'grupni-programi.html', kar: 'veliki-mali-razgovori.html' };

  var DISCLAIMER =
    '<div class="result__foot">Ovaj upitnik služi samo kao putokaz i ne predstavlja psihološku procenu ili dijagnostički alat. ' +
    'Ako i dalje niste sigurni koji oblik podrške vam odgovara, <a href="kontakt.html">možete mi poslati upit</a>.</div>';

  /* ---------- Stanje ------------------------------------------------------ */
  var answers = [];
  var step = 0;

  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;'); }

  function progress() {
    var html = '<div class="quiz__progress" aria-hidden="true">';
    for (var i = 0; i < QUESTIONS.length; i++) {
      var cls = i < step ? ' is-done' : (i === step ? ' is-now' : '');
      html += '<span class="quiz__step' + cls + '"></span>';
    }
    html += '<span class="quiz__count">' + Math.min(step + 1, QUESTIONS.length) + ' / ' + QUESTIONS.length + '</span></div>';
    return html;
  }

  function renderQuestion() {
    var Q = QUESTIONS[step];
    var html = progress();
    html += '<h3 class="quiz__q" id="putokaz-q">' + esc(Q.q) + '</h3>';
    html += '<div class="quiz__opts" role="group" aria-labelledby="putokaz-q">';
    Q.a.forEach(function (o, i) {
      html += '<button type="button" class="opt" data-i="' + i + '">' +
              '<span class="opt__k" aria-hidden="true">' + o.k + '</span>' +
              '<span>' + esc(o.t) + '</span></button>';
    });
    html += '</div>';
    html += '<div class="quiz__nav">' +
            '<button type="button" class="quiz__back"' + (step === 0 ? ' hidden' : '') + '>← Nazad</button>' +
            '</div>';

    root.innerHTML = html;
    replay();

    root.querySelectorAll('.opt').forEach(function (btn) {
      btn.addEventListener('click', function () {
        answers[step] = QUESTIONS[step].a[+btn.dataset.i];
        step++;
        if (step < QUESTIONS.length) { renderQuestion(); focusHeading(); }
        else { renderResult(); }
      });
    });
    var back = root.querySelector('.quiz__back');
    if (back) back.addEventListener('click', function () {
      if (step > 0) { step--; renderQuestion(); focusHeading(); }
    });
  }

  function focusHeading() {
    var h = root.querySelector('.quiz__q, .result__title');
    if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
  }

  function tally() {
    var s = { sos: 0, ind: 0, grp: 0, kar: 0 };
    for (var i = 1; i < answers.length; i++) {
      var w = answers[i] && answers[i].w;
      if (!w) continue;
      for (var k in w) { if (Object.prototype.hasOwnProperty.call(w, k)) s[k] += w[k]; }
    }
    return s;
  }

  function renderResult() {
    var who = answers[0] ? answers[0].who : 'dete';
    var s = tally();
    var html = '';

    // Filter: za sebe / mladu osobu -> dečji grupni program i dečje kartice nisu primereni
    if (who === 'sebe') {
      // SOS je usluga za roditelje, grupni program i kartice su za decu
      html = single(R.sebe);
      paint(html);
      return;
    }

    var keys = Object.keys(s).sort(function (a, b) { return s[b] - s[a]; });
    var top = keys[0], second = keys[1];
    var tie = s[top] > 0 && s[top] === s[second];

    if (tie) {
      html = combo(top, second, who);
    } else {
      html = single(R[top], who);
    }
    paint(html);
  }

  function ageNote(who, key) {
    if (key === 'grp' && who === 'tinejdzer') {
      return '<p class="tiny" style="margin-top:.7rem">Napomena: aktuelni grupni program <strong>DOMINA</strong> namenjen je uzrastu 8–14 godina (2–8. razred). Ako je tinejdžer stariji, javite mi se — predložiću odgovarajući oblik rada.</p>';
    }
    if (key === 'kar') {
      return '<p class="tiny" style="margin-top:.7rem">Postoje dve verzije kartica: ' +
        (who === 'tinejdzer' ? '<strong>Veliki razgovori</strong> (tinejdžeri i stariji) i Mali razgovori (4–9 godina).' : '<strong>Mali razgovori</strong> (4–9 godina) i Veliki razgovori (tinejdžeri i stariji).') + '</p>';
    }
    return '';
  }

  function single(r, who) {
    var key = Object.keys(R).filter(function (k) { return R[k] === r; })[0];
    var h = '<div class="quiz__result">';
    h += '<span class="result__tag">Vaš putokaz · ' + esc(r.tag) + '</span>';
    h += '<h3 class="result__title">' + esc(r.title) + '</h3>';
    h += '<div class="result__body">';
    r.body.forEach(function (p) { h += '<p>' + p + '</p>'; });
    if (r.extra) h += r.extra;
    if (who) h += ageNote(who, key);
    h += '</div>';
    h += '<div class="result__cta">' +
         '<a class="btn btn--warm" href="' + r.cta.href + '">' + esc(r.cta.label) + ' <span class="arr">→</span></a>' +
         '<button type="button" class="btn btn--outline-light" data-restart>Uradi upitnik ponovo</button>' +
         '</div>';
    h += DISCLAIMER + '</div>';
    return h;
  }

  function combo(a, b, who) {
    var h = '<div class="quiz__result">';
    h += '<span class="result__tag">Vaš putokaz · dve opcije</span>';
    h += '<h3 class="result__title">Izgleda da se nalazite negde između dva puta.</h3>';
    h += '<div class="result__body"><p>Na osnovu vaših odgovora, dve opcije bi mogle da imaju smisla:</p></div>';
    h += '<div class="result__two">';
    [a, b].forEach(function (k) {
      h += '<div class="result__mini"><h4>' + esc(LABEL[k]) + '</h4><p>' + esc(R[k].mini) + '</p>' +
           '<p style="margin-top:.7rem"><a class="link" href="' + HREF[k] + '">Saznaj više <span class="arr">→</span></a></p></div>';
    });
    h += '</div>';
    h += ageNote(who, a) + ageNote(who, b);
    h += '<div class="result__cta">' +
         '<a class="btn btn--warm" href="kontakt.html">Uporedi ove dve opcije sa mnom <span class="arr">→</span></a>' +
         '<button type="button" class="btn btn--outline-light" data-restart>Uradi upitnik ponovo</button>' +
         '</div>';
    h += DISCLAIMER + '</div>';
    return h;
  }

  function replay() {
    root.classList.remove('fade-swap');
    void root.offsetWidth;
    root.classList.add('fade-swap');
  }

  function paint(html) {
    root.innerHTML = html;
    replay();
    var rs = root.querySelector('[data-restart]');
    if (rs) rs.addEventListener('click', function () { answers = []; step = 0; renderQuestion(); focusHeading(); });
    focusHeading();
  }

  root.setAttribute('aria-live', 'polite');
  renderQuestion();
})();
