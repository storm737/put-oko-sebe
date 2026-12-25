# -*- coding: utf-8 -*-
"""O meni i Kontakt."""

EDU = [
    "Porodični savetnik",
    "Diplomirani komunikolog",
    "NLP trener za decu i mlade",
    "Trener emocionalne pismenosti",
    "Trener upravljanja stresom",
    "Transakciona analiza u radu sa decom i mladima",
    "CCPT — terapija igrom",
    "Psihopatologija dece i adolescenata",
    "Psihosomatika",
    "Karijerno savetovanje",
]

EDU_HTML = "".join("<li>%s</li>" % e for e in EDU)

O_MENI = """
<section class="page-head">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Početna</a> · O meni</p>
    <div class="hero__grid" style="align-items:center">
      <div class="reveal is-in">
        <span class="eyebrow">porodični savetnik · komunikolog</span>
        <h1>Ćao, ja sam <span class="squiggle">Mina.</span></h1>
        <p class="lead" style="margin-top:1.3rem">Komunikolog sam i porodični savetnik, a najviše radim sa decom i
          mladima koji mnogo toga osećaju, ali ne uspevaju uvek to i da pokažu.</p>
      </div>
      <div class="hero__media reveal" data-d="1">
        <div class="hero__blob" aria-hidden="true"></div>
        <div class="hero__photo"><img src="assets/img/mina-o-meni.webp" width="900" height="1200"
          alt="Mina Stanić" loading="lazy"></div>
      </div>
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="grid g-2 reveal">
      <ul class="dots" style="font-size:1.06rem">
        <li>Sa stidljivom decom.</li>
        <li>Sa onom koja se plaše greške.</li>
        <li>Sa decom koja se prilagođavaju da bi bila prihvaćena.</li>
      </ul>
      <ul class="dots" style="font-size:1.06rem">
        <li>Sa tinejdžerima koji pokušavaju da pronađu svoje mesto među drugima.</li>
        <li>I sa roditeljima koji se nekada samo pitaju: <em>Da li da reagujem ili da pustim?</em></li>
      </ul>
    </div>
  </div>
</section>

<!-- ===== Kako je nastao ================================================== -->
<section class="section bg-sand">
  <div class="wrap split">
    <div class="reveal">
      <p class="kicker">Priča</p>
      <h2>Kako je nastao Put oko sebe?</h2>
      <div class="stack" style="margin-top:1.3rem">
        <p class="lead">Dugo sam mislila da je stidljivost jednostavno deo mene.</p>
        <p>Bila sam ono dete koje će pre reći „Svejedno mi je“ nego rizikovati da nekome zasmeta ono što zapravo želi.
          Dete koje će ćutati kada mu nešto ne prija. Koje će se prilagoditi. Koje će mnogo toga prvo prevrnuti po
          svojoj glavi pre nego što izgovori naglas.</p>
        <p>Kasnije sam shvatila koliko takve, naizgled sitne stvari, mogu da putuju sa nama kroz odrastanje.</p>
        <p>Moja anksioznost me je kao mladu osobu dovela i do psihoterapije. A upravo kroz lični rad, obrazovanje i
          kasnije edukacije počela sam mnogo bolje da razumem ono dete koje sam nekada bila.</p>
        <p>I negde na tom putu nastao je <strong>Put oko sebe</strong> — ne iz ideje da dete treba menjati da bi bilo
          glasnije, hrabrije ili „lakše“ za okolinu. Nego iz ideje da dete treba da upozna sebe dovoljno dobro da
          njegova stidljivost, strah ili potreba da bude prihvaćeno ne odlučuju umesto njega.</p>
      </div>
    </div>
    <div class="reveal" data-d="1">
      <div class="pullquote">
        <p class="statement" style="font-size:clamp(1.4rem,1.1rem + 1.6vw,2.1rem);color:var(--ink)">
          Najvažniji putevi ponekad ne vode dalje. Nego dublje.</p>
        <p style="margin-top:1.2rem;color:var(--ink)">Put oko sebe predstavlja upoznavanje sebe, ali i sveta i ljudi
          oko sebe. Razumevanje svojih emocija, odnosa, granica i potreba — svega onoga što nosimo sa sobom dok
          odrastamo.</p>
      </div>
      <p class="statement" style="margin-top:2rem">Jer dete koje poznaje sebe ne mora ceo život da traži
        <span class="circled">dozvolu</span> drugih da bude ono što jeste.</p>
      <div class="photo-small">
        <div class="frame frame--tilt"><img src="assets/img/mina-mala-1.webp" width="800" height="1000" alt="Mina Stanić kao mala devojčica sa lutkom" loading="lazy"></div>
        <div class="frame frame--tilt2"><img src="assets/img/mina-mala-2.webp" width="800" height="1000" alt="Mina Stanić kao mala devojčica u narodnoj nošnji" loading="lazy"></div>
      </div>
      <p class="photo-note">ono dete o kome pišem — ja kao mala</p>
    </div>
  </div>
</section>

<!-- ===== Manifest ======================================================== -->
<section class="section bg-dark" id="manifest">
  <div class="wrap">
    <div class="split">
      <div class="reveal stack">
        <p>Ne radim sa decom da bi postala poslušnija.</p>
        <p>Ne učim ih da nikada ne budu ljuta, tužna, ljubomorna ili uplašena.</p>
        <p>Ne želim ni da stidljivo dete preko noći postane najglasnije u odeljenju.</p>
      </div>
      <div class="reveal" data-d="1">
        <ul class="check" style="font-size:1.04rem">
          <li>Želim da dete može da kaže <strong>NE</strong>, čak i kada će se neko zbog toga naljutiti.</li>
          <li>Da može da pogreši bez osećaja da zbog greške manje vredi.</li>
          <li>Da prepozna šta oseća pre nego što ga emocija potpuno preplavi.</li>
          <li>Da ume da preispita ono što mu drugi govore — pa i ono što mu govore odrasli.</li>
          <li>Da bude dobro prema drugima, a da zbog toga ne napusti sebe.</li>
        </ul>
      </div>
    </div>
    <p class="statement center reveal" style="margin-top:clamp(2.5rem,5vw,4rem);max-width:26ch;margin-inline:auto">
      Da ne odrasta sa idejom da mora da postane neko drugi da bi zaslužilo svoje mesto među ljudima.</p>
  </div>
</section>

<!-- ===== Kako izgleda rad ================================================ -->
<section class="section" data-butterflies>
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="kicker">Pristup</p>
      <h2>Kako izgleda rad sa mnom?</h2>
    </div>
    <div class="steps">
      <div class="step reveal"><span class="step__n" aria-hidden="true"></span>
        <div><h3 class="h4">Odnos pre tehnike</h3>
          <p>Dete ne mora da mi veruje zato što sam odrasla osoba. Poverenje gradimo. Zato ne forsiram dete da priča
            ili se otvori pre nego što bude spremno.</p></div></div>
      <div class="step reveal" data-d="1"><span class="step__n" aria-hidden="true"></span>
        <div><h3 class="h4">Ne „popravljam“ dete</h3>
          <p>Pokušavam da razumemo šta se iza određenog ponašanja nalazi — emocija, potreba, strah ili iskustvo.</p></div></div>
      <div class="step reveal" data-d="2"><span class="step__n" aria-hidden="true"></span>
        <div><h3 class="h4">Ne postoji jedna vežba za svako dete</h3>
          <p>Nekada razgovaramo. Nekada crtamo. Nekada se igramo. Koristimo metafore, priče, kreativne materijale i
            konkretne vežbe. Način rada prilagođavam detetu, a ne dete metodi.</p></div></div>
      <div class="step reveal" data-d="3"><span class="step__n" aria-hidden="true"></span>
        <div><h3 class="h4">Roditelj je deo procesa</h3>
          <p>Dete ne odrasta izolovano. Kada je potrebno, sarađujem sa roditeljima i povezujemo ono što primećujemo na
            susretima sa svakodnevnim životom deteta.</p></div></div>
    </div>
  </div>
</section>

<!-- ===== Van seanse ====================================================== -->
<section class="section">
  <div class="wrap split split--rev">
    <div class="reveal" data-d="1">
      <div class="photo-mosaic">
        <div class="frame"><img src="assets/img/mina-sneg.webp" width="900" height="1200" alt="Mina Stanić na zimskoj šetnji" loading="lazy"></div>
        <div class="frame"><img src="assets/img/mina-zalazak.webp" width="900" height="1200" alt="Mina Stanić na moru u zalasku sunca" loading="lazy"></div>
        <div class="frame"><img src="assets/img/mina-pas.webp" width="900" height="1200" alt="Mina Stanić sa svojim psom" loading="lazy"></div>
        <div class="frame"><img src="assets/img/mina-konj.webp" width="900" height="1200" alt="Mina Stanić sa konjem u štali" loading="lazy"></div>
        <div class="frame frame--span2"><img src="assets/img/mina-tv.webp" width="900" height="600" alt="Mina Stanić u TV emisiji" loading="lazy"></div>
      </div>
    </div>
    <div class="reveal">
      <p class="kicker">Malo ličnije</p>
      <h2>A ko je Mina van seanse?</h2>
      <ul class="dots" style="margin-top:1.4rem;font-size:1.04rem">
        <li>Visoko sam senzitivna i još uvek učim da baš ne moram sve da analiziram 17 puta.</li>
        <li>Jesen počinjem da čekam verovatno još početkom avgusta.</li>
        <li>Pišem. Put oko sebe postoji i van savetovališta — kao zbirka mojih tekstova o odrastanju, odnosima,
          lutanju i vraćanju sebi.</li>
        <li>I sama sam prošla godine ličnog rada i psihoterapije, zbog čega „rad na sebi“ za mene nikada nije bio
          samo stručni izraz.</li>
      </ul>
      <a class="link" style="margin-top:1.6rem" href="blog.html">Pročitaj tekstove <span class="arr">→</span></a>
    </div>
  </div>
</section>

<!-- ===== Obrazovanje ===================================================== -->
<section class="section bg-dark">
  <div class="wrap split">
    <div class="reveal">
      <p class="kicker" style="color:var(--butter-2)">Obrazovanje i edukacije</p>
      <h2>Iza mog rada stoji mnogo učenja. Ali ne i jedna metoda.</h2>
      <div class="stack" style="margin-top:1.3rem">
        <p>Kada sam počela da se edukujem za rad sa decom i mladima, brzo sam shvatila da ne želim da naučim jednu
          tehniku koju ću primenjivati na svako dete.</p>
        <p>Terapija igrom me je naučila koliko dete može da kaže i onda kada ne govori direktno o problemu.
          Transakciona analiza mi pomaže da bolje razumem odnose i komunikaciju. Znanja iz emocionalne pismenosti
          koristim kada učimo da prepoznamo, imenujemo i izrazimo ono što osećamo. Psihosomatika mi daje dodatni okvir
          kada se ono što dete proživljava pokazuje i kroz telo. A porodično savetovanje me stalno vraća na širu
          sliku — dete nikada ne posmatram izolovano.</p>
      </div>
      <p class="statement" style="margin-top:2rem;font-size:clamp(1.3rem,1.05rem + 1.3vw,1.9rem)">
        Ne biram dete prema metodi koju znam. Biram ono što znam prema detetu koje je ispred mene.</p>
    </div>
    <div class="reveal" data-d="1">
      <h3 class="h4" style="color:var(--butter-2);margin-bottom:1rem">Edukacije i zvanja</h3>
      <ul class="dots">__EDU__</ul>
      <div class="note" style="margin-top:1.6rem">
        Moje formalno obrazovanje čine studije komunikologije na <strong>Fakultetu za medije i komunikacije</strong>
        i edukacija za porodičnog savetnika na <strong>Akademiji za humani razvoj</strong>, uz kontinuirane stručne
        edukacije za rad sa decom, adolescentima i porodicom.
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="cta reveal">
      <div class="split" style="align-items:center">
        <div>
          <h2>Ako niste sigurni odakle da počnete — pitajte.</h2>
        </div>
        <div>
          <p class="lead" style="color:rgba(253,250,239,.8)">Odgovaram lično na svaki upit. Nije potrebno da unapred
            znate šta tačno tražite.</p>
          <div class="btn-row" style="margin-top:1.6rem">
            <a class="btn btn--warm" href="kontakt.html">Pošalji upit <span class="arr">→</span></a>
            <a class="btn btn--outline-light" href="index.html#putokaz-sekcija">Uradi upitnik</a>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>
"""

