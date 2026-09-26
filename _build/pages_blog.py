# -*- coding: utf-8 -*-
"""Blog — pregled i tekstovi."""

CATS = ["Emocije", "Stidljivost i anksioznost", "Samopouzdanje",
        "Vršnjački odnosi", "Roditeljstvo", "Tinejdžeri"]

POSTS = [
    {
        "slug": "stidljivo-dete",
        "cat": "Stidljivost i anksioznost",
        "tag": "Stidljivost",
        "title": "Stidljivo dete nije problem koji treba rešiti",
        "excerpt": "Zašto „biće mu bolje kad poraste“ nije plan i šta zapravo pomaže detetu koje se povlači.",
        "desc": ("Stidljivo dete nije problem koji treba rešiti. Šta se krije iza povlačenja, zašto „proći će ga“ "
                 "nije plan i kako roditelj može da pomogne — bez guranja i bez etiketa."),
        "read": "6 minuta",
    },
    {
        "slug": "kako-dete-uci-da-kaze-ne",
        "cat": "Samopouzdanje",
        "tag": "Samopouzdanje",
        "title": "Kako dete uči da kaže „ne“",
        "excerpt": "Granica nije drskost. Evo šta se dešava kada dete nikada ne vežba da odbije — i kako to menjamo.",
        "desc": ("Kako naučiti dete da kaže ne, postavi granicu i ostane pristojno. Praktični koraci za roditelje "
                 "dece koja se stalno prilagođavaju drugima."),
        "read": "5 minuta",
    },
    {
        "slug": "anksioznost-kod-dece",
        "cat": "Emocije",
        "tag": "Emocije",
        "title": "Anksioznost kod dece — kada je briga više od brige",
        "excerpt": "Kako da prepoznate razliku između uobičajenog straha i anksioznosti koja detetu sužava svet.",
        "desc": ("Anksioznost kod dece: kako je prepoznati, po čemu se razlikuje od uobičajenog straha i šta roditelj "
                 "može da uradi — bez umirivanja koje pogoršava stvar."),
        "read": "7 minuta",
    },
]

# ---------------------------------------------------------------- Blog index
CHIPS = '<button class="tag" type="button" data-filter="*" aria-pressed="true">Sve</button>' + "".join(
    '<button class="tag" type="button" data-filter="%s" aria-pressed="false">%s</button>' % (c, c) for c in CATS
)

CARDS = "".join(
    '<a class="post reveal" data-cat="%s" href="blog/%s.html"><span class="tag">%s</span>'
    '<h2 class="h3">%s</h2><p>%s</p><span class="post__more">Pročitaj · %s <span class="arr">→</span></span></a>'
    % (p["cat"], p["slug"], p["tag"], p["title"], p["excerpt"], p["read"])
    for p in POSTS
)

BLOG_JS = """<script>
(function(){
  var chips = document.querySelectorAll('[data-filter]');
  var posts = document.querySelectorAll('.post[data-cat]');
  var empty = document.getElementById('blog-prazno');
  chips.forEach(function(c){
    c.addEventListener('click', function(){
      chips.forEach(function(x){ x.setAttribute('aria-pressed','false'); });
      c.setAttribute('aria-pressed','true');
      var f = c.dataset.filter, n = 0;
      posts.forEach(function(p){
        var show = (f === '*' || p.dataset.cat === f);
        p.style.display = show ? '' : 'none';
        if (show) n++;
      });
      if (empty) empty.hidden = n > 0;
    });
  });
})();
</script>
<style>
  [data-filter]{ cursor:pointer; border:1.5px solid var(--line); background:var(--cream); transition:background .2s,border-color .2s,color .2s; }
  [data-filter][aria-pressed="true"]{ background:var(--espresso); border-color:var(--espresso); color:var(--butter); }
  .chips{ display:flex; flex-wrap:wrap; gap:.5rem; margin-bottom:clamp(2rem,4vw,3rem); }
</style>"""

