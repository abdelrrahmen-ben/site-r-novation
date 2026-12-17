/* Atelier Garnier Rénovation (site de démonstration) : script unique du site.
   Un seul objet SITE. outils/build.py lit le bloc entre SITE-DEBUT et SITE-FIN pour générer toutes les pages :
   modifiez ici (téléphone, horaires, prix, communes…), puis relancez « python3 outils/build.py ».
   Format : JSON strict, plus des lignes de commentaire qui commencent par //. */
const SITE = /*SITE-DEBUT*/{
  "nom": "Atelier Garnier Rénovation",
  "nomCourt": "Atelier Garnier",
  "metier": "Rénovation intérieure",
  // Démonstration : tout ce qui suit est fictif et marqué comme tel sur le site.
  "demo": true,
  "telephone": "04 65 71 38 20",
  "telephoneLien": "+33465713820",
  "email": "contact@atelier-garnier.example",
  "adresse": { "rue": "12 rue des Tanneurs", "cp": "69007", "ville": "Lyon", "region": "Auvergne-Rhône-Alpes" },
  "geo": { "lat": 45.7485, "lng": 4.8467, "rayonKm": 25 },
  // Adresse publique du site, sans barre finale. Vide : canonical commentées, sitemap avec une adresse d'exemple.
  "siteWeb": "",
  "creation": 2014,
  "siret": "000 000 000 00000 (fictif)",
  "horaires": [
    { "jours": [1, 2, 3, 4, 5], "libelle": "Du lundi au vendredi", "ouverture": "08:00", "fermeture": "18:00" }
  ],
  "horairesCourt": "du lundi au vendredi, 8 h à 18 h",
  "decennale": "[À COMPLÉTER : assureur et n° de contrat]",
  "services": [
    // carte : forme de la carte sur l'accueil (maquette) : photo, blanche, verte, filet, lin, large.
    { "id": "salle-de-bains", "page": "salle-de-bains-lyon.html", "nom": "Salle de bains", "court": "Dépose, plomberie, étanchéité, carrelage, meuble et éclairage.", "prix": "De 8 500 à 18 000 € TTC", "carte": "photo", "photo": "Photo : salle de bains" },
    { "id": "cuisine", "page": "cuisine-lyon.html", "nom": "Cuisine", "court": "Réseaux, crédence, sol, pose de votre cuisine ou de celle de votre cuisiniste.", "prix": "De 6 000 à 15 000 € TTC, hors meubles", "carte": "blanche", "photo": "Photo : cuisine" },
    { "id": "peinture-sols", "page": "peinture-sols-lyon.html", "nom": "Peinture et sols", "court": "Rebouchage, enduits, peinture, parquet, carrelage et sols souples.", "prix": "De 35 à 70 € TTC le m²", "carte": "verte", "photo": "Photo : parquet et peinture" },
    { "id": "electricite", "page": "electricite-lyon.html", "nom": "Électricité", "court": "Mise aux normes NF C 15-100, tableau, prises, éclairage.", "prix": "De 4 500 à 9 000 € TTC pour un T3", "carte": "filet", "photo": "Photo : tableau électrique" },
    { "id": "cloisons", "page": "cloisons-platrerie-lyon.html", "nom": "Cloisons et plâtrerie", "court": "Ouvrir une cuisine, créer une chambre, faux plafonds, isolation phonique.", "prix": "De 55 à 95 € TTC le m²", "carte": "lin", "photo": "Photo : cloison en plâtre" },
    { "id": "renovation-complete", "page": "renovation-complete-lyon.html", "nom": "Rénovation complète", "nomLong": "Rénovation complète d'appartement ou de maison", "court": "Tous les corps d'état coordonnés, un planning unique, un seul interlocuteur.", "prix": "De 800 à 1 400 € TTC le m²", "carte": "large", "photo": "Photo : appartement rénové" }
  ],
  // Zones de la maquette (Lyon et 25 km autour), regroupées comme sur l'accueil.
  "zones": [
    { "nom": "Lyon", "communes": "Du 1er au 9e arrondissement" },
    { "nom": "Est", "communes": "Villeurbanne, Bron, Vaulx-en-Velin, Décines-Charpieu, Saint-Priest" },
    { "nom": "Ouest", "communes": "Écully, Tassin-la-Demi-Lune, Sainte-Foy-lès-Lyon, Francheville" },
    { "nom": "Nord et sud", "communes": "Caluire-et-Cuire, Rillieux-la-Pape, Vénissieux, Oullins-Pierre-Bénite" }
  ],
  "confiance": {
    // Valeurs de démonstration (maquette) : à remplacer par les vraies avant toute mise en ligne.
    "chantiers": 180,
    "annees": 12,
    "note": "4,8",
    "nombreAvis": 126,
    // true seulement avec de vrais avis vérifiables : la note est alors déclarée à Google (démo : false).
    "noteDansSchema": false
  },
  "formulaire": {
    // Adresse d'un service de formulaire (de préférence hébergé dans l'UE). Vide : rien n'est envoyé (démo).
    // Ne jamais mettre de clé secrète ici : ce fichier est public. Ajouter son domaine à « connect-src » dans vercel.json.
    "endpoint": "",
    "delaiMinimumMs": 3000
  }
}/*SITE-FIN*/;

