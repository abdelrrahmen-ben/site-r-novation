"""Textes longs du site Atelier Garnier Rénovation (démonstration).

Repris de la maquette quand elle les donne (accueil, page salle de bains, devis) ; écrits dans le même ton ailleurs.
Prix et durées : indicatifs, marqués comme tels. Rien de local n'est inventé (pas de chantier réel, pas d'avis réel).
Jetons remplis depuis SITE (site.js) : {annees}, {chantiers}, {note}, {avis}, {rayon}, {tel}, {email}, {siret}, {decennale}.
"""

HERO = {
    "h1": "Rénovation intérieure à Lyon, menée par une seule équipe.",
    "chapo": "Salle de bains, cuisine, peinture, sols, électricité, cloisons : nous coordonnons tout le chantier, avec un chef de chantier unique et un devis détaillé poste par poste.",
    "sous_boutons": "Visite sur place sous 7 jours · réponse le jour même en semaine",
    "photo": "Photo : séjour rénové, parquet chêne",
    "etiquette": ("T3 complet, Lyon 3e", "68 m² · 9 semaines · cuisine ouverte"),
}

PREUVES = [
    "Devis détaillé poste par poste, remis sous 5 jours ouvrés",
    "Parties communes protégées, chantier nettoyé chaque soir",
    "Assurance décennale : {decennale}",
]

ETAPES = [
    ("Visite et mesures", "Sur place, 45 min à 1 h, gratuite et sans engagement."),
    ("Devis détaillé", "Chaque poste chiffré séparément, sous 5 jours ouvrés."),
    ("Planning et finitions", "Date de début fixée, carrelages et peintures choisis sur échantillons."),
    ("Travaux suivis", "Un point photo par SMS chaque vendredi, avec votre chef de chantier."),
    ("Réception", "Visite ensemble, réserves notées et levées, procès-verbal signé."),
]

AVANT_APRES = {
    "titre": "Une salle de bains de 1994, refaite en 12 jours",
    "texte": "Faites glisser le curseur. La baignoire a laissé place à une douche de plain-pied de 120 cm, le carrelage rose à une faïence gris bleuté, le vieux meuble à un plan en chêne suspendu.",
    "legende": "Salle de bains, Lyon 7e · 5,5 m² · 12 jours de travaux",
    "note": "Baignoire remplacée par une douche de plain-pied, faïence refaite, meuble suspendu en chêne. Illustration à remplacer par vos photos avant/après.",
}

# Réalisations : (photo, titre, détails, format de la photo, service lié). Exemples de la maquette, fictifs.
REALISATIONS = [
    ("Photo : douche, Lyon 6e", "Salle de bains, Lyon 6e", "6 m² · 3 semaines · douche de 140 cm", "portrait", "salle-de-bains"),
    ("Photo : cuisine ouverte", "Cuisine ouverte sur séjour, Villeurbanne", "Cloison abattue, 14 m² · 4 semaines", "paysage", "cuisine"),
    ("Photo : parquet et peinture", "Parquet et peinture, Caluire-et-Cuire", "45 m² · 8 jours", "large", "peinture-sols"),
    ("Photo : T3, Lyon 3e", "T3 complet, Lyon 3e", "68 m² · 9 semaines · électricité, cloisons, cuisine, salle d'eau, sols", "carre", "renovation-complete"),
    ("Photo : tableau électrique, Lyon 4e", "Électricité refaite, Lyon 4e", "Appartement occupé · 2 semaines · tableau et prises", "paysage", "electricite"),
    ("Photo : chambre créée, Villeurbanne", "Chambre créée dans un séjour, Villeurbanne", "Cloison isolée, porte, électricité · 6 jours", "portrait", "cloisons"),
    ("Photo : salle d'eau, Bron", "Salle d'eau sous combles, Bron", "4 m² · 2 semaines · douche à l'italienne", "paysage", "salle-de-bains"),
    ("Photo : cuisine, Écully", "Cuisine en U, Écully", "11 m² · 3 semaines · pose cuisiniste", "large", "cuisine"),
]

# Avis : tous fictifs (démonstration), marqués « avis fictif » sur chaque carte.
AVIS = [
    ("Cuisine et salon ouverts en quatre semaines, comme prévu. Le point du vendredi nous a évité de passer tous les soirs sur place.", "Claire M.", "Villeurbanne", "cuisine"),
    ("Devis clair, ligne par ligne. Aucune surprise sur la facture finale.", "Karim B.", "Lyon 8e", "salle de bains"),
    ("Électricité refaite dans un appartement occupé : poussière contenue, pièce par pièce.", "Hélène et Marc R.", "Lyon 4e", "électricité"),
    ("Parquet poncé et peintures refaites en une semaine pendant nos vacances. Clés rendues, tout était propre.", "Sophie L.", "Caluire-et-Cuire", "peinture et sols"),
    ("Le syndic a reçu le courrier pour la colonne d'eau sans que j'aie à m'en occuper.", "Thomas D.", "Lyon 3e", "salle de bains"),
    ("Une chambre de plus sans déménager : cloison posée et isolée en six jours.", "Nadia et Paul G.", "Bron", "cloisons"),
]

