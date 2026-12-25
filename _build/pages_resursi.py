# -*- coding: utf-8 -*-
"""Masterclass (masterclass.html) i Dostupni resursi (dostupni-resursi.html).
Sadržaj masterclassa je prepisan iz Mininog PDF-a (folder 02.12/Masterclass.pdf)."""

IG_DM = "https://ig.me/m/put.oko.sebe"          # otvara direktnu poruku na Instagramu

TEME = [
    ("Zašto se stalno svađamo isto?",
     "Šta nosimo iz sopstvenog detinjstva, kako nastaje porodična „koreografija“ i gde je najlakše promeniti jedan korak."),
    ("Kada se svađaju roditelji",
     "Šta dete oseća čak i kada ne čuje raspravu, kako ga ne stavljati između odraslih i šta mu reći nakon konflikta."),
    ("Kada se svađaš sa detetom",
     "Granice bez ponižavanja, vikanja i etiketiranja. Kako prepoznati krug opominjanja, eksplozije i popuštanja."),
    ("Kada se svađaju braća i sestre",
     "Kada intervenisati, zašto nije najvažnije pronaći krivca i zašto izvinjenje na silu nije isto što i pomirenje."),
    ("Šta radimo posle svađe?",
     "Kako preuzeti svoj deo odgovornosti, izviniti se, zadržati granicu i obnoviti kontakt."),
    ("Vežbe koje možeš odmah da probaš",
     "Porodična koreografija, skala emocija 0–10, dogovor o pravilima svađe i pet pitanja posle konflikta."),
]
TEME_HTML = "".join(
    '<article class="card reveal"%s><p class="card__num">%02d</p><h3 class="h4">%s</h3><p>%s</p></article>'
    % ((' data-d="%d"' % (i % 3) if i % 3 else ""), i + 1, t, d)
    for i, (t, d) in enumerate(TEME)
)

KORACI = [("Primeti", "Šta se dogodilo?"), ("Preuzmi", "Šta je bio moj deo?"),
          ("Popravi", "Šta sada mogu da uradim?"), ("Poveži se", "Kako se vraćamo u odnos?")]
KORACI_HTML = "".join(
    '<div class="mc-step reveal"%s><p class="mc-step__n">%d.</p><h3 class="h4">%s</h3><p>%s</p></div>'
    % ((' data-d="%d"' % i if i else ""), i + 1, t, q)
    for i, (t, q) in enumerate(KORACI)
)

ZA_KOGA = [
    "Za mamu koja se posle svađe pita da li je povredila dete.",
    "Za roditelje koji se ne slažu oko vaspitanja.",
    "Za porodicu u kojoj se iste rasprave stalno vraćaju.",
    "Za roditelje braće i sestara koji ne žele da stalno presuđuju.",
    "Za roditelja tinejdžera koji se sve češće povlači.",
    "Za par koji želi da zajedno promeni način rešavanja neslaganja.",
    "Za roditelja koji želi da bude dosledan, a da ne izgubi bliskost.",
    "Za svakoga ko želi da prepozna svoj deo porodičnog plesa.",
]
ZA_KOGA_HTML = "".join("<li>%s</li>" % x for x in ZA_KOGA)

PORUKE = [
    ("„Nisam jedina kojoj se ovo dešava.“", "Neslaganja su deo porodičnog života. Važno je šta radimo sa njima."),
    ("„Ne moram da biram između bliskosti i granica.“", "Moguće je ostati dosledan i istovremeno čuvati odnos sa detetom."),
    ("„I posle teške svađe postoji sledeći korak.“", "Izvinjenje, odgovornost i ponovno povezivanje mogu da se vežbaju."),
]
PORUKE_HTML = "".join(
    '<article class="card reveal"%s><h3 class="h4">%s</h3><p>%s</p></article>'
    % ((' data-d="%d"' % i if i else ""), t, d) for i, (t, d) in enumerate(PORUKE)
)

FAQ = [
    ("Da li je ovo uživo predavanje?",
     "Ne. Dobijaš pristup snimku Zoom masterclassa koji traje oko sat vremena."),
    ("Da li mogu da gledam sa partnerom?",
     "Masterclass obrađuje i partnerske konflikte, pa može biti koristan za zajedničko gledanje i razgovor."),
    ("Da li je namenjen samo roditeljima tinejdžera?",
     "Ne. Obrađuje različite porodične odnose i primere iz svakodnevnog života roditelja i dece različitih uzrasta."),
    ("Da li će svađe prestati nakon gledanja?",
     "Ne postoji takva garancija. Cilj je da bolje razumeš obrasce i dobiješ konkretne načine da drugačije reaguješ."),
    ("Kako dobijam pristup?",
     "Popuni prijavu na ovoj strani. Poslaću ti na mejl podatke za uplatu, a nakon potvrde uplate i "
     "pristup snimku, koji ti ostaje trajno dostupan."),
    ("Koliko dugo imam pristup snimku?",
     "Snimak ti ostaje trajno dostupan nakon kupovine, pa možeš da mu se vraćaš i gledaš ga svojim tempom."),
]
FAQ_HTML = "".join("<details><summary>%s</summary><div><p>%s</p></div></details>" % (q, a) for q, a in FAQ)

