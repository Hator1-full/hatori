#!/bin/bash
# Render + kontrola rolki HyperFrames: ./render.sh <folder> [draft]
# Wynik: studio/content/out/<folder>.mp4, -cover.jpg, arkusz klatek /tmp/<folder>_sheet.jpg, raport earshot.
set -e
cd "$(dirname "$0")/$1"
export HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1
H=../../../herk-edit-kit/node_modules/.bin/hyperframes
OUT=../../../content/out; T=${TMPDIR:-/tmp}; mkdir -p $OUT
$H lint . 2>&1 | grep -E "✗|◇" || true
DUR=$(grep -o 'data-composition-id="[^"]*" data-start="0" data-duration="[0-9.]*"' index.html | grep -o '[0-9.]*"$' | tr -d '"')
if [ "$2" = draft ]; then
  $H render -q draft -f 30 -o $T/$1_d.mp4 . 2>&1 | tail -1
  ffmpeg -v error -y -i $T/$1_d.mp4 -vf "fps=3,scale=216:-1,tile=10x10" $T/$1_sheet.jpg; echo "sheet: $T/$1_sheet.jpg"; exit 0
fi
$H render -q high -f 60 -o $T/$1_60.mp4 . 2>&1 | tail -1
FO=$(python3 -c "print(max(0,$DUR-0.8))")
ffmpeg -v error -y -i $T/$1_60.mp4 -filter_complex "[0:v]tmix=frames=2,fps=30[v];[0:a]aresample=48000,alimiter=limit=0.5:level=false,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.63:level=false,afade=t=out:st=$FO:d=0.8[a]" -map "[v]" -map "[a]" -t $DUR -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $OUT/$1.mp4
ffmpeg -v error -y -ss 1.0 -i $OUT/$1.mp4 -frames:v 1 -q:v 2 $OUT/$1-cover.jpg
ffmpeg -v error -y -i $OUT/$1.mp4 -vf "fps=3,scale=216:-1,tile=10x10" $T/$1_sheet.jpg
ffmpeg -hide_banner -i $OUT/$1.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
earshot critique $OUT/$1.mp4 2>&1 | grep -E "\(major\)|\(minor\)|sync " | head -8 || true
echo "sheet: $T/$1_sheet.jpg"