PROS = {
    "titre": "Professionnels et syndics",
    "texte": "Parties communes, remise en état entre deux locataires, reprise après dégât des eaux. Devis sous 48 h ouvrées, facturation au syndic ou à l'agence.",
    "details": [
        ("Parties communes", "Cages d'escalier, halls, paliers : peinture, sols, éclairage, en site occupé et en horaires adaptés."),
        ("Entre deux locataires", "Remise en état rapide d'un logement vide : peinture, sols, petite plomberie et électricité, état des lieux facilité."),
        ("Après dégât des eaux", "Recherche de la cause avec votre plombier, séchage, puis reprise des plafonds, murs et sols. Devis détaillé pour l'assurance."),
        ("Facturation", "Au syndic, à l'agence ou au propriétaire, avec le procès-verbal de réception et les photos du chantier."),
    ],
}

DEVIS_INTRO = "Type de projet, détails, coordonnées : 2 minutes. Nous vous rappelons sous 24 h ouvrées pour fixer la visite."

# Pages services : un dictionnaire par id de SITE.services.
# prix / duree : (libellé, valeur, précision). comprend : (titre, texte). formules : (étiquette, nom, prix, texte), celle du milieu est mise en avant.
SERVICES = {
    "salle-de-bains": {
        "title": "Rénovation de salle de bains à Lyon | Atelier Garnier",
        "description": "Rénovation de salle de bains à Lyon : dépose, plomberie, étanchéité, carrelage. De 8 500 à 18 000 € TTC, 10 à 15 jours. Démonstration.",
        "h1": "Rénovation de salle de bains à Lyon",
        "chapo": "De la dépose de l'ancienne baignoire au dernier joint, une seule équipe s'occupe de tout : plomberie, étanchéité, carrelage, électricité et peinture.",
        "prix": ("Prix indicatif, fournitures comprises", "8 500 à 18 000 € TTC", "pour 4 à 7 m², gamme intermédiaire"),
        "duree": ("Durée des travaux", "10 à 15 jours", "ouvrés, selon la surface"),
        "bouton": "Demander un devis salle de bains",
        "photo": "Photo : salle de bains terminée",
        "comprend": [
            ("Dépose et évacuation", "Ancienne faïence, baignoire, meuble, gravats en déchèterie."),
            ("Plomberie et évacuations", "Alimentations en multicouche, pente d'évacuation contrôlée."),
            ("Étanchéité sous carrelage", "Système d'étanchéité liquide au sol et sur les murs de douche."),
            ("Électricité aux normes", "Volumes de sécurité NF C 15-100, éclairage, sèche-serviettes."),
            ("Carrelage et faïence", "Pose droite, décalée ou en chevrons, joints époxy dans la douche."),
            ("Meuble, sanitaires, robinetterie", "Fournis par nous ou par vous : la pose est la même."),
            ("Plafond et peinture", "Peinture spéciale pièces humides, ventilation vérifiée."),
        ],
        "formules_titre": "Trois façons de refaire votre salle de bains",
        "formules": [
            ("", "Rafraîchissement", "4 500 à 7 000 € TTC", "Même disposition : faïence, meuble vasque, robinetterie, peinture. Environ 1 semaine."),
            ("La demande la plus fréquente", "Rénovation complète", "8 500 à 14 000 € TTC", "Tout est déposé et refait, réseaux compris. Douche ou baignoire, au choix. 10 à 15 jours."),
            ("", "Douche de plain-pied, accessibilité", "9 500 à 18 000 € TTC", "Douche sans ressaut, barres d'appui, sol antidérapant. Des aides publiques existent selon vos revenus (MaPrimeAdapt')."),
        ],
        "chantier": ("Avant, après", "Appartement des années 1990, Lyon 7e. Douche de 120 cm à la place de la baignoire, faïence gris bleuté, plan en chêne suspendu.", "Voir d'autres salles de bains"),
        "faq": [
            ("Combien de temps sans salle de bains ?", "Comptez 10 à 15 jours ouvrés. Si les WC sont dans la même pièce, nous les remettons en service chaque soir quand c'est possible."),
            ("Qui prévient la copropriété ?", "Nous préparons le courrier au syndic quand les travaux touchent une colonne commune, et protégeons l'ascenseur et les paliers."),
            ("Quel délai avant de commencer ?", "En général 4 à 6 semaines après signature, le temps de recevoir carrelage et sanitaires."),
            ("Puis-je fournir mon carrelage et mes sanitaires ?", "Oui. Le devis distingue alors la pose seule, et nous vérifions les références avant commande."),
        ],
        "appel": ("Parlez-nous de votre salle de bains", "Joignez deux ou trois photos : nous pourrons déjà vous donner une première fourchette."),
    },
    "cuisine": {
        "title": "Rénovation de cuisine à Lyon | Atelier Garnier",
        "description": "Rénovation de cuisine à Lyon : réseaux, crédence, sol, pose de votre cuisine. De 6 000 à 15 000 € TTC hors meubles. Démonstration.",
        "h1": "Rénovation de cuisine à Lyon",
        "chapo": "Démolition, arrivées d'eau et d'électricité, sol, crédence, puis pose de votre cuisine ou de celle de votre cuisiniste. Toute la cuisine est suivie par la même équipe.",
        "prix": ("Prix indicatif, hors meubles", "6 000 à 15 000 € TTC", "pour 8 à 14 m², gamme intermédiaire"),
        "duree": ("Durée des travaux", "2 à 4 semaines", "selon les réseaux à déplacer"),
        "bouton": "Demander un devis cuisine",
        "photo": "Photo : cuisine terminée",
        "comprend": [
            ("Dépose et protection", "Ancienne cuisine démontée, sols et passages protégés, gravats évacués."),
            ("Plomberie", "Arrivées et évacuations déplacées pour l'évier, le lave-vaisselle et l'îlot."),
            ("Électricité", "Circuits spécialisés pour la plaque, le four et le lave-vaisselle, prises du plan de travail."),
            ("Cloisons", "Ouverture sur le séjour après vérification du mur porteur par un bureau d'études."),
            ("Sol et murs", "Carrelage ou sol souple, enduits, peinture lessivable."),
            ("Pose des meubles", "Votre cuisine, ou celle de votre cuisiniste, montée et ajustée au millimètre."),
            ("Crédence et finitions", "Faïence, verre ou stratifié, joints silicone, plinthes."),
        ],
        "formules_titre": "Trois façons de refaire votre cuisine",
        "formules": [
            ("", "Pose seule", "1 500 à 3 500 € TTC", "Vos meubles et votre plan de travail posés, raccordements compris. 2 à 4 jours."),
            ("La demande la plus fréquente", "Cuisine refaite", "6 000 à 10 000 € TTC", "Réseaux, sol, crédence, peinture et pose. Hors meubles. 2 à 3 semaines."),
            ("", "Cuisine ouverte", "9 000 à 15 000 € TTC", "Cloison ouverte, poutre si besoin, sol continu avec le séjour. Hors meubles. 3 à 4 semaines."),
        ],
        "chantier": ("Chantier type", "Cuisine ouverte sur séjour à Villeurbanne : cloison abattue, sol continu, 14 m² en 4 semaines (exemple fictif).", "Voir d'autres cuisines"),
        "faq": [
            ("Posez-vous une cuisine achetée ailleurs ?", "Oui. Nous posons les cuisines de grandes enseignes comme celles des cuisinistes, après avoir vérifié le plan."),
            ("Peut-on ouvrir la cuisine sur le séjour ?", "Souvent. Si le mur est porteur, un bureau d'études calcule la poutre et nous déposons la demande à la copropriété."),
            ("Combien de temps sans cuisine ?", "Comptez 2 à 4 semaines. Nous pouvons installer un point d'eau provisoire."),
            ("Le devis comprend-il l'électroménager ?", "Non, sauf si vous le demandez. Nous le raccordons et le mettons en service."),
        ],
        "appel": ("Parlez-nous de votre cuisine", "Envoyez le plan de votre cuisiniste ou quelques photos : nous pourrons déjà vous donner une première fourchette."),
    },
    "peinture-sols": {
        "title": "Peinture et sols à Lyon | Atelier Garnier",
        "description": "Peinture et sols à Lyon : enduits, peinture, parquet, carrelage, sols souples. De 35 à 70 € TTC le m², prix indicatifs. Démonstration.",
        "h1": "Peinture et sols à Lyon",
        "chapo": "Murs rebouchés et enduits, peintures choisies sur échantillons, parquet, carrelage ou sol souple : des pièces nettes, livrées propres.",
        "prix": ("Prix indicatif, fournitures comprises", "35 à 70 € TTC le m²", "selon l'état des murs et le revêtement"),
        "duree": ("Durée des travaux", "3 à 10 jours", "pour un appartement de 40 à 70 m²"),
        "bouton": "Demander un devis peinture ou sols",
        "photo": "Photo : séjour repeint, parquet chêne",
        "comprend": [
            ("Protection", "Meubles regroupés et bâchés, sols et menuiseries protégés."),
            ("Préparation des murs", "Rebouchage, bandes, enduit de lissage, ponçage."),
            ("Peinture", "Deux couches, mat ou velours, teintes testées sur place."),
            ("Parquet", "Pose flottante ou collée, ponçage et vitrification d'un parquet ancien."),
            ("Carrelage", "Sol ou mur, ragréage si besoin, plinthes assorties."),
            ("Sols souples", "Vinyle en lames ou en rouleau, adapté aux pièces humides."),
            ("Nettoyage", "Chantier aspiré chaque soir, pièces rendues propres."),
        ],
        "formules_titre": "Trois façons de rafraîchir vos pièces",
        "formules": [
            ("", "Peinture seule", "35 à 45 € TTC le m²", "Murs et plafonds en bon état : préparation légère et deux couches."),
            ("La demande la plus fréquente", "Peinture et sol", "50 à 65 € TTC le m²", "Murs enduits et repeints, nouveau sol posé, plinthes changées."),
            ("", "Parquet ancien rénové", "40 à 70 € TTC le m²", "Ponçage, réparations, vitrification ou huile. 2 à 5 jours."),
        ],
        "chantier": ("Chantier type", "Parquet et peinture à Caluire-et-Cuire : 45 m² en 8 jours, pendant les vacances des propriétaires (exemple fictif).", "Voir d'autres chantiers"),
        "faq": [
            ("Faut-il vider les pièces ?", "Non. Nous regroupons et protégeons les meubles. Pour un parquet, la pièce doit être vide quelques jours."),
            ("Pouvez-vous travailler pendant nos vacances ?", "Oui, c'est fréquent. Vous nous confiez les clés et recevez un point photo chaque vendredi."),
            ("Quelle peinture utilisez-vous ?", "Des peintures à faible émission (étiquette A+), lessivables dans les pièces de passage."),
            ("Un parquet ancien peut-il être sauvé ?", "Souvent. Nous le vérifions lors de la visite : ponçage, lames remplacées, puis finition."),
        ],
        "appel": ("Parlez-nous de vos pièces", "Indiquez la surface et joignez quelques photos : nous pourrons déjà vous donner une première fourchette."),
    },
    "electricite": {
        "title": "Électricité et mise aux normes à Lyon | Atelier Garnier",
        "description": "Électricité à Lyon : mise aux normes NF C 15-100, tableau, prises, éclairage. De 4 500 à 9 000 € TTC pour un T3. Démonstration.",
        "h1": "Électricité et mise aux normes à Lyon",
        "chapo": "Tableau, circuits, prises et éclairage refaits selon la norme NF C 15-100, pièce par pièce, même dans un logement occupé.",
        "prix": ("Prix indicatif pour un T3", "4 500 à 9 000 € TTC", "selon l'état de l'installation"),
        "duree": ("Durée des travaux", "1 à 3 semaines", "pièce par pièce si vous restez"),
        "bouton": "Demander un devis électricité",
        "photo": "Photo : tableau électrique neuf",
        "comprend": [
            ("Diagnostic", "Visite de l'installation, points dangereux signalés par écrit."),
            ("Tableau", "Tableau neuf, disjoncteurs différentiels, repérage des circuits."),
            ("Mise à la terre", "Liaison équipotentielle et prise de terre vérifiées."),
            ("Circuits et prises", "Nombre de prises et de circuits conforme à la norme, pièce par pièce."),
            ("Éclairage", "Points lumineux, interrupteurs, variateurs, éclairage du plan de travail."),
            ("Saignées et rebouchage", "Saignées propres, rebouchées et prêtes à peindre."),
            ("Attestation", "Visite de conformité Consuel quand elle est obligatoire."),
        ],
        "formules_titre": "Trois façons de refaire votre électricité",
        "formules": [
            ("", "Mise en sécurité", "1 200 à 2 500 € TTC", "Tableau, différentiels et terre : l'essentiel pour supprimer les dangers. 2 à 3 jours."),
            ("La demande la plus fréquente", "Rénovation complète", "4 500 à 9 000 € TTC", "Toute l'installation refaite aux normes pour un T3, rebouchage compris. 1 à 3 semaines."),
            ("", "Pièce par pièce", "800 à 2 000 € TTC la pièce", "Cuisine ou salle de bains refaite au moment des travaux de la pièce."),
        ],
        "chantier": ("Chantier type", "Électricité refaite dans un appartement occupé à Lyon 4e : poussière contenue, une pièce à la fois (exemple fictif).", "Voir d'autres chantiers"),
        "faq": [
            ("Peut-on rester dans le logement ?", "Oui. Nous travaillons pièce par pièce et rétablissons le courant chaque soir."),
            ("Faut-il refaire toute l'installation ?", "Pas toujours. La visite permet de distinguer ce qui est dangereux de ce qui peut attendre."),
            ("Fournissez-vous une attestation ?", "Oui, et nous organisons la visite du Consuel quand elle est obligatoire."),
            ("Y a-t-il beaucoup de poussière ?", "Les saignées en font. Nous isolons la pièce et aspirons à la source."),
        ],
        "appel": ("Parlez-nous de votre installation", "Une photo de votre tableau électrique suffit pour une première idée."),
    },
    "cloisons": {
        "title": "Cloisons et plâtrerie à Lyon | Atelier Garnier",
        "description": "Cloisons et plâtrerie à Lyon : ouvrir une cuisine, créer une chambre, faux plafonds, isolation phonique. 55 à 95 € TTC le m². Démonstration.",
        "h1": "Cloisons et plâtrerie à Lyon",
        "chapo": "Ouvrir une cuisine, créer une chambre, baisser un plafond ou isoler du bruit : nous redessinons vos pièces sans gros œuvre inutile.",
        "prix": ("Prix indicatif, fournitures comprises", "55 à 95 € TTC le m²", "cloison isolée, bandes et enduit compris"),
        "duree": ("Durée des travaux", "3 à 8 jours", "selon le nombre de pièces"),
        "bouton": "Demander un devis cloisons",
        "photo": "Photo : nouvelle chambre, cloison isolée",
        "comprend": [
            ("Plan et vérifications", "Murs porteurs repérés, plan validé avec vous avant de commencer."),
            ("Démolition", "Cloisons déposées, gravats évacués, sols protégés."),
            ("Cloisons neuves", "Plaques de plâtre sur ossature, isolant phonique dans la cloison."),
            ("Faux plafonds", "Plafonds suspendus, spots encastrés, trappes de visite."),
            ("Portes", "Blocs-portes posés, coulissants à galandage possibles."),
            ("Électricité", "Prises et interrupteurs déplacés ou ajoutés dans les nouvelles cloisons."),
            ("Finitions", "Bandes, enduit, ponçage : murs prêts à peindre."),
        ],
        "formules_titre": "Trois façons de redessiner vos pièces",
        "formules": [
            ("", "Ouvrir une pièce", "1 500 à 4 000 € TTC", "Cloison non porteuse déposée, sol et plafond raccordés. 2 à 4 jours."),
            ("La demande la plus fréquente", "Créer une chambre", "3 000 à 6 000 € TTC", "Cloison isolée, porte, prises et éclairage. 5 à 8 jours."),
            ("", "Isolation phonique", "55 à 95 € TTC le m²", "Doublage d'un mur mitoyen ou faux plafond acoustique."),
        ],
        "chantier": ("Chantier type", "Chambre créée dans un séjour à Villeurbanne : cloison isolée, porte et électricité en 6 jours (exemple fictif).", "Voir d'autres chantiers"),
        "faq": [
            ("Comment savoir si un mur est porteur ?", "Nous le vérifions lors de la visite. En cas de doute, un bureau d'études tranche avant tout travaux."),
            ("Une cloison isole-t-elle vraiment du bruit ?", "Avec un isolant dans l'ossature et des plaques adaptées, la différence s'entend nettement."),
            ("Faut-il l'accord de la copropriété ?", "Pas pour une cloison intérieure non porteuse. Oui dès que la structure est touchée."),
            ("Pouvez-vous déplacer une porte ?", "Oui, avec le rebouchage et les finitions des deux côtés."),
        ],
        "appel": ("Parlez-nous de votre projet", "Un plan ou une photo de la pièce suffit pour une première fourchette."),
    },
    "renovation-complete": {
        "title": "Rénovation complète d'appartement à Lyon | Atelier Garnier",
        "description": "Rénovation complète d'appartement ou de maison à Lyon : tous corps d'état, un planning, un interlocuteur. 800 à 1 400 € TTC le m². Démonstration.",
        "h1": "Rénovation complète d'appartement à Lyon",
        "chapo": "Tous les corps d'état sont coordonnés sur un seul planning, avec un chef de chantier qui vous tient au courant. Vous retrouvez un logement fini.",
        "prix": ("Prix indicatif, fournitures comprises", "800 à 1 400 € TTC le m²", "selon l'état et les finitions"),
        "duree": ("Durée des travaux", "6 à 12 semaines", "pour un T2 à un T4"),
        "bouton": "Demander un devis rénovation complète",
        "photo": "Photo : appartement rénové",
        "comprend": [
            ("Relevé et plan", "Mesures, plan de l'existant et du projet, choix validés ensemble."),
            ("Démolition", "Dépose, évacuation, protection des parties communes."),
            ("Réseaux", "Plomberie et électricité refaites aux normes."),
            ("Cloisons et plafonds", "Nouvelle distribution, isolation phonique."),
            ("Pièces d'eau", "Salle de bains et cuisine refaites de bout en bout."),
            ("Sols et peinture", "Revêtements, enduits, peintures, menuiseries intérieures."),
            ("Réception", "Visite ensemble, réserves levées, dossier des ouvrages remis."),
        ],
        "formules_titre": "Trois façons de rénover votre logement",
        "formules": [
            ("", "Rafraîchissement", "350 à 600 € TTC le m²", "Peinture, sols, électricité mise en sécurité. Même distribution."),
            ("La demande la plus fréquente", "Rénovation complète", "800 à 1 100 € TTC le m²", "Tout est refait, réseaux compris, cuisine et salle de bains incluses."),
            ("", "Rénovation et redistribution", "1 000 à 1 400 € TTC le m²", "Nouvelle distribution des pièces, cuisine ouverte, chambre en plus."),
        ],
        "chantier": ("Chantier type", "T3 complet à Lyon 3e : 68 m² en 9 semaines, électricité, cloisons, cuisine, salle d'eau et sols (exemple fictif).", "Voir d'autres rénovations"),
        "faq": [
            ("Qui coordonne les artisans ?", "Un chef de chantier unique, votre seul interlocuteur du premier jour à la réception."),
            ("Comment suivre le chantier à distance ?", "Un point photo par SMS chaque vendredi, et une visite ensemble à chaque étape clé."),
            ("Le prix peut-il changer en cours de route ?", "Seulement si vous modifiez le projet ou si une surprise cachée apparaît : chaque avenant est chiffré et signé avant."),
            ("Faut-il déménager pendant les travaux ?", "Pour une rénovation complète, c'est préférable. Pour un rafraîchissement, vous pouvez souvent rester."),
        ],
        "appel": ("Parlez-nous de votre logement", "Le plan et quelques photos suffisent pour une première fourchette."),
    },
}

