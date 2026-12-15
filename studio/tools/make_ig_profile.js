// Oprawa profilu Instagram Szkico: awatar 1080×1080, okładki wyróżnionych relacji 1080×1920,
// podgląd profilu (bio + wyróżnione + pierwsze 9 postów siatki).   node studio/tools/make_ig_profile.js
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const R = path.resolve(__dirname, '../..'), OUT = R + '/studio/brand/instagram/';
const rd = p => fs.readFileSync(R + '/' + p, 'utf8');
const icon = n => rd(`design/icons/lucide/svg/${n}.svg`).replace(/width="24"|height="24"/g, '').replace('<svg', '<svg class="ic"');
const FONT = `@font-face{font-family:Jost;src:url(${R}/sites/szkico/fonts/jost-latin-wght-normal.woff2) format('woff2');font-weight:100 900;unicode-range:U+0000-00FF}
@font-face{font-family:Jost;src:url(${R}/sites/szkico/fonts/jost-latin-ext-wght-normal.woff2) format('woff2');font-weight:100 900}`;
const INK = '#111213', PAPER = '#F7F7F5', RED = '#C2362F', CONC = '#E6E6E3';
// Wyróżnione relacje: krótkie nazwy (Instagram ucina ok. 15 znaków)
const HL = [['cennik', 'tag', 'Cennik'], ['realizacje', 'monitor-smartphone', 'Realizacje'], ['proces', 'pencil-line', 'Jak pracujemy'], ['faq', 'circle-help', 'Pytania'], ['kontakt', 'message-circle', 'Kontakt']];
const BIO = {
  name: 'Szkico · strony internetowe',
  category: 'Projektant stron internetowych',
  lines: ['Projektujemy i budujemy strony dla firm.', 'Od szkicu do strony, cena znana przed startem.', 'Landing od 499 zł · domena w cenie', '↓ Bezpłatna konsultacja (20 min)'],
  link: 'szkico.pl'
};
async function shot(b, html, w, h, out) {
  const tmp = OUT + '.tmp.html';
  fs.writeFileSync(tmp, `<!doctype html><meta charset="utf-8"><style>${FONT}*{margin:0;box-sizing:border-box}body{width:${w}px;height:${h}px;overflow:hidden;font-family:Jost}</style>${html}`);
  const p = await b.newPage({viewport: {width: w, height: h}});
  await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
  await p.screenshot({path: out}); await p.close(); fs.unlinkSync(tmp);
}
(async () => {
  const b = await chromium.launch();
  // awatar: sygnet na grafitowym tle (Instagram tnie do koła — sygnet mieści się w środkowych 70%)
  await shot(b, `<div style="width:1080px;height:1080px">${rd('studio/brand/logo/szkico-avatar.svg').replace('<svg', '<svg width="1080" height="1080"')}</div>`, 1080, 1080, OUT + 'avatar.png');
  // okładki wyróżnionych: grafit, ikona w środku (strefa koła ok. 600 px), bez napisu (nazwa jest pod kółkiem)
  for (const [id, ic] of HL) {
    await shot(b, `<style>body{background:${INK};display:grid;place-items:center}.ic{width:380px;height:380px;color:${PAPER};stroke-width:1.4}</style>${icon(ic)}`, 1080, 1920, OUT + `highlight-${id}.png`);
  }
  // podgląd profilu (makieta do oceny, nie do publikacji)
  const plan = JSON.parse(rd('studio/content/plan-30.json')).items;
  const grid = plan.slice(0, 9).map(it => {
    const f = it.format === 'reel' ? `sites/media/ig/${it.file.replace('.mp4', '_cover.jpg')}` : it.format === 'carousel' ? `studio/content/out/${it.file.replace('*', '01')}` : `studio/content/out/${it.file}`;
    const src = fs.existsSync(R + '/' + f) ? f : `sites/media/ig/${it.file.replace(/\.(png|mp4)$/, '').replace(/$/, it.format === 'carousel' ? '_01.jpg' : '.jpg')}`;
    return `<div class="g" style="background-image:url(${R}/${src})">${it.format === 'reel' ? '<span>▶</span>' : it.format === 'carousel' ? '<span>❐</span>' : ''}</div>`;
  });
  // Instagram pokazuje siatkę od najnowszego: odwracamy kolejność
  grid.reverse();
  const hls = HL.map(([id, ic, n]) => `<div class="hl"><div class="hc"><img src="${OUT}highlight-${id}.png"></div><p>${n}</p></div>`).join('');
  await shot(b, `<style>body{background:#fff;color:#000;padding:28px 18px;font-size:15px}
.top{display:flex;align-items:center;gap:28px}.av{width:96px;height:96px;border-radius:50%;overflow:hidden;flex:none}.av img{width:100%}
.st{display:flex;gap:26px;text-align:center}.st b{display:block;font-size:17px}.un{font-weight:700;font-size:20px;margin-bottom:10px}
.bio{margin-top:14px;line-height:1.4}.bio .nm{font-weight:600}.bio .ct{color:#737373}.bio a{color:#00376B;font-weight:600;text-decoration:none}
.btns{display:flex;gap:8px;margin-top:14px}.btns div{flex:1;background:#EFEFEF;border-radius:8px;text-align:center;padding:8px;font-weight:600}
.hls{display:flex;gap:16px;margin:20px 0 18px}.hl{text-align:center;width:66px}.hc{width:66px;height:66px;border-radius:50%;border:1px solid #DBDBDB;padding:3px}.hc img{width:100%;height:100%;border-radius:50%;object-fit:cover}.hl p{font-size:12px;margin-top:6px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:2px;margin:0 -18px}.g{aspect-ratio:4/5;background:center/cover;position:relative}.g span{position:absolute;right:8px;top:6px;color:#fff;font-size:18px;text-shadow:0 1px 3px rgba(0,0,0,.6)}</style>
<div class="un">szkico</div>
<div class="top"><div class="av"><img src="${OUT}avatar.png"></div><div class="st"><div><b>9</b>posty</div><div><b>0</b>obserwujący</div><div><b>0</b>obserwowani</div></div></div>
<div class="bio"><div class="nm">${BIO.name}</div><div class="ct">${BIO.category}</div>${BIO.lines.map(l => `<div>${l}</div>`).join('')}<a>${BIO.link}</a></div>
<div class="btns"><div>Obserwuj</div><div>Wiadomość</div><div>Kontakt</div></div>
<div class="hls">${hls}</div><div class="grid">${grid.join('')}</div>`, 430, 1280, OUT + 'podglad-profilu.png');
  await b.close();
  fs.writeFileSync(OUT + 'bio.txt', [BIO.name, BIO.category, ...BIO.lines, BIO.link].join('\n') + '\n');
  console.log('ok', fs.readdirSync(OUT).join(' '));
})();