BLOG = """
<section class="page-head">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Početna</a> · Blog</p>
    <div class="split" style="align-items:end">
      <div class="reveal is-in">
        <span class="eyebrow">tekstovi za roditelje</span>
        <h1>O odrastanju, emocijama i <span class="squiggle">odnosima</span></h1>
      </div>
      <div class="reveal" data-d="1">
        <p class="lead">Bez saveta koji zvuče lepo u teoriji, a padnu u vodu onda kada te sustigne umor, dete odbija da
          sarađuje, a ti više ne znaš šta da probaš. Pišem o onome što najčešće čujem od roditelja i dece sa
          kojima radim.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="chips reveal">__CHIPS__</div>
    <div class="posts">__CARDS__</div>
    <p class="lead" id="blog-prazno" hidden style="margin-top:2rem">U ovoj kategoriji još nema objavljenih tekstova.
      Uskoro stižu novi.</p>
  </div>
</section>

<section class="section bg-dark">
  <div class="wrap split">
    <div class="reveal">
      <p class="kicker" style="color:var(--butter-2)">Ostanimo u kontaktu</p>
      <p class="statement">Ne morate da čekate da se pojavi problem da biste pričali o važnim stvarima.</p>
    </div>
    <div class="reveal" data-d="1">
      <p class="lead">Često pravim jednodnevne radionice. Ako želite da budete informisani o aktuelnim datumima i temama,
        ostavite svoj mejl. Povremeno šaljem i informacije o grupnim programima, besplatnim materijalima i
        sadržajima za roditelje.</p>
      <form class="news" style="margin-top:1.4rem" name="novosti-blog" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-ajax data-success="Hvala, prijavljeni ste. Javljamo vam se kad bude novosti.">
        <input type="hidden" name="form-name" value="novosti-blog">
        <input type="hidden" name="subject" value="Prijava za novosti — Put oko sebe">
        <p hidden aria-hidden="true"><label>Ne popunjavati ovo polje: <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
        <label class="sr-only" for="news-mail-b">Vaš email</label>
        <input id="news-mail-b" name="Email" type="email" required placeholder="vas@email.com" autocomplete="email">
        <button class="btn btn--warm" type="submit">Želim da ostanem u toku</button>
        <p class="form__msg" hidden role="status" aria-live="polite" style="grid-column:1/-1"></p>
      </form>
      <p class="tiny" style="margin-top:.9rem">Bez svakodnevnih mejlova i zatrpavanja inboxa.</p>
    </div>
  </div>
</section>
"""

BLOG = BLOG.replace("__CHIPS__", CHIPS).replace("__CARDS__", CARDS)


# ---------------------------------------------------------------- Tekstovi
def article(p, lede, html, cta_href="../kontakt.html", cta_label="Pošalji upit"):
    others = [q for q in POSTS if q["slug"] != p["slug"]][:2]
    more = "".join(
        '<a class="post" href="%s.html"><span class="tag">%s</span><h3>%s</h3><p>%s</p>'
        '<span class="post__more">Pročitaj <span class="arr">→</span></span></a>'
        % (q["slug"], q["tag"], q["title"], q["excerpt"]) for q in others
    )
    return """
<section class="page-head">
  <div class="wrap wrap-narrow" style="padding-inline:0">
    <p class="crumbs"><a href="../index.html">Početna</a> · <a href="../blog.html">Blog</a> · %(tag)s</p>
    <span class="tag">%(cat)s</span>
    <h1 style="margin-top:1rem;font-size:clamp(2.1rem,1.2rem + 3.6vw,3.4rem)">%(title)s</h1>
    <p class="lead" style="margin-top:1.2rem">%(lede)s</p>
    <p class="small" style="margin-top:1rem">Piše: Mina Stanić · %(read)s čitanja</p>
  </div>
</section>

<section class="section" style="padding-top:clamp(2rem,4vw,3rem)">
  <div class="wrap">
    <article class="article">%(html)s
      <div class="note" style="margin-top:2.5rem">Ovaj tekst je opšteg karaktera i ne predstavlja psihološku procenu
        niti zamenu za individualnu stručnu podršku. Ako prepoznajete svoje dete u opisanom, slobodno mi se javite.</div>
      <div class="btn-row" style="margin-top:2rem">
        <a class="btn" href="%(cta_href)s">%(cta_label)s <span class="arr">→</span></a>
        <a class="btn btn--ghost" href="../index.html#putokaz-sekcija">Uradi kratak upitnik</a>
      </div>
    </article>
  </div>
</section>

<section class="section bg-sand">
  <div class="wrap">
    <div class="sec-head reveal"><p class="kicker">Još tekstova</p><h2>Možda vas zanima i ovo</h2></div>
    <div class="posts posts--2">%(more)s</div>
  </div>
</section>
""" % dict(p, lede=lede, html=html, more=more, cta_href=cta_href, cta_label=cta_label)


