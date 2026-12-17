#!/usr/bin/env python3
"""Génère toutes les pages du site Atelier Garnier Rénovation (démonstration).

Usage : python3 outils/build.py   (depuis n'importe quel dossier)

Moteur site-artisan (Plomberie Duval) adapté à la maquette Claude Design du 14/12/2026 :
la partie technique est gardée (SITE dans site.js, contenu.py, en-tête HTML, CSP, contrôles, sitemap),
les gabarits de page suivent la maquette. Les fichiers HTML sont écrits à la racine et conservés dans git.
"""
import datetime
import html
import json
import pathlib
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "outils"))
import contenu as C  # noqa: E402
import illustrations as I  # noqa: E402


# ---------- Lecture de SITE dans site.js ----------
def lire_site():
    js = (RACINE / "site.js").read_text(encoding="utf-8")
    bloc = re.search(r"/\*SITE-DEBUT\*/(.*?)/\*SITE-FIN\*/", js, re.S).group(1)
    sans_commentaires = "\n".join(l for l in bloc.splitlines() if not l.strip().startswith("//"))
    return json.loads(sans_commentaires)


SITE = lire_site()
TEL = SITE["telephone"]
TEL_LIEN = "tel:" + SITE["telephoneLien"]
FICTIF = " (fictif)" if SITE["demo"] else ""
ADRESSE_EXEMPLE = "https://atelier-garnier.example"   # utilisée tant que SITE.siteWeb est vide
BASE = SITE["siteWeb"].rstrip("/") or ADRESSE_EXEMPLE
E = lambda s: html.escape(str(s), quote=True)          # échappement HTML
PAGES = {}                                             # fichier -> {title, description}
SORTIES = {}                                           # fichier -> HTML, écrit à la fin
CONF = SITE["confiance"]


def remplir_jetons():
    """Remplace dans les textes de contenu.py les valeurs reprises de SITE ({tel}, {decennale}…)."""
    jetons = {"annees": CONF["annees"], "chantiers": CONF["chantiers"], "note": CONF["note"], "avis": CONF["nombreAvis"],
              "rayon": SITE["geo"]["rayonKm"], "tel": TEL, "email": SITE["email"], "siret": SITE["siret"], "decennale": SITE["decennale"]}
    def r(v):
        if isinstance(v, str):
            for k, x in jetons.items():
                v = v.replace("{" + k + "}", str(x))
            if re.search(r"\{[a-z_]+\}", v):
                raise SystemExit("Jeton inconnu dans contenu.py : " + re.search(r"\{[a-z_]+\}", v).group(0))
            return v
        if isinstance(v, list): return [r(x) for x in v]
        if isinstance(v, tuple): return tuple(r(x) for x in v)
        if isinstance(v, dict): return {k: r(x) for k, x in v.items()}
        return v
    for nom in [n for n in vars(C) if n.isupper()]:
        setattr(C, nom, r(getattr(C, nom)))


def service(id_):
    return next(s for s in SITE["services"] if s["id"] == id_)


# Couleurs hors CSS par nature : theme-color et icône d'onglet (même palette que :root de style.css).
COULEUR_MARQUE, COULEUR_CUIVRE, COULEUR_ENTETE = "#2F5F86", "#ECB27E", "#F9F6F1"

# ---------- Petits titres au-dessus des titres de section (signature commune aux sites d'Abdel Ben) ----------
SURTITRES = {'Ce que nous rénovons': 'Services', 'Une salle de bains de 1994': 'Avant, après', 'Comment se passe votre chantier': 'Méthode', 'Chantiers récents': 'Réalisations', "Ce qu'en disent nos clients": 'Avis clients', 'Lyon et 25 km autour': 'Zones', 'Professionnels et syndics': 'Professionnels', 'Votre devis en 3 étapes': 'Devis gratuit', 'Vos questions': 'Questions', 'Ce que comprend le chantier': 'Le chantier', 'Chantier type': 'Exemple', 'Parlez-nous de': 'Devis gratuit', 'Nous joindre': 'Contact', 'Un logement à remettre en état': 'Contact'}


def ajouter_surtitres(doc):
    debut, fin = doc.find("<main"), doc.find("</main>")
    if debut < 0 or fin < 0:
        return doc

    def remplacer(m):
        texte = html.unescape(re.sub(r"<[^>]+>", "", m.group(2))).strip()
        for cle, petit in SURTITRES.items():
            if texte.startswith(cle):
                return f'<div class="titre-bloc"><p class="surtitre" aria-hidden="true">{E(petit)}</p>{m.group(0)}</div>'
        return m.group(0)
    milieu = re.sub(r"<h2([^>]*)>(.*?)</h2>", remplacer, doc[debut:fin], flags=re.S)
    return doc[:debut] + milieu + doc[fin:]


# ---------- Icônes (maquette) ----------
def icone(trace, classe="icone"):
    return (f'<svg class="{classe}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{trace}</svg>')

TEL_SVG = icone('<path d="M5 4h3l2 5-2.5 1.5a11 11 0 0 0 6 6L15 14l5 2v3a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>')
COCHE_SVG = icone('<path d="M4 12.5l5 5L20 6.5"/>', "icone coche")
MENU_SVG = icone('<path d="M4 7h16M4 12h16M4 17h16"/>')
CHEVRON_SVG = icone('<path d="M6 9l6 6 6-6"/>', "icone chevron")
PHOTO_SVG = icone('<path d="M4 8h3l2-2.5h6L17 8h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>')
ETOILE = '<path d="M8 0l2.4 5 5.4.6-4 3.7 1.1 5.3L8 12l-4.9 2.6 1.1-5.3-4-3.7 5.4-.6z"/>'
ETOILES_SVG = ('<svg class="etoiles" viewBox="0 0 92 16" role="img" aria-label="5 sur 5"><g>'
               + "".join(f'<g transform="translate({19 * i} 0)">{ETOILE}</g>' for i in range(5)) + "</g></svg>")


def bouton_appel(texte=None, classe=""):
    t = texte if texte is not None else f"Appeler le {TEL}"
    return f'<a class="bouton bouton-appel appel{" " + classe if classe else ""}" href="{TEL_LIEN}">{TEL_SVG}{E(t)}</a>'


PHOTOS = set()                                         # (identifiant Unsplash, largeur) utilisés par les pages


def unsplash(pid, w):
    """Photo Unsplash servie par le site lui-même (images/) : l'adresse IP des visiteurs n'est envoyée à aucun tiers.
    Les fichiers manquants sont téléchargés une fois par telecharger_photos()."""
    PHOTOS.add((pid, w))
    return f"images/{pid}-{w}.webp"


