# Put oko sebe — sajt (Mina Stanić)

Statički sajt (čist HTML/CSS/JS, bez build alata i bez frejmvorka).
Može da se okači na bilo koji hosting — Netlify, Vercel, GitHub Pages, cPanel, bilo šta.

---

## Struktura

```
put-oko-sebe/
├── index.html                    Početna (hero, načini rada, PUTOKAZ upitnik, manifest, blog, newsletter)
├── individualni-rad.html         Individualni rad sa decom, tinejdžerima i mladima (#mladi)
├── grupni-programi.html          Grupni rad + galerija + jednodnevne radionice
├── domina.html                   Landing strana programa DOMINA (moduli, cena, FAQ)
├── sos-za-roditelje.html         SOS usluga
├── veliki-mali-razgovori.html    Kartice
├── o-meni.html                   O meni, manifest (#manifest), pristup, edukacije
├── blog.html                     Pregled tekstova + filter po kategoriji
├── blog/                         3 teksta
├── kontakt.html                  Forma + direktni kanali
├── sitemap.xml, robots.txt       Generišu se automatski
├── assets/
│   ├── css/style.css             Ceo dizajn sistem (jedan fajl, komentarisan po sekcijama)
│   ├── js/main.js                Header, meni, otkrivanje pri skrolu, ručne oznake, forme
│   ├── js/quiz.js                Interaktivni upitnik „Putokaz"
│   └── img/                      Obrađene fotografije (.webp) + og.jpg
└── _build/                       Generator stranica (Python) — vidi ispod
```

## Kako se menja sadržaj

HTML fajlovi u korenu su **generisani**. Ne menjaj ih direktno — prepisaće se.
Tekst je u `_build/pages_*.py`:

| Fajl | Šta sadrži |
|---|---|
| `_build/pages_home.py` | Početna |
| `_build/pages_services.py` | Individualni rad, Grupni programi, SOS, Kartice |
| `_build/pages_domina.py` | DOMINA |
| `_build/pages_about.py` | O meni, Kontakt |
| `_build/pages_blog.py` | Blog i tekstovi |
| `_build/build.py` | Header, footer, meta tagovi, navigacija, kontakt podaci |

**Meni** se definiše u `NAV` (u `_build/build.py`). Stavka je ili `("fajl.html", "Naziv")`
ili grupa `(None, "Naziv", [pod-stavke])` — grupa se na desktopu prikazuje kao padajući
meni, a u mobilnom meniju kao naslov sa uvučenim stavkama. Trenutno su četiri strane rada
(+ DOMINA) grupisane pod **„Načini rada"**. Roditeljska stavka se sama označi kao aktivna
kada si na nekoj od njenih pod-strana.


Posle izmene:

```bash
py _build/build.py
```

Lokalni pregled:

```bash
py -m http.server 5190 --directory put-oko-sebe
```

(već postoji unos `putokosebe` u `D:\Claudecode\.claude\launch.json`)

---

## Dizajn sistem

Preuzet direktno sa njenog Instagrama (@put.oko.sebe) — boje su izmerene iz objava.

**Boje** (CSS promenljive na vrhu `style.css`) — topli zemljani tonovi.

| Token | Vrednost | Uloga |
|---|---|---|
| `--bg` | `#FAF7F2` | topli lan — pozadina sajta |
| `--surface` | `#F3EDE2` | pesak/oatmeal — kartice i bedževi |
| `--surface-subtle` | `#ECE4D5` | blagi hover, naizmenične sekcije |
| `--warm` | `#EAD3A2` | pastelna oker — istaknuti blokovi i tagovi |
| `--sage` | `#8C9A86` | zagasita maslinasta — **samo ukras**, nikad tekst |
| `--ink` | `#443B34` | **jedan braon za ceo sajt** (uzorak koji je Mina poslala) — naslovi, tekst, dugmad |
| `--espresso` | `#443B34` | isti braon za tamne sekcije, podnožje i kviz |
| `--ink-soft` | `#6A5E56` | podnaslovi, meta podaci, opisi |
| `--ink-soft-warm` | `#5E524B` | isto, ali na oker žutoj podlozi |
| `--accent` | `#C87258` | terakota — ispune, potezi, ukrasi |
| `--accent-hover` | `#B35E46` | tamnija terakota za hover |
| `--accent-ink` | `#8A4233` | terakota za **tekst i linkove** |
| `--line` | `rgba(44,37,35,.08)` | diskretne linije |

**Dva tona su dodata na zadatu paletu**, jer zadate vrednosti ne prolaze kontrast
kao tekst:

- `accent #C87258` daje 3.27:1 na pozadini i **2.39:1 na oker žutoj** — premalo za
  tekst. Zato `--accent` služi za ispune i ukrase, a sav akcentovani **tekst** ide u
  `--accent-ink #8A4233` (4.9–6.8:1 na svim svetlim podlogama).
- `textSecondary #6E6259` daje **4.03:1 na oker žutoj**. Na tim površinama
  (`.bg-warm`, `.card--warm`, `.price`, `.cta--light`) sama promenljiva `--ink-soft`
  se redefiniše na `--ink-soft-warm` i nasleđuje je sve unutra (4.57:1).

Provereno na iscrtanim stranama: **992 tekstualna elementa na 10 strana, nula padova**
kontrasta (AA: 4.5:1 za sitan tekst, 3:1 za veliki).

**Klase za pozadinu sekcije:** `.bg-base`, `.bg-surface`, `.bg-surface-soft`,
`.bg-warm`, `.bg-warm-soft`, `.bg-sand`, `.bg-dark`.
Kartice: `.card--base`, `.card--warm`, `.card--sand`, `.card--dark`.
CTA blok ima i svetlu varijantu `.cta--light`.

Stari nazivi (`--cream`, `--butter`, `--coral`, `--pink`…) zadržani su kao aliasi na
vrhu `:root`, da se ne lomi ostatak fajla — pokazuju na nove tonove.

**Font: Montserrat** (jedna porodica, težine 400–800) — isti grotesk koji koristi na
objavama. Ima punu srpsku dijakritiku.

**Njen tipografski potpis:** naslov u osnovnoj težini (700) + naglašena reč u najtežoj
(800) i u koralnoj. U markupu je to `<span class="hi">reč</span>`. Isto važi za
`<strong>` unutar naslova.

**Logo** je tipografski: `put oko sebe`, Montserrat 800, malim slovima, sa „oko" u
koralnoj — ista tehnika bojenja reči kao na objavama. Nema crtanog znaka.

**Ostali prepoznatljivi elementi**
- `.squiggle` — ručno crtano podvlačenje reči, crta se pri skrolu; ako se tekst prelomi,
  linija prati **poslednji red**.
- `.circled` — ručno crtan krug oko reči (ne prelama se).
- `.frame--arch` — fotografije u luku; `.hero__blob` — žuta mrlja iza fotografije.
- `.photo-hero` — zaglavlje sa fotografijom preko cele širine kao pozadinom (koristi ga
  **Individualni rad**). Vidljivost fotografije je jedna promenljiva, `--photo-op` (sada `.1` = 10%),
  u istoj klasi u `style.css`. Za telefone postoji poseban uspravan isečak (`<picture>`).
  Fotografije sa WhatsApp-a su široke 900px, pa je na velikim ekranima slika blago meka —
  na 10% se to ne primećuje, ali ako Mina ima originale, bolje je koristiti njih.
- `✳` kao oznaka u listama i ispod fotografija — kao na njenim objavama.
- Zrno preko cele stranice (`body::after`).
- `.reveal` — otkrivanje pri skrolu, poštuje `prefers-reduced-motion`.

**Keširanje:** `style.css` i JS fajlovi dobijaju `?v=<otisak sadržaja>` pri svakom
buildu, pa posetioci uvek vide novu verziju bez ručnog čišćenja keša.

## Uvodna animacija (intro)

Samo na **naslovnoj**. `assets/js/intro.js` + blok „20b" u `style.css`.
Koreografija (desktop; na telefonu je sve ~25% kraće):

| Faza | Vreme | Šta se dešava |
|---|---|---|
| 1 | 0.0–1.2s | tamni preloader, brojač 0–100%, linija napretka, natpis u sredini |
| 2 | 1.2–2.4s | dva panela se otvaraju odozdo nagore (`clip-path`), slika se de-zumira 1.22 → 1 |
| 3 | 2.4–3.2s | paneli krenu ka svojim kadrovima u herou i gase se; hero se otkriva ispod; skrol se otključava |
| 4 | 2.8–3.5s | navigacija sleće odozgo, naslov izranja **red po red** |