BODY = """
<section class="page-head">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Početna</a> · Masterclass</p>
    <div class="split" style="align-items:end">
      <div class="reveal is-in">
        <span class="eyebrow">masterclass za roditelje</span>
        <h1>Znanje koje možeš da <span class="squiggle">poneseš kući.</span></h1>
      </div>
      <div class="reveal" data-d="1">
        <div class="btn-row">
          <a class="btn" href="#mc-cena" data-req="mc-cena" aria-controls="mc-cena">Prijava <span class="arr">→</span></a>
          <a class="btn btn--ghost" href="#masterclass">Šta ćeš saznati</a>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ===== Masterclass: uvod =============================================== -->
<section class="section bg-warm-soft" id="masterclass" data-butterflies>
  <div class="wrap split">
    <div class="reveal">
      <p class="kicker">Snimljeni Zoom masterclass · oko 60 minuta</p>
      <h2>Opet ste se posvađali oko iste stvari?</h2>
      <p class="lead" style="margin-top:1.1rem">Možda problem nije u tome <em>zbog čega</em> se svađate, već u tome
        što svaki put odigrate isti poznati ples.</p>
      <p style="margin-top:1rem"><strong>Šta kada se desi svađa u kući?</strong> Predavanje o odnosima, granicama i
        onome što radimo nakon što se povredimo.</p>
      <div class="btn-row" style="margin-top:1.6rem">
        <button class="btn btn--ghost" type="button" data-more="mc-detalji" data-label="Saznaj više o masterclassu|Sakrij detalje o masterclassu" aria-controls="mc-detalji">Saznaj više o masterclassu <span class="more__ico" aria-hidden="true">+</span></button>
        <a class="btn" href="#mc-cena" data-req="mc-cena" aria-controls="mc-cena">Prijava <span class="arr">→</span></a>
      </div>
    </div>
    <div class="reveal" data-d="1">
      <div class="frame frame--tilt"><img src="assets/img/mc-kuhinja.webp" width="1199" height="1312"
        alt="Zamišljena majka sedi sama za kuhinjskim stolom" loading="lazy"></div>
    </div>
  </div>
</section>

<div id="mc-detalji" class="ebook-panel">
<!-- ===== Zvuči poznato =================================================== -->
<section class="section">
  <div class="wrap-narrow">
    <div class="reveal stack">
      <p class="kicker">Zvuči poznato?</p>
      <h2>Juče je bio telefon. Danas domaći. Sutra će biti nešto treće.</h2>
      <p class="lead">Kažeš jednom. Ponoviš drugi put. Onda treći. Osećaš da te niko ne čuje. Povisiš ton. Dete
        uzvrati. Neko se povuče, neko zalupi vrata.</p>
      <p>Kasnije ti bude žao. Možda se izviniš. Možda popustiš. Možda samo nastavite dan kao da ništa nije bilo.</p>
      <p>A onda se sve ponovi.</p>
      <p><strong>Menja se tema svađe. Porodični ples često ostaje isti.</strong></p>
    </div>
  </div>
</section>

<!-- ===== Citat =========================================================== -->
<section class="section section--tight bg-dark">
  <div class="wrap center reveal" style="max-width:48rem;margin-inline:auto">
    <p class="statement">„U porodici možete dobiti svađu i <span class="hi">izgubiti odnos.</span>“</p>
    <p class="lead" style="margin-top:1.2rem">Ne moraš da naučiš da pobediš u raspravi. Možeš da naučiš da prepoznaš
      šta se među vama događa.</p>
  </div>
</section>

<!-- ===== A šta se dešava u tebi ========================================== -->
<section class="section bg-sand">
  <div class="wrap-narrow">
    <div class="reveal stack">
      <h2>A šta se za to vreme dešava u tebi?</h2>
      <p class="lead">Možda si umorna od stalnog opominjanja. Možda ti se čini da si postala ona mama koja samo
        govori „požuri“, „ostavi telefon“, „koliko puta da ponovim“.</p>
      <p>Posle svađe razmišljaš da li si preterala. Da li je dete zapamtilo baš onu rečenicu koju nisi želela da
        izgovoriš.</p>
      <p>A možda te najviše boli što znaš kakva majka želiš da budeš, ali u najtežim trenucima ne uspevaš da reaguješ tako.</p>
      <p><strong>Ovaj masterclass nije spisak svega što radiš pogrešno.</strong> To je prostor da razumeš svoj obrazac i
        dobiješ konkretne načine da sledeći put napraviš drugačiji korak.</p>
    </div>
  </div>
</section>

<!-- ===== Šta te čeka u snimku =========================================== -->
<section class="section">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="kicker">Šta te čeka u snimku</p>
      <h2>Šest važnih tema. Jedan cilj: da pronađete put nazad jedni do drugih.</h2>
    </div>
    <div class="grid g-3">__TEME__</div>
  </div>
</section>

<!-- ===== Četiri koraka =================================================== -->
<section class="section bg-sand">
  <div class="wrap">
    <div class="sec-head center reveal">
      <p class="kicker">Praktičan alat iz masterclassa</p>
      <h2>Četiri koraka popravljanja odnosa</h2>
    </div>
    <div class="mc-steps">__KORACI__</div>
    <p class="lead center reveal" style="margin:clamp(1.6rem,3.5vw,2.4rem) auto 0;max-width:40ch">Ne moraš da odustaneš
      od granice da bi ponovo bila bliska sa detetom.</p>
  </div>
</section>

<!-- ===== Citat 2 ========================================================= -->
<section class="section section--tight bg-dark">
  <div class="wrap center reveal" style="max-width:48rem;margin-inline:auto">
    <p class="statement">„Zdrava pauza ima <span class="hi">povratnu kartu.</span>“</p>
    <p class="lead" style="margin-top:1.2rem">Ne moraš da rešiš konflikt dok si preplavljena emocijama. Ali važno je
      da se razgovoru vratiš.</p>
  </div>
</section>

<!-- ===== Za koga ========================================================= -->
<section class="section">
  <div class="wrap">
    <div class="sec-head reveal">
      <h2>Za koga je ovaj masterclass?</h2>
    </div>
    <ul class="check check--2 reveal" data-d="1">__ZA_KOGA__</ul>
  </div>
</section>

<!-- ===== Možda ti je potrebno da čuješ ================================== -->
<section class="section bg-sand">
  <div class="wrap">
    <div class="sec-head reveal">
      <h2>Možda ti je baš ovo potrebno da čuješ.</h2>
    </div>
    <div class="grid g-3">__PORUKE__</div>
  </div>
</section>

<!-- ===== Ko te vodi ====================================================== -->
<section class="section">
  <div class="wrap split">
    <div class="reveal" data-d="1">
      <div class="frame frame--arch frame--tall"><img src="assets/img/mc-mina.webp" width="960" height="1280"
        alt="Mina Stanić, porodični savetnik" loading="lazy"></div>
    </div>
    <div class="reveal stack">
      <p class="kicker">Ko te vodi kroz masterclass?</p>
      <h2>Zdravo, ja sam Mina.</h2>
      <p class="lead">Ja sam Mina Stanić, porodična savetnica i komunikološkinja. Radim sa decom i adolescentima, kao i
        sa roditeljima. Dodatno sam se edukovala u oblastima emocionalne pismenosti, transakcione analize, upravljanja
        stresom i porodičnog savetovanja.</p>
      <p>U radu sa decom i roditeljima često vidim koliko se iza jedne „obične“ svađe kriju strah, umor, neizgovorena
        očekivanja i obrasci koje smo davno naučili.</p>
      <p>Ne verujem u savršene roditelje. Verujem u odnose u kojima imamo hrabrosti da prepoznamo svoju grešku,
        postavimo granicu i ponovo pokušamo.</p>
    </div>
  </div>
</section>

</div>

<!-- ===== Cena i prijava ============================================= -->
<section class="section bg-dark ebook-panel" id="mc-cena">
  <div class="wrap center reveal" style="max-width:44rem;margin-inline:auto">
    <p class="kicker" style="color:var(--butter-2)">Pristup snimku dobijaš nakon uplate</p>
    <h2>Ne obećavam porodicu bez svađa.</h2>
    <p class="statement" style="margin-top:1rem">Ali mogu da ti pokažem kako da posle njih ne izgubite jedni druge.</p>
    <p class="mc-price"><span>49 €</span></p>
    <p class="lead">Zoom snimak · oko 60 minuta · trajan pristup snimku · gledanje kada tebi odgovara</p>
    <div class="mc-form">
      <button class="panel-close" type="button" data-close="mc-cena" aria-label="Zatvori formu">&times;</button>
      <h3 class="h3">Prijava za masterclass</h3>
      <p class="small" style="margin-top:.4rem">Popuni prijavu, a ja ću ti na mejl poslati podatke za uplatu. Nakon uplate dobijaš pristup snimku koji ti ostaje trajno dostupan.</p>
      <form class="form" style="margin-top:1.3rem" name="prijava-masterclass" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-ajax data-success="Hvala na prijavi! U narednih par dana poslaću ti na mejl podatke za uplatu, a nakon uplate i pristup snimku.">
        <input type="hidden" name="form-name" value="prijava-masterclass">
        <input type="hidden" name="subject" value="Prijava — masterclass „Šta kada se desi svađa u kući?“">
        <p hidden aria-hidden="true"><label>Ne popunjavati ovo polje: <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
        <div class="form__row">
          <div class="field">
            <label for="mc-ime">Ime i prezime <span class="req"></span></label>
            <input id="mc-ime" name="Ime i prezime" type="text" required autocomplete="name">
          </div>
          <div class="field">
            <label for="mc-mail">Email <span class="req"></span></label>
            <input id="mc-mail" name="Email" type="email" required autocomplete="email">
          </div>
        </div>
        <div class="field">
          <label for="mc-tel">Telefon <span class="req"></span></label>
          <input id="mc-tel" name="Telefon" type="tel" required autocomplete="tel">
        </div>
        <div class="field">
          <label for="mc-poruka">Pitanje ili napomena <span class="hint" data-hint="(nije obavezno)"></span></label>
          <textarea id="mc-poruka" name="Poruka" style="min-height:96px"></textarea>
        </div>
        <button class="btn" type="submit">Prijavi se za masterclass <span class="arr">→</span></button>
        <p class="form__msg" hidden role="status" aria-live="polite"></p>
        <p class="form__note">Tvoje podatke koristim isključivo da bih ti poslala podatke za uplatu i pristup snimku. Ne prosleđujem ih trećim licima.</p>
      </form>
    </div>
  </div>
</section>

<!-- ===== Česta pitanja =================================================== -->
<section class="section">
  <div class="wrap-narrow">
    <div class="sec-head reveal">
      <h2>Česta pitanja</h2>
    </div>
    <div class="acc reveal">__FAQ__</div>
    <p class="tiny reveal" style="margin-top:1.8rem">Edukativni masterclass ne zamenjuje individualnu stručnu podršku.
      U situacijama nasilja, pretnji ili zastrašivanja prioritet je bezbednost, a ne tehnike komunikacije.</p>
  </div>
</section>

"""

