"""Closed-loop technical grade in Resolve: per clip, on a NEW local colour version, adjust one node's CDL
(offset = exposure, slope around a pivot = contrast/black point, per-channel offset = white balance)
until a graded still measures inside Rec.709 targets. The user's original version is left untouched.

python -X utf8 resolve_tune.py <project> <out_dir> [node_index=3] [version_name=rec709]
Targets: blacks p1 ~4.5 %, mids p50 by shot type (exterior w/ sky 55, close-up 50, interior 32), p99 <= 94 %, clip < 0.5 %,
neutral R-G / B-G within +-1 %.
"""
import sys, os, time, json, subprocess
import numpy as np
import DaVinciResolveScript as dvr

project_name, out_dir = sys.argv[1], sys.argv[2]
NODE = int(sys.argv[3]) if len(sys.argv) > 3 else 3
VER = sys.argv[4] if len(sys.argv) > 4 else 'rec709'
os.makedirs(out_dir, exist_ok=True)
r = dvr.scriptapp('Resolve'); pm = r.GetProjectManager()
p = pm.GetCurrentProject()
if p.GetName() != project_name:
    pm.SaveProject(); p = pm.LoadProject(project_name)
r.OpenPage('color'); time.sleep(2)
tl = p.GetCurrentTimeline(); fps = 24


def tc(f): return '%02d:%02d:%02d:%02d' % (f // (3600 * fps), f // (60 * fps) % 60, f // fps % 60, f % fps)


def measure(png):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', png, '-vf', 'scale=270:480:flags=area,format=rgb24', '-f', 'rawvideo', '-'])
    F = np.frombuffer(raw, np.uint8).reshape(480, 270, 3).astype(np.float32) / 255
    rr, g, b = F[..., 0], F[..., 1], F[..., 2]
    y = 0.2126 * rr + 0.7152 * g + 0.0722 * b
    sat = F.max(-1) - F.min(-1)
    neu = (sat < 0.10) & (y > 0.15) & (y < 0.9)
    return dict(p1=np.percentile(y, 1) * 100, p50=np.percentile(y, 50) * 100, p99=np.percentile(y, 99) * 100,
                clip=(F.max(-1) >= 0.99).mean() * 100, wbR=(rr - g)[neu].mean() * 100 if neu.any() else 0.0,
                wbB=(b - g)[neu].mean() * 100 if neu.any() else 0.0, sat=sat.mean() * 100)


def target_mid(m0):
    if m0['p50'] < 30: return 32.0          # interior / dark close-up: readable, still moody
    if m0['p99'] - m0['p50'] < 22: return 55.0  # big bright sky in frame
    return 50.0


PIVOT = 0.42
log = {}
for it in tl.GetItemListInTrack('video', 1):
    name = it.GetName(); base = os.path.splitext(name)[0]
    tl.SetCurrentTimecode(tc((it.GetStart() + it.GetEnd()) // 2)); time.sleep(1.2)
    cur = tl.GetCurrentVideoItem()
    if cur.GetName() != name:
        print('skip, playhead not on', name); continue
    versions = cur.GetVersionNameList(0) or []
    if VER not in versions:
        cur.AddVersion(VER, 0)
    cur.LoadVersionByName(VER, 0); time.sleep(0.8)
    g = cur.GetNodeGraph(1)
    o = np.zeros(3); s = 1.0
    hist = []
    for k in range(9):
        off = o + PIVOT * (1 - s)
        cur.SetCDL({'NodeIndex': str(NODE), 'Slope': f'{s:.4f} {s:.4f} {s:.4f}', 'Offset': ' '.join(f'{v:.4f}' for v in off),
                    'Power': '1 1 1', 'Saturation': '1'})
        time.sleep(0.8)
        png = os.path.join(out_dir, f'{base}_it{k}.png')
        p.ExportCurrentFrameAsStill(png); time.sleep(0.3)
        m = measure(png)
        if k == 0:
            m0 = dict(m); tmid = target_mid(m0)
        hist.append({kk: round(float(vv), 2) for kk, vv in m.items()} | dict(o=[round(float(x), 4) for x in o], s=round(s, 4)))
        e_mid = tmid - m['p50']; e_blk = 4.5 - m['p1']
        hl = max(0.0, m['p99'] - 94) + 3 * max(0.0, m['clip'] - 0.5)
        done = abs(e_mid) < 2.5 and abs(e_blk) < 1.2 and hl == 0 and abs(m['wbR']) < 1 and abs(m['wbB']) < 1
        if done: break
        o += 0.0035 * e_mid - 0.004 * hl                       # exposure (log offset)
        s = float(np.clip(s - 0.025 * e_blk - 0.01 * hl, 0.85, 1.35))  # contrast: lifted blacks -> more slope
        o[0] -= 0.0025 * m['wbR']; o[2] -= 0.0025 * m['wbB']    # white balance
        o = np.clip(o, -0.25, 0.25)
    final = hist[-1]
    log[name] = dict(target_mid=tmid, start=hist[0], final=final, iterations=len(hist))
    print(f"{name[:24]:24s} p50 {hist[0]['p50']:5.1f}->{final['p50']:5.1f} (t {tmid})  p1 {hist[0]['p1']:4.1f}->{final['p1']:4.1f}  "
          f"p99 {hist[0]['p99']:4.1f}->{final['p99']:4.1f}  wb {hist[0]['wbR']:+.1f}/{hist[0]['wbB']:+.1f}->{final['wbR']:+.1f}/{final['wbB']:+.1f}  "
          f"slope {final['s']}  off {final['o']}  it {len(hist)}")
json.dump(log, open(os.path.join(out_dir, 'tune_log.json'), 'w'), indent=1)
print('saved', pm.SaveProject())
