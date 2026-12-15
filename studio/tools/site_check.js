// Automatyczna kontrola strony przed pokazaniem: błędy konsoli, przewijanie w poziomie, zepsute linki/obrazy,
// małe cele dotyku, kontrast tekstu (na jednolitym tle), SEO (title/description/h1/canonical/og), zrzuty 1280 i 390.
//   node studio/tools/site_check.js sites/szkico [katalog-na-zrzuty]
// Serwuje katalog `sites/` lokalnie (ścieżki ../portfolio działają jak na GitHub Pages).
const { chromium } = require('playwright');
const http = require('node:http'), fs = require('node:fs'), path = require('node:path');

(async () => {
  const target = path.resolve(process.argv[2] || 'sites/szkico');
  const shots = process.argv[3];
  const root = path.resolve(target, '..');
  const prefix = '/' + path.basename(target) + '/';
  const types = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.xml': 'application/xml', '.txt': 'text/plain' };
  const srv = http.createServer((q, s) => {
    let p = decodeURIComponent(q.url.split('?')[0]); if (p.endsWith('/')) p += 'index.html';
    const f = path.join(root, p);
    if (!f.startsWith(root) || !fs.existsSync(f)) { s.writeHead(404); return s.end('404'); }
    s.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(s);
  }).listen(0);
  const base = `http://127.0.0.1:${srv.address().port}`;
  const pages = []; (function walk(d) { for (const n of fs.readdirSync(d)) { const f = path.join(d, n); if (fs.statSync(f).isDirectory()) walk(f); else if (n === 'index.html') pages.push(prefix + path.relative(target, d).split(path.sep).join('/') + (d === target ? '' : '/')); } })(target);
  pages.sort();
  const browser = await chromium.launch(); const problems = []; const seen = new Set();
  const P = (pg, w, m) => problems.push(`${pg} @${w}: ${m}`);
  for (const pg of pages) {
    for (const w of [320, 360, 375, 390, 430, 1280]) {
      const ctx = await browser.newContext({ viewport: { width: w, height: w < 800 ? 844 : 800 }, deviceScaleFactor: 1 });
      const page = await ctx.newPage(); const errs = [];
      page.on('pageerror', e => errs.push(e.message)); page.on('console', m => m.type() === 'error' && errs.push(m.text()));
      page.on('response', r => { if (r.status() >= 400 && r.url().startsWith(base)) errs.push('HTTP ' + r.status() + ' ' + r.url().replace(base, '')); });
      await page.goto(base + pg, { waitUntil: 'networkidle' });
      await page.evaluate(() => { document.querySelectorAll('.rv').forEach(e => e.classList.add('in')); localStorage.setItem('szkico-consent', '{"analytics":false}'); });
      await page.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { scrollTo(0, y); await new Promise(r => setTimeout(r, 30)); } scrollTo(0, 0); });
      await page.addStyleTag({ content: '.rv{transition:none!important}' }); await page.waitForTimeout(150);
      errs.forEach(e => P(pg, w, 'konsola/sieć: ' + e));
      const r = await page.evaluate(() => {
        const out = { overflow: document.documentElement.scrollWidth - innerWidth, small: [], contrast: [], broken: [], seo: {} };
        const lum = c => { const m = c.match(/[\d.]+/g).map(Number); const f = v => (v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; return [.2126 * f(m[0]) + .7152 * f(m[1]) + .0722 * f(m[2]), m[3] ?? 1]; };
        for (const el of document.querySelectorAll('a,button,input,select,textarea,summary,label.opt')) {
          const b = el.getBoundingClientRect(); if (!b.width || el.closest('[hidden],.hp,.sr,.skip') || getComputedStyle(el).visibility === 'hidden') continue;
          if (el.matches('input[type=checkbox],input[type=radio]') && el.closest('label')) continue;
          if (b.height < 24 || (b.height < 40 && !el.closest('p,.ftr,.legal,.consent'))) out.small.push((el.textContent.trim() || el.name || el.tagName).slice(0, 30) + ' ' + Math.round(b.width) + '×' + Math.round(b.height));
        }
        for (const el of document.querySelectorAll('h1,h2,h3,p,a,span,b,li,dt,dd,label,summary,button,legend,em')) {
          if (!el.childNodes.length || ![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) continue;
          const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || el.closest('[hidden],.sr') || !el.getClientRects().length) continue;
          if (el.closest('.hdr:not(.solid)') && document.body.classList.contains('top-dark') && !el.closest('.nav.open')) continue;
          let bg = null, n = el, photo = false;
          while (n && n !== document.documentElement) { const s = getComputedStyle(n); if (n.matches?.('.hero,.phead,.cta')) { photo = true; break; } const [l, a] = lum(s.backgroundColor); if (a > .9) { bg = l; break; } n = n.parentElement; }
          if (photo) continue; if (bg == null) bg = lum(getComputedStyle(document.body).backgroundColor)[0];
          const [fl] = lum(cs.color); const ratio = (Math.max(fl, bg) + .05) / (Math.min(fl, bg) + .05);
          const big = parseFloat(cs.fontSize) >= 24 || (parseFloat(cs.fontSize) >= 18.6 && +cs.fontWeight >= 700);
          if (ratio < (big ? 3 : 4.5)) out.contrast.push(el.textContent.trim().slice(0, 30) + ' ' + ratio.toFixed(2));
        }
        for (const img of document.images) if (img.complete && !img.naturalWidth && !img.closest('[hidden]')) out.broken.push(img.getAttribute('src'));
        for (const img of document.images) if (!img.hasAttribute('alt')) out.broken.push('brak alt: ' + img.getAttribute('src'));
        const q = s => document.querySelector(s);
        out.seo = { title: document.title.length, desc: (q('meta[name=description]')?.content || '').length, h1: document.querySelectorAll('h1').length, canon: !!q('link[rel=canonical]'), og: !!q('meta[property="og:image"]'), lang: document.documentElement.lang };
        out.links = [...document.querySelectorAll('a[href]')].map(a => a.href).filter(h => h.startsWith(location.origin));
        return out;
      });
      if (r.overflow > 0) P(pg, w, `przewijanie w poziomie o ${r.overflow}px`);
      if (r.small.length) P(pg, w, 'małe cele dotyku: ' + [...new Set(r.small)].slice(0, 6).join(' | '));
      if (r.contrast.length) P(pg, w, 'kontrast: ' + [...new Set(r.contrast)].slice(0, 6).join(' | '));
      if (r.broken.length) P(pg, w, 'obrazy: ' + r.broken.join(' | '));
      if (w === 1280) {
        const s = r.seo;
        if (!s.title || s.title > 60) P(pg, w, `title ${s.title} zn.`); if (!s.desc || s.desc > 160) P(pg, w, `description ${s.desc} zn.`);
        if (s.h1 !== 1) P(pg, w, `h1: ${s.h1}`); if (!s.canon || !s.og || s.lang !== 'pl') P(pg, w, 'brak canonical/og/lang');
        for (const l of r.links) if (!seen.has(l.split('#')[0])) { seen.add(l.split('#')[0]); const res = await page.request.get(l.split('#')[0]); if (res.status() >= 400) P(pg, w, 'zepsuty link ' + l.replace(base, '')); }
      }
      if (shots && (w === 1280 || w === 390)) {
        fs.mkdirSync(shots, { recursive: true });
        await page.screenshot({ path: path.join(shots, (pg.replace(prefix, '').replace(/\//g, '_') || 'home') + `-${w}.png`), fullPage: true });
      }
      await ctx.close();
    }
  }
  await browser.close(); srv.close();
  console.log(problems.length ? problems.join('\n') : 'OK: brak problemów');
  console.log(`Sprawdzono ${pages.length} stron × 6 szerokości.`);
  process.exit(problems.length ? 1 : 0);
})();
