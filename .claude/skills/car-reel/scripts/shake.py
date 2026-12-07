"""Per-frame camera motion + shake for each clip, and suggested in/out points.

python -I shake.py <clip_dir> <out_json>
Shake = jitter of global motion around its 0.5 s moving average (px at 270x480 scale).
"""
import sys, os, glob, json, subprocess
import numpy as np, cv2

W, H = 270, 480
src, out = sys.argv[1], sys.argv[2]
res = {}
PAT = sys.argv[3] if len(sys.argv) > 3 else '*.mov'
PRE = sys.argv[4] + ',' if len(sys.argv) > 4 else ''
for f in sorted(glob.glob(os.path.join(src, PAT))):
    name = os.path.basename(f)
    fps_s = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', f]).decode().strip()
    a, b = fps_s.splitlines()[0].strip(',').split('/'); fps = float(a) / float(b)
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f, '-map', '0:v:0', '-vf', f'{PRE}scale={W}:{H},format=gray', '-f', 'rawvideo', '-'])
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
    win = cv2.createHanningWindow((W, H), cv2.CV_32F)
    dx, dy, sharp, lum = [0.0], [0.0], [], []
    for i in range(len(fr)):
        sharp.append(float(cv2.Laplacian(fr[i], cv2.CV_32F).var()))
        lum.append(float(fr[i].mean()))
        if i:
            (x, y), _ = cv2.phaseCorrelate(fr[i - 1], fr[i], win)
            dx.append(x); dy.append(y)
    dx, dy = np.array(dx), np.array(dy)
    k = max(3, int(round(fps * 0.5)) | 1)
    ker = np.ones(k) / k
    sx = np.convolve(dx, ker, 'same'); sy = np.convolve(dy, ker, 'same')
    jitter = np.hypot(dx - sx, dy - sy)
    speed = np.hypot(sx, sy)
    jit_s = np.convolve(jitter, np.ones(k) / k, 'same')
    sharp = np.array(sharp); sh_n = sharp / np.median(sharp)
    n = len(fr); dur = n / fps
    # stable core: jitter below threshold, speed sane, not blurred
    thr = max(0.35, float(np.median(jit_s)) * 1.8)
    good = (jit_s < thr) & (speed < 6) & (sh_n > 0.45)
    # in = first index after which 0.5 s stays good; out = last such from end
    run = int(fps * 0.5)
    def first_good(arr):
        for i in range(len(arr) - run):
            if arr[i:i + run].all():
                return i
        return 0
    i_in = first_good(good)
    i_out = len(good) - first_good(good[::-1])
    # per-quarter-second summary for the report
    q = int(fps / 4)
    summ = [dict(t=round(j / fps, 2), jit=round(float(jitter[j:j + q].mean()), 2), spd=round(float(speed[j:j + q].mean()), 2), sharp=round(float(sh_n[j:j + q].mean()), 2), lum=round(float(np.mean(lum[j:j + q])), 1)) for j in range(0, n, q)]
    res[name] = dict(fps=fps, frames=n, dur=round(dur, 3), thr=round(thr, 2), suggest_in=round(i_in / fps, 2), suggest_out=round(i_out / fps, 2), timeline=summ)
    print(f'{name:28s} dur {dur:6.2f}  in {i_in / fps:5.2f}  out {i_out / fps:5.2f}  medJit {np.median(jit_s):.2f}  maxJit {jit_s.max():.2f}')
json.dump(res, open(out, 'w'), indent=1)
