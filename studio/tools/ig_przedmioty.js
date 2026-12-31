// Karuzele i relacje w kierunku „Przedmiot” (strategia 2027-01): prawdziwe tła z Blendera (studio/tools/blender_przedmiot.py → studio/brand/plates/*.jpg), tekst leży na kartce.
//   node studio/tools/ig_przedmioty.js [id…] → sites/media/ig/<id>[_NN].jpg + pozycja w studio/publish/queue.json (status i data istniejącej pozycji zostają)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
const R = path.resolve(__dirname, '../..'), Q = R + '/studio/publish/queue.json', M = R + '/sites/media/ig/', URL = 'https://hator1-full.github.io/hatori/media/ig/';
const f = p => pathToFileURL(p).href, TMP = require('os').tmpdir() + '/ig_prz.html', P = n => f(`${R}/studio/brand/plates/${n}.jpg`);
const W = {}; new Function('window', fs.readFileSync(R + '/sites/szkico/data/config.js', 'utf8'))(W); const PR = W.SZKICO.prices; // ceny tylko z config.js
const zl = k => { const n = typeof PR[k] === 'object' ? PR[k].from ?? PR[k].price : PR[k]; return String(n).replace(/\B(?=(\d{3})+$)/g, '&nbsp;') + '&nbsp;zł'; };
const nb = s => s.replace(/(^|[\s(„>])([aiouwzAIOUWZ]) /g, '$1$2&nbsp;');
const CSS = `@font-face{font-family:J;src:url(${f(R + '/sites/szkico/fonts/jost-latin-ext-wght-normal.woff2')});font-weight:100 900;unicode-range:U+0100-024F}
@font-face{font-family:J;src:url(${f(R + '/sites/szkico/fonts/jost-latin-wght-normal.woff2')});font-weight:100 900;unicode-range:U+0000-00FF,U+2000-206F}
*{margin:0;box-sizing:border-box}body{width:1080px;overflow:hidden;font-family:J;position:relative;color:#1A1A19}
.bg{position:absolute;inset:0;width:100%;height:100%}
.sheet{position:absolute;left:101px;width:840px;height:1070px;padding:76px 72px;transform:rotate(-1.2deg);mix-blend-mode:multiply}
.sheet h2{font-size:78px;line-height:1.02;font-weight:700;letter-spacing:-.035em}
.sheet p{font-size:39px;line-height:1.34;margin-top:30px}.sheet .s{font-size:32px;color:#55544F}
.row{display:flex;justify-content:space-between;align-items:baseline;gap:24px;font-size:42px;font-weight:600;padding:25px 0;box-shadow:0 1.5px 0 rgba(26,26,25,.2)}.row span{display:block;font-size:30px;font-weight:400;color:#55544F;margin-top:2px}.row b{font-weight:700;white-space:nowrap}
.red,.row span.red{color:#A8201A;font-size:inherit;font-weight:700;display:inline;margin:0}
.top{position:absolute;left:0;width:100%;text-align:center;font-weight:700;letter-spacing:-.04em;line-height:1}
.foto{position:absolute;width:330px;background:#FBFAF6;padding:16px 16px 58px;box-shadow:0 2px 3px rgba(40,34,20,.35),0 22px 34px rgba(40,34,20,.34);transform:rotate(3deg)}.foto img{display:block;width:298px;height:298px;object-fit:cover;filter:saturate(.86) contrast(1.02)}
.lg{position:absolute;height:40px}`;
const lg = (top, left = 440) => `<img class="lg" style="top:${top}px;left:${left}px" src="${f(R + '/studio/brand/logo/szkico-lockup-dark.svg')}">`;
const row = (a, b, c) => `<div class="row"><div>${a}<span>${b}</span></div><b>${c}</b></div>`;
// typ: 'car' (1080×1350, lista slajdów) albo 'st' (1080×1920, jeden kadr); slajd = [tło, HTML na kartce, HTML poza kartką]
const N = {
  'car-start-2': { typ: 'car', date: '2027-01-02', at: '2027-01-02T12:13',
    caption: `Pierwszy raz u nas? To najkrótsza droga.

Szkico robi strony internetowe dla firm: warsztatów, salonów, ekip remontowych, gabinetów, sklepów. Pracujemy w całej Polsce, a w Śremie i Poznaniu możemy się spotkać.

Na slajdach: kto odbiera telefon, ile to kosztuje, na kogo jest domena i co przygotować.

Masz już stronę? Wyślij nam jej adres w wiadomości albo wejdź na szkico.pl/test. Napiszemy, co pęka jako pierwsze. Za darmo.

#stronainternetowa #stronadlafirmy #małafirma #śrem #szkico`,
    s: [
      ['start', '', `<div class="top" style="top:104px;font-size:124px">Strona dla<br>Twojej firmy.</div><div class="top" style="top:1226px;font-size:40px;font-weight:500;letter-spacing:-.01em">Cztery pytania, zanim napiszesz</div>`],
      ['kartka', `<h2>Kto to robi?</h2><p style="margin-top:480px">Nazywam się Anton. Projektuję stronę, buduję ją i&nbsp;odbieram telefon.</p><p>Od pierwszej rozmowy do startu masz <b>jeden numer</b>.</p>`, `<div class="foto" style="left:360px;top:330px"><img src="${f(R + '/sites/szkico/img/new/anton.webp')}"></div>`],
      ['kartka', `<h2>Ile to kosztuje?</h2><div style="margin-top:34px">${row('Landing', 'jedna usługa, jedna strona', zl('landing'))}${row('Wizytówka', 'oferta, cennik, godziny, mapa', zl('wizytowka'))}${row('Strona firmowa', 'do 5 podstron', zl('firmowa'))}${row('Sklep', 'koszyk, płatności, dostawa', 'od ' + zl('sklep'))}</div><p style="max-width:560px">Domena w&nbsp;cenie. Kwotę dostajesz na piśmie, zanim zaczniemy.</p>`],
      ['kartka', `<h2>Co mam na piśmie?</h2><div style="margin-top:34px">${row('Domena', 'adres Twojej strony', '<span class="red">na&nbsp;Ciebie</span>')}${row('Zakres, termin, cena', 'zanim wpłacisz zaliczkę', 'z&nbsp;góry')}${row('Zaliczka', 'reszta po akceptacji projektu', '50%')}${row('Poprawki', 'dwie rundy', 'w&nbsp;cenie')}</div><p style="max-width:520px">Tego samego wymagaj od każdego wykonawcy.</p>`],
      ['kartka', `<h2>Co mam przygotować?</h2><div style="margin-top:34px">${row('Kilka zdjęć', 'telefon i&nbsp;dzienne światło wystarczą', '')}${row('Cennik', 'może być na kartce', '')}${row('Dwie minuty rozmowy', 'co robisz, gdzie i&nbsp;dla kogo', '')}${row('Logo', 'jeśli masz', '')}</div><p style="max-width:520px">Resztę układamy razem.</p>`],
      ['start', '', `<div class="top" style="top:96px;font-size:92px">Masz stronę?<br>Wyślij adres.</div><div class="top" style="top:310px;font-size:42px;font-weight:500;letter-spacing:-.01em">Sprawdzimy ją za darmo: szkico.pl/test</div><div class="top" style="top:1212px;font-size:42px;font-weight:500;letter-spacing:-.01em">Nie masz? Napisz, czym się zajmujesz.</div>`],
    ] },
  'st-cennik-2': { typ: 'st', date: '2027-01-04', at: '2027-01-04T10:13', s: [['kartka9', `<h2>Cennik</h2><div style="margin-top:34px">${row('Landing', 'jedna usługa, jedna strona', zl('landing'))}${row('Wizytówka', 'oferta, cennik, godziny, mapa', zl('wizytowka'))}${row('Strona firmowa', 'do 5 podstron', zl('firmowa'))}${row('Sklep', 'koszyk, płatności, dostawa', 'od ' + zl('sklep'))}</div><p style="max-width:560px">Domena w&nbsp;cenie. Kwota na piśmie, zanim zaczniemy.</p>`]] },
  'st-zasady': { typ: 'st', date: '2026-12-30', at: '2026-12-30T10:13', s: [['kartka9', `<h2>Na kogo jest Twoja domena?</h2><p>Sprawdź na fakturze albo w panelu firmy, w&nbsp;której ją kupiono.</p><p>Jeśli widzisz tam nazwisko osoby, która robiła stronę, <b>to ona decyduje</b>, co się z&nbsp;adresem stanie.</p><p style="max-width:520px">U nas domena od pierwszego dnia jest <b class="red">na Ciebie</b>.</p>`]] },
  'st-test': { typ: 'st', date: '2027-01-02', at: '2027-01-02T10:13', s: [['kartka9', `<h2>Darmowy test strony</h2><div style="margin-top:34px">${row('Ty', 'wysyłasz adres strony', '')}${row('My', 'sprawdzamy numer, formularz i&nbsp;Google', '')}${row('Ty', 'dostajesz trzy rzeczy do poprawy', '')}</div><p style="max-width:540px">Bez haseł i&nbsp;bez wydzwaniania. Adres wyślij w&nbsp;wiadomości albo na <b>szkico.pl/test</b>.</p>`]] },
};
(async () => {
  const want = process.argv.slice(2), q = JSON.parse(fs.readFileSync(Q, 'utf8')), b = await chromium.launch(), p = await b.newPage();
  for (const [id, c] of Object.entries(N)) {
    if (want.length && !want.includes(id)) continue;
    const h = c.typ === 'st' ? 1920 : 1350, media = [];
    await p.setViewportSize({ width: 1080, height: h });
    for (const [i, [bg, sheet, out = '']] of c.s.entries()) {
      const file = c.typ === 'st' ? `${id}.jpg` : `${id}_${String(i + 1).padStart(2, '0')}.jpg`, y = c.typ === 'st' ? 445 : 126;
      fs.writeFileSync(TMP, `<!doctype html><meta charset="utf-8"><style>${CSS}body{height:${h}px}</style><body><img class="bg" src="${P(bg)}">${sheet ? `<div class="sheet" style="top:${y}px">${nb(sheet)}</div>` : ''}${nb(out)}${c.typ === 'st' ? lg(1740) : ''}</body>`);
      await p.goto(f(TMP)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
      const over = await p.evaluate(() => { const s = document.querySelector('.sheet'); return s ? s.scrollHeight - s.clientHeight : 0; }); if (over > 0) console.log('UWAGA: tekst wychodzi poza kartkę', id, i + 1, over);
      await p.screenshot({ path: M + file, type: 'jpeg', quality: 93 }); media.push(URL + file);
    }
    const old = q.items.find(x => x.id === id), it = { id, date: c.date, at: c.at, ...(c.caption && { caption: c.caption }), type: c.typ === 'st' ? 'STORY' : 'CAROUSEL', media, status: 'READY_TO_PUBLISH' };
    old ? Object.assign(old, { caption: it.caption, media }) : q.items.push(it);
    console.log(id, media.length);
  }
  fs.writeFileSync(Q, JSON.stringify(q, null, 2) + '\n'); await b.close();
})();