# ---------- Mentions légales ----------
MENTIONS = [
    ("Éditeur", ["Atelier Garnier Rénovation, 12 rue des Tanneurs, 69007 Lyon (adresse fictive). Téléphone : {tel} (numéro fictif). E-mail : {email}. SIRET {siret}. Forme juridique, immatriculation (RNE ou RCS) et numéro de TVA intracommunautaire : [À COMPLÉTER]. Responsable de la publication : [À COMPLÉTER : prénom et nom]. Site de démonstration : l'entreprise, les chiffres et les avis sont fictifs."]),
    ("Hébergeur", ["Cloudflare, Inc. (service Cloudflare Pages), 101 Townsend Street, San Francisco, CA 94107, États-Unis. Téléphone : +1 650 319 8930."]),
    ("Assurance et médiation", ["Assurance décennale : {decennale}. Médiateur de la consommation : [À COMPLÉTER : nom, adresse postale et site internet]. Aucune assurance ni aucun médiateur n'est cité ici tant qu'il n'est pas réel."]),
    ("Illustrations et polices", ["Photos d'illustration : Unsplash (licence Unsplash), servies depuis ce site ; ce ne sont pas des chantiers de l'entreprise. Dessins avant/après et carte : maquette du site. Polices Barlow Semi Condensed et Source Sans 3 : licence SIL Open Font License, servies depuis ce site."]),
    ("Données personnelles", ["Voir la politique de confidentialité et la page sur les cookies."]),
]

