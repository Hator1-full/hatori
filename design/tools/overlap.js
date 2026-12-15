// Pikselowa kontrola nachodzenia linii: każdą linię tekstu rysuje osobno i sprawdza,
// czy jej „atrament” (np. ogonek Ą, kreska Ś) wchodzi na atrament linii obok.
// Użycie: node design/tools/overlap.js http://localhost:8765/ strona1/ ...  (szerokości 1280, 390, 320)
const {chromium} = require('playwright');
const {PNG} = (() => { try { return require('pngjs'); } catch (e) { return {}; } })();
const [, , base, ...pages] = process.argv;
function inkRows(buf) { // zwraca [min,max] wierszy z nieprzezroczystym atramentem
  const png = PNG.sync.read(buf); let a = -1, b = -1;
  for (let y = 0; y < png.height; y++) for (let x = 0; x < png.width; x++) {
    const i = (y * png.width + x) * 4; if (png.data[i + 3] > 40) { if (a < 0) a = y; b = y; break; }
  }
  return [a, b];
}
(async () => {
  const br = await chromium.launch(); let bad = 0;
  for (const w of [1280, 390, 320]) for (const pg of pages) {
    const p = await br.newPage({viewport: {width: w, height: 900}});
    await p.goto(base + pg, {waitUntil: 'networkidle'});
    await p.addStyleTag({content: '*{animation:none!important;transition:none!important}.rv{opacity:1!important;transform:none!important}'});
    const n = await p.evaluate(() => {
      let k = 0;
      document.querySelectorAll('h1,h2,h3,p,a,li,dt,dd,span,b,strong,em,button,label').forEach(el => {
        const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') return;
        if ([...el.children].some(c => getComputedStyle(c).display.includes('block') || getComputedStyle(c).display.includes('flex') || getComputedStyle(c).display.includes('grid'))) return;
        const fs = parseFloat(cs.fontSize); if (fs < 18) return; // drobny tekst ma zwykle luźne linie
        const lh = cs.lineHeight === 'normal' ? fs * 1.2 : parseFloat(cs.lineHeight); if (lh / fs > 1.3) return;
        if (el.closest('[data-ovl]') && el.closest('[data-ovl]') !== el) return;
        const rg = document.createRange(); rg.selectNodeContents(el);
        const tops = new Set([...rg.getClientRects()].filter(r => r.width > 2).map(r => Math.round(r.top)));
        if (tops.size < 2) return;
        el.setAttribute('data-ovl', k++);
      });
      return k;
    });
    for (let i = 0; i < n; i++) {
      // rozbij na słowa, ustal linie
      const info = await p.evaluate(i => {
        const el = document.querySelector(`[data-ovl="${i}"]`);
        const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); const nodes = [];
        while (walker.nextNode()) nodes.push(walker.currentNode);
        nodes.forEach(t => { const f = document.createDocumentFragment();
          t.textContent.split(/(\s+)/).forEach(part => { if (!part) return; if (/^\s+$/.test(part)) f.append(part); else { const s = document.createElement('span'); s.className = '__w'; s.textContent = part; f.append(s); } });
          t.replaceWith(f); });
        const ws = [...el.querySelectorAll('.__w')]; const lines = [];
        ws.forEach(s => { const r = s.getBoundingClientRect(); const t = r.top, bt = r.bottom; let L = lines.find(l => Math.min(l.b, bt) - Math.max(l.t, t) > .5 * Math.min(l.b - l.t, bt - t)); if (!L) { L = {t, b: bt, ws: []}; lines.push(L); } else { L.t = Math.min(L.t, t); L.b = Math.max(L.b, bt); } L.ws.push(s); });
        lines.sort((a, b) => a.t - b.t); lines.forEach((l, j) => l.ws.forEach(s => s.dataset.line = j));
        el.scrollIntoView({block: 'center'});
        const r = el.getBoundingClientRect();
        return {lines: lines.length, txt: el.innerText.replace(/\s+/g, ' ').slice(0, 50), tag: el.tagName.toLowerCase() + '.' + el.className};
      }, i);
      if (info.lines < 2) continue;
      const ink = [];
      for (let j = 0; j < info.lines; j++) {
        const clip = await p.evaluate(([i, j]) => {
          const el = document.querySelector(`[data-ovl="${i}"]`);
          el.querySelectorAll('.__w').forEach(s => { s.style.color = s.dataset.line == j ? '#000' : 'transparent'; s.style.webkitTextStroke = '0'; s.style.textShadow = 'none'; });
          const r = el.getBoundingClientRect(); const pad = parseFloat(getComputedStyle(el).fontSize);
          return {x: Math.max(0, r.left - 4), y: Math.max(0, r.top + scrollY - pad), width: Math.min(innerWidth, r.width + 8), height: r.height + pad * 2};
        }, [i, j]);
        // przezroczyste tło: ukryj wszystko poza tekstem
        await p.evaluate(i => { const st = document.createElement('style'); st.id = '__bg'; st.textContent = `*{background:transparent!important;background-image:none!important;border-color:transparent!important;box-shadow:none!important}img,svg,video,picture,::before,::after{visibility:hidden!important}body *:not([data-ovl="${i}"]):not([data-ovl="${i}"] *){color:transparent!important;-webkit-text-stroke:0!important}`; document.head.append(st); }, i);
        const buf = await p.screenshot({clip, omitBackground: true, fullPage: true});
        await p.evaluate(() => document.getElementById('__bg').remove());
        const [a, b] = inkRows(buf); ink.push([a + clip.y, b + clip.y]);
      }
      for (let j = 0; j + 1 < ink.length; j++) {
        if (ink[j][1] < 0 || ink[j + 1][0] < 0) continue;
        const gap = ink[j + 1][0] - ink[j][1];
        if (gap < 0) { bad++; console.log(`OVERLAP ${w} ${pg} ${info.tag} „${info.txt}” linie ${j + 1}/${j + 2} odstęp ${gap.toFixed(0)}px`); }
        else if (gap < 2) console.log(`TOUCH   ${w} ${pg} ${info.tag} „${info.txt}” linie ${j + 1}/${j + 2} stykają się (${gap}px) — sprawdzić na zrzucie`);
      }
    }
    await p.close();
  }
  await br.close(); console.log('Nachodzenie linii:', bad);
})();
