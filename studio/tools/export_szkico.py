#!/usr/bin/env python3
"""Eksport strony Szkico do osobnego repozytorium na własnej domenie.

python3 studio/tools/export_szkico.py <katalog-repo> [domena]   (domyślnie szkico.pl)

Kopiuje sites/szkico, dokłada potrzebne zrzuty z portfolio, zamienia adresy
na https://<domena>/ i zapisuje CNAME. Potem w repo: commit + push na main,
GitHub Pages: Deploy from branch, main, / (root).
"""
import re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC, PORT = ROOT / 'sites/szkico', ROOT / 'sites/portfolio'
out = Path(sys.argv[1]).resolve()
domain = sys.argv[2] if len(sys.argv) > 2 else 'szkico.pl'
OLD, NEW = 'https://hator1-full.github.io/hatori/szkico/', f'https://{domain}/'

for p in out.iterdir() if out.exists() else []:  # wyczyść poprzedni eksport, zostaw .git i README
    if p.name not in ('.git', 'README.md', '.github'):
        shutil.rmtree(p) if p.is_dir() else p.unlink()
shutil.copytree(SRC, out, dirs_exist_ok=True, ignore=shutil.ignore_patterns('*.py', '__pycache__', 'src'))
DEMOS = ('oktan', 'polysk-detailing', 'komis-auto', 'zlota-godzina', 'brzozowa', 'polysk', 'zapadka', 'widno', 'od-sciany', 'weekmend')  # tylko fikcyjne firmy; stare adresy zostają
for d in DEMOS:
    shutil.copytree(ROOT / 'sites' / d, out / 'demo' / d, ignore=shutil.ignore_patterns('*.md', '*.py', 'sitemap.xml', 'robots.txt', '__pycache__'))

shots = set()
for f in out.rglob('*'):
    if f.suffix not in ('.html', '.xml', '.txt', '.js', '.json'):
        continue
    if out / 'demo' in f.parents:
        continue
    s = f.read_text()
    s = s.replace(OLD, NEW).replace('"/hatori/szkico/', '"/')
    # zrzuty portfolio leżą teraz w <root>/portfolio, a nie poziom wyżej
    s = re.sub(r'((?:\.\./)*)\.\./portfolio/', r'\1portfolio/', s)
    shots |= set(re.findall(r'portfolio/([\w-]+\.webp)', s))
    f.write_text(s)

(out / 'portfolio').mkdir(exist_ok=True)
for n in sorted(shots):
    shutil.copy2(PORT / n, out / 'portfolio' / n)
(out / 'CNAME').write_text(domain + '\n')
# nagłówki bezpieczeństwa: jedno źródło w vercel.json, dla Cloudflare Pages/Netlify zapisane jako _headers
import json
H = json.loads((ROOT / 'vercel.json').read_text())['headers'][0]['headers']
(out / '_headers').write_text('/*\n' + ''.join(f"  {h['key']}: {h['value']}\n" for h in H)
    # demo: własne skrypty, fonty Google i mapy; poza wynikami wyszukiwania
    + "/demo/*\n  ! Content-Security-Policy\n  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data:; frame-src https://www.google.com https://maps.google.com; frame-ancestors 'none'\n  X-Robots-Tag: noindex\n")
(out / '.nojekyll').write_text('')
left = [str(f.relative_to(out)) for f in out.rglob('*.html') if 'hatori/szkico' in f.read_text()]
print(f'ok: {out} · {len(shots)} zrzutów · domena {domain}' + (f' · UWAGA stare adresy w {left}' if left else ''))
