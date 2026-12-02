/* ============================================================================
   PUT OKO SEBE — iskačući prozor (pop-up) za masterclass
   Kada se pojavljuje:
   - naslovna: nekoliko sekundi posle uvodne animacije
   - ostale strane: ponegde, tek kad posetilac malo pregleda sajt
     (ako na naslovnu nije ni došao: od 2. strane u poseti; drugi put najranije
      4 strane posle prvog prikaza), kad pređe pola strane ili posle 15 s
   - najviše 2 puta u jednoj poseti; nikad na strani Masterclass, Kontakt i 404
   - posle klika na „Saznaj više“ ne pojavljuje se 30 dana,
     a kad ga zatvori dva puta, 2 dana mira
   Bez JS-a ili bez browser memorije prozor se jednostavno ne prikazuje.
   ========================================================================== */
(function () {
  'use strict';

  var ROOT = (document.currentScript && document.currentScript.getAttribute('data-root')) || '';
  var DAY = 864e5;

  var path = location.pathname.toLowerCase();
  if (/masterclass|kontakt|404/.test(path)) return;
  var isHome = /\/$|\/index(\.html)?$/.test(path) && !/\/blog\//.test(path);

  function get(store, k) { try { return store.getItem(k); } catch (e) { return null; } }
  function set(store, k, v) { try { store.setItem(k, v); } catch (e) {} }
  var S = window.sessionStorage, L = window.localStorage;
  if (!S || !L) return;

  var until = +get(L, 'pos_promo_until') || 0;
  if (Date.now() < until) return;

  var pv = (+get(S, 'pos_pv') || 0) + 1;            // strana u ovoj poseti
  set(S, 'pos_pv', pv);
  var shown = +get(S, 'pos_promo_n') || 0;          // koliko puta je već prikazan
  var lastAt = +get(S, 'pos_promo_pv') || 0;        // na kojoj strani je poslednji put prikazan
  if (shown >= 2) return;

  var mode;
  if (shown === 0 && isHome) mode = 'home';
  else if (shown === 0 && pv >= 2) mode = 'page';
  else if (shown === 1 && !isHome && pv - lastAt >= 4) mode = 'page';
  else return;

  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var el, lastFocus, opened = false;

  function build() {
    el = document.createElement('div');
    el.className = 'promo';
    el.innerHTML =
      '<div class="promo__backdrop"></div>' +   // klik pored prozora ga NE zatvara (da ne nestane slučajno)
      '<div class="promo__box" role="dialog" aria-modal="true" aria-labelledby="promo-title">' +
        '<button class="promo__x" type="button" data-promo-close aria-label="Zatvori">&times;</button>' +
        '<div class="promo__img"><img src="' + ROOT + 'assets/img/mc-kuhinja@sm.webp" width="599" height="656" alt="" loading="lazy"></div>' +
        '<div class="promo__body">' +
          '<p class="promo__kicker">Snimljeni Zoom masterclass · oko 60 minuta</p>' +
          '<h2 class="promo__title" id="promo-title">Šta kada se desi svađa u kući?</h2>' +
          '<p class="promo__text">Možda problem nije u tome <em>zbog čega</em> se svađate, već u tome što svaki put odigrate isti poznati ples.</p>' +
          '<div class="promo__actions">' +
            '<a class="btn" href="' + ROOT + 'masterclass.html" data-promo-go>Saznaj više i prijavi se <span class="arr">→</span></a>' +
            '<button class="promo__later" type="button" data-promo-close>Ne sada</button>' +
          '</div>' +
        '</div>' +
      '</div>';
    document.body.appendChild(el);

    el.addEventListener('click', function (e) {
      if (e.target.closest('[data-promo-close]')) close();
      else if (e.target.closest('[data-promo-go]')) set(L, 'pos_promo_until', Date.now() + 30 * DAY);
    });
    el.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { close(); return; }
      if (e.key !== 'Tab') return;                       // fokus ostaje u prozoru
      var f = el.querySelectorAll('a[href], button');
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
  }

  function open() {
    if (opened) return;
    // ne prekidaj: uvodnu animaciju, otvoren meni ili kucanje u formi
    var a = document.activeElement;
    if (document.documentElement.classList.contains('intro-on') ||
        document.body.classList.contains('menu-open') ||
        (a && /INPUT|TEXTAREA|SELECT/.test(a.tagName))) { setTimeout(open, 4000); return; }
    opened = true;
    set(S, 'pos_promo_n', shown + 1);
    set(S, 'pos_promo_pv', pv);
    build();
    lastFocus = document.activeElement;
    document.documentElement.classList.add('promo-on');
    requestAnimationFrame(function () {
      el.classList.add('is-open');
      el.querySelector('.promo__box .btn').focus({ preventScroll: true });
    });
  }

  function close() {
    if (!el) return;
    if (shown + 1 >= 2) set(L, 'pos_promo_until', Date.now() + 2 * DAY);
    el.classList.remove('is-open');
    document.documentElement.classList.remove('promo-on');
    setTimeout(function () { if (el) { el.remove(); el = null; } }, reduce ? 0 : 350);
    if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true });
  }

  if (mode === 'home') {
    setTimeout(open, 7000);
  } else {
    var t = setTimeout(open, 15000);
    var onScroll = function () {
      var h = document.documentElement.scrollHeight - innerHeight;
      if (h > 0 && scrollY / h > 0.5) {
        removeEventListener('scroll', onScroll);
        clearTimeout(t);
        open();
      }
    };
    addEventListener('scroll', onScroll, { passive: true });
  }
})();
