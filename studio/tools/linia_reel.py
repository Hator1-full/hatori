"""Składa reel-linia: Blender A + środek HyperFrames + Blender B + logo, napis CTA, VO + muzyka (ducking) + SFX.
python3 studio/tools/linia_reel.py <katalog_renderów z A/ B/ L/>  ->  studio/content/out/reel-linia.mp4"""
import json, os, subprocess, sys
R, ROOT = sys.argv[1], os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
OUT, T = ROOT + '/studio/content/out/reel-linia.mp4', R + '/tmp'; os.makedirs(T, exist_ok=True)
VO, SFX, MUS = ROOT + '/studio/video/vo/reel-linia/', ROOT + '/studio/video/sfx/', ROOT + '/studio/video/music/lardon-robotic-faith.mp3'
A, MID, B, L = 100 / 30, 8.7, 60 / 30, 80 / 30
DUR = A + MID + B + L
run = lambda c: subprocess.run(c, check=True)

# napis CTA (przezroczysty PNG, Jost)
cta = T + '/cta.png'
html = f'''<html><head><style>
@font-face{{font-family:J;src:url(file://{ROOT}/design/fonts/jost/jost-latin-wght-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:J;src:url(file://{ROOT}/design/fonts/jost/jost-latin-ext-wght-normal.woff2)}}
body{{margin:0;background:transparent;width:1080px;height:1920px;font-family:J;text-align:center;color:#111213}}
.a{{position:absolute;top:1520px;width:100%;font-size:70px;font-weight:600;letter-spacing:-.01em}}
.b{{position:absolute;top:1620px;width:100%;font-size:46px;font-weight:400;color:#B02E28}}</style></head>
<body><div class="a">Bezpłatna konsultacja</div><div class="b">link w&nbsp;bio</div></body></html>'''
open(T + '/cta.html', 'w').write(html)
run(['node', '-e', f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});
await p.goto('file://{T}/cta.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{cta}',omitBackground:true}});await b.close()}})()'''])

# obraz: sekwencje PNG -> jeden strumień 30 fps; logo z napisem (fade in)
CTA0 = A + MID + B + 1.25
v = ['-framerate', '30', '-i', R + '/A/A_%04d.png', '-i', ROOT + '/studio/content/out/reel-linia-mid.mp4',
     '-framerate', '30', '-i', R + '/B/B_%04d.png', '-framerate', '30', '-i', R + '/L/f_%04d.png', '-loop', '1', '-i', cta]
fv = ('[0:v]hqdn3d=2:1.5:4:4,fps=30,format=yuv420p,setsar=1[a];[1:v]fps=30,format=yuv420p,setsar=1[m];'
      '[2:v]hqdn3d=2:1.5:4:4,fps=30,format=yuv420p,setsar=1[b];[3:v]hqdn3d=2:1.5:4:4,fps=30,format=yuv420p,setsar=1[l];'
      '[a][m][b][l]concat=n=4:v=1:a=0[cv];'
      f"[4:v]format=rgba,fade=t=in:st={CTA0:.3f}:d=0.5:alpha=1[ct];[cv][ct]overlay=0:0:shortest=0:enable='gte(t,{CTA0:.3f})'[v]")

# dźwięk: VO (każda fraza -16 LUFS), muzyka -16 LUFS z duckingiem, SFX na zdarzeniach (~-8 dB)
vo = [('a1', .3), ('a2', A + .1), ('a3', A + 3.7), ('a4', A + 6.5), ('a5', A + MID + .42)]
m0 = A
sfx = [('wx/paper', .05, -6), ('whoosh_air_1', 1.15, -12), ('pop_soft_1', 1.7, -10), ('whoosh_flyby_1', 2.35, -8),
       ('wx/t_tick', m0 + .8, -10), ('wx/t_tick', m0 + 1.6, -10), ('wx/t_tick', m0 + 2.4, -10),
       ('snap_a', m0 + 3.35, -10), ('wx/click', m0 + 4.42, -6), ('swipe_1', m0 + 4.6, -10),
       ('wx/click', m0 + 5.3, -6), ('wx/click', m0 + 5.72, -6), ('whoosh_fast_2', m0 + 5.88, -14),
       ('wx/click', m0 + 6.42, -6), ('wx/pop', m0 + 6.55, -8), ('wx/ding', m0 + 6.95, -6),
       ('drum_impact', A - .02, -8), ('whoosh_air_1', A + MID + .05, -6), ('cine_impact', A + MID + B, -6), ('wx/paper', A + MID + B + .02, -8), ('pop_click', A + MID + B + 1.42, -6)]
ins, fa, n = [], [], 0
for i, (k, t) in enumerate(vo):
    ins += ['-i', VO + k + '.mp3']; fa.append(f'[{n}:a]aresample=48000,loudnorm=I=-16:TP=-2,aresample=48000,adelay={int(t*1000)}:all=1[vo{i}]'); n += 1
ins += ['-i', MUS]; fa.append(f'[{n}:a]aresample=48000,atrim=0:{DUR:.3f},loudnorm=I=-16:TP=-2,aresample=48000,volume=enable=\'between(t,{A+MID+B-.35:.2f},{A+MID+B:.2f})\':volume=0.08,afade=t=out:st={DUR-1:.2f}:d=1[mus]'); n += 1
for i, (k, t, db) in enumerate(sfx):
    ins += ['-i', SFX + k + '.wav']; fa.append(f'[{n}:a]aresample=48000,volume={db + 6}dB,adelay={int(t*1000)}:all=1[s{i}]'); n += 1
fa.append(''.join(f'[vo{i}]' for i in range(len(vo))) + f'amix=inputs={len(vo)}:normalize=0,asplit=2[vox][sc]')
fa.append('[mus][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[duck]')
fa.append('[vox][duck]' + ''.join(f'[s{i}]' for i in range(len(sfx))) + f'amix=inputs={2+len(sfx)}:normalize=0,'
          f'atrim=0:{DUR:.3f},loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.66:attack=1:release=40:level=false[aout]')
nv = sum(1 for x in v if x == '-i')
# przesunięcie numerów wejść audio o liczbę wejść wideo
import re
fa = [re.sub(r'\[(\d+):a\]', lambda m: f'[{int(m.group(1)) + nv}:a]', s) for s in fa]
run(['ffmpeg', '-v', 'error', '-y', *v, *ins, '-filter_complex', fv + ';' + ';'.join(fa), '-map', '[v]', '-map', '[aout]',
     '-t', f'{DUR:.3f}', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT])
print(OUT, round(DUR, 2))
