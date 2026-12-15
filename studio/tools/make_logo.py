"""Wordmark Szkico jako ścieżki SVG (Jost, wght 560) + znak (soczewka z osią w kadrze).
    python3 studio/tools/make_logo.py
Wymaga: pip install fonttools brotli"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'studio/brand/logo'
font = TTFont(ROOT / 'design/fonts/jost/jost-latin-wght-normal.woff2')
font = instantiateVariableFont(font, {'wght': 560})
gs, cmap = font.getGlyphSet(), font.getBestCmap()
upm = font['head'].unitsPerEm
TRACK = 0.11 * upm  # rozstrzelenie liter

def word(text):
    x, parts, xmin, xmax, ymin, ymax = 0, [], 1e9, -1e9, 1e9, -1e9
    for ch in text:
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs); gs[g].draw(pen)
        bp = BoundsPen(gs); gs[g].draw(bp)
        b = bp.bounds
        parts.append(f'<path transform="translate({x:.1f} 0)" d="{pen.getCommands()}"/>')
        xmin, xmax = min(xmin, x + b[0]), max(xmax, x + b[2]); ymin, ymax = min(ymin, b[1]), max(ymax, b[3])
        x += gs[g].width + TRACK
    return parts, (xmin, ymin, xmax, ymax)

parts, (x0, y0, x1, y1) = word('SZKICO')
W, H = x1 - x0, y1 - y0

def wordmark(fill):
    # oś Y czcionki rośnie w górę: odwracamy
    return f'<g fill="{fill}" transform="translate({-x0:.1f} {y1:.1f}) scale(1 -1)">' + ''.join(parts) + '</g>'

def svg(w, h, body, title='Szkico'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{body}</svg>\n')

import math
def sketch(cx, cy, r):
    """Niedomknięty okrąg: start na 1:30, ~340°, koniec lekko na zewnątrz, jak pociągnięcie ołówkiem."""
    pts = []
    a0, a1 = math.radians(150), math.radians(150 + 400)
    n = 48
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        rr = r * (1 + 0.24 * max(0, (i / n - 0.86) / 0.14) ** 2)  # koniec wychodzi poza okrąg
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)

def sign(cx, cy, s, fg, accent, k=1.0):
    """Znak Szkico: kadr (4 narożniki) + okrąg narysowany jednym ruchem jak szkic (niedomknięty, końce lekko się mijają). s = bok kadru."""
    t = s * 0.055 * k; a = s * 0.22; r = s * 0.3; h = s / 2
    L, T, R, B = cx - h, cy - h, cx + h, cy + h
    corners = (f'M{L} {T+a}V{T}H{L+a} M{R-a} {T}H{R}V{T+a} M{R} {B-a}V{B}H{R-a} M{L+a} {B}H{L}V{B-a}')
    return (f'<path d="{corners}" fill="none" stroke="{fg}" stroke-width="{t:.1f}" stroke-linecap="square"/>'
            f'<path d="{sketch(cx, cy, r)}" fill="none" stroke="{fg}" stroke-width="{t*0.85:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="{R - s*0.12}" cy="{T + s*0.12}" r="{s*0.035}" fill="{accent}"/>')

INK, PAPER, RED = '#111213', '#F7F7F5', '#C2362F'
pad = H * 0.0
files = {
    'szkico-wordmark-dark.svg': svg(W, H, wordmark(INK)),
    'szkico-wordmark-light.svg': svg(W, H, wordmark(PAPER)),
}
# znak
S = 1000
for name, fg in (('szkico-sign-dark.svg', INK), ('szkico-sign-light.svg', PAPER)):
    files[name] = svg(S, S, sign(S/2, S/2, S*0.86, fg, RED), 'Szkico znak')
files['szkico-favicon.svg'] = svg(S, S, f'<rect width="{S}" height="{S}" fill="{INK}"/>' + sign(S/2, S/2, S*0.78, PAPER, PAPER, 1.9).replace('stroke-width="%.1f"' % (S*0.78*0.055*1.9*0.45), 'stroke-width="%.1f"' % (S*0.78*0.055*1.9*0.8)), 'Szkico')
files['szkico-sign-mono.svg'] = svg(S, S, sign(S/2, S/2, S*0.86, INK, INK), 'Szkico znak')
# lockup poziomy: znak + wordmark
sz = H * 1.6; gap = H * 0.55
lw = sz + gap + W
lock = lambda fg: sign(sz/2, sz/2, sz*0.92, fg, RED) + f'<g transform="translate({sz+gap:.1f} {(sz-H)/2:.1f})">{wordmark(fg)}</g>'
files['szkico-lockup-dark.svg'] = svg(lw, sz, lock(INK))
files['szkico-lockup-light.svg'] = svg(lw, sz, lock(PAPER))
# avatar Instagram / favicon: znak na grafitowym kwadracie
files['szkico-avatar.svg'] = svg(S, S, f'<rect width="{S}" height="{S}" fill="{INK}"/>' + sign(S/2, S/2, S*0.62, PAPER, RED), 'Szkico')
files['szkico-lockup-current.svg'] = svg(lw, sz, lock('currentColor'))
for n, c in files.items():
    (OUT / n).write_text(c)
print('ok', len(files), 'plików; wordmark', round(W), 'x', round(H))