O_MENI = O_MENI.replace("__EDU__", EDU_HTML)

# ============================================================================
#  KONTAKT
# ============================================================================
KONTAKT_JS = """<script>
(function(){
  var map = {
    individualni:['Individualni rad','Upit — individualni rad'],
    mladi:['Individualni rad sa mladima','Upit — individualni rad sa mladima'],
    grupni:['Grupni program','Upit — grupni program'],
    domina:['Program DOMINA','Prijava — program DOMINA'],
    sos:['SOS za roditelje','SOS pitanje'],
    kartice:['Veliki i Mali razgovori (kartice)','Porudžbina — Veliki i Mali razgovori'],
    masterclass:['Masterclass za roditelje','Upit — masterclass']
  };
  var q = new URLSearchParams(location.search).get('usluga');
  if(!q || !map[q]) return;
  var sel = document.getElementById('usluga');
  if(sel){ sel.value = map[q][0]; }
  var form = document.getElementById('kontakt-forma');
  if(form){ var sj = form.querySelector('input[name="subject"]'); if(sj){ sj.value = map[q][1] + ' — sa sajta'; } }
  var h = document.getElementById('kontakt-najava');
  if(h){ h.hidden = false; h.textContent = 'Vaš upit se odnosi na: ' + map[q][0] + '.'; }
})();
</script>"""

