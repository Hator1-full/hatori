"""Visible shake = how far the picture wanders from a smooth camera path, measured on the trajectory.

python -I -X utf8 sway.py <video> <t0> <frames> [label]
python -I -X utf8 sway.py --plan <beat_plan.json> <export.mp4> <beat_frames>   # every shot of an exported reel
python -I -X utf8 sway.py --scan <clip> [win_frames]                           # best windows inside one clip

Global motion per frame (phase correlation at 270x480) is integrated into a camera path; the intended move is a
quadratic fit over the shot. Reported in px of a 1080x1920 frame:
  sway  RMS distance of the real path from the smooth path   (handheld bob, what the eye calls "shaky")
  peak  largest excursion
Rough scale: < 2 px steady, 2-4 light shake (Warp 10-15% can fix), > 4-5 strong (do not use the shot).
"""
import sys, json, subprocess
import numpy as np, cv2

W, H = 270, 480
SCALE = 1080 / W
FPS = 24000 / 1001


def frames(path, t0, n):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', f'{t0:.4f}', '-i', path, '-map', '0:v:0', '-frames:v', str(n),
                                   '-vf', f'scale={W}:{H},format=gray', '-f', 'rawvideo', '-'])
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)


def path_of(fr):
    win = cv2.createHanningWindow((W, H), cv2.CV_32F)
    v = [cv2.phaseCorrelate(fr[i - 1], fr[i], win)[0] for i in range(1, len(fr))]
    return np.vstack([[0, 0], np.cumsum(np.array(v), 0)])


def sway_of(p):
    t = np.arange(len(p))
    dev = np.stack([p[:, j] - np.polyval(np.polyfit(t, p[:, j], 2), t) for j in range(2)], 1) * SCALE
    d = np.hypot(dev[:, 0], dev[:, 1])
    return float(np.sqrt((d ** 2).mean())), float(d.max())


def verdict(s):
    return 'steady' if s < 2 else ('light' if s < 4.5 else 'STRONG')


if sys.argv[1] == '--plan':
    plan = json.load(open(sys.argv[2], encoding='utf-8')); vid = sys.argv[3]; bf = int(sys.argv[4])
    for i, p in enumerate(plan):
        n = p['f_out'] - p['f_in']
        s, m = sway_of(path_of(frames(vid, p['seq_beat'] * bf / FPS + 1 / FPS, n - 2)))
        print(f"{i + 1:02d} {p['clip']} {p['label'][:18]:18s} sway {s:5.2f}px  peak {m:5.2f}px  {verdict(s)}")
elif sys.argv[1] == '--scan':
    clip = sys.argv[2]; win = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    fr = frames(clip, 0, 100000); p = path_of(fr)
    res = []
    for s0 in range(0, len(p) - win, 4):
        s, m = sway_of(p[s0:s0 + win]); res.append((s, s0))
    res.sort()
    print(' '.join(f'{s0 / FPS:.2f}s:{s:.2f}' for s, s0 in res[:8]))
else:
    s, m = sway_of(path_of(frames(sys.argv[1], float(sys.argv[2]), int(sys.argv[3]))))
    print(f"{sys.argv[4] if len(sys.argv) > 4 else ''} sway {s:.2f}px peak {m:.2f}px {verdict(s)}")
