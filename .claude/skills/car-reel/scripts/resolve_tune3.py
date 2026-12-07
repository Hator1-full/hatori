"""Three-control refinement for hard clips (bright windows + dark interior, glossy close-ups).
Controls on one node's CDL: offset (black point), slope around a pivot (highlights), power (mid-tones).
Newton steps with a finite-difference Jacobian on measured graded stills. Keeps the per-channel WB deltas from
resolve_tune.py's log. Works on the existing colour version (default 'rec709').

python -X utf8 resolve_tune3.py <project> <out_dir> <tune_log.json> "<clip>:<p1>:<p50>:<p99>,..." [node=3] [version=rec709]
"""
import sys, os, time, json, subprocess
import numpy as np
import DaVinciResolveScript as dvr

project_name, out_dir, log_path, spec = sys.argv[1:5]
NODE = int(sys.argv[5]) if len(sys.argv) > 5 else 3
VER = sys.argv[6] if len(sys.argv) > 6 else 'rec709'
PIVOT = 0.42
targets = {c: np.array([float(a), float(b), float(d)]) for c, a, b, d in (x.split(':') for x in spec.split(','))}
prev = json.load(open(log_path))
r = dvr.scriptapp('Resolve'); pm = r.GetProjectManager(); p = pm.GetCurrentProject()
if p.GetName() != project_name: pm.SaveProject(); p = pm.LoadProject(project_name)
r.OpenPage('color'); time.sleep(2)
tl = p.GetCurrentTimeline(); fps = 24
def tc(f): return '%02d:%02d:%02d:%02d' % (f // (3600 * fps), f // (60 * fps) % 60, f // fps % 60, f % fps)


def measure(png):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', png, '-vf', 'scale=270:480:flags=area,format=rgb24', '-f', 'rawvideo', '-'])
    F = np.frombuffer(raw, np.uint8).reshape(480, 270, 3).astype(np.float32) / 255
    y = 0.2126 * F[..., 0] + 0.7152 * F[..., 1] + 0.0722 * F[..., 2]
    sat = F.max(-1) - F.min(-1); neu = (sat < 0.1) & (y > 0.15) & (y < 0.9)
    return dict(p1=np.percentile(y, 1) * 100, p50=np.percentile(y, 50) * 100, p99=np.percentile(y, 99) * 100,
                clip=(F.max(-1) >= 0.99).mean() * 100,
                wbR=(F[..., 0] - F[..., 1])[neu].mean() * 100 if neu.any() else 0.0,
                wbB=(F[..., 2] - F[..., 1])[neu].mean() * 100 if neu.any() else 0.0)


for it in tl.GetItemListInTrack('video', 1):
    name = it.GetName(); clip = name[4:8]
    if clip not in targets: continue
    T = targets[clip]
    tl.SetCurrentTimecode(tc((it.GetStart() + it.GetEnd()) // 2)); time.sleep(1.2)
    cur = tl.GetCurrentVideoItem(); cur.LoadVersionByName(VER, 0); time.sleep(0.8)
    wb = np.array(prev[name]['final']['o']); wb = wb - wb[1]          # keep channel balance only
    n = [0]

    def ev(x):
        o, s, pw = x
        off = o + wb + PIVOT * (1 - s)
        cur.SetCDL({'NodeIndex': str(NODE), 'Slope': f'{s:.4f} {s:.4f} {s:.4f}', 'Offset': ' '.join(f'{v:.4f}' for v in off),
                    'Power': f'{pw:.4f} {pw:.4f} {pw:.4f}', 'Saturation': '1'})
        time.sleep(0.8)
        png = os.path.join(out_dir, f'{name[:8]}_t3_{n[0]}.png'); n[0] += 1
        p.ExportCurrentFrameAsStill(png); time.sleep(0.3)
        m = measure(png); return np.array([m['p1'], m['p50'], m['p99']]), m

    x = np.array([0.0, 1.0, 1.0]); y, m = ev(x)
    steps = np.array([0.03, 0.08, 0.10]); J = np.zeros((3, 3))
    for j in range(3):
        xj = x.copy(); xj[j] += steps[j]; yj, _ = ev(xj); J[:, j] = (yj - y) / steps[j]
    best = (np.abs((y - T) / [1, 2.5, 1.5]).max(), x.copy(), m)
    for k in range(6):
        e = T - y
        if np.all(np.abs(e) < [1.0, 2.5, 1.5]) and m['clip'] < 0.5: break
        dx = np.linalg.lstsq(J, e, rcond=None)[0]
        dx = np.clip(dx, [-0.08, -0.15, -0.2], [0.08, 0.15, 0.2])
        x2 = np.clip(x + dx, [-0.3, 0.7, 0.5], [0.3, 1.6, 1.8])
        y2, m2 = ev(x2)
        dy = y2 - y; s = x2 - x
        if np.dot(s, s) > 1e-9: J += np.outer(dy - J @ s, s) / np.dot(s, s)    # Broyden update
        x, y, m = x2, y2, m2
        sc = np.abs((y - T) / [1, 2.5, 1.5]).max()
        if sc < best[0]: best = (sc, x.copy(), m)
    _, x, m = best
    ev(x)  # leave the best setting applied
    prev[name]['t3'] = dict(x=[round(float(v), 4) for v in x], target=T.tolist(), final={k: round(float(v), 2) for k, v in m.items()})
    print(f"{name[:12]} target p1/p50/p99 {T.tolist()} -> {m['p1']:.1f}/{m['p50']:.1f}/{m['p99']:.1f} clip {m['clip']:.2f} wb {m['wbR']:+.1f}/{m['wbB']:+.1f}  offset {x[0]:+.3f} slope {x[1]:.3f} power {x[2]:.3f}")
json.dump(prev, open(log_path, 'w'), indent=1)
print('saved', pm.SaveProject())