def telecharger_photos():
    import urllib.request
    dossier = RACINE / "images"
    dossier.mkdir(exist_ok=True)
    for pid, w in sorted(PHOTOS):
        f = dossier / f"{pid}-{w}.webp"
        if f.exists():
            continue
        url = f"https://images.unsplash.com/{pid}?fm=webp&fit=crop&q=70&w={w}"
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "build-renovation"}), timeout=30) as r:
            f.write_bytes(r.read())
        print("photo téléchargée :", f.name)


def photo(texte, classe="", sizes="(min-width: 64rem) 560px, 100vw", prioritaire=False):
    """Case photo de la maquette. Si contenu.PHOTOS donne une photo pour ce texte : image responsive servie par le site
    (dimensions réservées par la case, chargement différé sauf en haut de page). Sinon : la case grise « Photo : … »."""
    c = "photo" + (" " + classe if classe else "")
    if texte not in C.PHOTOS:
        return f'<div class="{c}">{E(texte)}</div>'
    pid, alt = C.PHOTOS[texte]
    mobile = ", ".join(f"{unsplash(pid, w)} {w}w" for w in (480, 800))
    grand = ", ".join(f"{unsplash(pid, w)} {w}w" for w in (480, 800, 1200))
    attrs = ' fetchpriority="high"' if prioritaire else ' loading="lazy"'
    return (f'<div class="{c} photo-img"><picture><source media="(max-width: 47.99rem)" srcset="{mobile}" sizes="{sizes}">'
            f'<img src="{unsplash(pid, 800)}" srcset="{grand}" sizes="{sizes}" alt="{E(alt)}" width="1200" height="800" decoding="async"{attrs}></picture></div>')


# ---------- En-tête, pied de page, barre d'appel ----------
NAV = [("Services", "services.html"), ("Réalisations", "realisations.html"), ("Zones", "zones.html"),
       ("Tarifs", "tarifs.html"), ("Avis", "avis.html"), ("Contact", "contact.html")]


def entete(courant):
    actuel = ' aria-current="page"'
    liens = "".join(f'<a href="{h}"{actuel if courant == h else ""}>{t}</a>' for t, h in NAV)
    return f"""<div class="barre-utile"><div class="conteneur">
  <span>Lyon et {SITE["geo"]["rayonKm"]} km autour · {E(SITE["horairesCourt"])}</span>
  <a href="professionnels.html">Professionnels et syndics</a>
</div></div>
<header class="entete"><div class="conteneur">
  <a class="logo" href="index.html"><span class="logo-nom">{E(SITE["nomCourt"])}</span><span class="logo-metier">{E(SITE["metier"])}<span class="logo-ville"> · Lyon</span></span></a>
  <nav class="nav" aria-label="Menu principal">{liens}</nav>
  <div class="entete-actions">
    <a class="bouton bouton-contour" href="devis.html">Devis gratuit</a>
    <a class="bouton bouton-appel appel" href="{TEL_LIEN}">{TEL_SVG}{TEL}</a>
  </div>
  <button class="bouton-menu" type="button" aria-expanded="false" aria-controls="panneau" aria-label="Ouvrir le menu">{MENU_SVG}</button>
</div></header>
<div class="panneau" id="panneau" role="dialog" aria-modal="true" aria-label="Menu" hidden>
  <div class="panneau-haut"><span class="logo-nom">{E(SITE["nomCourt"])}</span><button class="bouton-fermer" type="button">Fermer</button></div>
  <nav aria-label="Menu du téléphone"><a href="index.html">Accueil</a>{liens}<a href="professionnels.html">Professionnels et syndics</a></nav>
  <div class="panneau-actions">{bouton_appel()}<a class="bouton bouton-devis" href="devis.html">Demander un devis gratuit</a></div>
</div>"""


def pied(autres=None):
    a = SITE["adresse"]
    services = "".join(f'<a href="{s["page"]}">{E(s["nom"])}</a>' for s in SITE["services"])
    pages = "".join(f'<a href="{h}">{t}</a>' for t, h in [("Réalisations", "realisations.html"), ("Zones d'intervention", "zones.html"),
                                                          ("Tarifs", "tarifs.html"), ("Avis", "avis.html"), ("Contact", "contact.html")])
    autres_html = ""
    if autres:
        autres_html = '<nav class="pied-autres" aria-label="Autres services">' + "".join(
            f'<a href="{s["page"]}">{E(s["nom"])}</a>' for s in SITE["services"] if s["id"] != autres) + "</nav>"
    demo = '<span class="pied-demo">Site de démonstration : entreprise, chiffres et avis fictifs.</span>' if SITE["demo"] else ""
    return f"""<footer class="pied"><div class="conteneur">
  {autres_html}
  <div class="pied-colonnes">
    <div class="pied-entreprise">
      <span class="pied-nom">{E(SITE["nom"])}</span>
      <span>{E(a["rue"])}, {a["cp"]} {E(a["ville"])}{" (adresse fictive)" if SITE["demo"] else ""}</span>
      <a class="pied-tel" href="{TEL_LIEN}">{TEL}{" (numéro fictif)" if SITE["demo"] else ""}</a>
      <span>{E(SITE["horaires"][0]["libelle"])}, 8 h à 18 h</span>
    </div>
    <nav class="pied-services" aria-label="Services"><strong>Services</strong>{services}</nav>
    <nav class="pied-pages" aria-label="Pages"><strong>L'atelier</strong>{pages}</nav>
    <nav class="pied-infos" aria-label="Informations légales"><strong>Informations</strong><a href="mentions-legales.html">Mentions légales</a><a href="confidentialite.html">Politique de confidentialité</a><a href="cookies.html">Gestion des cookies</a><a href="cgv.html">Conditions générales</a></nav>
  </div>
  <div class="pied-bas"><span>SIRET {E(SITE["siret"])} · Assurance décennale : {E(SITE["decennale"])}</span>{demo}<a href="https://abdelben.fr/">Site réalisé par Abdel Ben</a></div>
</div></footer>
<div class="barre-appel">{bouton_appel(TEL)}<a class="bouton bouton-devis" href="devis.html">Devis</a></div>"""


def fil_ariane(fil):
    morceaux = []
    for i, (nom, href) in enumerate(fil):
        if i:
            morceaux.append('<span aria-hidden="true">/</span>')
        morceaux.append(f'<a href="{href}">{E(nom)}</a>' if href else f'<span aria-current="page">{E(nom)}</span>')
    return f'<nav class="fil" aria-label="Fil d\'Ariane">{"".join(morceaux)}</nav>'


