"""Zbiera czasy słów lektora do vo.js (dla napisów w overlay.html)."""
import json, glob, os
D = os.path.dirname(os.path.abspath(__file__)); V = D + '/../../../video/vo/'
open(D + '/vo.js', 'w', encoding='utf8').write('const VO=' + json.dumps({r: {os.path.basename(f)[:-5]: [[w['w'], w['s'], w['e']] for w in json.load(open(f, encoding='utf8'))['words']] for f in sorted(glob.glob(f'{V}reel-{r}/*.json'))} for r in ('swieta', 'crash')}, ensure_ascii=False))
