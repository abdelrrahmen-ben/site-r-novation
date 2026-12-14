# Notes de construction : Atelier Garnier Rénovation (démo, 14/12/2026)

Choix faits sans question pendant la construction (la solution la plus simple à chaque fois) :

- **Site de démonstration** (réponse du client) : entreprise, adresse, téléphone, SIRET, chiffres et avis marqués fictifs partout, comme dans la maquette.
- **Moteur** : la partie technique du moteur Plomberie Duval est gardée (SITE dans site.js, contenu.py, en-tête HTML, CSP, contrôles, sitemap). Les gabarits de page sont réécrits d'après la maquette, qui ne ressemblait pas au site du plombier (pas d'urgence, pas de blog, pas de pages par commune).
- **Photos** : téléchargement depuis Unsplash refusé par la protection de l'ordinateur → les cases « Photo : … » de la maquette sont gardées telles quelles. À remplacer par de vraies photos.
- **Polices** : Barlow Semi Condensed 600 et 700 reprises de la maquette ; Source Sans 3 (fichier variable 400 à 700) téléchargée une fois depuis fonts.gstatic.com, puis servie par le site.
- **Illustrations** : avant/après et carte de Lyon reprises telles quelles de la maquette (outils/illustrations.py).
- **Pages créées en plus de la maquette** (liens du menu et du pied de page) : services, 6 pages services (gabarit de la page salle de bains), réalisations, zones, tarifs, avis, contact, devis, professionnels, mentions légales, confidentialité, cookies, conditions générales, 404. Textes des 5 autres services écrits dans le ton de la maquette, prix indicatifs.
- **Pas de pages par commune** ni de blog (absents de la maquette).
- **Formulaire** : 3 étapes de la maquette sur une seule page (accueil, contact, devis). Aucun service d'envoi branché (SITE.formulaire.endpoint vide) : rien n'est envoyé, la confirmation le dit.
- **Confirmation** : la phrase de la maquette « Un récapitulatif vient de partir par e-mail » n'est pas reprise, car aucun e-mail n'est envoyé. Remplacée par « Nous vous rappelons sous 24 h ouvrées (créneau choisi : …) ».
- **Case « J'accepte »** de l'étape 3 : gardée comme dans la maquette (voir proposition obligatoire).
- **Photos du formulaire** : le champ est là, mais les fichiers ne partiraient pas avec un envoi en JSON ; à revoir au branchement du service.
- **« Lire la suite »** des avis (téléphone) non repris : les avis sont courts et s'affichent en entier.
- **Image de partage** (images/partage.png) : capture de l'accueil en 1200 × 630.
- **siteWeb vide** : balises canonical commentées, sitemap avec une adresse d'exemple, en attendant l'adresse Vercel.
