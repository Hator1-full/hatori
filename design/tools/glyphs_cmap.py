# Część Pythona do glyphs.js: pobiera fonty z Google Fonts i porównuje z cmap.
import sys, json, re, io, os, hashlib, urllib.request, tempfile
from fontTools.ttLib import TTFont
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
CACHE = os.path.join(tempfile.gettempdir(), 'glyphs-cache'); os.makedirs(CACHE, exist_ok=True)
SYS = {'system-ui', 'sans-serif', 'serif', 'monospace', 'Georgia', 'Arial', 'Impact', '-apple-system', 'Times New Roman'}
def get(u):
    h = os.path.join(CACHE, hashlib.md5(u.encode()).hexdigest())
    if not os.path.exists(h):
        open(h, 'wb').write(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=30).read())
    return open(h, 'rb').read()
cm_cache = {}
def cmaps(links):
    fams = {}
    for u in links:
        if u not in cm_cache:
            d = {}
            for blk in re.findall(r'@font-face\s*{[^}]*}', get(u).decode()):
                fam = re.search(r"font-family:\s*'([^']+)'", blk).group(1)
                src = re.search(r'url\(([^)]+)\)', blk).group(1)
                d.setdefault(fam, set()).update(TTFont(io.BytesIO(get(src))).getBestCmap().keys())
            cm_cache[u] = d
        for k, v in cm_cache[u].items(): fams.setdefault(k, set()).update(v)
    return fams
need = json.load(sys.stdin)
bad = 0
for pg, info in need.items():
    fams = cmaps(info['links'])
    for fam, u in info.get('faces', []):
        if fam in fams and 'fonts.gstatic' in u: continue
        try: fams.setdefault(fam, set()).update(TTFont(io.BytesIO(get(u))).getBestCmap().keys())
        except Exception as e: print('WARN nie mogę wczytać', fam, u, e)
    for fam, chars in info['fams'].items():
        if fam in SYS: print(f'WARN {pg} tekst w foncie systemowym {fam!r}: {chars[:30]}'); continue
        if fam not in fams: print(f'BAD  {pg} font {fam!r} nie jest wczytany z Google Fonts'); bad += 1; continue
        miss = ''.join(c for c in chars if ord(c) not in fams[fam] and ord(c) > 32)
        if miss: print(f'BAD  {pg} {fam}: brak znaków {miss!r}'); bad += 1
print(f'Strony: {len(need)}, problemy: {bad}')