BODY = (BODY.replace("__TEME__", TEME_HTML).replace("__KORACI__", KORACI_HTML)
            .replace("__ZA_KOGA__", ZA_KOGA_HTML).replace("__PORUKE__", PORUKE_HTML)
            .replace("__FAQ__", FAQ_HTML).replace("__IG__", IG_DM))

# ---------------------------------------------------------------------------
#  DOSTUPNI RESURSI — e-knjige. Tekst za „Stidljivost“ je Minin (poslat 02.12.), prepisan doslovno.
# ---------------------------------------------------------------------------
ST_SITUACIJE = [
    "Kod kuće je razgovorljivo i opušteno, ali se pred drugima potpuno zatvori.",
    "Zna odgovor, ali se ne usuđuje da podigne ruku na času.",
    "Želi da se druži, ali ne zna kako da priđe drugoj deci.",
    "Često traži da govoriš umesto njega.",
    "Izbegava aktivnosti u kojima bi zapravo želelo da učestvuje.",
    "Previše razmišlja o tome šta će drugi misliti o njemu.",
    "Teško se zauzima za sebe i postavlja granice.",
    "Plaši se grešaka, odbacivanja ili ismevanja.",
]
ST_SADRZAJ = [
    "Šta se zapravo krije iza stidljivosti i povučenosti.",
    "Razlike između stidljivosti, introvertnosti i socijalne anksioznosti.",
    "Kada je stidljivost deo temperamenta, a kada postaje prepreka.",
    "Sedam najčešćih mitova o stidljivoj deci.",
    "Kako roditelji iz najbolje namere mogu nenamerno održavati detetov strah.",
    "Kako razumeti ono što dete ne uspeva da izgovori.",
    "Konkretne smernice za podršku u školi i vršnjačkim odnosima.",
    "Kako pomoći detetu da se zauzme za sebe.",
    "Različite pristupe mlađoj deci i tinejdžerima.",
    "Vežbe za razvijanje socijalne sigurnosti.",
    "Pitanja za roditeljsku samorefleksiju.",
    "Plan od 30 dana za postepeno razvijanje socijalne sigurnosti.",
    "Smernice za prepoznavanje trenutka kada je detetu potrebna dodatna stručna podrška.",
]
UI_AKO = [
    "Teško započinje učenje i stalno ga odlaže.",
    "Brzo gubi koncentraciju i pažnju.",
    "Provede mnogo vremena učeći, ali brzo zaboravlja naučeno.",
    "Doživljava školske obaveze kao izvor stresa.",
    "Lako odustaje kada mu nešto ne ide.",
    "Plaši se grešaka i sumnja u svoje sposobnosti.",
    "Zahteva tvoje stalno prisustvo i podsećanje tokom učenja.",
]
UI_SADRZAJ = [
    "Edukativne igre za lakše usvajanje školskog gradiva.",
    "Tehnike za razvijanje pažnje i koncentracije.",
    "Strategije za efikasnije pamćenje i organizaciju učenja.",
    "Načini za podsticanje unutrašnje motivacije.",
    "Tehnike relaksacije i upravljanja stresom.",
    "Vežbe za razvijanje samopouzdanja i emocionalne otpornosti.",
    "Alati za postavljanje i ostvarivanje ciljeva.",
    "Smernice za razvijanje samostalnosti u učenju.",
    "Ideje za podsticanje radoznalosti i ljubavi prema učenju.",
    "Saveti za uspostavljanje balansa između školskih obaveza i slobodnog vremena.",
    "Smernice za roditelje koji žele da budu podrška detetu bez preuzimanja njegovih obaveza.",
]
UI_LISTOVI = [
    "Sedmodnevni plan za učenje sa manje rasprava.",
    "Nedeljni planer školskih obaveza.",
    "Dnevni planer učenja.",
    "Radni list za pamćenje gradiva.",
    "Moj emocionalni štit.",
    "Radni list za postavljanje ciljeva.",
    "Roditeljski pregled nedelje.",
]
_li = lambda xs: "".join("<li>%s</li>" % x for x in xs)

