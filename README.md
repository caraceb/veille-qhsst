# Veille QHSST

- `site.json` : nom du site, éditeur, contact, adresse d'inscription à la newsletter. Tant que l'éditeur ou le contact est vide, le site demande aux moteurs de recherche de ne pas l'indexer.
- `contenu/fiches.json` : les fiches de bonnes pratiques. `mois` choisit la fiche affichée en accueil.
- `ancrages/ancrages.json` : l'exemple mis en avant pour chacun des cinq ancrages. `type` vaut `Règle de base`, `REX réel` ou `Cas fictif` et s'affiche avec l'exemple.
- `sources/sources.json` : la liste des sources.
- `newsletter/citation.json` : la citation du jour. Le bloc ne s'affiche que si le fichier contient `"relu": true`, une fois la citation relue.
- `python3 construire.py` : construit le site dans `public/`, sans rien installer.

Chaque modification de la branche `main` republie le site par GitHub Actions. Réglage à faire une fois dans le dépôt : Settings > Pages > Source > GitHub Actions.
