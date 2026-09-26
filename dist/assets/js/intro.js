/* ============================================================================
   PUT OKO SEBE — uvodna animacija
   Faze:  0.0–1.2s brojač  ·  1.2–2.4s otvaranje zavesa  ·  2.4–3.2s sklapanje
          u hero  ·  2.8–3.5s navigacija i tekst red po red
   Pokreće se samo ako je <head> skripta postavila html.intro-on (prva poseta
   u sesiji, uključene animacije, JS radi).
   ========================================================================== */
(function () {
  'use strict';

  var root = document.documentElement;
  var intro = document.getElementById('intro');

  // Intro se ne pušta (povratak u istoj sesiji ili „smanji animacije") —
  // skloni i sam overlay iz DOM-a da ne visi kao mrtav markup.
  if (!root.classList.contains('intro-on')) {
    if (intro) intro.remove();
    return;
  }

  var hero = document.querySelector('.hero');
  if (!intro || !hero) { root.classList.remove('intro-on'); return; }

  /* ---------- Trajanja ---------------------------------------------------- */
  /* Na telefonu je ceo niz kraći — učitavanje je sporije, a strpljenje manje. */
  var small = window.matchMedia('(max-width: 700px)').matches;
  var T = small
    ? { load: 900,  open:  900, settle: 640, nav: 2100, text: 2250 }
    : { load: 1200, open: 1200, settle: 800, nav: 2800, text: 2950 };

  root.style.setProperty('--intro-open', T.open + 'ms');
  root.style.setProperty('--intro-settle', T.settle + 'ms');

  /* ---------- Deljenje teksta na reči, pa grupisanje u redove ------------- */
  /* Reči ostaju unutar svojih roditelja, pa .hi i .squiggle i dalje rade.    */
  function splitWords(el) {
    var walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null);
    var nodes = [], n;
    while ((n = walker.nextNode())) { if (n.nodeValue.trim()) nodes.push(n); }

    var words = [];
    nodes.forEach(function (node) {
      var frag = document.createDocumentFragment();
      node.nodeValue.split(/(\s+)/).forEach(function (part) {
        if (!part) return;
        if (!part.trim()) { frag.appendChild(document.createTextNode(part)); return; }
        var outer = document.createElement('span');
        outer.className = 'w';
        var inner = document.createElement('span');
        inner.className = 'w__i';
        inner.textContent = part;
        outer.appendChild(inner);
        frag.appendChild(outer);
        words.push(outer);
      });
      node.parentNode.replaceChild(frag, node);
    });

    // Reči sa istom gornjom ivicom su isti red -> isto kašnjenje.
    var lines = [], last = null, idx = -1;
    words.forEach(function (w) {
      var top = Math.round(w.getBoundingClientRect().top);
      if (last === null || Math.abs(top - last) > 4) { idx++; last = top; }
      w.style.setProperty('--l', idx);
      lines.push(idx);
    });
    return idx + 1;
  }

  var lineCount = 0;
  document.querySelectorAll('[data-intro-split]').forEach(function (el, i) {
    var n = splitWords(el);
    // Drugi blok (uvodni pasus) kreće tek pošto naslov prođe.
    if (i > 0) {
      el.querySelectorAll('.w').forEach(function (w) {
        w.style.setProperty('--wd', (lineCount * 90 + 120) + 'ms');
      });
    }
    lineCount += n;
  });

  /* ---------- Brojač 0–100 ------------------------------------------------ */
  var num = document.getElementById('intro-num');
  var fill = intro.querySelector('.intro__meter-fill');
  var t0 = performance.now();

  function tick(now) {
    var p = Math.min(1, (now - t0) / T.load);
    var eased = 1 - Math.pow(1 - p, 3);          // brže na početku, smiruje se
    if (num) num.textContent = Math.round(eased * 100);
    if (fill) fill.style.transform = 'scaleX(' + eased + ')';
    if (p < 1) requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);

  /* ---------- FLIP: paneli krenu ka svojim kadrovima u herou -------------- */
  function aimPanels() {
    intro.querySelectorAll('.intro__panel').forEach(function (panel) {
      var target = hero.querySelector('[data-flip-target="' + panel.dataset.flip + '"]');
      // Panel bez para u herou (leva zavesa) nema kuda — njega CSS zatvara nagore.
      if (!target) return;
      var a = panel.getBoundingClientRect();
      var b = target.getBoundingClientRect();
      if (!a.width || !b.width) return;
      // Ravnomerno skaliranje po širini — visina se razlikuje, ali panel se u
      // istom trenutku gasi, pa se razlika ne vidi.
      var k = b.width / a.width;
      var dx = (b.left + b.width / 2) - (a.left + a.width / 2);
      var dy = (b.top + b.height / 2) - (a.top + a.height / 2);
      panel.style.transform = 'translate3d(' + dx + 'px,' + dy + 'px,0) scale(' + k + ')';
    });
  }

  /* ---------- Vremenska osa ---------------------------------------------- */
  var timers = [];
  var done = false;
  function at(ms, fn) { timers.push(setTimeout(fn, ms)); }

  /* Jedini izlaz iz introa — i za normalan kraj i za preskakanje.
     Čuva se `done` da sigurnosni tajmer ne bi ponovio posao. */
  function finish(skipped) {
    if (done) return;
    done = true;
    timers.forEach(clearTimeout);
    try { sessionStorage.setItem('intro_shown', '1'); } catch (e) {}

    root.classList.add('hero-in', 'nav-in', 'text-in');
    showMarks();
    intro.classList.add('is-done');
    root.classList.remove('intro-on');           // otključava skrol

    setTimeout(function () {
      if (intro.parentNode) intro.remove();
      // maske su odradile svoje — skini ih da ne diraju kasniji prelom teksta
      document.querySelectorAll('.w').forEach(function (w) {
        w.style.removeProperty('--l');
        w.style.removeProperty('--wd');
      });
      // javi main.js-u da premeri podvlačenje pošto je tekst sad na mestu
      window.dispatchEvent(new Event('resize'));
    }, skipped ? 260 : 900);
  }

  // Faza 2 — zavese se otvaraju odozdo nagore
  at(T.load, function () { intro.classList.add('is-open'); });

  // Faza 3 — paneli sedaju u hero, hero se otkriva ispod njih
  at(T.load + T.open, function () {
    aimPanels();
    // sledeći frejm, da brauzer upamti početni transform pre prelaza
    requestAnimationFrame(function () {
      intro.classList.add('is-settling');
      root.classList.add('hero-in');
    });
  });

  // Faza 4 — navigacija, pa tekst red po red
  at(T.nav, function () { root.classList.add('nav-in'); });
  at(T.text, function () {
    root.classList.add('text-in');
    showMarks();
  });

  /* Ručno crtane oznake u herou inače čeka IntersectionObserver iz main.js.
     Dok intro traje one su već u vidnom polju, pa ih pokrećemo sami — i to
     tek pošto tekst izroni, da se linija ne crta ispod nevidljivih reči. */
  function showMarks() {
    hero.querySelectorAll('.squiggle, .circled').forEach(function (el) {
      el.classList.add('is-in');
    });
  }

  // Kraj
  at(T.load + T.open + T.settle, function () { finish(false); });

  // Sigurnosna kočnica: ako nešto zapne, stranica se ipak otključa.
  setTimeout(function () { finish(true); }, T.text + 2500);

  // Preskakanje na klik ili taster
  intro.addEventListener('click', function () { finish(true); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' || e.key === 'Enter' || e.key === ' ') finish(true);
  });
})();