A1 = """
<p>„Pa dobro, samo je malo stidljiv. Proći će ga.“</p>
<p>Ovu rečenicu čujem često — i razumem odakle dolazi. Roditelj ne želi da od deteta pravi problem, a i sam se seća
kako je nekada bio povučen pa je „nekako prošlo“. Problem je što povlačenje ponekad zaista prođe samo od sebe, a
ponekad tiho zauzme sve više prostora: prvo na rođendanima, pa na času, pa u odabiru srednje škole.</p>

<h2>Stidljivost nije osobina koju treba iskoreniti</h2>
<p>Postoji velika razlika između <strong>temperamenta</strong> i <strong>ograničenja</strong>.</p>
<p>Neka deca su po prirodi tiša, sporije ulaze u nove situacije i treba im vremena da procene prostor pre nego što se
uključe. To nije mana. To je način na koji funkcionišu — i najčešće ide uz posmatranje, promišljanje i veliku
osetljivost na ono što se dešava oko njih.</p>
<p>Ali kada dete zbog stidljivosti prestane da radi stvari koje <em>želi</em> da radi — kada ne podigne ruku iako zna
odgovor, kada ne priđe grupi iako bi baš voleo, kada ne kaže da mu je nešto krivo jer bi to nekome smetalo — tada
stidljivost više nije samo temperament. Tada je postala granica koja odlučuje umesto deteta.</p>

<blockquote>Cilj nije da tiho dete postane najglasnije. Cilj je da stidljivost ne bira umesto njega.</blockquote>

<h2>Šta se najčešće krije iza povlačenja</h2>
<ul>
  <li><strong>Strah od greške.</strong> Dete radije ne pokuša nego da pokuša i ispadne „glupo“.</li>
  <li><strong>Strah od procene.</strong> Ne plaši se toliko zadatka koliko toga šta će drugi pomisliti.</li>
  <li><strong>Nedostatak iskustva.</strong> Nikada nije uvežbalo <em>kako</em> se prilazi, pita, odbija.</li>
  <li><strong>Prethodno iskustvo koje je zabolelo.</strong> Jedno ismevanje ume da traje mnogo duže nego što odrasli misle.</li>
</ul>
<p>Zato prvo pitanje nikada nije „kako da ga oslobodimo stidljivosti“, nego <strong>„šta se ovom detetu dešava kada
treba da se uključi“</strong>.</p>

<h2>Šta pomaže, a šta pogoršava</h2>
<h3>Ne pomaže</h3>
<ul>
  <li>Guranje u situaciju bez pripreme („Idi, pozdravi ih, šta se stidiš!“).</li>
  <li>Etiketa pred drugima („Ona vam je stidljiva, izvinite.“). Dete tada dobija identitet, ne podršku.</li>
  <li>Poređenje sa bratom, sestrom ili drugom iz razreda.</li>
  <li>Preuzimanje svake komunikacije umesto njega — trajno, a ne privremeno.</li>
</ul>
<h3>Pomaže</h3>
<ul>
  <li><strong>Priprema unapred.</strong> „Sutra idemo na rođendan. Biće Marko i Ana koje znaš. Ako ti bude teško, možeš
    da dođeš do mene i to je sasvim u redu.“ Predvidivost smanjuje napetost.</li>
  <li><strong>Mali koraci sa jasnim ishodom.</strong> Ne „budi slobodniji“, nego „danas ćeš ti reći prodavcu šta želiš“.</li>
  <li><strong>Vežbanje rečenica.</strong> Deci mnogo pomaže kada unapred znaju <em>šta tačno</em> mogu da kažu:
    „Mogu li da se igram sa vama?“, „Ne razumem, možete li ponoviti?“</li>
  <li><strong>Priznanje pokušaja, ne samo rezultata.</strong> „Video sam da si prišao. Znam da ti to nije bilo lako.“</li>
  <li><strong>Vaše mirno lice.</strong> Ako roditelj deluje zabrinuto svaki put kada dete zaćuti, dete zaključi da je
    njegovo ćutanje zaista opasno.</li>
</ul>

<h2>Kada ima smisla potražiti podršku</h2>
<p>Ne mora svako tiho dete kod savetnika. Ali ima smisla javiti se kada primetite nešto od ovoga:</p>
<ul>
  <li>dete izbegava situacije koje je ranije volelo;</li>
  <li>izostaju prijateljstva i dete je zbog toga tužno (a ne samo vi);</li>
  <li>javljaju se stomačne tegobe, glavobolje ili nesanica pred školu i dešavanja;</li>
  <li>dete često govori „ja to ne umem“, „svima je lakše nego meni“;</li>
  <li>povlačenje traje mesecima i širi se na nove situacije.</li>
</ul>
<p>U individualnom radu ne „popravljamo“ dete. Prvo gradimo odnos u kome ono sme da bude tiho — jer se tek iz sigurnosti
kreće napred. Onda, kroz igru, razgovor, crtanje i konkretne vežbe, radimo na tome da ima izbor: da može da ćuti kada
želi i da progovori kada želi.</p>
"""