const anime = document.documentElement.classList.contains("js-anime");
const ordinateur = matchMedia("(min-width: 64rem)");   // menu de l'en-tête visible

/* ---------- menuMobile ----------
   Bouton « Menu » du téléphone et de la tablette : ouvre un panneau plein écran.
   Fermeture par « Fermer », la touche Échap ou un clic sur un lien. Le focus reste dans le panneau. */
function menuMobile() {
  const bouton = document.querySelector(".bouton-menu");
  const panneau = document.getElementById("panneau");
  if (!bouton || !panneau) return;
  const fermer = panneau.querySelector(".bouton-fermer");
  const focusables = () => [...panneau.querySelectorAll("a[href], button:not([disabled])")];
  function ouvrir() {
    panneau.hidden = false;
    bouton.setAttribute("aria-expanded", "true");
    document.documentElement.classList.add("menu-ouvert");
    fermer.focus();
  }
  function refermer(rendreFocus) {
    panneau.hidden = true;
    bouton.setAttribute("aria-expanded", "false");
    document.documentElement.classList.remove("menu-ouvert");
    if (rendreFocus) bouton.focus();
  }
  bouton.addEventListener("click", ouvrir);
  fermer.addEventListener("click", () => refermer(true));
  panneau.addEventListener("click", (e) => { if (e.target.closest("a")) refermer(false); });
  document.addEventListener("keydown", (e) => {
    if (panneau.hidden) return;
    if (e.key === "Escape") { refermer(true); return; }
    if (e.key !== "Tab") return;
    const liste = focusables(), premier = liste[0], dernier = liste[liste.length - 1];
    if (e.shiftKey && document.activeElement === premier) { e.preventDefault(); dernier.focus(); }
    else if (!e.shiftKey && document.activeElement === dernier) { e.preventDefault(); premier.focus(); }
  });
  ordinateur.addEventListener("change", (m) => { if (m.matches && !panneau.hidden) refermer(false); });
}

/* ---------- compteurs ----------
   Chiffres du bandeau de preuves : de 0 à leur valeur en 1,4 s (ease-out cubique), au premier passage à l'écran.
   La valeur finale est déjà écrite dans le HTML : sans JavaScript, rien ne change. */
