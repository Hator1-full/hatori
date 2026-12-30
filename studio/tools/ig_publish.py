"""Publikacja z kolejki na Instagram (Instagram API, konto profesjonalne). Uruchamia GitHub Actions codziennie.
    python3 studio/tools/ig_publish.py              publikuje pozycje z datą <= dziś (Europe/Warsaw), max IG_MAX_PER_RUN (domyślnie 1)
    python3 studio/tools/ig_publish.py --dry-run    tylko pokazuje, co by poszło
    python3 studio/tools/ig_publish.py --refresh-token   przedłuża token (60 dni), wypisuje nowy do stdout tylko z --print
Zmienne środowiskowe (sekrety GitHub, nigdy w Git): IG_USER_ID, IG_ACCESS_TOKEN; opcjonalnie IG_API_BASE.
Tylko biblioteka standardowa."""
import json, os, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[2]
QUEUE = ROOT / 'studio/publish/queue.json'
MEDIA = ROOT / 'sites/media/ig'
BASE = os.environ.get('IG_API_BASE', 'https://graph.instagram.com/v23.0').rstrip('/')
TOKEN, UID = os.environ.get('IG_ACCESS_TOKEN', ''), os.environ.get('IG_USER_ID', '')
NOW = datetime.now(ZoneInfo('Europe/Warsaw'))
DRY = '--dry-run' in sys.argv or not (TOKEN and UID)


def api(method, path, **params):
    data = urllib.parse.urlencode(params).encode()
    url = f'{BASE}/{path}' if method == 'POST' else f'{BASE}/{path}?{data.decode()}'
    # token w nagłówku (działa też z sekretem sesji Claude: IG_ACCESS_TOKEN=proxy-injected, proxy podstawia prawdziwy)
    req = urllib.request.Request(url, data=data if method == 'POST' else None, method=method, headers={'Authorization': f'Bearer {TOKEN}'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'{method} {path}: HTTP {e.code} {e.read().decode()[:400]}') from None


def reachable(url):
    if os.environ.get('IG_SKIP_REACH'): return True  # sesja Claude nie widzi github.io; Instagram sam zgłosi brak pliku
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method='HEAD'), timeout=30) as r:
            return r.status == 200
    except Exception:
        return False


def wait(cid, limit=600):
    for _ in range(limit // 10):
        st = api('GET', cid, fields='status_code').get('status_code')
        if st == 'FINISHED': return
        if st in ('ERROR', 'EXPIRED'): raise RuntimeError(f'kontener {cid}: {st}')
        time.sleep(10)
    raise RuntimeError(f'kontener {cid}: przekroczony czas przetwarzania')


def publish(it):
    cap = it.get('caption', '')
    ai = {'is_ai_generated': 'true'} if it.get('ai') else {}  # etykieta AI Instagrama: realistyczny głos lub obraz z AI (karuzela: tylko kontener nadrzędny)
    if it['type'] == 'STORY':  # samodzielna relacja (nie zapowiedź)
        cid = api('POST', f'{UID}/media', media_type='STORIES', image_url=it['media'][0], **ai)['id']; wait(cid, 120)
        return api('POST', f'{UID}/media_publish', creation_id=cid)['id']
    if it['type'] == 'IMAGE':
        cid = api('POST', f'{UID}/media', image_url=it['media'][0], caption=cap, **ai)['id']
    elif it['type'] == 'CAROUSEL':
        kids = []
        for u in it['media']:
            k = api('POST', f'{UID}/media', image_url=u, is_carousel_item='true')['id']; wait(k, 120); kids.append(k)
        cid = api('POST', f'{UID}/media', media_type='CAROUSEL', children=','.join(kids), caption=cap, **ai)['id']
    else:
        cid = api('POST', f'{UID}/media', media_type='REELS', video_url=it['media'][0], cover_url=it['cover'], caption=cap, share_to_feed='true', **ai)['id']
    wait(cid)
    mid = api('POST', f'{UID}/media_publish', creation_id=cid)['id']
    if it.get('story'):  # zapowiedź w relacjach; błąd relacji nie cofa publikacji posta
        try:
            sid = api('POST', f'{UID}/media', media_type='STORIES', image_url=it['story'])['id']; wait(sid, 120)
            it['story_id'] = api('POST', f'{UID}/media_publish', creation_id=sid)['id']
        except Exception as e:
            it['story_error'] = str(e)[:300]
    return mid


def refresh():
    r = urllib.request.urlopen(f"https://graph.instagram.com/refresh_access_token?grant_type=ig_refresh_token&access_token={urllib.parse.quote(TOKEN)}", timeout=60)
    d = json.load(r)
    print(f"token przedłużony o {int(d.get('expires_in', 0)) // 86400} dni", file=sys.stderr)
    if '--print' in sys.argv: print(d['access_token'])


def main():
    if '--refresh-token' in sys.argv:
        return refresh()
    q = json.loads(QUEUE.read_text())
    now = NOW.strftime('%Y-%m-%dT%H:%M')  # pole "at" (godzina, czas PL); bez niego 18:13
    due = [i for i in q['items'] if i['status'] == 'READY_TO_PUBLISH' and i.get('at', i['date'] + 'T18:13') <= now]
    for i in due:
        if i.get('hold'): print('WSTRZYMANE', i['id'], i['hold'])
    due = [i for i in due if not i.get('hold')]
    due.sort(key=lambda i: i.get('at', i['date'] + 'T18:13'))
    limit = int(os.environ.get('IG_MAX_PER_RUN', '1'))
    print(f"{NOW:%Y-%m-%d %H:%M} · w kolejce na dziś lub zaległe: {len(due)} · tryb: {'próbny' if DRY else 'publikacja'}")
    failed = False
    for it in due[:limit]:
        missing = [u for u in it['media'] + ([it['cover']] if it.get('cover') else []) if not reachable(u)]
        if missing:
            it['last_error'] = f'pliki niedostępne (GitHub Pages jeszcze się nie wdrożył?): {missing[0]}'; print('POMINIĘTO', it['id'], it['last_error']); failed = True; continue
        if DRY:
            print('DO PUBLIKACJI', it['id'], it['type'], len(it['media']), 'plik(i)'); continue
        try:
            mid = publish(it)
            it.update(status='PUBLISHED', ig_media_id=mid, published_at=NOW.isoformat(timespec='minutes')); it.pop('last_error', None)
            print('OPUBLIKOWANO', it['id'], mid)
        except Exception as e:
            it['last_error'] = str(e)[:500]; print('BŁĄD', it['id'], e); failed = True
    # sprzątanie: media opublikowane > 7 dni temu nie są już potrzebne na stronie
    cut = (NOW - timedelta(days=7)).isoformat()
    for it in q['items']:
        if it['status'] == 'PUBLISHED' and it.get('published_at', '9') < cut and not it.get('media_removed'):
            for u in it['media'] + ([it['cover']] if it.get('cover') else []):
                (MEDIA / u.rsplit('/', 1)[1]).unlink(missing_ok=True)
            it['media_removed'] = True
    if not DRY or failed:
        QUEUE.write_text(json.dumps(q, ensure_ascii=False, indent=2) + '\n')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
