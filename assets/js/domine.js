/* ============================================================================
   PUT OKO SEBE — domine
   Svuda gde se pominje DOMINA: različite domine (različit broj tačkica i boje)
   lagano lebde i okreću se u pozadini elementa sa atributom data-dominoes.
   - iza teksta (z-index:-1), ne hvataju klikove, providne da tekst ostane čitljiv
   - rade samo dok je element na ekranu; uz „smanji animacije" stoje mirno
   ========================================================================== */
(function () {
  'use strict';

  var hosts = [].slice.call(document.querySelectorAll('[data-dominoes]'));
  if (!hosts.length) return;

  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // pastelne podloge domina: [ploča, tačkice]
  var TILES = [
    ['#FFF1CF', '#8A6F5C'],   // slonovača
    ['#F3C9B8', '#9A5F4C'],   // breskva
    ['#CFE0C8', '#5F8266'],   // nana
    ['#D9CCEE', '#6F5CA0'],   // lavanda
    ['#F3DC92', '#8F7328'],   // puter
    ['#C4D9EC', '#4F7BA6']    // nebo
  ];

  // raspored tačkica u polovini ploče (koordinate u polju 50x48)
  var TL = [13, 12], TR = [37, 12], ML = [13, 24], C = [25, 24], MR = [37, 24], BL = [13, 36], BR = [37, 36];
  var PIPS = [[], [C], [TL, BR], [TL, C, BR], [TL, TR, BL, BR], [TL, TR, C, BL, BR], [TL, TR, ML, MR, BL, BR]];

  function half(n, dy, color) {
    var s = '';
    PIPS[n].forEach(function (p) {
      s += '<circle cx="' + p[0] + '" cy="' + (p[1] + dy) + '" r="4.2" fill="' + color + '"/>';
    });
    return s;
  }

  function dominoSVG(a, b, tile) {
    return '<svg class="dom__svg" viewBox="0 0 50 96" aria-hidden="true" focusable="false">' +
      '<rect x="1.5" y="1.5" width="47" height="93" rx="9" fill="' + tile[0] + '" stroke="' + tile[1] + '" stroke-opacity=".45" stroke-width="2"/>' +
      '<path d="M8 48h34" stroke="' + tile[1] + '" stroke-opacity=".5" stroke-width="2" stroke-linecap="round"/>' +
      half(a, 0, tile[1]) + half(b, 48, tile[1]) +
      '</svg>';
  }

  function rand(a, b) { return a + Math.random() * (b - a); }
  function pick(n) { return Math.floor(Math.random() * n); }

  var state = [];

  function build(h) {
    var layer = h.layer;
    var r = h.el.getBoundingClientRect();
    h.W = r.width; h.H = r.height;
    layer.innerHTML = '';
    h.items = [];
    var n = Math.max(5, Math.min(11, Math.round(h.W * h.H / 90000)));
    var used = {};
    for (var i = 0; i < n; i++) {
      var a, b, key;
      do { a = pick(7); b = pick(7); key = Math.min(a, b) + '-' + Math.max(a, b); } while (used[key] && Object.keys(used).length < 28);
      used[key] = 1;
      var w = rand(24, 38);
      var el = document.createElement('div');
      el.className = 'dom';
      el.style.width = w + 'px';
      el.style.height = (w * 1.92) + 'px';
      el.innerHTML = dominoSVG(a, b, TILES[i % TILES.length]);
      layer.appendChild(el);
      h.items.push({
        el: el, w: w, h: w * 1.92,
        x: rand(0, h.W), y: rand(0, h.H),
        vx: rand(-14, 14), vy: rand(-14, 14),
        rot: rand(0, 360), vr: (Math.random() < .5 ? -1 : 1) * rand(4, 12)
      });
    }
    draw(h, 0);
  }

  function draw(h, dt) {
    var m = 80;
    for (var i = 0; i < h.items.length; i++) {
      var d = h.items[i];
      d.x += d.vx * dt; d.y += d.vy * dt; d.rot += d.vr * dt;
      // izađe na jednu ivicu — vrati se sa suprotne
      if (d.x < -m) d.x = h.W + m; else if (d.x > h.W + m) d.x = -m;
      if (d.y < -m) d.y = h.H + m; else if (d.y > h.H + m) d.y = -m;
      d.el.style.transform = 'translate3d(' + (d.x - d.w / 2).toFixed(1) + 'px,' + (d.y - d.h / 2).toFixed(1) + 'px,0) rotate(' + d.rot.toFixed(1) + 'deg)';
    }
  }

  hosts.forEach(function (el) {
    var layer = document.createElement('div');
    layer.className = 'doms' + (/\bbg-dark\b/.test(el.className) ? ' doms--dark' : '');
    layer.setAttribute('aria-hidden', 'true');
    el.insertBefore(layer, el.firstChild);
    var h = { el: el, layer: layer, W: 0, H: 0, items: [], vis: false };
    state.push(h);
    build(h);
  });

  if (reduce) { state.forEach(function (h) { h.layer.classList.add('is-still'); }); return; }

  var raf = 0, last = 0, running = false;
  function loop(now) {
    if (!running) return;
    var dt = Math.min(0.05, (now - last) / 1000 || 0.016);
    last = now;
    state.forEach(function (h) { if (h.vis) draw(h, dt); });
    raf = requestAnimationFrame(loop);
  }
  function refresh() {
    var any = state.some(function (h) { return h.vis; });
    if (any && !running) { running = true; last = performance.now(); raf = requestAnimationFrame(loop); }
    if (!any && running) { running = false; cancelAnimationFrame(raf); }
  }

  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        state.forEach(function (h) { if (h.el === e.target) h.vis = e.isIntersecting; });
      });
      refresh();
    }, { threshold: 0.02 });
    state.forEach(function (h) { io.observe(h.el); });
  } else {
    state.forEach(function (h) { h.vis = true; }); refresh();
  }

  var rt;
  window.addEventListener('resize', function () {
    clearTimeout(rt);
    rt = setTimeout(function () { state.forEach(build); }, 250);
  });
})();
