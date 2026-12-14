// Render HTML → PNG/PDF (Playwright, jedna przeglądarka na całą paczkę).
//   node studio/tools/render.js plik.html out.png 1080 1350 [skala=1] ['{"json":"dane"}']
//   node studio/tools/render.js --batch jobs.json      // [{html,out,w,h,scale,data,pdf}]
// Szablon dostaje dane w window.DATA (z parametru) i powinien ustawić document.body.dataset.ready = 1,
// jeśli coś liczy po załadowaniu (inaczej czekamy na fonty).
const { chromium } = require('playwright');
const { readFileSync } = require('node:fs');
const { resolve } = require('node:path');
const { pathToFileURL } = require('node:url');

(async () => {
const a = process.argv.slice(2);
const jobs = a[0] === '--batch' ? JSON.parse(readFileSync(a[1], 'utf8'))
  : [{ html: a[0], out: a[1], w: +a[2], h: +a[3], scale: +(a[4] || 1), data: a[5] ? JSON.parse(a[5]) : null }];
const browser = await chromium.launch();
for (const j of jobs) {
  const ctx = await browser.newContext({ viewport: { width: j.w, height: j.h }, deviceScaleFactor: j.scale || 1 });
  const page = await ctx.newPage();
  const errs = [];
  page.on('pageerror', e => errs.push(e.message));
  page.on('console', m => m.type() === 'error' && errs.push(m.text()));
  if (j.data) await page.addInitScript(d => { window.DATA = d; }, j.data);
  await page.goto(pathToFileURL(resolve(j.html)).href, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(80);
  if (j.pdf) await page.pdf({ path: j.out, width: j.w + 'px', height: j.h + 'px', printBackground: true, pageRanges: j.pages || '' });
  else await page.screenshot({ path: j.out, fullPage: !!j.full });
  if (errs.length) console.error('BŁĘDY', j.out, errs);
  console.log('→', j.out);
  await ctx.close();
}
await browser.close();
})();
