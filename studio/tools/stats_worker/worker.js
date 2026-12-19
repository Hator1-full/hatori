// szkico.pl/api/stats — публичные агрегированные цифры Cloudflare Web Analytics (без ботов) для виджета iPhone.
// Токен (только Account Analytics Read) — в секрете CF_TOKEN воркера. Деплой: python3 studio/tools/stats_worker/deploy.py
const ACC = 'ea2675e4a0347c08dd93b455803e1972', SITE = 'b4a6a61b317c47c38e56d8891a547643', TZ = 'Europe/Warsaw';

function offsetMs(d) { // на сколько Варшава впереди UTC
  const f = tz => new Date(d.toLocaleString('en-US', { timeZone: tz }));
  return f(TZ) - f('UTC');
}
const day = (ms, off) => new Date(ms + off).toISOString().slice(0, 10);

export default {
  async fetch(req, env, ctx) {
    const cache = caches.default, key = new Request('https://szkico.pl/api/stats');
    const hit = await cache.match(key);
    if (hit) return hit;
    const now = Date.now(), off = offsetMs(new Date(now));
    const today = day(now, off);
    const midnight = Date.parse(today + 'T00:00:00Z') - off;
    const iso = ms => new Date(ms).toISOString().slice(0, 19) + 'Z';
    const f = since => `{datetime_geq:"${iso(since)}",siteTag:"${SITE}",bot:0}`;
    const q = `{viewer{accounts(filter:{accountTag:"${ACC}"}){
      t:rumPageloadEventsAdaptiveGroups(limit:1,filter:${f(midnight)}){count sum{visits}}
      h:rumPageloadEventsAdaptiveGroups(limit:1,filter:${f(now - 3600e3)}){count sum{visits}}
      w:rumPageloadEventsAdaptiveGroups(limit:400,filter:${f(midnight - 13 * 864e5)}){sum{visits} dimensions{datetimeHour}}
      p:rumPageloadEventsAdaptiveGroups(limit:10,filter:${f(midnight)},orderBy:[count_DESC]){count dimensions{requestPath}}
      r:rumPageloadEventsAdaptiveGroups(limit:5,filter:${f(midnight)},orderBy:[sum_visits_DESC]){sum{visits} dimensions{refererHost}}
    }}}`;
    const res = await fetch('https://api.cloudflare.com/client/v4/graphql', {
      method: 'POST', headers: { Authorization: 'Bearer ' + env.CF_TOKEN, 'Content-Type': 'application/json' },
      body: JSON.stringify({ query: q }),
    });
    const a = (await res.json())?.data?.viewer?.accounts?.[0];
    if (!a) return new Response('{"error":"cloudflare"}', { status: 502, headers: { 'content-type': 'application/json' } });
    const days = {};
    for (let i = 13; i >= 0; i--) days[day(midnight + 12 * 3600e3 - i * 864e5, off)] = 0;
    for (const g of a.w) { const d = day(Date.parse(g.dimensions.datetimeHour), off); if (d in days) days[d] += g.sum.visits; }
    const body = {
      updated: now, today,
      visits: a.t[0]?.sum.visits ?? 0, views: a.t[0]?.count ?? 0, lastHour: a.h[0]?.sum.visits ?? 0,
      days: Object.entries(days).map(([d, v]) => ({ d, v })),
      pages: a.p.map(g => ({ path: g.dimensions.requestPath, views: g.count })),
      sources: a.r.map(g => ({ host: g.dimensions.refererHost || '', visits: g.sum.visits })),
    };
    const out = new Response(JSON.stringify(body), { headers: { 'content-type': 'application/json', 'cache-control': 'public, max-age=60', 'x-robots-tag': 'noindex' } });
    ctx.waitUntil(cache.put(key, out.clone()));
    return out;
  },
};
