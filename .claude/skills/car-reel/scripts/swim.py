"""Detect Warp Stabilizer "swimming": non-rigid deformation that Warp adds on top of a rigid move.

python -I -X utf8 swim.py <beat_plan.json> <source_dir_with_cc_mov> <export.mp4> <beat_frames> [out.json]

For every 2nd frame of each shot: dense optical flow from the source frame to the exported frame, fit a similarity
transform (shift/scale/rotation) and keep the residual = what Warp bent. Reported per shot:
  swim    mean residual (px @ 270x480)          - how much the picture is bent
  wobble  frame-to-frame change of the residual  - how much the bending moves = visible "floating"
Without Warp both stay near the codec noise floor (~0.05-0.15).
"""
import sys, json, glob, subprocess
import numpy as np, cv2

W, H = 270, 480
FPS = 24000 / 1001
plan = json.load(open(sys.argv[1], encoding='utf-8'))
src_dir, export, BF = sys.argv[2], sys.argv[3], int(sys.argv[4])
out_json = sys.argv[5] if len(sys.argv) > 5 else None


def frames(path, t0, n):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', f'{t0:.4f}', '-i', path, '-map', '0:v:0', '-frames:v', str(n),
                                   '-vf', f'scale={W}:{H},format=gray', '-f', 'rawvideo', '-'])
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W)


ys, xs = np.mgrid[20:H - 20:10, 20:W - 20:10]
pts = np.stack([xs.ravel(), ys.ravel()], 1).astype(np.float32)
res = []
for i, p in enumerate(plan):
    n = p['f_out'] - p['f_in']
    src = sorted(glob.glob(f"{src_dir}/6N8A{p['clip']}_*.mov"))[0]
    A = frames(src, p['f_in'] / FPS, n)
    B = frames(export, p['seq_beat'] * BF / FPS, n)
    m = min(len(A), len(B))
    resid = []
    for k in range(1, m - 1, 2):
        fl = cv2.calcOpticalFlowFarneback(A[k], B[k], None, 0.5, 4, 25, 3, 5, 1.1, 0)
        d = fl[pts[:, 1].astype(int), pts[:, 0].astype(int)]
        M, _ = cv2.estimateAffinePartial2D(pts, pts + d, ransacReprojThreshold=2.0)
        pred = pts @ M[:, :2].T + M[:, 2]
        resid.append((pts + d) - pred)
    R = np.array(resid)                      # frames x points x 2
    swim = float(np.hypot(R[..., 0], R[..., 1]).mean())
    wob = float(np.hypot(*np.diff(R, axis=0).transpose(2, 0, 1)).mean()) if len(R) > 1 else 0.0
    res.append(dict(i=i, clip=p['clip'], label=p['label'], swim=round(swim, 3), wobble=round(wob, 3)))
    print(f"{i + 1:02d} {p['clip']} {p['label'][:18]:18s} swim {swim:6.3f}  wobble {wob:6.3f}")
if out_json:
    json.dump(res, open(out_json, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
