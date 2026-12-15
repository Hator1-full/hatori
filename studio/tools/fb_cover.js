// Okładka FB: studio/brand/facebook/cover.html → cover.png (1640×624)
const {chromium} = require('playwright'); const path = require('path');
const d = path.resolve(__dirname, '../brand/facebook');
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1640, height: 624}});
  await p.goto('file://' + d + '/cover.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({path: d + '/cover.png'}); await b.close(); })();
