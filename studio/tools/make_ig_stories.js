// Relacje (Stories) 1080×1920 do wyróżnionych Szkico: Cennik, Realizacje, Proces, Pytania, Kontakt.
// node studio/tools/make_ig_stories.js  →  studio/brand/instagram/stories/*.png
// Treści z sites/szkico (ceny, proces, FAQ). Bez ramki-narożników i bez kropki REC (zasada kont Instagram).
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const R = path.resolve(__dirname, '../..'), OUT = R + '/studio/brand/instagram/stories/';
const FONT = `@font-face{font-family:Jost;src:url(${R}/sites/szkico/fonts/jost-latin-wght-normal.woff2) format('woff2');font-weight:100 900;unicode-range:U+0000-00FF}
@font-face{font-family:Jost;src:url(${R}/sites/szkico/fonts/jost-latin-ext-wght-normal.woff2) format('woff2');font-weight:100 900}`;
const CSS = `${FONT}*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;font-family:Jost;background:#111213;color:#F7F7F5;position:relative}
.logo{position:absolute;left:96px;top:200px;height:58px}
.main{position:absolute;left:96px;right:96px;top:420px}
.k{font-size:34px;color:#E8675F;font-weight:500;margin-bottom:26px}
h1{font-size:104px;line-height:1.06;font-weight:500;letter-spacing:-.01em}
h1 span{color:#9A9B9D}
.rows{margin-top:56px}
.row{display:flex;justify-content:space-between;align-items:baseline;gap:30px;padding:30px 0;border-top:1px solid rgba(255,255,255,.13);font-size:46px}
.row b{font-weight:500}.row i{font-style:normal;color:#C9CACB;font-size:40px}
.step{padding:24px 0;border-top:1px solid rgba(255,255,255,.13)}
.step .t{font-size:32px;color:#E8675F;font-weight:500}.step h3{font-size:46px;font-weight:500;margin:6px 0}.step p{font-size:34px;line-height:1.4;color:#C9CACB}
.note{margin-top:46px;font-size:36px;line-height:1.45;color:#C9CACB}
.foot{position:absolute;left:96px;right:96px;bottom:230px;font-size:40px;font-weight:500}
.foot span{color:#9A9B9D;font-weight:400}
.phone{position:absolute;left:50%;transform:translateX(-50%);top:800px;width:440px;border-radius:40px;border:10px solid #2A2B2D;overflow:hidden;height:790px}
.phone img{width:100%;display:block}`;
const logo = `<img class="logo" src="${R}/studio/brand/logo/szkico-lockup-light.svg">`;
const page = (body) => `<!doctype html><meta charset="utf-8"><style>${CSS}</style>${logo}${body}`;

const P = [['Landing page', '499 zł'], ['Wizytówka', '799 zł'], ['Strona firmowa', '1 199 zł'], ['Premium', '1 899 zł'], ['Sklep', 'od 1 999 zł']];
const STEPS = [['Dzień 1', 'Bezpłatna konsultacja', '20 minut o Twojej firmie i klientach.'], ['Dzień 3', 'Kierunek i stała cena', 'Wiesz, co dostaniesz i za ile, zanim zapłacisz.'], ['Tydzień 1–2', 'Projekt i produkcja', 'Dwie rundy poprawek w cenie.'], ['Tydzień 3', 'Start', 'Publikacja, SEO, wizytówka Google, instrukcja zmian.']];
const FAQ = [['Czy domena jest w cenie?', 'Tak, przy każdej stronie.'], ['Ile to trwa?', 'Wizytówka 1–2 tygodnie, strona firmowa 2–3.'], ['Sam zmienię ceny i godziny?', 'Tak, dostajesz prostą instrukcję.'], ['Jak płacę?', '50% na start, reszta przed publikacją.']];
const WORKS = [['oktan', 'OKTAN', 'Wynajem aut sportowych'], ['polysk-detailing', 'Połysk', 'Detailing samochodowy'], ['slodowa', 'Słodowa', 'Bar i burgerownia']];

const S = {
  'cennik': page(`<div class="main"><p class="k">Cennik</p><h1>Ceny bez <span>„zależy”.</span></h1>
    <div class="rows">${P.map(([a, b]) => `<div class="row"><b>${a}</b><span>${b}</span></div>`).join('')}</div>
    <p class="note">W każdej: wersja na telefon, podstawy SEO, cookies i&nbsp;RODO, formularz, domena.</p></div>
    <p class="foot">Kalkulator ceny <span>szkico.pl/uslugi</span></p>`),
  'proces': page(`<div class="main"><p class="k">Proces</p><h1>Od szkicu <span>do strony.</span></h1>
    <div class="rows">${STEPS.map(([t, h, p]) => `<div class="step"><p class="t">${t}</p><h3>${h}</h3><p>${p}</p></div>`).join('')}</div></div>`),
  'pytania': page(`<div class="main"><p class="k">Pytania</p><h1>Krótko <span>i&nbsp;konkretnie.</span></h1>
    <div class="rows">${FAQ.map(([q, a]) => `<div class="step"><h3>${q}</h3><p>${a}</p></div>`).join('')}</div></div>
    <p class="foot">Więcej odpowiedzi <span>szkico.pl/uslugi</span></p>`),
  'kontakt': page(`<div class="main"><p class="k">Kontakt</p><h1>Bezpłatna <span>konsultacja, 20&nbsp;min.</span></h1>
    <div class="rows"><div class="row"><b>E-mail</b><i>kontakt@szkico.pl</i></div><div class="row"><b>Telefon</b><i>+48 796 764 404</i></div><div class="row"><b>WhatsApp</b><i>+48 796 764 404</i></div><div class="row"><b>Strona</b><i>szkico.pl</i></div></div>
    <p class="note">Albo napisz tu w wiadomości słowo STRONA, odpiszemy z terminem rozmowy.</p></div>`),
};
WORKS.forEach(([s, n, w]) => {
  S['realizacje-' + s] = page(`<div class="main"><p class="k">Realizacje</p><h1>${n} <span>${w.toLowerCase().replace(/ ([aiouwz]) /g, ' $1&nbsp;')}</span></h1></div>
    <div class="phone"><img src="${R}/sites/portfolio/${s}-m.webp"></div>
    <p class="foot">Projekt koncepcyjny <span>szkico.pl/realizacje</span></p>`);
});

(async () => {
  fs.mkdirSync(OUT, {recursive: true});
  const b = await chromium.launch();
  for (const [id, html] of Object.entries(S)) {
    const tmp = OUT + '.tmp.html'; fs.writeFileSync(tmp, html);
    const p = await b.newPage({viewport: {width: 1080, height: 1920}});
    await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    const over = await p.evaluate(() => [...document.querySelectorAll('.main,.foot')].some(e => e.getBoundingClientRect().bottom > 1700));
    if (over) console.log('UWAGA: treść wchodzi w dolną strefę', id);
    await p.screenshot({path: OUT + id + '.png'}); await p.close(); fs.unlinkSync(tmp);
  }
  await b.close(); console.log('ok', Object.keys(S).length, 'relacji →', OUT);
})();
