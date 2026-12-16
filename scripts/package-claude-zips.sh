#!/bin/sh
# Builds one zip per skill in dist/, each holding the skill folder itself,
# which is the layout claude.ai expects for "Upload a skill".
set -e
cd "$(dirname "$0")/.."
rm -rf dist && mkdir -p dist
for dir in skills/*/ plugins/*/skills/*/; do
  name=$(basename "$dir")
  (cd "$(dirname "$dir")" && zip -qr "$OLDPWD/dist/$name.zip" "$name")
  echo "dist/$name.zip"
done
