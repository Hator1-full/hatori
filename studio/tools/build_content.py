"""Plan Instagrama → grafiki PNG + dokument plan-30.md.
    python3 studio/tools/build_content.py [--only w1]     (filtr po id)
Dane: studio/content/plan-30.json. Szablon: studio/content/templates/ig.html. Wyniki: studio/content/out/."""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / 'studio/content'
plan = json.loads((C / 'plan-30.json').read_text())
only = sys.argv[sys.argv.index('--only') + 1] if '--only' in sys.argv else ''
TPL = str(C / 'templates/ig.html')
OUT = C / 'out'; OUT.mkdir(exist_ok=True)
PRICES = [['Landing page', '499 zł'], ['Wizytówka', '799 zł'], ['Strona firmowa', '1 199 zł'], ['Premium', '1 899 zł'], ['Sklep', 'od 1 999 zł']]

jobs = []
for it in plan['items']:
    if only and not it['id'].startswith(only):
        continue
    f = it['file']
    if it['format'] == 'post':
        d = dict(it, format='post')
        if it['layout'] == 'prices':
            d['rows'] = PRICES
        jobs.append({'html': TPL, 'out': str(OUT / f), 'w': 1080, 'h': 1350, 'data': d})
    elif it['format'] == 'reel':
        jobs.append({'html': TPL, 'out': str(OUT / f.replace('.mp4', '_cover.png')), 'w': 1080, 'h': 1920, 'data': dict(it, format='reel', layout='cover')})
    elif it['format'] == 'carousel':
        n = len(it['slides'])
        for i, s in enumerate(it['slides'], 1):
            lay = 'cslide' if s.get('kind') == 'cover' else 'cta' if s.get('kind') == 'cta' else 'slide'
            jobs.append({'html': TPL, 'out': str(OUT / f.replace('*', f'{i:02d}')), 'w': 1080, 'h': 1350,
                         'data': dict(s, format='post', layout=lay, page=f'{i}/{n}')})
jf = OUT / '_jobs.json'; jf.write_text(json.dumps(jobs, ensure_ascii=False))
subprocess.run(['node', str(ROOT / 'studio/tools/render.js'), '--batch', str(jf)], check=True)
jf.unlink()

# dokument planu
L = [f"# {plan['title']}", '', plan['note'], '', f"**Bio:** {plan['bio']}", '',
     '| Data | Format | Temat | Cel | Status | Plik |', '|---|---|---|---|---|---|']
for it in plan['items']:
    L.append(f"| {it['date']} | {it['format']} | {it['hook']} | {it['goal']} | {it['status']} | `{it['file']}` |")
L += ['', '## Stories']
for s in plan['stories']:
    L.append(f"- Tydzień {s['week']} ({s['days']}): " + ' · '.join(s['series']))
for it in plan['items']:
    L += ['', '---', f"## {it['date']} · {it['format'].upper()} · {it['hook']}", '',
          f"- **Cel:** {it['goal']}", f"- **Odbiorcy:** {it['audience']}", f"- **Pomysł:** {it['idea']}",
          f"- **Hook:** {it['hook']}", f"- **Przekaz:** {it['message']}", f"- **CTA:** {it['cta']}",
          f"- **Wizual:** {it['visual']}", f"- **Produkcja:** {it['production']}", f"- **Plik:** `{it['file']}` · **Status:** {it['status']}"]
    if it.get('slides'):
        L += ['', '**Slajdy:**'] + [f"{i}. {' '.join(s['t'])}: {s['b']}" for i, s in enumerate(it['slides'], 1)]
    if it.get('script'):
        L += ['', '**Scenariusz / storyboard:**', '', '| Czas | Kadr | Tekst na ekranie |', '|---|---|---|']
        L += [f'| {a} | {b} | {c} |' for a, b, c in it['script']]
        L += ['', f"Lektor: {it['voiceover']} · Muzyka: {it['music']} · SFX: {it['sfx']}", f"Montaż: {it['edit']}"]
    L += ['', '**Opis (PL):**', '', '```', it['caption'], '```']
(C / 'plan-30.md').write_text('\n'.join(L) + '\n')
print('plan-30.md +', len(jobs), 'grafik')
