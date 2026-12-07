"""Original swing-jazz bed (walking bass, ride, brushes, Rhodes comping, vibes melody).

python -I make_jazz.py <out.wav> <length_seconds>
"""
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 48000
BPM = float(sys.argv[3]) if len(sys.argv) > 3 else 120.0
BEAT = 60 / BPM
BAR = 4 * BEAT
SW = 2 / 3                      # swing: off-beat 8th lands 2/3 through the beat
OUT, LENGTH = sys.argv[1], float(sys.argv[2]) + 1e-6
N = int(round(SR * LENGTH))
rng = np.random.default_rng(11)

L = np.zeros(N); R = np.zeros(N)
REV = np.zeros(N)               # reverb send (mono)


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


# ---------- instruments ----------
def upright(n, dur):
    t = t_(dur + 0.15); f = hz(n)
    s = np.sin(2 * np.pi * f * t) + 0.45 * np.sin(4 * np.pi * f * t) * np.exp(-t * 9) + 0.15 * np.sin(6 * np.pi * f * t) * np.exp(-t * 14)
    thump = lp(rng.standard_normal(len(t)), 400) * np.exp(-t * 60) * 0.6
    env = np.minimum(1, t / 0.006) * np.exp(-t * 3.2) * np.clip((dur + 0.15 - t) / 0.08, 0, 1)
    return np.tanh((s + thump) * env * 1.2) * 0.5


def rhodes(n, dur, vel=1.0):
    t = t_(dur + 0.4); f = hz(n)
    mod = np.sin(2 * np.pi * f * 14 * t) * np.exp(-t * 30) * 1.6 + np.sin(2 * np.pi * f * t) * 0.6 * np.exp(-t * 2)
    s = np.sin(2 * np.pi * f * t + mod)
    trem = 1 + 0.06 * np.sin(2 * np.pi * 4.5 * t)
    env = np.minimum(1, t / 0.003) * np.exp(-t * 1.6) * np.clip((dur + 0.4 - t) / 0.35, 0, 1)
    return s * env * trem * 0.11 * vel


def vibes(n, dur):
    t = t_(dur + 0.8); f = hz(n)
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 8) + 0.08 * np.sin(2 * np.pi * f * 10 * t) * np.exp(-t * 25)
    trem = 1 + 0.25 * np.sin(2 * np.pi * 5.5 * t)
    env = np.minimum(1, t / 0.002) * np.exp(-t * 1.4) * np.clip((dur + 0.8 - t) / 0.5, 0, 1)
    return s * env * trem * 0.16


def ride(strength=1.0):
    t = t_(1.2)
    n = rng.standard_normal(len(t))
    ping = sum(np.sin(2 * np.pi * f * t + p) for f, p in ((3150, 0), (4720, 1), (5900, 2), (7400, .5))) / 4
    s = hp(n, 5000) * np.exp(-t * 3.5) * 0.35 + ping * np.exp(-t * 7) * 0.5
    return s * 0.12 * strength


def brush(long=False):
    d = 0.32 if long else 0.12; t = t_(d)
    n = bp(rng.standard_normal(len(t)), 1500, 8000)
    env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** (1.5 if long else 0.6)
    return n * env * (0.05 if long else 0.07)


def hhpedal():
    t = t_(0.08)
    return hp(rng.standard_normal(len(t)), 6000) * np.exp(-t * 60) * 0.10


def kick_feather():
    t = t_(0.25)
    f = 55 + 30 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14) * 0.18


# ---------- harmony: chords per half bar (root midi for bass, rootless voicing) ----------
V = {
    'Gm7': (43, [58, 62, 65, 69]), 'C7': (36, [58, 62, 64, 69]), 'Fmaj7': (41, [57, 60, 64, 67]),
    'Dm7': (38, [60, 64, 65, 69]), 'G7': (43, [59, 64, 65, 69]), 'Am7': (45, [60, 64, 67, 71]),
    'D7': (38, [60, 64, 66, 71]), 'Bbmaj7': (46, [57, 60, 62, 65]), 'Ebmaj7': (39, [55, 58, 62, 65]),
    'F6': (41, [57, 60, 62, 65]),
}
LOOP = [('Fmaj7', 'Fmaj7'), ('Dm7', 'G7'), ('Gm7', 'C7'), ('Fmaj7', 'D7'),
        ('Gm7', 'Gm7'), ('C7', 'C7'), ('Am7', 'D7'), ('Gm7', 'C7'),
        ('Bbmaj7', 'Bbmaj7'), ('Ebmaj7', 'Ebmaj7'), ('Am7', 'D7'), ('Gm7', 'C7')]
n_bars = int(LENGTH / BAR + 1e-3)
bars = [LOOP[b % len(LOOP)] for b in range(n_bars)]
bars[-2] = ('Gm7', 'C7')
bars[-1] = ('F6', 'F6')
END_BAR = n_bars - 1

SCALE = {k: sorted({(x % 12) for x in v[1]} | {v[0] % 12}) for k, v in V.items()}


