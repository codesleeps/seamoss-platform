#!/usr/bin/env bash
# Sync the static site to the nginx docroot on the VPS.
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)/site/"
DEST="${1:-/var/www/seamoss/}"
mkdir -p "$DEST"
rsync -a --delete --exclude '.well-known' "$SRC" "$DEST"
echo "deployed site/ -> $DEST"
nginx -t >/dev/null && nginx -s reload && echo "nginx reloaded"
