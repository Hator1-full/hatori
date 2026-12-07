"""Original French-house / nu-disco bed (major key, four-on-the-floor) - deliberately unlike the phonk/funk tracks.
Kick every beat, clap on 2 & 4, off-beat open hats, 16th shaker, sidechained filtered disco chords,
funky octave bass, filter-opening intro, drop on bar 2, filter-close ending on the last chord.
Tempo: one beat = 12 frames at 23.976 fps (119.88 BPM) so cuts are frame-exact.

python -I make_house.py <out.wav> <bars>
"""
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 48000
FPS = 24000 / 1001
BEAT = 12 / FPS
STEP = BEAT / 4
BAR = 4 * BEAT
OUT, BARS = sys.argv[1], int(sys.argv[2])
LENGTH = BARS * BAR
N = int(round(SR * LENGTH))
rng = np.random.default_rng(77)
L = np.zeros(N); R = np.zeros(N); REV = np.zeros(N)
SC = np.ones(N)  # sidechain gain driven by the kick


def t_(d): return np.arange(int(SR * d)) / SR
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def hz(n): return 440 * 2 ** ((n - 69) / 12)


def put(sig, at, gain=1.0, pan=0.0, rev=0.0, buf=None):
    i = int(round(at * SR))
    if i < 0 or i >= N: return
    j = min(N, i + len(sig)); s = sig[: j - i] * gain
    if buf is not None:
        buf[0][i:j] += s * np.sqrt(0.5 * (1 - pan)); buf[1][i:j] += s * np.sqrt(0.5 * (1 + pan)); return
    L[i:j] += s * np.sqrt(0.5 * (1 - pan)); R[i:j] += s * np.sqrt(0.5 * (1 + pan))
    if rev: REV[i:j] += s * rev


def kick():
    t = t_(0.3)
    f = 50 + 120 * np.exp(-t * 40)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
    return np.tanh((s + hp(rng.standard_normal(len(t)), 3000) * np.exp(-t * 300) * 0.3) * 1.8) * 0.6


def clap():
    t = t_(0.28)
    n = bp(rng.standard_normal(len(t)), 1200, 6000)
    env = np.exp(-t * 14)
    for k in (0.0, 0.01, 0.02):
        env = env + np.where(t >= k, np.exp(-(t - k) * 150), 0) * 0.7
    return n * env * 0.32


def ohat():
    t = t_(0.2)
    return hp(rng.standard_normal(len(t)), 7000, 4) * np.exp(-t * 14) * 0.22


def shaker():
    t = t_(0.06)
    return bp(rng.standard_normal(len(t)), 5000, 12000) * np.sin(np.pi * t / 0.06) ** 2 * 0.09


def saw(f, t, det):
    return sum(2 * ((t * f * (1 + d)) % 1) - 1 for d in (-det, 0, det)) / 3


def chord(notes, dur, cutoff):
    t = t_(dur)
    s = sum(saw(hz(n), t, 0.006) for n in notes) / len(notes)
    s = lp(s, cutoff, 4)
    env = np.minimum(1, t / 0.01) * np.clip((dur - t) / 0.05, 0, 1)
    return s * env * 0.20


def bass(n, dur):
    t = t_(dur)
    s = saw(hz(n), t, 0.0) * 0.6 + np.sin(2 * np.pi * hz(n) * t) * 0.6
    s = lp(s, 700) + (lp(s, 2600) - lp(s, 700)) * np.exp(-t * 18)  # pluck: bright attack, darker tail
    env = np.minimum(1, t / 0.004) * np.exp(-t * 6) * np.clip((dur - t) / 0.02, 0, 1)
    return np.tanh(s * env * 1.5) * 0.42


def sweep(dur):
    t = t_(dur); n = rng.standard_normal(len(t)); out = np.zeros_like(n); seg = int(SR * 0.04)
    for i in range(0, len(n), seg):
        c = 500 + 8000 * (i / len(n)) ** 2
        out[i:i + seg] = bp(n[i:i + seg + 64], c * 0.7, min(c * 1.5, 20000))[: len(out[i:i + seg])]
    return out * (t / dur) ** 2 * 0.22


# A major groove: Bm7 | E9 | Amaj7 | F#m7   (bass roots B1 E1 A1 F#1)
PROG = [([59, 62, 66, 69], 35), ([56, 62, 66, 68], 28), ([61, 64, 68, 69], 33), ([57, 61, 64, 66], 30)]
DROP = 2
END = BARS - 1
padL = np.zeros(N); padR = np.zeros(N)

for b in range(BARS):
    bt = b * BAR
    notes, root = PROG[b % 4]
    intro = b < DROP
    last = b == END
    # filter: opens through the intro, full on the drop, closes over the last bar
    if intro: cut = 600 + 1400 * (b + 0.5) / DROP
    elif last: cut = 1800
    else: cut = 4200
    # disco chord stabs on the off-beats ("and"), sidechained
    for s in (2, 6, 10, 14) if not last else (0,):
        dur = STEP * 1.6 if not last else BAR * 0.95
        put(chord(notes, dur, cut), bt + s * STEP, 1.0, -0.2 if s % 8 else 0.2, 0.0, buf=(padL, padR))
    if not intro and not last:
        # octave bass: 8ths alternating root / octave, ghost 16th pickups
        for s in range(0, 16, 2):
            n = root + (12 if s % 4 == 2 else 0)
            put(bass(n, STEP * 1.7), bt + s * STEP, 1.0)
        put(bass(root + 12, STEP * 0.8), bt + 15 * STEP, 0.6)
    if last:
        put(bass(root, BAR * 0.9), bt, 1.0)
    # drums
    for beat in range(4):
        at = bt + beat * BEAT
        if not (b == 0 and beat < 2):
            put(kick(), at, 1.0 if not intro else 0.75)
            i = int(at * SR); j = min(N, i + int(0.22 * SR))
            SC[i:j] = np.minimum(SC[i:j], 1 - 0.7 * np.exp(-np.arange(j - i) / SR * 14))
        if last and beat > 0: continue
        if not intro or b == DROP - 1:
            if beat in (1, 3): put(clap(), at, 1.0, 0, 0.25)
        put(ohat(), at + BEAT / 2, 0.9 if not intro else 0.5, 0.3)
    if not intro and not last:
        for s in range(16): put(shaker(), bt + s * STEP, 1.0 if s % 2 else 0.6, -0.4)
    if b == DROP - 1: put(sweep(BAR), bt, 1.0, 0, 0.2)

L += padL * SC; R += padR * SC
ir_t = t_(1.5)
ir = lp(rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 3.5), 6000)
wet = fftconvolve(REV + (padL + padR) * 0.15, ir)[:N] * 0.04
L += wet; R += wet
mix = np.stack([L, R], 1)
mix = hp(mix.T, 30).T
mix = np.tanh(mix * 1.15) / np.tanh(1.15)
fl = int(0.6 * SR); mix[-fl:] *= np.linspace(1, 0, fl)[:, None] ** 1.5
mix = mix / np.abs(mix).max() * 0.89
wavfile.write(OUT, SR, (mix * 32767).astype(np.int16))
print(f'ok bpm {60 / BEAT:.2f} bars {BARS} length {LENGTH:.3f}s')
