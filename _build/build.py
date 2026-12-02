# -*- coding: utf-8 -*-
"""
Generator statičkog sajta — Put oko sebe.
Pokretanje:  py _build/build.py
Upisuje .html fajlove u koren projekta (i u /blog).
"""
import io, os, re, sys, datetime, hashlib, json

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

SITE = {
    "name":  "Put oko sebe",
    "who":   "Mina Stanić",
    "role":  "Porodični savetnik · diplomirani komunikolog",
    "mail":  "putokosebe@gmail.com",
    "phone": "0604779700",
    "phone_href": "+381604779700",
    "ig":    "put.oko.sebe",
    "ig_url": "https://www.instagram.com/put.oko.sebe/",
    # PRAVU DOMENU upisati ovde (ili postaviti promenljivu okruzenja SITE_URL pre pokretanja).
    "url":   os.environ.get("SITE_URL", "https://putokosebe.com").rstrip("/"),
}

# Stavka je ili ("fajl.html", "Naziv") ili (None, "Naziv", [pod-stavke]).
NAV = [
    ("index.html", "Početna"),
    (None, "Načini rada", [
        ("individualni-rad.html",      "Individualni rad"),
        ("grupni-programi.html",       "Grupni programi"),
        ("domina.html",                "Program DOMINA"),
        ("sos-za-roditelje.html",      "SOS za roditelje"),
        ("veliki-mali-razgovori.html", "Veliki i Mali razgovori"),
        ("masterclass.html",           "Masterclass"),
        ("dostupni-resursi.html",     "Dostupni resursi"),
    ]),
    ("o-meni.html",  "O meni"),
    ("blog.html",    "Blog"),
    ("kontakt.html", "Kontakt"),
]

CHEVRON = ('<svg class="nav__chev" viewBox="0 0 10 6" aria-hidden="true" focusable="false">'
           '<path d="M1 1l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6" '
           'stroke-linecap="round" stroke-linejoin="round"/></svg>')

FAVICON = (
    "data:image/svg+xml,"
    "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
    "%3Crect width='64' height='64' rx='14' fill='%23443B34'/%3E"
    "%3Ctext x='32' y='43' font-family='Montserrat,Arial,sans-serif' font-size='34' font-weight='800' "
    "text-anchor='middle' fill='%23EAD3A2'%3Ep%3C/text%3E"
    "%3Ccircle cx='47' cy='19' r='6' fill='%23C87258'/%3E%3C/svg%3E"
)

INTRO_HTML = """<div class="intro" id="intro" role="presentation" aria-hidden="true">
  <div class="intro__panels">
    <figure class="intro__panel intro__panel--a" data-flip="grupa">
      <img src="assets/img/hero-portret.webp" alt="" width="900" height="1347" fetchpriority="high" decoding="async">
    </figure>
    <figure class="intro__panel intro__panel--b" data-flip="portret">
      <img src="assets/img/hero-deca.webp" alt="" width="1100" height="640" fetchpriority="high" decoding="async">
    </figure>
  </div>
  <div class="intro__mark"><span>put</span><span class="intro__mark-hi">oko</span><span>sebe</span></div>
  <div class="intro__meter"><span class="intro__meter-fill"></span></div>
  <div class="intro__count"><span id="intro-num">0</span>%</div>
</div>
"""

# Postavlja html.intro-on pre prvog iscrtavanja. Bez JS-a klase nema, pa nema ni
# overlay-a — stranica je odmah upotrebljiva. Ista provera gasi intro pri povratku
# u istoj sesiji i kada je uključeno „smanji animacije".
INTRO_BOOT = """<script>(function(){try{
var m=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
if(!m&&!sessionStorage.getItem('intro_shown')){document.documentElement.className+=' intro-on';}
}catch(e){}})();</script>
"""

LOGO = ('<a class="logo" href="{p}index.html" aria-label="Put oko sebe — početna">'
        '<span class="logo__word">Put oko sebe</span></a>')


LOGO_IMG = ('<a class="logo logo--img" href="{p}index.html" aria-label="Put oko sebe — početna">'
            '<img src="{p}assets/img/logo-tamno.webp" width="240" height="240" alt="Put oko sebe — porodični savetnik Mina Stanić"></a>')


def logo(p="", image=False):
    return (LOGO_IMG if image else LOGO).format(p=p)


