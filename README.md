# Site du projet ERC CANON

Publié à https://tpoibeau.github.io/canon/ par GitHub Pages (branche `main`, dossier racine).
Le site utilise le même modèle **AcademicPages** que https://tpoibeau.github.io, pour une présentation homogène.

## Modifier le site
- Pages (Markdown) : `_pages/about.md` (accueil), `_pages/project.md`, `_pages/team.md`, `_pages/news.md`.
- Menu : `_data/navigation.yml`.
- Barre latérale (logo, nom, sous-titre) : bloc `author:` de `_config.yml`.
- Pied de page avec la mention de financement ERC : `_includes/footer.html`.
- Petits styles propres à CANON : fin de `assets/css/main.scss`.
- Chaque `git push` sur `main` republie le site en une ou deux minutes.

## Logo obligatoire (ERC et UE)
Le logo du projet (`images/canon-wordmark.png`) apparaît en tête de la barre latérale. Le logo officiel combiné « Funded by the European Union / ERC » (`images/erc-eu-logo.png`) apparaît en pied de page de toutes les pages, avec la mention de financement (convention n° 101265457). Ne pas le séparer ni le déformer.

## Espace membres (mot de passe)
- Version chiffrée publiée : `internal/index.html` (avec `assets/style.css` et `assets/logos/`).
- Source en clair : `private-src/index.html`, **à ne jamais publier** (dossier ignoré par git ; à garder dans le drive de l'équipe).
- Après modification : copier la source dans `private-src/`, puis `CANON_PASSWORD='…' ./encrypt.sh` (Node.js), et committer `internal/index.html`.
- Protection légère (StatiCrypt) : un seul mot de passe partagé ; pas de données personnelles ni de documents confidentiels.
