/* ============================================================================
   PUT OKO SEBE — leptirići
   Pastelni leptirići slobodno lete po sekciji koja ima data-butterflies:
   - lutaju nasumično (glatko skreću, ubrzavaju i usporavaju), glavom u smeru leta
   - trepere krilima (CSS), blago „poskakuju" dok lete
   - ne izlaze iz sekcije — pred ivicom lagano skrenu nazad
   - kad im se priđe mišem, uplaše se i odlete na drugu stranu
   - rade samo dok je sekcija na ekranu; uz „smanji animacije" stoje mirno
   ========================================================================== */
(function () {
  'use strict';

  // svaka sekcija sa data-butterflies dobija svoje leptiriće
  var hosts = document.querySelectorAll('[data-butterflies]');
  if (!hosts.length) return;
  var uid = 0;   // jedinstveni id-jevi gradijenata kad ih ima više na strani

  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // [glavna, svetla sredina, tamna ivica] — sve prigušene, pastelne
  var PALETTE = [
    ['#F6CAD6', '#FFF1F5', '#E3A2B7'],   // nežna roze
    ['#F9D9C1', '#FFF5EC', '#E9BB9A'],   // nežna breskva
    ['#DCD0F3', '#F7F3FE', '#BBA9E0'],   // nežna lavanda
    ['#CAE8D8', '#F0FAF5', '#9FCFB6'],   // nežna nana
    ['#F8E9B4', '#FFFBE8', '#E6CF86'],   // nežna puter žuta
    ['#CADFF0', '#F1F7FD', '#9CC1DE']    // nežno nebo
  ];

  function butterflySVG(id, c) {
    var main = c[0], light = c[1], dark = c[2];
    var fore = 'M50 40C46 22 30 6 14 8 2 10 0 26 8 38c8 12 28 12 42 6Z';
    var hind = 'M50 44C36 46 22 54 22 66c0 10 12 12 19 4 7-8 10-16 9-26Z';
    var edge = ' stroke="' + dark + '" stroke-opacity=".5" stroke-width="1" stroke-linejoin="round"';
    function side(t) {
      return '<g' + (t ? ' transform="' + t + '"' : '') + '>' +
        '<path d="' + hind + '" fill="url(#g' + id + ')"' + edge + '/>' +
        '<path d="' + fore + '" fill="url(#g' + id + ')"' + edge + '/>' +
        // žilice
        '<path d="M50 41C40 30 28 19 16 13M50 42C37 38 22 33 9 29M50 46C41 55 33 63 28 71" fill="none" stroke="' + dark + '" stroke-opacity=".28" stroke-width=".8" stroke-linecap="round"/>' +
        // „oči" na krilima
        '<circle cx="24" cy="24" r="5.2" fill="' + dark + '" fill-opacity=".22"/>' +
        '<circle cx="24" cy="24" r="2.4" fill="#fff" fill-opacity=".85"/>' +
        '<circle cx="33" cy="63" r="3.4" fill="' + dark + '" fill-opacity=".2"/>' +
        // tačkice po ivici
        '<g fill="#fff" fill-opacity=".9">' +
          '<circle cx="9.5" cy="19" r="1.7"/><circle cx="7.5" cy="28.5" r="1.7"/><circle cx="12.5" cy="37.5" r="1.7"/>' +
          '<circle cx="24.5" cy="70" r="1.5"/><circle cx="31" cy="73" r="1.4"/>' +
        '</g>' +
      '</g>';
    }
    return '<svg class="bf__svg" viewBox="0 0 100 80" aria-hidden="true" focusable="false">' +
      '<defs><radialGradient id="g' + id + '" cx=".95" cy=".55" r=".95">' +
        '<stop offset="0" stop-color="' + light + '"/>' +
        '<stop offset=".55" stop-color="' + main + '"/>' +
        '<stop offset="1" stop-color="' + main + '"/>' +
      '</radialGradient></defs>' +
      '<g class="bf__wings">' + side('') + side('translate(100 0) scale(-1 1)') + '</g>' +
      '<path d="M49 27C46 17 42 12 37 9M51 27C54 17 58 12 63 9" fill="none" stroke="#5B4A40" stroke-width="1.1" stroke-linecap="round"/>' +
      '<circle cx="37" cy="9" r="1.5" fill="#5B4A40"/><circle cx="63" cy="9" r="1.5" fill="#5B4A40"/>' +
      '<ellipse cx="50" cy="43" rx="2.3" ry="14.5" fill="#5B4A40"/>' +
      '<circle cx="50" cy="28.5" r="3.1" fill="#5B4A40"/>' +
    '</svg>';
  }

  function setup(host) {
  var layer = document.createElement('div');
  layer.className = 'fly';
  layer.setAttribute('aria-hidden', 'true');
  host.insertBefore(layer, host.firstChild);

  var W = 0, H = 0, items = [];
  function rand(a, b) { return a + Math.random() * (b - a); }

  function build() {
    var r = host.getBoundingClientRect();
    W = r.width; H = r.height;
    layer.innerHTML = '';
    items = [];
    var n = Math.max(6, Math.min(12, Math.round(W / 130)));
    for (var i = 0; i < n; i++) {
      var size = rand(24, 42);
      var el = document.createElement('div');
      el.className = 'bf';
      el.style.width = size + 'px';
      el.style.height = size * 0.8 + 'px';
      el.innerHTML = butterflySVG(uid++, PALETTE[i % PALETTE.length]);
      // brzina treperenja i pomak faze su po leptiru različiti
      el.style.setProperty('--flap', rand(0.32, 0.55).toFixed(2) + 's');
      el.style.setProperty('--flap-delay', (-rand(0, 0.5)).toFixed(2) + 's');
      layer.appendChild(el);
      items.push({
        el: el, size: size,
        x: rand(size, Math.max(size + 1, W - size)),
        y: rand(size, Math.max(size + 1, H - size)),
        th: rand(0, 6.283),               // smer leta (rad); 0 = udesno
        turn: 0, turnTarget: rand(-1.2, 1.2), nextTurn: rand(0.3, 1.6),
        base: rand(38, 70),               // px/s
        ph: rand(0, 6.28), bob: rand(1.6, 2.6),
        scare: 0
      });
    }
    draw(0);
  }

  var px = -999, py = -999;
  host.addEventListener('pointermove', function (e) {
    if (e.pointerType === 'touch') return;
    var r = host.getBoundingClientRect();
    px = e.clientX - r.left; py = e.clientY - r.top;
  }, { passive: true });
  host.addEventListener('pointerleave', function () { px = py = -999; }, { passive: true });

  function angDiff(a, b) {           // najkraća razlika uglova, u (-π, π]
    var d = (b - a) % 6.283185;
    if (d > 3.141593) d -= 6.283185;
    if (d < -3.141593) d += 6.283185;
    return d;
  }

  var t = 0;
  function draw(dt) {
    t += dt;
    for (var i = 0; i < items.length; i++) {
      var b = items[i];

      // nasumično lutanje: povremeno biramo novu brzinu skretanja, pa je glatko sustižemo
      b.nextTurn -= dt;
      if (b.nextTurn <= 0) { b.turnTarget = rand(-1.5, 1.5); b.nextTurn = rand(0.4, 1.8); }
      b.turn += (b.turnTarget - b.turn) * Math.min(1, dt * 2.2);
      var want = b.turn;

      // ne izlazi iz sekcije: blizu ivice okreni prema sredini
      var m = b.size * 0.9 + 20;
      if (b.x < m || b.x > W - m || b.y < m || b.y > H - m) {
        var toC = Math.atan2(H / 2 - b.y, W / 2 - b.x);
        want = angDiff(b.th, toC) * 2.2;
      }

      // miš: uplaši se i pobegne na suprotnu stranu
      var dx = b.x - px, dy = b.y - py, d = Math.sqrt(dx * dx + dy * dy);
      if (d < 150) {
        b.scare = 1;
        want = angDiff(b.th, Math.atan2(dy, dx)) * 4;
      }
      b.scare = Math.max(0, b.scare - dt * 0.8);

      b.th += want * dt;
      var speed = b.base * (0.72 + 0.4 * Math.sin(t * 0.9 + b.ph)) * (1 + b.scare * 1.6);
      b.x += Math.cos(b.th) * speed * dt;
      b.y += Math.sin(b.th) * speed * dt;

      // poskakivanje pri letu (krila ga „nose")
      var bobY = Math.sin(t * b.bob * 3 + b.ph) * 4;
      var deg = b.th * 57.2958 + 90;     // slika gleda „gore", pa +90°
      b.el.style.transform = 'translate3d(' + (b.x - b.size / 2).toFixed(1) + 'px,' +
        (b.y - b.size * 0.4 + bobY).toFixed(1) + 'px,0) rotate(' + deg.toFixed(1) + 'deg)';
    }
  }

  var raf = 0, last = 0, running = false;
  function loop(now) {
    if (!running) return;
    var dt = Math.min(0.05, (now - last) / 1000 || 0.016);
    last = now;
    draw(dt);
    raf = requestAnimationFrame(loop);
  }
  function start() {
    if (running || reduce) return;
    running = true; last = performance.now(); raf = requestAnimationFrame(loop);
  }
  function stop() { running = false; cancelAnimationFrame(raf); }

  build();
  if (reduce) { layer.classList.add('is-still'); return; }

  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) {
      es[0].isIntersecting ? start() : stop();
    }, { threshold: 0.05 }).observe(host);
  } else { start(); }

  var rt;
  window.addEventListener('resize', function () {
    clearTimeout(rt); rt = setTimeout(build, 200);
  });
  }

  Array.prototype.forEach.call(hosts, setup);
})();
