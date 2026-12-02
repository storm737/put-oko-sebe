# -*- coding: utf-8 -*-
"""
SEO sloj: naslovi i opisi, kanonske adrese, strukturirani podaci (JSON-LD), sitemap.
Sve što je vezano za pretraživače je ovde, da se ne rasipa po stranama.
"""
import json, re, html as _html

# ------------------------------------------------------------------ adrese ---
def page_url(base, file):
    """Čiste adrese bez .html (Netlify ih servira sam): index -> /, x.html -> /x, blog/y.html -> /blog/y"""
    if file == "index.html":
        return base + "/"
    return base + "/" + re.sub(r"\.html$", "", file)


# -------------------------------------------------- naslovi i opisi (ručno) ---
# Naslov do ~60 znakova, opis 110–160. Reči koje ljudi zaista kucaju, bez nabijanja.
META = {
    "index.html": (
        "Online savetovanje za decu i tinejdžere | Put oko sebe",
        "Individualni i grupni online rad sa decom, tinejdžerima i mladima do 25 godina: emocije, stidljivost, granice i odnosi. Porodični savetnik Mina Stanić."),
    "individualni-rad.html": (
        "Individualni rad sa decom i mladima online | Put oko sebe",
        "Online individualni rad sa decom, tinejdžerima i mladima od 3 do 25 godina: stidljivost, strahovi, samopouzdanje, granice. Susret 45 minuta, 50 €."),
    "grupni-programi.html": (
        "Grupni programi za decu i tinejdžere online | Put oko sebe",
        "Male online grupe vršnjaka u kojima deca uče emocionalnu pismenost, komunikaciju, granice i kritičko mišljenje. Aktuelni program: DOMINA, 8–14 godina."),
    "sos-za-roditelje.html": (
        "SOS za roditelje: glasovni odgovor do 15 min | Put oko sebe",
        "Jedno konkretno pitanje o detetu, jedan konkretan odgovor: glasovna poruka porodičnog savetnika do 15 minuta, bez ulaska u duži proces. Cena 20 €."),
    "veliki-mali-razgovori.html": (
        "Veliki i Mali razgovori — kartice za porodicu | Put oko sebe",
        "Kartice sa pitanjima i izazovima koje otvaraju razgovore o emocijama i odnosima: Mali razgovori (4–9 godina) i Veliki razgovori (tinejdžeri i stariji)."),
    "domina.html": (
        "DOMINA — online program za decu 8–14 godina | Put oko sebe",
        "DOMINA je tromesečni online grupni program za decu 8–14 godina: emocionalna pismenost, zdravi odnosi, komunikacija i kritičko mišljenje. Grupe do 8 dece."),
    "o-meni.html": (
        "Mina Stanić, porodični savetnik i komunikolog | Put oko sebe",
        "Komunikolog i porodični savetnik Mina Stanić: kako je nastao Put oko sebe, kako izgleda rad sa decom i mladima i koje edukacije stoje iza njega."),
    "kontakt.html": (
        "Kontakt i upit | Put oko sebe",
        "Pošaljite upit za individualni rad, grupne programe, DOMINU, SOS za roditelje ili kartice. Odgovaram u roku od nekoliko dana. Online rad, Srbija i region."),
    "blog/stidljivo-dete.html": (
        "Stidljivo dete nije problem koji treba rešiti | Put oko sebe",
        "Šta se krije iza povlačenja stidljivog deteta, zašto „proći će ga“ nije plan i kako roditelj može da pomogne — bez guranja i bez etiketa."),
    "blog/anksioznost-kod-dece.html": (
        "Anksioznost kod dece: kada je briga prevelika | Put oko sebe",
        "Anksioznost kod dece: kako je prepoznati, po čemu se razlikuje od uobičajenog straha i šta roditelj može da uradi — bez umirivanja koje pogoršava stvar."),
    "blog.html": (
        "Blog za roditelje o odrastanju dece | Put oko sebe",
        "Tekstovi o stidljivosti, anksioznosti, emocijama, samopouzdanju, vršnjačkim odnosima i roditeljstvu — iz prakse porodičnog savetnika Mine Stanić."),
}

# Datumi objave tekstova. VAŽNO: privremeno = datum izrade sajta; pri objavi zameniti pravim datumom.
POST_DATES = {
    "stidljivo-dete": "2026-09-19",
    "kako-dete-uci-da-kaze-ne": "2026-09-19",
    "anksioznost-kod-dece": "2026-09-19",
}

# ------------------------------------------------------------- putne mrvice ---
CRUMBS = {
    "index.html": [],
    "individualni-rad.html": [("Individualni rad", "individualni-rad.html")],
    "grupni-programi.html": [("Grupni programi", "grupni-programi.html")],
    "domina.html": [("Grupni programi", "grupni-programi.html"), ("DOMINA", "domina.html")],
    "sos-za-roditelje.html": [("SOS za roditelje", "sos-za-roditelje.html")],
    "veliki-mali-razgovori.html": [("Veliki i Mali razgovori", "veliki-mali-razgovori.html")],
    "masterclass.html": [("Masterclass", "masterclass.html")],
    "dostupni-resursi.html": [("Dostupni resursi", "dostupni-resursi.html")],
    "o-meni.html": [("O meni", "o-meni.html")],
    "kontakt.html": [("Kontakt", "kontakt.html")],
    "blog.html": [("Blog", "blog.html")],
}


