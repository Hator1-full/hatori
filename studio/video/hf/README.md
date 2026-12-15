# Reels на HyperFrames

Каждый рилс — своя папка: `index.html` + `DESIGN.md` + `assets/` (gsap.min.js, шрифты Jost, картинки, музыка и SFX).

Рендер (из папки рилса):

    export HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1
    ../../../herk-edit-kit/node_modules/.bin/hyperframes lint .
    ../../../herk-edit-kit/node_modules/.bin/hyperframes render -q high -f 60 -o /tmp/x60.mp4 .

Затем сведение: смешиваем 60 к/с в 30 (motion blur), громкость −14 LUFS, пик ≤ −1.5:

    ffmpeg -i /tmp/x60.mp4 -filter_complex "[0:v]tmix=frames=2,fps=30[v];[0:a]aresample=48000,alimiter=limit=0.5:level=false,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.79:level=false[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart out.mp4

Без второго лимитера пик выходит выше 0 dBFS (на reel-priv было +3.6).
