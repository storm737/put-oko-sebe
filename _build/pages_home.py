# -*- coding: utf-8 -*-
"""Početna strana — svetla verzija (belo / žuto / roze)."""

ICON_IND = ('<svg class="card__icon" viewBox="0 0 48 48" fill="none" stroke="currentColor" '
            'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<circle cx="17" cy="15" r="6.5"/><path d="M5.5 38c0-6.3 5.2-10.5 11.5-10.5S28.5 31.7 28.5 38"/>'
            '<circle cx="35" cy="22" r="4.5"/><path d="M27.5 38c0-4.3 3.4-7 7.5-7s7.5 2.7 7.5 7"/></svg>')

ICON_GRP = ('<svg class="card__icon" viewBox="0 0 48 48" fill="none" stroke="currentColor" '
            'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<circle cx="24" cy="24" r="18"/><circle cx="24" cy="11" r="4"/><circle cx="35.3" cy="30.5" r="4"/>'
            '<circle cx="12.7" cy="30.5" r="4"/><path d="M22 14.6 14.5 27M26 14.6 33.5 27M16.7 30.5h14.6"/></svg>')

ICON_SOS = ('<svg class="card__icon" viewBox="0 0 48 48" fill="none" stroke="currentColor" '
            'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<path d="M8 12h32v21H21l-9 8v-8H8z"/><path d="M24 18v7"/>'
            '<circle cx="24" cy="29.2" r=".9" fill="currentColor"/></svg>')

ICON_KAR = ('<svg class="card__icon" viewBox="0 0 48 48" fill="none" stroke="currentColor" '
            'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<rect x="14" y="8" width="24" height="32" rx="4"/>'
            '<path d="M14 14H9a3 3 0 0 0-3 3v20a3 3 0 0 0 3 3h18"/><path d="M22 20h8M22 27h5"/></svg>')

TICKER_WORDS = ["emocije", "samopouzdanje", "stidljivost", "granice", "odnosi sa vršnjacima",
                "strahovi i anksioznost", "motivacija", "kritičko mišljenje", "trema",
                "perfekcionizam", "prijateljstva", "reći „ne“"]

TICKER = ('<div class="ticker" aria-hidden="true"><div class="ticker__track"><div class="ticker__group">'
          + "".join("<span>%s</span>" % w for w in TICKER_WORDS)
          + '</div></div></div>')

JSONLD = """{
 "@context":"https://schema.org",
 "@type":["ProfessionalService","Person"],
 "name":"Put oko sebe — Mina Stanić",
 "alternateName":"Put oko sebe",
 "description":"Individualni i grupni online rad sa decom, tinejdžerima i mladima na emocijama, samopouzdanju, stidljivosti, strahovima, granicama i odnosima sa vršnjacima.",
 "url":"https://putokosebe.com",
 "email":"putokosebe@gmail.com",
 "telephone":"+381604779700",
 "sameAs":["https://www.instagram.com/put.oko.sebe/"],
 "areaServed":"RS",
 "availableLanguage":"sr",
 "jobTitle":"Porodični savetnik",
 "knowsAbout":["emocionalna pismenost","stidljivost kod dece","anksioznost kod dece","vršnjački odnosi","roditeljstvo","kritičko mišljenje"]
}"""

import praznici

