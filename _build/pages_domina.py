# -*- coding: utf-8 -*-
"""DOMINA — landing strana programa."""

MODULI = [
    ("Emocionalna pismenost",
     "Sa ovog modula dete izlazi sa većom jasnoćom između onoga što oseća i načina na koji to pokazuje.",
     "Umesto besa zbog kog zalupi vrata, čućete: „Mama, uzbuđena sam jer sutra upoznajem novu drugaricu.“ "
     "ili „Baš sam se razočarao jer me danas nisu pozvali da se igram.“"),
    ("Zdravi odnosi",
     "Sa ovog modula dete izlazi sa boljim razumevanjem odnosa sa vršnjacima.",
     "Znaće da prepozna ko mu je pravi prijatelj, kada ga neko poštuje, a kada pokušava da ga iskoristi ili "
     "njime manipuliše."),
    ("Veštine komunikacije",
     "Sa ovog modula dete izlazi sa više sigurnosti da kaže ono što misli, zaštiti svoje granice i reši konflikt "
     "bez svađe ili povlačenja.",
     "Umesto da pristane jer ne zna kako da odbije, znaće da kaže: „Ne želim.“ bez osećaja krivice — ili "
     "„Ne sviđa mi se kada mi tako pričaš.“"),
    ("Kritičko mišljenje",
     "Sa ovog modula dete izlazi sa sposobnošću da ne prihvata sve što vidi ili čuje zdravo za gotovo, već da "
     "zastane, razmisli i donese sopstveni zaključak.",
     "Umesto „Svi u razredu imaju TikTok, moram i ja.“ počeće da se pita: „Kako ja znam da je to tačno?“ i "
     "„Da li je to stvarno moj izbor ili samo radim ono što rade drugi?“"),
]

MODULI_HTML = "".join(
    '<div class="step reveal"%s><span class="step__n" aria-hidden="true"></span><div>'
    '<h3 class="h4">%s</h3><p>%s</p><p style="font-style:italic">%s</p></div></div>'
    % ((' data-d="%d"' % min(i, 3)), t, a, b)
    for i, (t, a, b) in enumerate(MODULI)
)

DOBIJA = [
    ("14 online susreta", "Svaki drugi vikend, subotom i nedeljom od 17h, kroz tri meseca."),
    ("Individualno Zoom upoznavanje", "Kratak susret pre početka programa, ako dete to želi — da se upoznamo i skinemo tremu."),
    ("Skripta za svaki modul", "Materijal koji ostaje detetu i posle programa."),
    ("Gostujući masterclass", "Interaktivna radionica o snu, nezi tela, ishrani i osnovama prve pomoći — od diplomiranog farmaceuta Biljane Davidović (@tvojaapotekarka)."),
    ("Sertifikat o završenom programu", "Potvrda o učešću na kraju tri meseca."),
    ("Poklon: 1 individualni susret", "Individualni susret sa mnom nakon završetka programa."),
]

DOBIJA_HTML = "".join(
    '<article class="card reveal"%s><p class="card__num">%02d</p><h3 style="font-size:1.22rem">%s</h3><p>%s</p></article>'
    % ((' data-d="%d"' % (i % 3)), i + 1, t, d)
    for i, (t, d) in enumerate(DOBIJA)
)