function compteurs() {
  if (!anime || !("IntersectionObserver" in window)) return;
  const lancer = (n) => {
    const final = n.textContent, m = final.match(/\d+(,\d+)?/);
    if (!m) return;
    const decimales = m[1] ? m[1].length - 1 : 0, cible = Number(m[0].replace(",", "."));
    const avant = final.slice(0, m.index), apres = final.slice(m.index + m[0].length), debut = performance.now();
    (function pas(t) {
      const k = Math.min(1, (t - debut) / 1400), v = cible * (1 - Math.pow(1 - k, 3));
      n.textContent = k < 1 ? avant + v.toFixed(decimales).replace(".", ",") + apres : final;
      if (k < 1) requestAnimationFrame(pas);
    })(debut);
  };
  const voir = new IntersectionObserver((entrees) => entrees.forEach((e) => {
    if (!e.isIntersecting) return;
    voir.unobserve(e.target);
    lancer(e.target);
  }), { threshold: 0.6 });
  document.querySelectorAll(".compteur").forEach((n) => voir.observe(n));
}

/* ---------- rails ----------
   Sur téléphone, services, réalisations et avis défilent au doigt ; le compteur « 2 / 6 » suit la carte visible. */
function rails() {
  document.querySelectorAll("[data-rail]").forEach((rail) => {
    const compte = document.querySelector(`[data-compte="${rail.dataset.rail}"]`);
    if (!compte) return;
    const items = [...rail.children];
    let attente = false;
    const maj = () => {
      attente = false;
      const gauche = rail.getBoundingClientRect().left;
      let n = 1;
      items.forEach((it, i) => { if (it.getBoundingClientRect().left - gauche < it.offsetWidth / 2) n = i + 1; });
      if (rail.scrollLeft + rail.clientWidth >= rail.scrollWidth - 4) n = items.length;
      compte.textContent = n + " / " + items.length;
    };
    rail.addEventListener("scroll", () => { if (!attente) { attente = true; requestAnimationFrame(maj); } }, { passive: true });
  });
}

/* ---------- avantApres ----------
   Curseur de comparaison : le curseur natif (input range) pilote la découpe de l'image « avant ».
   Souris, doigt et flèches du clavier ; aucune inertie. */
function avantApres() {
  document.querySelectorAll(".aa-cadre").forEach((cadre) => {
    const curseur = cadre.querySelector("input[type=range]");
    const maj = () => cadre.style.setProperty("--pos", curseur.value + "%");
    curseur.addEventListener("input", maj);
    maj();
  });
}

/* ---------- notifyArtisan ----------
   Envoie la demande. Si SITE.formulaire.endpoint est vide (démonstration), rien ne part.
   En cas d'échec, lève une erreur : le visiteur est invité à appeler. */
async function notifyArtisan(demande) {
  const adresse = SITE.formulaire.endpoint;
  if (!adresse) return { envoye: false };
  const reponse = await fetch(adresse, {
    method: "POST",
    headers: { "Content-Type": "application/json", Accept: "application/json" },
    body: JSON.stringify(demande),
    signal: "timeout" in AbortSignal ? AbortSignal.timeout(15000) : undefined
  });
  if (!reponse.ok) throw new Error("Le service de formulaire a répondu " + reponse.status);
  return { envoye: true };
}

/* ---------- devis ----------
   Formulaire en 3 étapes (maquette) : type de projet, détails, coordonnées.
   Sans JavaScript, les trois étapes restent visibles et le bouton d'envoi est désactivé (message noscript).
   Validation en français, étape par étape. Anti-spam : champ piège et envoi refusé avant 3 s. */