def _clean(text):
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", _html.unescape(text)).strip()


def faq_from_html(body):
    """Pitanja i odgovori se čitaju iz vidljivog HTML-a, pa markup uvek odgovara stranici."""
    out = []
    for m in re.finditer(r"<details><summary>(.*?)</summary><div>(.*?)</div></details>", body, re.S):
        q, a = _clean(m.group(1)), _clean(m.group(2))
        if q and a:
            out.append({"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}})
    return out


# ----------------------------------------------------------- strukturirani ---
def graph(page, base, site, lastmod, all_pages):
    file = page["file"]
    url = page_url(base, file)
    ORG, PERSON, SITE_ID = base + "/#org", base + "/#mina", base + "/#website"
    og_img = base + "/" + page.get("og", "assets/img/og.jpg")

    org = {
        "@type": "ProfessionalService", "@id": ORG,
        "name": "Put oko sebe", "url": base + "/",
        "description": "Individualni i grupni online rad sa decom, tinejdžerima i mladima (3–25 godina) na emocijama, "
                       "samopouzdanju, stidljivosti, strahovima, granicama i odnosima sa vršnjacima.",
        "logo": {"@type": "ImageObject", "url": base + "/assets/img/logo-tamno.webp", "width": 240, "height": 240},
        "image": base + "/assets/img/og.jpg",
        "email": site["mail"], "telephone": "+381604779700",
        "sameAs": [site["ig_url"]],
        "areaServed": {"@type": "Country", "name": "Srbija"},
        "availableLanguage": "sr", "serviceType": "Online savetovanje i grupni programi za decu, tinejdžere i mlade",
        "founder": {"@id": PERSON},
        "knowsAbout": ["emocionalna pismenost", "stidljivost kod dece", "anksioznost kod dece", "vršnjački odnosi",
                       "roditeljstvo", "kritičko mišljenje", "postavljanje granica"],
    }
    person = {
        "@type": "Person", "@id": PERSON, "name": "Mina Stanić", "jobTitle": "Porodični savetnik, diplomirani komunikolog",
        "url": page_url(base, "o-meni.html"), "worksFor": {"@id": ORG}, "sameAs": [site["ig_url"]],
        "image": base + "/assets/img/mina-o-meni.webp",
        "alumniOf": [{"@type": "EducationalOrganization", "name": "Fakultet za medije i komunikacije"},
                     {"@type": "EducationalOrganization", "name": "Akademija za humani razvoj"}],
        "knowsAbout": ["porodično savetovanje", "komunikologija", "terapija igrom", "transakciona analiza",
                       "emocionalna pismenost", "psihosomatika"],
    }
    website = {"@type": "WebSite", "@id": SITE_ID, "url": base + "/", "name": "Put oko sebe",
               "inLanguage": "sr", "publisher": {"@id": ORG}}

    # ---- putne mrvice
    crumbs = [("Početna", "index.html")]
    if file.startswith("blog/"):
        crumbs += [("Blog", "blog.html"), (page["_h1"], file)]
    else:
        crumbs += CRUMBS.get(file, [])
    breadcrumb = {"@type": "BreadcrumbList", "@id": url + "#breadcrumb",
                  "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": page_url(base, f)}
                                      for i, (n, f) in enumerate(crumbs)]}

    # ---- sama strana
    ptype = {"o-meni.html": "AboutPage", "kontakt.html": "ContactPage", "blog.html": "CollectionPage"}.get(file, "WebPage")
    web = {"@type": ptype, "@id": url + "#webpage", "url": url, "name": page["title"], "description": page["desc"],
           "inLanguage": "sr", "isPartOf": {"@id": SITE_ID}, "about": {"@id": ORG},
           "primaryImageOfPage": {"@type": "ImageObject", "url": og_img, "width": 1200, "height": 630},
           "dateModified": lastmod}
    if len(crumbs) > 1:
        web["breadcrumb"] = {"@id": url + "#breadcrumb"}
    if file == "o-meni.html":
        web["mainEntity"] = {"@id": PERSON}
    if file == "index.html":
        web["description"] = page["desc"]

    nodes = [org, person, website, web]
    if len(crumbs) > 1:
        nodes.append(breadcrumb)

    def service(name, desc, price=None, age=(3, 25)):
        s = {"@type": "Service", "@id": url + "#service", "name": name, "description": desc,
             "provider": {"@id": ORG}, "areaServed": {"@type": "Country", "name": "Srbija"},
             "serviceType": name, "url": url, "inLanguage": "sr",
             "audience": {"@type": "PeopleAudience", "suggestedMinAge": age[0], "suggestedMaxAge": age[1]},
             "availableChannel": {"@type": "ServiceChannel", "serviceUrl": url,
                                  "availableLanguage": "sr", "name": "Online (Zoom)"}}
        if price:
            s["offers"] = {"@type": "Offer", "price": price, "priceCurrency": "EUR", "url": url}
        return s

    if file == "individualni-rad.html":
        nodes.append(service("Individualni online rad sa decom, tinejdžerima i mladima",
                             "Individualni online susreti od 45 minuta prilagođeni uzrastu, temperamentu i potrebama deteta.", "50", (3, 25)))
    elif file == "sos-za-roditelje.html":
        nodes.append(service("SOS za roditelje",
                             "Jedno konkretno pitanje o detetu i glasovni odgovor porodičnog savetnika do 15 minuta.", "20", (0, 25)))
    elif file == "grupni-programi.html":
        nodes.append(service("Grupni programi za decu i tinejdžere",
                             "Male online grupe vršnjaka za razvoj emocionalne pismenosti, komunikacije, granica i kritičkog mišljenja.", None, (8, 14)))
    elif file == "domina.html":
        nodes.append({
            "@type": "Course", "@id": url + "#course", "name": "DOMINA",
            "description": "Tromesečni online grupni program za decu od 8 do 14 godina u četiri modula: emocionalna pismenost, "
                           "zdravi odnosi, veštine komunikacije i kritičko mišljenje. Grupe do 8 dece, 14 online susreta.",
            "provider": {"@id": ORG}, "instructor": {"@id": PERSON}, "inLanguage": "sr", "url": url,
            "audience": {"@type": "PeopleAudience", "suggestedMinAge": 8, "suggestedMaxAge": 14},
            "educationalLevel": "2–8. razred osnovne škole", "courseMode": "online",
            "offers": {"@type": "Offer", "price": "510", "priceCurrency": "EUR", "url": url,
                       "description": "170 € mesečno, ukupno 510 € za tri meseca; rezervaciona uplata 100 € ulazi u cenu."},
            "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online", "startDate": "2026-09-26",
                                  "courseWorkload": "P3M", "instructor": {"@id": PERSON},
                                  "location": {"@type": "VirtualLocation", "url": url}},
        })
        faq = faq_from_html(page["body"])
        if faq:
            nodes.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": faq, "inLanguage": "sr"})
    elif file == "masterclass.html":
        nodes.append({
            "@type": "Course", "@id": url + "#course", "name": "Šta kada se desi svađa u kući?",
            "description": "Snimljeni Zoom masterclass za roditelje (oko 60 minuta) o porodičnim svađama, granicama i "
                           "popravljanju odnosa posle konflikta. Trajan pristup snimku.",
            "provider": {"@id": ORG}, "instructor": {"@id": PERSON}, "inLanguage": "sr", "url": url,
            "audience": {"@type": "PeopleAudience", "audienceType": "Roditelji"},
            "offers": {"@type": "Offer", "price": "49", "priceCurrency": "EUR", "url": url,
                       "availability": "https://schema.org/InStock"},
            "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online", "courseWorkload": "PT1H",
                                  "instructor": {"@id": PERSON}},
        })
        faq = faq_from_html(page["body"])
        if faq:
            nodes.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": faq, "inLanguage": "sr"})
    elif file == "blog.html":
        posts = [p for p in all_pages if p["file"].startswith("blog/")]
        web["hasPart"] = [{"@type": "BlogPosting", "headline": p["_h1"], "url": page_url(base, p["file"])} for p in posts]
    elif file.startswith("blog/"):
        slug = file[len("blog/"):-len(".html")]
        d = POST_DATES.get(slug, lastmod)
        words = len(_clean(page["body"]).split())
        nodes.append({
            "@type": "BlogPosting", "@id": url + "#article", "headline": page["_h1"], "description": page["desc"],
            "image": og_img, "author": {"@id": PERSON}, "publisher": {"@id": ORG},
            "mainEntityOfPage": {"@id": url + "#webpage"}, "inLanguage": "sr",
            "datePublished": d, "dateModified": max(d, lastmod), "wordCount": words,
            "timeRequired": "PT%sM" % (page.get("_read") or "6"),
            "articleSection": page.get("_cat", "Roditeljstvo"),
            "isPartOf": {"@id": url + "#webpage"},
        })
    return json.dumps({"@context": "https://schema.org", "@graph": nodes}, ensure_ascii=False, separators=(",", ":"))


# -------------------------------------------------------------- provera ------
def report(pages):
    print("  SEO provera (naslov do 62, opis 110-160):")
    bad = 0
    for p in pages:
        t, d = len(p["title"]), len(p["desc"])
        flag = ""
        if t > 62 or t < 20: flag += " NASLOV"
        if d > 160 or d < 100: flag += " OPIS"
        if flag: bad += 1
        print("   %-38s t=%2d d=%3d%s" % (p["file"], t, d, flag))
    return bad