# ---------- Données structurées ----------
def jsonld_entreprise():
    a = SITE["adresse"]
    jours = {1: "Monday", 2: "Tuesday", 3: "Wednesday", 4: "Thursday", 5: "Friday", 6: "Saturday", 0: "Sunday"}
    d = {
        "@context": "https://schema.org", "@type": "GeneralContractor", "@id": BASE + "/#entreprise",
        "name": SITE["nom"], "description": f"Rénovation intérieure à Lyon et {SITE['geo']['rayonKm']} km autour : salle de bains, cuisine, peinture, sols, électricité, cloisons. Site de démonstration.",
        "telephone": SITE["telephoneLien"], "email": SITE["email"], "foundingDate": str(SITE["creation"]),
        "url": BASE + "/", "image": BASE + "/images/partage.png", "priceRange": "€€€",
        "address": {"@type": "PostalAddress", "streetAddress": a["rue"], "postalCode": a["cp"], "addressLocality": a["ville"], "addressRegion": a["region"], "addressCountry": "FR"},
        "geo": {"@type": "GeoCoordinates", "latitude": SITE["geo"]["lat"], "longitude": SITE["geo"]["lng"]},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": [jours[j] for j in h["jours"]], "opens": h["ouverture"], "closes": h["fermeture"]} for h in SITE["horaires"]],
        "areaServed": {"@type": "GeoCircle", "geoMidpoint": {"@type": "GeoCoordinates", "latitude": SITE["geo"]["lat"], "longitude": SITE["geo"]["lng"]}, "geoRadius": SITE["geo"]["rayonKm"] * 1000},
    }
    if CONF.get("noteDansSchema"):
        d["aggregateRating"] = {"@type": "AggregateRating", "ratingValue": CONF["note"].replace(",", "."), "bestRating": "5", "reviewCount": CONF["nombreAvis"]}
    return d


def jsonld_fil(fil, fichier):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": nom, "item": BASE + "/" + (href if href else fichier)} for i, (nom, href) in enumerate(fil)]}


def jsonld_faq(questions):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in questions]}


# ---------- Gabarit de page ----------
def page(fichier, title, description, corps, courant="", fil=None, jsonld=(), autres=None):
    assert len(title) <= 60, f"title trop long ({len(title)}) : {title}"
    assert len(description) <= 155, f"description trop longue ({len(description)}) : {fichier}"
    url = BASE + "/" + ("" if fichier == "index.html" else fichier)
    canon = f'<link rel="canonical" href="{url}">'
    if not SITE["siteWeb"]:
        canon = f"<!-- Canonical à activer quand SITE.siteWeb sera renseigné : {canon} -->"
    blocs = [jsonld_entreprise()] + list(jsonld)
    if fil:
        blocs.append(jsonld_fil(fil, fichier))
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(b, ensure_ascii=False)}</script>' for b in blocs)
    PAGES[fichier] = {"title": title, "description": description}
    partage = BASE + "/images/partage.png"
    doc = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(description)}">
{canon}
<meta name="theme-color" content="{COULEUR_ENTETE}">
<meta name="format-detection" content="telephone=no">
{'<meta name="robots" content="noindex">' if fichier == "404.html" else ""}
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="{E(SITE["nom"])}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{partage}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(description)}">
<meta name="twitter:image" content="{partage}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23{COULEUR_MARQUE[1:]}'/%3E%3Crect x='16' y='16' width='9' height='9' fill='%23{COULEUR_CUIVRE[1:]}'/%3E%3Cpath d='M7 25V9h14' fill='none' stroke='%23F5F5F2' stroke-width='3'/%3E%3C/svg%3E">
<link rel="preload" href="polices/public-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="polices/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
<script>/* Animations seulement si le visiteur ne demande pas moins de mouvement. Sans JavaScript, tout reste visible. */
if (!matchMedia("(prefers-reduced-motion: reduce)").matches) document.documentElement.classList.add("js-anime");</script>
<script src="site.js" defer></script>
{ld}
</head>
<body>
<a class="evitement" href="#contenu">Aller au contenu</a>
{entete(courant)}
<main id="contenu" tabindex="-1">
{corps}
</main>
{pied(autres)}
</body>
</html>
"""
    doc = doc.replace('href="index.html"', 'href="./"').replace(BASE + "/index.html", BASE + "/")
    doc = re.sub(r"\n\n+", "\n", doc)
    SORTIES[fichier] = ajouter_surtitres(doc)


# ---------- Blocs réutilisés ----------
def tete_section(titre, lien=None, compte=None, niveau="h2"):
    l = f'<a class="lien-fort" href="{lien[1]}">{E(lien[0])}</a>' if lien else ""
    c = f'<span class="compte-rail" data-compte="{compte[0]}" aria-hidden="true">1 / {compte[1]}</span>' if compte else ""
    return f'<div class="tete-section"><{niveau}>{E(titre)}</{niveau}>{c}{l}</div>'


def cartes_services(niveau="h3"):
    cartes = []
    for s in SITE["services"]:
        nom = s.get("nomLong", s["nom"])
        texte = f'<{niveau}>{E(nom)}</{niveau}><p>{E(s["court"])}</p><p class="carte-prix">{E(s["prix"])}</p>'
        st = s["carte"]
        if st == "photo":
            inner = photo(s["photo"], "carte-photo") + f'<div class="carte-texte">{texte}</div>'
        elif st == "blanche":
            inner = f'<div class="carte-texte">{texte}</div>' + photo(s["photo"], "carte-vignette", sizes="(min-width: 48rem) 132px, 272px")
        elif st == "large":
            inner = photo(s["photo"], "carte-photo") + f'<div class="carte-texte">{texte}</div>'
        else:
            inner = f'<div class="carte-texte">{texte}</div>'
        cartes.append(f'<li><a class="carte carte-{st} leve" href="{s["page"]}">{inner}</a></li>')
    return f'<ul class="cartes-services rail" data-rail="services">{"".join(cartes)}</ul>'


def avant_apres(legende=True, id_="aa-1"):
    aa = C.AVANT_APRES
    apres = I.APRES.replace("<svg ", '<svg class="aa-img" ', 1)
    avant = I.AVANT.replace("<svg ", '<svg class="aa-img" ', 1)
    cap = (f'<figcaption><span class="aa-titre">{E(aa["legende"])}</span><span class="aa-note">{E(aa["note"])}</span></figcaption>'
           if legende else "")
    return f"""<figure class="aa">
  <div class="aa-cadre">
    {apres}
    <div class="aa-avant">{avant}</div>
    <div class="aa-trait" aria-hidden="true"></div>
    <div class="aa-poignee" aria-hidden="true"><span></span><span></span></div>
    <span class="aa-etiquette aa-etiquette-avant" aria-hidden="true">Avant</span>
    <span class="aa-etiquette aa-etiquette-apres" aria-hidden="true">Après</span>
    <label class="visuellement-cache" for="{id_}">Comparer la salle de bains avant et après travaux</label>
    <input id="{id_}" class="aa-curseur" type="range" min="0" max="100" step="0.1" value="50">
  </div>
  {cap}
