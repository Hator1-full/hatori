#!/usr/bin/env python3
"""Деплой воркера szkico-stats и маршрута szkico.pl/api/stats*. Ключ аккаунта подставляет прокси.
  python3 studio/tools/stats_worker/deploy.py           # только код (секрет остаётся)
  python3 studio/tools/stats_worker/deploy.py --token   # + новый токен только на чтение аналитики (значение не печатается)"""
import json, sys, uuid, urllib.request, pathlib
ACC, ZONE, NAME = 'ea2675e4a0347c08dd93b455803e1972', '91bcb9c1c59ad5fbae471ab26b642fed', 'szkico-stats'
API = 'https://api.cloudflare.com/client/v4'


def call(method, path, body=None, ctype='application/json'):
    data = body if isinstance(body, bytes) else (json.dumps(body).encode() if body is not None else None)
    r = urllib.request.Request(API + path, data=data, method=method, headers={'Authorization': 'Bearer x', 'Content-Type': ctype})
    try:
        with urllib.request.urlopen(r) as res:
            return json.load(res)
    except urllib.error.HTTPError as e:
        return json.loads(e.read() or b'{}')


meta = {'main_module': 'worker.js', 'compatibility_date': '2026-12-01', 'keep_bindings': ['secret_text']}
if '--token' in sys.argv:
    t = call('POST', f'/accounts/{ACC}/tokens', {'name': 'szkico-stats widget (Account Analytics Read)', 'policies': [{
        'effect': 'allow', 'resources': {f'com.cloudflare.api.account.{ACC}': '*'},
        'permission_groups': [{'id': 'b89a480218d04ceb98b4fe57ca29dc1f'}]}]})
    if not t.get('success'):
        sys.exit('token: ' + str(t.get('errors')))
    meta['bindings'] = [{'type': 'secret_text', 'name': 'CF_TOKEN', 'text': t['result']['value']}]
    print('token:', t['result']['id'])
b = uuid.uuid4().hex
code = (pathlib.Path(__file__).parent / 'worker.js').read_bytes()
body = (f'--{b}\r\nContent-Disposition: form-data; name="metadata"\r\nContent-Type: application/json\r\n\r\n{json.dumps(meta)}\r\n'
        f'--{b}\r\nContent-Disposition: form-data; name="worker.js"; filename="worker.js"\r\nContent-Type: application/javascript+module\r\n\r\n').encode() + code + f'\r\n--{b}--\r\n'.encode()
r = call('PUT', f'/accounts/{ACC}/workers/scripts/{NAME}', body, f'multipart/form-data; boundary={b}')
print('worker:', r.get('success'), r.get('errors'))
routes = call('GET', f'/zones/{ZONE}/workers/routes').get('result') or []
if not any(x['pattern'] == 'szkico.pl/api/stats*' for x in routes):
    print('route:', call('POST', f'/zones/{ZONE}/workers/routes', {'pattern': 'szkico.pl/api/stats*', 'script': NAME}).get('success'))
