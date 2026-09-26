/* ============================================================================
   PUT OKO SEBE — dete koje raste i pridružuje se grupi
   Crtani čovečuljak (čika-Gliša) u terakoti: počne malo, u nekoliko skokova raste
   dok ide ka grupi, a na kraju im se pridruži — drže se za ruke, a on ostaje u
   SVOJOJ boji („da odrasta uz druge, a ne odustaje od sebe").
   - vremenska linija se računa iz sata, pa je pauza/ponavljanje jednostavno
   - radi samo dok je element na ekranu; uz „smanji animacije" prikazuje krajnji kadar
   ========================================================================== */
(function () {
  'use strict';

  var host = document.querySelector('[data-grow]');
  if (!host) return;

  var NS = 'http://www.w3.org/2000/svg';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  var GROUND = 122;            // y tla u viewBox-u
  var SPACING = 46;            // razmak figura = 2 × dužina ruke, pa se dlanovi tačno dodiruju
  var GROUP_X = [330, 376, 422, 468];
  var KID_END = 284;
  var T = 19;                  // trajanje jednog kruga u sekundama

  function el(name, attrs, parent) {
    var n = document.createElementNS(NS, name);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(n);
    return n;
  }

  var svg = el('svg', {
    viewBox: '0 0 520 140', role: 'img', 'class': 'grow__svg',
    'aria-label': 'Dete koje raste i pridružuje se grupi, a ostaje svoje boje'
  });
  // tlo
  el('path', { d: 'M8 ' + (GROUND + 2) + 'H512', stroke: 'currentColor', 'stroke-opacity': '.28', 'stroke-width': '2.5', 'stroke-linecap': 'round', 'stroke-dasharray': '2 9', fill: 'none' }, svg);

  // jedna figura: noge i ruke se okreću oko kuka/ramena, pa animacija ide samo kroz uglove
  function figure(color) {
    var root = el('g', { fill: 'none', stroke: color, 'stroke-width': '4.4', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, svg);
    var hipL = el('g', { transform: 'translate(0 -46)' }, root), hipR = el('g', { transform: 'translate(0 -46)' }, root);
    var legL = el('g', {}, hipL), legR = el('g', {}, hipR);
    el('path', { d: 'M0 0V46' }, legL); el('path', { d: 'M0 0V46' }, legR);
    el('path', { d: 'M0 -46V-74' }, root);
    var shL = el('g', { transform: 'translate(0 -70)' }, root), shR = el('g', { transform: 'translate(0 -70)' }, root);
    var armL = el('g', {}, shL), armR = el('g', {}, shR);
    el('path', { d: 'M0 0V23' }, armL); el('path', { d: 'M0 0V23' }, armR);
    el('circle', { cx: 0, cy: -86, r: 11.5 }, root);
    return { root: root, legL: legL, legR: legR, armL: armL, armR: armR };
  }
  function rot(g, deg) { g.setAttribute('transform', 'rotate(' + deg.toFixed(1) + ')'); }
  function place(f, x, y, s, alpha) {
    f.root.setAttribute('transform', 'translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') scale(' + s.toFixed(3) + ')');
    f.root.setAttribute('opacity', alpha.toFixed(2));
  }

  var group = GROUP_X.map(function () { return figure('currentColor'); });
  var kid = figure('#C87258');
  kid.root.setAttribute('class', 'grow__kid');

  // srca koja iskoče kad se pridruži
  var HEART = 'M0 6C-9 -1 -11 -8 -6 -11-3 -13 0 -11 0 -8 0 -11 3 -13 6 -11 11 -8 9 -1 0 6Z';
  var hearts = [0, 1, 2].map(function (i) {
    var g = el('g', { opacity: 0 }, svg);
    el('path', { d: HEART, fill: '#C87258', stroke: 'none' }, g);
    return { g: g, x: KID_END + 23 + i * SPACING * 0.9, delay: i * 0.25 };
  });

  host.appendChild(svg);

  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function ease(p) { return p < .5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2; }
  function easeOut(p) { return 1 - Math.pow(1 - p, 3); }

  // kada je dete gde: šetnja i skokovi rasta
  var SEG = [
    { a: 0.8,  b: 3.6,  x0: 30,  x1: 90,  s0: .38, s1: .38, walk: 1 },
    { a: 3.6,  b: 4.7,  x0: 90,  x1: 90,  s0: .38, s1: .55, grow: 1 },
    { a: 4.7,  b: 7.5,  x0: 90,  x1: 150, s0: .55, s1: .55, walk: 1 },
    { a: 7.5,  b: 8.6,  x0: 150, x1: 150, s0: .55, s1: .78, grow: 1 },
    { a: 8.6,  b: 11.2, x0: 150, x1: 215, s0: .78, s1: .78, walk: 1 },
    { a: 11.2, b: 12.3, x0: 215, x1: 215, s0: .78, s1: 1,   grow: 1 },
    { a: 12.3, b: 13.8, x0: 215, x1: KID_END, s0: 1, s1: 1, walk: 1 }
  ];

  function frame(t) {
    // --- dete
    var x = 30, s = .38, walking = 0, stretch = 0;
    for (var i = 0; i < SEG.length; i++) {
      var g = SEG[i];
      if (t >= g.a && t < g.b) {
        var p = (t - g.a) / (g.b - g.a), e = ease(p);
        x = g.x0 + (g.x1 - g.x0) * e; s = g.s0 + (g.s1 - g.s0) * e;
        walking = g.walk ? 1 : 0; stretch = g.grow ? Math.sin(p * Math.PI) : 0;
        break;
      }
      if (t >= g.b) { x = g.x1; s = g.s1; }
    }
    var alpha = clamp(t / 0.8, 0, 1) * (1 - clamp((t - 17.4) / 0.8, 0, 1));

    // pridruživanje: 0 -> 1 kad stigne, nazad na 0 pri kraju kruga
    var j = easeOut(clamp((t - 13.8) / 0.9, 0, 1)) * (1 - ease(clamp((t - 16.6) / 0.8, 0, 1)));

    var sw = Math.sin(t * 9) * 26 * walking;
    var restL = 12, restR = -12;
    // dok raste, obe ruke se podignu (protegne se), pa se spuste; u hodu se ruke i noge smenjuju
    var armLk = restL + (164 - restL) * stretch - sw * .7;
    var armRk = restR + (-164 - restR) * stretch + sw * .7;
    rot(kid.legL, 8 + sw); rot(kid.legR, -8 - sw);
    // pridružen: leva ruka maše, desna drži prvu figuru iz grupe
    var waveK = 150 + Math.sin(t * 6) * 14;
    rot(kid.armL, armLk * (1 - j) + waveK * j);
    rot(kid.armR, armRk * (1 - j) + (-90) * j);
    var hopK = -Math.abs(Math.sin(t * 9)) * 4 * walking * s - j * Math.max(0, Math.sin((t - 13.8) * 5)) * 3;
    place(kid, x, GROUND + hopK, s, alpha);

    // --- grupa: miruje (blago diše), a kad se dete pridruži svi se uhvate za ruke
    for (var k = 0; k < group.length; k++) {
      var f = group[k];
      var idle = Math.sin(t * 1.6 + k * 1.3) * 2;
      var last = k === group.length - 1;
      rot(f.legL, 7); rot(f.legR, -7);
      rot(f.armL, (restL + idle) * (1 - j) + 90 * j);
      rot(f.armR, (restR - idle) * (1 - j) + (last ? -(150 + Math.sin(t * 6 + 1) * 14) : -90) * j);
      var hop = -Math.max(0, Math.sin((t - 13.9 - k * .08) * 5)) * 3 * j;
      place(f, GROUP_X[k], GROUND + hop, 1, 1);
    }

    // --- srca
    for (var h = 0; h < hearts.length; h++) {
      var ht = t - 13.9 - hearts[h].delay;
      var a = ht > 0 && ht < 2.4 ? Math.sin(ht / 2.4 * Math.PI) : 0;
      hearts[h].g.setAttribute('opacity', a.toFixed(2));
      hearts[h].g.setAttribute('transform', 'translate(' + hearts[h].x.toFixed(1) + ' ' + (GROUND - 118 - Math.max(0, ht) * 9).toFixed(1) + ') scale(' + (.7 + a * .5).toFixed(2) + ')');
    }
  }

  var raf = 0, running = false, t0 = 0, visible = false;
  function loop(now) {
    if (!running) return;
    frame(((now - t0) / 1000) % T);
    raf = requestAnimationFrame(loop);
  }
  function start() {
    if (running || reduce) return;
    running = true; t0 = performance.now(); raf = requestAnimationFrame(loop);
  }
  function stop() { running = false; cancelAnimationFrame(raf); }

  if (reduce) { frame(15.5); return; }   // krajnji kadar: dete je u grupi
  frame(0);

  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { es[0].isIntersecting ? start() : stop(); }, { threshold: 0.25 }).observe(host);
  } else { start(); }
})();
