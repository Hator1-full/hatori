"""Dźwięk: python mix.py swieta|crash out.wav  — lektor, muzyka z przyciszaniem pod głosem, efekty na zdarzenia z cues.js. Potem −14 LUFS."""
import sys, json, subprocess, os, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); V = D + '/../../../video/'; SR = 48000
R, OUT = sys.argv[1:3]; C = json.loads(open(D + '/cues.js', encoding='utf8').read().split('=', 1)[1])[R]; N = int(C['dur'] * SR)
def load(f, ss=0, d=None, af=None):
    c = ['ffmpeg', '-v', 'error', '-ss', str(ss), *(['-t', str(d)] if d else []), '-i', f, *(['-af', af] if af else []), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
def lufs(f):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True, encoding='utf8').stderr.split('Summary')[-1]
    g = lambda k: float(e.split(k)[1].split()[0]); return g('I:'), g('Peak:')
db = lambda x: 10 ** (x / 20)
def put(b, x, t, g=1.):
    i = int(t * SR); n = min(len(x), N - i)
    if n > 0: b[i:i + n] += x[:n] * g
vo, mu, fx = (np.zeros((N, 2), np.float32) for _ in range(3))
for k, t in C['vo'].items():
    f = f'{V}vo/reel-{R}/{k}.mp3'; put(vo, load(f), t, db(-16 - lufs(f)[0]))
wx = lambda n: V + ('sfx/wx/' if os.path.exists(V + f'sfx/wx/{n}.wav') else 'sfx/') + n + '.wav'
def fade(x, a=.01, b=.05):
    n, m = int(a * SR), int(b * SR); x[:n] *= np.linspace(0, 1, n)[:, None]; x[-m:] *= np.linspace(1, 0, m)[:, None]; return x
if R == 'swieta':                                                          # 90 BPM: bit na „nurkowaniu” w okno i na odjeździe
    M = V + 'music/loyalty-snow-cakes.mp3'; put(mu, fade(load(M, .2333, C['stab']), .02, .12), 0); put(mu, fade(load(M, 16.0, C['dur'] - C['pull']), .01, .8), C['pull'])
    S = [('whoosh_air_1', 2.62, .5), ('type', C['type'], .32), ('type', C['type'] + .8, .3), ('paper', C['enter'] + .1, .4), ('click', C['call'], .6), ('es_ring', C['call'] + .12, .5), ('error', C['noans'], .16), ('paper', C['back'] + .12, .35),
         ('click', C['visit'], .6), ('click', C['svc'], .6), ('click', C['day'], .6), ('click', C['hour'], .6), ('click', C['book'], .7), ('pop', C['book'] + .2, .4), ('ding', C['notif'] + .28, .5), ('t_clink', C['stab'], 1.1), ('pop_soft_1', C['lift'] + .05, .5), ('snap_a', C['lamp'], .6)]
else:                                                                      # 130 BPM od 4,85 s, uderzenia maszyn leżą na siatce ósemek
    M = V + 'music/loyalty-roller-fever.mp3'; put(mu, fade(load(M, 4.85, C['dur']), .02, .7), 0)
    S = [('metal_hit', C['dock'], .35), ('snap_b', C['clamp'], .8), *[('drum_impact', t, .32) for t in C['press']], ('riser_short_1', C['sun'] - .1, .3), *[('tick', t, .5 if i else .8) for i, t in enumerate(C['taps'])], ('swipe_1', C['card'], .5),
         *[('triangle', C[k], .34) for k in ('ck1', 'ck2', 'ck3', 'ck4')], ('type', C['num'], .3), ('electro_hit', C['hint'], .16), ('tick', C['fix'], .7), ('snap_b', C['open'], .7), ('whoosh_fast_2', C['merge'] + .1, .4), ('kick_boom', C['stamp'], .7), ('box_open', C['pill'], .3), ('type', C['typ'], .3), ('type', C['typ'] + .75, .26), ('pop_click', C['send'], .6), ('whoosh_flyby_1', C['send'] + .1, .3)]
for n, t, g in S:
    x = load(wx(n)); x *= db(-3) / max(abs(x).max(), 1e-6); put(fx, x[:int(1.6 * SR)], t, g * .5)
# przyciszanie: obwiednia głosu 30/260 ms
e = np.abs(vo).max(1); h = 480; e = e[:len(e) // h * h].reshape(-1, h).max(1); g = np.zeros_like(e); q = 0
for i, v in enumerate(e): q += (v - q) * (.35 if v > q else .04); g[i] = q
duck = np.repeat(1 / (1 + 2.6 * g), h); duck = np.pad(duck, (0, N - len(duck)), constant_values=1.)[:, None]
end = np.nonzero(np.abs(vo).max(1) > .01)[0][-1]; mu *= np.interp(np.arange(N), [end, end + .5 * SR], [1, db(3)])[:, None].astype(np.float32)   # po ostatnim słowie muzyka domyka rolkę
mid = mu.mean(1, keepdims=True); mu = mid + (mu - mid) * 1.6               # szersze stereo podkładu, głos zostaje w środku
mix = vo * 1.0 + mu * float(os.environ.get('MU',  .5 if R == 'swieta' else .4)) * duck + fx * (.35 + .65 * duck)
tmp = OUT + '.raw.wav'
def save(x, f, af=None): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', *(['-af', af] if af else []), '-ar', str(SR), '-c:a', 'pcm_s24le', f], input=x.astype(np.float32).tobytes(), check=True)
gain = 0.
save(mix, tmp); gain = -14 - lufs(tmp)[0]
for _ in range(4):                                                         # wzmocnienie + limiter z nadpróbkowaniem, aż −14 LUFS
    save(mix * db(gain), OUT, f'aresample=192000,alimiter=limit={db(-2.4):.4f}:level=false:attack=3:release=60,aresample={SR}'); I, P = lufs(OUT)
    if abs(I + 14) < .15: break
    gain += -14 - I
os.remove(tmp); r = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); on = np.repeat(g > .03, h); on = np.pad(on, (0, N - len(on)))
print(f'{R}: {I} LUFS, peak {P} dBFS; głos/podkład pod głosem {r(vo[on]):.1f}/{r(((mu * float(os.environ.get("MU",  .5 if R == "swieta" else .4))) * duck)[on]):.1f} dB')
