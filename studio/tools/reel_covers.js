// Okładki Reels: studio/content/covers/covers.html → studio/content/out/reel-<id>_cover.jpg (1080×1920)
const {chromium} = require('playwright'); const path = require('path');
const d = path.resolve(__dirname, '../content'); const files = {beat: 'reel-beat', '3s': 'reel-vo-3s', szkic: 'reel-vo-szkic'};
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1080, height: 1920}});
  for (const [c, f] of Object.entries(files)) { await p.goto(`file://${d}/covers/covers.html?c=${c}`); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({path: `${d}/out/${f}_cover.jpg`, type: 'jpeg', quality: 92}); console.log(f); }
  await b.close(); })();