function devis() {
  const ouverture = Date.now();
  document.querySelectorAll("form.devis").forEach((form) => {
    const etapes = [...form.querySelectorAll(".etape")];
    const libelle = form.querySelector(".etape-libelle");
    const barre = form.querySelector(".progression");
    const message = form.querySelector(".form-message");
    const envoi = form.querySelector('button[type="submit"]');
    const titres = ["Type de projet", "Détails", "Coordonnées"];
    let courante = 0;
    form.classList.add("pas-a-pas");
    envoi.disabled = false;

    const valeur = (n) => { const c = form.elements[n]; return c ? (c.value || "").trim() : ""; };
    const regles = {
      projet: () => valeur("projet") ? "" : "Choisissez le type de projet.",
      commune: () => valeur("commune").length >= 2 ? "" : "Indiquez la commune ou le code postal du chantier.",
      surface: () => !valeur("surface") || Number(valeur("surface").replace(",", ".")) > 0 ? "" : "Indiquez une surface en m², par exemple 6. Vous pouvez aussi laisser ce champ vide.",
      nom: () => valeur("nom").length >= 2 ? "" : "Indiquez votre nom et votre prénom.",
      telephone: () => {
        const n = valeur("telephone").replace(/[\s.\-()/]/g, "").replace(/^00/, "+");
        if (!n) return "Indiquez un numéro pour qu'on puisse vous rappeler.";
        const ok = n.startsWith("+33") ? /^\+33[1-9]\d{8}$/.test(n) : /^(0[1-9]\d{8}|\+[1-9]\d{7,14})$/.test(n);
        return ok ? "" : "Ce numéro semble incomplet : 10 chiffres, par exemple 06 12 34 56 78.";
      },
      email: () => !valeur("email") || /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(valeur("email")) ? "" : "Cette adresse semble incomplète, par exemple prenom@exemple.fr. Vous pouvez aussi laisser ce champ vide."
    };
    const parEtape = [["projet"], ["commune", "surface"], ["nom", "telephone", "email"]];
    function verifier(nom) {
      const texte = regles[nom](), zone = form.querySelector(`[data-erreur="${nom}"]`);
      const champ = form.elements[nom], cible = champ instanceof RadioNodeList ? champ[0] : champ;
      zone.textContent = texte; zone.hidden = !texte;
      if (texte) cible.setAttribute("aria-invalid", "true"); else cible.removeAttribute("aria-invalid");
      return !texte;
    }
    Object.keys(regles).forEach((nom) => {
      form.addEventListener("input", (e) => {
        if (e.target.name !== nom) return;
        const c = form.elements[nom], cible = c instanceof RadioNodeList ? c[0] : c;
        if (cible.hasAttribute("aria-invalid")) verifier(nom);
      });
    });
    function recap() {
      const morceaux = [valeur("projet"), valeur("commune"), valeur("surface") && valeur("surface") + " m²", valeur("etage"), valeur("delai").toLowerCase()].filter(Boolean);
      form.querySelector(".recap-texte").textContent = morceaux.join(" · ");
      form.querySelector(".etape-projet-nom").textContent = valeur("projet") ? " · " + valeur("projet") : "";
    }
    function montrer(i, focus) {
      courante = i;
      etapes.forEach((e, k) => { e.hidden = k !== i; });
      libelle.firstChild.textContent = `Étape ${i + 1} sur 3 · ${titres[i]}`;
      barre.setAttribute("aria-valuenow", i + 1);
      barre.style.setProperty("--fait", i + 1);
      if (i === 2) recap();
      if (focus) {
        const t = etapes[i].querySelector(".etape-titre");
        t.focus({ preventScroll: true });
        const haut = form.getBoundingClientRect().top;
        if (haut < 0) form.scrollIntoView({ block: "start" });
      }
    }
    form.querySelectorAll("[data-suivant]").forEach((b) => b.addEventListener("click", () => {
      const erreurs = parEtape[courante].filter((n) => !verifier(n));
      if (erreurs.length) { const c = form.elements[erreurs[0]]; (c instanceof RadioNodeList ? c[0] : c).focus(); return; }
      montrer(courante + 1, true);
    }));
    form.querySelectorAll("[data-retour]").forEach((b) => b.addEventListener("click", () => montrer(Number(b.dataset.retour), true)));
    // depuis l'accueil, un clic sur un type de projet ou un lien « ?projet=… » présélectionne le choix
    const demande = new URLSearchParams(location.search).get("projet");
    if (demande) { const r = [...form.querySelectorAll("input[name=projet]")].find((x) => x.dataset.id === demande); if (r) r.checked = true; }
    montrer(0, false);

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      message.hidden = true;
      const erreurs = parEtape[2].filter((n) => !verifier(n));
      if (erreurs.length) { form.elements[erreurs[0]].focus(); return; }
      if (Date.now() - ouverture < SITE.formulaire.delaiMinimumMs) {
        message.textContent = "Envoi trop rapide. Relisez votre demande, puis renvoyez-la dans quelques secondes.";
        message.hidden = false; return;
      }
      const d = { projet: valeur("projet"), commune: valeur("commune"), surface: valeur("surface"), etage: valeur("etage"), delai: valeur("delai"),
        description: valeur("description"), nom: valeur("nom"), telephone: valeur("telephone"), email: valeur("email"), creneau: valeur("creneau"),
        page: location.pathname, date: new Date().toISOString() };
      envoi.disabled = true; envoi.textContent = "Envoi en cours…";
      try {
        if (!valeur("site_web")) await notifyArtisan(d);   // champ piège rempli : un robot, rien n'est envoyé
      } catch (err) {
        console.warn(err);
        message.textContent = "La demande n'est pas partie. Réessayez, ou appelez le " + SITE.telephone + ".";
        message.hidden = false; envoi.disabled = false; envoi.textContent = "Envoyer ma demande";
        return;
      }
      const confirmation = form.parentElement.querySelector(".confirmation");
      confirmation.querySelector(".confirmation-creneau").textContent = d.creneau ? d.creneau.toLowerCase() : "";
      form.hidden = true; confirmation.hidden = false;
      confirmation.focus();
    });
  });
}

