// Okładki Reels: duży hak + najlepszy kadr rolki. node studio/tools/reel_covers.js [id…]
// Wynik: sites/media/ig/<id>_cover.jpg (to wysyła ig_publish.py jako cover_url) i studio/content/out/<id>-cover.jpg.
// Tekst i treść mieszczą się w środkowym kadrze siatki profilu (y 240–1680).
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process'), { pathToFileURL } = require('url');
const R = path.resolve(__dirname, '../..'), OUT = R + '/studio/content/out', IG = R + '/sites/media/ig', TMP = require('os').tmpdir();
const r = s => `<span class="r">${s}</span>`;
// Od 27.12.2026: okładka = świat rolki na cały kadr (kolor tła bierzemy z samego filmu), nie ciemna plansza z ramką. Dwie podobne obok siebie są zabronione.
// id, miejsce kadru (część długości), wycinek y od–do (bez haka i napisów rolki), hak (HTML), kolor tekstu, kolor akcentu, opcjonalnie rozmiar
const INK = '#111213', WH = '#FFFFFF';
const C = [
  ['reel-pani', .004, 520, 1480, `Ta pani pracuje<br>${r('w&nbsp;6&nbsp;firmach naraz.')}`, WH, '#FFB4AA'],
  ['reel-klocki', .30, 480, 1440, `Pierwsza wersja<br>${r('będzie brzydka.')}`, INK, '#A32822', 112],
  ['reel-ekspres', .02, 500, 1440, `Ekspres za 3&nbsp;000 zł?<br>Biorę.<br>${r('Strona za 790&nbsp;zł?')}`, WH, '#FFB4AA'],
  ['reel-rentgen', .47, 500, 1440, `Tak widzi Cię klient.<br>${r('A&nbsp;tak widzi Cię<br>Google.')}`, WH, '#FF9A90'],
  ['reel-postanowienie', .4, 240, 1340, `Postanowienie:<br>strona firmy.<br>${r('Trzeci rok z&nbsp;rzędu.')}`, INK, '#A32822'],
  ['reel-glosowka', .5625, 420, 1440, `Nie umiesz<br>pisać tekstów?<br>${r('Nagraj głosówkę.')}`, WH, '#FFD98A'],
  ['reel-przycisk', 'studio/brand/plates/przycisk.jpg', 0, 0, `Kliknij<br>ten przycisk.`, INK, INK, 128], // zamiast części długości: gotowy kadr 1080×1920
];
const css = `@font-face{font-family:J;font-weight:100 900;src:url(${pathToFileURL(R + '/sites/szkico/fonts/jost-latin-ext-wght-normal.woff2').href});unicode-range:U+0100-02BA,U+1E00-1E9F,U+20A0-20C0}
@font-face{font-family:J;font-weight:100 900;src:url(${pathToFileURL(R + '/sites/szkico/fonts/jost-latin-wght-normal.woff2').href});unicode-range:U+0000-00FF,U+2000-206F}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;font-family:J;overflow:hidden}
h1{position:absolute;left:0;right:0;top:300px;text-align:center;font-weight:700;line-height:1.02;letter-spacing:-.035em}
.f{position:absolute;left:0;width:1080px}
.lg{position:absolute;left:430px;top:1756px;width:220px}`;
const snap = async (p, id) => {
  await p.goto(pathToFileURL(`${TMP}/cover.html`).href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
  await p.screenshot({ path: `${IG}/${id}_cover.jpg`, type: 'jpeg', quality: 92 }); fs.copyFileSync(`${IG}/${id}_cover.jpg`, `${OUT}/${id}-cover.jpg`); console.log(id);
};
(async () => {
  const want = process.argv.slice(2), b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [id, at, y0, y1, h, ink, acc, fs_ = 100] of C) {
    if (want.length && !want.includes(id)) continue;
    if (typeof at === 'string') {
      fs.writeFileSync(`${TMP}/cover.html`, `<meta charset="utf-8"><style>${css} body{background:url(${pathToFileURL(R + '/' + at).href}) center/cover;color:${ink}}h1{font-size:${fs_}px}</style><h1>${h}</h1><img class="lg" src="${pathToFileURL(R + `/studio/brand/logo/szkico-lockup-${ink === INK ? 'dark' : 'light'}.svg`).href}">`);
      await snap(p, id); continue;
    }
    const mp4 = `${OUT}/${id}.mp4`, fr = `${TMP}/${id}_fr.png`, px = y => [...execFileSync('ffmpeg', ['-v', 'error', '-i', fr, '-vf', `crop=30:6:0:${y},scale=1:1:flags=area`, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])].slice(0, 3).join(',');
    const d = +execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp4]).toString(), H = y1 - y0, T = 1600 - H + 60;
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', String(d * at), '-i', mp4, '-frames:v', '1', '-vf', `crop=1080:${H}:0:${y0}`, fr]);
    const top = px(0), bot = px(H - 6), m = 'linear-gradient(transparent,#000 12%,#000 88%,transparent)';
    fs.writeFileSync(`${TMP}/cover.html`, `<meta charset="utf-8"><style>${css} body{background:linear-gradient(rgb(${top}) ${T}px,rgb(${bot}) ${T + H}px);color:${ink}}h1{font-size:${fs_}px}.r{color:${acc}}</style><img class="f" style="top:${T}px;height:${H}px;-webkit-mask-image:${m}" src="${pathToFileURL(fr).href}"><h1>${h}</h1><img class="lg" src="${pathToFileURL(R + `/studio/brand/logo/szkico-lockup-${ink === INK ? 'dark' : 'light'}.svg`).href}">`);
    await snap(p, id);
  }
  await b.close();
})();