A2 = """
<p>Postoji jedno dete koje roditelji retko prijavljuju na savetovanje: ono koje nikome ne pravi problem.</p>
<p>Uvek pristane. Nikada se ne buni. Podeli igračku i kad neće. Ostane duže u igri iako je umorno. Kaže „svejedno mi
je“ i kad mu nije svejedno. Sa strane izgleda kao vaspitano dete. Iznutra je dete koje je naučilo da je najsigurnije
kada nikome ne smeta.</p>

<h2>Zašto je „ne“ teško</h2>
<p>Deci je odbijanje teško iz tri razloga, i sva tri smo mi odrasli učestvovali da nastanu:</p>
<ul>
  <li><strong>Uči se da je poslušnost isto što i dobrota.</strong> Kada dete godinama čuje da je „dobro“ onda kada
    posluša, teško mu je da poveruje da sme da ne pristane.</li>
  <li><strong>Plaši se posledice po odnos.</strong> „Ako kažem ne, neće me zvati sledeći put.“</li>
  <li><strong>Nema rečenicu.</strong> Zna da ne želi, ali ne zna <em>kako</em> se to kaže bez svađe.</li>
</ul>

<blockquote>Granica nije drskost. Granica je rečenica koju dete izgovori umesto da se povuče ili eksplodira.</blockquote>

<h2>Četiri koraka koja rade</h2>
<h3>1. Odvojite osećanje od ponašanja</h3>
<p>„Vidim da ti nije prijalo kada te je gurnuo.“ Dete prvo mora da prepozna da je nešto <em>ne</em> pre nego što ga
izgovori. Mnoga deca preskoče taj korak jer su naviknuta da odmah pređu na prilagođavanje.</p>

<h3>2. Dajte mu konkretne rečenice</h3>
<p>Apstraktno „postavi granicu“ detetu ne znači ništa. Konkretno mu znači:</p>
<ul>
  <li>„Ne želim to da radim.“</li>
  <li>„Stani, ne sviđa mi se kada mi tako govoriš.“</li>
  <li>„Mogu da ti pozajmim, ali mi vrati danas.“</li>
  <li>„Ne mogu sada, možemo sutra.“</li>
</ul>
<p>Uvežbajte ih kod kuće naglas, kroz igru uloga. Deci je mnogo lakše kada im rečenica već „stoji u ustima“.</p>

<h3>3. Dozvolite „ne“ i vama</h3>
<p>Ovo je najteži deo. Ako dete sme da kaže ne samo drugima, a kod kuće se svako odbijanje tumači kao bezobrazluk,
poruka je zbunjujuća. Ne mora svako „neću“ da bude prihvaćeno — ali može da bude <em>čuto</em>:</p>
<p>„Razumem da ne želiš da ugasiš tablet. Ipak je vreme za spavanje. Možeš da budeš ljut zbog toga.“</p>
<p>Dete tada uči nešto ključno: da granica može da postoji i da odnos preživi.</p>

<h3>4. Ne spašavajte prerano</h3>
<p>Kada roditelj svaki put umesto deteta kaže „on to ne želi“, dete ostane bez vežbe. Prvo mu dajte priliku, pa tek onda
podršku: „Hoćeš ti da mu kažeš ili da kažemo zajedno?“</p>

<h2>Šta kada dete kaže „ne“ i bude mu teško</h2>
<p>Biće. Nekada će ga drug zaista preskočiti sledeći put. To je trenutak kada roditelji poklekne i kažu „vidiš, bolje
je da si pristao“. Umesto toga, vredi reći:</p>
<p>„Znam da je bilo neprijatno. Ali ti si rekao ono što stvarno misliš. To je hrabro. Hajde da vidimo šta sada možemo.“</p>
<p>Dete tako uči da je neprijatnost prolazna, a poverenje u sebe trajno.</p>

<h2>Kada je vreme za podršku sa strane</h2>
<p>Ako primećujete da vaše dete gotovo nikada ne izrazi neslaganje, da se stalno prilagođava, da ga druga deca lako
nagovore ili da posle druženja deluje iscrpljeno i tužno — to je dobar trenutak da neko sa strane vežba sa njim ono
što kod kuće već pokušavate. Nekada je deci lakše da to prvo isprobaju sa nekim ko nije mama ili tata.</p>
"""

