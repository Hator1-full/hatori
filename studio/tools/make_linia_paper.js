// Tekstura kartki ze szkicem (Blender, reel-linia): 3000x4000 px = 30x40 j. sceny, środek = miejsce telefonu.
// node studio/tools/make_linia_paper.js  -> studio/video/hf/assets-linia/paper.png
const {chromium} = require('playwright'), path = require('path');
const R = path.resolve(__dirname, '../..'), OUT = R + '/studio/video/hf/assets-linia/paper.png';
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const j = (v, a) => v + (rnd() - .5) * a;
// odręczna linia: punkty z drganiem, wygładzona krzywą
function line(pts, w = 4, o = .75, c = '#3a3b3d') {
  const p = []; for (let i = 0; i < pts.length - 1; i++) { const [x1, y1] = pts[i], [x2, y2] = pts[i + 1], n = Math.max(2, Math.hypot(x2 - x1, y2 - y1) / 90 | 0);
    for (let k = 0; k < n; k++) p.push([j(x1 + (x2 - x1) * k / n, 5), j(y1 + (y2 - y1) * k / n, 5)]); }
  p.push(pts[pts.length - 1]);
  let d = `M${p[0][0]},${p[0][1]}`; for (let i = 1; i < p.length - 1; i++) d += ` Q${p[i][0]},${p[i][1]} ${(p[i][0] + p[i + 1][0]) / 2},${(p[i][1] + p[i + 1][1]) / 2}`;
  d += ` L${p[p.length - 1][0]},${p[p.length - 1][1]}`;
  return `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" opacity="${o}"/>`;
}
const box = (x, y, w, h, s = 4, o = .5) => line([[x, y], [x + w, y], [x + w, y + h], [x, y + h], [x, y + 3]], s, o);
function thumb(x, y, kind) {   // mini-szkic ekranu telefonu
  let s = box(x, y, 300, 540, 5, .6);
  s += line([[x + 30, y + 40], [x + 120, y + 40]], 6, .55);
  if (kind === 0) { s += box(x + 30, y + 80, 240, 170, 3, .4); for (let i = 0; i < 3; i++) s += line([[x + 30, y + 290 + i * 34], [x + 250 - i * 50, y + 290 + i * 34]], 4, .4); s += box(x + 30, y + 430, 240, 54, 4, .55); }
  if (kind === 1) { for (let r = 0; r < 2; r++) for (let q = 0; q < 2; q++) { s += box(x + 30 + q * 125, y + 90 + r * 200, 115, 180, 3, .45); s += line([[x + 40 + q * 125, y + 230 + r * 200], [x + 110 + q * 125, y + 230 + r * 200]], 3, .4); } }
  if (kind === 2) { for (let r = 0; r < 5; r++) for (let q = 0; q < 6; q++) s += box(x + 34 + q * 39, y + 100 + r * 39, 26, 26, 2.5, .35);
    s += `<rect x="${x + 34 + 5 * 39}" y="${y + 100 + 2 * 39}" width="26" height="26" fill="#C2362F" opacity=".75"/>`; s += box(x + 30, y + 430, 240, 54, 4, .55); }
  return s;
}
const arrow = (x1, y1, x2, y2) => line([[x1, y1], [(x1 + x2) / 2, j((y1 + y2) / 2, 30) - 30], [x2, y2]], 4, .5) + line([[x2 - 30, y2 - 18], [x2, y2], [x2 - 26, y2 + 22]], 4, .5);
let svg = '';
for (let x = 100; x < 3000; x += 100) svg += `<line x1="${x}" y1="0" x2="${x}" y2="4000" stroke="#C9CDD6" stroke-width="2" opacity=".35"/>`;
for (let y = 100; y < 4000; y += 100) svg += `<line x1="0" y1="${y}" x2="3000" y2="${y}" stroke="#C9CDD6" stroke-width="2" opacity=".35"/>`;
// lewy margines: przepływ start -> flota -> rezerwacja
[[0, 250, 'start'], [1, 1250, 'flota'], [2, 2250, 'rezerwacja']].forEach(([k, y, t]) => {
  svg += thumb(150, y, k); svg += `<text x="150" y="${y + 610}" class="n">${t}</text>`; });
svg += arrow(470, 640, 470, 1220) + arrow(470, 1640, 470, 2220);
// góra / prawa: notatki, kolory, wymiary
svg += `<text x="700" y="210" class="h">oktan · v1</text><text x="700" y="290" class="n">ciemny + czerwony, jeden akcent</text>`;
[['#1A1B1D', 0], ['#F2F3F0', 1], ['#C2362F', 2]].forEach(([c, i]) => { const cx = 2350 + i * 170, cy = 260;
  svg += `<circle cx="${cx}" cy="${cy}" r="62" fill="${c}" opacity="${c === '#F2F3F0' ? 0 : .8}"/>` + line([[cx - 60, cy], [cx, cy - 62], [cx + 62, cy], [cx, cy + 62], [cx - 58, cy + 6]], 4, .5); });
svg += `<text x="2280" y="420" class="n">kolory</text>`;
svg += line([[2350, 900], [2350, 3100]], 3, .45) + line([[2320, 900], [2380, 900]], 3, .45) + line([[2320, 3100], [2380, 3100]], 3, .45);
svg += `<text x="2420" y="2020" class="h">9:16</text>`;
svg += `<text x="2240" y="3500" class="n">1 klik = 1 rezerwacja</text>` + line([[2240, 3530], [2500, 3540], [2760, 3524]], 5, .55, '#C2362F');
svg += `<text x="700" y="3820" class="n">pierwszy ekran: auto + cena + termin</text>`;
// środek: linie konstrukcyjne pod telefon
svg += line([[1500, 900], [1500, 3100]], 2.5, .25) + line([[880, 2000], [2120, 2000]], 2.5, .25);
const html = `<html><head><style>
@font-face{font-family:J;src:url(file://${R}/design/fonts/jost/jost-latin-wght-normal.woff2);unicode-range:U+0000-00FF}
@font-face{font-family:J;src:url(file://${R}/design/fonts/jost/jost-latin-ext-wght-normal.woff2)}
body{margin:0;background:#EEECE7}.n{font:300 54px J;fill:#3a3b3d;opacity:.75}.h{font:400 76px J;fill:#3a3b3d;opacity:.8}</style></head>
<body><svg width="3000" height="4000" xmlns="http://www.w3.org/2000/svg">${svg}</svg></body></html>`;
(async () => { const b = await chromium.launch(), p = await b.newPage({viewport: {width: 3000, height: 4000}});
  const f = require('os').tmpdir() + '/linia_paper.html'; require('fs').writeFileSync(f, html); await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({path: OUT}); await b.close(); console.log(OUT); })();
