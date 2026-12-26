# Realistyczne odciski palców (smugi na szkle): szum prowadzony filtrami Gabora po polu orientacji. python3 make_odcisk.py <out_dir> [ile]
import sys, numpy as np
from scipy.signal import fftconvolve
from scipy.ndimage import gaussian_filter as G, rotate
from PIL import Image
W, H = 380, 472; out, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 3
Y, X = np.mgrid[0:H, 0:W].astype(float)
for k in range(n):
    r = np.random.default_rng(40 + k)
    cx, cy = W / 2 + r.uniform(-14, 14), H * .43 + r.uniform(-14, 14); dx, dy = [(-95, 150), (100, 160), (-80, 170)][k % 3]
    th = .5 * (np.arctan2(Y - cy, X - cx) * 2 - np.arctan2(Y - cy - dy, X - cx - dx) - np.arctan2(Y - cy - dy, X - cx + dx)) + G(r.normal(size=(H, W)), 60) * 9
    th = np.mod(th, np.pi); lam = 12; g = np.arange(-15, 16); gx, gy = np.meshgrid(g, g); N = 16
    ker = [np.exp(-(gx**2 + gy**2) / (2 * 4.6**2)) * np.cos(2 * np.pi * (-gx * np.sin(a) + gy * np.cos(a)) / lam) for a in np.arange(N) * np.pi / N]; ker = [q - q.mean() for q in ker]
    im = r.normal(size=(H, W)) * .6; idx = np.round(th / np.pi * N).astype(int) % N
    for _ in range(7):
        st = np.stack([fftconvolve(im, q, mode='same') for q in ker]); im = np.tanh(np.take_along_axis(st, idx[None], 0)[0] * .06)
    e = ((X - W / 2) / (W * .455))**2 + ((Y - H / 2) / (H * .47))**2 + G(r.normal(size=(H, W)), 26) * 3.2
    press = np.clip(1.25 - 1.25 * e, 0, 1)**.55; blot = np.clip(.72 + G(r.normal(size=(H, W)), 20) * 7, .12, 1); pores = 1 - .5 * (G(r.normal(size=(H, W)), 1.1) > .42)
    a = G(np.clip(im * .75 + .28, 0, 1) * pores, .7) * press * blot * .8 + press * .10
    Image.fromarray(np.dstack([np.full((H, W, 3), 255, np.uint8), np.clip(a * 255, 0, 255).astype(np.uint8)])).save(f'{out}/odcisk{k + 1}.png')
