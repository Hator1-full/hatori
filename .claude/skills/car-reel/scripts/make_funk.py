"""Original full-time Brazilian-funk / phonk hybrid (energetic, NOT half-time):
syncopated tamborzao-style kick, clap on 2 and 4, bouncy short 808s, detuned saw chord stabs, bell arp,
snare-roll build into the drop, tape-stop ending. D minor (with A major for the harmonic-minor pull).
Tempo: one beat = 10 frames at 23.976 fps (143.86 BPM) so cuts stay frame-exact.

python -I make_funk.py <out.wav> <bars> [seed]
"""
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 48000
FPS = 24000 / 1001
BEAT = 10 / FPS
STEP = BEAT / 4
BAR = 4 * BEAT
OUT, BARS = sys.argv[1], int(sys.argv[2])
rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 5)
LENGTH = BARS * BAR
N = int(round(SR * LENGTH))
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


def saw(f, t, det=0.0):
    return sum(2 * ((t * f * (1 + d)) % 1) - 1 for d in (-det, 0, det)) / 3


# ---------- sounds ----------
def kick():
    t = t_(0.22)
    f = 52 + 260 * np.exp(-t * 55)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)
    return np.tanh((s + hp(rng.standard_normal(len(t)), 4000) * np.exp(-t * 500) * 0.5) * 2.4) * 0.5


def b808(n, dur):
    t = t_(dur)
    f = hz(n) * (1 + 0.9 * np.exp(-t * 60))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR)
    env = np.minimum(1, t / 0.002) * np.exp(-t * 5) * np.clip((dur - t) / 0.03, 0, 1)
    return lp(np.tanh(s * env * 2.6) * 0.55, 1800)


def clap():
    t = t_(0.3)
    n = bp(rng.standard_normal(len(t)), 1000, 8000)
    env = np.exp(-t * 16)
    for k in (0.0, 0.008, 0.017):
        env = env + np.where(t >= k, np.exp(-(t - k) * 170), 0) * 0.8
    return np.tanh(n * env * 1.3) * 0.42


def snare(v=1.0):
    t = t_(0.12)
    n = bp(rng.standard_normal(len(t)), 1500, 9000) * np.exp(-t * 35)
    body = np.sin(2 * np.pi * 210 * t) * np.exp(-t * 40) * 0.5
    return (n * 0.5 + body) * 0.35 * v


def rim():
    t = t_(0.05)
    return (np.sin(2 * np.pi * 1700 * t) + 0.5 * np.sin(2 * np.pi * 820 * t)) * np.exp(-t * 90) * 0.18


def hat(open_=False):
    t = t_(0.16 if open_ else 0.035)
    return hp(rng.standard_normal(len(t)), 8000, 4) * np.exp(-t * (18 if open_ else 110)) * 0.3


def stab(notes, dur=0.16, cutoff=3500):
    t = t_(dur + 0.08)
    s = sum(saw(hz(n), t, 0.008) for n in notes) / len(notes)
    env = np.minimum(1, t / 0.003) * np.exp(-t * 9) * np.clip((dur + 0.08 - t) / 0.06, 0, 1)
    s = lp(s, cutoff, 2)
    return np.tanh(s * env * 2.0) * 0.30


def bell(n, dur=0.35):
    t = t_(dur)
    s = np.sin(2 * np.pi * hz(n) * t + 1.2 * np.sin(2 * np.pi * hz(n) * 3.5 * t) * np.exp(-t * 12))
    return s * np.exp(-t * 7) * 0.12


def riser(dur):
    t = t_(dur); n = rng.standard_normal(len(t)); out = np.zeros_like(n); seg = int(SR * 0.04)
    for i in range(0, len(n), seg):
        c = 400 + 8000 * (i / len(n)) ** 2
        out[i:i + seg] = bp(n[i:i + seg + 64], c * 0.7, min(c * 1.5, 20000))[: len(out[i:i + seg])]
    return out * (t / dur) ** 2 * 0.28


def zap():
    t = t_(0.35)
    f = 2400 * np.exp(-t * 12) + 80
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6) * 0.18