</figure>"""


def etapes_chantier():
    lis = "".join(f'<li><span class="etape-numero">{i + 1:02d}</span><div><strong>{E(t)}</strong><span>{E(d)}</span></div></li>'
                  for i, (t, d) in enumerate(C.ETAPES))
    return f"""<section class="section fond-marque"><div class="conteneur">
  <h2>Comment se passe votre chantier</h2>
  <ol class="deroule">{lis}</ol>
</div></section>"""


def carte_realisation(r, niveau="h3"):
    ph, titre, details, forme, sid = r
    return (f'<li class="realisation realisation-{forme}"><a class="leve" href="{service(sid)["page"]}">{photo(ph)}'
            f'<{niveau} class="realisation-titre">{E(titre)}</{niveau}><span class="realisation-details">{E(details)}</span></a></li>')


def carte_avis(a, grande=False):
    texte, nom, lieu, sujet = a
    return (f'<li><figure class="avis-carte{" avis-grande" if grande else ""}">{ETOILES_SVG}<blockquote>« {E(texte)} »</blockquote>'
            f'<figcaption><strong>{E(nom)}</strong>, {E(lieu)} · {E(sujet)} · avis fictif</figcaption></figure></li>')


def section_avis(nb=3, h="h2"):
    lis = "".join(carte_avis(a, grande=(i == 0)) for i, a in enumerate(C.AVIS[:nb]))
    return f"""<section class="section fond-pierre" id="avis"><div class="conteneur avis-bloc">
  <div class="avis-tete">
    <{h}>Ce qu'en disent nos clients</{h}>
    <span class="avis-note">{CONF["note"]}/5</span>
    <span class="avis-nombre">{CONF["nombreAvis"]} avis · avis fictifs, site de démonstration</span>
    <span class="compte-rail" data-compte="avis" aria-hidden="true">1 / {nb}</span>
  </div>
  <ul class="avis-liste rail" data-rail="avis">{lis}</ul>
</div></section>"""


def section_zones(h="h2", lien=True):
    groupes = "".join(f'<div><strong>{E(z["nom"])}</strong><span>{E(z["communes"])}</span></div>' for z in SITE["zones"])
    l = '<a class="lien-fort" href="zones.html">Voir toutes les communes</a>' if lien else ""
    carte = I.CARTE.replace("<svg ", '<svg class="plan plan-grand" ', 1)
    carte_m = I.CARTE_MOBILE.replace("<svg ", '<svg class="plan plan-petit" ', 1)
    return f"""<section class="section" id="zones"><div class="conteneur zones">
  {carte}{carte_m}
  <div class="zones-texte">
    <{h}>Lyon et {SITE["geo"]["rayonKm"]} km autour</{h}>
    <div class="zones-groupes">{groupes}</div>
    <p class="secondaire">Si votre commune n'est pas dans la liste, appelez-nous : nous vous disons tout de suite si nous pouvons venir.</p>
    {l}
  </div>
</div></section>"""


def section_pros(lien=True):
    l = '<a class="bouton bouton-contour" href="professionnels.html">Espace professionnels</a>' if lien else ""
    return f"""<section class="section-pros fond-ardoise" id="pros"><div class="conteneur pros">
  <div><h2>{E(C.PROS["titre"])}</h2><p>{E(C.PROS["texte"])}</p></div>
  {l}
</div></section>"""


def formulaire_devis(id_="devis-form"):
    """Formulaire de devis en 3 étapes (maquette). Les choix viennent de SITE.services."""
    def radios(nom, choix, coche=None, classe="choix"):
        out = []
        for i, (val, extra, data) in enumerate(choix):
            c = " checked" if val == coche else ""
            d = f' data-id="{data}"' if data else ""
            req = " required" if i == 0 and nom == "projet" else ""
            out.append(f'<label class="{classe}"><input type="radio" name="{nom}" value="{E(val)}"{d}{c}{req}><span>{E(val)}</span>{extra}</label>')
        return "".join(out)
    projets = radios("projet", [(s["nom"], "", s["id"]) for s in SITE["services"]], None)
    delais = radios("delai", [(x, "", None) for x in ["Dès que possible", "Dans 1 à 3 mois", "Dans plus de 3 mois", "Je compare encore"]], "Dans 1 à 3 mois")
    creneaux = radios("creneau", [(x, f'<span class="choix-heures">{h}</span>', None) for x, h in [("Matin", "8 h – 12 h"), ("Midi", "12 h – 14 h"), ("Fin de journée", "16 h – 18 h")]], "Matin", "choix choix-creneau")
    def champ(nom, label, typ, auto, extra="", facult=None, aide=None):
        f = f' <span class="facultatif">({facult})</span>' if facult else ""
        req = "" if facult else " required"
        a = f'<p class="aide" id="a-{nom}">{E(aide)}</p>' if aide else ""
        desc = f"e-{nom}" + (f" a-{nom}" if aide else "")
        return (f'<div class="champ"><label for="{id_}-{nom}">{label}{f}</label>'
                f'<input id="{id_}-{nom}" name="{nom}" type="{typ}" autocomplete="{auto}"{req}{extra} aria-describedby="{desc}">'
                f'{a}<p class="erreur" id="e-{nom}" data-erreur="{nom}" hidden></p></div>')
    return f"""<div class="devis-boite">
