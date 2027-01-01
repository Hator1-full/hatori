// Karuzela „car-zaliczka” (kierunek Przedmiot): prawdziwa umowa na stole pod lampką, uwagi czerwonym ołówkiem.
//   node studio/tools/ig_umowa.js tex <folder>   → tekstury dla Blendera (druk, ołówek, kartka w kratkę, telefon) + pos.json w mm
//   V/bin/python studio/tools/blender_umowa.py <folder> <slajdy> [skala %] [próbki]   → <folder>/u_N.png
//   node studio/tools/ig_umowa.js slajdy <folder> → sites/media/ig/car-zaliczka_NN.jpg (bez renderów w folderze bierze gotowe z studio/brand/plates/umowa)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
const R = path.resolve(__dirname, '../..'), [, , CO, DIR] = process.argv, f = p => pathToFileURL(p).href, TMP = DIR + '/_t.html';
const nb = s => s.replace(/(^|[\s(„>])([aiouwzAIOUWZ]) /g, '$1$2&nbsp;');
const face = (n, p, s) => `@font-face{font-family:${n};src:url(${f(R + p + `latin-ext${s}`)});font-weight:100 900;unicode-range:U+0100-024F}@font-face{font-family:${n};src:url(${f(R + p + `latin${s}`)});font-weight:100 900;unicode-range:U+0000-00FF,U+2000-206F}`;
const FONT = face('J', '/sites/szkico/fonts/jost-', '-wght-normal.woff2') + face('H', '/studio/brand/fonts-hand/square-peg-', '-400-normal.woff2');
// punkt umowy: nazwa, mętny zapis, uwaga ołówkiem, zdanie na slajdzie
const P = [
  ['Domena', 'Wykonawca zarejestruje domenę na potrzeby strony internetowej.', 'Na kogo? Ma być na moją firmę.', 'Kto jest właścicielem domeny, ten decyduje o&nbsp;Twoim adresie.'],
  ['Poprawki', 'Cena obejmuje poprawki w rozsądnym zakresie.', 'Rozsądnym, czyli ile? Wpisać liczbę.', 'Dla wykonawcy rozsądnie to&nbsp;raz.<br>Dla&nbsp;Ciebie: do&nbsp;skutku.'],
  ['Termin', 'Strona zostanie wykonana w najkrótszym możliwym terminie.', 'Poproszę datę. I co, jeśli minie?', 'Bez daty nikt się nie spóźnia.'],
  ['Odbiór', 'Po zakończeniu prac Zamawiający otrzyma gotową stronę.', 'I hasła: domena, hosting, panel.', 'Strona bez haseł jest Twoja tylko z&nbsp;wyglądu.'],
  ['Utrzymanie', 'Koszty utrzymania strony zostaną ustalone w późniejszym czasie.', 'Ile co roku? Kwota przed podpisem.', 'Drogie rzeczy zaczynają się od „ustalimy później”.'],
];
const HAK = 'Przeczytaj&nbsp;to,<br>zanim&nbsp;wpłacisz<br>zaliczkę.', KONIEC = 'Zapisz i&nbsp;użyj z&nbsp;każdym wykonawcą. Z&nbsp;nami&nbsp;też.';
const LISTA = ['domena na moją firmę', 'ile rund poprawek', 'data i co po terminie', 'hasła do wszystkiego', 'ile płacę co roku'];
const MM = 14; // px na mm
(async () => {
  const b = await chromium.launch(), p = await b.newPage();
  const shot = async (w, h, html, out) => { await p.setViewportSize({ width: w, height: h }); fs.writeFileSync(TMP, `<!doctype html><meta charset="utf-8"><style>${FONT}*{margin:0;box-sizing:border-box}body{width:${w}px;height:${h}px;position:relative;overflow:hidden}</style>${html}`); await p.goto(f(TMP)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200); await p.screenshot({ path: out, ...(out.endsWith('.jpg') && { type: 'jpeg', quality: 93 }) }); };
  if (CO === 'tex') {
    const W = 210 * MM, H = 297 * MM, m = v => v * MM + 'px';
    const doc = (ink, pen) => `<style>body{background:#fff;color:#000;font-family:'Liberation Serif'}body.p{background:#000}
.t{position:absolute;left:0;width:100%;top:${m(17)};text-align:center;font-size:${m(7.4)};font-weight:700}.t2{position:absolute;left:0;width:100%;top:${m(28)};text-align:center;font-size:${m(4.6)}}
.c{position:absolute;left:${m(24)};width:${m(162)}}.c h3{font-size:${m(6.2)};line-height:1.2}.c p{font-size:${m(6)};line-height:1.32;margin-top:${m(1.4)};width:${m(150)};text-wrap:balance}
.n{position:absolute;left:${m(30)};font:400 ${m(16)}/1 H;color:#fff;-webkit-text-stroke:${m(.34)} #fff;white-space:nowrap;transform-origin:0 100%}.n span{display:inline-block}
.z{position:absolute;left:${m(24)};top:${m(268)};font-size:${m(6)}}.z2{position:absolute;right:${m(24)};top:${m(279)};width:${m(62)};border-top:${m(.25)} solid #000;text-align:center;font-size:${m(3.6)};padding-top:${m(1)}}</style>
${ink ? `<div class="t">Umowa na wykonanie strony internetowej</div><div class="t2">zawarta pomiędzy Wykonawcą a Zamawiającym</div>` : ''}
${P.map(([n, t, u], i) => (ink ? `<div class="c" style="top:${m(41 + i * 45)}"><h3>§ ${i + 1}. ${n}</h3><p>${nb(t)}</p></div>` : '') + (pen > i ? `<div class="n" id="n${i}" style="top:${m(67.2 + i * 45)};transform:rotate(${[-1.6, -.7, -1.9, -1.1, -2][i]}deg)">${u.split(' ').map((w, k) => `<span style="transform:translateY(${[0, 3, -4, 2, -2, 4][(k + i) % 6]}px) rotate(${[.6, -.8, .3, 1, -.5][(k * 2 + i) % 5]}deg)">${w}</span>`).join(' ')}</div>` : '')).join('')}
${ink ? `<div class="z">Zaliczka płatna w&nbsp;dniu podpisania umowy.</div><div class="z2">podpis Zamawiającego</div>` : ''}`;
    await shot(W, H, doc(true, 0), DIR + '/druk.png');
    for (let n = 1; n <= 5; n++) await shot(W, H, doc(false, n) + '<script>document.body.className="p"</script>', `${DIR}/olowek${n}.png`);
    const pos = await p.evaluate(([mm, n]) => [...Array(n).keys()].map(i => { const r = document.querySelector('#n' + i).getBoundingClientRect(); return { x0: r.left / mm, x1: r.right / mm, y0: r.top / mm, y1: r.bottom / mm }; }), [MM, 5]);
    await shot(W, H, '<style>body{background:#000}</style>', DIR + '/olowek0.png');
    const w = 148 * MM, h = 210 * MM;
    await shot(w, h, `<style>body{background:#fff linear-gradient(#9DB4C8 ${m(.18)},transparent 0) 0 0/100% ${m(5)}}body:before{content:'';position:absolute;inset:0;background:linear-gradient(90deg,#9DB4C8 ${m(.18)},transparent 0) 0 0/${m(5)} 100%;mix-blend-mode:multiply}img{position:absolute;left:${m(16)};bottom:${m(7)};height:${m(8)}}</style><img src="${f(R + '/studio/brand/logo/szkico-lockup-dark.svg')}">`, DIR + '/kratka.png');
    await shot(w, h, `<style>body{background:#000;color:#fff;font:400 ${m(19)}/1 H;-webkit-text-stroke:${m(.36)} #fff}div{position:absolute;white-space:nowrap}</style><div style="left:${m(14)};top:${m(16)};font-size:${m(25)};transform:rotate(-2deg)">Zanim wpłacę:</div>${LISTA.map((t, i) => `<div style="left:${m(16 + [0, 2, -1, 1, 0][i])};top:${m(54 + i * 28)};transform:rotate(${[-1.4, -.6, -1.8, -1, -.4][i]}deg)">– ${t}</div>`).join('')}`, DIR + '/lista.png');
    await shot(780, 1640, `<style>body{background:#F3F4F2;color:#171A19;font-family:J;padding:150px 60px 0}.k{font-size:38px;color:#5A615E}.v{font-size:46px;font-weight:600;margin:4px 0 44px}.a{font-size:118px;font-weight:700;letter-spacing:-.03em;margin:30px 0 70px}.b{position:absolute;left:60px;right:60px;bottom:120px;height:150px;line-height:150px;border-radius:20px;background:#B3211B;color:#fff;font-size:54px;font-weight:600;text-align:center}</style><div style="position:absolute;left:64px;top:44px;font-size:36px;font-weight:600">21:47</div><div style="font-size:62px;font-weight:700;margin-bottom:60px">Nowy przelew</div><div class="k">Tytuł</div><div class="v">Zaliczka za stronę</div><div class="k">Odbiorca</div><div class="v">Wykonawca strony</div><div class="k">Kwota</div><div class="a">1&nbsp;500,00&nbsp;zł</div><div class="b">Zatwierdź</div>`, DIR + '/telefon.png');
    fs.writeFileSync(DIR + '/pos.json', JSON.stringify(pos)); console.log(pos.map(o => `${o.x0.toFixed(0)}–${o.x1.toFixed(0)} × ${o.y0.toFixed(0)}–${o.y1.toFixed(0)} mm`).join(' | '));
  } else {
    const T = [HAK, ...P.map(x => x[3]), KONIEC];
    for (const [i, t] of T.entries()) await shot(1080, 1350, `<style>img{position:absolute;inset:0;width:1080px;height:1350px}body:after{content:'';position:absolute;inset:0;background:linear-gradient(rgba(12,7,4,.86) 12%,rgba(12,7,4,.55) 24%,transparent 40%)}h1{z-index:1;position:absolute;left:72px;right:72px;top:${i ? 84 : 52}px;font:${i ? '600 64px/1.1' : '700 114px/1.05'} J;letter-spacing:-.03em;color:#fff;text-wrap:balance}</style><img src="${f([`${DIR}/u_${i}.png`, `${R}/studio/brand/plates/umowa/u_${i}.jpg`].find(fs.existsSync))}"><h1>${t}</h1>`, `${R}/sites/media/ig/car-zaliczka_0${i + 1}.jpg`);
    console.log('slajdy:', T.length);
  }
  fs.unlinkSync(TMP); await b.close();
})();