/* ---------- enteteDefile ----------
   L'en-tête reste en haut de l'écran : il s'efface quand on descend la page et revient dès qu'on remonte.
   Une ombre légère apparaît dès que la page a défilé. */
function enteteDefile() {
  const entete = document.querySelector(".entete");
  if (!entete) return;
  let avant = scrollY, attente = false;
  const maj = () => {
    attente = false;
    const y = scrollY, ecart = y - avant;
    entete.classList.toggle("defile", y > 8);
    const occupe = document.documentElement.classList.contains("menu-ouvert") || entete.contains(document.activeElement);
    if (y < 160 || ecart < -6 || occupe) entete.classList.remove("cachee");
    else if (ecart > 6) entete.classList.add("cachee");
    if (Math.abs(ecart) > 6) avant = y;
  };
  addEventListener("scroll", () => { if (!attente) { attente = true; requestAnimationFrame(maj); } }, { passive: true });
  maj();
}

/* ---------- apparitions ----------
   Titres, cartes et blocs montent doucement en se dévoilant, une seule fois, quand ils arrivent à l'écran.
   Une liste fait un seul effet, en cascade de 70 ms. Rien n'est caché : sans JavaScript ou avec « moins de mouvement »,
   tout est visible d'emblée. Ce qui est déjà à l'écran au chargement, et ce qu'on a dépassé, s'affiche tout de suite.
   Le formulaire de devis n'est jamais animé. */
