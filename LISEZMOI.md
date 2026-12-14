# Atelier Garnier Rénovation (site de démonstration)

Site vitrine statique (HTML, CSS, JS purs), généré par `outils/build.py` d'après la maquette de `maquette/` (jamais publiée).

- Modifier les données (téléphone, prix, services, zones) : objet `SITE` dans `site.js`.
- Modifier les textes longs : `outils/contenu.py`.
- Modifier les couleurs, polices, tailles : variables `:root` de `style.css`.
- Puis régénérer : `python3 outils/build.py` (ne jamais retoucher les HTML à la main).
- Notes de construction : `outils/NOTES.md` ; réglages de la maquette : `outils/maquette-tokens.md`.