A3 = """
<p>Sva deca se ponekad plaše. Straha od mraka, od psa, od prvog dana u školi — to je normalan deo odrastanja i
uglavnom prođe sam.</p>
<p>Anksioznost je nešto drugo. Ona ne dolazi samo kada postoji razlog. Ona dolazi <em>unapred</em>, ostaje i posle,
i polako sužava prostor u kome se dete kreće.</p>

<h2>Po čemu se razlikuje od uobičajenog straha</h2>
<ul>
  <li><strong>Trajanje.</strong> Strah prođe kada prođe situacija. Anksioznost ostaje danima pre i posle.</li>
  <li><strong>Obim.</strong> Strah je vezan za jednu stvar. Anksioznost se širi: prvo kontrolni, pa škola, pa izlasci.</li>
  <li><strong>Telo.</strong> Stomak, glavobolja, mučnina ujutru, teško uspavljivanje, grickanje noktiju.</li>
  <li><strong>Pitanja.</strong> Mnogo „šta ako“. „Šta ako se izgubim?“, „Šta ako se mama ne javi?“, „Šta ako svi vide
    da grešim?“</li>
  <li><strong>Izbegavanje.</strong> Najvažniji znak. Dete počne da se izvlači iz situacija — i tada anksioznost dobija hranu.</li>
</ul>

<blockquote>Svako izbegavanje kratkoročno donosi olakšanje, a dugoročno anksioznosti poručuje: bio si u pravu, bilo je opasno.</blockquote>

<h2>Zašto umirivanje ponekad pogorša stvar</h2>
<p>Kada dete pita „Šta ako se razbolim na ekskurziji?“, prirodno je odgovoriti „Nećeš, ne brini“. Ali ako se to pitanje
ponovi pedeseti put, a odgovor je uvek isti, dete ne uči da podnese neizvesnost — uči da mu je za smirenje potreban
roditelj.</p>
<p>Umesto toga pomaže odgovor koji priznaje osećanje i vraća detetu sposobnost:</p>
<p>„Vidim da te to brine. Stvarno ne možemo znati sigurno. Šta bi uradio ako se to desi?“</p>
<p>Cilj nije da dete prestane da brine. Cilj je da briga prestane da odlučuje.</p>

<h2>Šta roditelj može da uradi</h2>
<ul>
  <li><strong>Imenujte, ne umanjujte.</strong> „Zvuči kao da ti je uznemirujuće“ radi bolje od „nema tu šta da se brine“.</li>
  <li><strong>Vratite predvidivost.</strong> Ritual pred spavanje, jasna najava šta sledi, isti redosled jutra.</li>
  <li><strong>Male doze izlaganja.</strong> Ne velika hrabrost odjednom, nego korak po korak — i svaki priznat.</li>
  <li><strong>Ograničite „proveravanje“.</strong> Dogovorite se: na isto pitanje odgovarate jednom, pa zajedno vežbate
    šta dete može samo sebi da kaže.</li>
  <li><strong>Pazite na sopstvenu napetost.</strong> Anksiozna deca čitaju roditelje bolje nego što mi mislimo.</li>
  <li><strong>Telo pre glave.</strong> Sporo izdisanje, hladna voda na ruke, pokret. Kada je telo preplavljeno,
    razgovor ne ulazi.</li>
</ul>

<h2>Kada potražiti stručnu podršku</h2>
<p>Ima smisla javiti se kada:</p>
<ul>
  <li>tegobe traju duže od nekoliko nedelja i pojačavaju se;</li>
  <li>dete izbegava školu, društvo ili aktivnosti koje je volelo;</li>
  <li>javljaju se telesni simptomi bez medicinskog uzroka;</li>
  <li>san i apetit su izmenjeni;</li>
  <li>dete govori o sebi kao o nekome ko „ništa ne može“.</li>
</ul>
<p>U radu sa decom anksioznost ne „isterujemo“. Pomažemo detetu da je prepozna, da razume šta mu telo govori i da dobije
konkretne alate umesto izbegavanja. Roditelje uključujem u proces jer se najveći deo promene dešava između susreta —
kod kuće, u realnim situacijama.</p>
<p><strong>Važno:</strong> ako postoji sumnja na zdravstveni uzrok simptoma, na intenzivnu anksioznost koja ozbiljno
ometa svakodnevni život ili na bilo kakav rizik po bezbednost deteta, prvi korak je pedijatar ili nadležni stručnjak
za mentalno zdravlje dece.</p>
"""