KONTAKT = """
<section class="page-head">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Početna</a> · Kontakt</p>
    <div class="split" style="align-items:end">
      <div class="reveal is-in">
        <span class="eyebrow">javite se slobodno</span>
        <h1>Imate pitanje?</h1>
      </div>
      <div class="reveal" data-d="1">
        <p class="lead">Ako niste sigurni da li je neki oblik rada odgovarajući za vas ili vaše dete, možete mi se
          javiti. Odgovaram lično na svaki upit.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap split">
    <div class="reveal">
      <h2 style="font-size:clamp(1.5rem,1.2rem + 1.2vw,2rem)">Pošaljite upit</h2>
      <p class="small" id="kontakt-najava" hidden style="margin-top:.7rem;font-weight:700;color:var(--clay-ink)"></p>

      <form class="form" id="kontakt-forma" style="margin-top:1.4rem" name="kontakt" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-ajax>
        <input type="hidden" name="form-name" value="kontakt">
        <input type="hidden" name="subject" value="Upit sa sajta — Put oko sebe">
        <p hidden aria-hidden="true"><label>Ne popunjavati ovo polje: <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
        <div class="form__row">
          <div class="field">
            <label for="ime">Ime i prezime <span class="req"></span></label>
            <input id="ime" name="Ime i prezime" type="text" required autocomplete="name">
          </div>
          <div class="field">
            <label for="mail">Email <span class="req"></span></label>
            <input id="mail" name="Email" type="email" required autocomplete="email">
          </div>
        </div>

        <div class="form__row">
          <div class="field">
            <label for="zakoga">Za koga tražite podršku?</label>
            <select id="zakoga" name="Za koga">
              <option value="">— izaberite —</option>
              <option>Za dete do 10 godina</option>
              <option>Za dete/tinejdžera od 11 do 18 godina</option>
              <option>Za sebe / mladu osobu (do 25 godina)</option>
              <option>Još ne znam</option>
            </select>
          </div>
          <div class="field">
            <label for="uzrast">Uzrast deteta <span class="hint" data-hint="(ako je relevantno)"></span></label>
            <input id="uzrast" name="Uzrast deteta" type="text" inputmode="numeric" placeholder="npr. 9">
          </div>
        </div>

        <div class="field">
          <label for="usluga">Oblik podrške koji vas zanima</label>
          <select id="usluga" name="Usluga">
            <option value="">— nisam sigurna/siguran —</option>
            <option>Individualni rad</option>
            <option>Individualni rad sa mladima</option>
            <option>Grupni program</option>
            <option>Program DOMINA</option>
            <option>SOS za roditelje</option>
            <option>Veliki i Mali razgovori (kartice)</option>
            <option>Masterclass za roditelje</option>
          </select>
        </div>

        <div class="field">
          <label for="poruka">Šta vas je navelo da mi se javite? <span class="req"></span></label>
          <textarea id="poruka" name="Poruka" required placeholder="Opišite ukratko situaciju — onoliko koliko vam je prijatno."></textarea>
        </div>

        <button class="btn" type="submit">Pošalji upit <span class="arr">→</span></button>
        <p class="form__msg" hidden role="status" aria-live="polite"></p>
        <p class="form__note">Slanjem upita vaši podaci se koriste isključivo da bih vam odgovorila. Ne prosleđujem ih
          trećim licima i ne koristim ih za slanje reklamnih poruka.</p>
      </form>
    </div>

    <div class="reveal" data-d="1">
      <h2 style="font-size:clamp(1.5rem,1.2rem + 1.2vw,2rem)">Direktan kontakt</h2>
      <div class="channels" style="margin-top:1.4rem">
        <a class="channel" href="mailto:putokosebe@gmail.com">
          <span class="channel__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4.5" width="20" height="15" rx="2.5"/><path d="m3 6 9 6.5L21 6"/></svg></span>
          <span><b>putokosebe@gmail.com</b><span>Odgovaram u roku od nekoliko dana</span></span>
        </a>
        <a class="channel" href="https://www.instagram.com/put.oko.sebe/" target="_blank" rel="noopener">
          <span class="channel__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg></span>
          <span><b>@put.oko.sebe</b><span>Svakodnevni sadržaj za roditelje</span></span>
        </a>
        <a class="channel" href="tel:+381604779700">
          <span class="channel__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 3h3.5l1.8 4.5-2.2 1.6a12.5 12.5 0 0 0 6.8 6.8l1.6-2.2L21 15.5V19a2 2 0 0 1-2.2 2A16.8 16.8 0 0 1 3 5.2 2 2 0 0 1 5 3Z"/></svg></span>
          <span><b>060 4779700</b><span>Poziv ili poruka</span></span>
        </a>
      </div>

      <div class="frame frame--sq" style="margin-top:2rem"><img src="assets/img/mina-kontakt.webp" width="1000"
        height="1000" alt="Mina Stanić" loading="lazy"></div>

      <div class="note" style="margin-top:1.6rem">
        <strong>U hitnim situacijama:</strong> ako je u pitanju neposredna opasnost, samopovređivanje, nasilje ili
        zdravstvena kriza, obratite se nadležnoj zdravstvenoj ustanovi ili hitnoj službi. Savetodavni rad nije zamena
        za hitnu ili medicinsku pomoć.
      </div>
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="cta reveal">
      <p class="kicker" style="color:var(--butter-2)">I dalje niste sigurni?</p>
      <h2>Uradite kratak upitnik — četiri pitanja, rezultat odmah.</h2>
      <a class="btn btn--warm" style="margin-top:1.6rem" href="index.html#putokaz-sekcija">Pronađi oblik podrške <span class="arr">→</span></a>
    </div>
  </div>
</section>
"""

PAGES = [
    {
        "file": "o-meni.html",
        "title": "O meni — Mina Stanić, porodični savetnik | Put oko sebe",
        "desc": ("Komunikolog i porodični savetnik. Kako je nastao Put oko sebe, kako izgleda moj rad sa decom i "
                 "mladima i koje edukacije stoje iza njega."),
        "body": O_MENI,
        "scripts": ["assets/js/leptiri.js"],
    },
    {
        "file": "kontakt.html",
        "title": "Kontakt — Mina Stanić | Put oko sebe",
        "desc": ("Pošaljite upit ako niste sigurni koji oblik podrške odgovara vama ili vašem detetu. "
                 "Mejl, Instagram i telefon."),
        "body": KONTAKT + KONTAKT_JS,
    },
]