Krivulja je `cubic-bezier(.76, 0, .24, 1)` za sve faze. Trajanja su na jednom mestu —
objekat `T` u `intro.js`; on ih prosleđuje CSS-u kao `--intro-open` i `--intro-settle`,
pa se JS i CSS ne mogu razići.

**Gate.** Mala skripta u `<head>` (`INTRO_BOOT` u `build.py`) postavlja `html.intro-on`
**pre prvog iscrtavanja**, i to samo ako: JS radi, `sessionStorage.intro_shown` je prazan
i nije uključeno „smanji animacije". Ako klase nema, ceo overlay je `display:none`, hero
je odmah vidljiv, a `intro.js` skloni mrtav markup iz DOM-a. Zato nema treptaja ni
zaglavljivanja ako skripta zakaže.

**Izlaz iz introa je jedan** (`finish()`), i za normalan kraj i za preskakanje klikom /
Esc / Enter / razmak. Sigurnosni tajmer ga pozove ako nešto zapne, pa se stranica uvek
otključa. `done` zastavica čuva da se ne izvrši dvaput.

**Tekst red po red:** `splitWords()` obmotava svaku reč u masku, ali je ostavlja unutar
njenog roditelja — zato `.hi` i `.squiggle` i dalje rade. Reči sa istom gornjom ivicom
dobijaju isti `--l`, pa se čita kao izranjanje reda po red. Maske imaju `padding` +
negativnu marginu da ne odseku srpsku dijakritiku (Ć, Č, Ž, Š, Đ idu iznad velikih slova).
Po završetku se `--l`/`--wd` skidaju i šalje se `resize`, da `main.js` premeri podvlačenje.

