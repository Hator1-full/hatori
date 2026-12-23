"""Warstwy strony OKTAN dla pierwszego ekranu 3D → img/3d/ok-*.webp. Wypisuje też PARTS do hero3d.js.
Wymaga: playwright (Chrome), pillow, numpy, scipy. Uruchom: python js/src/tekstury.py"""
import functools, http.server, io, threading
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
from scipy import ndimage as nd

SITES = Path(__file__).resolve().parents[3]; OUT = SITES / 'szkico/img/3d'


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(SITES)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{srv.server_port}/oktan/'
STOP = '*{animation:none!important;transition:none!important}'
BG = '.top,.hero-in,.dock,.bar{visibility:hidden!important}'
UI = 'html,body,.hero{background:transparent!important}.hero-media,.hero~*{visibility:hidden!important}'
SEL = ['.logo', '.menu a:nth-child(1)', '.menu a:nth-child(2)', '.menu a:nth-child(3)', '.menu .btn', '.hero h1 .ln:nth-of-type(2)', '.hero h1 .ln:nth-of-type(3)', '.hero-lead', '.hero-cta .btn:nth-child(1)', '.hero-cta .btn:nth-child(2)', '.hero-facts']

with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome')
    def shot(w, h, dpr, css='', rects=False):
        g = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=dpr, reduced_motion='reduce')
        g.goto(URL, wait_until='networkidle'); g.add_style_tag(content=STOP + css); g.wait_for_timeout(900)
        im = Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert('RGBA')
        r = g.evaluate('''s=>s.map(q=>{let e=document.querySelector(q),r;if(q.includes('.ln')){r=document.createRange();r.selectNodeContents(e.querySelector('.on')||e);const a=r.getBoundingClientRect(),o=e.getBoundingClientRect();return [o.left,o.top,a.right-o.left,o.height]}r=e.getBoundingClientRect();return [r.left,r.top,r.width,r.height]})''', SEL) if rects else None
        g.close(); return im, r
    bg, _ = shot(1440, 900, 1.25, BG); ui, rects = shot(1440, 900, 1.25, UI, True); mob, _ = shot(390, 844, 1.5)
    b.close()

rng = np.random.default_rng(4)
def wobble(a, amp, s):  # ręka lekko drży
    y, x = np.mgrid[:a.shape[0], :a.shape[1]].astype(float)
    d = [nd.gaussian_filter(rng.standard_normal(a.shape), s) for _ in 'xy']
    return nd.map_coordinates(a, [y + d[0] / d[0].std() * amp, x + d[1] / d[1].std() * amp], order=1, mode='nearest')
def pencil(alpha):
    a = np.clip(alpha, 0, 1); im = np.zeros((*a.shape, 4), np.uint8); im[..., :3] = (34, 34, 38); im[..., 3] = a * 255
    return Image.fromarray(im)
def grad(a, s): return np.hypot(nd.gaussian_filter(a, s, order=(0, 1)), nd.gaussian_filter(a, s, order=(1, 0)))

g = np.asarray(bg.convert('L').resize((1280, 800)), float) / 255
y, x = np.mgrid[:800, :1280]
loc = nd.gaussian_filter(g, 1.4)
edge = np.clip(grad(loc, 1.5) / (.018 + nd.gaussian_filter(grad(loc, 1.5), 40) * 2.2) - .55, 0, 1)
hatch = np.clip(np.sin((x + y) * .55) * 2 - .6, 0, 1) * np.clip(.2 - nd.gaussian_filter(g, 6), 0, .12) * 4.6
pencil(wobble(np.clip(edge * .8 + hatch, 0, 1), .7, 9)).save(OUT / 'ok-sk-bg.webp', quality=60, alpha_quality=45, method=6)

u = np.asarray(ui, float) / 255; al = u[..., 3]; lum = u[..., :3].mean(-1) * al
line = np.clip(np.maximum(grad(al, 1.7), grad(lum, 1.7)) * 9, 0, 1)
pencil(np.clip(wobble(line, .8, 12) * .85 + wobble(line, 1.2, 16) * .35, 0, 1)).save(OUT / 'ok-sk-ui.webp', quality=60, alpha_quality=60, method=6)

bg.convert('RGB').save(OUT / 'ok-bg.webp', quality=80, method=6)
ui.save(OUT / 'ok-ui.webp', quality=86, method=6)
mob.convert('RGB').save(OUT / 'ok-m.webp', quality=84, method=6)
pad = 9
print(',\n  '.join('[' + ', '.join(f'{v:.4f}' for v in ((x - pad) / 1440, (y - pad) / 900, (w + 2 * pad) / 1440, (h + 2 * pad) / 900)) + ']' for x, y, w, h in rects))
