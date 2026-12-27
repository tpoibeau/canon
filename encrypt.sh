#!/usr/bin/env bash
# Chiffre l'espace membres : private-src/index.html  ->  internal/index.html
# Usage : CANON_PASSWORD='le-mot-de-passe' ./encrypt.sh
# Le mot de passe n'est jamais écrit dans le dépôt. Le dossier private-src/ est ignoré par git.
set -euo pipefail
cd "$(dirname "$0")"
: "${CANON_PASSWORD:?Définir CANON_PASSWORD avant de lancer le script}"
[ -d node_modules/staticrypt ] || npm install --no-save staticrypt@3
npx staticrypt private-src/index.html \
  --password "$CANON_PASSWORD" \
  --short \
  --remember 30 \
  --directory internal \
  --template-title "CANON · Members area" \
  --template-instructions "This area is reserved for members of the CANON project. Enter the shared password." \
  --template-button "Enter" \
  --template-placeholder "Password" \
  --template-remember "Remember me on this device for 30 days" \
  --template-error "Wrong password" \
  --template-color-primary "#7a2333" \
  --template-color-secondary "#fbf9f5"
rm -f .staticrypt.json
echo "OK : internal/index.html mis à jour. Vérifier puis committer ce seul fichier."
