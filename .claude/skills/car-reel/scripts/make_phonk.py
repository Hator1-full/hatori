"""Original drift-phonk style bed: distorted gliding 808, pitched cowbell melody in F phrygian,
half-time clap, rolling hats. Tempo chosen so one beat = 10 frames at 23.976 fps.

python -I make_phonk.py <out.wav> <bars>
"""
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 48000
FPS = 24000 / 1001
BEAT = 10 / FPS                 # 0.41708 s -> 143.86 BPM
BPM = 60 / BEAT
STEP = BEAT / 4
BAR = 4 * BEAT
OUT, BARS = sys.argv[1], int(sys.argv[2])
LENGTH = BARS * BAR
N = int(round(SR * LENGTH))
rng = np.random.default_rng(23)
L = np.zeros(N); R = np.zeros(N); REV = np.zeros(N)


def t_(d): return np.arange(int(SR * d)) / SR
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def hz(n): return 440 * 2 ** ((n - 69) / 12)


def put(sig, at, gain=1.0, pan=0.0, rev=0.0):
    i = int(round(at * SR))
    if i < 0 or i >= N: return
    j = min(N, i + len(sig)); s = sig[: j - i] * gain
    L[i:j] += s * np.sqrt(0.5 * (1 - pan)); R[i:j] += s * np.sqrt(0.5 * (1 + pan))
    if rev: REV[i:j] += s * rev


# ---------- sounds ----------
def bass808(n, dur, glide_to=None, glide_at=0.7):
    t = t_(dur + 0.05)
    f0 = hz(n); f = np.full(len(t), f0)
    f *= 1 + 1.8 * np.exp(-t * 45)                     # punchy pitch drop at the start
    if glide_to is not None:
        g = np.clip((t - dur * glide_at) / (dur * (1 - glide_at)), 0, 1)
        f = f * (hz(glide_to) / f0) ** (g ** 1.5)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph)
    env = np.minimum(1, t / 0.002) * np.clip((dur + 0.05 - t) / 0.05, 0, 1) * (0.75 + 0.25 * np.exp(-t * 3))
    s = np.tanh(s * env * 3.2) * 0.62                  # distortion -> harmonics audible on phones
    return lp(s, 2200)


def kick():
    t = t_(0.18)
    f = 60 + 220 * np.exp(-t * 60)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 18)
    click = hp(rng.standard_normal(len(t)), 3000) * np.exp(-t * 400) * 0.4
    return np.tanh((s + click) * 2.0) * 0.55


def clap():
    t = t_(0.45)
    n = bp(rng.standard_normal(len(t)), 900, 7000)
    env = np.exp(-t * 11)
    for k in (0.0, 0.009, 0.019, 0.03):
        env = env + np.where(t >= k, np.exp(-(t - k) * 140), 0) * 0.7
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * 0.4
    return np.tanh((n * env * 0.8 + body) * 1.6) * 0.5


def hat(open_=False):
    t = t_(0.18 if open_ else 0.045)
    n = hp(rng.standard_normal(len(t)), 7500, 4)
    return n * np.exp(-t * (16 if open_ else 90)) * 0.36


def cowbell(n, dur=0.2):
    # classic two-oscillator cowbell (ratio ~1.48), pitched to the melody note
    t = t_(dur)
    f1 = hz(n); f2 = f1 * 1.4815
    sq = np.sign(np.sin(2 * np.pi * f1 * t)) * 0.6 + np.sign(np.sin(2 * np.pi * f2 * t)) * 0.4
    s = bp(sq, f1 * 0.8, min(f2 * 3, 12000))
    env = np.exp(-t * 9) * 0.65 + np.exp(-t * 40) * 0.35
    return np.tanh(s * env * 1.4) * 0.30


def riser(dur):
    t = t_(dur)
    n = rng.standard_normal(len(t)); out = np.zeros_like(n); seg = int(SR * 0.04)
    for i in range(0, len(n), seg):
        c = 300 + 9000 * (i / len(n)) ** 2
        out[i:i + seg] = bp(n[i:i + seg + 64], c * 0.7, min(c * 1.5, 20000))[: len(out[i:i + seg])]
    return out * (t / dur) ** 2 * 0.3


def impact():
    t = t_(1.6)
    f = 38 + 90 * np.exp(-t * 9)
    sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.2)
    return np.tanh(sub * 1.8) * 0.6