CONFIDENTIALITE = [
    ("Responsable du traitement", ["Atelier Garnier Rénovation, 12 rue des Tanneurs, 69007 Lyon, {email}. Site de démonstration : l'entreprise est fictive."]),
    ("Données du formulaire de devis", [
        "Nous recevons le type de projet, la commune, et, si vous les donnez, la surface, l'étage, le délai souhaité et la description du projet, puis votre nom, votre téléphone, votre créneau de rappel et, si vous le donnez, votre e-mail. N'y indiquez pas d'informations sur votre santé.",
        "Finalité : vous rappeler, organiser la visite et établir le devis que vous demandez. Base légale : les mesures précontractuelles prises à votre demande (article 6.1.b du RGPD) ; aucune case à cocher n'est donc nécessaire. Vos données ne servent à aucune prospection.",
        "Durée : 12 mois après notre dernier échange si aucun chantier ne suit. Si un chantier suit, pendant la durée du contrat, puis le devis et la facture sont archivés 10 ans, comme l'exige la loi comptable.",
        "Destinataires : Atelier Garnier Rénovation uniquement. Le formulaire transite par un service d'envoi de formulaires : [À COMPLÉTER : nom, pays d'hébergement et contrat de sous-traitance]. Sur ce site de démonstration, rien n'est envoyé. Vos données ne sont ni vendues ni louées."]),
    ("Hébergement et journaux techniques", ["Le site est hébergé par Cloudflare, Inc. (États-Unis). Comme tout hébergeur, Cloudflare enregistre l'adresse IP et le navigateur des visiteurs dans des journaux techniques, pour faire fonctionner et protéger le site. Base légale : notre intérêt légitime à assurer la sécurité du site. Ce transfert hors de l'Union européenne s'appuie sur la certification de Cloudflare, Inc. au cadre de protection des données UE-États-Unis (Data Privacy Framework), reconnu par la décision d'adéquation de la Commission européenne du 10 juillet 2023."]),
    ("Mesure d'audience", ["Nous utilisons Cloudflare Web Analytics, le service de statistiques de notre hébergeur, pour connaître la fréquentation du site et sa vitesse. Il recueille la page consultée, la page de provenance, le type de navigateur et d'appareil, le pays et le temps de chargement. Il ne dépose aucun cookie et n'enregistre rien sur votre appareil : il produit uniquement des statistiques globales. Base légale : notre intérêt légitime à connaître la fréquentation du site. Le script est chargé depuis static.cloudflareinsights.com ; les données sont traitées par Cloudflare, Inc., dans les conditions de transfert décrites ci-dessus. Durée : fixée par Cloudflare, qui ne la publie pas."]),
    ("Cookies", ["Ce site ne dépose aucun cookie et n'utilise aucun traceur nécessitant votre consentement. Les polices et les photos sont servies par le site lui-même ; seul le script de statistiques décrit ci-dessus vient d'un service de Cloudflare, déjà hébergeur du site."]),
    ("Vos droits", ["Vous pouvez accéder à vos données, les corriger, les faire effacer, en limiter l'usage, vous opposer à leur traitement et en demander une copie. Écrivez à {email} : nous répondons sous un mois. Vous pouvez aussi saisir la CNIL (cnil.fr, 3 place de Fontenoy, 75007 Paris)."]),
    ("Sécurité", ["Le site est servi uniquement en HTTPS, avec des en-têtes de sécurité qui limitent les scripts autorisés. En cas de fuite de données, nous prévenons la CNIL sous 72 heures et, si le risque est élevé, les personnes concernées."]),
    ("Mise à jour", ["Politique mise à jour le 17 décembre 2026."]),
]