**Hero (20.09., pojednostavljen):** levo tekst, desno **Mina u velikom asimetričnom srcu** —
ništa više. Uklonjeni su na zahtev: doodle srce, rukopisna beleška („Sva deca zaslužuju da
se čuju."), fotografija dece u mrlji i obe grančice. Arhiva njihovog markupa je u
`_build/arhiva/hero-dekoracije.html` (slika `assets/img/hero-deca-full.webp` je ostala),
pa se lako vraćaju.

- **Visina prati ekran, ne širinu.** `--art-h: clamp(480px, 100svh − 70px − padding, 700px)`;
  naslov ima gornju granicu `6.3svh`. Cela naslovna staje u prvi prikaz i na 1366×700.
- **Od 1000px sve živi u `.hero__stage`** — kutiji odnosa 1.22:1 čija je širina
  `min(art-h × 1.22, kolona + bleed + zalet ulevo)`, prilepljena uz dno i desnu ivicu.
  Ispod 1000px `.hero__stage` je `display:contents` i slaže se u koloni.
- **Mina je centrirana u srcu** preko `left:50%; translate:-66% 0` (lice je na ~66% širine
  isečka; `translate` je odvojen od `transform` koji koristi intro), pa je lice ispod useka
  srca na svakoj širini. Isečak ide do samog dna sekcije (`bottom:-7%`), bez belog prelaza.
- **Srce** (`.hero__heartbg`) je **nepravilno i nisko**: režnjevi nisu isti (levi manji i niži, desni veći i viši), ivica je blago talasasta, celo je nagnuto −8° i spušteno (`top:8–15%`), pa glava i ramena ostaju iznad njega, a šiljak se gubi iza donje ivice sekcije. SVG sa gradijentom `#F7DF9A → #FAE8B4 → #FDF3D3` i blagom
  senkom (ravna `#FBEEC8` skoro nije vidljiva na `#FEF7DD`). Nema ćoškastih mrlja; umesto
  njih blag radijalni sjaj u pozadini sekcije.
- **Poruka na srcu** (`.hero__note`, vraćena po zahtevu): „Sva deca zaslužuju da se čuju." u Kalamu 400, nagnuta −9°, na desnom režnju žutog srca, sa **jednim** braon srcem ispod (`.hero__note-heart`, tanka linija). Font se skalira sa scenom (`cqw`); na telefonu je pomerena uz desnu ivicu da ne pređe preko Mine kose.
- **Pečat / logo je uklonjen** sa naslovne na zahtev (leptir u krugu, `.hero__badge`). Header i podnožje takođe imaju samo natpis.
- **Fotografija u pozadini** (`.hero__bgphoto`, `assets/img/hero-pozadina.webp`, zagrljaj Mine i dece): **15% vidljivosti**, menja se jednom promenljivom `--hero-photo-op` na `.hero`. Leži iznad pozadinske boje a ispod svega ostalog (`z-index:-1` u izolovanom kontekstu sekcije), a donji beli prelaz je topi u sledeću sekciju. Pošto je iza teksta, prigušeni tekst u herou je tamniji (`--h-body:#574B44`) — tamni okvir prozora na 15% spustio bi običnu `--ink-soft` ispod 4.5:1.
- „Stack" raspored počinje ispod **1000px**; između 1000 i 1279px kolone su `.9fr / 1.2fr`,
  naslov malo manji, dugmad `nowrap`.

**Tipografija:** naslovi na celom sajtu, uključujući i hero, idu u `Montserrat` 700 —
tako je naslovna ujednačena sa ostalim stranama. Logo je samo natpis „PUT OKO SEBE" u Montserratu 800 (monogram, crta i listić su uklonjeni; Playfair Display više nije učitan),
a `Kalam` za rukopisnu belešku. Sva tri imaju punu srpsku dijakritiku.

**Boje u herou:** žute površine (podloga, srce, mrlje, zlatna ivica) su iz makete, ali
**sav tekst, dugmad i linije koriste paletu sajta** — lokalne promenljive `--h-ink`,
`--h-body`, `--h-btn` i `--h-script` pokazuju na `--ink` / `--ink-soft`. Zato se hero
naslov poklapa sa `h2` na ostatku sajta do na piksel.

**Logo** je sada monogram (serifno „P" sa grančicom) + tanka crta + natpis `PUT OKO SEBE`
u razmaknutom serifu, sa zlatnim listićem iznad „oko" — sve inline SVG, bez slike.

## Uvodna animacija (intro)

Samo na **naslovnoj**. `assets/js/intro.js` + blok „20b" u `style.css`.
Koreografija (desktop; na telefonu je sve ~25% kraće):

| Faza | Vreme | Šta se dešava |
|---|---|---|
| 1 | 0.0–1.2s | tamni preloader, brojač 0–100%, linija napretka, natpis u sredini |
| 2 | 1.2–2.4s | dva panela se otvaraju odozdo nagore (`clip-path`), slika se de-zumira 1.22 → 1 |
| 3 | 2.4–3.2s | paneli krenu ka svojim kadrovima u herou i gase se; hero se otkriva ispod; skrol se otključava |
| 4 | 2.8–3.5s | navigacija sleće odozgo, naslov izranja **red po red** |

Krivulja je `cubic-bezier(.76, 0, .24, 1)` za sve faze. Trajanja su na jednom mestu —
objekat `T` u `intro.js`; on ih prosleđuje CSS-u kao `--intro-open` i `--intro-settle`,
pa se JS i CSS ne mogu razići.

**Gate.** Mala skripta u `<head>` (`INTRO_BOOT` u `build.py`) postavlja `html.intro-on`
**pre prvog iscrtavanja**, i to samo ako: JS radi, `sessionStorage.intro_shown` je prazan
i nije uključeno „smanji animacije". Ako klase nema, ceo overlay je `display:none`, hero
je odmah vidljiv, a `intro.js` skloni mrtav markup iz DOM-a. Zato nema treptaja ni
zaglavljivanja ako skripta zakaže.

**Izlaz iz introa je jedan** (`finish()`), i za normalan kraj i za preskakanje klikom /
Esc / Enter / razmak. Sigurnosni tajmer ga pozove ako nešto zapne, pa se stranica uvek
otključa. `done` zastavica čuva da se ne izvrši dvaput.

**Tekst red po red:** `splitWords()` obmotava svaku reč u masku, ali je ostavlja unutar
njenog roditelja — zato `.hi` i `.squiggle` i dalje rade. Reči sa istom gornjom ivicom
dobijaju isti `--l`, pa se čita kao izranjanje reda po red. Maske imaju `padding` +
negativnu marginu da ne odseku srpsku dijakritiku (Ć, Č, Ž, Š, Đ idu iznad velikih slova).
Po završetku se `--l`/`--wd` skidaju i šalje se `resize`, da `main.js` premeri podvlačenje.

**Hero:** split — tekst levo (`.hero__text`, najviše 50% širine), a Minina fotografija
(`.hero__photo`) ide **preko cele desne strane**, od vrha do dna sekcije i do same ivice
ekrana. Leva ivica fotografije se gradijentom stapa sa podlogom, bez tvrdog reza.
Naslov u herou je namerno manji od globalnog `h1` (`clamp(1.95rem … 3.05rem)`).
Na telefonu je raspored kolona: tekst prvi (da naslov bude odmah vidljiv), fotografija
ispod preko cele širine — zato `align-items:stretch`, inače je `center` sa desktopa
stisne na širinu sadržaja.

`data-flip-target="portret"` povezuje fotografiju sa desnim panelom uvodne animacije;
`aimPanels()` izmeri oba i izračuna transformaciju. Levi panel nema par u herou — njega
CSS zatvara nagore i tako otkriva tekst.

## Forme

Nema backend-a. Sve forme (kontakt, newsletter, prijava za radionice) sastavljaju
**mailto** poruku ka `putokosebe@gmail.com` — otvori se korisnikov mejl program sa
popunjenim tekstom. Radi svuda, bez servera i bez pretplate.

Ako kasnije zatreba prava forma (da stiže u inbox bez otvaranja mejl programa),
najjednostavnije je Formspree ili Netlify Forms — menja se samo `action` na formi
i uklanja `data-mailto` atribut; logika je u `assets/js/main.js` (funkcija na dnu).

**Pametan detalj:** linkovi tipa `kontakt.html?usluga=domina` automatski
pretpopunjavaju polje „Oblik podrške" i menjaju naslov mejla. Podržane vrednosti:
`individualni`, `mladi`, `grupni`, `domina`, `sos`, `kartice`.

---

## Upitnik „Putokaz"

`assets/js/quiz.js` — 4 pitanja, rezultat odmah na stranici, bez mejla i bez prijave.

Logika:
- Pitanja 2–4 nose bodove za SOS / Individualni / Grupni / Kartice.
- Pitanje 1 je **filter**: „Za sebe / mladu osobu" uvek vodi na individualni rad sa
  mladima (grupni program i kartice su za decu, SOS je za roditelje).
- Kod izjednačenog rezultata prikazuje se kombinovani ekran sa dve opcije.
- Za tinejdžere uz grupni rezultat ide napomena da je DOMINA za uzrast 8–14.
- Ispod svakog rezultata stoji ograda da upitnik nije psihološka procena.

Pitanja i tekstove rezultata menjaš u nizovima `QUESTIONS` i `R` na vrhu fajla.

---

## Pre objave — šta treba od Mine

1. **Domen.** U `_build/build.py`, `SITE["url"]` je **`https://putokosebe.com`** (pravi domen, potvrdila Mina 26.09.). Ako se domen menja, promeni ga tu pa pokreni build — popravlja canonical,
   og:url i sitemap.
2. **Iskustva roditelja.** Sekcija je ubačena (vidi dole), ali proveriti da su roditelji pristali na objavu svojih poruka.
   Kada stignu, idu na `domina.html` (ispod „Šta tvoje dete dobija").
3. **Kartice „Veliki mali razgovori":** cena, dostava i način poručivanja. Sada piše
   da se javi na mejl/Instagram. Takođe, šest primera pitanja na toj strani su
   **ilustrativni** — treba ih zameniti stvarnim pitanjima sa kartica
   (označeno HTML komentarom u `_build/pages_services.py`).
4. **DOMINA — rezervaciona uplata.** U njenom Canva materijalu stoji na jednom mestu
   100 €, a u FAQ-u 85 €. Na sajtu je 100 €, a FAQ je napisan bez iznosa. Neka potvrdi.
5. **DOMINA — datumi.** Iz Canva stranice su se videli samo drugi dani u paru, pa su
   rekonstruisani kao 26/27.9, 10/11.10, 24/25.10, 7/8.11, 21/22.11, 5/6.12, 19/20.12.
   Neka proveri. (Rok „preostali deo prve rate do 19.9." nije stavljen na sajt jer je
   datum vezan za ovu generaciju — dodati ako i dalje važi.)
6. **Blog tekstovi su nacrti.** Tri teksta su napisana u njenom tonu, na osnovu njenih
   materijala, i ciljaju pretrage koje je navela (stidljivo dete, dete ne zna da kaže
   ne, anksioznost kod dece). Treba da ih pročita i potvrdi ili prepravi pre objave.
7. **Fotografije dece.** Na sajtu su fotografije sa radionica koje je poslala.
   Ispod galerije piše da su objavljene uz saglasnost roditelja — neka potvrdi da to
   stvarno stoji za svaku fotografiju.

## Napomene za hosting

- Server mora da servira `.webp` kao `image/webp` (Python `http.server` to ne radi,
  pa u lokalnom pregledu ide `application/octet-stream` — brauzeri to i dalje prikažu).
  Netlify/Vercel/nginx to rade sami.
- Sve slike imaju `srcset` (pola i puna veličina) i `loading="lazy"` osim hero slike.
- `sitemap.xml` i `robots.txt` se generišu pri svakom buildu.

**DOMINA plakat:** `Domina.JPG` (koren projekta, 499×860, story 9:16) → `assets/img/domina-plakat.webp`.
Prikazuje se **cela, bez sečenja** (`.frame--poster`, max 400px) na naslovnoj u bannerskoj
sekciji „Trenutno aktuelno" i u DOMINA bloku na strani Grupni programi; alt tekst prepričava
sadržaj plakata jer je tekst u samoj slici. Slika je niske rezolucije — za oštriji prikaz
treba original iz Canve/Instagrama. Hero na `domina.html` i dalje koristi fotografiju dece.

**Zaglavlje stranice (`.page-head` — O meni, DOMINA):** raspored levo tekst / desno fotografija u luku
(`.hero__grid`, `.hero__media`, `.hero__blob`, `.hero__photo`, `.badge`) je ograđen na `.page-head`.
Ranije je klasa `.hero__photo` bila i pozadinska fotografija naslovne, pa se slika razlivala preko
teksta na O meni — pozadina naslovne je zato preimenovana u `.hero__bgphoto`. Pravilo: klase naslovne
(`.hero__*`) ne smeju da se dele sa zaglavljem drugih strana.

**Pozadinski oblici (svi ekrani, 20.09.):** svaka `.section` i `.page-head` ima dva diskretna
nepravilna zaobljena oblika (`::before` / `::after`, `border-radius` sa dva skupa procenata).
Raspored i oblik se smenjuju po redosledu sekcije (`main > section:nth-of-type(2n / 3n)`), pa
nikad nisu na istom mestu dva puta zaredom. Boja je promenljiva `--shape` / `--shape-2`
(topla oker ~27%, na žutim podlogama bela, na tamnim ~7% oker), oblici leže iznad boje sekcije a
ispod sadržaja (`isolation:isolate` + `z-index:-1`) i ne prelaze ivice (`overflow:clip`).
Najgori kontrast prigušenog teksta preko oblika je 4.85:1. Ne važi za `.hero`, `.photo-hero`
(imaju svoju pozadinu), podnožje i ticker. Za jače/slabije oblike menjati samo alfa u `--shape`.

**Crvena na naslovnoj:** terakota `--accent-ink` (`#8A4233`, ista kao „Najvažniji putevi ponekad ne vode
dalje. Nego dublje.“) je na drugom delu naslova („ali ne znaš odakle da počneš.“, `.hero__red`) i na
nadnaslovu „Dobrodošli u Put oko sebe“. Kontrast na krem podlozi ~6:1.

**Fotografije dece i saglasnost roditelja (20.09.):** Mina nema saglasnost roditelja za objavu fotografija
dece, pa se fotografije na kojima su deca postepeno menjaju. Prva zamena: na strani Grupni programi levi
kadar (`radionica-4`, učionica sa decom) je zamenjen fotografijom same Mine (`grupni-mina.webp`, 3:2, kadar iz
`mina-lila.webp`). Dok ne stigne saglasnost ili zamene, fotografije sa decom su i dalje na sajtu — spisak po stranama
je u odgovoru uz ovu izmenu; pre objave sajta ih treba pregledati (vidi i „Pre objave“).

**Novi naslov i boja srca (20.09., po Mininoj poruci):** naslov je sada „Prostor za decu i tinejdžere da
*upoznaju sebe,*“ (velika slova, drugi deo u terakoti `--accent-ink`), a ispod manjim slovima nastavak
„razumeju svoje emocije, grade zdrave odnose i sigurnije prolaze kroz odrastanje.“ (`.hero__lead`,
piše se malim početnim slovom jer nastavlja rečenicu). Srce iza Mine više nije žuto nego **prigušena
glina/breskva** (gradijent `#EDB8A0 → #E2A28B → #D99880`, u SVG-u `#heartGrad`) — jer je sve belo, a Mina je u
belom. Prava terakota `#C87258` je odbačena: braon rukopis na njoj ima samo 3.1:1, a glina >4.5:1. Ako želi
drugu boju, menjaju se samo tri `stop-color` u `_build/pages_home.py` (i senka `.hero__heartbg` u CSS-u).
Pazi: rukopisna poruka mora ostati čitljiva (tamna slova traže pozadinu svetlju od ~`#DC9880`).

**Leptirići u sekciji „Kako mogu da vam pomognem?“ (20.09., druga verzija):** `assets/js/leptiri.js` + `.fly`/`.bf`
u CSS-u. Sekcija sa atributom `data-butterflies` dobija 6–12 pastelnih leptirića (46–82px) koji **slobodno lete
nasumičnom putanjom** (ne padaju): glatko skreću, ubrzavaju i usporavaju, okrenuti su glavom u smeru leta i blago
poskakuju; pred ivicom sekcije skrenu nazad ka sredini; kad im se priđe mišem (na 150px) uplaše se i odlete na drugu
stranu (na dodir samo lete). Crtež je SVG generisan u JS-u — krila sa radijalnim prelivom (svetla sredina → boja),
žilice, „oči" i tačkice po ivici, telo sa ticalima; šest pastelnih trojki boja (roze, breskva, lavanda, nana, puter
žuta, nebo) u `PALETTE`. Krila trepere CSS-om (`bf-flap`, brzina i faza po leptiru preko `--flap`/`--flap-delay`).
Rade samo dok je sekcija na ekranu (IntersectionObserver), ne hvataju klikove, uz „smanji animacije" stoje mirno.
Da ih ima i u drugoj sekciji: dodati `data-butterflies` (script uzima prvu). Pozadina sekcije je ostala ista.

**O meni — uklonjena sekcija „Jedna stvar koju deca kod mene neće čuti“ („Zato što ja tako kažem.“, 20.09.):**
Mina je tražila da se izbaci jer je ista poruka već u manifestu iznad („Ne želim savršeno dete“). Markup je
bio u `_build/pages_about.py` (komentar `Neće čuti`). Oblici u pozadini sekcija su usput pomereni da stoje
**celi unutar sekcije po visini** (`top/bottom` u procentima ≥ 0) — negativne vrednosti su ih seckale ravnom
linijom na granici dve sekcije iste boje.

**„Moja ideja odrastanja“ (20.09., po Mininom tekstu):** rečenice „Ne želim savršeno dete…“ i „Mnogo više me zanima
dete koje sme da bude svoje.“ zamenjene su malim nadnaslovom **MOJA IDEJA ODRASTANJA** i velikom rečenicom
**„Da odrasta uz druge, a ne odustaje od sebe.“** — na dva mesta gde su stajale: na naslovnoj (žuta sekcija, kružić
oko „sebe.“) i u manifestu na O meni (nadnaslov je zamenio „Manifest“, „ne odustaje od sebe.“ je istaknuto žutom, a
podnaslov „Mnogo više me zanima…“ je uklonjen). Ostatak teksta (lista i „Ne radim sa decom da bi postala
poslušnija…“) je ostao.

**O meni — manifest bez naslova (20.09.):** Mina je rekla da su „Ne želim savršeno dete“ i „Mnogo više me zanima…“
u manifestu isti tekst kao na naslovnoj, pa je ceo naslovni deo manifesta (nadnaslov + naslov + podnaslov) uklonjen,
uključujući i „Moja ideja odrastanja / Da odrasta uz druge…“ koje sam tu prvo stavila (to ostaje samo na naslovnoj).
Sekcija (`#manifest`) počinje tekstom „Ne radim sa decom da bi postala poslušnija…“ i listom; sidro je ostalo, pa
dugme „Pročitaj ceo manifest“ sa naslovne i dalje radi.

**O meni — „A ko je Mina van seanse?“ nove fotografije (20.09.):** stare četiri (`mina-privatno` sa karticama,
`mina-selfie` sa decom, `mina-klupa`, `mina-lila`) zamenjene su fotografijama iz foldera `Put oko sebe/Novo 20.09`
**bez kartica**: `mina-sneg` (4.jpeg), `mina-zalazak` (3.jpeg, kadar 3:4) i `mina-tv` (2.jpeg, kadar 3:2 —
fotografija TV emisije). Raspored `.photo-trio`: dve uspravne (desna spuštena) i široka ispod. Preostale fotografije iz
tog foldera nisu korišćene: 1, 7 i 8 imaju kartice/decu, a dve tamne slike su varijante loga (krug sa leptirom,
„Porodični savetnik · Mina Stanić“) — sačekati odluku šta s njima. Stare slike su još u `assets/img/`, ali ih više nijedna
strana ne koristi (`mina-selfie` i `mina-privatno` su sada slobodne za brisanje).

**Kartice — „Veliki i Mali razgovori“ (20.09.):** proizvod se sada svuda zove **Veliki i Mali razgovori** (nav, podnožje,
naslovna, kviz, kontakt forma, meta); adresa strane je ostala `veliki-mali-razgovori.html`. Dve verzije: **Mali razgovori
(4–9 godina)** — dete izvlači pitanje, po želji izazov (nacrta, odglumi, pokaže), 50 pitanja + 20 izazova; **Veliki
razgovori (tinejdžeri i stariji)** — odnosi, granice, osećanja, odluke, 50 pitanja + 16 izazova + 4 džokera. Naslov strane:
„Nekad je dovoljno jedno pravo pitanje da dete kaže mnogo više nego što smo očekivali.“, na dnu verzija:
„Bliskost se ne gradi jednim velikim razgovorom. Gradi se kroz mnogo malih, svakodnevnih.“ Ranija granica „do 10
godina“ zamenjena je sa 4–9 (kviz takođe). Sekcija „Primeri sa kartica“ i dalje ima primer-pitanja koja treba zameniti
stvarnim.

**Utisci roditelja (domina.html, pre cene):** šest citata iz Mininih snimaka ekrana poruka (`.quotes` / `.quote`, kolone,
potpis „Roditelj polaznika“). Prepisani su, uz sitne ispravke pravopisa (sviđa, objašnjavate, s njima, najlepše…).
Izostavljeno ili prilagođeno: ime deteta („Dunja je kroz program postala…“ → „Kroz program je postala…“), jedna poruka
čiji je početak zaklonjen srcem i nije čitljiv, a jedna je skraćena na početku („…oduševljen, prepun utisaka…“).

**Utisci o karticama (veliki-mali-razgovori.html, pre „Poručivanja“):** pet citata iz Minine prepiske sa roditeljima (isti
`.quotes`/`.quote` stil kao na DOMINI), potpis „Roditelj“. Prepisano uz ispravke pravopisa (konačno, duže, sinoć…) i uz
izostavljene pozdrave. Poruka o sinu i starijoj ćerki je skraćena i izostavljena je jedna reč koju je u snimku prekrilo srce;
u poslednjem citatu je početak nečitak (zato „…“). Proveriti pristanak roditelja pre objave.

**„Odrastanje ne dolazi sa uputstvom. Ali ne mora ni bez putokaza.“ (20.09.):** Mina je htela da ova rečenica stoji negde na početku
ili kraju gde se uklapa. Postavljena je na vrh tamne sekcije upitnika „Putokaz“ na naslovnoj (`.quiz__line`, „putokaza.“
istaknuto žutom), iznad naslova „Niste sigurni odakle da počnete?“, jer se tu igra rečju putokaz.

**Kartice — nove fotografije (20.09.):** iz `Novo 20.09` dodate su tri fotografije u galeriju na vrhu strane kartica
(drugi red, 3:4): `kartice-stand` (Mina na štandu sa karticama), `kartice-devojcice` (dve devojčice sa karticama),
`kartice-decak` (dečak sa karticom). Na dve su lica dece — Mina nema saglasnost roditelja za dečje fotografije
(vidi gore), pa potvrditi pre objave.

**Leptirići — treća verzija (20.09.):** manji (24–42px; ranije 34–60, prvo 46–82) i nežnije, pastelnije boje (`PALETTE` u `leptiri.js`:
roze `#F6CAD6`, breskva `#F9D9C1`, lavanda `#DCD0F3`, nana `#CAE8D8`, puter `#F8E9B4`, nebo `#CADFF0`), lakša senka i ivica.

**O meni — „Mina van seanse“, još dve fotografije (20.09.):** dodate `mina-pas` (Mina sa psom) i `mina-konj` (u štali) iz
`Novo 20.09`; raspored je sada dve kolone po dve uspravne (`.photo-duo`) + široka TV slika ispod (`.photo-tv`, 66%).
Nije korišćena livada/kočije (`9.54.10 PM (2).jpeg`) niti dve dečje fotografije Mine (`9.58.21`, `9.58.22`) — čekaju odluku.

**O meni — Mina kao mala (20.09.):** dve dečje fotografije (`mina-mala-1` sa lutkom, `mina-mala-2` u narodnoj nošnji, obe 4:5, iz
`Novo 20.09`) su u sekciji „Kako je nastao Put oko sebe?“, u desnoj koloni ispod rečenice „Jer dete koje poznaje sebe…“
(`.photo-small`, max 360px, blago nagnute), sa natpisom „ono dete o kome pišem — ja kao mala“. Izvor je niske rezolucije
(1080×1350 iz prepiske), zato su prikazane male; za veće treba skeniran original.

**Logo u zaglavlju (20.09.):** umesto natpisa „PUT OKO SEBE“ u zaglavlju je pravi logo (krug sa leptirima i natpisom „Put oko sebe · Porodični
savetnik · Mina Stanić“) — `assets/img/logo-tamno.webp` (tamno braon `#443B34`, providna pozadina), napravljen iz `WhatsApp Image … 9.44.46 PM (1).jpeg`
(bela linija na crnom → alfa kanal; linije su blago zgusnute da se ne izgube na 66px). Podnožje je zadržalo tekstualni natpis. `logo-svetlo.webp`
(krem verzija za tamnu podlogu) je spremna ako logo treba i u podnožju. Druga slika u folderu (`9.44.46 PM.jpeg`, siva, bez „Put oko sebe“ u sredini)
je varijanta za vodeni žig i nije korišćena.

**Pozadina naslovne — lica dece zaklonjena (20.09.):** nema saglasnosti roditelja, pa je `hero-pozadina.webp` **zamućena u samom fajlu**
(Gaussian 26px — lica se ne mogu povratiti ni preko alata pregledača) i preko nje je gradijent boje podloge (`.hero__bgphoto::after`, sleva
92% → zdesna 35%). Ostaju samo meke tople mrlje boja. Originalna slika je sačuvana u `_build/arhiva/hero-pozadina-original.webp`
(ne objavljivati). Ostale fotografije sa decom su i dalje na sajtu — vidi spisak iznad.

**Pozadina naslovne — verzija 2 (20.09.):** njeno lice se vidi više, a deca su samo nazirana. `hero-pozadina.webp` je ponovo generisana iz
originala (`_build/arhiva/hero-pozadina-original.webp`, ne objavljivati): **njeno lice oštro** (elipsa oko glave), učionica kao blago zamućen kontekst
(Gaussian 7px — prozor, baloni, crvene majice), a sve ispod njene brade i sva dečja lica jako zamućena (42px) — ostaju samo obrisi i boje.
Zamućenje je u samom fajlu, ne u CSS-u. Vidljivost fotografije je `--hero-photo-op:.15` (prvo .7, pa .5, .3, .2); gradijent sleva (desktop) je 93% → 12%, a ispod 1000px ide
odozgo nadole (94% → 35%), pa tekst i dugmad ostaju čitljivi, a lice se na telefonu jedva nazire iza dugmadi.

**Pozadina naslovne — pomerena ispod srca + keš (20.09.):** slika se od 1000px pomera udesno i nadole (`translateX(15%)`, `object-position:50% 18%`, leva ivica
ublažena maskom), tako da lice iz pozadine pada iza srca i portreta i nigde se ne vidi. **Fajl je preimenovan u `hero-pozadina-2.webp`** — pregledači su
keširali staru (oštriju) sliku pod imenom `hero-pozadina.webp`, jer se slike (za razliku od CSS/JS) ne osvežavaju hash-om. **Pravilo: kad se slika koja treba
da se zameni sa pregledača promeni, promeni joj se i ime.**

**Pozadina naslovne — pomeranje ispod srca VRAĆENO (20.09.):** Mina je zatražila da se vrati, pa je fotografija opet na prethodnom položaju (lice iza teksta, `object-position:50% 40%`, bez pomeranja i maske). Ime fajla `hero-pozadina-2.webp` je ostalo zbog keša.

**Dopune po Mininoj poruci (20.09.):** (1) na strani Individualni rad, u zaglavlju: „Radim sa uzrastom od 3 do 25 godina.“ (podebljano ispod uvodnog pasusa);
(2) u polju za ostavljanje mejla (naslovna i blog): „Često pravim jednodnevne radionice. Ako želite da budete informisani o aktuelnim datumima i temama,
ostavite svoj mejl. Povremeno šaljem i informacije o grupnim programima…“; (3) u sekciji „Jednodnevne radionice“ (Grupni programi) isti smisao:
„Često organizujem…“ i „…budete informisani o aktuelnim datumima i temama…“. Nova stavka nije dodata u upitnik/kontakt formu, gde uzrast već piše 4–9, do 10, 11–18 i do 25.

**Putokaz koji se njiše (20.09.):** iznad naslova „Niste sigurni odakle da počnete?“ u sekciji upitnika je SVG putokaz (`.signpost`): drveni stub sa tri table-strelice
(žuta udesno, roze ulevo, zelena udesno). Svaka tabla se njiše ±6° oko stuba svojim ritmom (3.1 / 3.9 / 3.5 s, `sp-swing`), a ceo stub blago klati ±1.6° (`sp-sway`).
Uz „smanji animacije“ stoji mirno. Crtež je inline SVG u `_build/pages_home.py`, bez slike.

**Meta opis kartica (20.09.):** „Dve verzije: za decu do 10 godina i za tinejdžere.“ zamenjeno sa „Mali razgovori (4–9 godina) i Veliki razgovori (tinejdžeri i stariji).“ Upitnik i kontakt forma i dalje biraju grupu po uzrastu (do 10 / 11–18 / do 25), što je namerno.

**Pozadina naslovne — fotografija dece sa sertifikatima (21.09.):** Mina je poslala novu pozadinu (`grupa-2.webp`, Mina i šestoro dece sa sertifikatima u lokalu),
kao `assets/img/hero-pozadina-3.webp`, **neizmenjena** — Mina je potvrdila da ima saglasnost roditelja za ovu decu. Prvo sam je zamutila u fajlu, pa
vratila original posle njene poruke. Prikaz: vidljivost 30% (`--hero-photo-op`), gradijent sleva kao ranije, `object-position:50% 58%` (grupa je iznad dugmadi).
Saglasnost se odnosi samo na ovu fotografiju; ostale fotografije dece i dalje čekaju potvrdu. Stare varijante (`hero-pozadina-2.webp` zamućena, original
`hero-pozadina-original.webp` u `_build/arhiva`) više se ne koriste.

**Pozadina naslovne — Mina se vidi cela, 30% (21.09.):** gradijent preko fotografije je uklonjen, pa se cela slika (Mina levo + deca) vidi ravnomerno na
`--hero-photo-op:.3`. Mina je u kadru sa glavom iznad teksta (`object-position:50% 75%`; 50% 86% između 1000–1279px; 50% 58% od 1700px; na telefonu
12% 50%, da ostane leva strana sa Minom). Pošto je tekst sada preko fotografije: mek svetli oreol (`text-shadow` boje podloge) na naslovu, podnaslovu,
nadnaslovu i vrednostima, drugo dugme ima poluprovidnu podlogu, a `--h-body`/`--h-muted` su tamniji (`#4A3F38`). Ako se slika menja, proveriti čitljivost.

**Domine u pozadini (21.09.):** svuda gde se pominje DOMINA lebde različite domine — `assets/js/domine.js` + `.doms`/`.dom` u CSS-u. Atribut `data-dominoes` je na:
(1) žutom DOMINA banneru na naslovnoj (`.cta`), (2) tamnoj DOMINA sekciji na Grupnim programima, (3) **svim** sekcijama strane `domina.html`. Svaka domina ima
nasumičan broj tačkica (0–6 na svakoj polovini, dakle različite kombinacije) i jednu od šest pastelnih boja, veličine 24–38px; polako plutaju (±14 px/s) i
okreću se, izađu na jednu ivicu i vrate se sa suprotne. Sloj je iza sadržaja (`z-index:-1`), bez klikova, providnost .6 (svetle sekcije) / .26 (tamne).
Rade samo dok je element na ekranu; uz „smanji animacije“ stoje mirno. Napomena za testiranje: u skrivenom iframe-u pregledač ne pušta animacije, pa se kretanje
proverava na stvarnoj strani.

**Upitnik u pozadini (domina.html, 21.09.):** u tamnoj sekciji „Kako da znaš da je ovo baš za tvoje dete?“ visi veliki upitnik (`.qmark`, inline SVG, do 340px,
boja `--warm` na 12% vidljivosti) sa gornje ivice, desno, i njiše se ±7° levo-desno (7 s, `qmark-sway`, osa okretanja iznad ivice). Iza teksta je (`z-index:-1`),
uz „smanji animacije“ stoji mirno.

**Domine u sekciji sa upitnikom isključene (21.09.):** u sekciji „Kako da znaš da je ovo baš za tvoje dete?“ (domina.html) ostaje samo upitnik — sa nje je skinut atribut `data-dominoes`. Ostalih 11 sekcija te strane i dalje ima domine.

**Dete koje raste i pridružuje se grupi (naslovna, 21.09.):** ispod dve kolone sekcije „Moja ideja odrastanja“ je traka (`[data-grow]`, max 720px) sa crtanim
čovečuljcima (čika-Gliša) — `assets/js/cicaglisa.js`. Dete u **terakoti** (`#C87258`) krene malo (skala .38), ide ka grupi od četiri smeđe figure i u tri skoka
raste (.55 → .78 → 1; dok raste podigne ruke i „protegne se“), a na kraju im se pridruži: svi se drže za ruke, prvi i poslednji mašu, iskoče tri srca, a dete
**ostaje u svojoj boji** („da odrasta uz druge, a ne odustaje od sebe“). Zatim izbledi i krug (19 s) kreće iznova. Sve je jedan SVG koji JS iscrtava i vodi
vremenskom linijom iz sata (`frame(t)`); radi samo dok je traka na ekranu (IntersectionObserver), a uz „smanji animacije“ prikazuje krajnji kadar (dete u grupi).
Razmak figura (46) je tačno dvostruka dužina ruke (23), pa se dlanovi dodiruju. Za testiranje kretanja: stranica mora biti dovršila intro (skrol je do tada zaključan).

**Put u pozadini + domine skinute sa dela strane DOMINA (21.09.):** u sekciji „Nastala je kao put.“ (`domina.html`, atribut `data-path`) je umesto domina animiran
**put** — `assets/js/put.js`: vijugava „staza“ (topla žuta sa belim crticama) se iscrta iza sadržaja, po njoj ide terakota tačka, a na stazi su **četiri stanice
(četiri modula, brojevi 1–4)** koje se redom upale kad ih tačka prođe; posle pauze sve izbledi i krug (15 s) kreće iznova. Staza ide kroz slobodne delove
(ispod teksta, kroz razmak između teksta i fotografije, gore), providna je (.42), iza sadržaja (`z-index:-1`); uz „smanji animacije“ je gotova, bez kretanja.
Iscrtava se iznova kad se promeni veličina sekcije (ResizeObserver — slika se učitava naknadno).
Domine su na `domina.html` **uklonjene** iz sekcija: „Kako da znaš da je ovo baš za tvoje dete?“ (tu je upitnik), „Nastala je kao put.“ (tu je put),
„Male grupe, velika razlika“, „Tri meseca, uz bezbedno i stručno vođstvo“ i „Sve što treba da znate pre prijave“. Ostale sekcije te strane (zaglavlje, „Da za samo tri meseca…“,
moduli, iskustva roditelja, česta pitanja, „Mina.“ i završna) i dalje imaju domine, kao i baner na naslovnoj i tamna DOMINA sekcija na Grupnim programima.

**Velika domina i upitnik na domina.html (21.09.):** (1) u sekciji „Cena i tehničke informacije“ (`#cena`) je **jedna velika domina koja miruje** (`.bigdom`, inline SVG, 110–172px,
položena i blago nakrivljena, gore desno, providnost .55, tačkice 3 | 5) — bez ikakvog kretanja; (2) u sekciji „Najčešća pitanja roditelja sa prethodnih grupa“ su domine
skinute i stavljen je **veliki upitnik** (`.qmark.qmark--light`, isti kao onaj iz sekcije „Kako da znaš da je ovo baš za tvoje dete?“, ali u `--warm-deep` boji jer se
`--warm` ne vidi na krem podlozi) — visi odozgo desno i **blago se njiše levo-desno**; ako treba da miruje, dodati `animation:none` na `.qmark--light`.

**Zamena fotografije sa crvenim majicama (21.09.):** `radionica-3` (Mina i deca u zagrljaju, crvene majice) zamenjena je novim `radionica-ruke.webp` (+`@sm`) — deca sa podignutim
rukama, kvadratni kadar iz originala `9.31.20 PM (1).jpeg`, kao i `grupa-1`/`hero-deca` iz iste serije. Zamenjeno na naslovnoj (O meni sekcija; natpis „sa radionice u školi“ →
„sa radionice“, jer je fotografija u lokalu, ne u školi) i na strani DOMINA („Male grupe, velika razlika“). Novo ime fajla zbog keša. `radionica-3.webp` se više nigde ne koristi.
Prikazana deca su ista kao u zaglavlju Grupnih programa — proveriti saglasnost.

**Obrisana fotografija sa crvenim majicama (21.09.):** `assets/img/radionica-3.webp` i `radionica-3@sm.webp` (Mina i deca u zagrljaju) su obrisani iz projekta na Minin zahtev; nijedna strana ih nije koristila
(zamenjeni su `radionica-ruke.webp`). Ista fotografija je još u `_build/arhiva/hero-pozadina-original.webp` i (zamućena) u `assets/img/hero-pozadina-2.webp` — oba se ne koriste; pre objave obrisati
ili ne postavljati `_build/arhiva`.

**Pozadina naslovne — 20% (21.09.):** vidljivost fotografije spuštena sa 30% na `--hero-photo-op:.2` po Mininom zahtevu; tekst i dalje ima svetli oreol, koji sada može biti blaži ako zatreba.

**Leptirići na strani O meni (21.09.):** sekcija „Kako izgleda rad sa mnom?“ (`o-meni.html`) ima `data-butterflies`, pa isti leptirići kao na naslovnoj (`leptiri.js`, 24–42px, pastelni,
lete nasumično i beže od miša) lete i tu. Skripta uzima samo prvu sekciju sa atributom na strani, pa na svakoj strani može biti jedna sekcija sa leptirima.

**O meni — „Mina van seanse“, fotografije u dva reda (21.09.):** umesto rasporeda 2×2 + široka ispod (tri reda), pet fotografija je u mreži od tri kolone (`.photo-mosaic`): gore tri uspravne
(zimska šetnja, zalazak, pas), dole uspravna (konj) + široka TV slika preko dve kolone. Razmak je mali (.5–.8rem), bez naginjanja, ugao `--r-md`. Isto na telefonu (500px). Klase `.photo-tv` i `.photo-trio` više se ne koriste u markupu.

**Velika domina u sekciji „Ko stoji iza programa — Mina.“ (domina.html, 21.09.):** male pokretne domine su skinute (sa te sekcije je uklonjen `data-dominoes`), a umesto njih je **jedna velika domina koja miruje**
(`.bigdom.bigdom--mina`, 150–230px, providnost .34 na tamnoj podlozi, nakrivljena 28°, gore desno, delom iza fotografije). Na telefonu je pomerena u gornji desni ugao i providnija. Domine su i dalje u
5 drugih sekcija te strane; velika nepomična domina je i u „Cena i tehničke informacije“.

**Pozadina naslovne — 15% (21.09.):** vidljivost fotografije spuštena na `--hero-photo-op:.15` po Mininom zahtevu (bilo .2).

**Leptiri u podnožju (21.09.):** u pozadini podnožja na svim stranama je **pet većih, mirnih leptira** (78–132px, `.footer__bf`, isti crtež kao `leptiri.js` sa otvorenim krilima i pastelnim bojama, providnost .32) — bez ikakvog kretanja.
Generišu se u `_build/build.py` (`_FOOTER_BF`, unutar `footer()`), pa su isti na svih 12 strana; iza su sadržaja (`z-index:-1`). Raspoređeni su da ne dodiruju tekst; na telefonu su samo dva, u praznom desnom delu.

**Leptirići na Individualnom radu (21.09.):** sekcija „Prvo gradimo odnos i sigurnost. Onda radimo na promeni.“ (`individualni-rad.html`, „Kako izgleda rad“) ima `data-butterflies`, pa isti leptirići koji lete
kao na naslovnoj i O meni lete i tu (`leptiri.js` je uključen na toj strani). Jedna sekcija sa leptirima po strani.

**Nova Minina fotografija na naslovnoj (23.09.):** `hero-mina-cut.webp` je zamenjen sa `hero-mina-cut2.webp` (+`@sm`) — izvor je `Put oko sebe/novo 5.png`
(izrez bez pozadine, bela jakna, ruke prekrštene, malo okrenuta). Isečeno tesno po alfa-kanalu (+8px razmak), skalirano na visinu 1500px (širina 735, uže od
starog isečka koji je bio 971 širok). Lice je izmereno na **~57% širine** nove slike (staro je bilo ~66%), pa je `.hero__cut{ translate:-57% 0 }` promenjeno
na oba mesta (osnovno pravilo i pravilo za scenu ≥1000px) da lice ostane centrirano u useku srca na svakoj širini ekrana. Stari fajl `hero-mina-cut.webp`
više se ne koristi ni na jednoj strani.

**Poravnata slika na tabletu (23.09.):** na širinama 561–999px (između mobilne kolone i „scene") njena kosa/rame je dodirivalo belešku „Sva deca zaslužuju da se čuju." — dodato je
`@media (min-width:561px) and (max-width:999px){ .hero__cut{ left:40%; } }` (bilo `left:52%` iz osnovnog pravila), pomera je ulevo bez diranja beleške. Provereno na 561–999px: razmak
je pozitivan svuda osim tačno na granici 561px (−1px, zanemarljivo); ≤560px i ≥1000px ostaju nepromenjeni.

**Prilagođavanje za telefon / tablet / računar (25.09.):** prošlo se kroz svih 11 strana na 360–1920px (automatska provera: horizontalni skrol, elementi van ekrana, odsečen tekst, sitne mete za prst,
kontrast 1764 tekstualnih elemenata — sve čisto) plus vizuelni pregled na 768px (sve strane) i 500px (naslovna, O meni, DOMINA). Ispravljeno:
- **Hero na 360px:** dugmad su imala `white-space:nowrap` i širila su se preko ekrana — sada se prelamaju (`.btn-p{white-space:normal}` ≤560px).
- **Blog:** „Još tekstova“ ispod članka je imao inline 2 kolone i na telefonu (oznaka izlazila iz kartice) — sada `.posts--2` koja ide u 1 kolonu ≤620px.
- **Dodir:** stavke menija, dugme „Pošalji upit“ i filteri na blogu imaju mete ≥40px (≤1100px).
- **Tablet (≤900px):** uspravne/kvadratne fotografije koje se slože u jednu kolonu ograničene na 440px (ranije cela širina, ~940px visine); galerije od tri fotografije (kartice) ostaju u 3 kolone (nije ostajala jedna slika sama u redu).
- **Podnožje na tabletu (701–1100px):** leptiri su prelazili preko teksta — sada su u praznom desnom delu.
Alat za ponavljanje provere: funkcija `__audit(strana, širina)` je bila privremena u konzoli (nije u projektu); headless Chrome ne ide ispod 500px, pa se 360–430px proverava merenjem u iframe-u.

**Forme šalju direktno preko Netlify Forms (25.09.):** umesto `mailto:` (otvarao posetiocu mejl program), sve četiri forme se šalju u pozadini i posetilac ostaje na strani i vidi potvrdu
(„Hvala, poruka je poslata…“; kod greške poruka sa mejlom `putokosebeprijava@gmail.com` kao rezerva). Forme: `kontakt`, `novosti-naslovna`, `novosti-blog`, `obavestenje-radionice`.
Svaka ima `data-netlify="true"`, skriveno polje `form-name`, skriveno `subject` (naslov mejla) i **honeypot** `bot-field` protiv spama (Netlify ga sam filtrira). JS je u `assets/js/main.js`
(`form[data-ajax]` → `fetch('/', POST, urlencoded)`); tekst potvrde se menja atributom `data-success`.

**Šta Mina mora da uradi u Netlify panelu (ne može se podesiti u kodu):**
1. Posle prve objave: *Site configuration → Forms* — proveriti da je „Form detection“ uključen i da se vide 4 forme.
2. *Forms → Form notifications → Add notification → Email notification* → primalac **`putokosebeprijava@gmail.com`** (za sve forme, ili za svaku posebno).
   Bez ovog koraka prijave se čuvaju samo u Netlify panelu (Forms → Submissions) i **ne stižu na mejl**.
3. Isprobati: poslati jednu probnu poruku sa objavljenog sajta pa proveriti mejl (i spam folder).
Ograničenja: besplatni plan ima 100 slanja mesečno; lokalno (`localhost`, python server) slanje ne radi jer nema Netlify-a — pokazuje poruku o grešci. Javni kontakt u podnožju je i dalje `putokosebe@gmail.com`.

**Napredni SEO (25.09.)** — sve je u `_build/seo.py` + `head()`/`build()` u `build.py`, pa se menja na jednom mestu:
- **Naslovi i opisi** (ručno pisani, `META` u `seo.py`): naslov do ~60 znakova, opis 110–160, reči koje roditelji kucaju („online savetovanje za decu i tinejdžere“, „stidljivo dete“, „anksioznost kod dece“…). Build ispiše proveru dužina.
- **Čiste adrese**: kanonske, `og:url`, sitemap i unutrašnji linkovi u `dist/` su bez `.html` (`/o-meni`, `/blog/stidljivo-dete`, početna je `/`); `_redirects` preusmerava stare `.html` adrese (301). Lokalno (`py -m http.server`) i dalje radi sa `.html`.
- **Head**: `robots` sa `max-image-preview:large`, `hreflang sr` + `x-default`, kompletan Open Graph (`og:image` 1200×630 + alt, `article:*` za tekstove), Twitter kartice, `apple-touch-icon`, `favicon.ico`, `site.webmanifest` (ikonice se prave iz loga pri svakom build-u), preload slike naslovne (LCP).
- **Strukturirani podaci (JSON-LD, `@graph`)** na svakoj strani: `ProfessionalService` (Put oko sebe), `Person` (Mina, sa obrazovanjem sa strane „O meni“), `WebSite`, tip strane (`AboutPage`/`ContactPage`/`CollectionPage`/`WebPage`), `BreadcrumbList` (isti putevi kao vidljive mrvice). Dodatno: `Service` (Individualni rad 50 €, SOS 20 €, Grupni programi), **`Course` + `CourseInstance` za DOMINU** (od 26.9.2026, 510 € ukupno, online), **`FAQPage`** (pitanja se čitaju iz vidljivog HTML-a pa uvek odgovaraju), `BlogPosting` za tekstove. Nema `Review` markup-a (samoocenjivanje roditeljskih poruka krši pravila Google-a).
- **Redosled naslova** ispravljen (nije bilo skokova h2→h4 ni h1→h3); izgled je isti (klase `.h3`/`.h4`).
- **Sitemap** sa `lastmod` koji se menja samo kad se sadržaj strane stvarno promeni (`_build/.lastmod.json`), `robots.txt`, `404.html` (noindex).
- **`dist/` = ono što se objavljuje na Netlify.** Build ga pravi: samo HTML, korišćene slike/CSS/JS i konfiguracija — **bez `_build`, `README.md`, `Domina.JPG`, `vizual/`, `_build/arhiva` (originali dečjih fotografija) i 21 neiskorišćene slike**. Netlify: *Add new site → Deploy manually* pa prevući folder **`dist`** (ili povezati git; `netlify.toml` već ima `publish = "dist"`). `_headers`: keširanje (CSS/JS 1 godina — imaju otisak u adresi, slike 30 dana) i bezbednosna zaglavlja.
- **Pre objave obavezno:** (1) domena je **`https://putokosebe.com`** (već upisana u `SITE["url"]` u `build.py`; ili `SITE_URL=https://... py build.py`) — ako se promeni, kanonske adrese, sitemap i JSON-LD se ponovo izgrade; (2) zameniti `POST_DATES` u `seo.py` pravim datumima objave tekstova; (3) proveriti podatke u `Course` (početak 26.9.2026, cena) — ako se program menja, menja se u `seo.py`.
- **Posle objave:** dodati sajt u **Google Search Console** i **Bing Webmaster Tools** (verifikacija preko DNS-a ili meta tagom), poslati `sitemap.xml`; napraviti **Google Business Profile** (online usluga, oblast Srbija) i povezati Instagram; proveriti markup na `search.google.com/test/rich-results`; Core Web Vitals na PageSpeed Insights. Za lokalni SEO (Vršac/Novi Sad…) treba stvarna adresa ili oblast delovanja — sada je samo „Srbija i region“.

**Kontakt forma — greška pri slanju na živom sajtu (26.09.):** živa strana `putokosebe.com/kontakt` ima ispravan markup (proverena GET-om: `data-netlify`, `form-name`, honeypot), dakle problem je
u odgovoru Netlify-a na POST, ne u samom kodu forme. Nema env promenljivih ni serverskih funkcija; forma šalje `application/x-www-form-urlencoded` na Netlify Forms (`fetch` POST na `/`). Nema serverske
validacije osim HTML `required`. Izmene u `assets/js/main.js`: (1) **dijagnostika** — svaki neuspeh ispisuje u konzolu `console.error('[forma "kontakt"] slanje nije uspelo', {url, status, statusText, body, hint})`;
(2) drugi pokušaj na adresu same strane ako `/` ne uspe; (3) ako ništa ne uspe, poruka nudi link „otvori mejl sa već popunjenom porukom“ (mailto, klik je izbor posetioca), pa se tekst ne gubi.
**Najverovatniji uzrok je 404 = Netlify ne prepoznaje formu** (*Site configuration → Forms* mora imati uključen „Form detection“, i ponovo se objavljuje `dist` POSLE uključivanja; posle toga tab *Forms* mora da prikaže
4 forme). Drugi uzroci: greška na Netlify strani (5xx), ili blokada (ad-blocker/mreža) — konzola pokazuje koji je.

**Kontakt forma — uzrok pronađen (26.09.):** živi sajt na sve četiri forme odgovara **404** kada se šalje `POST /` sa `form-name=kontakt|novosti-naslovna|novosti-blog|obavestenje-radionice`
(dijagnostički POST sa popunjenim honeypot poljem, bez prijave/mejla) — dakle **Netlify uopšte nema registrovane forme za ovaj sajt**. Kod je ispravan: `fetch('/', POST, application/x-www-form-urlencoded)`,
telo sadrži `form-name`, a `<form name="kontakt" data-netlify="true">` i skriveno `form-name` polje su u živom HTML-u. Endpoint je klasičan Netlify Forms (nema funkcija ni env promenljivih).
Popravka je u Netlify panelu: *Site configuration → Forms → Enable form detection*, pa **ponovo objaviti `dist`** (detekcija radi samo pri objavi); tab *Forms* mora da pokaže 4 forme.
**Rezerva koja ne zavisi od Netlify-a:** u `assets/js/main.js` je `WEB3FORMS_KEY = ''`. Ključ se besplatno dobija na web3forms.com unosom `putokosebeprijava@gmail.com` (stiže mejlom; javan je po dizajnu).
Kad se upiše, forma prvo šalje na Web3Forms (JSON, polja pod svojim nazivima, „Email“ = reply-to), pa tek onda na Netlify. Napomena o privatnosti: tada tekst upita prolazi kroz servis treće strane
(Web3Forms) — uskladiti sa rečenicom ispod forme („ne prosleđujem ih trećim licima“) i sa politikom privatnosti.

**Nove strane „Masterclass“ (`masterclass.html`) i „Dostupni resursi“ (`dostupni-resursi.html`), 02.12. — NIJE objavljeno:** obe iz `_build/pages_resursi.py` (lista `PAGES` ima dve strane; prvo su bile jedna zajednička strana `masterclass-i-resursi.html`, koja nikad nije objavljena), sadržaj preuzet iz Mininog PDF-a u folderu `02.12`
(slike `assets/img/mc-kuhinja.webp` i `mc-mina.webp`). Obe su u meniju „Načini rada“ i u podnožju; masterclass je u SEO (`CRUMBS` + JSON-LD `Course` sa cenom 49 € i `FAQPage`) i kontakt formi
(opcija „Masterclass za roditelje“, prečica `kontakt.html?usluga=masterclass`). Sekcije: zaglavlje; **Masterclass** „Šta kada se desi svađa u kući?“ (snimljeni Zoom, oko 60 min):
„Zvuči poznato?“, citati, šest tema (`TEME`), četiri koraka (`KORACI`, klasa `.mc-steps`), za koga je (`ZA_KOGA`), poruke (`PORUKE`), Mina, cena 49 € i **prijava preko forme `prijava-masterclass`** (Netlify forma; pre toga poručivanje porukom na
Instagramu, sada uklonjeno), česta pitanja (`FAQ`) i napomena; Strana **Dostupni resursi** (prvo se zvala „Besplatni resursi“) ima dve e-knjige (sekcija `#resursi`, klase `.ebook*`, korice su za sada nacrtane u CSS-u): **Stidljivost** (besplatna; ceo Minin tekst iz poruke 02.12. doslovno, liste `ST_SITUACIJE` i `ST_SADRZAJ`, sekcije `#stidljivost` … `#st-prijava`; forma `ebook-stidljivost`: ime, email; Mina šalje vodič mejlom; strana se obraća sa „ti“ kao njen tekst) i **Učenje kroz igru** (2.000 RSD; ceo Minin tekst iz poruke 02.12., liste `UI_AKO`, `UI_SADRZAJ`, `UI_LISTOVI`; forma `porudzbina-ebook-ucenje-kroz-igru`: ime i prezime, email, telefon; Mina šalje podatke za uplatu). Obe forme Netlify prepoznaje tek pri objavi. Kod obe e-knjige opis (`#st-detalji`, `#ui-detalji`) i forma (`#st-prijava`, `#ui-prijava`) su klasa `.ebook-panel` i otvaraju se tek na klik (dugmad `data-more` / `data-req`, skripta na dnu strane; bez JS-a sve je vidljivo). Duge crte iz njenog teksta zamenjene zarezom/dvotačkom. Čeka se od Mine: prave korice, eventualno PDF za direktno preuzimanje besplatne. Leptirići lete u sekciji Masterclass.
Promotivna cena 29 € iz PDF-a je istekla 30.11.2026; od 02.12. cena je 49 €.
Usput ispravljeno: prečica `kontakt.html?usluga=...` sada menja i skriveno polje `subject` (naslov mejla), a ne samo atribut koji se posle prelaska na Netlify Forms više nije koristio.

**Pop-up za masterclass (02.12. — NIJE objavljeno):** `assets/js/promo.js` (uključen na svim stranama iz `footer()` u `build.py`, atribut `data-root` za putanje sa bloga), stil na kraju `style.css` (`.promo*`).
Naslovna: posle ~7 s (čeka da se završi uvodna animacija). Ostale strane: ako posetilac nije počeo od naslovne — od 2. strane u poseti; drugi prikaz najranije 4 strane kasnije;
okida se na pola strane ili posle 15 s. Najviše 2 puta po poseti (`sessionStorage`), nikad na Masterclass / Kontakt / 404, ne prekida meni, uvod ni kucanje u formi.
Klik na „Saznaj više“ → mir 30 dana; drugo zatvaranje → mir 2 dana (`localStorage` `pos_promo_until`). Tekst i slika: kicker, naslov i rečenica iz Mininog PDF-a, `mc-kuhinja@sm.webp`; bez cene.
Za proveru u pregledaču: u konzoli `sessionStorage.clear(); localStorage.removeItem('pos_promo_until')` pa osveži naslovnu.

**Praznični ukrasi na naslovnoj (25.12. — NIJE objavljeno):** Deda Mraz u sankama sa irvasima i velika jelka, SVG u `_build/praznici.py`, stil na kraju `style.css` (`.praznik*`). Posle praznika: `UKLJUCENO = False` u tom fajlu, pa `py _build/build.py`.