# ---------- writing (F phrygian: F Gb Ab Bb C Db Eb) ----------
F1, Gb1, Ab1, Db2, C2, Eb2 = 29, 30, 32, 37, 36, 39
# cowbell motif, 16 steps per bar, two-bar call/response (None = rest)
A = [77, None, 77, None, 80, None, 77, 78, None, 77, None, 72, None, 75, 77, None]
B = [77, None, 77, None, 80, None, 82, None, 80, 78, None, 77, None, 73, 72, None]
# 808 per bar: (step, note, length_steps, glide_to)
BASS_A = [(0, F1, 6, None), (6, F1, 4, None), (10, Ab1, 4, Gb1), (14, F1, 2, None)]
BASS_B = [(0, F1, 6, None), (6, Db2, 4, None), (10, C2, 4, None), (14, Eb2, 2, F1)]
VARIANT = sys.argv[3] if len(sys.argv) > 3 else 'a'
if VARIANT == 'b':  # second original tune: G phrygian, different call/response
    T = 2
    A = [n + T if n else None for n in [77, None, 80, 77, None, 77, 78, None, 80, None, 82, 80, None, 78, 77, None]]
    B = [n + T if n else None for n in [72, None, 73, 72, None, 77, None, 75, 77, None, 73, None, 72, 70, 72, None]]
    BASS_A = [(s_, n + T, ln, g + T if g else None) for s_, n, ln, g in [(0, F1, 4, None), (4, F1, 6, None), (10, Db2, 4, C2), (14, F1, 2, None)]]
    BASS_B = [(s_, n + T, ln, g + T if g else None) for s_, n, ln, g in [(0, F1, 6, None), (6, Ab1, 4, None), (10, Gb1, 4, None), (14, C2, 2, F1)]]
    F1 = F1 + T
    rng = np.random.default_rng(41)
DROP = 2                              # bars 0-1 intro, drop on bar 2
END = BARS - 2                        # last two bars: outro

for b in range(BARS):
    bt = b * BAR
    mel = A if b % 2 == 0 else B
    intro = b < DROP
    outro = b >= END
    # cowbell melody (filtered darker in the intro)
    for s, n in enumerate(mel):
        if n is None: continue
        if outro and b == BARS - 1 and s > 8: continue
        cb = cowbell(n, 0.22)
        if intro: cb = lp(cb, 1800)
        put(cb, bt + s * STEP, 1.0 if not intro else 0.8, 0.2 if s % 2 else -0.2, 0.25)
    # hats: 8ths, with 16th/triplet rolls on every 4th bar end
    if not (b == BARS - 1):
        for s in range(0, 16, 2):
            put(hat(), bt + s * STEP, 0.9 if s % 4 == 2 else 0.6, 0.35)
        if b % 4 == 3 or b == DROP - 1:
            for k in range(6): put(hat(), bt + 12 * STEP + k * (4 * STEP / 6), 0.5 + 0.08 * k, 0.35)
        if not intro:
            put(hat(True), bt + 6 * STEP, 0.5, -0.3)
    if intro:
        if b == DROP - 1: put(riser(BAR), bt, 1.0, 0, 0.2)
        continue
    # drums and 808
    put(clap(), bt + 8 * STEP, 1.0, 0, 0.35)
    if b % 2 == 1: put(clap(), bt + 15 * STEP, 0.35, 0, 0.3)
    if b == BARS - 1:                                  # final bar: one long 808 dive + impact
        put(kick(), bt, 1.0); put(impact(), bt, 0.8)
        put(bass808(F1 + 12, BAR * 0.95, glide_to=F1 - 5, glide_at=0.35), bt, 1.0)
        continue
    pat = BASS_A if b % 2 == 0 else BASS_B
    for s, n, ln, g in pat:
        put(kick(), bt + s * STEP, 1.0)
        put(bass808(n, ln * STEP * 0.97, glide_to=g), bt + s * STEP, 1.0)
    if b == DROP: put(impact(), bt, 0.7)

# reverb + bus processing
ir_t = t_(1.4)
ir = lp(rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 4), 6000)
wet = fftconvolve(REV, ir)[:N] * 0.05
L += wet; R += wet
mix = np.stack([L, R], 1)
mix = hp(mix.T, 28).T
mix = np.tanh(mix * 1.3) / np.tanh(1.3)              # glue saturation
fl = int(0.25 * SR); mix[-fl:] *= np.linspace(1, 0, fl)[:, None] ** 2
mix = mix / np.abs(mix).max() * 0.89
wavfile.write(OUT, SR, (mix * 32767).astype(np.int16))
print(f'ok bpm {BPM:.2f} bars {BARS} length {LENGTH:.3f}s')