COOKIES = [
    ("Aucun cookie", ["Ce site ne dépose aucun cookie, ni de mesure d'audience, ni de publicité, ni de réseau social. Les statistiques de visites (Cloudflare Web Analytics) fonctionnent sans cookie et sans rien enregistrer sur votre appareil. Il n'y a donc rien à accepter ni à refuser, et aucun bandeau ne vous le demande."]),
    ("Ressources externes", ["Les polices et les photos sont servies par le site lui-même. Le script de statistiques est chargé depuis static.cloudflareinsights.com, un service de Cloudflare, hébergeur du site (voir la politique de confidentialité). Les liens d'appel n'envoient rien avant que vous les touchiez."]),
    ("Si cela change", ["Si un outil déposant des cookies est ajouté un jour, cette page sera mise à jour et votre accord vous sera demandé avant tout dépôt, avec la possibilité de refuser aussi simplement que d'accepter."]),
]

CGV = [
    ("Objet", ["Les présentes conditions s'appliquent aux travaux de rénovation intérieure réalisés par Atelier Garnier Rénovation chez les particuliers. Site de démonstration : ces conditions sont un modèle à faire relire par un professionnel du droit avant tout usage réel."]),
    ("Visite et devis", ["La visite et le devis sont gratuits. Aucun travail ne commence sans devis écrit, détaillé poste par poste, signé par vous. Le devis est valable trois mois."]),
    ("Prix", ["Les prix sont en euros toutes taxes comprises. Taux de TVA réduit de 10 % pour les logements de plus de deux ans, sous conditions, ou de 5,5 % pour certains travaux d'amélioration énergétique ; 20 % sinon. Les prix affichés sur ce site sont indicatifs et confirmés après visite."]),
    ("Délais", ["La date de début et la durée des travaux sont écrites sur le devis. Tout retard est signalé dès qu'il est connu, avec sa raison."]),
    ("Paiement", ["Acompte de 30 % à la signature, paiements intermédiaires prévus au devis, solde à la réception des travaux. Virement ou chèque. [À COMPLÉTER : moyens de paiement réels]."]),
    ("Droit de rétractation", ["Pour un contrat signé à votre domicile ou à distance, vous disposez de 14 jours à compter de la signature pour vous rétracter, sans avoir à vous justifier, par courrier ou par e-mail. Si vous avez demandé que les travaux commencent avant la fin de ce délai, vous payez la part déjà réalisée. Nous remboursons les sommes versées dans les 14 jours.",
                               "Formulaire de rétractation, à renvoyer à Atelier Garnier Rénovation, 12 rue des Tanneurs, 69007 Lyon, ou à {email} : « Je vous notifie par la présente ma rétractation du contrat portant sur la prestation de services ci-dessous. Commandé le : … Nom du consommateur : … Adresse du consommateur : … Signature (seulement pour un envoi papier) : … Date : … »"]),
    ("Réception et garanties", ["Les travaux sont réceptionnés ensemble, avec un procès-verbal. S'appliquent la garantie de parfait achèvement (un an), la garantie de bon fonctionnement (deux ans) et la garantie décennale pour les ouvrages qui y sont soumis, ainsi que la garantie légale de conformité et la garantie des vices cachés pour les équipements fournis.",
                                "Assurance décennale : {decennale}. Ces références figurent aussi sur chaque devis et chaque facture."]),
    ("Réclamations et litiges", ["Pour toute réclamation, écrivez à {email} ou au 12 rue des Tanneurs, 69007 Lyon ; nous répondons sous 15 jours.",
                                 "Si aucune solution n'est trouvée, vous pouvez recourir gratuitement au médiateur de la consommation : [À COMPLÉTER : nom, adresse postale et site internet du médiateur]. Les présentes conditions sont soumises au droit français."]),
]

