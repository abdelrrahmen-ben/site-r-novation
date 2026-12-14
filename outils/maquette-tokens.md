# Réglages tirés de la maquette (Claude Design, 14/12/2026)
Couleurs : chaux #F5F5F2 (fond) · pierre #E3E0D8 (cartes, avis) · pierre foncée #D1CDC3 (photo carte) · bleu lin #D5E1E8 · vert sapin #1F4A3C (marque, survol #163A2F) · jaune signal #F2C318 (appel, survol #DDB000, jamais sur fond clair en texte) · ardoise #222C33 (texte, pros, pied) · zinc #505B61 (secondaire) · filet #858D91 (bord des champs) · joint #CDD0CB (séparateurs) · trait pierre #BDB8AD · trait pied #3C4850 · rivière #8FB0BF.
Polices : titres Barlow Semi Condensed 700 (600 pour la grande citation), texte Source Sans 3 400/600/700. Repli Arial Narrow puis system-ui.
Tailles tél. / ord. : h1 34/56 (1,02-1,05) · h2 27/40 (1,08-1,1) · h3 21/24-26 · chiffres 32-34/48 · chapô 17/19 · texte 16/17 (1,5-1,55) · secondaire 14-15/15-16 · bouton 16-17/18 · mentions 13/14.
Espaces : 4, 8, 12, 16, 20, 24, 32-36, 40, 56, 72-88. Marge latérale 20 px (tél.) / 40 px (ord.), largeur max 1200 px.
Rayons : 3 (barre de progression), 6 (filet noir, étiquettes), 8 (champs, boutons d'en-tête), 10 (boutons, photos), 12-14 (cartes), 16 (formule mise en avant). Pas de pilule.
Ombres (ardoise) : étiquette 0 8px 20px -10px .35 · barre 0 -8px 20px -14px .4 · formulaire 0 18px 40px -28px .5 · poignée 0 6px 18px -6px .45. Jamais sur les cartes.
Boutons : appel 56 px (tél. 54, barre 52) jaune + texte ardoise ; devis vert + blanc ; contour 46 px (en-tête) bord #D5E1E8.
Mouvement : arrivée du hero translateY 14 px + opacité, 600 ms cubic-bezier(.2,.7,.2,1), +120 ms boutons · halo jaune 4 s en boucle après 2 s · compteurs 1,4 s ease-out cubique · survol carte -2 px 180 ms (souris seulement) · appui scale(.97) 120 ms · avant/après sans inertie · reduced-motion : tout coupé. 3 animations max, rien au défilement.
Mise en page tél. : services, réalisations et avis en rail horizontal (cartes 272 / 220-290 / 300 px) avec compteur « 1 / 6 » ; barre d'appel fixe en bas (appel 1,5 fr + Devis 1 fr) ; en-tête avec bouton « Menu ».

Changement client (14/12/2026) : vert sapin → anthracite #2E2A27 (survol #1C1917), jaune signal → cuivre #D8915F (survol #C9804E). Variables --marque et --cuivre.
Mouvement ajouté à la demande du client (14/12/2026) : en-tête qui s'efface et revient, soulignement de navigation, reflet et sonnerie au survol des boutons, flèche des liens, zoom doux des photos, apparitions au défilement (une fois, cascade 70 ms), menu en cascade, transition de page, indice du curseur avant/après. Formulaire jamais animé à l'apparition.
Changement client (14/12/2026, 2) : site tout clair. Fonds : chaux #F7F4EE, pierre #ECE5DA, sable #F1E4D1, blanc (en-tête). Accent texte #8E4B22, appel cuivre #D8915F, texte #2A2420, secondaire #5E5650.
Palette finale (14/12/2026) : 21 « Ciel et abricot » ; voir outils/NOTES.md.
