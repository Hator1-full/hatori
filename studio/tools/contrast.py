"""Kontrast WCAG par kolorów.  python3 studio/tools/contrast.py '#111213' '#E6E6E3' [...pary]
Bez argumentów sprawdza pary z palety Szkico (studio/brand/tokens.json) i kończy się błędem, gdy < 4.5."""
import json, sys
from pathlib import Path

def lum(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)

if __name__ == '__main__':
    a = sys.argv[1:]
    if a:
        pairs = [(a[i], a[i+1], 4.5) for i in range(0, len(a), 2)]
    else:
        t = json.loads((Path(__file__).resolve().parents[1] / 'brand/tokens.json').read_text())
        c = t['color']; pairs = [(c[f], c[b], m) for f, b, m in t['pairs']]
    bad = 0
    for f, b, m in pairs:
        r = ratio(f, b); ok = r >= m; bad += not ok
        print(f'{f} na {b}: {r:5.2f} {"OK" if ok else "ZA MAŁO (min %.1f)" % m}')
    sys.exit(1 if bad else 0)
