// Karuzele Szkico w nowym stylu (właściciel 16.12.2026: własna metafora, żywy interfejs, duża typografia, grafit/papier/czerwień).
//   node studio/tools/ig_carousels.js [id…] → sites/media/ig/<data>_car_<id>_NN.jpg (1080×1350) + pozycja CAROUSEL w queue.json
// Tylko Jost, bez emoji, bez wymyślonych statystyk (sekundy w „Gdzie numer?” to scenka, nie badanie).
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
const R = path.resolve(__dirname, '../..'), Q = R + '/studio/publish/queue.json', M = R + '/sites/media/ig/', URL = 'https://hator1-full.github.io/hatori/media/ig/';
const f = p => pathToFileURL(p).href, TMP = require('os').tmpdir() + '/ig_car.html';
const logoL = f(R + '/studio/brand/logo/szkico-lockup-light.svg'), logoD = f(R + '/studio/brand/logo/szkico-lockup-dark.svg');
const nb = s => s.replace(/(^|[\s(„>])([aiouwzAIOUWZ]) /g, '$1$2&nbsp;');
const CSS = `@font-face{font-family:J;src:url(${f(R + '/sites/szkico/fonts/jost-latin-ext-wght-normal.woff2')});font-weight:100 900;unicode-range:U+0100-024F}
@font-face{font-family:J;src:url(${f(R + '/sites/szkico/fonts/jost-latin-wght-normal.woff2')});font-weight:100 900;unicode-range:U+0000-00FF,U+2000-206F}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;font-family:J;position:relative}
.d{background:#111213;color:#F7F7F5}.l{background:#F4F4F1;color:#111213}.rd{background:#C2362F;color:#FFF}
.lg{position:absolute;left:88px;top:80px;height:44px}.pg{position:absolute;right:88px;top:88px;font-size:28px;opacity:.55}
h1{position:absolute;left:88px;right:88px;font-size:84px;line-height:1.04;font-weight:700;letter-spacing:-.03em}
h2{position:absolute;left:88px;right:88px;font-size:64px;line-height:1.06;font-weight:700;letter-spacing:-.025em}
p.t{position:absolute;left:88px;right:88px;font-size:38px;line-height:1.3}
.g{color:#9A9C9F}.l .g{color:#56585B}.r{color:#E8675F}.l .r{color:#B02E28}.rd .g{color:rgba(255,255,255,.78)}
.box{position:absolute;border-radius:4px}
/* pudełko */
.crate{position:absolute;left:250px;width:580px;height:330px;background:#B98F5E;border-radius:4px;box-shadow:0 40px 80px rgba(0,0,0,.45)}
.crate:before{content:'';position:absolute;left:0;right:0;top:0;height:64px;background:#A57C4D}
.crate .tape{position:absolute;left:250px;width:80px;top:0;bottom:0;background:rgba(240,224,190,.55)}
.crate .lab{position:absolute;left:60px;bottom:50px;background:#F7F7F5;color:#111213;font-size:30px;font-weight:600;padding:16px 26px;border-radius:2px;transform:rotate(-3deg)}
.flap{position:absolute;width:300px;height:120px;background:#C99D6A;top:-110px;border-radius:3px}
.item{position:absolute;background:#F7F7F5;color:#111213;border-radius:6px;font-size:30px;font-weight:600;padding:22px 30px;box-shadow:0 18px 40px rgba(0,0,0,.35)}
.item i{font-style:normal;color:#B02E28;margin-right:14px}
/* telefon */
.ph{position:absolute;width:440px;height:880px;border-radius:58px;background:#0B0C0D;padding:14px;box-shadow:0 50px 100px rgba(0,0,0,.5),inset 0 0 0 2px #2A2C2E}
.sc{width:100%;height:100%;border-radius:46px;overflow:hidden;background:#FFF;position:relative}
.sc .in{position:absolute;left:0;right:0;top:0;padding:70px 26px 0}
.bar{height:22px;border-radius:3px;background:#E3E3DF;margin-bottom:16px}.hero{height:300px;border-radius:6px;background:linear-gradient(160deg,#5B6C78,#2B333A);margin-bottom:26px}
.ttl{height:34px;width:70%;background:#2B2D30;border-radius:3px;margin-bottom:18px}.foot{background:#1D1F21;color:#8D9094;padding:30px 26px;font-size:20px;line-height:1.5}
.call{position:absolute;left:22px;right:22px;bottom:30px;height:86px;border-radius:6px;background:#C2362F;color:#FFF;font-size:30px;font-weight:600;line-height:86px;text-align:center;box-shadow:0 12px 30px rgba(194,54,47,.4)}
.timer{position:absolute;font-weight:700;letter-spacing:-.04em;line-height:1;font-variant-numeric:tabular-nums}
.fing{position:absolute;width:64px;height:64px;border-radius:50%;background:rgba(232,103,47,.0);box-shadow:0 0 0 4px #E8675F,0 0 0 18px rgba(232,103,95,.25)}
.row{position:absolute;left:88px;right:88px;height:118px;display:flex;align-items:center;font-size:40px;box-shadow:0 1px 0 rgba(247,247,245,.13)}
.l .row{box-shadow:0 1px 0 rgba(17,18,19,.13)}.row b{margin-left:auto;font-weight:600}
.ck{display:inline-block;width:32px;height:16px;border-left:6px solid #E8675F;border-bottom:6px solid #E8675F;transform:translateY(-8px) rotate(-45deg);margin-right:34px}.l .ck{border-color:#B02E28}
.x{display:inline-block;position:relative;width:30px;height:30px;margin-right:36px}.x:before,.x:after{content:'';position:absolute;left:12px;top:-4px;width:6px;height:38px;background:#9A9C9F;transform:rotate(45deg)}.x:after{transform:rotate(-45deg)}
.photo{position:absolute;border-radius:3px;background:#3A4046;box-shadow:0 14px 30px rgba(0,0,0,.35);border:10px solid #F7F7F5;border-bottom-width:40px}
.note{position:absolute;background:#FBF7E8;color:#3A3A36;font-size:34px;line-height:1.55;padding:40px 46px;box-shadow:0 24px 50px rgba(0,0,0,.4);transform:rotate(-4deg);font-style:italic}
.ui{position:absolute;background:#FFF;color:#111213;border-radius:8px;box-shadow:0 30px 70px rgba(0,0,0,.45);padding:34px 40px;font-size:30px}
.ui .r2{display:flex;justify-content:space-between;padding:16px 0;box-shadow:0 1px 0 rgba(17,18,19,.1)}.ui .r2:last-child{box-shadow:none}
.bub{position:absolute;background:#F7F7F5;color:#111213;font-size:36px;line-height:1.35;padding:30px 38px;border-radius:30px 30px 30px 6px;box-shadow:0 20px 44px rgba(0,0,0,.35)}
.cur{position:absolute;width:0;height:0;border-left:22px solid transparent;border-right:22px solid transparent;border-bottom:52px solid #FFF;transform:rotate(-28deg);filter:drop-shadow(0 6px 10px rgba(0,0,0,.4))}
/* okienka kalendarza */
.win{position:absolute;left:330px;top:460px;width:640px;height:600px;perspective:1500px}
.win .in{position:absolute;inset:0;background:#F7F7F5;color:#111213;border-radius:3px;box-shadow:inset 0 26px 50px rgba(17,18,19,.32),inset 18px 0 40px rgba(17,18,19,.2);overflow:hidden}
.win .dr{position:absolute;inset:0;transform-origin:0 50%;transform:rotateY(-122deg);background:#A32A24;border-radius:3px;box-shadow:0 20px 50px rgba(0,0,0,.35)}
.l .win .in,.rd .win .in{background:#FFF}.rd .win .dr{background:#8E221C}
.day{position:absolute;left:88px;top:180px;font-size:190px;line-height:1;font-weight:700;letter-spacing:-.05em}
.cal{position:absolute;perspective:1600px}.cal .c{position:absolute;inset:0;background:#0A0B0B;border-radius:3px;box-shadow:inset 0 14px 34px rgba(0,0,0,.8)}
.cal .f{position:absolute;inset:0;background:#C2362F;border-radius:3px;color:#FFF;font-weight:700;letter-spacing:-.05em;display:flex;align-items:center;justify-content:center;transform-origin:0 50%;box-shadow:0 14px 30px rgba(0,0,0,.35)}
.old{color:#6B6D70;text-decoration:line-through;text-decoration-thickness:4px}`;

// niszczarka: kartka z frazesem wchodzi od góry, dołem lecą paski
const shred = (txt, k, dy = 50) => `<div style="position:absolute;left:0;top:${dy}px;width:1080px;height:840px">
 <div style="position:absolute;left:190px;top:230px;width:700px;height:330px;background:#FFF;color:#111213;box-shadow:0 24px 60px rgba(0,0,0,.28);transform:rotate(${[-1.5, 1.2, -1.8, 1.6, -1, 1.4][k]}deg);padding:46px 50px;font-size:54px;line-height:1.14;font-weight:600">${txt}</div>
 ${Array.from({ length: 23 }, (_, i) => `<div style="position:absolute;left:${206 + i * 29}px;top:600px;width:20px;height:${110 + (i * 37 + k * 53) % 95}px;background:${(i + k) % 4 ? '#FFF' : '#E3E3DF'};box-shadow:0 8px 14px rgba(0,0,0,.18);transform-origin:50% 0;transform:rotate(${((i * 13 + k * 7) % 9) - 4}deg)"></div>`).join('')}
 <div style="position:absolute;left:130px;top:470px;width:820px;height:160px;border-radius:18px 18px 8px 8px;background:linear-gradient(#4A5054,#24282A);box-shadow:0 30px 60px rgba(0,0,0,.4)"><div style="position:absolute;left:44px;right:44px;top:20px;height:16px;border-radius:8px;background:#0B0C0D"></div><div style="position:absolute;right:48px;top:76px;width:104px;height:44px;border-radius:22px;background:#C2362F"></div><div style="position:absolute;left:48px;top:76px;font-size:32px;color:#C9CED1;font-weight:500">niszczarka</div></div></div>`;
// ekran telefonu „strona bez numeru” przewinięty o y
const site = (y, footHL) => `<div class="sc"><div class="in" style="transform:translateY(${-y}px)">
 <div class="bar" style="width:40%;margin-bottom:34px"></div><div class="hero"></div><div class="ttl"></div>
 ${'<div class="bar"></div>'.repeat(3)}<div class="bar" style="width:60%;margin-bottom:40px"></div>
 <div class="hero" style="height:220px;background:linear-gradient(160deg,#8C8F86,#4C4F48)"></div><div class="ttl" style="width:50%"></div>${'<div class="bar"></div>'.repeat(4)}
 <div class="hero" style="height:220px;background:linear-gradient(160deg,#79858F,#3C444B)"></div>${'<div class="bar"></div>'.repeat(3)}
 <div class="foot" style="margin:30px -26px 0">© Firma 2026<br>ul. Przykładowa 1<br><span style="${footHL ? 'color:#111213;background:#E8675F;padding:2px 6px' : ''}">tel. 600 000 000</span><br>Polityka prywatności</div></div></div>`;

// kalendarz: dzień, tytuł, wnętrze okienka, dopisek
const okno = (day, h, inn, note) => `<div class="day r">${day}</div><h2 style="top:200px;left:350px;font-size:58px">${h}</h2>
 <div class="win"><div class="in">${inn}</div><div class="dr"></div></div><p class="t g" style="top:1200px;font-size:34px">${note}</p>`;
const kal = (l, t, w, h, n, a) => `<div class="cal" style="left:${l}px;top:${t}px;width:${w}px;height:${h}px"><div class="c"${a ? ' style="background:#FBE9C6"' : ''}></div><div class="f" style="font-size:${Math.round(h * .5)}px;transform:rotateY(${-a}deg)">${n}</div></div>`;

const C = {
  okienka: { date: '2026-12-25', at: '2026-12-25T17:13',
    caption: `Kalendarz adwentowy się skończył, ale zostało jeszcze 5 okienek. Na Twojej stronie.

Jedno dziennie, od niedzieli do sylwestra: rok w stopce, godziny na święta i Trzech Króli, ceny na 2027, baner po Black Friday i formularz, do którego warto napisać samemu. Każde zajmuje kilka minut.

Zapisz i otwieraj po jednym. Nie masz jak zmienić tego sam? Napisz nam w wiadomości: OKIENKO.

#stronainternetowa #stronadlafirmy #małafirma #lokalnybiznes #szkico`,
    s: [
      ['d', `<h1 style="top:200px">Zostało 5&nbsp;okienek.<br><span class="r">Na Twojej stronie.</span></h1>
        ${kal(88, 500, 290, 290, 27, 0)}${kal(395, 500, 290, 290, 28, 0)}${kal(702, 500, 290, 290, 29, 0)}${kal(88, 807, 443, 330, 30, 0)}${kal(549, 807, 443, 330, 31, 38)}
        <p class="t g" style="top:1200px;font-size:34px">Jedno dziennie do końca roku. Otwieramy →</p>`],
      ['l', okno(27, 'Rok w&nbsp;stopce', `<div style="position:absolute;left:60px;right:60px;top:80px"><div class="bar"></div><div class="bar"></div><div class="bar" style="width:55%"></div></div>
        <div style="position:absolute;left:0;right:0;bottom:0;height:330px;background:#1D1F21;color:#F7F7F5;padding:56px 60px;font-size:44px;font-weight:600"><span class="old" style="color:#A9AAAC">© 2023</span><br><span style="font-size:110px;line-height:1.15;letter-spacing:-.04em">© 2027</span></div>`, 'Stary rok w&nbsp;stopce wygląda, jakby firmy już nie było. Podmień go pierwszego stycznia albo ustaw, żeby zmieniał się sam.')],
      ['d', okno(28, 'Godziny na&nbsp;święta', `<div style="padding:54px 56px;font-size:38px"><b style="font-size:46px">Kiedy otwarte?</b>
        ${[['31&nbsp;grudnia', 'do 14:00'], ['1&nbsp;stycznia', 'nieczynne'], ['6&nbsp;stycznia', 'nieczynne'], ['7&nbsp;stycznia', '9:00–17:00']].map(r => `<div style="display:flex;justify-content:space-between;padding:26px 0;box-shadow:0 1px 0 rgba(17,18,19,.13)"><span>${r[0]}</span><b style="${r[1] === 'nieczynne' ? 'color:#B02E28' : ''}">${r[1]}</b></div>`).join('')}</div>`, 'Sylwester, Nowy Rok, Trzech Króli. Wpisz je na stronie i&nbsp;w&nbsp;profilu Google, zanim ktoś pocałuje klamkę.')],
      ['l', okno(29, 'Ceny na&nbsp;2027', `<div style="padding:54px 56px;font-size:38px"><b style="font-size:46px">Cennik</b>
        ${[['Strzyżenie', '60', '70'], ['Broda', '40', '45'], ['Komplet', '90', '105']].map(r => `<div style="display:flex;align-items:baseline;padding:34px 0;box-shadow:0 1px 0 rgba(17,18,19,.13)"><span>${r[0]}</span><span class="old" style="margin-left:auto;margin-right:30px;font-size:32px">${r[1]}&nbsp;zł</span><b style="font-size:46px">${r[2]}&nbsp;zł</b></div>`).join('')}</div>`, 'Podnosisz ceny od stycznia? Niech klient dowie się ze strony, a&nbsp;nie przy kasie. Ceny na obrazku są przykładowe.')],
      ['d', okno(30, 'Baner, który&nbsp;został', `<div style="position:absolute;left:0;right:0;top:0;height:300px;background:linear-gradient(160deg,#79858F,#4A545C)"></div><div style="position:absolute;left:-40px;top:150px;width:740px;height:170px;background:#C2362F;color:#FFF;font-size:76px;font-weight:700;letter-spacing:-.03em;line-height:170px;text-align:center;transform:rotate(-7deg)">BLACK FRIDAY</div>
        <div style="position:absolute;left:60px;right:60px;top:410px;font-size:40px;line-height:1.3">Promocja do 27&nbsp;listopada.<br><b>Dziś jest 30&nbsp;grudnia.</b></div>`, 'Zdejmij promocje, których już nie ma. Klient poprosi o&nbsp;rabat i&nbsp;będzie miał rację.')],
      ['l', okno(31, 'Napisz do&nbsp;siebie', `<div style="padding:50px 56px;font-size:34px"><b style="font-size:46px">Kontakt</b>
        <div style="margin-top:34px;padding:26px 30px;border-radius:6px;box-shadow:inset 0 0 0 2px rgba(17,18,19,.16)">Ja, z&nbsp;kanapy</div><div style="margin-top:20px;height:150px;padding:26px 30px;border-radius:6px;box-shadow:inset 0 0 0 2px rgba(17,18,19,.16)">Halo, czy ktoś to w&nbsp;ogóle czyta?</div>
        <div style="margin-top:20px;background:#111213;color:#FFF;font-size:36px;font-weight:600;text-align:center;padding:26px;border-radius:4px">Wyślij</div></div>`, 'Wyślij formularz ze swojej strony i&nbsp;sprawdź skrzynkę, spam też. Lepiej, żebyś to Ty odkrył ciszę, a&nbsp;nie klient.')],
      ['rd', `<h1 style="top:220px">Zapisz i&nbsp;otwieraj<br>od niedzieli.</h1>
        ${[27, 28, 29, 30, 31].map((n, i) => `<div style="position:absolute;left:${88 + i * 184}px;top:540px;width:168px;height:200px;background:#FFF;color:#B02E28;border-radius:3px;font-size:92px;font-weight:700;letter-spacing:-.05em;line-height:200px;text-align:center">${n}</div>`).join('')}
        <p class="t" style="top:840px;font-size:44px">Nie masz jak zmienić tego sam?</p>
        <div class="bub" style="right:88px;top:940px;font-size:56px;font-weight:700;border-radius:44px 44px 6px 44px;padding:34px 54px">OKIENKO</div>
        <p class="t" style="top:1150px;font-size:36px">Napisz to słowo w&nbsp;wiadomości. Powiemy, co da się poprawić od ręki.</p>`],
    ] },
  przygotuj: { date: '2026-12-21', at: '2026-12-21T17:13',
    caption: `Strona w tydzień? Da się, jeśli masz pod ręką te 5 rzeczy.

Logo (wystarczy zdjęcie szyldu), kilkanaście prawdziwych zdjęć, cennik (nawet ze zdjęcia kartki), dane kontaktowe z godzinami i jedno zdanie o tym, kto do Ciebie przychodzi. Resztę ułożymy razem.

Zapisz na później, przyda się przed rozmową o stronie. Bezpłatna konsultacja, link w bio.

#stronainternetowa #stronadlafirmy #małafirma #lokalnybiznes #szkico`,
    s: [
      ['d', `<h1 style="top:210px">Strona w&nbsp;tydzień?<br><span class="r">Spakuj 5&nbsp;rzeczy.</span></h1>
        <div class="item" style="left:170px;top:560px;transform:rotate(-8deg)"><i>1</i>Logo</div><div class="item" style="left:410px;top:520px;transform:rotate(4deg)"><i>2</i>Zdjęcia</div>
        <div class="item" style="left:660px;top:575px;transform:rotate(-3deg)"><i>3</i>Cennik</div>
        <div class="crate" style="top:820px"><div class="flap" style="left:-40px;transform:rotate(-18deg)"></div><div class="flap" style="right:-40px;transform:rotate(16deg)"></div><div class="tape"></div><div class="lab">na stronę</div></div>
        <p class="t g" style="top:1220px;font-size:32px">Przesuń i&nbsp;sprawdź, czy masz wszystko →</p>`],
      ['l', `<p class="t r" style="top:200px;font-size:34px;font-weight:600">Logo</p><h2 style="top:260px">Nie masz pliku? Zdjęcie szyldu też wystarczy.</h2>
        <div class="photo" style="left:300px;top:640px;width:480px;height:420px;transform:rotate(-4deg);background:linear-gradient(170deg,#4A5560,#22282D)"><div style="position:absolute;left:60px;right:60px;top:130px;height:120px;background:#E9E3D2;border-radius:3px;display:flex;align-items:center;justify-content:center;font-size:52px;font-weight:700;color:#2B2D30;letter-spacing:.04em">TWOJA FIRMA</div></div>
        <p class="t g" style="top:1150px;font-size:34px">Przerysujemy je czysto, żeby było ostre na telefonie.</p>`],
      ['d', `<p class="t r" style="top:200px;font-size:34px;font-weight:600">Zdjęcia</p><h2 style="top:260px">Kilkanaście prawdziwych zdjęć z&nbsp;telefonu.</h2>
        <div class="photo" style="left:120px;top:640px;width:300px;height:340px;transform:rotate(-7deg);background:linear-gradient(160deg,#6E7A6A,#2F362E)"></div>
        <div class="photo" style="left:390px;top:600px;width:300px;height:340px;transform:rotate(3deg);background:linear-gradient(160deg,#8A7A66,#3D342A)"></div>
        <div class="photo" style="left:660px;top:650px;width:300px;height:340px;transform:rotate(-2deg);background:linear-gradient(160deg,#5E6E7E,#283039)"></div>
        <p class="t g" style="top:1110px;font-size:34px">Lokal, ekipa, gotowe prace. Prawdziwe zdjęcia budzą więcej zaufania niż stockowe.</p>`],
      ['l', `<p class="t r" style="top:200px;font-size:34px;font-weight:600">Cennik</p><h2 style="top:260px">Nawet zdjęcie kartki z&nbsp;cenami.</h2>
        <div class="note" style="left:110px;top:600px;width:420px">strzyżenie — 60<br>broda — 40<br>pakiet — 90 ?<br><span style="text-decoration:line-through">dzieci 30</span> 35</div>
        <div class="cur" style="left:520px;top:760px;transform:rotate(-90deg);border-bottom-color:#C2362F"></div>
        <div class="ui" style="left:580px;top:600px;width:400px"><div class="r2"><span>Strzyżenie</span><b>60 zł</b></div><div class="r2"><span>Broda</span><b>40 zł</b></div><div class="r2"><span>Pakiet</span><b>90 zł</b></div><div class="r2"><span>Dzieci</span><b>35 zł</b></div></div>
        <p class="t g" style="top:1120px;font-size:34px">Przepiszemy i&nbsp;ułożymy tak, żeby klient znalazł cenę bez pytania „na priv”.</p>`],
      ['d', `<p class="t r" style="top:200px;font-size:34px;font-weight:600">Kontakt</p><h2 style="top:260px">Telefon, adres, godziny. Takie same jak w&nbsp;Google.</h2>
        <div class="ui" style="left:200px;top:640px;width:680px"><div class="r2"><span>Telefon</span><b>600 000 000</b></div><div class="r2"><span>Adres</span><b>ul. Przykładowa 1</b></div><div class="r2"><span>Pon–pt</span><b>9:00–18:00</b></div><div class="r2"><span>Sobota</span><b>9:00–14:00</b></div></div>
        <p class="t g" style="top:1130px;font-size:34px">Inne godziny na stronie i&nbsp;w&nbsp;mapach = klient pod zamkniętymi drzwiami.</p>`],
      ['l', `<p class="t r" style="top:200px;font-size:34px;font-weight:600">Twój klient</p><h2 style="top:260px">Jedno zdanie: kto do Ciebie przychodzi i&nbsp;po co.</h2>
        <div class="bub" style="left:130px;top:660px;width:780px">„Głównie mamy z&nbsp;dziećmi z&nbsp;okolicy, przed szkołą i&nbsp;w&nbsp;soboty.”</div>
        <p class="t g" style="top:1000px;font-size:34px">Z&nbsp;tego zdania wynika układ strony, kolejność i&nbsp;teksty. Resztę dopytamy w&nbsp;rozmowie.</p>`],
      ['rd', `<h1 style="top:220px">Nie masz wszystkiego? To nic.</h1>
        <div class="crate" style="top:560px;background:#F7F7F5"><div style="position:absolute;left:0;right:0;top:0;height:64px;background:#E4E1DA"></div><div class="tape" style="background:rgba(194,54,47,.25)"></div><div class="lab" style="background:#111213;color:#F7F7F5">gotowe</div></div>
        <p class="t" style="top:980px;font-size:40px">Na bezpłatnej konsultacji (20&nbsp;minut) sprawdzimy, czego brakuje i&nbsp;skąd to wziąć.</p>
        <p class="t g" style="top:1170px;font-size:32px">Link w&nbsp;bio · szkico.pl</p>`],
    ] },
  numer: { date: '2026-12-23', at: '2026-12-23T17:13',
    caption: `Klient chce zadzwonić. Ile sekund szuka Twojego numeru?

Baner, slider, „O nas”, a numer dopiero w stopce, często jako obrazek, którego nie da się kliknąć. Wystarczy przycisk „Zadzwoń” stale na dole ekranu i numer zapisany tekstem.

Sprawdź swoją stronę na telefonie. Wyślij komuś, kto chowa numer w stopce.

#stronainternetowa #stronadlafirmy #małafirma #ux #szkico`,
    s: [
      ['d', `<h1 style="top:200px">Klient chce zadzwonić.<br><span class="g">Ile sekund szuka numeru?</span></h1>
        <div class="timer r" style="left:88px;top:700px;font-size:230px">0:00</div>
        <div class="ph" style="left:640px;top:560px;transform:rotate(6deg)">${site(0)}</div>`],
      ['d', `<div class="timer r" style="left:88px;top:180px;font-size:150px">0:04</div><h2 style="top:380px;right:560px;font-size:56px">Baner, slider, „O&nbsp;nas”…</h2>
        <p class="t g" style="top:640px;right:560px;font-size:34px">Kciuk przewija. Numeru nie ma.</p>
        <div class="ph" style="left:560px;top:250px">${site(520)}</div><div class="fing" style="left:760px;top:900px"></div>`],
      ['d', `<div class="timer r" style="left:88px;top:180px;font-size:150px">0:09</div><h2 style="top:380px;right:560px;font-size:56px">Jest. W&nbsp;stopce. Jako obrazek.</h2>
        <p class="t g" style="top:700px;right:560px;font-size:34px">Kliknięcie nic nie robi. Trzeba przepisać cyfry.</p>
        <div class="ph" style="left:560px;top:250px">${site(1010, 1)}</div><div class="fing" style="left:668px;top:830px"></div>`],
      ['rd', `<div class="timer" style="left:88px;top:180px;font-size:150px">0:12</div><h2 style="top:380px">Albo zamyka stronę i&nbsp;dzwoni do kogoś, kto miał numer pod ręką.</h2>
        <p class="t g" style="top:640px;font-size:36px">Nie dlatego, że jesteś gorszy. Dlatego, że był szybszy.</p>
        <div class="ui" style="left:88px;right:88px;top:860px;display:flex;align-items:center;gap:34px;font-size:36px"><div style="width:96px;height:96px;border-radius:50%;background:#2F9E5B"></div><div><b>Konkurencja</b><br><span style="color:#56585B">Połączenie wychodzące… 0:12</span></div></div>`],
      ['l', `<div class="timer" style="left:88px;top:180px;font-size:150px;color:#B02E28">0:01</div><h2 style="top:380px;right:560px;font-size:56px">Przycisk „Zadzwoń” zawsze na dole ekranu.</h2>
        <p class="t g" style="top:700px;right:560px;font-size:34px">Jeden kciuk, jedno dotknięcie.</p>
        <div class="ph" style="left:560px;top:250px">${site(300)}<div class="call" style="left:36px;right:36px;bottom:44px">Zadzwoń</div></div><div class="fing" style="left:748px;top:1020px"></div>`],
      ['d', `<h2 style="top:220px">Sprawdź swoją stronę na telefonie:</h2>
        <div class="row" style="top:540px"><i class="ck"></i>Numer widać na pierwszym ekranie</div>
        <div class="row" style="top:660px"><i class="ck"></i>Zapisany tekstem, nie obrazkiem</div>
        <div class="row" style="top:780px"><i class="ck"></i>Kliknięcie od razu dzwoni</div>
        <div class="row" style="top:900px"><i class="ck"></i>Ten sam numer co w&nbsp;Google</div>
        <p class="t g" style="top:1110px;font-size:34px">Jeśli coś się nie zgadza, to poprawka na kilka minut.</p>`],
      ['rd', `<h1 style="top:220px">Zmierz to teraz na swoim telefonie.</h1>
        <div class="timer" style="left:88px;top:560px;font-size:260px">0:0?</div>
        <p class="t" style="top:900px;font-size:40px">Wyślij komuś, kto chowa numer w&nbsp;stopce.</p>
        <p class="t g" style="top:1170px;font-size:32px">Bezpłatna konsultacja · link w&nbsp;bio</p>`],
    ] },
  niszczarka: { date: '2026-12-28', at: '2026-12-28T17:13',
    caption: `Te pięć zdań stoi na tysiącach stron i żadne nic nie mówi. Przed nowym rokiem można je spokojnie wrzucić do niszczarki.

Prosty sprawdzian: jeśli to samo zdanie pasuje do dentysty, tartaku i szkoły tańca, klient go nie zapamięta. Zamiast niego wpisz konkret: miejsce, cenę, termin albo gwarancję.

Zapisz i przejrzyj swoją stronę w wolnej chwili. Które z tych zdań masz u siebie?

Firma dekarska w przykładach jest wymyślona.

#stronainternetowa #copywriting #małafirma #tekstynastrone #szkico`,
    s: [
      ['rd', `<h1 style="top:190px">5&nbsp;zdań ze strony<br>do niszczarki.</h1><p class="t" style="top:400px;font-size:38px">Zrób porządek przed Nowym Rokiem.</p>` + shred('„Jesteśmy liderem na&nbsp;rynku.”', 0, 330)],
      ['l', shred(`„Jesteśmy liderem na&nbsp;rynku.”`, 1) + `<p class="t g" style="top:920px;font-size:36px">Zamiast tego:</p><h2 style="top:980px;font-size:66px;line-height:1.14">„Kryjemy dachy w&nbsp;Śremie i&nbsp;okolicy od 2011&nbsp;roku.”</h2>`],
      ['d', shred(`„Indywidualne podejście do klienta.”`, 2) + `<p class="t g" style="top:920px;font-size:36px">Zamiast tego:</p><h2 style="top:980px;font-size:66px;line-height:1.14">„Najpierw przyjeżdżamy zmierzyć. Pomiar nic nie kosztuje.”</h2>`],
      ['l', shred(`„Najwyższa jakość usług.”`, 3) + `<p class="t g" style="top:920px;font-size:36px">Zamiast tego:</p><h2 style="top:980px;font-size:66px;line-height:1.14">„Na każdy dach dajemy 5&nbsp;lat gwarancji na piśmie.”</h2>`],
      ['d', shred(`„Konkurencyjne ceny.”`, 4) + `<p class="t g" style="top:920px;font-size:36px">Zamiast tego:</p><h2 style="top:980px;font-size:66px;line-height:1.14">„Czyszczenie rynien od 300&nbsp;zł. Cały cennik niżej.”</h2>`],
      ['l', shred(`„Zapraszamy do współpracy.”`, 5) + `<p class="t g" style="top:920px;font-size:36px">Zamiast tego:</p><h2 style="top:980px;font-size:66px;line-height:1.14">„Zadzwoń do 17:00, termin podamy od razu.”</h2>`],
      ['rd', `<h1 style="top:220px">Które z&nbsp;nich masz u&nbsp;siebie?</h1><p class="t" style="top:470px;font-size:42px">Napisz w&nbsp;komentarzu. Podpowiemy, co wpisać zamiast.</p>
        <div class="ui" style="left:88px;right:88px;top:700px;font-size:38px;line-height:1.4"><b>Szybki test</b><br>Podmień nazwę firmy na nazwę konkurencji. Zdanie dalej pasuje? Do niszczarki.</div>
        <p class="t g" style="top:1180px;font-size:32px">Firma dekarska w&nbsp;przykładach jest wymyślona.</p>`],
    ] },
};

(async () => {
  const ids = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(C);
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  const q = JSON.parse(fs.readFileSync(Q, 'utf8')), items = Array.isArray(q) ? q : q.items;
  for (const id of ids) {
    const c = C[id], media = [];
    for (const [i, [cls, html]] of c.s.entries()) {
      const n = String(i + 1).padStart(2, '0'), file = `${c.date}_car_${id}_${n}.jpg`;
      fs.writeFileSync(TMP, `<!doctype html><meta charset=utf-8><style>${CSS}</style><body class="${cls}"><img class="lg" src="${cls === 'l' ? logoD : logoL}"><span class="pg">${i + 1}/${c.s.length}</span>${nb(html)}</body>`);
      await p.goto(f(TMP)); await p.evaluate(() => document.fonts.ready);
      await p.screenshot({ path: M + file, type: 'jpeg', quality: 92 }); media.push(URL + file);
    }
    const qid = 'n2-car-' + id, it = { id: qid, date: c.date, at: c.at, caption: c.caption, type: 'CAROUSEL', media, status: 'READY_TO_PUBLISH' };
    const k = items.findIndex(x => x.id === qid); k < 0 ? items.push(it) : (items[k] = { ...items[k], ...it });
    console.log(id, media.length);
  }
  fs.writeFileSync(Q, JSON.stringify(q, null, 2) + '\n'); await b.close();
})();