FAQ = [
    ("Šta ako moje dete u početku ne želi da se prijavi?",
     "<p>Savetujem roditeljima da program ne predstavljaju kao mesto na kome dete „treba da se popravi“, već kao "
     "priliku da upozna nove drugare, učestvuje u zanimljivim aktivnostima i nauči veštine koje će mu koristiti u "
     "školi, prijateljstvima i svakodnevnom životu.</p>"
     "<p>Ako niste sigurni kako da razgovarate sa detetom o programu, rado ću vam dati smernice prilagođene njegovom "
     "uzrastu i temperamentu.</p>"),
    ("Šta ako moje dete nikoga ne poznaje u grupi?",
     "<p>Zapravo, većina dece dolazi sama i nikoga ne poznaje. To često bude i jedna od najvećih prednosti programa, "
     "jer svi kreću iz iste pozicije.</p>"
     "<p>Kroz pažljivo osmišljene aktivnosti deca se prirodno upoznaju, povezuju i grade osećaj pripadnosti, bez "
     "pritiska da se odmah otvore ili steknu prijatelje.</p>"),
    ("Šta ako dete propusti susret?",
     "<p>Dete dobija materijale i smernice kako bi moglo da nastavi da prati program.</p>"
     "<p>Pošto je u pitanju grupni proces, propuštena radionica se ne nadoknađuje individualnom seansom niti se cena "
     "umanjuje. Zbog privatnosti dece i prirode grupnog rada, radionice se ne snimaju i snimci se ne prosleđuju.</p>"),
    ("Šta ako dete odluči da prekine program?",
     "<p>Volela bih da svako dete ostane sa nama do kraja programa kako bi dobilo sve benefite, ali razumem da se "
     "ponekad okolnosti promene.</p>"
     "<p>Ako odustanete pre početka programa, rezervaciona uplata se ne vraća, dok ostatak programa ne plaćate. "
     "Ako dete odustane tokom programa, naplaćuju se samo završeni i započeti meseci. Na primer, ukoliko dete prekine "
     "program tokom drugog meseca, plaća se prvi mesec i započeti drugi mesec, dok se treći mesec ne naplaćuje.</p>"),
    ("Šta ako radionica bude otkazana?",
     "<p>Ako ja budem prinuđena da otkažem neku radionicu, biće ponuđen zamenski termin koji svima iz grupe odgovara.</p>"
     "<p>U slučaju da program iz organizacionih razloga sa moje strane ne može biti održan, sve uplate za neodržani deo "
     "programa biće vraćene ili ćemo, uz Vašu saglasnost, dogovoriti odgovarajuću zamenu.</p>"),
    ("Šta nam je potrebno od opreme?",
     "<p>Stabilna internet konekcija i provera opreme pre susreta — preporuka su laptop i slušalice.</p>"
     "<p>Tehnički problemi na strani učesnika zbog kojih dete ne uspe da prisustvuje radionici tretiraju se kao izostanak.</p>"),
]

FAQ_HTML = "".join(
    "<details><summary>%s</summary><div>%s</div></details>" % (q, a) for q, a in FAQ
)

