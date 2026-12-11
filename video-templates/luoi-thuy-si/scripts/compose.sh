#!/usr/bin/env bash
# Footage band + graphics layer + voice -> MP4 (1080x1920, H.264, -16 LUFS).
# usage: compose.sh src.mov gfx.mov out.mp4 <duration> [band_filter] [hold_seconds]
#   band_filter: how the 16:9 source fills the 1080x608 band at y 330.
#     default for a 1280x720 source: scale=1260:-2,crop=1080:608:80:96 (cuts off the camera date at the top and the logo at the right)
set -euo pipefail
SRC=$1 GFX=$2 OUT=$3 DUR=$4
BAND=${5:-scale=1260:-2,crop=1080:608:80:96}
HOLD=${6:-1.5}
ffmpeg -v error -y -f lavfi -i color=c=0xEAE9E5:s=1080x1920:r=30 -i "$SRC" -i "$GFX" -filter_complex \
 "[1:v]fps=30,$BAND,setsar=1,tpad=stop_mode=clone:stop_duration=$HOLD[v];[0][v]overlay=0:330:shortest=1[b];[b][2:v]overlay=0:0:shortest=1,format=yuv420p[out];[1:a]loudnorm=I=-16:TP=-1.5,apad=pad_dur=$HOLD[a]" \
 -map "[out]" -map "[a]" -t "$DUR" -c:v libx264 -preset medium -crf 20 -profile:v high -c:a aac -b:a 160k -movflags +faststart "$OUT"
ffprobe -v error -show_entries format=duration,size -of compact "$OUT"
