"""Plan → kolejka publikacji Instagram + pliki publiczne dla Instagram API.
    python3 studio/tools/ig_queue.py
Bierze pozycje planu (studio/content/plan-30.json) o statusie READY_TO_PUBLISH, kopiuje media do sites/media/ig/
(JPEG dla zdjęć, MP4 + okładka JPEG dla rolek; Instagram API przyjmuje tylko JPEG), dopisuje do studio/publish/queue.json.
Pozycje już opublikowane zostają nietknięte. Strona GitHub Pages musi się wdrożyć (push do main), zanim API pobierze pliki."""
import json, re, shutil, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
PLAN = ROOT / 'studio/content/plan-30.json'
OUT = ROOT / 'studio/content/out'
MEDIA = ROOT / 'sites/media/ig'
QUEUE = ROOT / 'studio/publish/queue.json'
URL = 'https://hator1-full.github.io/hatori/media/ig/'
MEDIA.mkdir(parents=True, exist_ok=True); QUEUE.parent.mkdir(parents=True, exist_ok=True)

plan = json.loads(PLAN.read_text())
q = json.loads(QUEUE.read_text()) if QUEUE.exists() else {'items': []}
have = {i['id']: i for i in q['items']}
errs = []

def jpg(png):
    dst = MEDIA / (png.stem + '.jpg')
    Image.open(png).convert('RGB').save(dst, 'JPEG', quality=92, optimize=True, progressive=False)
    return URL + dst.name

for it in plan['items']:
    if it['status'] != 'READY_TO_PUBLISH' or have.get(it['id'], {}).get('status') == 'PUBLISHED':
        continue
    cap = it['caption']
    if len(cap) > 2200: errs.append(f"{it['id']}: opis {len(cap)} > 2200 znaków")
    if len(re.findall(r'#\w', cap)) > 30: errs.append(f"{it['id']}: ponad 30 hashtagów")
    f = it['file']
    if it['format'] == 'reel':
        mp4, cover = OUT / f, OUT / f.replace('.mp4', '_cover.jpg')
        if not mp4.exists(): errs.append(f"{it['id']}: brak {mp4.name} (node studio/tools/reel.js plan ...)"); continue
        shutil.copy2(mp4, MEDIA / mp4.name); shutil.copy2(cover, MEDIA / cover.name)
        entry = {'type': 'REELS', 'media': [URL + mp4.name], 'cover': URL + cover.name}
    elif it['format'] == 'carousel':
        files = sorted(OUT.glob(f.replace('*', '[0-9][0-9]')))
        if not 2 <= len(files) <= 10: errs.append(f"{it['id']}: karuzela ma {len(files)} plików (2–10)"); continue
        entry = {'type': 'CAROUSEL', 'media': [jpg(p) for p in files]}
    else:
        src = OUT / f
        if not src.exists(): errs.append(f"{it['id']}: brak {src.name}"); continue
        entry = {'type': 'IMAGE', 'media': [jpg(src)]}
    have[it['id']] = {'id': it['id'], 'date': it['date'], 'caption': cap, **entry, 'status': 'READY_TO_PUBLISH'}

if errs:
    sys.exit('Błędy kolejki:\n' + '\n'.join(errs))
q['items'] = sorted(have.values(), key=lambda i: (i['date'], i['id']))
QUEUE.write_text(json.dumps(q, ensure_ascii=False, indent=1) + '\n')
ready = [i for i in q['items'] if i['status'] == 'READY_TO_PUBLISH']
print(f"kolejka: {len(ready)} do publikacji, {len(q['items']) - len(ready)} innych · media w {MEDIA.relative_to(ROOT)}")
