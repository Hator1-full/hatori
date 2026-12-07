"""Compare camera motion of each shot before stabilization (source window) and after (exported reel).

python -I -X utf8 wobble.py <beat_plan.json> <source_dir_with_cc_mov> <export.mp4> <beat_frames> [out.json]

Per shot and per version it reports:
  jit   high-frequency shake: global motion minus its 0.5 s moving average (px @ 270x480)
  float slow sway: global velocity minus a straight-line (constant speed) fit, 0.3-3 Hz band (px/frame)
  jello regions disagreeing: std of 3x3 regional motion around the global motion (px/frame) - Warp's rubbery look
A shot is flagged when the export is worse than the source on float or jello, or still shaky.
"""
import sys, json, subprocess
import numpy as np, cv2

W, H = 270, 480
FPS = 24000 / 1001
plan = json.load(open(sys.argv[1], encoding='utf-8'))
src_dir, export, BF = sys.argv[2], sys.argv[3], int(sys.argv[4])
out_json = sys.argv[5] if len(sys.argv) > 5 else None


def frames(path, t0, n):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', f'{t0:.4f}', '-i', path, '-map', '0:v:0', '-frames:v', str(n),
                                   '-vf', f'scale={W}:{H},format=gray', '-f', 'rawvideo', '-'])
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)


def motion(fr):
    win = cv2.createHanningWindow((W, H), cv2.CV_32F)
    rw, rh = W // 3, H // 3
    rwin = cv2.createHanningWindow((rw, rh), cv2.CV_32F)
    g, reg = [], []
    for i in range(1, len(fr)):
        (dx, dy), _ = cv2.phaseCorrelate(fr[i - 1], fr[i], win)
        g.append((dx, dy))
        rr = []
        for a in range(3):
            for b in range(3):
                p0 = fr[i - 1][a * rh:(a + 1) * rh, b * rw:(b + 1) * rw]; p1 = fr[i][a * rh:(a + 1) * rh, b * rw:(b + 1) * rw]
                (x, y), resp = cv2.phaseCorrelate(p0, p1, rwin)
                rr.append((x, y, resp))
        reg.append(rr)
    return np.array(g), np.array(reg)


def metrics(fr):
    g, reg = motion(fr)
    k = max(3, int(FPS * 0.5) | 1)
    sm = np.stack([np.convolve(g[:, j], np.ones(k) / k, 'same') for j in range(2)], 1)
    jit = float(np.hypot(*(g - sm).T)[k // 2:-k // 2].mean())
    t = np.arange(len(g))
    fl = []
    for j in range(2):  # sway: velocity minus linear trend, smoothed (removes jitter) -> slow oscillation
        res = sm[:, j] - np.polyval(np.polyfit(t, sm[:, j], 1), t)
        fl.append(res[k // 2:-k // 2])
    flt = float(np.hypot(*fl).std())
    good = reg[:, :, 2] > 0.08  # only regions with texture
    dev = np.hypot(reg[:, :, 0] - g[:, None, 0], reg[:, :, 1] - g[:, None, 1])
    jel = float(np.nanmean(np.where(good, dev, np.nan)))
    return dict(jit=round(jit, 3), float=round(flt, 3), jello=round(jel, 3))


res = []
print(f"{'shot':26s} {'src jit/float/jello':>24s}   {'warp jit/float/jello':>24s}  verdict")
for i, p in enumerate(plan):
    n = p['f_out'] - p['f_in']
    src = next(iter(sorted(__import__('glob').glob(f"{src_dir}/6N8A{p['clip']}_*.mov"))))
    a = metrics(frames(src, p['f_in'] / FPS, n))
    b = metrics(frames(export, p['seq_beat'] * BF / FPS + 1 / FPS, n - 2))
    worse = (b['float'] > a['float'] * 1.25 + 0.02) or (b['jello'] > a['jello'] * 1.2 + 0.03)
    shaky = b['jit'] > 0.12
    verdict = 'WARP HURTS' if worse else ('STILL SHAKY' if shaky else 'ok')
    gain = a['jit'] - b['jit']
    res.append(dict(i=i, clip=p['clip'], label=p['label'], src=a, warp=b, verdict=verdict, jit_gain=round(gain, 3)))
    print(f"{i + 1:02d} {p['clip']} {p['label'][:18]:18s} {a['jit']:6.3f}/{a['float']:6.3f}/{a['jello']:6.3f}   {b['jit']:6.3f}/{b['float']:6.3f}/{b['jello']:6.3f}  {verdict}")
if out_json:
    json.dump(res, open(out_json, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