ARTICLES = {"stidljivo-dete": A1, "kako-dete-uci-da-kaze-ne": A2, "anksioznost-kod-dece": A3}

LEDE = {
    "stidljivo-dete": "Povlačenje nije neposlušnost, ali nije ni nešto što uvek samo prođe. Evo kako da prepoznate razliku i šta zaista pomaže.",
    "kako-dete-uci-da-kaze-ne": "Dete koje nikada ne kaže „ne“ nije nužno dobro vaspitano. Ponekad je samo naučilo da je najsigurnije kada nikome ne smeta.",
    "anksioznost-kod-dece": "Strah prođe kada prođe situacija. Anksioznost ostaje i polako sužava prostor u kome se dete kreće.",
}

PAGES = [{
    "file": "blog.html",
    "title": "Blog — tekstovi za roditelje | Put oko sebe",
    "desc": ("Tekstovi o stidljivosti, anksioznosti, emocijama, samopouzdanju, vršnjačkim odnosima i roditeljstvu — "
             "iz prakse porodičnog savetnika Mine Stanić."),
    "body": BLOG + BLOG_JS,
}]

for p in POSTS:
    PAGES.append({
        "file": "blog/%s.html" % p["slug"],
        "active": "blog.html",
        "prefix": "../",
        "title": "%s | Put oko sebe" % p["title"],
        "desc": p["desc"],
        "body": article(p, LEDE[p["slug"]], ARTICLES[p["slug"]]),
    })
