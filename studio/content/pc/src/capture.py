"""Klatki HTML → PNG. python capture.py <plik.html> <katalog> <t0> <t1> [--scale 2.5] [--alpha] [--only 1.2,3.4] [--workers 4]
Strona wystawia window.renderAt(t) i opcjonalnie window.EXPORT(t) (współrzędne dla Blendera → export.json)."""
import argparse, json, pathlib
from concurrent.futures import ProcessPoolExecutor
FPS = 30
def job(a):
    url, out, scale, alpha, size, frames, only = a
    from playwright.sync_api import sync_playwright
    exp = {}
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=['--allow-file-access-from-files'])
        pg = b.new_page(viewport={'width': size[0], 'height': size[1]}, device_scale_factor=scale)
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.goto(url)
        pg.evaluate('document.fonts.ready.then(()=>Promise.all([...document.fonts].map(f=>f.load())))')
        pg.evaluate('Promise.all([...document.images].map(i=>i.decode().catch(()=>{throw Error("img "+i.src)})))')
        for f in frames:
            t = f if only else (f - 1) / FPS
            r = pg.evaluate('t=>{renderAt(t);return window.EXPORT?EXPORT(t):null}', t)
            if errs: raise SystemExit(errs)
            if r is not None: exp[f] = r
            name = f't{f:05.2f}.png' if only else f'{f:04d}.png'
            if r and 'w' in r:
                from PIL import Image
                import io
                im = Image.open(io.BytesIO(pg.screenshot(clip={'x': 0, 'y': 0, 'width': r['w'], 'height': size[1]}))).convert('RGB')
                im.resize((round(size[0] * scale), round(size[1] * scale)), Image.LANCZOS).save(out / name, compress_level=1)
            else: pg.screenshot(path=str(out / name), omit_background=alpha)
        b.close()
    return exp
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('html'); ap.add_argument('out'); ap.add_argument('t0', type=float); ap.add_argument('t1', type=float)
    ap.add_argument('--scale', type=float, default=2.5); ap.add_argument('--alpha', action='store_true'); ap.add_argument('--only'); ap.add_argument('--hash', default=''); ap.add_argument('--workers', type=int, default=6); ap.add_argument('--size', default='432x936')
    a = ap.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    url = pathlib.Path(a.html).resolve().as_uri() + ('#' + a.hash if a.hash else ''); size = [int(x) for x in a.size.split('x')]
    fr = [float(x) for x in a.only.split(',')] if a.only else list(range(round(a.t0 * FPS) + 1, round(a.t1 * FPS) + 1))
    n = min(a.workers, len(fr)); exp = {}
    with ProcessPoolExecutor(n) as ex:
        for r in ex.map(job, [(url, out, a.scale, a.alpha, size, fr[i * len(fr) // n:(i + 1) * len(fr) // n], bool(a.only)) for i in range(n)]): exp.update(r)
    if exp and not a.only: (out / 'export.json').write_text(json.dumps(exp))
    print('ok', len(fr), out)