<form class="devis" id="{id_}" method="post" novalidate>
  <div class="etape-tete">
    <p class="etape-libelle" aria-live="polite">Étape 1 sur 3 · Type de projet<span class="etape-projet-nom"></span></p>
    <div class="progression" role="progressbar" aria-label="Progression" aria-valuemin="1" aria-valuemax="3" aria-valuenow="1"><span></span><span></span><span></span></div>
  </div>
  <fieldset class="etape" data-etape="1">
    <legend class="etape-titre" tabindex="-1">Quel est votre projet ?</legend>
    <div class="choix-grille">{projets}</div>
    <p class="erreur" data-erreur="projet" hidden></p>
    <div class="etape-boutons"><button class="bouton bouton-devis" type="button" data-suivant>Continuer</button></div>
  </fieldset>
  <fieldset class="etape" data-etape="2">
    <legend class="etape-titre" tabindex="-1">Parlez-nous du chantier</legend>
    {champ("commune", "Commune", "text", "address-level2", ' placeholder="Ex. : Villeurbanne ou 69100"')}
    <div class="champs-duo">
      <div class="champ"><label for="{id_}-surface">Surface <span class="facultatif">(facultatif)</span></label><div class="avec-unite"><input id="{id_}-surface" name="surface" type="text" inputmode="decimal" placeholder="6" aria-describedby="e-surface a-surface"><span aria-hidden="true">m²</span></div><p class="erreur" id="e-surface" data-erreur="surface" hidden></p></div>
      <div class="champ"><label for="{id_}-etage">Étage</label><select id="{id_}-etage" name="etage"><option>Maison</option><option>Rez-de-chaussée</option><option selected>Étage, avec ascenseur</option><option>Étage, sans ascenseur</option></select></div>
    </div>
    <p class="aide" id="a-surface">Une estimation suffit, nous mesurons lors de la visite.</p>
    <fieldset class="sous-groupe"><legend>Quand souhaitez-vous commencer ?</legend><div class="choix-grille">{delais}</div></fieldset>
    <div class="champ"><label for="{id_}-description">Votre projet en quelques mots <span class="facultatif">(facultatif)</span></label><textarea id="{id_}-description" name="description" rows="4" maxlength="1500" placeholder="Ex. : remplacer la baignoire par une douche, garder les WC à leur place, carrelage clair."></textarea></div>
    <div class="champ"><span class="champ-titre">Photos <span class="facultatif">(facultatif)</span></span><label class="choix choix-photos">{PHOTO_SVG}Ajouter jusqu'à 5 photos<input type="file" name="photos" accept="image/*" multiple></label><p class="aide">Avec 2 ou 3 photos, nous pouvons déjà vous donner une fourchette.</p></div>
    <div class="etape-boutons"><button class="bouton bouton-retour" type="button" data-retour="0">Retour</button><button class="bouton bouton-devis" type="button" data-suivant>Continuer</button></div>
  </fieldset>
  <fieldset class="etape" data-etape="3">
    <legend class="etape-titre" tabindex="-1">Où vous rappeler ?</legend>
    <p class="recap"><span class="recap-texte"></span> <button class="lien-bouton" type="button" data-retour="1">Modifier</button></p>
    {champ("nom", "Nom et prénom", "text", "name")}
    {champ("telephone", "Téléphone", "tel", "tel", ' inputmode="tel" placeholder="06 12 34 56 78"')}
    {champ("email", "E-mail", "email", "email", ' inputmode="email"', facult="facultatif, pour recevoir le devis")}
    <fieldset class="sous-groupe"><legend>Quand préférez-vous être rappelé ?</legend><div class="choix-grille choix-trois">{creneaux}</div></fieldset>
    <div class="piege" aria-hidden="true"><label for="{id_}-site_web">Ne pas remplir ce champ</label><input id="{id_}-site_web" name="site_web" type="text" tabindex="-1" autocomplete="off"></div>
    <div class="etape-boutons"><button class="bouton bouton-retour" type="button" data-retour="1">Retour</button><button class="bouton bouton-devis" type="submit" disabled>Envoyer ma demande</button></div>
    <p class="secondaire">Rappel sous 24 h ouvrées. Vos coordonnées servent uniquement à traiter votre demande de devis : elles ne sont ni revendues ni utilisées pour de la publicité. <a href="confidentialite.html">Vos données et vos droits</a>.</p>
    <p class="form-message" role="alert" hidden></p>
  </fieldset>
  <noscript><p class="secondaire">Le formulaire a besoin de JavaScript. Appelez le <a href="{TEL_LIEN}">{TEL}</a> ou écrivez à <a href="mailto:{E(SITE["email"])}">{E(SITE["email"])}</a>.</p></noscript>
</form>
<div class="confirmation" role="status" tabindex="-1" hidden>
  <h3>Demande envoyée</h3>
  <p>Merci. Nous vous rappelons sous 24 h ouvrées (créneau choisi : <span class="confirmation-creneau"></span>) pour convenir d'une visite.</p>
  {"<p class='secondaire'>Site de démonstration : aucune donnée n'a été envoyée.</p>" if SITE["demo"] and not SITE["formulaire"]["endpoint"] else ""}
  <a class="bouton bouton-devis" href="index.html">Revenir à l'accueil</a>
</div>
</div>"""


def section_devis(titre="Votre devis en 3 étapes", h="h2"):
    return f"""<section class="section" id="devis"><div class="conteneur devis-section">
  <div class="devis-texte">
    <{h}>{E(titre)}</{h}>
    <p>{E(C.DEVIS_INTRO)}</p>
    <p class="devis-appel">Vous préférez parler à quelqu'un ? <a href="{TEL_LIEN}">{TEL}</a></p>
  </div>
  {formulaire_devis()}
</div></section>"""


def tete_page(fil, h1, chapo=""):
    c = f'<p class="chapo">{E(chapo)}</p>' if chapo else ""
    return f"""<section class="tete-page"><div class="conteneur">{fil_ariane(fil)}<h1>{E(h1)}</h1>{c}</div></section>"""


# ---------- Pages ----------
def accueil():
    h = C.HERO
    preuves = "".join(f"<li>{COCHE_SVG}<span>{E(p)}</span></li>" for p in C.PREUVES)
    reals = "".join(carte_realisation(r) for r in C.REALISATIONS[:4])
    aa = C.AVANT_APRES
    corps = f"""<section class="hero hero-accueil"><div class="conteneur hero-grille">
  <div class="hero-texte">
    <div class="hero-in">
      <h1>{E(h["h1"])}</h1>
      <p class="chapo">{E(h["chapo"])}</p>
    </div>
    <div class="hero-in-2">
      <div class="actions">{bouton_appel(classe="bouton-grand")}<a class="bouton bouton-devis bouton-grand" href="#devis">Demander un devis gratuit</a></div>
      <p class="sous-boutons">{E(h["sous_boutons"])}</p>
    </div>
  </div>
  <div class="hero-visuel">{photo(h["photo"], "hero-photo", prioritaire=True)}<div class="etiquette-photo"><strong>{E(h["etiquette"][0])}</strong><span>{E(h["etiquette"][1])}</span></div></div>
</div></section>

