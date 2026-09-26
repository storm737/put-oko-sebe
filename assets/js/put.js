/* ============================================================================
   PUT OKO SEBE — put u pozadini („Nastala je kao put.")
   U sekciji sa atributom data-path u pozadini se iscrta vijugav put; kada se
   crta, po njemu ide tačka, a na putu su četiri stanice (četiri modula) koje se
   redom „upale" kad ih tačka prođe. Posle pauze put izbledi i sve počinje iznova.
   - stoji iza sadržaja (z-index:-1), ne hvata klikove, providan da tekst ostane čitljiv
   - radi samo dok je sekcija na ekranu; uz „smanji animacije" prikazuje gotov put
   ========================================================================== */
(function () {
  'use strict';

  var host = document.querySelector('[data-path]');
  if (!host) return;

  var NS = 'http://www.w3.org/2000/svg';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  var CYCLE = 15;                 // sekundi
  var DRAW = 9;                   // toliko traje crtanje puta
  var STOPS = [0.2, 0.44, 0.68, 0.93];   // gde su četiri stanice (udeo dužine)

  function el(name, attrs, parent) {
    var n = document.createElementNS(NS, name);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(n);
    return n;
  }

  var layer = document.createElement('div');
  layer.className = 'trail';
  layer.setAttribute('aria-hidden', 'true');
  host.insertBefore(layer, host.firstChild);

  var svg, roadG, maskPath, len = 0, path, dot, dotRing, stops = [], W = 0, H = 0;

  // Catmull-Rom kroz tačke -> glatka kubna Bezijeova putanja
  function smooth(pts) {
    var d = 'M' + pts[0][0].toFixed(1) + ' ' + pts[0][1].toFixed(1);
    for (var i = 0; i < pts.length - 1; i++) {
      var p0 = pts[i - 1] || pts[i], p1 = pts[i], p2 = pts[i + 1], p3 = pts[i + 2] || p2;
      var c1x = p1[0] + (p2[0] - p0[0]) / 6, c1y = p1[1] + (p2[1] - p0[1]) / 6;
      var c2x = p2[0] - (p3[0] - p1[0]) / 6, c2y = p2[1] - (p3[1] - p1[1]) / 6;
      d += 'C' + c1x.toFixed(1) + ' ' + c1y.toFixed(1) + ' ' + c2x.toFixed(1) + ' ' + c2y.toFixed(1) + ' ' + p2[0].toFixed(1) + ' ' + p2[1].toFixed(1);
    }
    return d;
  }

  function build() {
    var r = host.getBoundingClientRect();
    W = r.width; H = r.height;
    layer.innerHTML = '';
    var narrow = W < 700;

    svg = el('svg', { width: W, height: H, viewBox: '0 0 ' + W + ' ' + H, 'class': 'trail__svg' }, layer);
    var defs = el('defs', {}, svg);
    var mask = el('mask', { id: 'trailMask', maskUnits: 'userSpaceOnUse', x: 0, y: 0, width: W, height: H }, defs);

    // vijugava linija od donjeg levog ka gornjem desnom uglu
    var pts = narrow
      ? [[-20, .96], [.68, .82], [.22, .66], [.74, .5], [.26, .33], [.7, .17], [1.05, .04]]
      // prolazi kroz slobodne delove: ispod teksta, kroz razmak između teksta i fotografije, pa gore
      : [[-.02, .97], [.2, .91], [.4, .82], [.505, .6], [.48, .38], [.56, .17], [.76, .05], [.99, .2], [1.03, .5]];
    pts = pts.map(function (p) { return [p[0] === -20 ? -20 : p[0] * W, p[1] * H]; });
    var d = smooth(pts);

    var roadW = narrow ? 22 : 34;
    // maska: bela debela linija koja se „crta"
    maskPath = el('path', { d: d, fill: 'none', stroke: '#fff', 'stroke-width': roadW + 12, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, mask);
    len = maskPath.getTotalLength();
    maskPath.setAttribute('stroke-dasharray', len + ' ' + len);
    maskPath.setAttribute('stroke-dashoffset', len);

    roadG = el('g', { mask: 'url(#trailMask)' }, svg);
    path = el('path', { d: d, fill: 'none', stroke: 'var(--warm-deep, #DFC48C)', 'stroke-opacity': '.42', 'stroke-width': roadW, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, roadG);
    el('path', { d: d, fill: 'none', stroke: '#fff', 'stroke-opacity': '.7', 'stroke-width': 2.6, 'stroke-linecap': 'round', 'stroke-dasharray': '2 13' }, roadG);

    // stanice (četiri modula)
    stops = STOPS.map(function (f) {
      var pt = path.getPointAtLength(len * f);
      var g = el('g', { transform: 'translate(' + pt.x.toFixed(1) + ' ' + pt.y.toFixed(1) + ')', opacity: 0 }, svg);
      var ring = el('circle', { r: narrow ? 11 : 15, fill: '#FAF7F2', stroke: '#C87258', 'stroke-width': 2.4 }, g);
      var core = el('circle', { r: narrow ? 5 : 7, fill: '#C87258', opacity: 0 }, g);
      var n = el('text', { y: 4, 'text-anchor': 'middle', 'font-family': 'Montserrat, system-ui, sans-serif', 'font-size': narrow ? 10 : 12, 'font-weight': 800, fill: '#8A4233' }, g);
      n.textContent = String(STOPS.indexOf(f) + 1);
      return { g: g, ring: ring, core: core, num: n, f: f };
    });

    // putnik: terakota tačka sa svetlim prstenom
    dot = el('g', { opacity: 0 }, svg);
    dotRing = el('circle', { r: narrow ? 13 : 17, fill: '#C87258', 'fill-opacity': .18 }, dot);
    el('circle', { r: narrow ? 6 : 8, fill: '#C87258', stroke: '#fff', 'stroke-width': 2.4 }, dot);

    frame(reduce ? 12 : 0);
  }

  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function ease(p) { return p < .5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2; }

  function frame(t) {
    var p = ease(clamp(t / DRAW, 0, 1));
    var fade = 1 - clamp((t - 13.2) / 1.4, 0, 1);            // pri kraju kruga sve izbledi
    maskPath.setAttribute('stroke-dashoffset', (len * (1 - p)).toFixed(1));
    roadG.setAttribute('opacity', fade.toFixed(2));

    var pos = path.getPointAtLength(len * p);
    dot.setAttribute('transform', 'translate(' + pos.x.toFixed(1) + ' ' + pos.y.toFixed(1) + ')');
    var pulse = 1 + Math.sin(t * 5) * 0.12;
    dotRing.setAttribute('r', ((W < 700 ? 13 : 17) * pulse).toFixed(1));
    dot.setAttribute('opacity', (t < 0.3 ? t / 0.3 : (t > DRAW + 1.2 ? Math.max(0, 1 - (t - DRAW - 1.2) / 0.8) : 1)) * fade);

    stops.forEach(function (s) {
      var reached = p >= s.f;
      var appear = clamp((p - (s.f - 0.06)) / 0.06, 0, 1);   // stanica se pojavi malo pre nego što stigne tačka
      s.g.setAttribute('opacity', (appear * fade).toFixed(2));
      s.core.setAttribute('opacity', reached ? 1 : 0);
      s.num.setAttribute('fill', reached ? '#FAF7F2' : '#8A4233');
      s.core.setAttribute('r', reached ? (W < 700 ? 9.5 : 12.5) : (W < 700 ? 5 : 7));
    });
  }

  var raf = 0, running = false, t0 = 0;
  function loop(now) {
    if (!running) return;
    frame(((now - t0) / 1000) % CYCLE);
    raf = requestAnimationFrame(loop);
  }
  function start() { if (running || reduce) return; running = true; t0 = performance.now(); raf = requestAnimationFrame(loop); }
  function stop() { running = false; cancelAnimationFrame(raf); }

  build();
  if (reduce) return;

  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { es[0].isIntersecting ? start() : stop(); }, { threshold: 0.05 }).observe(host);
  } else { start(); }

  // slika u sekciji se učitava naknadno i menja visinu — put se tada iscrta iznova
  var rt, lastW = W, lastH = H;
  function onSize() {
    clearTimeout(rt);
    rt = setTimeout(function () {
      var r = host.getBoundingClientRect();
      if (Math.abs(r.width - lastW) > 1 || Math.abs(r.height - lastH) > 1) { lastW = r.width; lastH = r.height; build(); }
    }, 250);
  }
  if ('ResizeObserver' in window) new ResizeObserver(onSize).observe(host);
  else window.addEventListener('resize', onSize);
})();
