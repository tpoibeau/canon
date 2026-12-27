# Site du projet ERC CANON

Site statique (Jekyll, sans thème externe) publié par GitHub Pages.
Adresse prévue : https://tpoibeau.github.io/canon (dépôt `tpoibeau/canon`).

## Modifier le site
- Pages : `index.html`, `project.html`, `team.html`, `news.md` (Markdown : le plus simple pour les actualités et les offres de postes).
- Menu, pied de page et mention de financement : `_layouts/default.html`.
- Styles : `assets/style.css`.
- Chaque `git push` sur `main` republie le site en une ou deux minutes.

## Logo obligatoire (ERC et UE)
Le pied de page affiche le logo officiel combiné « Funded by the European Union / ERC » (`assets/logos/erc-eu-logo.png`)
et la mention de financement avec le numéro 101265457. Ne pas le séparer ni le déformer.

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