# ---------- writing: D minor  Dm | Bb | Gm | A ----------
CH = [([62, 65, 69], 38), ([58, 62, 65], 34), ([55, 58, 62], 31), ([57, 61, 64], 33)]  # (stab voicing, 808 root)
KICK = [0, 3, 6, 10, 13]                 # syncopated funk kick, steps of 16
STAB = [0, 3, 6, 10, 12, 14]             # stab rhythm against the kick
ARP = [74, 77, 81, 77, 74, 77, 81, 86]   # bell arp, 8ths
DROP = 2
END = BARS - 1

for b in range(BARS):
    bt = b * BAR
    chord, root = CH[b % 4]
    intro = b < DROP
    last = b == END
    # chord stabs (filtered in the intro)
    for s in STAB:
        if last and s > 6: continue
        put(stab(chord + [chord[0] + 12], cutoff=1200 if intro else 4200), bt + s * STEP, 1.0, -0.25 if s % 4 else 0.25, 0.3)
    if not intro:
        for k, n in enumerate(ARP):
            if last and k > 3: break
            put(bell(n + (0 if chord[0] in (62, 58) else -2)), bt + k * 2 * STEP + STEP, 1.0, 0.4, 0.4)
    # hats: 16ths with accents, open hat on the "and" of 2/4
    if not last:
        for s in range(16):
            put(hat(), bt + s * STEP, 0.75 if s % 2 == 0 else 0.4, 0.3)
        if not intro:
            put(hat(True), bt + 6 * STEP, 0.6, -0.3); put(hat(True), bt + 14 * STEP, 0.6, -0.3)
    if intro:
        if b == DROP - 1:  # snare roll build + riser into the drop
            for k in range(16):
                put(snare(0.3 + 0.7 * k / 15), bt + k * STEP, 1.0, 0, 0.2)
            put(riser(BAR), bt, 1.0, 0, 0.2)
        else:
            put(clap(), bt + 4 * STEP, 0.6, 0, 0.3); put(clap(), bt + 12 * STEP, 0.6, 0, 0.3)
        continue
    # full-time groove: clap on 2 and 4
    put(clap(), bt + 4 * STEP, 1.0, 0, 0.3); put(clap(), bt + 12 * STEP, 1.0, 0, 0.3)
    for s in (7, 15): put(rim(), bt + s * STEP, 1.0, 0.5)
    for s in KICK:
        if last and s > 0: continue
        put(kick(), bt + s * STEP, 1.0)
        nxt = next((k for k in KICK if k > s), 16)
        put(b808(root, (nxt - s) * STEP * 0.92), bt + s * STEP, 1.0)
    if b == DROP:
        put(zap(), bt, 1.0, 0, 0.3)
    if b == 6:  # mid-section fill: extra snare 16ths at the end of the bar
        for k in range(12, 16): put(snare(0.8), bt + k * STEP, 1.0)

# reverb, bus glue
ir_t = t_(1.2)
ir = lp(rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 4.5), 7000)
wet = fftconvolve(REV, ir)[:N] * 0.05
L += wet; R += wet
mix = np.stack([L, R], 1)
mix = hp(mix.T, 30).T
mix = np.tanh(mix * 1.25) / np.tanh(1.25)
# tape-stop over the second half of the last bar: progressively slow playback
i0 = int((END * BAR + BAR / 2) * SR)
seg = mix[i0:].copy(); m = len(seg)
if m > 10:
    rate = np.linspace(1.0, 0.0, m) ** 1.2
    pos = np.cumsum(rate); pos = pos / pos[-1] * (m * 0.55)
    idx = np.clip(pos.astype(int), 0, m - 1)
    mix[i0:] = seg[idx] * np.linspace(1, 0, m)[:, None] ** 0.7
mix = mix / np.abs(mix).max() * 0.89
wavfile.write(OUT, SR, (mix * 32767).astype(np.int16))
print(f'ok bpm {60 / BEAT:.2f} bars {BARS} length {LENGTH:.3f}s')
