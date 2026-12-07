"""Grid-search grade for hard clips (interiors with bright windows) with a strict highlight limit.
Works on the 'rec709' version written by resolve_tune.py; keeps its per-channel WB from tune_log.json, then fixes
WB with secant steps (power < 1 makes WB offsets very sensitive).

python -X utf8 resolve_grid.py <project> <out_dir> <tune_log.json> "<clip>:<p1>:<p50>:<p99>[:<sec_into_clip>],..."
Score: |p1-t|, |p50-t|/3, p99 above target, and 2x the % of pixels >= 93 % above 1 %.
"""
import sys, os, time, json, subprocess, itertools
import numpy as np
import DaVinciResolveScript as dvr

project, out, log_path, spec = sys.argv[1:5]
PIVOT = 0.42
tg = {}
for x in spec.split(','):
    a = x.split(':'); tg[a[0]] = (float(a[1]), float(a[2]), float(a[3]), float(a[4]) if len(a) > 4 else None)
log = json.load(open(log_path))
r = dvr.scriptapp('Resolve'); pm = r.GetProjectManager(); p = pm.GetCurrentProject()
if p.GetName() != project: pm.SaveProject(); p = pm.LoadProject(project)
r.OpenPage('color'); time.sleep(2); tl = p.GetCurrentTimeline(); fps = 24
def tc(f): return '%02d:%02d:%02d:%02d' % (f // (3600 * fps), f // (60 * fps) % 60, f // fps % 60, f % fps)


def meas(png):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', png, '-vf', 'scale=540:960:flags=area,format=rgb24', '-f', 'rawvideo', '-'])
    F = np.frombuffer(raw, np.uint8).reshape(960, 540, 3).astype(np.float32) / 255
    y = 0.2126 * F[..., 0] + 0.7152 * F[..., 1] + 0.0722 * F[..., 2]; mx = F.max(-1); sat = mx - F.min(-1)
    neu = (sat < 0.1) & (y > 0.08) & (y < 0.85)
    return dict(p1=np.percentile(y, 1) * 100, p50=np.percentile(y, 50) * 100, p99=np.percentile(y, 99) * 100, hi=(mx >= 0.93).mean() * 100,
                wbR=(F[..., 0] - F[..., 1])[neu].mean() * 100 if neu.any() else 0, wbB=(F[..., 2] - F[..., 1])[neu].mean() * 100 if neu.any() else 0)


for it in tl.GetItemListInTrack('video', 1):
    name = it.GetName(); c = name[4:8]
    if c not in tg: continue
    P1, P50, P99, sec = tg[c]
    tl.SetCurrentTimecode(tc(it.GetStart() + int(sec * fps) if sec is not None else (it.GetStart() + it.GetEnd()) // 2)); time.sleep(1.2)
    cur = tl.GetCurrentVideoItem(); cur.LoadVersionByName('rec709', 0); time.sleep(0.8)
    wb = np.array(log[name]['final']['o']); wb = wb - wb[1]; n = [0]

    def ev(o, s, pw, w):
        off = o + w + PIVOT * (1 - s)
        cur.SetCDL({'NodeIndex': '3', 'Slope': f'{s} {s} {s}', 'Offset': ' '.join(f'{v:.4f}' for v in off), 'Power': f'{pw} {pw} {pw}', 'Saturation': '1'})
        time.sleep(0.7); png = os.path.join(out, f'{c}_g{n[0]}.png'); n[0] += 1
        p.ExportCurrentFrameAsStill(png); time.sleep(0.2); return meas(png)

    best = None
    GRID = [(-0.22, -0.16, -0.10, -0.04), (0.80, 0.90, 1.0), (0.45, 0.55, 0.70)] if os.environ.get("GRID") != "deep" else [(-0.34, -0.26, -0.18), (0.55, 0.65, 0.75), (0.30, 0.38, 0.46)]
    for o, s, pw in itertools.product(*GRID):
        m = ev(o, s, pw, wb)
        sc = max(abs(m['p1'] - P1), abs(m['p50'] - P50) / 3, max(0, m['p99'] - P99), 2 * max(0, m['hi'] - 1.0))
        if best is None or sc < best[0]: best = (sc, (o, s, pw), m)
    sc, (o, s, pw), m = best
    pts = []
    for k in range(5):  # WB secant
        m = ev(o, s, pw, wb); pts.append((wb.copy(), m['wbR'], m['wbB']))
        if abs(m['wbR']) < 0.8 and abs(m['wbB']) < 0.8: break
        if len(pts) > 1:
            (w0, r0, b0), (w1, r1, b1) = pts[-2], pts[-1]
            gR = (r1 - r0) / (w1[0] - w0[0]) if abs(w1[0] - w0[0]) > 1e-6 else 400
            gB = (b1 - b0) / (w1[2] - w0[2]) if abs(w1[2] - w0[2]) > 1e-6 else 400
        else: gR = gB = 400
        wb[0] -= m['wbR'] / gR; wb[2] -= m['wbB'] / gB
    log[name]['final']['o'] = wb.tolist(); log[name]['t3'] = dict(x=[o, s, pw], target=[P1, P50, P99], final={k: round(float(v), 2) for k, v in m.items()})
    print(c, {k: round(float(v), 1) for k, v in m.items()}, 'o', o, 's', s, 'pw', pw)
json.dump(log, open(log_path, 'w'), indent=1); print('saved', pm.SaveProject())
