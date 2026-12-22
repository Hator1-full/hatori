#!/bin/bash
# ./draft.sh swieta|crash <roboczy> [PCT] [SAMPLES] → pełny ciąg klatek w 3 procesach, nakładka, dźwięk, mp4
set -e; cd "$(dirname "$0")"; R=$1; T=$(cygpath -m "$2"); PCT=${3:-50}; SM=${4:-32}; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
D=$(python -c "import json;print(json.loads(open('cues.js',encoding='utf8').read().split('=',1)[1])['$R']['dur'])"); N=$(python -c "print(round($D*30))"); F="$T/$R-$PCT"
rm -rf "$F" "$T/$R-ov"; mkdir -p "$F"; J=${JOBS:-3}
for j in $(seq 0 $((J-1))); do a=$((j*N/J+1)); b=$(((j+1)*N/J)); SCR="$T/scr-$R" PCT=$PCT SAMPLES=$SM "$B" -b -P $R.py -- "$F" $a-$b > "$T/$R-$j.log" 2>&1 & done
python capture.py "overlay.html" "$T/$R-ov" 0 $D --size 1080x1920 --scale $(python -c "print($PCT/100)") --alpha --hash $R & python mix.py $R "$T/$R.wav" & wait
[ $(ls "$F"/*.png | wc -l) = $N ] || { echo "BRAK KLATEK $(ls "$F" | wc -l)/$N"; grep -h -E "Error|Traceback" "$T/$R"-?.log | head; exit 1; }
CRF=${CRF:-20}; ffmpeg -v error -y -framerate 30 -i "$F/%04d.png" -framerate 30 -i "$T/$R-ov/%04d.png" -i "$T/$R.wav" -filter_complex "[0:v]format=gbrp[a];[a][1:v]overlay=format=gbrp,noise=alls=2:allf=t,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -preset slow -crf $CRF -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -c:a aac -b:a 256k -ar 48000 -movflags +faststart -t $D "$T/$R-$PCT.mp4"
ffmpeg -v error -y -i "$T/$R-$PCT.mp4" -vf "fps=3,scale=200:-1,tile=11x7" -frames:v 1 "$T/$R-sheet.jpg"; echo "GOTOWE $T/$R-$PCT.mp4"