PANEL_JS = """<script>
(function(){
  // Detalji (masterclass, e-knjige) i forme su vidljivi bez JS-a; sa JS-om se otvaraju tek na klik.
  var smooth = matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';
  function show(el){
    el.hidden = false;
    el.querySelectorAll('.reveal').forEach(function(r){ r.classList.add('is-in'); });
    el.scrollIntoView({behavior: smooth, block: 'start'});
  }
  document.querySelectorAll('[data-more]').forEach(function(btn){
    var box = document.getElementById(btn.getAttribute('data-more'));
    if(!box) return;
    var labels = btn.getAttribute('data-label').split('|');
    function set(open){
      box.hidden = !open;
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.firstChild.nodeValue = (open ? labels[1] : labels[0]) + ' ';
      btn.querySelector('.more__ico').textContent = open ? '−' : '+';
    }
    set(false);
    btn.addEventListener('click', function(){
      if(box.hidden){ set(true); show(box); } else { set(false); }
    });
  });
  document.querySelectorAll('[data-req]').forEach(function(a){
    var box = document.getElementById(a.getAttribute('data-req'));
    if(!box) return;
    box.hidden = true;
    a.setAttribute('aria-expanded', 'false');
    a.addEventListener('click', function(e){
      e.preventDefault();
      box._opener = a;                       // „×“ vraća na baš ovo dugme
      a.setAttribute('aria-expanded', 'true');
      show(box);
      setTimeout(function(){ var f = box.querySelector('input:not([type=hidden]):not([name=bot-field])'); if(f) f.focus({preventScroll:true}); }, 500);
    });
  });
  // „×“ zatvara formu i vraća na dugme kojim je otvorena
  document.querySelectorAll('[data-close]').forEach(function(x){
    var id = x.getAttribute('data-close'), box = document.getElementById(id);
    x.addEventListener('click', function(){
      var opener = box._opener || document.querySelector('[data-req="' + id + '"]');
      box.hidden = true;
      if(opener){
        opener.setAttribute('aria-expanded', 'false');
        opener.scrollIntoView({behavior: smooth, block: 'center'});
        opener.focus({preventScroll:true});
      }
    });
  });
})();
</script>
"""