def head(page, prefix=""):
    import seo
    title = page["title"]
    desc = page["desc"]
    base = SITE["url"]
    canon = seo.page_url(base, page["file"])
    og = page.get("og", "assets/img/og.jpg")
    og_url = "%s/%s" % (base, og)
    is_post = page["file"].startswith("blog/")
    robots = "noindex,follow" if page.get("noindex") else "index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"
    extra = page.get("head", "")
    css = asset("assets/css/style.css")
    boot = INTRO_BOOT if page.get("intro") else ""
    art = ""
    if is_post:
        art = ('<meta property="article:author" content="Mina Stanić">\n'
               '<meta property="article:published_time" content="%s">\n'
               '<meta property="article:section" content="%s">\n') % (
                   seo.POST_DATES.get(page["file"][5:-5], ""), page.get("_cat", ""))
    alt = "Mina Stanić, porodični savetnik — Put oko sebe"
    hreflang = "" if page.get("noindex") else (
        '<link rel="alternate" hreflang="sr" href="%s">\n<link rel="alternate" hreflang="x-default" href="%s">\n' % (canon, canon))
    return f"""<!doctype html>
<html lang="sr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<meta name="author" content="Mina Stanić">
<link rel="canonical" href="{canon}">
{hreflang}<meta name="theme-color" content="#FAF7F2">
<meta property="og:type" content="{'article' if is_post else 'website'}">
<meta property="og:site_name" content="Put oko sebe">
<meta property="og:locale" content="sr_RS">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_url}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{alt}">
{art}<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{og_url}">
<meta name="twitter:image:alt" content="{alt}">
<link rel="icon" href="{FAVICON}" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400..800&amp;family=Kalam:wght@300;400&amp;display=swap">
<link rel="stylesheet" href="{prefix}{css}">
{boot}{extra}</head>
<body>
<a class="skip" href="#main">Preskoči na sadržaj</a>
"""



def asset(path):
    """Vrati putanju sa otiskom sadrzaja da se kes sam ponisti posle izmene."""
    full = os.path.join(ROOT, path.replace("/", os.sep))
    try:
        h = hashlib.md5(open(full, "rb").read()).hexdigest()[:8]
    except OSError:
        return path
    return "%s?v=%s" % (path, h)


CUR = ' aria-current="page"'


def header(active, prefix=""):
    def a(href, label, cls=""):
        cur = CUR if href == active else ""
        c = ' class="%s"' % cls if cls else ""
        return '<a href="%s%s"%s%s>%s</a>' % (prefix, href, cur, c, label)

    # --- horizontalni meni ---
    links = []
    for item in NAV:
        if item[0] is not None:
            links.append(a(item[0], item[1]))
            continue
        label, kids = item[1], item[2]
        open_here = any(h == active for h, _ in kids)
        links.append(
            '<div class="nav__group"><button type="button" class="nav__btn%s" '
            'aria-expanded="false" aria-controls="nav-nacini">%s %s</button>'
            '<div class="nav__menu" id="nav-nacini">%s</div></div>'
            % (" is-current" if open_here else "", label, CHEVRON,
               "".join(a(h, l) for h, l in kids))
        )

    # --- mobilni meni: grupa se prikazuje kao naslov + uvučene stavke ---
    dlinks = []
    for item in NAV:
        if item[0] is not None:
            dlinks.append(a(item[0], item[1]))
        else:
            dlinks.append('<p class="drawer__label">%s</p>' % item[1])
            dlinks += [a(h, l, "drawer__sub") for h, l in item[2]]

    return f"""<header class="header">
  <div class="wrap header__in">
    {logo(prefix, image=True)}
    <nav class="nav" aria-label="Glavni meni">{"".join(links)}</nav>
    <a class="btn btn--sm header__cta" href="{prefix}kontakt.html">Pošalji upit</a>
    <button class="burger" type="button" aria-label="Meni" aria-expanded="false" aria-controls="drawer"><span></span></button>
  </div>
</header>
<nav class="drawer" id="drawer" aria-label="Meni" aria-hidden="true">
  <div>{"".join(dlinks)}</div>
  <div class="drawer__foot">
    <p><a href="mailto:{SITE['mail']}">{SITE['mail']}</a><br>
    <a href="{SITE['ig_url']}" target="_blank" rel="noopener">@{SITE['ig']}</a></p>
  </div>
</nav>
"""


