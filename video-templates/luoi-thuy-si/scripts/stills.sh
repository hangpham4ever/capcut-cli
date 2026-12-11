#!/usr/bin/env bash
# Mockup frames for the user to approve BEFORE the full render.
# usage: stills.sh reel.html src.mov outdir "0.5,6.9,22.3" [band_filter]
set -euo pipefail
HTML=$1 SRC=$2 OUT=$3 TS=$4
BAND=${5:-scale=1260:-2,crop=1080:608:80:96}
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$OUT/raw"
node "$HERE/render.cjs" "$HTML" --stills "$OUT/raw" "$TS"
IFS=, read -ra T <<< "$TS"; i=0
for t in "${T[@]}"; do
  i=$((i+1)); n=$(printf %02d $i)
  ffmpeg -v error -y -f lavfi -i color=c=0xEAE9E5:s=1080x1920 -ss "$t" -i "$SRC" -i "$OUT/raw/s$t.png" -filter_complex \
   "[1:v]$BAND,setsar=1[v];[0][v]overlay=0:330[b];[b][2]overlay" -frames:v 1 -q:v 3 "$OUT/$n-t$t.jpg"
done
ffmpeg -v error -y -pattern_type glob -i "$OUT/[0-9]*.jpg" -filter_complex "scale=360:-2,tile=${#T[@]}x1" -frames:v 1 "$OUT/00-tong-hop.jpg"
echo "$OUT/00-tong-hop.jpg"
