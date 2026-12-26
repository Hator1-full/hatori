// Samodzielne relacje Szkico (nie zapowiedzi postów; właściciel 16.12.2026: «inne niż reszta treści»), 1–2 dziennie.
//   node studio/tools/ig_stories.js [id…]  → sites/media/ig/<id>.jpg + pozycje STORY w studio/publish/queue.json (10:13 i 15:13)
// Treść w strefie bezpiecznej y 250–1560. Tylko Jost, graphite/papier/czerwień, bez emoji, bez wymyślonych liczb.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
const R = path.resolve(__dirname, '../..'), Q = R + '/studio/publish/queue.json', M = R + '/sites/media/ig/', URL = 'https://hator1-full.github.io/hatori/media/ig/';
const f = p => pathToFileURL(p).href, TMP = require('os').tmpdir() + '/ig_st.html';
const logoL = f(R + '/studio/brand/logo/szkico-lockup-light.svg'), logoD = f(R + '/studio/brand/logo/szkico-lockup-dark.svg');
const shot = f(R + '/sites/portfolio/polysk-detailing-m.webp');
const CSS = `@font-face{font-family:J;src:url(${f(R + '/sites/szkico/fonts/jost-latin-ext-wght-normal.woff2')});font-weight:100 900;unicode-range:U+0100-024F}
@font-face{font-family:J;src:url(${f(R + '/sites/szkico/fonts/jost-latin-wght-normal.woff2')});font-weight:100 900;unicode-range:U+0000-00FF,U+2000-206F}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;font-family:J;position:relative}
.d{background:#111213;color:#F7F7F5}.l{background:#F4F4F1;color:#111213}.rd{background:#C2362F;color:#FFF}
.lg{position:absolute;left:96px;top:1700px;height:50px}.k{position:absolute;left:96px;top:290px;font-size:34px;font-weight:500;color:#E8675F}.l .k{color:#B02E28}.rd .k{color:#FFF;opacity:.8}
h1{position:absolute;left:96px;right:96px;top:350px;font-size:92px;line-height:1.04;font-weight:700;letter-spacing:-.03em}
p.t{position:absolute;left:96px;right:96px;font-size:44px;line-height:1.3}.g{color:#9A9C9F}.l .g{color:#56585B}.r{color:#E8675F}.l .r{color:#B02E28}
.big{position:absolute;left:0;width:1080px;text-align:center;font-weight:700;letter-spacing:-.05em}
.row{position:absolute;left:96px;right:96px;height:120px;display:flex;justify-content:space-between;align-items:center;font-size:46px;box-shadow:0 1px 0 rgba(247,247,245,.12)}
.l .row{box-shadow:0 1px 0 rgba(17,18,19,.12)}.row b{font-weight:700}
.ph{position:absolute;left:300px;top:760px;width:480px;height:880px;border-radius:56px;background:#0E0F10;padding:14px;box-shadow:0 40px 90px rgba(0,0,0,.45)}
.ph img{width:100%;height:100%;object-fit:cover;object-position:top;border-radius:44px}
.btn{position:absolute;left:96px;right:96px;height:150px;border-radius:6px;font-size:48px;font-weight:600;line-height:150px;text-align:center}
.ck{display:inline-block;width:34px;height:18px;border-left:6px solid currentColor;border-bottom:6px solid currentColor;transform:translateY(-10px) rotate(-45deg);margin-right:30px}`;
const nb = s => s.replace(/(^|[\s(„>])([aiouwzAIOUWZ]) /g, '$1$2&nbsp;');
// id, dzień, godzina, klasa tła, HTML
const S = [
  ['st-test5', '2026-12-17', '10:13', 'd', `<p class="k">Test na dziś</p><h1>Otwórz swoją stronę na telefonie.</h1>
   <div class="big" style="top:820px;font-size:420px;line-height:1">5</div><p class="t" style="top:1290px;text-align:center">sekund. Widzisz numer telefonu i&nbsp;cenę?<br><span class="g">Jeśli nie, klient też ich nie widzi.</span></p>`],
  ['st-mit', '2026-12-17', '15:13', 'l', `<p class="k">Mit</p><h1>„Strona to wydatek raz na 10 lat.”</h1>
   <p class="t" style="top:900px"><b>Prawda:</b> ceny, godziny i&nbsp;zdjęcia zmieniają się co sezon. Strona, której nie zmieniasz, po roku mówi klientom nieprawdę.</p>
   <p class="t g" style="top:1330px">Dlatego w&nbsp;każdej stronie Szkico zmieniasz je sam.</p>`],
  ['st-kulisy', '2026-12-18', '10:13', 'd', `<p class="k">Kulisy</p><h1>Projekt zaczynamy od telefonu, nie od komputera.</h1>
   <div class="ph"><img src="${shot}"></div><p class="t g" style="top:1660px;font-size:30px;text-align:center">Połysk Detailing · projekt koncepcyjny</p>`],
  ['st-zgadnij', '2026-12-18', '15:13', 'rd', `<p class="k">Zgadnij</p><h1>Co klient sprawdza na stronie jako pierwsze?</h1>
   <div class="btn" style="top:900px;background:rgba(255,255,255,.14)">Cennik</div><div class="btn" style="top:1080px;background:rgba(255,255,255,.14)">Godziny otwarcia</div>
   <div class="btn" style="top:1260px;background:rgba(255,255,255,.14)">Numer telefonu</div><p class="t" style="top:1460px;text-align:center;font-size:38px">Odpowiedź jutro w&nbsp;relacjach.</p>`],
  ['st-odp', '2026-12-19', '10:13', 'l', `<p class="k">Odpowiedź</p><h1>To zależy od branży. Dlatego wszystkie trzy są na pierwszym ekranie.</h1>
   <div class="row" style="top:980px"><span><i class="ck"></i>Cennik</span><b>bez „na priv”</b></div>
   <div class="row" style="top:1100px"><span><i class="ck"></i>Godziny</span><b>aktualne</b></div>
   <div class="row" style="top:1220px"><span><i class="ck"></i>Telefon</span><b>klikalny</b></div>`],
  ['st-ceny', '2026-12-19', '15:13', 'd', `<p class="k">Bez „na priv”</p><h1>Ile kosztuje strona w&nbsp;Szkico?</h1>
   <div class="row" style="top:760px"><span>Landing page</span><b>499 zł</b></div><div class="row" style="top:880px"><span>Wizytówka</span><b>799 zł</b></div>
   <div class="row" style="top:1000px"><span>Strona firmowa</span><b>1&nbsp;199 zł</b></div><div class="row" style="top:1120px"><span>Premium</span><b>1&nbsp;899 zł</b></div>
   <div class="row" style="top:1240px"><span>Sklep</span><b>od 1&nbsp;999 zł</b></div><p class="t g" style="top:1400px;font-size:36px">Domena w&nbsp;cenie. Gotowa do tygodnia.</p>`],
  ['st-tel', '2026-12-20', '10:13', 'l', `<p class="k">Jedna rzecz na dziś</p><h1>Numer telefonu na stronie musi dać się kliknąć.</h1>
   <div class="btn" style="top:930px;background:#FFFFFF;color:#111213;box-shadow:0 20px 50px rgba(17,18,19,.1);font-weight:500">+48 600 000 000</div>
   <div class="btn" style="top:1120px;background:#111213;color:#F7F7F5">Zadzwoń</div><p class="t g" style="top:1320px;font-size:38px">Numer w&nbsp;obrazku albo zwykłym tekście? Klient musi go przepisać. Większość nie przepisze.</p>`],
  ['st-domena', '2026-12-20', '15:13', 'd', `<p class="k">Co to jest?</p><h1>Domena to adres Twojej firmy w&nbsp;internecie.</h1>
   <div class="big" style="top:860px;font-size:120px">twojafirma<span class="r">.pl</span></div>
   <p class="t" style="top:1110px">Jak numer domu, tylko w&nbsp;sieci. U&nbsp;nas rejestracja domeny jest <span class="r">w&nbsp;cenie</span> każdej strony.</p>`],
  ['st-google', '2026-12-21', '10:13', 'l', `<p class="k">Test na dziś</p><h1>Wpisz w&nbsp;Google nazwę swojej firmy i&nbsp;miasto.</h1>
   <p class="t" style="top:900px">Co klient widzi jako pierwsze? Twoją stronę, wizytówkę z&nbsp;opiniami czy konkurencję?</p>
   <p class="t g" style="top:1250px">Jeśli konkurencję, to tam trafia też jego telefon.</p>`],
  ['st-ssl', '2026-12-21', '15:13', 'd', `<p class="k">Co to jest?</p><h1>Kłódka przy adresie strony.</h1>
   <div class="big" style="top:860px;font-size:120px"><span class="r">https</span>://</div>
   <p class="t" style="top:1110px">Oznacza szyfrowane połączenie. Bez niej przeglądarka pokazuje klientowi „Niezabezpieczona”. W&nbsp;Szkico certyfikat jest <span class="r">w&nbsp;cenie</span>.</p>`],
  ['st-kulisy2', '2026-12-22', '10:13', 'd', `<p class="k">Kulisy</p><h1>Każdą stronę sprawdzamy na 5 szerokościach telefonu.</h1>
   <div class="big" style="top:900px;font-size:84px">320 · 360 · 375<br>390 · 430</div>
   <p class="t g" style="top:1250px">Od najmniejszego ekranu do największego. Nic nie może wyjść poza krawędź.</p>`],
  ['st-zespol', '2026-12-22', '15:13', 'l', `<p class="k">Jedna rzecz na dziś</p><h1>Pokaż na stronie prawdziwe zdjęcie siebie albo zespołu.</h1>
   <p class="t" style="top:950px">Klient chętniej dzwoni do człowieka, którego widział, niż do anonimowej firmy.</p>
   <p class="t g" style="top:1250px">Zdjęcie z&nbsp;telefonu wystarczy. Resztę zrobimy&nbsp;my.</p>`],
  ['st-podstrony', '2026-12-23', '10:13', 'd', `<p class="k">Mit</p><h1>„Strona firmy musi mieć dużo podstron.”</h1>
   <p class="t" style="top:900px"><b>Prawda:</b> fryzjerowi czy mechanikowi często wystarczy jedna dobrze ułożona strona: oferta, ceny, zdjęcia, kontakt.</p>
   <p class="t g" style="top:1330px">Podstrony dokładamy wtedy, kiedy jest co na nich pokazać.</p>`],
  ['st-wizytowka', '2026-12-23', '15:13', 'l', `<p class="k">Test na dziś</p><h1>Wpisz w&nbsp;mapy w&nbsp;telefonie nazwę swojej branży i&nbsp;miasta.</h1>
   <p class="t" style="top:950px">Jesteś na pierwszym ekranie? Masz aktualne godziny i&nbsp;choć jedno zdjęcie?</p>
   <p class="t g" style="top:1250px">Jeśli nie, napisz do nas. Profil firmy w&nbsp;Google ustawiamy od 399&nbsp;zł.</p>`],
  ['st-swieta', '2026-12-25', '10:13', 'rd', `<h1 style="font-size:150px;top:300px">Wesołych Świąt.</h1>
   <div style="position:absolute;left:340px;top:880px;width:400px;height:700px;border-radius:64px;background:#17181A;transform:rotate(-14deg);box-shadow:0 50px 90px rgba(60,8,5,.5),inset 0 0 0 3px #303234">
    <div style="position:absolute;left:36px;top:36px;width:130px;height:210px;border-radius:44px;background:#0D0E0F;box-shadow:inset 0 0 0 2px #2A2C2E"></div><div style="position:absolute;left:66px;top:62px;width:70px;height:70px;border-radius:50%;background:#26292C;box-shadow:inset 0 0 0 10px #101112"></div><div style="position:absolute;left:66px;top:152px;width:70px;height:70px;border-radius:50%;background:#26292C;box-shadow:inset 0 0 0 10px #101112"></div></div>
   <p class="t" style="top:670px;font-size:50px">Niech dziś telefon poleży ekranem do&nbsp;dołu.</p>`],
  ['st-ciocia', '2026-12-25', '15:13', 'l', `<p class="k">Przy świątecznym stole</p><h1 style="font-size:80px">Każdy, kto prowadzi firmę, zna tę rozmowę.</h1>
   <div style="position:absolute;left:96px;top:760px;max-width:780px;background:#FFF;border-radius:44px 44px 44px 8px;padding:38px 48px;font-size:46px;line-height:1.3;box-shadow:0 20px 50px rgba(17,18,19,.1)"><b style="font-size:32px;color:#56585B">Ciocia</b><br>A&nbsp;Ty to dalej w&nbsp;tym internecie?</div>
   <div style="position:absolute;right:96px;top:1010px;background:#111213;color:#F7F7F5;border-radius:44px 44px 8px 44px;padding:38px 48px;font-size:46px">Tak, ciociu.</div>
   <div style="position:absolute;left:96px;top:1180px;max-width:800px;background:#FFF;border-radius:44px 44px 44px 8px;padding:38px 48px;font-size:46px;line-height:1.3;box-shadow:0 20px 50px rgba(17,18,19,.1)"><b style="font-size:32px;color:#56585B">Ciocia</b><br>To napraw mi drukarkę.</div>
   <p class="t g" style="top:1470px;font-size:38px">Odpisz, o&nbsp;co dziś zapytali Ciebie.</p>`],
  ['st-salatka', '2026-12-26', '10:13', 'l', `<p class="k">Drugi dzień świąt</p><h1>Termin przydatności:</h1>
   <div class="row" style="top:720px;height:150px"><span>Sałatka jarzynowa</span><b>3&nbsp;dni</b></div><div class="row" style="top:870px;height:150px"><span>Sernik</span><b>do wieczora</b></div>
   <div class="row" style="top:1020px;height:150px"><span>„Aktualności” na stronie</span><b class="r">marzec 2021</b></div>
   <p class="t g" style="top:1260px">Sałatki szkoda. Stare aktualności po prostu usuń, nikt nie zapyta.</p>`],
  ['st-zdanie', '2026-12-26', '15:13', 'd', `<p class="k">Test na dziś</p><h1>Przeczytaj na głos pierwsze zdanie ze swojej strony.</h1>
   <p class="t" style="top:860px;font-size:50px"><span class="g" style="text-decoration:line-through">„Witamy na naszej stronie internetowej.”</span></p>
   <p class="t" style="top:1040px;font-size:60px;font-weight:700">„Naprawiamy rowery w&nbsp;Śremie. Zwykle na jutro.”</p>
   <p class="t g" style="top:1330px">Obcy człowiek ma po nim wiedzieć, co robisz i&nbsp;gdzie.</p>`],
  ['st-lista', '2026-12-27', '10:13', 'l', `<p class="k">Niedziela po świętach</p><h1>Lista na nowy rok:</h1>
   <div class="row" style="top:640px;height:150px"><span>Schudnąć</span><b>sam</b></div><div class="row" style="top:790px;height:150px"><span>Wcześniej wstawać</span><b>sam</b></div>
   <div class="row" style="top:940px;height:150px"><span>Oddzwonić do teściowej</span><b>sam</b></div><div class="row" style="top:1090px;height:150px"><span>Zrobić stronę firmy</span><b class="r">to nasze</b></div>
   <p class="t g" style="top:1310px">Z siłownią nie pomożemy. Ostatni punkt możesz oddać.</p>`],
  ['st-klik', '2026-12-27', '15:13', 'd', `<p class="k">Test na dziś</p><h1>Ile kliknięć dzieli klienta od rozmowy z Tobą?</h1>
   <p class="t" style="top:830px">Otwórz swoją stronę na telefonie i licz, aż zacznie dzwonić.</p>
   <div class="row" style="top:1040px;height:130px"><span>1 kliknięcie</span><b>świetnie</b></div><div class="row" style="top:1170px;height:130px"><span>2 lub 3</span><b>da się skrócić</b></div><div class="row" style="top:1300px;height:130px"><span>Przepisujesz numer ręcznie</span><b class="r">napisz do nas</b></div>`],
  ['st-przycisk', '2026-12-28', '10:13', 'l', `<p class="k">Zgadnij</p><h1>Pod formularzem są dwa przyciski. Który wybierasz?</h1>
   <div style="position:absolute;left:96px;right:96px;top:800px;height:170px;border-radius:8px;background:#56585B;color:#FFF;font-size:56px;font-weight:600;line-height:170px;text-align:center">Wyślij</div>
   <div style="position:absolute;left:96px;right:96px;top:1010px;height:170px;border-radius:8px;background:#B02E28;color:#FFF;font-size:56px;font-weight:600;line-height:170px;text-align:center">Zapytaj o&nbsp;termin</div>
   <p class="t g" style="top:1270px">Odpisz jednym słowem. Jutro powiemy, który stawiamy i&nbsp;dlaczego.</p>`],
  ['st-favicon', '2026-12-28', '15:13', 'd', `<p class="k">Co to jest?</p><h1>Mały obrazek obok nazwy strony na karcie.</h1>
   <div style="position:absolute;left:96px;right:96px;top:760px;height:118px;border-radius:22px 22px 0 0;background:#2A2D30"></div>
   <div style="position:absolute;left:120px;top:780px;width:390px;height:98px;border-radius:18px 18px 0 0;background:#F4F4F1;color:#111213;font-size:34px;font-weight:600;line-height:98px;padding-left:92px">Moja Firma<i style="position:absolute;left:26px;top:25px;width:48px;height:48px;border-radius:8px;background:#C2362F"></i></div>
   <div style="position:absolute;left:530px;top:780px;width:400px;height:98px;color:#C6C9CC;font-size:34px;line-height:98px;padding-left:84px">Bez nazwy<i style="position:absolute;left:22px;top:27px;width:44px;height:44px;border-radius:50%;box-shadow:inset 0 0 0 4px #8D9094"></i></div>
   <p class="t" style="top:960px"><b>Favicon.</b> Po nim klient znajduje Twoją stronę wśród dziesięciu otwartych kart.</p>
   <p class="t g" style="top:1250px">Szare kółko oznacza, że ktoś o&nbsp;nim zapomniał.</p>`],
  ['st-przycisk-odp', '2026-12-29', '10:13', 'd', `<p class="k">Odpowiedź</p><h1>Stawiamy „Zapytaj o&nbsp;termin”.</h1>
   <div style="position:absolute;left:96px;right:96px;top:680px;height:170px;border-radius:8px;background:#B02E28;color:#FFF;font-size:56px;font-weight:600;line-height:170px;text-align:center">Zapytaj o&nbsp;termin</div>
   <p class="t" style="top:910px">Mówi, co się stanie po kliknięciu. „Wyślij” brzmi jak formularz w&nbsp;urzędzie.</p>
   <p class="t g" style="top:1150px">Sprawdź swój przycisk. Jeśli jest na nim „Wyślij”, podmień na to, po co klient przyszedł.</p>`],
  ['st-zrzut', '2026-12-29', '15:13', 'l', `<p class="k">Jedna rzecz na dziś</p><h1>Zrób zrzut ekranu swojej strony.</h1>
   ${[['grudzień 2026', 96, -3, 1], ['grudzień 2027', 556, 3, 0]].map(([d, l, r, on]) => `<div style="position:absolute;left:${l}px;top:700px;width:420px;height:480px;background:#FFF;box-shadow:0 24px 50px rgba(17,18,19,.22);transform:rotate(${r}deg)">
     <div style="position:absolute;left:24px;right:24px;top:24px;height:350px;background:${on ? '#2A2D30' : '#E6E6E3'}">${on ? '<i style="position:absolute;left:28px;top:180px;width:250px;height:30px;background:#F4F4F1"></i><i style="position:absolute;left:28px;top:224px;width:180px;height:30px;background:#F4F4F1"></i><i style="position:absolute;left:28px;top:284px;width:130px;height:40px;background:#C2362F"></i>' : '<b style="position:absolute;inset:0;text-align:center;font-size:190px;line-height:350px;color:#6A6D70;font-weight:600">?</b>'}</div>
     <b style="position:absolute;left:0;right:0;bottom:26px;text-align:center;font-size:38px;font-weight:600;color:#111213">${d}</b></div>`).join('')}
   <p class="t" style="top:1240px">Za rok zrób drugi i&nbsp;połóż obok. Jeśli niczym się nie różnią, klient też to widzi.</p>`],
];
(async () => {
  const want = process.argv.slice(2), q = JSON.parse(fs.readFileSync(Q, 'utf8')), b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [id, day, hm, cls, html] of S) {
    if (want.length && !want.includes(id)) continue;
    fs.writeFileSync(TMP, `<!doctype html><meta charset="utf-8"><style>${CSS}</style><body class="${cls}">${nb(html)}<img class="lg" src="${cls === 'l' ? logoD : logoL}"></body>`);
    await p.goto(f(TMP)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
    await p.screenshot({ path: M + id + '.jpg', type: 'jpeg', quality: 90 });
    if (!q.items.some(i => i.id === id)) q.items.push({ id, date: day, at: `${day}T${hm}`, type: 'STORY', media: [URL + id + '.jpg'], status: 'READY_TO_PUBLISH' });
    console.log(id);
  }
  await b.close(); fs.writeFileSync(Q, JSON.stringify(q, null, 2) + '\n');
})();
