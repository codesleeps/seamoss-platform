#!/usr/bin/env bash
# Sync the static site to the nginx docroot on the VPS.
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)/site/"
DEST="${1:-/var/www/seamoss/}"
mkdir -p "$DEST"
rsync -a --delete --exclude '.well-known' "$SRC" "$DEST"
echo "deployed site/ -> $DEST"
nginx -t >/dev/null && nginx -s reload && echo "nginx reloaded"

# GitHub Pages: publish site/ to the root of the gh-pages branch.
if [ "${1:-}" = "" ] && command -v git >/dev/null && git -C "$(dirname "$0")" rev-parse --git-dir >/dev/null 2>&1; then
  git -C "$(dirname "$0")" subtree push --prefix site origin gh-pages && echo "pushed site/ -> gh-pages"
fi
