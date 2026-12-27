# Site du projet ERC CANON

Site statique (Jekyll, sans thème externe) publié par GitHub Pages.
Adresse prévue : https://tpoibeau.github.io/canon (dépôt `tpoibeau/canon`).

## Modifier le site
- Pages : `index.html`, `project.html`, `team.html`, `news.md` (Markdown : le plus simple pour les actualités et les offres de postes).
- Menu, pied de page et mention de financement : `_layouts/default.html`.
- Styles : `assets/style.css`.
- Chaque `git push` sur `main` republie le site en une ou deux minutes.

## Logos obligatoires (ERC et UE)
Les fichiers `assets/logos/erc-logo.png` et `assets/logos/eu-funded.png` sont des **substituts**.
Remplacez-les par les fichiers officiels, sous les mêmes noms :
- logo ERC : site de l'ERC, rubrique « Communicate your project » / logos ;
- emblème UE « Funded by the European Union » : kit de communication de la Commission européenne.
La mention de financement (avec le numéro 101265457) figure déjà en pied de page.

## Espace membres (mot de passe)
- Source en clair : `private-src/index.html`. **Ce dossier est ignoré par git : ne jamais le publier.**
  Conservez-le hors du dépôt public (dossier partagé de l'équipe).
- Après modification : `CANON_PASSWORD='…' ./encrypt.sh` (nécessite Node.js), puis committer `internal/index.html`.
- Protection : chiffrement AES dans le navigateur (StatiCrypt). Un seul mot de passe partagé, sans gestion
  individuelle des accès. Ne pas y mettre de données personnelles ni de documents confidentiels :
  y placer des liens vers le drive du projet.
- Changer de mot de passe = relancer `encrypt.sh` avec le nouveau, puis le communiquer à l'équipe.

## Aperçu local sans Jekyll
`python3 preview.py` écrit un aperçu approximatif dans `_preview/` (ou `bundle exec jekyll serve` si Jekyll est installé).
