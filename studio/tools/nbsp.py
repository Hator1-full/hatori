"""Twarda spacja po jednoliterowych słowach (a, i, o, u, w, z) w tekście HTML/JSON/SRT.
    python3 studio/tools/nbsp.py plik [plik...]   (zmienia w miejscu, pomija znaczniki i <script>/<style>)"""
import re, sys
from pathlib import Path

PAT = re.compile(r'(?<![\wąćęłńóśźżĄĆĘŁŃÓŚŹŻ&#;-])([aiouwzAIOUWZ]) (?=[\wąćęłńóśźżĄĆĘŁŃÓŚŹŻ„(0-9])')

def fix_text(s, html=False):
    nb = '&nbsp;' if html else ' '
    if not html:
        return PAT.sub(lambda m: m[1] + nb, s)
    parts = re.split(r'(<script[\s\S]*?</script>|<style[\s\S]*?</style>|<[^>]+>)', s)
    return ''.join(p if p.startswith('<') else PAT.sub(lambda m: m[1] + nb, p) for p in parts)

if __name__ == '__main__':
    for f in sys.argv[1:]:
        p = Path(f); t = p.read_text(encoding='utf-8')
        n = fix_text(t, html=f.endswith('.html'))
        if n != t: p.write_text(n, encoding='utf-8'); print('poprawiono', f)
