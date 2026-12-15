"""Meta Ads: kreacje PNG (4:5 i 9:16) + plan kampanii + arkusz śledzenia z linkami UTM.
    python3 studio/tools/build_ads.py
Dane: studio/ads/campaigns.json. Szablon: studio/content/templates/ig.html. Wyniki: studio/ads/out/, studio/ads/plan.md, studio/ads/tracking.csv.
NIC nie publikuje i nie uruchamia: kampanie zakłada właściciel ręcznie po akceptacji budżetu."""
import csv, json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'studio/tools'))
from nbsp import fix_text

A = ROOT / 'studio/ads'
cfg = json.loads((A / 'campaigns.json').read_text())
TPL = str(ROOT / 'studio/content/templates/ig.html')
OUT = A / 'out'; OUT.mkdir(exist_ok=True)
PRICES = [['Landing page', '499 zł'], ['Wizytówka', '799 zł'], ['Strona firmowa', '1 199 zł'], ['Premium', '1 899 zł'], ['Sklep', 'od 1 999 zł']]
nb = lambda x: [fix_text(s) for s in x] if isinstance(x, list) else fix_text(x)

def data(c, k, fmt):
    lay = k['layout']
    if lay == 'photo':
        return {'format': fmt, 'layout': 'photo', 'photo': c['photo'], 'kicker': nb(k['kicker']), 'headline': nb(k['headline'])}
    if lay == 'shot':
        return {'format': fmt, 'layout': 'cslide', 'shot': k.get('shot', c['shot']), 't': nb(k['t']), 'b': nb(k['b']), 'page': ''}
    if lay == 'prices':
        return {'format': fmt, 'layout': 'prices', 'kicker': k['kicker'], 'headline': nb(k['headline']), 'rows': PRICES}
    return {'format': fmt, 'layout': 'list', 'photo': c['photo'], 'kicker': k['kicker'], 'headline': nb(k['headline']), 'list': nb(k['list'])}

jobs, rows, errs = [], [], []
for c in cfg['campaigns']:
    for k in c['creatives']:
        if len(k['title']) > 40: errs.append(f"{c['id']}-{k['id']}: nagłówek {len(k['title'])} > 40")
        if len(k['desc']) > 30: errs.append(f"{c['id']}-{k['id']}: opis {len(k['desc'])} > 30")
        base = f"{c['id']}_{k['id']}"
        formats = [('post', 1350, '4x5')] + ([('story', 1920, '9x16')] if k['layout'] == 'photo' else [])
        for fmt, h, tag in formats:
            jobs.append({'html': TPL, 'out': str(OUT / f'{base}_{tag}.png'), 'w': 1080, 'h': h, 'data': data(c, k, fmt)})
        url = f"{cfg['landing']}?temat={c['temat'].replace(' ', '+')}&utm_source=meta&utm_medium=paid_social&utm_campaign=szkico_{c['id']}&utm_content={k['id']}"
        rows.append({'kampania': c['name'], 'kreacja': base, 'pliki': ' + '.join(f'{base}_{t}.png' for _, _, t in formats),
                     'tekst_glowny': k['primary'], 'naglowek': k['title'], 'opis': k['desc'], 'cta': k['cta'], 'url': url,
                     'status': 'DRAFT', 'start': '', 'budzet_dzienny_zl': '', 'wydano_zl': '', 'wyswietlenia': '', 'klikniecia': '',
                     'ctr_%': '', 'cpc_zl': '', 'leady': '', 'cpl_zl': '', 'decyzja': ''})
if errs:
    sys.exit('Za długie teksty:\n' + '\n'.join(errs))

jf = OUT / '_jobs.json'; jf.write_text(json.dumps(jobs, ensure_ascii=False))
subprocess.run(['node', str(ROOT / 'studio/tools/render.js'), '--batch', str(jf)], check=True)
jf.unlink()

with open(A / 'tracking.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

L = ['# Meta Ads Szkico: plan kampanii', '', f"**Status:** {cfg['status']}", '', f"**Oferta:** {cfg['offer']}", '',
     'Szczegóły testu, budżetu i śledzenia: `studio/ads/README.md`. Wyniki wpisywać do `tracking.csv` (wypełnia człowiek, liczby tylko z Menedżera reklam).', '']
for c in cfg['campaigns']:
    L += ['---', f"## {c['name']}", '', f"- **Cel:** {c['objective']}", f"- **Grupa:** {c['audience']}", f"- **Umiejscowienia:** {c['placements']}", '']
    for k in c['creatives']:
        r = next(x for x in rows if x['kreacja'] == f"{c['id']}_{k['id']}")
        L += [f"### Kreacja {k['id']} · `{r['pliki']}`", '', f"- **Tekst główny:** {k['primary']}", f"- **Nagłówek:** {k['title']}",
              f"- **Opis:** {k['desc']}", f"- **Przycisk:** {k['cta']}", f"- **Link:** {r['url']}", '']
(A / 'plan.md').write_text('\n'.join(L))
print(f'plan.md + tracking.csv + {len(jobs)} kreacji')