# Veći, mirni leptiri u pozadini podnožja (isti crtež kao leptiri.js, ali statični, sa otvorenim krilima)
_BF_PAL = [("#F6CAD6", "#FFF1F5", "#E3A2B7"), ("#F9D9C1", "#FFF5EC", "#E9BB9A"), ("#DCD0F3", "#F7F3FE", "#BBA9E0"),
           ("#CAE8D8", "#F0FAF5", "#9FCFB6"), ("#F8E9B4", "#FFFBE8", "#E6CF86")]
_BF_FORE = "M50 40C46 22 30 6 14 8 2 10 0 26 8 38c8 12 28 12 42 6Z"
_BF_HIND = "M50 44C36 46 22 54 22 66c0 10 12 12 19 4 7-8 10-16 9-26Z"


def _butterfly(i, pal, style):
    main, light, dark = pal
    edge = 'stroke="%s" stroke-opacity=".5" stroke-width="1" stroke-linejoin="round"' % dark

    def side(t):
        g = '<g%s>' % (' transform="%s"' % t if t else '')
        return (g + '<path d="%s" fill="url(#fb%d)" %s/><path d="%s" fill="url(#fb%d)" %s/>' % (_BF_HIND, i, edge, _BF_FORE, i, edge)
                + '<path d="M50 41C40 30 28 19 16 13M50 42C37 38 22 33 9 29M50 46C41 55 33 63 28 71" fill="none" stroke="%s" stroke-opacity=".28" stroke-width=".8" stroke-linecap="round"/>' % dark
                + '<circle cx="24" cy="24" r="5.2" fill="%s" fill-opacity=".22"/><circle cx="24" cy="24" r="2.4" fill="#fff" fill-opacity=".85"/>' % dark
                + '<g fill="#fff" fill-opacity=".9"><circle cx="9.5" cy="19" r="1.7"/><circle cx="7.5" cy="28.5" r="1.7"/><circle cx="12.5" cy="37.5" r="1.7"/></g></g>')
    return ('<svg class="footer__bf" style="%s" viewBox="0 0 100 80" aria-hidden="true" focusable="false">' % style
            + '<defs><radialGradient id="fb%d" cx=".95" cy=".55" r=".95"><stop offset="0" stop-color="%s"/><stop offset=".55" stop-color="%s"/></radialGradient></defs>' % (i, light, main)
            + side("") + side("translate(100 0) scale(-1 1)")
            + '<path d="M49 27C46 17 42 12 37 9M51 27C54 17 58 12 63 9" fill="none" stroke="#5B4A40" stroke-width="1.1" stroke-linecap="round"/>'
            + '<ellipse cx="50" cy="43" rx="2.3" ry="14.5" fill="#5B4A40"/><circle cx="50" cy="28.5" r="3.1" fill="#5B4A40"/></svg>')


_FOOTER_BF = "".join(_butterfly(i, _BF_PAL[i], st) for i, st in enumerate([
    "left:0.5%;top:7%;width:112px;transform:rotate(-18deg)",
    "left:33%;bottom:16%;width:84px;transform:rotate(14deg)",
    "left:52%;top:6%;width:96px;transform:rotate(8deg)",
    "right:27%;bottom:6%;width:132px;transform:rotate(-24deg)",
    "right:3%;top:16%;width:78px;transform:rotate(20deg)",
]))


