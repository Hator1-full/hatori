"""Rec.709 technical check of graded clips / stills: exposure, contrast, clipping, white balance, saturation.

python -I -X utf8 scopes.py <file or glob> [...]        # videos: 5 frames spread over the clip; images: as is
Per item (8-bit full-range Rec.709 luma Y'):
  p1/p50/p99   luma percentiles (0-100 %)  - black point / mids / highlights
  clip%        pixels with any channel >= 99 %   (blown highlights)
  crush%       pixels with luma <= 2 %           (crushed shadows)
  sat          mean chroma (0-100)
  wbR/wbB      mean R-G and B-G on near-neutral pixels (sat < 10 %), in % of range; >0 = warm/red, >0 B = cold/blue
Targets for a natural Rec.709 car shot: p1 2-8, p50 30-55, p99 88-96, clip% < 0.5 (specular glints only), crush% < 1,
|wbR|,|wbB| < 1.5 on overcast neutrals.
"""
import sys, glob, os, subprocess, json
import numpy as np

W, H = 270, 480


def load_frames(path):
    ext = os.path.splitext(path)[1].lower()
    if ext in ('.jpg', '.jpeg', '.png', '.tif', '.tiff', '.dpx', '.bmp'):
        ts = [None]
    else:
        d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]).decode().split()[0])
        ts = [d * k for k in (0.15, 0.35, 0.5, 0.65, 0.85)]
    out = []
    for t in ts:
        cmd = ['ffmpeg', '-v', 'error'] + (['-ss', f'{t:.3f}'] if t is not None else []) + ['-i', path, '-map', '0:v:0', '-frames:v', '1',
               '-vf', f'scale={W}:{H}:flags=area,format=rgb24', '-f', 'rawvideo', '-']
        raw = subprocess.check_output(cmd)
        out.append(np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.float32) / 255)
    return np.stack(out)


def measure(F):
    r, g, b = F[..., 0], F[..., 1], F[..., 2]
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    mx = F.max(-1); mn = F.min(-1)
    sat = (mx - mn)
    neutral = (sat < 0.10) & (y > 0.15) & (y < 0.9)
    m = dict(p1=np.percentile(y, 1) * 100, p50=np.percentile(y, 50) * 100, p99=np.percentile(y, 99) * 100,
             clip=(mx >= 0.99).mean() * 100, crush=(y <= 0.02).mean() * 100, sat=sat.mean() * 100,
             wbR=((r - g)[neutral].mean() * 100) if neutral.any() else 0.0,
             wbB=((b - g)[neutral].mean() * 100) if neutral.any() else 0.0)
    return {k: round(float(v), 2) for k, v in m.items()}


def flags(m):
    f = []
    if m['p1'] < 1.5: f.append('blacks crushed')
    if m['p1'] > 10: f.append('blacks lifted/flat')
    if m['p50'] < 28: f.append('dark')
    if m['p50'] > 58: f.append('bright')
    if m['p99'] > 97 or m['clip'] > 0.5: f.append('highlights clipped')
    if m['p99'] < 82: f.append('dull highlights')
    if m['crush'] > 1: f.append('shadow crush')
    if abs(m['wbR']) > 1.5 or abs(m['wbB']) > 1.5: f.append('WB cast')
    if m['p99'] - m['p1'] < 75: f.append('low contrast')
    return ', '.join(f) or 'ok'


items = []
for a in sys.argv[1:]:
    items += sorted(glob.glob(a)) or [a]
res = {}
print(f"{'file':34s} {'p1':>5s} {'p50':>5s} {'p99':>5s} {'clip%':>6s} {'crush%':>6s} {'sat':>5s} {'wbR':>5s} {'wbB':>5s}  flags")
for p in items:
    m = measure(load_frames(p)); res[os.path.basename(p)] = m
    print(f"{os.path.basename(p)[:34]:34s} {m['p1']:5.1f} {m['p50']:5.1f} {m['p99']:5.1f} {m['clip']:6.2f} {m['crush']:6.2f} {m['sat']:5.1f} {m['wbR']:+5.1f} {m['wbB']:+5.1f}  {flags(m)}")
if os.environ.get('SCOPES_JSON'):
    json.dump(res, open(os.environ['SCOPES_JSON'], 'w'), indent=1)
