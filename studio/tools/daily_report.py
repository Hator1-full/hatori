#!/usr/bin/env python3
"""Dzienny raport Szkico (22:00 PL): ruch szkico.pl (Cloudflare), Instagram (posty, zasięgi), reklama Meta.
Klucze wstrzykuje proxy (Authorization: Bearer proxy-injected). Czego brak w uprawnieniach — raport mówi wprost.
  python3 studio/tools/daily_report.py [YYYY-MM-DD]   (domyślnie dziś, czas PL)"""
import json, sys, urllib.request, urllib.parse
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

AUTH = {'Authorization': 'Bearer proxy-injected'}
G, UID, ZONE = 'https://graph.facebook.com/v23.0/', '17841409711337794', '91bcb9c1c59ad5fbae471ab26b642fed'
day = sys.argv[1] if len(sys.argv) > 1 else datetime.now(ZoneInfo('Europe/Warsaw')).strftime('%Y-%m-%d')


def get(url, data=None):
    h = dict(AUTH, **({'Content-Type': 'application/json'} if data else {}))
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=data and json.dumps(data).encode(), headers=h), timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        return json.loads(e.read() or b'{}') | {'_http': e.code}


def fb(path, **q):
    return get(G + path + ('?' + urllib.parse.urlencode(q) if q else ''))


# 1. Strona: Cloudflare (UTC-doby; zawiera boty, więc liczymy trend, nie dokładne osoby)
since = (datetime.fromisoformat(day) - timedelta(days=6)).strftime('%Y-%m-%d')
q = '{viewer{zones(filter:{zoneTag:"%s"}){httpRequests1dGroups(limit:7,filter:{date_geq:"%s",date_leq:"%s"},orderBy:[date_ASC]){dimensions{date} sum{pageViews countryMap{clientCountryName requests}} uniq{uniques}}}}}' % (ZONE, since, day)
cf = get('https://api.cloudflare.com/client/v4/graphql', {'query': q})
print(f'RAPORT {day}\n\nSTRONA szkico.pl (Cloudflare, 7 dni; z botami — patrzymy na trend)')
try:
    for g in cf['data']['viewer']['zones'][0]['httpRequests1dGroups']:
        pl = sum(c['requests'] for c in g['sum']['countryMap'] if c['clientCountryName'] == 'PL')
        print(f"  {g['dimensions']['date']}: unikalni {g['uniq']['uniques']}, odsłony stron {g['sum']['pageViews']}, zapytania z PL {pl}")
except Exception:
    print('  brak danych:', str(cf)[:200])
ACC, SITE = 'ea2675e4a0347c08dd93b455803e1972', 'b4a6a61b317c47c38e56d8891a547643'
q = '{viewer{accounts(filter:{accountTag:"%s"}){rumPageloadEventsAdaptiveGroups(limit:7,filter:{date_geq:"%s",date_leq:"%s",siteTag:"%s",bot:0},orderBy:[date_ASC]){count sum{visits} dimensions{date}}}}}' % (ACC, since, day, SITE)
rum = get('https://api.cloudflare.com/client/v4/graphql', {'query': q})
print('  Ludzie (Cloudflare Web Analytics, tylko przeglądarki, bez botów; licznik od 18.12.2026):')
try:
    for g in rum['data']['viewer']['accounts'][0]['rumPageloadEventsAdaptiveGroups']:
        print(f"    {g['dimensions']['date']}: wizyty {g['sum']['visits']}, odsłony {g['count']}")
except Exception:
    print('    brak danych:', str(rum)[:200])
q = '{viewer{accounts(filter:{accountTag:"%s"}){rumPageloadEventsAdaptiveGroups(limit:7,filter:{date_geq:"%s",date_leq:"%s",siteTag:"%s",bot:0,requestPath_like:"/test/%%"},orderBy:[date_ASC]){count sum{visits} dimensions{date}}}}}' % (ACC, since, day, SITE)
t = get('https://api.cloudflare.com/client/v4/graphql', {'query': q})
print('  Darmowy test, szkico.pl/test/ (link w bio na Instagramie):')
try:
    g = t['data']['viewer']['accounts'][0]['rumPageloadEventsAdaptiveGroups']
    print('\n'.join(f"    {x['dimensions']['date']}: odsłony {x['count']}" for x in g) or '    brak wejść')
except Exception:
    print('    brak danych:', str(t)[:200])
print('  GA4 (prawdziwi ludzie, zgłoszenia generate_lead): brak dostępu z sesji — patrz analytics.google.com → W czasie rzeczywistym / Konwersje')

# 2. Instagram
print('\nINSTAGRAM')
acc = fb(UID, fields='followers_count,media_count')
print(f"  obserwujący: {acc.get('followers_count', '?')}, publikacji: {acc.get('media_count', '?')}")
media = fb(UID + '/media', fields='id,caption,media_product_type,timestamp,like_count,comments_count,permalink', limit=10).get('data', [])
ins_ok = True
for m in media[:8]:
    line = f"  {m['timestamp'][:10]} {m['media_product_type']:<8} ♥{m.get('like_count', 0)} 💬{m.get('comments_count', 0)}"
    if ins_ok:
        r = fb(m['id'] + '/insights', metric='views,reach,saved,shares')
        if 'error' in r:
            ins_ok = False
        else:
            line += ' ' + ' '.join(f"{x['name']} {x['values'][0]['value']}" for x in r['data'])
    print(line + '  ' + (m.get('caption') or '').split('\n')[0][:50])
if not ins_ok:
    print('  zasięgi/wyświetlenia: brak uprawnienia instagram_manage_insights w tokenie')

# 3. Reklama Meta
print('\nREKLAMA META')
ads = fb('me/adaccounts', fields='name,account_id,currency')
if 'error' in ads:
    print('  brak dostępu: token nie ma ads_read albo konto reklamowe nie jest przypisane użytkownikowi systemowemu')
else:
    for a in ads.get('data', []):
        r = fb(f"act_{a['account_id']}/insights", level='campaign', date_preset='maximum', time_increment='all_days',
               fields='campaign_name,spend,impressions,reach,clicks,actions,cost_per_action_type')
        for c in r.get('data', []):
            msgs = sum(int(x['value']) for x in c.get('actions', []) if 'messaging' in x['action_type'])
            cpm = f"{float(c['spend']) / msgs:.0f} {a['currency']}/wiadomość" if msgs else 'brak wiadomości'
            print(f"  {c['campaign_name'][:40]}: wydano {c['spend']} {a['currency']}, zasięg {c.get('reach')}, kliknięcia {c.get('clicks')}, rozmowy {msgs} → {cpm}")
        if not r.get('data'):
            print(f"  {a['name']}: brak kampanii / {str(r)[:120]}")
