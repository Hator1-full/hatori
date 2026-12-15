// Sprawdza, czy KAŻDY znak tekstu na stronie jest w pliku fontu, którym jest złożony.
// Użycie: node design/tools/glyphs.js http://localhost:8765/ strona1/ strona2/ ...
// Wymaga: playwright, python3 + fontTools (pip install fonttools brotli).
const {chromium} = require('playwright');
const {execFileSync} = require('child_process');
const path = require('path');
const [, , base, ...pages] = process.argv;
(async () => {
  const b = await chromium.launch();
  const need = {}; // css url -> {family -> chars}
  for (const pg of pages) {
    const p = await b.newPage();
    await p.goto(base + pg, {waitUntil: 'networkidle'});
    const r = await p.evaluate(() => {
      const links = [...document.querySelectorAll('link[href*="fonts.googleapis.com/css"]')].map(l => l.href);
      const faces = [];
      const scan = rules => { for (const r of rules) { if (r instanceof CSSFontFaceRule) { const fam = r.style.getPropertyValue('font-family').replace(/["']/g, '').trim(); const m = /url\(["']?([^"')]+)["']?\)/.exec(r.style.getPropertyValue('src')); if (m) faces.push([fam, new URL(m[1], r.parentStyleSheet.href || location.href).href]); } else if (r.styleSheet) { try { scan(r.styleSheet.cssRules); } catch (e) {} } else if (r.cssRules) scan(r.cssRules); } };
      for (const sh of document.styleSheets) { try { scan(sh.cssRules); } catch (e) {} }
      const used = {};
      const walk = n => {
        if (n.nodeType === 3 && n.textContent.trim()) {
          const el = n.parentElement; const cs = getComputedStyle(el);
          if (cs.display === 'none') return;
          const fam = cs.fontFamily.split(',')[0].replace(/["']/g, '').trim();
          used[fam] = (used[fam] || '') + n.textContent;
          // ::before/::after pomijamy (dekoracje)
        } else if (n.nodeType === 1 && !['SCRIPT', 'STYLE', 'NOSCRIPT', 'svg'].includes(n.tagName)) n.childNodes.forEach(walk);
      };
      walk(document.body);
      // wartości pól i placeholdery
      document.querySelectorAll('input,textarea,select option').forEach(el => {
        const fam = getComputedStyle(el).fontFamily.split(',')[0].replace(/["']/g, '').trim();
        used[fam] = (used[fam] || '') + (el.placeholder || '') + (el.tagName === 'OPTION' ? el.textContent : '');
      });
      return {links, faces, used};
    });
    for (const [fam, txt] of Object.entries(r.used)) {
      const set = [...new Set(txt.replace(/\s/g, ''))].join('');
      need[pg] = need[pg] || {links: r.links, faces: r.faces, fams: {}};
      need[pg].fams[fam] = set;
    }
    await p.close();
  }
  await b.close();
  const out = execFileSync('python3', ['-I', path.join(__dirname, 'glyphs_cmap.py')], {input: JSON.stringify(need)}).toString();
  process.stdout.write(out);
})();
