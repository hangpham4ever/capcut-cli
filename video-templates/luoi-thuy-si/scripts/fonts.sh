#!/usr/bin/env bash
# Inter Tight with the Vietnamese subset (the repo's woff2 files are latin + cyrillic only).
set -euo pipefail
D=${1:?usage: fonts.sh <dir>}; mkdir -p "$D"; cd "$D"
ls -d fontsource-inter-tight-*/package >/dev/null 2>&1 && { echo "fonts ok: $D"; exit 0; }
npm pack --silent @fontsource/inter-tight >/dev/null
for f in fontsource-inter-tight-*.tgz; do tar xzf "$f" --one-top-level="${f%.tgz}"; done
echo "fonts ok: $D"