def bass_line():
    # walking quarters: chord tone on beat 1/3, approach note into next root
    for b, (c1, c2) in enumerate(bars):
        if b == END_BAR:
            put(upright(V['F6'][0], 2.5), b * BAR, 1.0); return
        halves = [c1, c2]
        for beat in range(4):
            ch = halves[beat // 2]
            root = V[ch][0]
            nxt = V[bars[b + 1][0]][0] if beat == 3 else V[halves[1]][0]
            if beat == 0 or (beat == 2 and c1 != c2):
                n = root
            elif beat in (1, 2):
                n = root + rng.choice([3, 4, 7]) if c1 == c2 or beat == 1 else root + 7
                n = root + (7 if rng.random() < .5 else (4 if 'maj' in ch or ch.endswith('7') and 'm' not in ch else 3))
            else:  # approach chromatically
                n = nxt + (1 if rng.random() < .5 else -1)
            while n > 52: n -= 12
            while n < 36: n += 12
            put(upright(n, BEAT * 0.92), b * BAR + beat * BEAT, 1.0 if beat in (0, 2) else 0.85)


def drums(full_from):
    for b in range(n_bars):
        bt = b * BAR
        if b == END_BAR:
            put(ride(1.4), bt, 1.0, .35, .2)
            for k in range(6): put(ride(0.5 + k * .1), bt + 0.5 + k * 0.12, .7, .35, .2)  # little roll swell
            put(kick_feather(), bt, 1.5)
            return
        intensity = 0.5 if b < full_from else 1.0
        for beat in range(4):
            at = bt + beat * BEAT
            put(ride(1.0 if beat in (1, 3) else 0.8), at, intensity, .35, .15)
            if beat in (1, 3):
                put(hhpedal(), at, intensity, .2)
                put(ride(0.55), at - BEAT * (1 - SW), intensity, .35, .15)  # the swung "da" before 2 and 4
            put(brush(long=True), at, intensity, -.15)
            if b >= full_from:
                put(kick_feather(), at, 1.0)
                if rng.random() < .18: put(brush(), at + BEAT * SW, 1.4, -.15)  # snare comp ghost


def comping(start_bar):
    for b in range(start_bar, n_bars):
        c1, c2 = bars[b]; bt = b * BAR
        if b == END_BAR:
            for n in V['F6'][1] + [69, 72]: put(rhodes(n, 2.6, 1.1), bt + 0.01 * (n % 5), 1, -.35, .35)
            return
        pattern = [(0, c1, .6), (1 + SW, c1 if c1 == c2 else c2, .5)] if rng.random() < .55 else \
                  [(SW - 1 + 1, c1, .45), (2, c2, .6), (3 + SW, c2, .35)]
        for beat_pos, ch, dur in pattern:
            vel = 0.85 + 0.3 * rng.random()
            for k, n in enumerate(V[ch][1]):
                put(rhodes(n, dur * BEAT * 2, vel), bt + beat_pos * BEAT + k * 0.006, 1, -.35, .3)


def melody(sections):
    # composed motif, varied per pass: swung 8ths, chord-tone targets, breaths between phrases
    motif = [(0, 2, 1.0), (1, 0, .5), (1 + SW, 1, .5), (2, 2, 1.5), (3 + SW, 3, .5)]
    for (a, b_) in sections:
        for b in range(a, b_):
            c1, c2 = bars[b]; bt = b * BAR
            if (b - a) % 4 == 3:  # breathe every 4th bar: one long note
                tone = max(V[c1][1]) + 12
                put(vibes(tone, BEAT * 2.5), bt, 1, .3, .4); continue
            for pos, deg, dur in motif:
                ch = c1 if pos < 2 else c2
                tones = sorted(V[ch][1])
                n = tones[(deg + (b % 3)) % len(tones)] + 12
                if rng.random() < .25: n += rng.choice([-2, 2, -1])
                if rng.random() < .12: continue
                put(vibes(n, dur * BEAT), bt + pos * BEAT, 1, .3, .4)


bass_line()
if n_bars >= 20:
    drums(full_from=2); comping(0); melody([(4, 12), (16, 24), (28, END_BAR - 1)])
else:  # short cut: one bar intro, melody straight after, ending chord
    drums(full_from=1); comping(0); melody([(1, END_BAR - 1)])

# room reverb
ir_t = t_(1.6)
ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 3.2)
ir = lp(ir, 5000)
wet = fftconvolve(REV, ir)[:N] * 0.06
L += wet; R += wet
mix = np.stack([L, R], 1)
mix = hp(mix.T, 35).T
fade = np.ones(N); fl = int(1.2 * SR); fade[-fl:] = np.linspace(1, 0, fl) ** 1.5
mix *= fade[:, None]
mix = mix / np.abs(mix).max() * 0.89
wavfile.write(OUT, SR, (mix * 32767).astype(np.int16))
print('ok', LENGTH, 'bars', n_bars)