BODY += PANEL_JS   # masterclass: „Saznaj više“ otvara detalje

RESURSI_BODY = """
<section class="page-head">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Početna</a> · Dostupni resursi</p>
    <div class="reveal is-in">
      <span class="eyebrow">dostupni resursi</span>
      <h1>Materijali <span class="squiggle">za roditelje.</span></h1>
    </div>
  </div>
</section>

<!-- ===== E-book: Stidljivost (besplatan) ================================ -->
<section class="section bg-sand" id="stidljivost" data-butterflies>
  <div class="wrap ebook-hero">
    <div class="ebook__cover ebook__cover--light ebook__cover--lg reveal" aria-hidden="true">
      <span class="ebook__tag">besplatan e-book</span>
      <span class="ebook__title">Stidljivost</span>
      <span class="ebook__sub">Kako pomoći detetu da pronađe svoj glas, a da ne izgubi sebe</span>
      <span class="ebook__author">Mina Stanić · Put oko sebe</span>
    </div>
    <div class="reveal" data-d="1">
      <p class="kicker">Besplatan e-book</p>
      <h2>Stidljivost</h2>
      <p class="lead" style="margin-top:1rem">Besplatan praktični vodič za roditelje mlađe dece, školaraca i tinejdžera.</p>
      <ul class="ebook-facts">
        <li><b>Uzrast</b> Mlađa deca, školarci i tinejdžeri</li>
        <li><b>Format</b> Digitalni vodič (PDF)</li>
        <li><b>Obim</b> 29 strana</li>
        <li><b>Autorka</b> Mina Stanić, porodični savetnik</li>
        <li><b>Cena</b> Besplatno</li>
      </ul>
      <div class="btn-row" style="margin-top:1.6rem">
        <button class="btn btn--ghost" type="button" data-more="st-detalji" data-label="Saznaj više o vodiču|Sakrij detalje o vodiču" aria-controls="st-detalji">Saznaj više o vodiču <span class="more__ico" aria-hidden="true">+</span></button>
        <a class="btn" href="#st-prijava" data-req="st-prijava" aria-controls="st-prijava">Zatraži vodič <span class="arr">→</span></a>
      </div>
    </div>
  </div>
</section>

<div id="st-detalji" class="ebook-panel">
<section class="section">
  <div class="wrap-narrow">
    <div class="sec-head reveal">
      <h2>Da li se nekada zapitaš da li je tvoje dete previše stidljivo?</h2>
      <p class="lead" style="margin-top:1rem">Možda prepoznaješ svoje dete u nekim od ovih situacija:</p>
    </div>
    <ul class="check check--2 reveal" data-d="1">__ST_SIT__</ul>
    <p class="lead reveal" style="margin-top:1.8rem">Možda se pitaš da li će to prerasti, da li ga dovoljno ohrabruješ ili previše štitiš.
      Kako da mu pomogneš, a da pritom ne stvorite još veći pritisak?</p>
  </div>
</section>

<section class="section bg-warm-soft">
  <div class="wrap-narrow">
    <div class="sec-head reveal">
      <h2>Šta te očekuje u vodiču?</h2>
      <p class="lead" style="margin-top:1rem">Na 29 strana pronaći ćeš stručna objašnjenja, konkretne primere iz svakodnevnice,
        praktične vežbe i radne listove koji će ti pomoći da bolje razumeš svoje dete.</p>
    </div>
    <ul class="check check--2 reveal" data-d="1">__ST_SAD__</ul>
  </div>
</section>

<section class="section">
  <div class="wrap-narrow reveal">
    <h2>Zašto sam odlučila da ti poklonim ovaj vodič?</h2>
    <p class="lead" style="margin-top:1rem"><strong>Zato što sam i sama nekada bila to stidljivo dete.</strong></p>
    <p style="margin-top:1rem">Devojčica koja je prvo posmatrala, pa se tek onda uključivala. Koja je imala mnogo toga da kaže,
      ali nije uvek pronalazila način da to izgovori.</p>
    <p style="margin-top:1rem">Danas, kao porodični savetnik, posebno sam posvećena radu sa stidljivom, povučenom i osetljivom decom i mladima.</p>
    <p style="margin-top:1rem">Volela bih da ovaj vodič postane mesto na kojem ćeš pronaći odgovore na neka svoja pitanja,
      ali i naučiti da svoje dete posmatraš iz jedne drugačije perspektive.</p>
    <p style="margin-top:1rem">Želim da ti pomognem da odgajaš dete koje će umeti da govori kada ima šta da kaže, da se zauzme
      za sebe kada je potrebno i da se oseća dovoljno vredno čak i onda kada nije u centru pažnje.</p>
  </div>
</section>

</div>

<section class="section bg-dark ebook-panel" id="st-prijava">
  <div class="wrap center reveal" style="max-width:44rem;margin-inline:auto">
    <p class="statement">Tvoje dete ne mora da promeni svoju ličnost da bi naučilo da se <span class="hi">slobodnije kreće kroz svet.</span></p>
    <div class="mc-form">
      <button class="panel-close" type="button" data-close="st-prijava" aria-label="Zatvori formu">&times;</button>
      <h3 class="h3">Zatraži besplatan vodič „Stidljivost“</h3>
      <p class="small" style="margin-top:.4rem">Upiši ime, prezime i mejl, a ja ću ti vodič poslati na mejl.</p>
      <form class="form" style="margin-top:1.3rem" name="ebook-stidljivost" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-ajax data-success="Hvala! Vodič „Stidljivost“ poslaću ti na mejl u najkraćem roku.">
        <input type="hidden" name="form-name" value="ebook-stidljivost">
        <input type="hidden" name="subject" value="Besplatan e-book „Stidljivost“ — zahtev sa sajta">
        __HP__
        <div class="form__row">
          <div class="field">
            <label for="st-ime">Ime i prezime <span class="req"></span></label>
            <input id="st-ime" name="Ime i prezime" type="text" required autocomplete="name">
          </div>
          <div class="field">
            <label for="st-mail">Email <span class="req"></span></label>
            <input id="st-mail" name="Email" type="email" required autocomplete="email">
          </div>
        </div>
        <button class="btn" type="submit">Pošalji mi vodič <span class="arr">→</span></button>
        <p class="form__msg" hidden role="status" aria-live="polite"></p>
        <p class="form__note">Tvoje podatke koristim isključivo da bih ti poslala vodič. Ne prosleđujem ih trećim licima.</p>
      </form>
    </div>
  </div>
</section>

<!-- ===== E-book: Učenje kroz igru (2.000 RSD) ========================= -->
<section class="section bg-warm-soft" id="ucenje-kroz-igru" data-butterflies>
  <div class="wrap ebook-hero">
    <div class="ebook__cover ebook__cover--dark ebook__cover--lg reveal" aria-hidden="true">
      <span class="ebook__tag">e-book</span>
      <span class="ebook__title">Učenje kroz igru</span>
      <span class="ebook__sub">Kako učiti sa svojim detetom na zabavan način</span>
      <span class="ebook__author">Mina Stanić · Put oko sebe</span>
    </div>
    <div class="reveal" data-d="1">
      <p class="kicker">E-book · 2.000 RSD</p>
      <h2>Učenje kroz igru</h2>
      <p class="lead" style="margin-top:1rem">Praktični e-book za roditelje i decu uzrasta od 7 do 11 godina.</p>
      <ul class="ebook-facts">
        <li><b>Uzrast</b> 7 do 11 godina</li>
        <li><b>Format</b> Digitalni priručnik (PDF)</li>
        <li><b>Obim</b> 52 strane</li>
        <li><b>Autorka</b> Mina Stanić, porodični savetnik</li>
        <li><b>Cena</b> 2.000 RSD</li>
      </ul>
      <div class="btn-row" style="margin-top:1.6rem">
        <button class="btn btn--ghost" type="button" data-more="ui-detalji" data-label="Saznaj više o priručniku|Sakrij detalje o priručniku" aria-controls="ui-detalji">Saznaj više o priručniku <span class="more__ico" aria-hidden="true">+</span></button>
        <a class="btn" href="#ui-prijava" data-req="ui-prijava" aria-controls="ui-prijava">Poruči e-book <span class="arr">→</span></a>
      </div>
    </div>
  </div>
</section>

<div id="ui-detalji" class="ebook-panel">
<section class="section">
  <div class="wrap-narrow">
    <div class="sec-head reveal">
      <h2>Ako tvoje dete…</h2>
    </div>
    <ul class="check check--2 reveal" data-d="1">__UI_AKO__</ul>
    <p class="lead reveal" style="margin-top:1.8rem">Ili ako primećuješ da se vaše zajedničko učenje sve češće završava raspravom,
      frustracijom i obostranim umorom, ovaj priručnik je namenjen upravo vama.</p>
  </div>
</section>

<section class="section bg-sand">
  <div class="wrap-narrow reveal">
    <h2>Šta ako učenje ne mora da bude svakodnevna borba?</h2>
    <p class="lead" style="margin-top:1rem">Kao porodični savetnik, kroz rad sa decom i roditeljima susrećem se sa brojnim izazovima
      koji prate školsko doba. Često iza detetovog „Neću da učim“ ne stoji nedostatak sposobnosti ili volje, već nesigurnost,
      strah od neuspeha, preopterećenost ili nedovoljno razvijene veštine učenja.</p>
    <p style="margin-top:1rem"><strong>Zato sam kreirala priručnik koji se ne bavi samo time kako dete uči, već i kako se oseća dok uči.</strong></p>
    <p style="margin-top:1rem">Na 52 strane čekaju te praktične igre, tehnike, zadaci, konkretni primeri i radni listovi koje možete
      zajedno koristiti kod kuće.</p>
  </div>
</section>

<section class="section">
  <div class="wrap-narrow">
    <div class="sec-head reveal">
      <h2>Šta te očekuje u priručniku?</h2>
    </div>
    <ul class="check check--2 reveal" data-d="1">__UI_SAD__</ul>
    <div class="reveal" style="margin-top:clamp(2.2rem,5vw,3.2rem)">
      <h3 class="h3">Dodatni praktični materijali</h3>
      <p class="lead" style="margin-top:.8rem">U priručniku se nalaze i radni listovi koje možeš odštampati i koristiti više puta tokom školske godine:</p>
    </div>
    <ul class="check check--2 reveal" data-d="1" style="margin-top:1.2rem">__UI_LIST__</ul>
  </div>
</section>

<section class="section bg-sand">
  <div class="wrap-narrow reveal">
    <h2>Više od boljih ocena</h2>
    <p class="lead" style="margin-top:1rem">Cilj ovog priručnika nije da tvoje dete postane najbolji učenik u odeljenju.</p>
    <p style="margin-top:1rem">Želim da mu pomognem da razvije veštine koje će mu koristiti i onda kada više ne budeš sedela pored
      njega dok uči. Da nauči kako da pristupi izazovu, organizuje svoje vreme, nosi se sa greškama i veruje u svoju sposobnost
      da savlada nešto novo.</p>
    <p style="margin-top:1rem"><strong>A tebi želim da pomognem da u procesu njegovog obrazovanja sačuvaš nešto mnogo dragocenije
      od ocena: vaš odnos.</strong></p>
  </div>
</section>
</div>

<section class="section bg-dark ebook-panel" id="ui-prijava">
  <div class="wrap center reveal" style="max-width:44rem;margin-inline:auto">
    <div class="mc-form" style="margin-top:0">
      <button class="panel-close" type="button" data-close="ui-prijava" aria-label="Zatvori formu">&times;</button>
      <h3 class="h3">Poruči e-book „Učenje kroz igru“</h3>
      <p class="small" style="margin-top:.4rem">Cena 2.000 RSD. Popuni porudžbinu, a ja ću ti na mejl poslati podatke za uplatu.
        Nakon uplate priručnik (PDF) stiže na tvoj mejl.</p>
      <form class="form" style="margin-top:1.3rem" name="porudzbina-ebook-ucenje-kroz-igru" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-ajax data-success="Hvala na porudžbini! Poslaću ti na mejl podatke za uplatu, a nakon uplate i e-book „Učenje kroz igru“.">
        <input type="hidden" name="form-name" value="porudzbina-ebook-ucenje-kroz-igru">
        <input type="hidden" name="subject" value="Porudžbina — e-book „Učenje kroz igru“ (2.000 RSD)">
        __HP__
        <div class="form__row">
          <div class="field">
            <label for="ui-ime">Ime i prezime <span class="req"></span></label>
            <input id="ui-ime" name="Ime i prezime" type="text" required autocomplete="name">
          </div>
          <div class="field">
            <label for="ui-mail">Email <span class="req"></span></label>
            <input id="ui-mail" name="Email" type="email" required autocomplete="email">
          </div>
        </div>
        <div class="field">
          <label for="ui-tel">Telefon <span class="req"></span></label>
          <input id="ui-tel" name="Telefon" type="tel" required autocomplete="tel">
        </div>
        <button class="btn" type="submit">Poruči e-book <span class="arr">→</span></button>
        <p class="form__msg" hidden role="status" aria-live="polite"></p>
        <p class="form__note">Tvoje podatke koristim isključivo da bih ti poslala podatke za uplatu i priručnik. Ne prosleđujem ih trećim licima.</p>
      </form>
    </div>
  </div>
</section>

__PANEL_JS__""".replace("__PANEL_JS__", PANEL_JS).replace("__ST_SIT__", _li(ST_SITUACIJE)).replace("__ST_SAD__", _li(ST_SADRZAJ)).replace("__UI_AKO__", _li(UI_AKO)).replace("__UI_SAD__", _li(UI_SADRZAJ)).replace("__UI_LIST__", _li(UI_LISTOVI)).replace("__HP__", '<p hidden aria-hidden="true"><label>Ne popunjavati ovo polje: <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>')


PAGES = [{
    "file": "masterclass.html",
    "title": "Masterclass: Šta kada se desi svađa u kući? | Put oko sebe",
    "desc": ("Snimljeni Zoom masterclass za roditelje o porodičnim svađama, granicama i popravljanju odnosa. "
             "Oko 60 minuta, trajan pristup snimku, 49 €."),
    "body": BODY,
    "scripts": ["assets/js/leptiri.js"],
}, {
    "file": "dostupni-resursi.html",
    "title": "Dostupni resursi za roditelje | Put oko sebe",
    "desc": ("E-knjige Mine Stanić za roditelje: besplatan vodič „Stidljivost“ i priručnik „Učenje kroz igru“ "
             "za decu od 7 do 11 godina (PDF, 52 strane)."),
    "body": RESURSI_BODY,
    "scripts": ["assets/js/leptiri.js"],
}]