def footer(prefix=""):
    year = datetime.date.today().year
    mainjs = asset("assets/js/main.js")
    promojs = asset("assets/js/promo.js")
    return f"""<footer class="footer">
  <div class="footer__bfs" aria-hidden="true">{_FOOTER_BF}</div>
  <div class="wrap">
    <div class="footer__top">
      <div>
        {logo(prefix)}
        <p class="small" style="margin-top:1rem;max-width:34ch;color:rgba(253,250,239,.72)">
          Individualni i grupni online rad sa decom, tinejdžerima i mladima — uz saradnju sa roditeljima.</p>
        <p style="margin-top:1.2rem;font-size:.92rem">
          <a href="{SITE['ig_url']}" target="_blank" rel="noopener">Instagram @{SITE['ig']}</a></p>
      </div>
      <div>
        <h4>Rad sa mnom</h4>
        <ul>
          <li><a href="{prefix}individualni-rad.html">Individualni rad</a></li>
          <li><a href="{prefix}grupni-programi.html">Grupni programi</a></li>
          <li><a href="{prefix}domina.html">Program DOMINA</a></li>
          <li><a href="{prefix}sos-za-roditelje.html">SOS za roditelje</a></li>
          <li><a href="{prefix}veliki-mali-razgovori.html">Veliki i Mali razgovori</a></li>
          <li><a href="{prefix}masterclass.html">Masterclass</a></li>
          <li><a href="{prefix}dostupni-resursi.html">Dostupni resursi</a></li>
        </ul>
      </div>
      <div>
        <h4>Kontakt</h4>
        <ul>
          <li><a href="mailto:{SITE['mail']}">{SITE['mail']}</a></li>
          <li><a href="tel:{SITE['phone_href']}">{SITE['phone']}</a></li>
          <li><a href="{prefix}o-meni.html">O meni</a></li>
          <li><a href="{prefix}blog.html">Blog</a></li>
          <li><a href="{prefix}kontakt.html">Pošalji upit</a></li>
        </ul>
      </div>
    </div>
    <p class="disclaimer">
      Savetodavni rad nije zamena za medicinsku, psihijatrijsku ili hitnu pomoć. SOS za roditelje nije usluga
      za situacije neposredne opasnosti, samopovređivanja, nasilja ili zdravstvene krize. U takvim situacijama
      obratite se nadležnoj zdravstvenoj ustanovi ili hitnoj službi.
    </p>
    <div class="footer__bottom">
      <span>© <span data-year>{year}</span> {SITE['name']} · {SITE['who']}</span>
      <span>Online rad · Srbija i region</span>
    </div>
  </div>
</footer>
<script src="{prefix}{mainjs}" defer></script>
<script src="{prefix}{promojs}" data-root="{prefix}" defer></script>
"""


IMG_RE = re.compile(r'<img\s+([^>]*?)src="((?:\.\./)?assets/img/([A-Za-z0-9\-]+)\.webp)"([^>]*?)>')


def add_srcset(html, prefix):
    """Doda srcset/sizes svim .webp slikama koje imaju @sm varijantu."""
    def repl(m):
        pre, src, name, post = m.groups()
        whole = m.group(0)
        if "srcset" in whole:
            return whole
        small = os.path.join(ROOT, "assets", "img", name + "@sm.webp")
        if not os.path.exists(small):
            return whole
        w = re.search(r'width="(\d+)"', whole)
        if not w:
            return whole
        full_w = int(w.group(1))
        half_w = full_w // 2
        sizes = "(max-width: 700px) 94vw, (max-width: 1100px) 48vw, 560px"
        srcset = '%s@sm.webp %dw, %s %dw' % (src[:-5], half_w, src, full_w)
        return '<img %ssrc="%s" srcset="%s" sizes="%s"%s>' % (pre, src, srcset, sizes, post)
    return IMG_RE.sub(repl, html)


def render(page):
    prefix = page.get("prefix", "")
    out = head(page, prefix)
    if page.get("intro"):
        out += INTRO_HTML
    out += header(page.get("active", page["file"]), prefix)
    out += '<main id="main">\n' + add_srcset(page["body"], prefix) + '\n</main>\n'
    out += footer(prefix)
    for src in page.get("scripts", []):
        out += '<script src="%s%s" defer></script>\n' % (prefix, asset(src))
    if page.get("jsonld"):
        out += '<script type="application/ld+json">' + page["jsonld"] + '</script>\n'
    out += "</body>\n</html>\n"
    return out


NOT_PAGES = {"404.html"}


