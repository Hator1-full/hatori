// Czy kursor w rolce trafia w cel: node studio/tools/click_check.js <reel…> → element pod czubkiem przy każdym clk() + wycinek kadru w /tmp/klik_<reel>_N.jpg
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const r of process.argv.slice(2)) {
    const f = path.join(__dirname, '../video/hf', r, '_k.html');
    fs.writeFileSync(f, fs.readFileSync(path.join(path.dirname(f), 'index.html'), 'utf8').replace(/<audio[\s\S]*?<\/audio>/g, '').replace('const clk=(c,r,t)=>{', 'const clk=(c,r,t)=>{(window.__k=window.__k||[]).push([c,t]);'));
    await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    for (const [i, [c, t]] of (await p.evaluate(() => window.__k || [])).entries()) {
      const o = await p.evaluate(([c, t]) => {
        Object.values(window.__timelines)[0].seek(t - .01, false);
        const e = document.querySelector(c), m = new DOMMatrix(getComputedStyle(e).transform), x = m.e + 8, y = m.f + 6;
        const h = document.elementsFromPoint(x, y).filter(n => !n.closest('.cur') && !['top', 'bot', 'sub', 'ng'].includes(n.id));
        return { x, y, el: h.slice(0, 3).map(n => `${n.tagName}#${n.id}.${n.getAttribute('class') || ''} „${n.textContent.trim().slice(0, 24)}”`) };
      }, [c, t]);
      console.log(r, 't=' + t.toFixed(2), Math.round(o.x), Math.round(o.y), o.el.join('  <  '));
      await p.screenshot({ path: `/tmp/klik_${r}_${i}.jpg`, type: 'jpeg', clip: { x: Math.max(0, Math.min(680, o.x - 200)), y: Math.max(0, o.y - 200), width: 400, height: 400 } });
    }
    fs.unlinkSync(f);
  }
  await b.close();
})();
