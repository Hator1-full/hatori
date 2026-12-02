"""Dodaje ?v=<hash treści> do lokalnych plików CSS/JS w stronach HTML.
Po każdej zmianie stylu adres pliku się zmienia, więc przeglądarka nie weźmie starej wersji z pamięci podręcznej.

    python3 design/tools/cache_bust.py sites/
"""
import hashlib, re, sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else 'sites')
pat = re.compile(r'(?P<attr>href|src)="(?P<path>(?!https?:|//|data:)[^"?#]+\.(?:css|js))(?:\?v=[0-9a-f]+)?"')
for html in sorted(root.rglob('*.html')):
    text = html.read_text()
    def repl(m):
        f = (html.parent / m['path']).resolve()
        if not f.exists():
            return m[0]
        h = hashlib.sha1(f.read_bytes()).hexdigest()[:8]
        return f'{m["attr"]}="{m["path"]}?v={h}"'
    new = pat.sub(repl, text)
    if new != text:
        html.write_text(new)
        print('updated', html)