BODY = """
<!-- ===== Hero ============================================================ -->
<section class="hero">
  <!-- Fotografija u pozadini, vidljiva 15% (promenljiva --hero-photo-op) -->
__PRAZNICI__  <div class="hero__bgphoto" aria-hidden="true"><img src="assets/img/hero-pozadina-3.webp" alt="" width="1200" height="1600" decoding="async"></div>
  <div class="wrap hero__in">
    <div class="hero__text" data-intro-text>
      <p class="hero__welcome"><span>Dobrodošli u Put oko sebe</span></p>
      <h1 data-intro-split>Prostor za decu i tinejdžere da <span class="hero__red">upoznaju sebe,</span></h1>
      <p class="hero__lead" data-intro-split>razumeju svoje emocije, grade zdrave odnose i sigurnije prolaze kroz odrastanje.</p>
      <div class="hero__cta">
        <a class="btn-p btn-p--fill" href="#putokaz-sekcija">Pronađi odgovarajući oblik podrške <span class="arr">&#8594;</span></a>
        <a class="btn-p btn-p--line" href="#nacini-rada">Pogledaj načine rada <span class="arr">&#8594;</span></a>
      </div>
      <ul class="hero__values"><li><span class="hero__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7.5-4.7-7.5-10A4.5 4.5 0 0 1 12 8.6 4.5 4.5 0 0 1 19.5 11c0 5.3-7.5 10-7.5 10Z"/></svg></span>Razumevanje</li><li><span class="hero__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.5 4.2A2.7 2.7 0 0 0 6.8 7a2.6 2.6 0 0 0-1.6 4.5A2.7 2.7 0 0 0 6.4 16a2.6 2.6 0 0 0 3.1 2.9V4.2ZM14.5 4.2A2.7 2.7 0 0 1 17.2 7a2.6 2.6 0 0 1 1.6 4.5A2.7 2.7 0 0 1 17.6 16a2.6 2.6 0 0 1-3.1 2.9V4.2ZM12 4.2v14.7"/></svg></span>Podrška</li><li><span class="hero__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3.6"/><path d="M12 2.6v2.2M12 19.2v2.2M4.4 4.4l1.6 1.6M18 18l1.6 1.6M2.6 12h2.2M19.2 12h2.2M4.4 19.6 6 18M18 6l1.6-1.6"/></svg></span>Promena</li><li><span class="hero__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21v-8.4"/><path d="M12 12.6c0-3.4 2.6-6.1 6-6.4.3 3.5-2.3 6.4-6 6.4Z"/><path d="M12 15.4c-3 0-5.4-2.3-5.6-5.3 3 .2 5.4 2.5 5.6 5.3Z"/></svg></span>Bolja budućnost</li></ul>
    </div>

    <div class="hero__art">
      <div class="hero__stage">
      <!-- Nepravilno srce, nisko iza nje: glava i ramena iznad, režnjevi ne isti -->
      <svg class="hero__heartbg" viewBox="0 0 640 540" aria-hidden="true">
        <defs>
          <linearGradient id="heartGrad" x1="0.08" y1="0" x2="0.92" y2="1">
            <stop offset="0" stop-color="#EDB8A0"/>
            <stop offset=".55" stop-color="#E2A28B"/>
            <stop offset="1" stop-color="#D99880"/>
          </linearGradient>
        </defs>
        <path fill="url(#heartGrad)" transform="rotate(-8 320 270)" d="M318 150C300 96 250 58 190 70 120 84 70 140 66 210 62 290 130 350 196 410 240 452 290 500 322 528 384 470 470 420 540 350 606 284 640 206 604 132 572 62 500 14 430 30 372 44 336 92 318 150Z"/>
      </svg>

      <img class="hero__cut" src="assets/img/hero-mina-cut2.webp" width="735" height="1500"
           alt="Mina Stanić, porodični savetnik" fetchpriority="high">

      <!-- Rukopisna poruka na žutom srcu, sa jednim braon srcem ispod -->
      <p class="hero__note"><span>Sva deca</span><span>zaslužuju da</span><span>se čuju.</span>
        <svg class="hero__note-heart" viewBox="0 0 30 27" aria-hidden="true"><path vector-effect="non-scaling-stroke" d="M15 25C8 20 2 15 2 9.4 2 5.2 5.2 2.4 9 2.4c2.7 0 4.9 1.6 6 4.1 1.1-2.5 3.3-4.1 6-4.1 3.8 0 7 2.8 7 7C28 15 22 20 15 25Z" fill="none" stroke="currentColor" stroke-linejoin="round"/></svg>
      </p>
      </div>
    </div>
  </div>
</section>

__TICKER__

<!-- ===== Načini rada ===================================================== -->
<section class="section" id="nacini-rada" data-butterflies>
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="kicker">Načini rada</p>
      <h2>Kako mogu da vam pomognem?</h2>
    </div>

    <div class="svc">
      <article class="card card--warm reveal">
        <p class="card__num">01</p>
        __ICON_IND__
        <h3>Individualni rad</h3>
        <p style="color:var(--ink)">Za decu, tinejdžere i mlade kojima je potreban prostor jedan na jedan i rad
          prilagođen njihovom temperamentu, tempu i onome kroz šta trenutno prolaze.</p>
        <a class="link" href="individualni-rad.html">Saznaj više <span class="arr">&#8594;</span></a>
      </article>

      <article class="card card--sand reveal" data-d="1">
        <p class="card__num">02</p>
        __ICON_GRP__
        <h3>Grupni programi</h3>
        <p style="color:var(--ink)">Mali online grupni programi kroz koje deca i tinejdžeri, zajedno sa vršnjacima,
          razvijaju emocionalnu pismenost, komunikaciju, granice, odnose, samopouzdanje i kritičko mišljenje.</p>
        <a class="link" href="grupni-programi.html">Pogledaj aktuelne programe <span class="arr">&#8594;</span></a>
      </article>

      <article class="card card--base reveal" data-d="1">
        <p class="card__num">03</p>
        __ICON_SOS__
        <h3>SOS za roditelje</h3>
        <p>Jedna konkretna situacija. Jedno konkretno pitanje. Konkretne smernice šta dalje — glasovnim odgovorom,
          bez ulaska u duži proces.</p>
        <a class="link" href="sos-za-roditelje.html">Kako funkcioniše SOS? <span class="arr">&#8594;</span></a>
      </article>

      <article class="card card--base reveal" data-d="2">
        <p class="card__num">04</p>
        __ICON_KAR__
        <h3>Kartice „Veliki i Mali razgovori“</h3>
        <p>Kartice osmišljene da otvore razgovore koje ponekad nije lako započeti — za mlađu decu i za tinejdžere.</p>
        <a class="link" href="veliki-mali-razgovori.html">Pogledaj kartice <span class="arr">&#8594;</span></a>
      </article>
    </div>
  </div>
</section>

<!-- ===== Putokaz (upitnik) =============================================== -->
<section class="section quiz bg-dark" id="putokaz-sekcija">
  <div class="wrap">
    <p class="statement center reveal quiz__line">Odrastanje ne dolazi sa uputstvom.<br>Ali ne mora ni bez <span class="hi">putokaza.</span></p>
    <div class="sec-head center reveal">
      <svg class="signpost" viewBox="0 0 200 196" role="img" aria-label="Putokaz">
        <ellipse cx="100" cy="186" rx="54" ry="7" fill="#000" opacity=".22"/>
        <path d="M58 186C66 172 84 166 100 166s34 6 42 20Z" fill="#8C9A86"/>
        <g class="signpost__sway">
          <rect x="93" y="22" width="14" height="150" rx="3" fill="#B98D5B"/>
          <path d="M91 24l9-12 9 12Z" fill="#C9A36B"/>
          <path d="M97 30v138" stroke="#A47A4B" stroke-width="1.4" stroke-linecap="round" opacity=".7"/>
          <g class="signpost__board signpost__board--a">
            <path d="M100 40h66l20 15-20 15h-66Z" fill="#EAD3A2" stroke="#C9A36B" stroke-width="1.6" stroke-linejoin="round"/>
            <path d="M112 55h44M112 61h30" stroke="#B98D5B" stroke-width="1.5" stroke-linecap="round" opacity=".55"/>
            <circle cx="106" cy="55" r="2" fill="#B98D5B"/>
          </g>
          <g class="signpost__board signpost__board--b">
            <path d="M100 86H34L14 101l20 15h66Z" fill="#E7B29D" stroke="#C98570" stroke-width="1.6" stroke-linejoin="round"/>
            <path d="M88 101H44M88 107H58" stroke="#C98570" stroke-width="1.5" stroke-linecap="round" opacity=".6"/>
            <circle cx="94" cy="101" r="2" fill="#C98570"/>
          </g>
          <g class="signpost__board signpost__board--c">
            <path d="M100 128h48l16 12-16 12h-48Z" fill="#CBD9C4" stroke="#9DB394" stroke-width="1.6" stroke-linejoin="round"/>
            <path d="M112 140h30" stroke="#9DB394" stroke-width="1.5" stroke-linecap="round" opacity=".7"/>
            <circle cx="106" cy="140" r="2" fill="#9DB394"/>
          </g>
        </g>
      </svg>
      <span class="eyebrow">4 pitanja · manje od jednog minuta · rezultat odmah</span>
      <h2>Niste sigurni odakle da počnete?</h2>
      <p class="lead" style="margin-top:.9rem">Ne morate ni da znate. Zato postoji putokaz. Odgovorite na četiri
        kratka pitanja i pogledajte koji oblik podrške bi mogao najviše da odgovara onome što vam je trenutno
        potrebno. Bez ostavljanja mejla i bez prijave.</p>
    </div>

    <div class="quiz__card reveal" data-d="1">
      <div id="putokaz">
        <noscript>
          <p class="lead">Upitnik zahteva uključen JavaScript. Ako vam ne radi, slobodno mi
            <a href="kontakt.html" style="color:var(--butter-2)">pošaljite upit</a> — zajedno ćemo naći
            odgovarajući oblik podrške.</p>
        </noscript>
      </div>
    </div>
  </div>
</section>

<!-- ===== Manifest ======================================================== -->
<section class="section bg-warm-soft">
  <div class="wrap split">
    <div class="reveal">
      <p class="kicker">Moja ideja odrastanja</p>
      <p class="statement">Da odrasta uz druge, a ne odustaje od <span class="circled">sebe.</span></p>
      <p class="lead" style="margin-top:1.4rem;color:var(--ink)">Ne radim sa decom da bi postala poslušnija.
        Ne učim ih da nikada ne budu ljuta, tužna, ljubomorna ili uplašena. Ne želim ni da stidljivo dete preko noći
        postane najglasnije u odeljenju.</p>
      <a class="btn btn--ghost" style="margin-top:1.6rem" href="o-meni.html#manifest">Pročitaj ceo manifest <span class="arr">&#8594;</span></a>
    </div>
    <div class="reveal" data-d="1">
      <ul class="check" style="font-size:1.04rem">
        <li>Da dete može da kaže <strong>NE</strong>, čak i kada će se neko zbog toga naljutiti.</li>
        <li>Da može da pogreši bez osećaja da zbog greške manje vredi.</li>
        <li>Da prepozna šta oseća pre nego što ga emocija potpuno preplavi.</li>
        <li>Da ume da preispita ono što mu drugi govore — pa i ono što mu govore odrasli.</li>
        <li>Da bude dobro prema drugima, a da zbog toga ne napusti sebe.</li>
      </ul>
    </div>
  </div>
    <div class="wrap grow reveal" data-grow></div>
</section>

<!-- ===== O meni (kratko) ================================================= -->
<section class="section bg-base">
  <div class="wrap split split--rev">
    <div class="reveal" data-d="1">
      <div class="photo-duo">
        <div>
          <div class="frame frame--arch frame--tall"><img src="assets/img/mina-o-meni.webp" width="900" height="1200" alt="Mina Stanić" loading="lazy"></div>
        </div>
        <div>
          <div class="frame frame--sq frame--tilt2"><img src="assets/img/radionica-ruke.webp" width="1000" height="1000" alt="Deca sa podignutim rukama na radionici" loading="lazy"></div>
          <p class="photo-note">sa radionice</p>
        </div>
      </div>
    </div>
    <div class="reveal">
      <p class="kicker">O meni</p>
      <h2>Ćao, ja sam Mina.</h2>
      <div class="stack" style="margin-top:1.2rem">
        <p class="lead">Komunikolog sam i porodični savetnik, a najviše radim sa decom i mladima koji mnogo toga
          osećaju, ali ne uspevaju uvek to i da pokažu.</p>
        <p>Sa stidljivom decom. Sa onom koja se plaše greške. Sa decom koja se prilagođavaju da bi bila prihvaćena.
          Sa tinejdžerima koji pokušavaju da pronađu svoje mesto među drugima.</p>
        <p>I sa roditeljima koji se nekada samo pitaju: <em>Da li da reagujem ili da pustim?</em></p>
      </div>
      <p class="hand" style="margin-top:1.6rem">Najvažniji putevi ponekad ne vode dalje. Nego dublje.</p>
      <a class="btn" style="margin-top:1.4rem" href="o-meni.html">Upoznaj me <span class="arr">&#8594;</span></a>
    </div>
  </div>
</section>

<!-- ===== Kako izgleda rad ================================================ -->
<section class="section bg-surface-soft">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="kicker">Pristup</p>
      <h2>Kako izgleda rad sa mnom?</h2>
    </div>
    <div class="steps">
      <div class="step reveal">
        <span class="step__n" aria-hidden="true"></span>
        <div><h3 class="h4">Odnos pre tehnike</h3>
          <p>Dete ne mora da mi veruje zato što sam odrasla osoba. Poverenje gradimo. Zato ne forsiram dete da priča
            ili se otvori pre nego što bude spremno.</p></div>
      </div>
      <div class="step reveal" data-d="1">
        <span class="step__n" aria-hidden="true"></span>
        <div><h3 class="h4">Ne „popravljam“ dete</h3>
          <p>Pokušavam da razumemo šta se iza određenog ponašanja nalazi — emocija, potreba, strah ili iskustvo.</p></div>
      </div>
      <div class="step reveal" data-d="2">
        <span class="step__n" aria-hidden="true"></span>
        <div><h3 class="h4">Ne postoji jedna vežba za svako dete</h3>
          <p>Nekada razgovaramo. Nekada crtamo. Nekada se igramo. Koristimo metafore, priče, kreativne materijale i
            konkretne vežbe. Način rada prilagođavam detetu, a ne dete metodi.</p></div>
      </div>
      <div class="step reveal" data-d="3">
        <span class="step__n" aria-hidden="true"></span>
        <div><h3 class="h4">Roditelj je deo procesa</h3>
          <p>Dete ne odrasta izolovano. Kada je potrebno, sarađujem sa roditeljima i povezujemo ono što primećujemo
            na susretima sa svakodnevnim životom deteta.</p></div>
      </div>
    </div>
  </div>
</section>

<!-- ===== DOMINA banner =================================================== -->
<section class="section section--tight bg-base">
  <div class="wrap">
    <div class="cta cta--light reveal" data-dominoes>
      <div class="split" style="align-items:center">
        <div>
          <p class="kicker">Trenutno aktuelno</p>
          <h2>DOMINA</h2>
          <p class="lead" style="margin-top:.9rem;max-width:44ch">Od stidljivog deteta do onog koje se lako povezuje,
            imenuje svoje emocije, postavlja zdrave granice i razvija kritičko mišljenje.</p>
          <p class="small" style="margin-top:1rem">Tromesečni online grupni program · 8–14 godina · grupe do osmoro dece</p>
          <div class="btn-row" style="margin-top:1.6rem">
            <a class="btn" href="domina.html">Saznaj više o DOMINI <span class="arr">&#8594;</span></a>
            <a class="btn btn--ghost" href="grupni-programi.html">Svi grupni programi</a>
          </div>
        </div>
        <div>
          <div class="frame frame--poster frame--tilt"><img src="assets/img/domina-plakat.webp" width="499" height="860" alt="DOMINA — online grupni program za decu od 8 do 14 godina: mala grupa (najviše 8 dece), 3 meseca sa 14 online radionica, 4 modula, podrška za roditelje, praktični alati i sertifikat" loading="lazy"></div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ===== Blog ============================================================ -->
<section class="section bg-base" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="kicker">Blog</p>
      <h2>Tekstovi za roditelje</h2>
      <p class="lead" style="margin-top:.8rem">O stidljivosti, emocijama, granicama i odnosima — bez dijagnoza i bez
        saveta koji zvuče lepo, a ne rade u kuhinji u pola osam uveče.</p>
    </div>
    <div class="posts">
      __POSTS__
    </div>
    <p style="margin-top:2rem"><a class="link" href="blog.html">Svi tekstovi <span class="arr">&#8594;</span></a></p>
  </div>
</section>

<!-- ===== Newsletter ====================================================== -->
<section class="section bg-surface">
  <div class="wrap split">
    <div class="reveal">
      <p class="kicker">Ostanimo u kontaktu</p>
      <p class="statement">Ne morate da čekate da se pojavi problem da biste pričali o <span class="circled">važnim</span> stvarima.</p>
    </div>
    <div class="reveal" data-d="1">
      <p class="lead" style="color:var(--ink)">Često pravim jednodnevne radionice. Ako želite da budete informisani o aktuelnim datumima i temama,
        ostavite svoj mejl. Povremeno šaljem i informacije o grupnim programima, besplatnim materijalima i
        sadržajima za roditelje.</p>
      <form class="news news--light" style="margin-top:1.4rem" name="novosti-naslovna" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-ajax data-success="Hvala, prijavljeni ste. Javljamo vam se kad bude novosti.">
        <input type="hidden" name="form-name" value="novosti-naslovna">
        <input type="hidden" name="subject" value="Prijava za novosti — Put oko sebe">
        <p hidden aria-hidden="true"><label>Ne popunjavati ovo polje: <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
        <label class="sr-only" for="news-mail">Vaš email</label>
        <input id="news-mail" name="Email" type="email" required placeholder="vas@email.com" autocomplete="email">
        <button class="btn" type="submit">Želim da ostanem u toku</button>
        <p class="form__msg" hidden role="status" aria-live="polite" style="grid-column:1/-1"></p>
      </form>
      <p class="tiny" style="margin-top:.9rem">Bez svakodnevnih mejlova i zatrpavanja inboxa.</p>
    </div>
  </div>
</section>

<!-- ===== Kontakt CTA ===================================================== -->
<section class="section section--tight bg-base">
  <div class="wrap">
    <div class="split reveal">
      <div>
        <p class="kicker">Imate pitanje?</p>
        <h2>Ako niste sigurni da li je neki oblik rada odgovarajući za vas ili vaše dete — pitajte.</h2>
      </div>
      <div class="stack">
        <p class="lead">Odgovaram lično na svaki upit. Nije potrebno da unapred znate šta tačno tražite.</p>
        <div class="btn-row">
          <a class="btn" href="kontakt.html">Pošalji upit <span class="arr">&#8594;</span></a>
          <a class="btn btn--ghost" href="__IG__" target="_blank" rel="noopener">Instagram</a>
        </div>
      </div>
    </div>
  </div>
</section>
"""