<section class="preuves fond-lin"><div class="conteneur preuves-grille">
  <div class="chiffres">
    <div><span class="chiffre compteur">{CONF["chantiers"]}</span><span>chantiers livrés*</span></div>
    <div><span class="chiffre compteur">{CONF["annees"]} ans</span><span>d'activité à Lyon*</span></div>
    <div><span class="chiffre compteur">{CONF["note"]}/5</span><span>sur {CONF["nombreAvis"]} avis*</span></div>
  </div>
  <ul class="preuves-liste">{preuves}</ul>
  <p class="preuves-note">* Chiffres et avis fictifs : site de démonstration.</p>
</div></section>

<section class="section section-services"><div class="conteneur">
  {tete_section("Ce que nous rénovons", ("Tous les tarifs", "tarifs.html"), ("services", len(SITE["services"])))}
  {cartes_services()}
  <a class="lien-fort lien-telephone" href="services.html">Voir les {len(SITE["services"])} services et leurs tarifs</a>
</div></section>

<section class="section section-aa"><div class="conteneur aa-section">
  <div class="aa-texte">
    <h2>{E(aa["titre"])}</h2>
    <p class="aa-intro">{E(aa["texte"])}</p>
    <p class="aa-intro-court">Faites glisser le curseur pour comparer.</p>
    <a class="lien-fort" href="salle-de-bains-lyon.html">Rénovation de salle de bains : prix et déroulé</a>
  </div>
  <div class="aa-media">{avant_apres()}</div>
</div></section>

{etapes_chantier()}

<section class="section" id="realisations"><div class="conteneur">
  {tete_section("Chantiers récents", ("Voir les réalisations", "realisations.html"), ("realisations", 4))}
  <ul class="realisations rail" data-rail="realisations">{reals}</ul>
  <a class="lien-fort lien-telephone" href="realisations.html">Voir toutes les réalisations</a>
</div></section>

{section_avis()}
{section_zones()}
{section_pros()}
{section_devis()}"""
    page("index.html", "Rénovation intérieure à Lyon | Atelier Garnier",
         "Rénovation intérieure à Lyon et 25 km autour : salle de bains, cuisine, peinture, électricité, cloisons. Un chef de chantier, un devis détaillé. Démo.",
         corps, courant="index.html")


def page_service(s):
    d = C.SERVICES[s["id"]]
    fil = [("Accueil", "index.html"), ("Services", "services.html"), (s["nom"], "")]
    comprend = "".join(f"<li><strong>{E(t)}</strong><span>{E(x)}</span></li>" for t, x in d["comprend"])
    formules = []
    for i, (etq, nom, prix, texte) in enumerate(d["formules"]):
        e = f'<span class="formule-etiquette">{E(etq)}</span>' if etq else ""
        formules.append(f'<li class="formule formule-{i + 1}">{e}<h3>{E(nom)}</h3><span class="formule-prix">{E(prix)}</span><p>{E(texte)}</p></li>')
    titre_c, texte_c, lien_c = d["chantier"]
    if s["id"] == "salle-de-bains":
        media = avant_apres()
    else:
        r = next((r for r in C.REALISATIONS if r[4] == s["id"]), None)
        media = photo(r[0] if r else s["photo"], "photo-chantier")
    faq = "".join(f'<details{" open" if i == 0 else ""}><summary>{E(q)}{CHEVRON_SVG}</summary><p>{E(r)}</p></details>' for i, (q, r) in enumerate(d["faq"]))
    corps = f"""<section class="hero hero-service"><div class="conteneur hero-grille">
  <div class="hero-texte">
    {fil_ariane(fil)}
    <h1>{E(d["h1"])}</h1>
    <p class="chapo">{E(d["chapo"])}</p>
    <div class="reperes">
      <div><span class="repere-libelle">{E(d["prix"][0])}</span><span class="repere-valeur">{E(d["prix"][1])}</span><span class="repere-libelle">{E(d["prix"][2])}</span></div>
      <div><span class="repere-libelle">{E(d["duree"][0])}</span><span class="repere-valeur">{E(d["duree"][1])}</span><span class="repere-libelle">{E(d["duree"][2])}</span></div>
    </div>
    <div class="actions">{bouton_appel(classe="bouton-grand")}<a class="bouton bouton-devis bouton-grand" href="devis.html?projet={s["id"]}">{E(d["bouton"])}</a></div>
  </div>
  <div class="hero-visuel">{photo(d["photo"], "photo-service", prioritaire=True)}</div>
</div></section>

<section class="section fond-pierre"><div class="conteneur deux-parts">
  <h2>Ce que comprend le chantier</h2>
  <ul class="comprend">{comprend}</ul>
</div></section>

<section class="section"><div class="conteneur">
  <h2 class="titre-formules">{E(d["formules_titre"])}</h2>
  <ul class="formules">{"".join(formules)}</ul>
  <p class="secondaire">Prix TTC indicatifs avec TVA à 10 % (logement de plus de 2 ans), confirmés après visite.</p>
</div></section>

<section class="section section-sans-haut"><div class="conteneur chantier">
  <div class="chantier-media">{media}</div>
  <div class="chantier-texte"><h2>{E(titre_c)}</h2><p>{E(texte_c)}</p><a class="lien-fort" href="realisations.html">{E(lien_c)}</a></div>
</div></section>

<section class="section section-sans-haut"><div class="conteneur deux-parts">
  <h2>Vos questions</h2>
  <div class="faq">{faq}</div>
</div></section>

<section class="bandeau-appel fond-marque"><div class="conteneur">
  <div><h2>{E(d["appel"][0])}</h2><p>{E(d["appel"][1])}</p></div>
  <div class="actions">{bouton_appel(TEL, "bouton-grand")}<a class="bouton bouton-clair bouton-grand" href="devis.html?projet={s["id"]}">Commencer ma demande</a></div>
</div></section>"""
    page(s["page"], d["title"], d["description"], corps, courant="services.html", fil=fil,
         jsonld=[jsonld_faq(d["faq"])], autres=s["id"])


def page_services():
    fil = [("Accueil", "index.html"), ("Services", "")]
    corps = tete_page(fil, "Nos services de rénovation à Lyon",
                      "Six métiers coordonnés par un seul chef de chantier. Prix TTC indicatifs, confirmés après une visite gratuite.") + f"""