def _lastmods(pages_html):
    """Datum izmene po strani: menja se samo kad se sadrzaj stvarno promeni (hash u _build/.lastmod.json)."""
    import json
    path = os.path.join(HERE, ".lastmod.json")
    try:
        state = json.load(io.open(path, encoding="utf-8"))
    except Exception:
        state = {}
    today = datetime.date.today().isoformat()
    out = {}
    for f, body in pages_html.items():
        h = hashlib.md5(re.sub(r"\?v=[0-9a-f]{8}", "", body).encode("utf-8")).hexdigest()
        if state.get(f, {}).get("h") != h:
            state[f] = {"h": h, "d": today}
        out[f] = state[f]["d"]
    json.dump(state, io.open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    return out


def _icons():
    """favicon.ico, apple-touch-icon.png i ikonice za manifest — iz loga, na kremastoj podlozi."""
    from PIL import Image
    logo = Image.open(os.path.join(ROOT, "assets", "img", "logo-tamno.webp")).convert("RGBA")
    def tile(size, pad=0.14):
        bg = Image.new("RGBA", (size, size), (250, 247, 242, 255))
        inner = int(size * (1 - 2 * pad))
        l = logo.resize((inner, inner), Image.LANCZOS)
        bg.paste(l, ((size - inner) // 2, (size - inner) // 2), l)
        return bg.convert("RGB")
    tile(180).save(os.path.join(ROOT, "apple-touch-icon.png"))
    tile(192).save(os.path.join(ROOT, "icon-192.png"))
    tile(512).save(os.path.join(ROOT, "icon-512.png"))
    tile(256).save(os.path.join(ROOT, "favicon.ico"), sizes=[(48, 48), (32, 32), (16, 16)])


def _write(name, text):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(text)


def build():
    import pages_home, pages_services, pages_domina, pages_about, pages_blog, pages_resursi, seo
    pages = []
    for mod in (pages_home, pages_services, pages_domina, pages_resursi, pages_about, pages_blog):
        pages += mod.PAGES

    # 404 (ne ulazi u sitemap, noindex)
    pages.append({
        "file": "404.html", "noindex": True, "title": "Strana nije pronađena | Put oko sebe",
        "desc": "Tražena strana ne postoji ili je premeštena. Vratite se na početnu stranu Put oko sebe.",
        "body": ('<section class="page-head"><div class="wrap wrap-narrow" style="padding-inline:0;text-align:center">'
                 '<p class="kicker">Greška 404</p><h1 style="margin-inline:auto">Ovde nema ničega — ali put nastavlja dalje.</h1>'
                 '<p class="lead" style="margin:1.2rem auto 0;max-width:40ch">Strana koju tražite ne postoji ili je premeštena.</p>'
                 '<div class="btn-row" style="margin-top:1.8rem;justify-content:center"><a class="btn" href="/">Na početnu stranu</a>'
                 '<a class="btn btn--ghost" href="/blog">Pročitaj blog</a></div></div></section>'),
    })

    # naslovi/opisi iz seo sloja (ako postoje), pomocna polja za JSON-LD
    for p in pages:
        if p["file"] in seo.META:
            p["title"], p["desc"] = seo.META[p["file"]]
        m = re.search(r"<h1[^>]*>(.*?)</h1>", p["body"], re.S)
        p["_h1"] = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else p["title"]
    # tekstovi bloga: kategorija i vreme citanja
    for p in pages:
        if p["file"].startswith("blog/"):
            slug = p["file"][5:-5]
            for post in pages_blog.POSTS:
                if post["slug"] == slug:
                    p["_cat"] = post["cat"]
                    p["_read"] = re.sub(r"\D", "", post["read"]) or "6"
                    p["_h1"] = post["title"]
    # preload glavne slike naslovne (LCP)
    for p in pages:
        if p["file"] == "index.html":
            p["head"] = p.get("head", "") + '<link rel="preload" as="image" href="assets/img/hero-mina-cut2.webp" fetchpriority="high">\n'

    # prvi prolaz: HTML bez JSON-LD -> datumi izmene
    pre = {p["file"]: render(p) for p in pages}
    lastmod = _lastmods(pre)
    for p in pages:
        if p["file"] not in NOT_PAGES:
            p["jsonld"] = seo.graph(p, SITE["url"], SITE, lastmod[p["file"]], pages)
        else:
            p.pop("jsonld", None)

    for p in pages:
        path = os.path.join(ROOT, p["file"])
        os.makedirs(os.path.dirname(path), exist_ok=True)
        io.open(path, "w", encoding="utf-8", newline="\n").write(render(p))
        print("  ->", p["file"])

    # sitemap: cista adresa, datum izmene, slika naslovne strane
    live = [p for p in pages if p["file"] not in NOT_PAGES]
    prio = {"index.html": "1.0", "individualni-rad.html": "0.9", "grupni-programi.html": "0.9", "domina.html": "0.9",
            "sos-za-roditelje.html": "0.8", "veliki-mali-razgovori.html": "0.8", "o-meni.html": "0.7",
            "kontakt.html": "0.7", "blog.html": "0.7"}
    urls = "".join(
        "  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>%s</changefreq><priority>%s</priority></url>\n" % (
            seo.page_url(SITE["url"], p["file"]), lastmod[p["file"]],
            "weekly" if p["file"] in ("index.html", "blog.html", "domina.html") else "monthly",
            prio.get(p["file"], "0.6"))
        for p in live)
    _write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    _write("robots.txt", "User-agent: *\nAllow: /\nDisallow: /404\n\nSitemap: %s/sitemap.xml\n" % SITE["url"])
    _write("site.webmanifest", json.dumps({
        "name": "Put oko sebe", "short_name": "Put oko sebe", "lang": "sr", "start_url": "/", "display": "browser",
        "background_color": "#FAF7F2", "theme_color": "#FAF7F2",
        "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, ensure_ascii=False, indent=1))
    _icons()
    print("  -> sitemap.xml, robots.txt, site.webmanifest, ikonice")
    bad = seo.report(live)
    make_dist(pages)
    print("Gotovo: %d stranica.%s" % (len(live), "  (uz upozorenja za naslove/opise)" if bad else ""))


# ------------------------------------------------------------------ dist ----
# Na Netlify se objavljuje SAMO ono sto je u dist/ — bez izvora (_build), README-a, originalnih fotografija
# i svega sto ne koristi nijedna strana. Adrese unutar HTML-a su bez .html (cist URL).
def _clean_links(html):
    def repl(m):
        attr, val = m.group(1), m.group(2)
        if re.match(r"^(https?:|mailto:|tel:|#|//)", val):
            return m.group(0)
        pm = re.match(r"^((?:\.\./)*)([^?#]*?)\.html([?#].*)?$", val)
        if not pm:
            return m.group(0)
        up, name, tail = pm.group(1), pm.group(2), pm.group(3) or ""
        if name == "index":
            return '%s="%s%s"' % (attr, up or "./", tail)
        return '%s="%s%s%s"' % (attr, up, name, tail)
    return re.sub(r'(href)="([^"]*)"', repl, html)


def make_dist(pages):
    import shutil, glob
    dist = os.path.join(ROOT, "dist")
    if os.path.isdir(dist):
        shutil.rmtree(dist)
    os.makedirs(dist)
    used = set()
    for p in pages:
        src = os.path.join(ROOT, p["file"])
        html = io.open(src, encoding="utf-8").read()
        for m in re.finditer(r"assets/[A-Za-z0-9_./@\-]+\.(?:webp|jpg|jpeg|png|svg|css|js|woff2?|ico)", html):
            used.add(m.group(0))
        out = os.path.join(dist, p["file"])
        os.makedirs(os.path.dirname(out), exist_ok=True)
        io.open(out, "w", encoding="utf-8", newline="\n").write(_clean_links(html))
    # slike/skripte koje pominju CSS i JS (npr. quiz, intro)
    for f in ("assets/css/style.css",) + tuple(glob.glob(os.path.join(ROOT, "assets", "js", "*.js"))):
        path = f if os.path.isabs(f) else os.path.join(ROOT, f)
        txt = io.open(path, encoding="utf-8").read()
        for m in re.finditer(r"assets/[A-Za-z0-9_./@\-]+\.(?:webp|jpg|jpeg|png|svg|woff2?)", txt):
            used.add(m.group(0))
        used.add(os.path.relpath(path, ROOT).replace(os.sep, "/"))
    n = 0
    for rel in sorted(used):
        src = os.path.join(ROOT, rel.replace("/", os.sep))
        if os.path.isfile(src):
            dst = os.path.join(dist, rel.replace("/", os.sep))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst); n += 1
    for f in ("robots.txt", "sitemap.xml", "site.webmanifest", "favicon.ico", "apple-touch-icon.png", "icon-192.png", "icon-512.png"):
        shutil.copy2(os.path.join(ROOT, f), os.path.join(dist, f))

    # zaglavlja (kesiranje + bezbednost) i preusmerenja sa starih .html adresa
    io.open(os.path.join(dist, "_headers"), "w", encoding="utf-8", newline="\n").write(
"""/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Permissions-Policy: camera=(), microphone=(), geolocation=()
/assets/css/*
  Cache-Control: public, max-age=31536000, immutable
/assets/js/*
  Cache-Control: public, max-age=31536000, immutable
/assets/img/*
  Cache-Control: public, max-age=2592000
/*.html
  Cache-Control: public, max-age=0, must-revalidate
""")
    red = ["/index.html  /  301!"]
    for p in pages:
        if p["file"] in ("index.html", "404.html"):
            continue
        red.append("/%s  /%s  301!" % (p["file"], p["file"][:-5]))
    io.open(os.path.join(dist, "_redirects"), "w", encoding="utf-8", newline="\n").write("\n".join(red) + "\n")
    io.open(os.path.join(ROOT, "netlify.toml"), "w", encoding="utf-8", newline="\n").write(
        "[build]\n  publish = \"dist\"\n")
    print("  -> dist/ (%d strana, %d fajlova iz assets)" % (len(pages), n))


if __name__ == "__main__":
    build()
