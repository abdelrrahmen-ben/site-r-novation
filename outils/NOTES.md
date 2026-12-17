# Notes de construction : Atelier Garnier Rénovation (démo, 14/12/2026)

Choix faits sans question pendant la construction (la solution la plus simple à chaque fois) :

- **Site de démonstration** (réponse du client) : entreprise, adresse, téléphone, SIRET, chiffres et avis marqués fictifs partout, comme dans la maquette.
- **Moteur** : la partie technique du moteur Plomberie Duval est gardée (SITE dans site.js, contenu.py, en-tête HTML, CSP, contrôles, sitemap). Les gabarits de page sont réécrits d'après la maquette, qui ne ressemblait pas au site du plombier (pas d'urgence, pas de blog, pas de pages par commune).
- **Photos** : photos Unsplash sous licence gratuite, choisies sur le site public d'Unsplash et listées dans `contenu.PHOTOS` (texte de la case → photo). Téléchargées une fois dans `images/` par build.py, servies par le site. Ce sont des illustrations, pas des chantiers de l'entreprise : à remplacer par de vraies photos pour un vrai client. Une case sans photo dans `contenu.PHOTOS` redevient la case grise de la maquette.
- **Polices** : Barlow Semi Condensed 600 et 700 reprises de la maquette ; Source Sans 3 (fichier variable 400 à 700) téléchargée une fois depuis fonts.gstatic.com, puis servie par le site.
- **Illustrations** : avant/après et carte de Lyon reprises telles quelles de la maquette (outils/illustrations.py).
- **Pages créées en plus de la maquette** (liens du menu et du pied de page) : services, 6 pages services (gabarit de la page salle de bains), réalisations, zones, tarifs, avis, contact, devis, professionnels, mentions légales, confidentialité, cookies, conditions générales, 404. Textes des 5 autres services écrits dans le ton de la maquette, prix indicatifs.
- **Pas de pages par commune** ni de blog (absents de la maquette).
- **Formulaire** : 3 étapes de la maquette sur une seule page (accueil, contact, devis). Aucun service d'envoi branché (SITE.formulaire.endpoint vide) : rien n'est envoyé, la confirmation le dit.
- **Confirmation** : la phrase de la maquette « Un récapitulatif vient de partir par e-mail » n'est pas reprise, car aucun e-mail n'est envoyé. Remplacée par « Nous vous rappelons sous 24 h ouvrées (créneau choisi : …) ».
- **Photos du formulaire** : le champ est là, mais les fichiers ne partiraient pas avec un envoi en JSON ; à revoir au branchement du service.
- **« Lire la suite »** des avis (téléphone) non repris : les avis sont courts et s'affichent en entier.
- **Image de partage** (images/partage.png) : capture de l'accueil en 1200 × 630.
- **siteWeb vide** : balises canonical commentées, sitemap avec une adresse d'exemple, en attendant l'adresse Vercel.

## Propositions validées par le client (14/12/2026 : « 1 à 4 oui »)
1. Case « J'accepte » retirée (obligatoire) : la base légale est la demande de devis ; une phrase d'information et le lien vers la politique de confidentialité sont sous le bouton d'envoi.
2. Vraies photos d'illustration à la place des cases grises (voir plus haut).
3. Halo jaune du bouton d'appel seulement en haut de l'accueil (plus dans l'en-tête, la barre du téléphone ni les bandeaux).
4. Étoiles des avis aussi sur ordinateur.

## Demande du client (14/12/2026) : couleurs et mouvement
- Palette : vert sapin → anthracite chaud #2E2A27, jaune → cuivre #D8915F (choix du client parmi 4 palettes ; contrastes AA vérifiés). Variables `--marque` et `--cuivre` dans style.css.
- Plus de mouvement, sobre : la règle de la maquette « rien au défilement » est levée à la demande du client. Ajouts : en-tête qui s'efface et revient, soulignement animé du menu, reflet et sonnerie au survol des boutons, flèche des liens, zoom doux des photos, apparitions au défilement, menu en cascade, transition entre pages, indice du curseur avant/après. Le formulaire n'est jamais animé à l'apparition ; « moins de mouvement » coupe tout.
- 14/12/2026 : « je veux pas de couleur foncée », plus de bleu. Site entièrement clair : en-tête blanc, pied de page et bloc pros en pierre (#ECE5DA), bleu clair remplacé par un sable (#F1E4D1) gardé sous le nom --lin, déroulé sur sable. --marque devient un brun cuivré #8E4B22 utilisé seulement en texte (liens, chiffres, étoiles) et en contour (bouton devis blanc à bord brun). Cuivre #D8915F conservé pour le bouton d'appel. Texte en brun très foncé #2A2420 (indispensable pour la lecture). Contrastes AA vérifiés sur 6 pages.
- 14/12/2026 : « pas de blanc ». Plus aucun blanc pur : --blanc devient une crème #F7EFE3 (en-tête, formulaire, champs, cartes claires), fond des pages beige #F1E8DA, pierre #E7DBC9, sable #ECD9BE. Contrastes AA revérifiés.
- 14/12/2026 : palette 21 « Ciel et abricot » choisie (mélange des palettes 11 et 16, comparatif dans captures/palettes.html). Fond beige #F2EEE7, crème #F9F6F1, bleu ciel #D9E6EF (bandeaux), bleu pâle #E7F1F6 (cartes, pied), bouton d'appel abricot #ECB27E (variable --abricot), liens et chiffres bleu #2F5F86. Contrastes AA vérifiés sur 8 pages.


## Signature commune avec abdelben.fr (décembre 2026)
- Texte en Public Sans (polices/public-sans-latin.woff2), titres à empattements propres au métier.
- Petits titres au-dessus des titres de section : `SURTITRES` et `ajouter_surtitres()` dans outils/build.py (ajoutés à la génération, dans `<main>` seulement). Pour en ajouter un : début du titre → petit mot.
- Couleurs d'accompagnement et réglages `--sig-*` dans `:root` de style.css ; bloc « Signature commune » en fin de style.css.
- Barre « Appeler / Devis » du bas : visible seulement quand aucun bouton d'appel ou de devis, formulaire ou pied de page n'est à l'écran (site.js, fin du fichier). Sans JavaScript, elle reste affichée.
- Fondu entre les pages (@view-transition), questions fréquentes animées, mouvement coupé si « réduire les animations ».
- Garnier : titres en Fraunces (graisse --graisse-titre), olive pâle pour le déroulé du chantier, pied de page ardoise.