<section class="section section-sans-haut section-services"><div class="conteneur">{cartes_services(niveau="h2")}</div></section>
{etapes_chantier()}
{section_devis()}"""
    page("services.html", "Services de rénovation à Lyon | Atelier Garnier",
         "Salle de bains, cuisine, peinture et sols, électricité, cloisons, rénovation complète à Lyon : prix indicatifs et déroulé. Démonstration.",
         corps, courant="services.html", fil=fil)


def page_realisations():
    fil = [("Accueil", "index.html"), ("Réalisations", "")]
    lis = "".join(carte_realisation(r, "h2") for r in C.REALISATIONS)
    corps = tete_page(fil, "Nos réalisations à Lyon",
                      "Quelques chantiers types, avec leur surface et leur durée. Site de démonstration : exemples fictifs, photos d'illustration.") + f"""
<section class="section section-sans-haut"><div class="conteneur"><ul class="realisations-page">{lis}</ul></div></section>
<section class="section section-sans-haut section-aa"><div class="conteneur aa-section">
  <div class="aa-texte"><h2>{E(C.AVANT_APRES["titre"])}</h2><p>{E(C.AVANT_APRES["texte"])}</p></div>
  <div class="aa-media">{avant_apres()}</div>
</div></section>
{section_devis()}"""
    page("realisations.html", "Réalisations de rénovation à Lyon | Atelier Garnier",
         "Chantiers types de rénovation à Lyon : salles de bains, cuisines, peinture, électricité, cloisons, appartements complets. Exemples fictifs.",
         corps, courant="realisations.html", fil=fil)


def page_zones():
    fil = [("Accueil", "index.html"), ("Zones d'intervention", "")]
    corps = tete_page(fil, "Zones d'intervention autour de Lyon",
                      f"Nous rénovons à Lyon et dans un rayon de {SITE['geo']['rayonKm']} km. La visite et le devis sont gratuits dans toute la zone.") + f"""
{section_zones(lien=False)}
{section_devis()}"""
    page("zones.html", "Zones d'intervention à Lyon | Atelier Garnier",
         "Rénovation intérieure à Lyon (1er au 9e) et 25 km autour : Villeurbanne, Bron, Caluire, Écully, Vénissieux, Sainte-Foy-lès-Lyon. Démo.",
         corps, courant="zones.html", fil=fil)


def page_tarifs():
    fil = [("Accueil", "index.html"), ("Tarifs", "")]
    blocs = []
    for s in SITE["services"]:
        d = C.SERVICES[s["id"]]
        lignes = "".join(f"<tr><th scope=\"row\">{E(n)}</th><td>{E(p)}</td><td>{E(t)}</td></tr>" for _, n, p, t in d["formules"])
        blocs.append(f"""<section class="tarif"><div class="tete-section"><h2>{E(s.get("nomLong", s["nom"]))}</h2><a class="lien-fort" href="{s["page"]}">Détail et déroulé</a></div>
<p class="tarif-fourchette">{E(s["prix"])}</p>
<div class="tableau-defile"><table><thead><tr><th scope="col">Formule</th><th scope="col">Prix TTC indicatif</th><th scope="col">Ce qui est compris</th></tr></thead><tbody>{lignes}</tbody></table></div></section>""")
    corps = tete_page(fil, "Tarifs de rénovation à Lyon",
                      "Fourchettes TTC indicatives, fournitures comprises sauf mention contraire, avec TVA à 10 % pour un logement de plus de 2 ans. Le prix exact est confirmé après visite.") + f"""
<section class="section section-sans-haut"><div class="conteneur tarifs">{"".join(blocs)}
<p class="secondaire">La visite et le devis sont gratuits. Le devis détaille chaque poste : vous voyez ce que coûte chaque partie du chantier.</p></div></section>
{section_devis()}"""
    page("tarifs.html", "Tarifs de rénovation à Lyon | Atelier Garnier",
         "Prix TTC indicatifs de rénovation à Lyon : salle de bains, cuisine, peinture et sols, électricité, cloisons, rénovation complète. Démonstration.",
         corps, courant="tarifs.html", fil=fil)


def page_avis():
    fil = [("Accueil", "index.html"), ("Avis", "")]
    lis = "".join(carte_avis(a) for a in C.AVIS)
    corps = tete_page(fil, "Avis de nos clients",
                      f"{CONF['note']}/5 sur {CONF['nombreAvis']} avis. Site de démonstration : la note et tous les avis ci-dessous sont fictifs.") + f"""
<section class="section section-sans-haut"><div class="conteneur"><ul class="avis-page">{lis}</ul></div></section>
{section_devis()}"""
    page("avis.html", "Avis clients | Atelier Garnier Rénovation",
         "Avis de clients sur nos rénovations à Lyon : délais tenus, devis clair, chantier propre. Site de démonstration : avis fictifs.",
         corps, courant="avis.html", fil=fil)


def page_contact():
    fil = [("Accueil", "index.html"), ("Contact", "")]
    a = SITE["adresse"]
    corps = tete_page(fil, "Contact", "Appelez-nous, ou décrivez votre projet en 2 minutes : nous vous rappelons sous 24 h ouvrées pour fixer la visite.") + f"""
<section class="section section-sans-haut"><div class="conteneur devis-section">
  <div class="devis-texte">
    <h2>Nous joindre</h2>
    <dl class="coordonnees">
      <dt>Téléphone</dt><dd><a class="gros-numero" href="{TEL_LIEN}">{TEL}</a>{" (numéro fictif)" if SITE["demo"] else ""}</dd>
      <dt>E-mail</dt><dd><a href="mailto:{E(SITE["email"])}">{E(SITE["email"])}</a></dd>
      <dt>Horaires</dt><dd>{E(SITE["horaires"][0]["libelle"])}, 8 h à 18 h</dd>
      <dt>Atelier</dt><dd>{E(a["rue"])}, {a["cp"]} {E(a["ville"])}{" (adresse fictive)" if SITE["demo"] else ""}</dd>
    </dl>
    {bouton_appel(classe="bouton-grand")}
  </div>
  {formulaire_devis()}
</div></section>"""
    page("contact.html", "Contact | Atelier Garnier Rénovation Lyon",
         "Contactez Atelier Garnier Rénovation à Lyon : téléphone, e-mail, horaires, demande de devis en 3 étapes. Site de démonstration.",
         corps, courant="contact.html", fil=fil)


def page_devis():
    fil = [("Accueil", "index.html"), ("Demande de devis", "")]
    corps = tete_page(fil, "Votre devis en 3 étapes", C.DEVIS_INTRO) + f"""