BODY = """
<section data-dominoes class="page-head">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Početna</a> · <a href="grupni-programi.html">Grupni programi</a> · DOMINA</p>
    <div class="hero__grid" style="align-items:center">
      <div class="reveal is-in">
        <span class="eyebrow">tromesečni online razvojni program · 2–8. razred</span>
        <h1 style="font-size:clamp(3rem,1.5rem + 6vw,5.6rem);letter-spacing:-.02em">DOMINA</h1>
        <p class="statement" style="margin-top:1rem;font-size:clamp(1.3rem,1rem + 1.5vw,1.9rem)">
          Od <span class="squiggle">stidljivog deteta</span> do onog koje se lako povezuje, imenuje svoje emocije
          i razvija kritičko mišljenje.</p>
        <p class="lead" style="margin-top:1.4rem">Grupe do osmoro dece · svaki drugi vikend · 14 online susreta</p>
        <div class="btn-row" style="margin-top:1.8rem">
          <a class="btn" href="kontakt.html?usluga=domina">Prijavi svoje dete <span class="arr">→</span></a>
          <a class="btn btn--ghost" href="#cena">Cena i termini</a>
        </div>
      </div>
      <div class="hero__media reveal" data-d="1">
        <div class="hero__blob" aria-hidden="true"></div>
        <div class="hero__photo"><img src="assets/img/domina-2.webp" width="900" height="1150"
          alt="Deca sa sertifikatima sa DOMINA radionice" loading="lazy"></div>
        <span class="badge badge--tl">Početak: 26. 9. 2026.</span>
      </div>
    </div>
  </div>
</section>

<!-- ===== Da li je ovo za tvoje dete ====================================== -->
<section class="section bg-dark">
  <!-- Veliki upitnik u pozadini: visi odozgo i njiše se levo-desno -->
  <div class="qmark" aria-hidden="true"><svg viewBox="0 0 160 240"><path d="M28 78C28 38 56 14 84 14c30 0 54 20 54 52 0 24-14 38-32 52-16 12-24 22-24 42v12" fill="none" stroke="currentColor" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/><circle cx="82" cy="212" r="13" fill="currentColor"/></svg></div>
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="eyebrow">pre nego što krenemo…</span>
      <h2>Kako da znaš da je ovo <span class="hi">baš za tvoje dete</span>?</h2>
    </div>
    <div class="split">
      <div class="reveal stack">
        <p class="lead">Posmatraš svoje dete na igralištu kako čeka, dok sva druga deca igraju žmurke.</p>
        <p>Kod kuće priča bez prestanka, nauči lekciju do zadnjeg slova — a onda se pojavi u školi i plaši se da
          izgovori i jednu reč. Dobije nižu ocenu samo zato što nije ispričalo sve što je naučilo.</p>
        <p>Ako ga neko ne izabere u timu. Ako ga drug ne pozove napolje. Ako neko ne odgovori na poruku.
          Danima razmišlja o tome.</p>
        <p>Ponekad ti se čini da više razmišlja šta će drugi misliti nego šta ono zapravo želi.</p>
      </div>
      <div class="reveal stack" data-d="1">
        <p class="hand" style="font-size:1.6rem">I onda se pitaš…</p>
        <ul class="dots" style="font-size:1.05rem">
          <li>Kako će jednog dana otići samo u srednju školu?</li>
          <li>Kako će upoznati nove prijatelje?</li>
          <li>Kako će znati da kaže „ne“ kada bude stvarno važno?</li>
        </ul>
        <div class="pullquote" style="background:rgba(255,250,199,.1);border-color:rgba(255,250,199,.3);margin-top:1.5rem">
          <p style="font-family:var(--f-display);font-size:1.2rem;line-height:1.35;color:var(--cream)">
            I ono pitanje koje većina roditelja nikada ne izgovori naglas: da li će umeti da ostane svoje kada svi oko
            njega budu govorili drugačije?</p>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ===== Zamisli ========================================================= -->
<section data-dominoes class="section">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="kicker">A sada zamisli</p>
      <h2>Da za samo tri meseca…</h2>
    </div>
    <div class="grid g-2">
      <div class="card card--warm reveal"><p class="card__num">Zamisli</p>
        <p style="color:var(--ink)">…da tvoje dete dođe iz škole i, umesto uobičajenog „Bilo je dobro.“, kaže:
          <strong>„Danas sam bio tužan jer me drug nije pozvao da sednem pored njega.“</strong> Zato što je naučilo da
          prepozna i imenuje ono što oseća.</p></div>
      <div class="card reveal" data-d="1"><p class="card__num">Zamisli</p>
        <p>…da prvi put priđe novom detetu u parku. Zato što sada zna kako da napravi taj prvi korak.</p></div>
      <div class="card reveal" data-d="1"><p class="card__num">Zamisli</p>
        <p>…da ga neko nagovara da uradi nešto što ne želi. A ono mirno kaže: <strong>„Ne, ne želim.“</strong>
          Bez osećaja krivice. Bez straha da će zbog toga ostati samo.</p></div>
      <div class="card card--dark reveal" data-d="2"><p class="card__num">Zamisli</p>
        <p>…da prepozna trenutak kada igra više nije igra. Kada zadirkivanje preraste u ponižavanje. Kada prijateljstvo
          prestane da bude zdravo — i da zna kako da zaštiti sebe.</p></div>
    </div>
    <p class="statement center reveal" style="margin-top:3rem;max-width:22ch;margin-inline:auto">
      Dete koje ne bira popularnost po svaku cenu, već <span class="circled">poštovanje.</span></p>
  </div>
</section>

<!-- ===== Zašto DOMINA ==================================================== -->
<section data-path class="section bg-sand">
  <div class="wrap split split--rev">
    <div class="reveal" data-d="1">
      <div class="frame frame--arch frame--tall"><img src="assets/img/radionica-2.webp" width="900" height="1200"
        alt="Mina Stanić na radionici" loading="lazy"></div>
    </div>
    <div class="reveal">
      <p class="kicker">Zašto baš DOMINA</p>
      <h2>Nastala je kao put.</h2>
      <div class="stack" style="margin-top:1.3rem">
        <p class="lead">Jer dete ne može preko noći da postane sigurnije u sebe. Baš kao što ni domina ne može da
          pokrene ceo niz ako prethodno nije pažljivo postavljena.</p>
        <p>DOMINA je nastala iz mog višegodišnjeg iskustva u grupnom, online i uživo radu sa decom. Kroz razgovore sa
          roditeljima i u radu jedan na jedan primetila sam da se iste teme iznova ponavljaju — stidljivost,
          nesigurnost, teškoće u sklapanju prijateljstava, strah od greške, pritisak vršnjaka, manjak samopouzdanja.</p>
        <p>Zato sam odlučila da sve ono što se u praksi pokazalo vrednim objedinim u jedan program: program u kome
          deca razvijaju veštine kroz razgovor, iskustvo, igru i međusobno povezivanje. Gde shvataju da nisu jedina
          koja imaju iste dileme i strahove.</p>
        <p>Zato program traje tri meseca i vodi dete kroz <strong>četiri modula</strong> koji se prirodno nadovezuju
          jedan na drugi.</p>
      </div>
    </div>
  </div>
</section>

<!-- ===== Moduli ========================================================== -->
<section data-dominoes class="section">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="kicker">Moduli</p>
      <h2>Kako izgleda šesti po redu DOMINA program?</h2>
    </div>
    <div class="steps">__MODULI__</div>
  </div>
</section>

<!-- ===== Kako radimo ===================================================== -->
<section class="section bg-dark">
  <div class="wrap split">
    <div class="reveal">
      <p class="kicker" style="color:var(--butter-2)">Kako radimo</p>
      <h2>Male grupe, velika razlika</h2>
      <div class="stack" style="margin-top:1.3rem">
        <p class="lead">DOMINA nije program u kome je dete samo još jedno ime na spisku. Grupe su male — <strong>do
          osmoro dece</strong> — kako bi svako dobilo prostor da bude viđeno, saslušano i uključeno.</p>
        <p>Kreiram emocionalno bezbedno okruženje u kome dete može da se otvori u meri u kojoj želi, bez pritiska.
          Važno mi je da izgradimo odnos poverenja, jer se najvažnije stvari ne dešavaju onda kada dete „mora“ da
          priča, već kada oseti da je dovoljno sigurno da to samo poželi.</p>
        <p>Tokom svake radionice pažljivo pratim grupu. Primećujem kada je nekome neprijatno, kada se stidi, kada mu
          opada koncentracija ili kada mu je potreban drugačiji pristup. Deca učestvuju onoliko koliko su u tom
          trenutku spremna — i oba načina su potpuno u redu.</p>
      </div>
    </div>
    <div class="reveal" data-d="1">
      <div class="frame frame--sq"><img src="assets/img/radionica-ruke.webp" width="1000" height="1000"
        alt="Deca sa podignutim rukama na radionici" loading="lazy"></div>
      <div class="note" style="margin-top:1.4rem">Ukoliko dete želi, možemo zakazati i kratak individualni Zoom susret
        pre početka programa — prilika da se upoznamo, da dete oseti moj način rada i da zajedno otklonimo eventualnu tremu.</div>
    </div>
  </div>
</section>

<!-- ===== Šta dete dobija ================================================= -->
<section class="section">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="kicker">Šta tvoje dete dobija</p>
      <h2>Tri meseca, uz bezbedno i stručno vođstvo</h2>
    </div>
    <div class="grid g-3">__DOBIJA__</div>

    <div class="cta reveal" style="margin-top:clamp(2.5rem,5vw,4rem)">
      <p class="kicker" style="color:var(--butter-2)">Bonus podrška za celu porodicu</p>
      <h2>Ono što dete uči na programu — nastavljate i kod kuće</h2>
      <div class="grid g-2" style="margin-top:1.8rem">
        <div><h3 class="h4" style="color:var(--butter-2)">E-book</h3>
          <p style="color:rgba(253,250,239,.78)">„Kako da podržim svoje dete u razvoju kritičkog mišljenja?“ —
            praktičan vodič sa konkretnim smernicama.</p></div>
        <div><h3 class="h4" style="color:var(--butter-2)">Masterclass za roditelje</h3>
          <p style="color:rgba(253,250,239,.78)">„Šta kada se desi svađa u kući?“ — alati kako da reagujete kada je
            napeto, a ne kada je već kasno.</p></div>
      </div>
    </div>
  </div>
</section>

<!-- ===== Cena ============================================================ -->
<!-- ===== Iskustva roditelja ============================================== -->
<section data-dominoes class="section bg-warm-soft">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="kicker">Utisci</p>
      <h2>Iskustva roditelja sa 5 prethodnih programa</h2>
    </div>
    <div class="quotes">
      <figure class="quote reveal"><blockquote>Kao roditelju mi je mnogo značilo što su teme prilagođene stvarnim situacijama sa kojima se deca danas susreću, a ne ostaju samo na teoriji.</blockquote><figcaption>Roditelj polaznika</figcaption></figure>
      <figure class="quote reveal" data-d="1"><blockquote>Topla preporuka roditeljima koji žele da svom detetu pruže dodatnu podršku u razvoju, razumevanju sebe i suočavanju sa svakodnevnim izazovima.</blockquote><figcaption>Roditelj polaznika</figcaption></figure>
      <figure class="quote reveal" data-d="2"><blockquote>Kroz program je postala samostalnija, kreativnija i slobodnija. Posebno primećujem napredak u načinu na koji komunicira i izražava ono što oseća.</blockquote><figcaption>Roditelj polaznika</figcaption></figure>
      <figure class="quote reveal"><blockquote>&hellip;oduševljen, prepun utisaka, novih saznanja i pogleda na svoje i tuđe emocije. Posle jučerašnje radionice je izašao sa širokim osmehom od uva do uva.</blockquote><figcaption>Roditelj polaznika</figcaption></figure>
      <figure class="quote reveal" data-d="1"><blockquote>Sviđa mu se što ih pažljivo slušate i dajete korisne savete. Divno s njima razgovarate i objašnjavate kako da prevaziđu sve promene emocija.</blockquote><figcaption>Roditelj polaznika</figcaption></figure>
      <figure class="quote reveal" data-d="2"><blockquote>Tebi najlepše hvala, baš sam oduševljena tvojim pristupom i kako si to sve lepo kreirala i izuzetno korisne teme za decu.</blockquote><figcaption>Roditelj polaznika</figcaption></figure>
    </div>
  </div>
</section>

<section class="section bg-sand" id="cena">
  <!-- Jedna velika domina u pozadini, bez kretanja -->
  <div class="bigdom" aria-hidden="true"><svg viewBox="0 0 50 96"><rect x="1.5" y="1.5" width="47" height="93" rx="9" fill="#F3DC92" stroke="#8F7328" stroke-opacity=".5" stroke-width="1.6"/><path d="M8 48h34" stroke="#8F7328" stroke-opacity=".55" stroke-width="1.6" stroke-linecap="round"/><g fill="#8F7328" fill-opacity=".8"><circle cx="13" cy="12" r="4.4"/><circle cx="25" cy="24" r="4.4"/><circle cx="37" cy="36" r="4.4"/><circle cx="13" cy="60" r="4.4"/><circle cx="37" cy="60" r="4.4"/><circle cx="25" cy="72" r="4.4"/><circle cx="13" cy="84" r="4.4"/><circle cx="37" cy="84" r="4.4"/></g></svg></div>
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="kicker">Cena i tehničke informacije</p>
      <h2>Sve što treba da znate pre prijave</h2>
    </div>

    <div class="grid g-2">
      <div class="reveal">
        <div class="price" style="flex-direction:column;align-items:flex-start;gap:1.2rem">
          <div class="price__item"><span class="price__label">Cena programa</span>
            <span class="price__value">170 € mesečno · ukupno 510 €</span></div>
          <div class="price__item"><span class="price__label">Rezervaciona uplata</span>
            <span class="price__value">100 €</span></div>
          <p class="tiny" style="color:var(--ink-soft)">Rezervaciona uplata uračunava se u cenu programa i nije dodatni
            trošak. Potrebno je izvršiti je u roku od 7 dana od popunjavanja prijave; mesto se smatra konačno
            rezervisanim nakon evidentirane uplate. U slučaju odustajanja rezervaciona uplata se ne vraća.</p>
          <a class="btn" href="kontakt.html?usluga=domina">Prijavi svoje dete <span class="arr">→</span></a>
        </div>
      </div>
      <div class="reveal" data-d="1">
        <ul class="check">
          <li><strong>Format:</strong> online, Zoom</li>
          <li><strong>Trajanje programa:</strong> 3 meseca</li>
          <li><strong>Termini:</strong> svaki drugi vikend, subotom i nedeljom od 17h</li>
          <li><strong>Trajanje susreta:</strong> mlađa grupa 60 minuta · starija grupa 90 minuta</li>
          <li><strong>Grupe:</strong> 2–4. razred i 5–8. razred</li>
          <li><strong>Broj dece u grupi:</strong> do 8</li>
        </ul>
        <h3 class="h4" style="margin-top:1.8rem">Datumi radionica</h3>
        <p class="small" style="margin-top:.5rem">26. i 27. septembar · 10. i 11. oktobar · 24. i 25. oktobar ·
          7. i 8. novembar · 21. i 22. novembar · 5. i 6. decembar · 19. i 20. decembar</p>
      </div>
    </div>
  </div>
</section>

<!-- ===== FAQ ============================================================= -->
<section class="section">
  <!-- Veliki upitnik u pozadini: visi odozgo i njiše se levo-desno -->
  <div class="qmark qmark--light" aria-hidden="true"><svg viewBox="0 0 160 240"><path d="M28 78C28 38 56 14 84 14c30 0 54 20 54 52 0 24-14 38-32 52-16 12-24 22-24 42v12" fill="none" stroke="currentColor" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/><circle cx="82" cy="212" r="13" fill="currentColor"/></svg></div>
  <div class="wrap wrap-narrow" style="padding-inline:0">
    <div class="sec-head reveal">
      <p class="kicker">Česta pitanja</p>
      <h2>Najčešća pitanja roditelja sa prethodnih grupa</h2>
    </div>
    <div class="acc reveal">__FAQ__</div>
  </div>
</section>

<!-- ===== Ko stoji iza ==================================================== -->
<section class="section bg-dark">
  <!-- Jedna velika domina u pozadini, bez kretanja -->
  <div class="bigdom bigdom--mina" aria-hidden="true"><svg viewBox="0 0 50 96"><rect x="1.5" y="1.5" width="47" height="93" rx="9" fill="#F3DC92" stroke="#8F7328" stroke-opacity=".5" stroke-width="1.6"/><path d="M8 48h34" stroke="#8F7328" stroke-opacity=".55" stroke-width="1.6" stroke-linecap="round"/><g fill="#8F7328" fill-opacity=".8"><circle cx="13" cy="12" r="4.4"/><circle cx="25" cy="24" r="4.4"/><circle cx="37" cy="36" r="4.4"/><circle cx="13" cy="60" r="4.4"/><circle cx="37" cy="60" r="4.4"/><circle cx="25" cy="72" r="4.4"/><circle cx="13" cy="84" r="4.4"/><circle cx="37" cy="84" r="4.4"/></g></svg></div>
  <div class="wrap split split--rev">
    <div class="reveal" data-d="1">
      <div class="frame frame--arch frame--tall"><img src="assets/img/mina-bela.webp" width="900" height="1200"
        alt="Mina Stanić, porodični savetnik" loading="lazy"></div>
    </div>
    <div class="reveal">
      <p class="kicker" style="color:var(--butter-2)">Ko stoji iza programa</p>
      <h2>Mina.</h2>
      <div class="stack" style="margin-top:1.3rem">
        <p class="lead">Porodični sam savetnik i radim sa decom i njihovim roditeljima. Ali pre svega toga, bila sam
          dete koje je mnogo razmišljalo. Koje je više puta prećutalo ono što misli nego što je to izgovorilo naglas.</p>
        <p>Zbog toga danas veoma dobro znam da se iza stidljivosti, povlačenja ili ugađanja drugima često ne krije
          „problematično dete“, već dete koje samo još nije dobilo prostor da upozna sebe i poveruje sebi.</p>
        <p>Ovo će biti <strong>šesta generacija</strong> dece sa kojom radim kroz ovakav grupni koncept. Zahvaljujući
          tome danas znam kako da i najvažnije teme približim deci na način koji razumeju — kroz igru, istraživanje,
          greške i pitanja.</p>
      </div>
      <a class="link" style="margin-top:1.6rem" href="o-meni.html">Više o meni <span class="arr">→</span></a>
    </div>
  </div>
</section>

<!-- ===== Završni CTA ===================================================== -->
<section data-dominoes class="section">
  <div class="wrap">
    <div class="center reveal" style="max-width:34ch;margin-inline:auto">
      <p class="statement">Ne želim da tvoje dete postane neko drugi. Želim da nauči da bude sigurno u to
        <span class="circled">ko već jeste.</span></p>
      <p class="lead" style="margin-top:1.4rem">Zato u DOMINI ne menjamo dete. Pomažemo mu da razvije veštine koje će
        nositi sa sobom i kada se program završi.</p>
      <div class="btn-row" style="justify-content:center;margin-top:2rem">
        <a class="btn" href="kontakt.html?usluga=domina">Prijavi svoje dete <span class="arr">→</span></a>
        <a class="btn btn--ghost" href="kontakt.html">Imam pitanje</a>
      </div>
    </div>
  </div>
</section>
"""

BODY = (BODY.replace("__MODULI__", MODULI_HTML)
            .replace("__DOBIJA__", DOBIJA_HTML)
            .replace("__FAQ__", FAQ_HTML))

PAGES = [{
    "file": "domina.html",
    "title": "DOMINA — grupni program za decu 8–14 godina | Put oko sebe",
    "desc": ("Od stidljivog deteta do onog koje se lako povezuje, imenuje emocije, postavlja granice i razvija "
             "kritičko mišljenje. Male online grupe do osmoro dece, 14 susreta, četiri modula."),
    "body": BODY,
    "scripts": ["assets/js/domine.js", "assets/js/put.js"],
}]
