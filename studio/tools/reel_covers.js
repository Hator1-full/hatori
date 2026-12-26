// Okładki Reels: duży hak + najlepszy kadr rolki. node studio/tools/reel_covers.js [id…]
// Wynik: sites/media/ig/<id>_cover.jpg (to wysyła ig_publish.py jako cover_url) i studio/content/out/<id>-cover.jpg.
// Tekst i treść mieszczą się w środkowym kadrze siatki profilu (y 240–1680).
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process'), { pathToFileURL } = require('url');
const R = path.resolve(__dirname, '../..'), OUT = R + '/studio/content/out', IG = R + '/sites/media/ig', TMP = require('os').tmpdir();
const r = s => `<span class="r">${s}</span>`;
// id, miejsce kadru (część długości), górna krawędź wycinka, hak (HTML)
const C = [
  ['reel-fanpage', .55, 420, `Klient pyta o&nbsp;stronę,<br>a&nbsp;Ty wysyłasz<br>${r('link do Facebooka.')}`],
  ['reel-zamow', .70, 520, `Jak wygląda<br>${r('zamówienie strony?')}`],
  ['reel-szwagier', .40, 420, `„Szwagier zrobi taniej.”<br>${r('3&nbsp;miesiące później')}`],
  ['reel-panel', .55, 420, `Zmiana ceny na stronie<br>${r('trwa tydzień?')}`],
  ['reel-priv', .40, 540, `Pytasz o&nbsp;cenę,<br>a&nbsp;oni ${r('„na priv”.')}`],
  ['reel-499', .40, 420, `Strona za ${r('499&nbsp;zł.')}<br>Co jest w&nbsp;środku?`],
  ['reel-stara', .25, 420, `Twoja strona z&nbsp;2012<br>${r('na telefonie klienta.')}`],
  ['reel-godziny', .5, 400, `Na stronie: otwarte<br>${r('do 18:00.')}<br>Na drzwiach?`],
  ['reel-linia', .155, 380, `Od jednej linii<br>do ${r('nowej rezerwacji.')}`],
  ['reel-konsult', .85, 420, `Co się dzieje<br>na ${r('bezpłatnej konsultacji?')}`],
  ['reel-dom', .97, 600, `Domena, hosting,<br>strona. ${r('Co to jest?')}`],
  ['reel-formularz', .27, 420, `${r('12&nbsp;pól')} w&nbsp;formularzu?<br>Klient nie dojdzie<br>do końca.`],
  ['reel-mail', .27, 420, `Twój mail firmowy:<br>${r('kowalski1987<br>@gmail.com?')}`],
  ['reel-zdjecie', .58, 420, `Zdjęcie z&nbsp;telefonu<br>waży ${r('8&nbsp;MB.')}<br>Co z&nbsp;nim robimy?`],
  ['reel-onas', .36, 420, `Nikt nie czyta<br>Twojego ${r('„O&nbsp;nas”.')}`],
  ['reel-mapa', .37, 420, `Szukają mechanika.<br>${r('Znajdują sąsiada.')}`],
  ['reel-zapytanie', .5, 420, `Klient wysłał<br>formularz.<br>${r('I&nbsp;co dalej?')}`],
  ['reel-swieta', .65, 170, `25&nbsp;grudnia.<br>${r('Kto dziś odbiera<br>telefony?')}`],
  ['reel-crash', .70, 180, `Zanim oddamy stronę,<br>${r('próbujemy ją zepsuć.')}`],
  ['reel-haslo', .47, 175, `Kto ma ${r('hasło')}<br>do Twojej strony?`],
  ['reel-tory', .24, 170, `Nowa strona działa.<br>${r('Klienci jadą<br>na starą.')}`],
  ['reel-pani', .004, 420, `Ta pani pracuje<br>${r('w&nbsp;6&nbsp;firmach naraz.')}`],
  ['reel-klocki', .515, 165, `Pierwsza wersja<br>Twojej strony<br>${r('będzie brzydka.')}`],
  ['reel-ekspres', .168, 195, `Ekspres za 3&nbsp;000&nbsp;zł?<br>Biorę. ${r('Strona za 1&nbsp;299?<br>Przemyślę.')}`],
  ['reel-rentgen', .003, 430, `Tak widzi Cię klient.<br>${r('A&nbsp;tak widzi Cię<br>Google.')}`],
  ['reel-postanowienie', .4, 190, `Postanowienie:<br>strona firmy.<br>${r('Trzeci rok z&nbsp;rzędu.')}`],
  ['reel-glosowka', .56, 150, `Nie umiesz pisać<br>tekstów na stronę?<br>${r('Nagraj głosówkę.')}`],
];
const css = `@font-face{font-family:J;font-weight:100 900;src:url(${pathToFileURL(R + '/studio/video/hf/reel-zamow/assets/fonts/jost-latin-ext-wght-normal.woff2').href});unicode-range:U+0100-02BA,U+1E00-1E9F,U+20A0-20C0}
@font-face{font-family:J;font-weight:100 900;src:url(${pathToFileURL(R + '/studio/video/hf/reel-zamow/assets/fonts/jost-latin-wght-normal.woff2').href});unicode-range:U+0000-00FF,U+2000-206F}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:#111213;font-family:J;color:#F7F7F5;overflow:hidden}
h1{position:absolute;left:80px;right:80px;top:290px;font-size:86px;font-weight:700;line-height:1.06;letter-spacing:-.025em}.r{color:#E8675F}
.f{position:absolute;left:50%;top:740px;width:760px;height:930px;transform:translateX(-50%);overflow:hidden;border-radius:4px;box-shadow:0 40px 100px rgba(0,0,0,.55)}
.f img{width:100%;height:100%;object-fit:cover;object-position:50% 40%}
.lg{position:absolute;left:80px;top:1730px;height:58px}`;
(async () => {
  const want = process.argv.slice(2), b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [id, at, y0, h] of C) {
    if (want.length && !want.includes(id)) continue;
    const mp4 = `${OUT}/${id}.mp4`, fr = `${TMP}/${id}_fr.jpg`;
    const d = +execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp4]).toString();
    // kadr bez napisu z rolki: wycinek y 420–1720 (telefon / scena)
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', String(d * at), '-i', mp4, '-frames:v', '1', '-vf', `crop=1080:1300:0:${y0}`, '-q:v', '2', fr]);
    fs.writeFileSync(`${TMP}/cover.html`, `<meta charset="utf-8"><style>${css}</style><h1>${h}</h1><div class="f"><img src="${pathToFileURL(fr).href}"></div><img class="lg" src="${pathToFileURL(R + '/studio/brand/logo/szkico-lockup-light.svg').href}">`);
    await p.goto(pathToFileURL(`${TMP}/cover.html`).href);
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
    await p.screenshot({ path: `${IG}/${id}_cover.jpg`, type: 'jpeg', quality: 90 });
    fs.copyFileSync(`${IG}/${id}_cover.jpg`, `${OUT}/${id}-cover.jpg`); console.log(id);
  }
  await b.close();
})();
