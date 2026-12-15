"""Rozkład kolejki Instagram: kolejne wolne sloty dzień po dniu (czas PL).
    python3 studio/tools/ig_schedule.py 2026-12-16    → pole "at" dla pozycji READY_TO_PUBLISH bez "at"
Sloty: 12:13 Reels, 17:13 post/karuzela, 20:13 Reels (2 rolki + 1 post dziennie, decyzja właściciela 15.12.2026).
Publikuje sesja Claude z harmonogramu (sekret graph.facebook.com) albo GitHub Actions: studio/tools/ig_publish.py."""
import json, sys
from datetime import date, timedelta
from pathlib import Path
Q = Path(__file__).resolve().parents[2] / 'studio/publish/queue.json'
q = json.loads(Q.read_text()); start = date.fromisoformat(sys.argv[1])
taken = {i['at'] for i in q['items'] if i.get('at')}
def slots(times):
    d = start
    while True:
        for t in times:
            s = f'{d}T{t}'
            if s not in taken: yield s
        d += timedelta(days=1)
R, P = slots(['12:13', '20:13']), slots(['17:13'])
for i in q['items']:
    if i['status'] == 'READY_TO_PUBLISH' and not i.get('at'):
        i['at'] = next(R if i['type'] == 'REELS' else P); i['date'] = i['at'][:10]
q['items'].sort(key=lambda i: (i.get('at') or i['date'] + 'T99', i['id']))
Q.write_text(json.dumps(q, ensure_ascii=False, indent=1) + '\n')
for i in q['items']:
    if i['status'] == 'READY_TO_PUBLISH': print(i['at'], i['type'], i['id'])