# ---------- Photos d'illustration (Unsplash, licence gratuite) ----------
# Clé : texte de la case photo de la maquette. Valeur : (identifiant Unsplash, texte alternatif).
# Photos d'illustration, pas des chantiers de l'entreprise (démonstration).
PHOTOS = {
    "Photo : séjour rénové, parquet chêne": ("photo-1649083048337-4aeb6dda80bb", "Séjour lumineux ouvert sur la cuisine, parquet clair"),
    "Photo : salle de bains": ("photo-1631048499052-e6d9f305d2c0", "Salle de bains rénovée, meuble en bois clair et miroir ovale"),
    "Photo : cuisine": ("photo-1628797285815-453c1d0d21e3", "Cuisine avec îlot en bois et faïence blanche"),
    "Photo : parquet et peinture": ("photo-1630699376289-b62375a35505", "Pièce repeinte en blanc avec un sol neuf"),
    "Photo : tableau électrique": ("photo-1576446470246-499c738d1c8e", "Tableau électrique neuf avec ses disjoncteurs"),
    "Photo : cloison en plâtre": ("photo-1768321914149-5a6428ec2f82", "Ossatures métalliques de nouvelles cloisons en cours de pose"),
    "Photo : appartement rénové": ("photo-1666871525829-a71efce76005", "Séjour rénové avec parquet, canapé et bibliothèque"),
    "Photo : salle de bains terminée": ("photo-1696987007764-7f8b85dd3033", "Salle de bains avec douche à l'italienne et double vasque"),
    "Photo : cuisine terminée": ("photo-1628745277862-bc0b2d68c50c", "Grande cuisine blanche avec îlot et suspensions"),
    "Photo : séjour repeint, parquet chêne": ("photo-1693985120993-e9b203ce7631", "Mur blanc repeint au rouleau"),
    "Photo : tableau électrique neuf": ("photo-1544724569-5f546fd6f2b5", "Rangées de disjoncteurs dans un tableau électrique"),
    "Photo : nouvelle chambre, cloison isolée": ("photo-1630699144867-37acec97df5a", "Pièce vide aux murs blancs, prête à être aménagée"),
    "Photo : douche, Lyon 6e": ("photo-1584622650111-993a426fbf0a", "Douche vitrée et meuble vasque dans une salle de bains blanche"),
    "Photo : cuisine ouverte": ("photo-1484154218962-a197022b5858", "Cuisine blanche ouverte avec tabourets de bar"),
    "Photo : T3, Lyon 3e": ("photo-1697462247996-51fdc8a1fe0a", "Séjour et salle à manger d'un appartement rénové vus d'en haut"),
    "Photo : tableau électrique, Lyon 4e": ("photo-1758101755915-462eddc23f57", "Électricien vérifiant un tableau électrique"),
    "Photo : chambre créée, Villeurbanne": ("photo-1615874959474-d609969a20ed", "Chambre aux murs vert pâle avec plantes et cadres"),
    "Photo : salle d'eau, Bron": ("photo-1771681278369-e2a5480b8c29", "Salle d'eau claire avec miroir rond et plante"),
    "Photo : cuisine, Écully": ("photo-1648475236583-2e25a6cbf3bd", "Cuisine ouverte sur un séjour lumineux"),
}
