"""Pick the steadiest source window for each beat-length shot.

python -I beat_plan.py qa/shake.json qa/beat_plan.json
Beat = 12 frames at 23.976 fps (119.88 BPM) so every cut is frame-exact.
"""
import sys, json
import numpy as np

FPS = 24000 / 1001
BEAT_F = int(sys.argv[3]) if len(sys.argv) > 3 else 12
shake = json.load(open(sys.argv[1]))
TRIM = {'6191': (0.3, 8.5), '6192': (1.9, 8.3), '6193': (0.6, 14.0), '6194': (0.9, 7.6), '6195': (1.4, 7.2),
        '6196': (2.0, 8.1), '6197': (1.6, 8.2), '6198': (2.3, 5.1), '6199': (11.0, 19.1), '6200': (3.1, 8.4), '6201': (1.9, 9.1)}
# (clip, beats, label) in story order: approach, light, angles, rear, logos, cabin, hero ending
SHOTS = [('6191', 4, 'подъезд'), ('6197', 2, 'фара'), ('6192', 2, '3/4 перед'), ('6193', 4, 'облёт'),
         ('6194', 2, 'корма'), ('6195', 2, 'логотип сзади'), ('6196', 2, 'логотип капот'),
         ('6198', 2, 'приборка'), ('6200', 4, 'салон'), ('6199', 4, 'консоль'), ('6201', 2, 'шайба'),
         ('6193', 6, 'финал')]
if len(sys.argv) > 4:  # override: "clip:beats:label,clip:beats:label,..."
    SHOTS = [(a, int(b), c) for a, b, c in (x.split(':') for x in sys.argv[4].split(','))]
used = {}
plan, t_beats = [], 0
for clip, beats, label in SHOTS:
    key = next(k for k in shake if k.startswith('6N8A' + clip))
    tl = shake[key]['timeline']
    ts = np.array([e['t'] for e in tl]); score = np.array([e['jit'] + 0.05 * e['spd'] + (0.5 if e['sharp'] < 0.6 else 0) for e in tl])
    dur = beats * BEAT_F / FPS
    if clip in TRIM and shake[key].get('dur', 0) and key.endswith('.mov'):
        a, b = TRIM[clip]
    else:  # derive trims from the shake analysis, with a safety margin
        a = max(shake[key]['suggest_in'], 0.3); b = min(shake[key]['suggest_out'], shake[key]['dur'] - 0.4)
    best = None
    for start in np.arange(a, b - dur + 1e-6, 1 / FPS * 2):
        if any(not (start + dur <= u0 or start >= u1) for u0, u1 in used.get(clip, [])):
            continue
        m = (ts >= start) & (ts < start + dur)
        s = score[m].mean() if m.any() else 9
        if best is None or s < best[0] - 1e-9:
            best = (s, start)
    s, start = best
    f_in = int(np.ceil(start * FPS))
    f_out = f_in + beats * BEAT_F
    used.setdefault(clip, []).append((f_in / FPS, f_out / FPS))
    plan.append(dict(clip=clip, file=key, label=label, beats=beats, seq_beat=t_beats,
                     f_in=f_in, f_out=f_out, in_s=round((f_in + 0.25) / FPS, 4), out_s=round((f_out + 0.25) / FPS, 4), score=round(float(s), 3)))
    t_beats += beats
for p in plan:
    print(f"{p['seq_beat']:3d}b  {p['clip']} {p['label']:14s} {p['f_in'] / FPS:6.2f}-{p['f_out'] / FPS:6.2f}s  score {p['score']}")
print('total beats', t_beats, 'seconds', round(t_beats * BEAT_F / FPS, 3))
json.dump(plan, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