function apparitions() {
  if (!anime || !("IntersectionObserver" in window)) return;
  const listes = ".cartes-services, .realisations, .realisations-page, .avis-liste, .avis-page, .deroule, .formules, .comprend, .chiffres, .preuves-liste, .zones-groupes, .tarifs";
  const blocs = ".tete-section, .section h2, .tete-page h1, .tete-page .chapo, .aa, .chantier-media, .chantier-texte p, .faq, .plan-grand, .plan-petit, .pros, .devis-texte, .bandeau-appel .conteneur > div, .texte-long > *";
  const dehors = (el) => el.closest(".hero, .devis-boite, .panneau, .entete") !== null;
  const groupes = [];
  document.querySelectorAll(listes).forEach((liste) => {
    if (dehors(liste) || liste.getBoundingClientRect().top < innerHeight) return;
    [...liste.children].forEach((enfant, i) => {
      enfant.classList.add("a-reveler");
      enfant.style.setProperty("--delai", Math.min(i, 6) * 70 + "ms");
    });
    groupes.push(liste);
  });
  document.querySelectorAll(blocs).forEach((el) => {
    if (dehors(el) || el.closest(".a-reveler") || el.querySelector(".a-reveler") || el.getBoundingClientRect().top < innerHeight) return;
    el.classList.add("a-reveler");
    groupes.push(el);
  });
  const montrer = (cible) => {
    voir.unobserve(cible);
    (cible.classList.contains("a-reveler") ? [cible] : [...cible.children]).forEach((x) => x.classList.add("revele"));
  };
  const voir = new IntersectionObserver((entrees) => entrees.forEach((e) => { if (e.isIntersecting) montrer(e.target); }),
    { rootMargin: "0px 0px -8% 0px", threshold: 0.12 });
  groupes.forEach((g) => voir.observe(g));
  // sécurité : ce qu'on a dépassé (lien vers #devis, défilement rapide) ou le bas de page s'affichent aussitôt
  let attente = false;
  addEventListener("scroll", () => {
    if (attente) return;
    attente = true;
    requestAnimationFrame(() => {
      attente = false;
      const bas = innerHeight + scrollY >= document.documentElement.scrollHeight - 4;
      groupes.forEach((g) => { if (bas || g.getBoundingClientRect().bottom < 0) montrer(g); });
    });
  }, { passive: true });
}

/* ---------- indiceAvantApres ----------
   Quand le comparateur arrive à l'écran, le curseur esquisse un aller-retour pour montrer qu'il se déplace.
   Une seule fois, et pas si le visiteur l'a déjà touché. */
function indiceAvantApres() {
  if (!anime || !("IntersectionObserver" in window)) return;
  document.querySelectorAll(".aa-cadre").forEach((cadre) => {
    const curseur = cadre.querySelector("input[type=range]");
    let touche = false;
    curseur.addEventListener("input", () => { touche = true; }, { once: true });
    const voir = new IntersectionObserver((entrees) => {
      if (!entrees[0].isIntersecting) return;
      voir.disconnect();
      setTimeout(() => {
        if (touche) return;
        const debut = performance.now();
        (function pas(t) {
          if (touche) return;
          const k = Math.min(1, (t - debut) / 1400);
          const v = 50 - 14 * Math.sin(k * Math.PI) * (1 - k * 0.3);   // vers la gauche puis retour au milieu
          curseur.value = k < 1 ? v : 50;
          cadre.style.setProperty("--pos", curseur.value + "%");
          if (k < 1) requestAnimationFrame(pas);
        })(debut);
      }, 400);
    }, { threshold: 0.6 });
    voir.observe(cadre);
  });
}

/* ---------- Lancement ---------- */
menuMobile();
enteteDefile();
apparitions();
compteurs();
rails();
avantApres();
indiceAvantApres();
devis();


/* ---------- signature : barre d'appel intelligente (commune aux sites d'Abdel Ben) ----------
   La barre « Appeler / Devis » du bas n'apparaît que quand aucun bouton d'appel ou de devis n'est visible
   (haut de page, en-tête, formulaire, pied de page). Sans JavaScript, elle reste affichée. */
(function () {
  const barre = document.querySelector(".barre-appel");
  if (!barre) return;
  document.documentElement.classList.add("sig");
  const cibles = [...document.querySelectorAll('a.bouton[href^="tel:"], a.bouton[href*="devis"], a.bouton[href*="contact"], form, .pied')]
    .filter((el) => !el.closest(".barre-appel, .panneau"));
  if (!("IntersectionObserver" in window) || !cibles.length) { barre.classList.add("barre-visible"); return; }
  const visibles = new Set();
  const voir = new IntersectionObserver((entrees) => {
    entrees.forEach((e) => (e.isIntersecting ? visibles.add(e.target) : visibles.delete(e.target)));
    barre.classList.toggle("barre-visible", visibles.size === 0);
  }, { rootMargin: "0px 0px -84px 0px" });
  cibles.forEach((c) => voir.observe(c));
})();
