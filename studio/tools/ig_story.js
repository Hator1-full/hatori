// Relacja (Stories) 1080×1920 do każdej pozycji kolejki: zapowiedź nowego posta/Reels na profilu.
//   node studio/tools/ig_story.js  → sites/media/ig/<id>_story.jpg + pole "story" w studio/publish/queue.json
// Zasady: tylko Jost, bez narożników i REC; treść w strefie bezpiecznej (y 260–1560, nad paskiem odpowiedzi).
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
const R = path.resolve(__dirname, '../..'), Q = R + '/studio/publish/queue.json', M = R + '/sites/media/ig/', URL = 'https://hator1-full.github.io/hatori/media/ig/';
const TMP = require('os').tmpdir() + '/ig_story.html', f = p => pathToFileURL(p).href, esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const nb = s => s.replace(/(^|[\s(„])([aiouwzAIOUWZ]) /g, '$1$2 ');
const KIND = { REELS: 'Nowa rolka', CAROUSEL: 'Nowa karuzela', IMAGE: 'Nowy post' };
const CSS = `@font-face{font-family:Jost;src:url(${f(R + '/sites/szkico/fonts/jost-latin-ext-wght-normal.woff2')}) format('woff2');font-weight:100 900;unicode-range:U+0100-024F}
@font-face{font-family:Jost;src:url(${f(R + '/sites/szkico/fonts/jost-latin-wght-normal.woff2')}) format('woff2');font-weight:100 900;unicode-range:U+0000-00FF}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;font-family:Jost;background:#111213;color:#F7F7F5;position:relative}
.logo{position:absolute;left:96px;top:270px;height:46px}.k{position:absolute;left:96px;top:380px;font-size:36px;font-weight:500;color:#E8675F}
h1{position:absolute;left:96px;right:96px;top:440px;font-size:68px;line-height:1.1;font-weight:500;letter-spacing:-.01em}
.img{position:absolute;left:220px;width:640px;height:800px;top:720px;object-fit:cover;border-radius:2px;box-shadow:0 40px 90px rgba(0,0,0,.5)}
.f{position:absolute;left:96px;right:96px;top:1560px;text-align:center;font-size:40px;color:#C9CACB}.f b{color:#F7F7F5;font-weight:500}`;
(async () => {
  const q = JSON.parse(fs.readFileSync(Q, 'utf8')); const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); let n = 0;
  for (const it of q.items) {
    if (it.status === 'PUBLISHED' || it.story) continue;
    const src = M + (it.cover || it.media[0]).split('/').pop(); if (!fs.existsSync(src)) { console.log('brak', src); continue; }
    let h = it.caption.split('\n')[0].trim(); const s = h.match(/^.+?[.?!:](?=\s|$)/); if (s && s[0].length >= 20) h = s[0]; h = h.replace(/:$/, '.');
    if (h.length > 90) h = h.slice(0, h.lastIndexOf(' ', 86)) + '…';
    fs.writeFileSync(TMP, `<!doctype html><meta charset="utf-8"><style>${CSS}</style><img class="logo" src="${f(R + '/studio/brand/logo/szkico-lockup-light.svg')}">
<p class="k">${KIND[it.type]}</p><h1>${esc(nb(h))}</h1><img class="img" src="${f(src)}" style="object-position:${it.type === 'REELS' ? 'center 40%' : 'top'}"><p class="f">Zobacz na profilu <b>@szkico.pl</b></p>`);
    await p.goto(f(TMP));
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
    const over = await p.evaluate(() => { const h = document.querySelector('h1'); if (h.getBoundingClientRect().bottom > 690) h.style.fontSize = '54px'; return h.getBoundingClientRect().bottom > 690; }); if (over) { console.log('ZA DŁUGI nagłówek', it.id); continue; }
    const out = it.id + '_story.jpg'; await p.screenshot({ path: M + out, type: 'jpeg', quality: 90 }); it.story = URL + out; n++;
  }
  await b.close(); fs.writeFileSync(Q, JSON.stringify(q, null, 1) + '\n'); console.log('relacje:', n);
})();