def _post(tag, href, title, excerpt, delay=0):
    d = ' data-d="%d"' % delay if delay else ""
    return ('<a class="post reveal"%s href="%s"><span class="tag">%s</span>'
            '<h3>%s</h3><p>%s</p>'
            '<span class="post__more">Pročitaj <span class="arr">&#8594;</span></span></a>'
            % (d, href, tag, title, excerpt))


POSTS = "".join([
    _post("Stidljivost", "blog/stidljivo-dete.html",
          "Stidljivo dete nije problem koji treba rešiti",
          "Zašto „biće mu bolje kad poraste“ nije plan i šta zapravo pomaže detetu koje se povlači.", 0),
    _post("Samopouzdanje", "blog/kako-dete-uci-da-kaze-ne.html",
          "Kako dete uči da kaže „ne“",
          "Granica nije drskost. Evo šta se dešava kada dete nikada ne vežba da odbije — i kako to menjamo.", 1),
    _post("Emocije", "blog/anksioznost-kod-dece.html",
          "Anksioznost kod dece — kada je briga više od brige",
          "Kako da prepoznate razliku između uobičajenog straha i anksioznosti koja detetu sužava svet.", 2),
])

BODY = (BODY
        .replace("__PRAZNICI__", praznici.HTML).replace("__TICKER__", TICKER)
        .replace("__ICON_IND__", ICON_IND)
        .replace("__ICON_GRP__", ICON_GRP)
        .replace("__ICON_SOS__", ICON_SOS)
        .replace("__ICON_KAR__", ICON_KAR)
        .replace("__POSTS__", POSTS)
        .replace("__IG__", "https://www.instagram.com/put.oko.sebe/"))

PAGES = [{
    "file": "index.html",
    "title": "Put oko sebe — Mina Stanić · online rad sa decom i mladima",
    "desc": ("Individualni i grupni online rad sa decom, tinejdžerima i mladima na emocijama, samopouzdanju, "
             "stidljivosti, strahovima, granicama i odnosima sa vršnjacima — uz saradnju sa roditeljima."),
    "body": BODY,
    "intro": True,
    "scripts": ["assets/js/intro.js", "assets/js/quiz.js", "assets/js/leptiri.js", "assets/js/domine.js", "assets/js/cicaglisa.js"],
    "jsonld": JSONLD,
}]
