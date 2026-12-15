// Render postu do lokalnej grupy FB: studio/ads/grupa-lokalna/post.html → slide-1.png, slide-2.png (1080×1350)
const {chromium} = require('playwright'); const path = require('path');
const dir = path.resolve(__dirname, '../ads/grupa-lokalna');
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1080, height: 1350}});
  for (const s of [1, 2]) { await p.goto('file://' + dir + '/post.html?s=' + s); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({path: `${dir}/slide-${s}.png`}); console.log('slide', s); }
  await b.close(); })();
