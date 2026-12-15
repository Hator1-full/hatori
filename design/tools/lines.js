// Szuka nagłówków i tekstów w kilku liniach, gdzie polskie znaki (Ą Ę ogonki, Ó Ś Ź Ż Ć Ń kreski)
// mogą wchodzić na sąsiednią linię: line-height < 1.08 przy tekście z takimi literami.
// Użycie: node design/tools/lines.js http://localhost:8765/ strona1/ ... (szerokości 1280 i 390)
const {chromium} = require('playwright');
const [, , base, ...pages] = process.argv;
(async () => {
  const b = await chromium.launch(); let bad = 0;
  for (const w of [1280, 390]) for (const pg of pages) {
    const p = await b.newPage({viewport: {width: w, height: 900}});
    await p.goto(base + pg, {waitUntil: 'networkidle'});
    const r = await p.evaluate(() => {
      const out = [];
      document.querySelectorAll('body *').forEach(el => {
        const own = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('');
        const txt = el.innerText || '';
        if (!txt.trim() || el.children.length > 3) return;
        const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') return;
        const fs = parseFloat(cs.fontSize); const lh = cs.lineHeight === 'normal' ? fs * 1.2 : parseFloat(cs.lineHeight);
        if (lh / fs >= 1.05) return;
        const rg = document.createRange(); rg.selectNodeContents(el);
        const tops = new Set([...rg.getClientRects()].filter(r => r.width > 2).map(r => Math.round(r.top / (lh * .5))));
        if (tops.size < 2) return; // jedna linia — OK
        // czy w liniach poniżej pierwszej są wysokie znaki diakrytyczne lub w liniach nad ostatnią ogonki
        if (!/[ąęĄĘÓŚŹŻĆŃóśźżćńÁÉÍÚ]/.test(txt)) return;
        out.push(`${el.tagName.toLowerCase()}.${el.className} lh=${(lh/fs).toFixed(2)} „${txt.replace(/\s+/g,' ').slice(0,50)}”`);
      });
      return [...new Set(out)];
    });
    r.forEach(x => { console.log(`LINES ${w} ${pg} ${x}`); bad++; });
    await p.close();
  }
  await b.close(); console.log('Problemy z odstępem linii:', bad);
})();
