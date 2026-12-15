"""Logo Szkico: znak „S jednym pociągnięciem ołówka” + wordmark szkico (Jost) jako ścieżki SVG.
    python3 studio/tools/make_logo.py
Znak to JEDNA linia (path) z okrągłymi końcami i czerwoną kropką = grafit ołówka na końcu linii.
Dzięki temu łatwo go animować: stroke-dasharray/dashoffset rysuje literę, kropka jedzie za końcem
(przykład: studio/brand/logo/szkico-anim.svg).
Wymaga: pip install fonttools brotli"""
import math
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'studio/brand/logo'
font = TTFont(ROOT / 'design/fonts/jost/jost-latin-wght-normal.woff2')
font = instantiateVariableFont(font, {'wght': 520})
gs, cmap = font.getGlyphSet(), font.getBestCmap()
upm = font['head'].unitsPerEm
TRACK = 0.01 * upm

def word(text):
    x, parts, xmin, xmax, ymin, ymax = 0, [], 1e9, -1e9, 1e9, -1e9
    for ch in text:
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs); gs[g].draw(pen)
        bp = BoundsPen(gs); gs[g].draw(bp)
        b = bp.bounds
        if b:
            parts.append(f'<path transform="translate({x:.1f} 0)" d="{pen.getCommands()}"/>')
            xmin, xmax = min(xmin, x + b[0]), max(xmax, x + b[2]); ymin, ymax = min(ymin, b[1]), max(ymax, b[3])
        x += gs[g].width + TRACK
    return parts, (xmin, ymin, xmax, ymax)

parts, (x0, y0, x1, y1) = word('szkico')
W, H = x1 - x0, y1 - y0
XH = (gs[cmap[ord('x')]].width, )  # nieużywane; wysokość x liczymy niżej
bp = BoundsPen(gs); gs[cmap[ord('x')]].draw(bp); XHEIGHT = bp.bounds[3]

def wordmark(fill):
    return f'<g fill="{fill}" transform="translate({-x0:.1f} {y1:.1f}) scale(1 -1)">' + ''.join(parts) + '</g>'

def svg(w, h, body, title='Szkico'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{body}</svg>\n')

# --- znak: S jednym pociągnięciem, w kwadracie 100×100 ---
# górny łuk (środek 50,31 r 19) od ~20° w prawo-górę, przez górę i lewą stronę do środka (50,50),
# dolny łuk (środek 50,69 r 19) od środka przez prawą stronę i dół w lewo, zakończony krótkim „ogonem” jak przy szkicowaniu.
def arc(cx, cy, r, a0, a1, n=40):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
def cubic(p0, p1, p2, p3, n=30):
    return [tuple((1-t)**3*a + 3*(1-t)**2*t*b + 3*(1-t)*t*t*c + t**3*d for a, b, c, d in zip(p0, p1, p2, p3)) for t in (i / n for i in range(1, n + 1))]
top = arc(50, 27, 17, -15, -270)              # górny brzuszek S
bot = arc(50, 61, 17, -90, 90)[1:]            # dolny brzuszek do samego dołu
tail = [(50 - i * 1.6, 78) for i in range(1, 19)]   # ostatnia kreska ciągnie się w lewo jak linia ołówka
pts = top + bot + tail
mx = (min(x for x, _ in pts) + max(x for x, _ in pts)) / 2
my = (min(y for _, y in pts) + max(y for _, y in pts)) / 2
pts = [(x - mx + 50, y - my + 50) for x, y in pts]
S_PATH = 'M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in pts)
S_END = pts[-1]; S_START = pts[0]
SW = 9.5  # grubość linii w jednostkach 100×100

def sign(x, y, size, fg, accent, sw=SW):
    """Znak w kwadracie size×size, lewy górny róg (x, y)."""
    k = size / 100
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.4f})">'
            f'<path d="{S_PATH}" fill="none" stroke="{fg}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="{S_END[0]:.2f}" cy="{S_END[1]:.2f}" r="{sw*0.62:.2f}" fill="{accent}"/></g>')

INK, PAPER, RED = '#111213', '#F7F7F5', '#C2362F'
files = {
    'szkico-wordmark-dark.svg': svg(W, H, wordmark(INK)),
    'szkico-wordmark-light.svg': svg(W, H, wordmark(PAPER)),
}
S = 1000
files['szkico-sign-dark.svg'] = svg(S, S, sign(0, 0, S, INK, RED), 'Szkico znak')
files['szkico-sign-light.svg'] = svg(S, S, sign(0, 0, S, PAPER, RED), 'Szkico znak')
files['szkico-sign-mono.svg'] = svg(S, S, sign(0, 0, S, INK, INK), 'Szkico znak')
# favicon: grubsza linia, znak większy w kwadracie
files['szkico-favicon.svg'] = svg(S, S, f'<rect width="{S}" height="{S}" fill="{INK}"/>' + sign(S*0.08, S*0.08, S*0.84, PAPER, RED, SW*1.35), 'Szkico')
# awatar Instagram (koło): znak w środkowych ~62%
files['szkico-avatar.svg'] = svg(S, S, f'<rect width="{S}" height="{S}" fill="{INK}"/>' + sign(S*0.21, S*0.19, S*0.62, PAPER, RED), 'Szkico')
# lockup: znak wysoki na ok. 1,55 wysokości x-height... znak = wysokość wordmarku * 1.25
sz = H * 1.3; gap = H * 0.32
lw = sz + gap + W
lock = lambda fg: sign(0, 0, sz, fg, RED) + f'<g transform="translate({sz+gap:.1f} {(sz-H)/2 + H*0.06:.1f})">{wordmark(fg)}</g>'
files['szkico-lockup-dark.svg'] = svg(lw, sz, lock(INK))
files['szkico-lockup-light.svg'] = svg(lw, sz, lock(PAPER))
files['szkico-lockup-current.svg'] = svg(lw, sz, lock('currentColor'))

# animacja (SMIL + CSS fallback nie jest potrzebny): litera się rysuje, kropka jedzie po ścieżce, potem napis wjeżdża
L = 0
for (ax, ay), (bx, by) in zip(pts, pts[1:]):
    L += math.hypot(bx - ax, by - ay)
anim_w = 100 + 18 + W * (100 / sz)
wm_scale = 100 / sz
files['szkico-anim.svg'] = svg(anim_w, 100, f'''<rect width="100%" height="100%" fill="{INK}"/>
<path id="s" d="{S_PATH}" fill="none" stroke="{PAPER}" stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{L:.1f}" stroke-dashoffset="{L:.1f}">
<animate attributeName="stroke-dashoffset" values="{L:.1f};0;0" keyTimes="0;.45;1" dur="3.2s" repeatCount="indefinite" calcMode="spline" keySplines=".6 0 .3 1;0 0 1 1"/></path>
<circle r="{SW*0.62:.2f}" fill="{RED}"><animateMotion dur="3.2s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;.45;1" calcMode="spline" keySplines=".6 0 .3 1;0 0 1 1"><mpath href="#s"/></animateMotion></circle>
<g transform="translate(118 {(100 - H*wm_scale)/2 + H*wm_scale*0.06:.1f}) scale({wm_scale:.5f})" opacity="0">{wordmark(PAPER)}
<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;.42;.6;1" dur="3.2s" repeatCount="indefinite"/></g>''', 'Szkico animacja')

for old in OUT.glob('szkico-*.svg'):
    if old.name not in files:
        old.unlink()
for n, c in files.items():
    (OUT / n).write_text(c)
print('ok', len(files), 'plików; wordmark', round(W), 'x', round(H))