<section class="section section-sans-haut"><div class="conteneur devis-seul">{formulaire_devis()}
<p class="devis-appel">Vous préférez parler à quelqu'un ? <a href="{TEL_LIEN}">{TEL}</a></p></div></section>"""
    page("devis.html", "Demande de devis gratuit | Atelier Garnier",
         "Demandez un devis de rénovation à Lyon en 3 étapes : type de projet, détails, coordonnées. Rappel sous 24 h ouvrées. Démonstration.",
         corps, fil=fil)


def page_pros():
    fil = [("Accueil", "index.html"), ("Professionnels et syndics", "")]
    det = "".join(f"<li><strong>{E(t)}</strong><span>{E(x)}</span></li>" for t, x in C.PROS["details"])
    corps = tete_page(fil, "Professionnels et syndics", C.PROS["texte"]) + f"""
<section class="section fond-pierre"><div class="conteneur deux-parts">
  <h2>Ce que nous faisons pour vous</h2>
  <ul class="comprend">{det}</ul>
</div></section>
<section class="bandeau-appel fond-marque"><div class="conteneur">
  <div><h2>Un logement à remettre en état ?</h2><p>Devis sous 48 h ouvrées après visite.</p></div>
  <div class="actions">{bouton_appel(TEL, "bouton-grand")}<a class="bouton bouton-clair bouton-grand" href="devis.html">Commencer ma demande</a></div>
</div></section>"""
    page("professionnels.html", "Professionnels et syndics | Atelier Garnier",
         "Rénovation pour syndics, agences et bailleurs à Lyon : parties communes, remise en état, reprise après dégât des eaux. Devis sous 48 h. Démo.",
         corps, fil=fil)


def page_texte(fichier, h1, chapo, sections, title, description):
    fil = [("Accueil", "index.html"), (h1, "")]
    sec = "".join(f"<h2>{E(t)}</h2>" + "".join(f"<p>{E(p)}</p>" for p in ps) for t, ps in sections)
    corps = tete_page(fil, h1, chapo) + f"""
<section class="section section-sans-haut"><div class="conteneur texte-long">{sec}
<p>Voir aussi : <a href="mentions-legales.html">mentions légales</a>, <a href="confidentialite.html">confidentialité</a>, <a href="cookies.html">cookies</a>, <a href="cgv.html">conditions générales</a>.</p></div></section>"""
    page(fichier, title, description, corps, fil=fil)


def pages_legales():
    page_texte("mentions-legales.html", "Mentions légales", "", C.MENTIONS, "Mentions légales | Atelier Garnier Rénovation",
               "Mentions légales du site Atelier Garnier Rénovation (démonstration) : éditeur, hébergeur, assurance, médiation, crédits.")
    page_texte("confidentialite.html", "Politique de confidentialité", "Quelles données nous recevons, pourquoi, combien de temps, et comment exercer vos droits.",
               C.CONFIDENTIALITE, "Politique de confidentialité | Atelier Garnier",
               "Données du formulaire de devis d'Atelier Garnier Rénovation : finalité, base légale, durée, destinataires, aucun cookie, vos droits.")
    page_texte("cookies.html", "Gestion des cookies", "", C.COOKIES, "Gestion des cookies | Atelier Garnier Rénovation",
               "Le site Atelier Garnier Rénovation ne dépose aucun cookie : statistiques de visites sans cookie, aucune publicité, rien à accepter.")
    page_texte("cgv.html", "Conditions générales", "Devis, prix, paiement, rétractation et garanties : les règles qui s'appliquent à nos chantiers.",
               C.CGV, "Conditions générales | Atelier Garnier Rénovation",
               "Conditions générales d'Atelier Garnier Rénovation : devis gratuit et détaillé, prix TTC, acompte, rétractation, réception, garanties.")


def page_404():
    corps = f"""<section class="tete-page"><div class="conteneur"><h1>Page introuvable</h1>
<p class="chapo">Cette adresse ne mène à aucune page. Elle a peut-être changé.</p>
<div class="actions"><a class="bouton bouton-devis bouton-grand" href="index.html">Revenir à l'accueil</a>{bouton_appel(classe="bouton-grand")}</div></div></section>"""
    page("404.html", "Page introuvable | Atelier Garnier Rénovation",
         "Cette page n'existe pas ou plus. Revenez à l'accueil d'Atelier Garnier Rénovation ou appelez-nous.", corps)


def toutes_les_pages():
    page_services()
    for s_ in SITE["services"]:
        page_service(s_)
    page_realisations()
    page_zones()
    page_tarifs()
    page_avis()
    page_contact()
    page_devis()
    page_pros()
    pages_legales()
    page_404()


ETAPES = [accueil, toutes_les_pages]


def sitemap_robots():
    jour = datetime.date.today().isoformat()
    urls = "".join(f"  <url><loc>{BASE}/{'' if f == 'index.html' else f}</loc><lastmod>{jour}</lastmod></url>\n" for f in PAGES if f != "404.html")
    (RACINE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', encoding="utf-8")
    (RACINE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /outils/\n\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")


def controles():
    """Titres et descriptions uniques, empreinte du script inline dans la CSP, liens internes existants, un seul h1."""
    import base64, hashlib
    csp = next(h["value"] for h in json.loads((RACINE / "vercel.json").read_text(encoding="utf-8"))["headers"][0]["headers"]
               if h["key"] == "Content-Security-Policy")
    for f, doc in SORTIES.items():
        for script in re.findall(r"<script>(.*?)</script>", doc, re.S):
            emp = "sha256-" + base64.b64encode(hashlib.sha256(script.encode("utf-8")).digest()).decode()
            assert f"'{emp}'" in csp, (f"{f} : le script inline a changé ; mettez '{emp}' dans script-src de vercel.json")
        assert doc.count("<h1") == 1, f"{f} : il faut exactement un h1"
        assert ' style="' not in doc, f"{f} : attribut style interdit par la CSP (style-src 'self')"
        for lien in re.findall(r'href="([^"#:?]+\.html)', doc):
            assert lien in SORTIES, f"{f} : lien interne cassé vers {lien}"
    for cle in ("title", "description"):
        vus = {}
        for f, v in PAGES.items():
            assert v[cle] not in vus, f"{cle} en double : {f} et {vus[v[cle]]}"
            vus[v[cle]] = f


if __name__ == "__main__":
    remplir_jetons()
    for f in ETAPES:
        f()
    controles()
    telecharger_photos()
    for fichier, doc in SORTIES.items():
        (RACINE / fichier).write_text(doc, encoding="utf-8")
    sitemap_robots()
    if not (RACINE / "images" / "partage.png").exists():
        print("Attention : images/partage.png (image de partage 1200 × 630) manque.")
    print(f"{len(PAGES)} page(s) générée(s) : {', '.join(PAGES)}")
