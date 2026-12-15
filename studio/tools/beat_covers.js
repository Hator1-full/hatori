// Okładki Reels w bit ze scenariuszy: node studio/tools/beat_covers.js studio/video/beat/*.json → studio/content/out/<id>_cover.jpg
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
const R = path.resolve(__dirname, '../..');
(async () => { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const f of process.argv.slice(2)) { const S = JSON.parse(fs.readFileSync(f, 'utf8')); if (!S.cover) continue;
    const u = new URLSearchParams({ c: 'gen', h: S.cover.h, p: S.cover.p || '', t: S.cover.t || '' });
    await p.goto(pathToFileURL(R + '/studio/content/covers/covers.html').href + '?' + u); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: `${R}/studio/content/out/${S.id}_cover.jpg`, type: 'jpeg', quality: 92 }); console.log(S.id); }
  await b.close(); })();
