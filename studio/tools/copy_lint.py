"""Kontrola polskich tekstów: zakazane frazy, emoji, długie myślniki, sieroty, wymyślone liczby.
    python3 studio/tools/copy_lint.py plik [plik...]   (md, html, json, txt, srt)
Kod wyjścia 1, gdy są błędy (ostrzeżenia nie blokują)."""
import re, sys, html
from pathlib import Path

BANNED = ['kompleksowe rozwiązania', 'innowacyjn', 'lider rynku', 'najwyższa jakość', 'najwyższej jakości',
          'dedykowan', 'to nie jest', 'nie tylko', 'zaufały nam', 'tysiące klientów', 'gwarantujemy wzrost',
          'najczęściej wybierana', 'najpopularniejsz']
EMOJI = re.compile('[\U0001F300-\U0001FAFF☀-➿✨]')
FAKE = re.compile(r'\b\d[\d\s]*\+\s*(klient|projekt|zadowolon)', re.I)
ORPHAN = re.compile(r'(?<![\wąćęłńóśźż])([aiouwzAIOUWZ]) (?=\S)')

def text_of(p):
    t = Path(p).read_text(encoding='utf-8')
    if p.endswith('.html'):
        t = re.sub(r'<(script|style)[\s\S]*?</\1>', ' ', t)
        t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    return t

def lint(p):
    t = text_of(p); low = t.lower(); err, warn = [], []
    for b in BANNED:
        if b in low and not (b == 'nie tylko'):
            err.append(f'zakazana fraza: „{b}”')
    if 'nie tylko' in low: warn.append('„nie tylko… ale” — sprawdź, czy to nie szablon')
    if EMOJI.search(t): err.append('emoji')
    if FAKE.search(t): err.append('liczba „X+ klientów/projektów” — tylko prawdziwe dane')
    dashes = t.count('—')
    paras = max(1, len([x for x in re.split(r'\n\s*\n', t) if x.strip()]))
    if dashes > paras * 0.3 and dashes > 2: warn.append(f'długie myślniki: {dashes} na {paras} akapitów')
    if not p.endswith('.md'):
        o = ORPHAN.findall(t)
        if o: warn.append(f'sieroty (spacja po a/i/o/u/w/z): {len(o)} — python3 studio/tools/nbsp.py')
    return err, warn

if __name__ == '__main__':
    bad = 0
    for p in sys.argv[1:]:
        e, w = lint(p)
        for m in e: print(f'BŁĄD  {p}: {m}')
        for m in w: print(f'UWAGA {p}: {m}')
        bad += bool(e)
    sys.exit(1 if bad else 0)
