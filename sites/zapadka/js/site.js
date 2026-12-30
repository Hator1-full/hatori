const DANE={"u":[{"id":"hamulce-sprawdzenie","gr":"hamulce","n":"Kontrola hamulców","opis":"Gdy hamulce piszczą, stukają albo kierownica drży przy hamowaniu. Cena za kontrolę, naprawę wyceniamy osobno.","min":45,"od":90,"do":130,"bay":[1,2,3],"slowa":"Hamulce","szukaj":"sprawdzenie kontrola"},{"id":"klocki-przod","gr":"hamulce","n":"Wymiana klocków z przodu","opis":"Cena z klockami, czyszczeniem zacisków i jazdą próbną.","min":60,"od":290,"do":480,"bay":[1,2,3],"szukaj":"klocki przednie"},{"id":"klocki-tyl","gr":"hamulce","n":"Wymiana klocków z tyłu","opis":"Cena z klockami. Także przy elektrycznym hamulcu postojowym, z cofnięciem tłoczków przez komputer.","min":75,"od":320,"do":540,"bay":[1,2,3],"szukaj":"klocki tylne"},{"id":"tarcze-klocki","gr":"hamulce","n":"Wymiana tarcz i klocków, jedna oś","opis":"Cena z tarczami, klockami i jazdą próbną.","min":90,"od":650,"do":1200,"bay":[1,2,3],"szukaj":"tarcze tarcza klocki przednie tylne"},{"id":"plyn-hamulcowy","gr":"hamulce","n":"Wymiana płynu hamulcowego","opis":"Zalecana co dwa lata. Cena z płynem i odpowietrzeniem układu.","min":45,"od":120,"do":180,"bay":[1,2,3]},{"id":"hamulec-reczny","gr":"hamulce","n":"Wymiana linki hamulca ręcznego","opis":"Gdy hamulec ręczny nie trzyma na wzniesieniu. Cena z linką i regulacją.","min":90,"od":260,"do":420,"bay":[1,2],"szukaj":"linka hamulec ręczny postojowy"},{"id":"zawieszenie-sprawdzenie","gr":"zawieszenie","n":"Kontrola zawieszenia","opis":"Gdy na nierównościach słychać stuki, skrzypienie albo auto pływa po drodze. Cena za kontrolę, naprawę wyceniamy osobno.","min":45,"od":90,"do":130,"bay":[1,2,3],"szukaj":"sprawdzenie zawieszenie stuki"},{"id":"geometria","gr":"zawieszenie","n":"Geometria kół","opis":"Gdy auto ściąga na bok, a opony zużywają się nierówno. Cena za pomiar i ustawienie.","min":60,"od":180,"do":260,"bay":[3],"slowa":"Geometria kół","szukaj":"zbieżność ustawienie kół"},{"id":"lacznik","gr":"zawieszenie","n":"Wymiana łączników stabilizatora, para","opis":"Gdy przy wolnej jeździe po kostce słychać stuki. Cena z częściami.","min":60,"od":190,"do":320,"bay":[1,2,3],"szukaj":"łącznik łączniki stabilizator"},{"id":"wahacz","gr":"zawieszenie","n":"Wymiana wahacza, jedna strona","opis":"Cena z częścią. Po wymianie zalecamy geometrię kół.","min":90,"od":320,"do":650,"bay":[1,2,3],"szukaj":"wahacze sworzeń tuleja"},{"id":"lozysko","gr":"zawieszenie","n":"Wymiana łożyska koła","opis":"Gdy podczas jazdy słychać buczenie, które rośnie z prędkością. Cena z łożyskiem.","min":120,"od":380,"do":720,"bay":[1,2,3],"szukaj":"łożysko łożyska piasta"},{"id":"amortyzatory","gr":"zawieszenie","n":"Wymiana amortyzatorów z przodu, para","opis":"Gdy auto kołysze się po przejechaniu progu i nurkuje przy hamowaniu. Cena z częściami.","min":180,"od":850,"do":1600,"bay":[1,2],"szukaj":"amortyzator zawieszenie"},{"id":"olej-filtry","gr":"silnik","n":"Wymiana oleju i filtrów","opis":"Cena z olejem, filtrem oleju, powietrza i kabinowym oraz kasowaniem inspekcji.","min":60,"od":380,"do":640,"bay":[1,2],"slowa":"Olej i filtry","szukaj":"olej filtr filtry silnikowy inspekcja serwis olejowy"},{"id":"wyciek","gr":"silnik","n":"Lokalizacja wycieku","opis":"Gdy pod autem pojawiają się plamy albo ubywa płynu. Cena za kontrolę, naprawę wyceniamy osobno.","min":60,"od":140,"do":200,"bay":[1,2],"szukaj":"wyciek wycieki cieknie olej płyn"},{"id":"swiece","gr":"silnik","n":"Wymiana świec zapłonowych, komplet","opis":"Gdy silnik szarpie albo nierówno pracuje na biegu jałowym. Cena ze świecami.","min":60,"od":180,"do":460,"bay":[1,2],"szukaj":"świeca świece zapłonowe"},{"id":"pasek","gr":"silnik","n":"Wymiana paska osprzętu z napinaczem","opis":"Gdy po uruchomieniu silnika słychać pisk. Cena z paskiem i napinaczem.","min":90,"od":260,"do":560,"bay":[1,2],"szukaj":"pasek paski klinowy wielorowkowy osprzęt napinacz"},{"id":"rozrzad","gr":"silnik","n":"Wymiana rozrządu z pompą wody","opis":"Cena z częściami. Auto zostaje w warsztacie na jeden dzień.","min":300,"od":1400,"do":2900,"bay":[1,2],"szukaj":"rozrząd pasek łańcuch pompa wody"},{"id":"sprzeglo","gr":"silnik","n":"Wymiana sprzęgła, komplet","opis":"Gdy sprzęgło się ślizga albo biegi wchodzą z oporem. Cena z częściami.","min":420,"od":1600,"do":3200,"bay":[1,2],"szukaj":"sprzęgło"},{"id":"diagnostyka","gr":"elektryka","n":"Diagnostyka komputerowa","opis":"Gdy świeci się kontrolka. Cena za odczyt błędów z wyjaśnieniem, naprawę wyceniamy osobno.","min":60,"od":140,"do":200,"bay":[1,2],"slowa":"Diagnostyka komputerowa","szukaj":"kontrolka błędy komputer check engine"},{"id":"rozruch","gr":"elektryka","n":"Kontrola akumulatora i ładowania","opis":"Gdy auto słabo odpala. Cena za kontrolę akumulatora, alternatora i rozrusznika.","min":45,"od":100,"do":160,"bay":[1,2],"slowa":"Akumulator i rozruch","szukaj":"akumulator ładowanie rozrusznik alternator nie odpala"},{"id":"akumulator","gr":"elektryka","n":"Wymiana akumulatora","opis":"Cena z nowym akumulatorem, montażem i odbiorem starego.","min":45,"od":390,"do":780,"bay":[1,2],"szukaj":"bateria"},{"id":"alternator","gr":"elektryka","n":"Wymiana alternatora","opis":"Gdy świeci się kontrolka ładowania albo przygasają światła. Cena z częścią.","min":150,"od":650,"do":1300,"bay":[1,2],"szukaj":"ładowanie"},{"id":"klima-serwis","gr":"klima","n":"Serwis klimatyzacji, auto do 2016 roku","opis":"Czynnik R134a. Cena z czynnikiem, olejem i kontrolą szczelności.","min":75,"od":220,"do":380,"bay":[1,2,3],"szukaj":"nabicie napełnienie sprawdzenie gaz","rocznik":"Auto do 2016 roku"},{"id":"klima-yf","gr":"klima","n":"Serwis klimatyzacji, auto od 2017 roku","opis":"Czynnik R1234yf. Cena z czynnikiem, olejem i kontrolą szczelności.","min":75,"od":480,"do":720,"bay":[1,2,3],"szukaj":"nabicie napełnienie sprawdzenie gaz","rocznik":"Auto od 2017 roku"},{"id":"klima","gr":"klima","n":"Serwis klimatyzacji","opis":"","min":75,"od":220,"do":720,"bay":[1,2,3],"slowa":"Klimatyzacja","rocznik":"Nie wiem","lista":false},{"id":"klima-odgrzybianie","gr":"klima","n":"Odgrzybianie klimatyzacji","opis":"Gdy z nawiewów czuć nieprzyjemny zapach. Cena bez filtra kabinowego.","min":45,"od":110,"do":160,"bay":[1,2,3],"szukaj":"ozonowanie zapach"},{"id":"przeglad-trasa","gr":"przeglady","n":"Przegląd przed trasą","opis":"Cena za kontrolę hamulców, opon, płynów, świateł i zawieszenia. Po przeglądzie wysyłamy listę ze zdjęciami.","min":60,"od":150,"do":200,"bay":[1,2,3],"slowa":"Przegląd przed trasą","szukaj":"sprawdzenie kontrola wakacje urlop"},{"id":"przed-badaniem","gr":"przeglady","n":"Przegląd przed badaniem technicznym","opis":"Sprawdzamy wszystko, co kontroluje diagnosta. Cena bez badania na stacji.","min":60,"od":150,"do":220,"bay":[1,2,3],"szukaj":"badanie techniczne diagnosta"},{"id":"przed-kupnem","gr":"przeglady","n":"Kontrola auta przed zakupem","opis":"Cena za pomiar lakieru, diagnostykę komputerową i kontrolę podwozia.","min":90,"od":260,"do":360,"bay":[1,2,3],"szukaj":"sprawdzenie kontrola kupno"},{"id":"opony","gr":"opony","n":"Wymiana opon z wyważeniem","opis":"Demontaż starych opon, montaż nowych i wyważenie. Cena za wymianę kompletu, bez kosztu opon.","min":60,"od":160,"do":280,"bay":[4],"slowa":"Wymiana opon","szukaj":"zmiana opony zimowe letnie sezonowa"},{"id":"kola","gr":"opony","n":"Wymiana kompletnych kół","opis":"Gdy drugi komplet opon jest już na felgach. Cena za cztery koła.","min":45,"od":100,"do":160,"bay":[4],"szukaj":"zmiana koła felgi"},{"id":"przebita","gr":"opony","n":"Naprawa przebitej opony","opis":"Gdy z opony schodzi powietrze albo w bieżniku jest wkręt. Cena za jedną oponę.","min":45,"od":50,"do":90,"bay":[4],"szukaj":"łatanie przebicie guma"},{"id":"wywazenie","gr":"opony","n":"Wyważenie czterech kół","opis":"Gdy kierownica drży przy wyższej prędkości. Cena za cztery koła.","min":45,"od":80,"do":140,"bay":[4]},{"id":"przechowanie","gr":"opony","n":"Przechowanie opon na sezon","opis":"Cena za mycie, oznaczenie i przechowanie kompletu do następnej wymiany.","min":0,"od":120,"do":180,"bay":[],"szukaj":"przechowalnia hotel magazyn"}],"felgi":{"opony":{"15":160,"16":180,"17":210,"18":240,"19":260},"kola":{"15":100,"16":110,"17":120,"18":130,"19":140}},"suv":20,"karta":{"przeglad":170,"poz":[{"n":"Wymiana tarcz i klocków z przodu","kwota":780,"min":90,"cz":"z częściami"},{"n":"Wymiana dwóch opon z tyłu","kwota":640,"min":45,"cz":"z nowymi oponami"}]}};
// Grafik warsztatu: czysta logika bez DOM. Ten sam dzień daje zawsze ten sam grafik, a im bliżej terminu, tym więcej zajętych miejsc.
const Plan = (() => {
  const utc = s => new Date(s + 'T00:00:00Z'), key = d => d.toISOString().slice(0, 10);
  const add = (s, n) => key(new Date(+utc(s) + n * 864e5));
  const diff = (a, b) => Math.round((utc(b) - utc(a)) / 864e5);
  const jest = s => /^\d{4}-\d\d-\d\d$/.test(s || '') && !isNaN(utc(s)) && key(utc(s)) === s; // 30 lutego odpada
  const hm = m => Math.floor(m / 60) + ':' + String(m % 60).padStart(2, '0');

  // Zawsze czas w Polsce, niezależnie od zegara odwiedzającego. ?teraz=2026-12-30T10:20 ustawia chwilę do podglądu.
  function now(test) {
    if (/^.{10}T([01]\d|2[0-3]):[0-5]\d$/.test(test || '') && jest(test.slice(0, 10))) return { d: test.slice(0, 10), m: +test.slice(11, 13) * 60 + +test.slice(14) };
    const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Warsaw', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date()).map(x => [x.type, x.value]));
    return { d: `${p.year}-${p.month}-${p.day}`, m: +p.hour * 60 + +p.minute };
  }

  const FIXED = { '01-01': 'Nowy Rok', '01-06': 'Trzech Króli', '05-01': 'Święto Pracy', '05-03': 'Święto Konstytucji', '08-15': 'Wniebowzięcie', '11-01': 'Wszystkich Świętych', '11-11': 'Święto Niepodległości', '12-24': 'Wigilia', '12-25': 'Boże Narodzenie', '12-26': 'Boże Narodzenie' };
  function easter(y) {
    const a = y % 19, b = Math.floor(y / 100), c = y % 100, d = Math.floor(b / 4), e = b % 4, g = Math.floor((8 * b + 13) / 25), h = (19 * a + b - d - g + 15) % 30, i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 19 * l) / 433), n = Math.floor((h + l - 7 * m + 90) / 25);
    return `${y}-${String(n).padStart(2, '0')}-${String((h + l - 7 * m + 33 * n + 19) % 32).padStart(2, '0')}`;
  }
  const holiday = s => FIXED[s.slice(5)] || { 0: 'Wielkanoc', 1: 'Poniedziałek Wielkanocny', 49: 'Zielone Świątki', 60: 'Boże Ciało' }[diff(easter(+s.slice(0, 4)), s)] || '';
  const dow = s => utc(s).getUTCDay();
  const hours = s => holiday(s) || dow(s) === 0 ? null : dow(s) === 6 ? [480, 780] : [420, 1020];

  function rng(str) {
    let h = 1779033703 ^ str.length;
    for (let i = 0; i < str.length; i++) { h = Math.imul(h ^ str.charCodeAt(i), 3432918353); h = h << 13 | h >>> 19; }
    return () => { h |= 0; h = h + 0x6D2B79F5 | 0; let t = Math.imul(h ^ h >>> 15, 1 | h); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  }
  // Długości prac w minutach: stanowiska 1 i 2 mechanika, 3 geometria, 4 opony.
  const MECH = [90, 90, 90, 120, 120, 120, 120, 180, 300, 360], GEO = [90, 90, 120, 120, 180], TYRE = [60, 60, 45, 45, 45];
  const LOAD = [.8, .7, .62, .54, .48, .42, .36];

  // Pełny dzień: kolejne prace na czterech stanowiskach, każda ma próg p, od którego obłożenia jest już zapisana.
  const cache = {};
  function full(s, bay) {
    const h = hours(s); if (!h) return [];
    if (cache[s]) return cache[s][bay];
    const r = rng(s), day = cache[s] = {};
    for (const n of [1, 2, 3, 4]) {
      const pool = n === 4 ? TYRE : n === 3 ? GEO : MECH, out = day[n] = []; let t = h[0];
      while (t < h[1]) {
        const fit = pool.filter(j => t + j <= h[1]); if (!fit.length) break;
        const len = fit[Math.floor(r() * fit.length)]; out.push({ s: t, e: t + len, p: r() }); t += len;
      }
    }
    return day[bay];
  }
  const load = n => LOAD[Math.min(n, 6)] ?? 0;
  // mine: lista umówionych wizyt tego klienta. Na swoim stanowisku wypierają przypadkowe prace.
  const swoje = (mine, s) => (mine || []).filter(x => x.d === s);
  function busy(s, bay, now, mine) {
    const w = swoje(mine, s).filter(x => x.bay === bay);
    return [...full(s, bay).filter(b => b.p < load(Math.max(0, diff(now.d, s))) && !w.some(x => b.s < x.e && b.e > x.s)), ...w].sort((a, b) => a.s - b.s);
  }

  // Wolne okna: nic w przeszłości, na dziś pół godziny zapasu na dojazd, nic krótszego niż 45 minut. Umówione wizyty zajmują klienta na każdym stanowisku.
  function free(s, bay, now, mine) {
    const h = hours(s); if (!h || s < now.d) return [];
    let t = s === now.d ? Math.max(h[0], Math.ceil((now.m + 30) / 15) * 15) : h[0]; const out = [];
    for (const b of [...busy(s, bay, now, mine), ...swoje(mine, s).filter(x => x.bay !== bay), { s: h[1], e: h[1] }].sort((a, b) => a.s - b.s)) { if (b.s - t >= 45) out.push({ s: t, e: b.s }); t = Math.max(t, b.e); }
    return out;
  }
  // Jedyna lista godzin, dla strony głównej i dla zapisu: prace układane jedna za drugą od początku każdego wolnego okna.
  const slots = (job, s, now, mine) => job.bay.flatMap(bay => free(s, bay, now, mine).flatMap(w => {
    const o = []; for (let t = w.s; t + job.min <= w.e; t += job.min) o.push({ d: s, bay, s: t, e: t + job.min }); return o;
  })).sort((a, b) => a.s - b.s || a.bay - b.bay);
  // Jedna godzina z adresu albo wybrana wcześniej: pasuje, gdy praca mieści się w wolnym oknie któregoś ze stanowisk dla tej usługi.
  function start(job, d, s, bay, now, mine) {
    const b = s % 15 ? 0 : job.bay.find(b => (!bay || b === bay) && free(d, b, now, mine).some(w => s >= w.s && s + job.min <= w.e)); return b ? { d, bay: b, s, e: s + job.min } : null;
  }
  function next(job, now, mine, from = now.d) { for (let i = 0; i < 45; i++) { const x = slots(job, add(from, i), now, mine)[0]; if (x) return x; } return null; }
  // Najbliższy termin w całym warsztacie: najwcześniejsza godzina, na którą naprawdę da się umówić którąś z usług.
  const first = (jobs, now, mine) => jobs.map(j => next(j, now, mine)).filter(Boolean).sort((a, b) => diff(b.d, a.d) || a.s - b.s)[0] || null;
  // Dzień przykładowej karty auta: przegląd kończy się o godzinie od, a auto z wszystkimi naprawami (min) wyjeżdża przed zamknięciem.
  const karta = (now, od, min) => { let d = now.d; while (!(hours(d)?.[1] >= od + min && (d > now.d || now.m < od))) d = add(d, 1); return d; };
  return { now, jest, add, diff, hm, holiday, hours, dow, busy, free, slots, start, next, first, karta, easter };
})();
if (typeof module !== 'undefined') module.exports = Plan;
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement.dataset.r || '', q = new URLSearchParams(location.search), hm = Plan.hm;
  const el = (t, c, h) => { const e = document.createElement(t); if (c) e.className = c; if (h != null) e.innerHTML = h; return e; };
  const spokoj = matchMedia('(prefers-reduced-motion:reduce)');
  let now = Plan.now(q.get('teraz')); const zegarek = () => { now = Plan.now(q.get('teraz')); }, swieze = []; // swieze: części strony liczone od nowa, gdy zmieni się godzina
  const teraz = q.get('teraz') ? 'teraz=' + encodeURIComponent(q.get('teraz')) : '';
  const adres = (p, o = {}) => { const s = new URLSearchParams(Object.entries(o).filter(x => x[1] != null && x[1] !== '')); if (teraz) s.set('teraz', q.get('teraz')); return root + p + (`${s}` && '?' + s); };
  const pamiec = (k, v) => { try { if (v === undefined) return JSON.parse(sessionStorage.getItem(k)); sessionStorage.setItem(k, JSON.stringify(v)); } catch { return null; } };

  const job = id => DANE.u.find(u => u.id === id && u.min), PRACE = DANE.u.filter(u => u.min);
  const DN = ['niedziela', 'poniedziałek', 'wtorek', 'środa', 'czwartek', 'piątek', 'sobota'], DB = ['w niedzielę', 'w poniedziałek', 'we wtorek', 'w środę', 'w czwartek', 'w piątek', 'w sobotę'];
  const MS = ['stycznia', 'lutego', 'marca', 'kwietnia', 'maja', 'czerwca', 'lipca', 'sierpnia', 'września', 'października', 'listopada', 'grudnia'];
  const data = d => +d.slice(8) + '\u00a0' + MS[+d.slice(5, 7) - 1], blisko = d => ['dziś', 'jutro'][Plan.diff(now.d, d)];
  const pelny = d => blisko(d) ? `${blisko(d)}, ${DN[Plan.dow(d)]} ${data(d)}` : `${DN[Plan.dow(d)]}, ${data(d)}`;
  const krotko = d => blisko(d) || (Plan.diff(now.d, d) < 7 ? DB[Plan.dow(d)] : data(d));
  const dlugo = m => m < 60 ? m + '\u00a0min' : Math.floor(m / 60) + '\u00a0h' + (m % 60 ? ' ' + m % 60 + '\u00a0min' : '');
  const tw = t => t.replace(/(^|\s)([aiouwz]) /gi, '$1$2\u00a0').replace(/(\d) (?=[a-zł])/g, '$1\u00a0');
  const zl = n => String(n).replace(/\B(?=(\d{3})+$)/g, '\u00a0') + '\u00a0zł';

  /* rozmiar opony z adresu: 205-55-16, tylko taki, jaki da się ustawić na stronie opon */
  const R = { w: [155, 265, 10], p: [35, 75, 5], d: [13, 20, 1] }, srednica = r => r.d * 25.4 + 2 * r.w * r.p / 100;
  const rozOk = r => Object.keys(R).every(k => r[k] >= R[k][0] && r[k] <= R[k][1] && (r[k] - R[k][0]) % R[k][2] === 0) && srednica(r) >= 530 && srednica(r) <= 800;
  const roz = (() => { const m = /^(\d{3})-(\d\d)-(\d\d)$/.exec(q.get('rozmiar') || ''), r = m && { w: +m[1], p: +m[2], d: +m[3], suv: q.get('typ') === 'suv' }; return r && rozOk(r) ? r : null; })();
  const rozTxt = r => `${r.w}/${r.p} R${r.d}${r.suv ? ', SUV lub dostawczy' : ''}`;
  // Jedna cena na całej stronie: z rozmiarem dokładna, bez rozmiaru od i do z cennika.
  const cena = (u, r = roz) => r && DANE.felgi[u.id] ? zl(DANE.felgi[u.id][Math.min(19, Math.max(15, r.d))] + (r.suv ? DANE.suv : 0)) : `od\u00a0${zl(u.od).slice(0, -3)} do\u00a0${zl(u.do)}`;

  // Umówione wizyty, wszystkie. Każda zajmuje klienta w grafiku.
  const wizyty = () => [].concat(pamiec('zapadka') || []).filter(v => job(v.u) && Plan.jest(v.d) && v.d >= now.d && v.e > v.s).sort((a, b) => Plan.diff(b.d, a.d) || a.s - b.s);
  let moje = wizyty();
  if (teraz) $$('a[href]').forEach(a => { const h = a.getAttribute('href'); if (!/^(https?:|tel:|mailto:|#)/.test(h)) { const [p, k] = h.split('#'); a.setAttribute('href', p + (p.includes('?') ? '&' : '?') + teraz + (k ? '#' + k : '')); } });

  /* cyfry na bębnach: każda kolumna przewija się do swojej cyfry, reszta znaków stoi */
  function rolka(e, txt, pelnyObrot) {
    if (!e._k) { e._sr = el('span', 'sr'); e._w = el('span', 'rol'); e._w.setAttribute('aria-hidden', 'true'); e.replaceChildren(e._sr, e._w); e._k = []; e._t = ''; }
    if (e._t === txt && !pelnyObrot) return;
    e._sr.textContent = txt; e._t = txt; const z = [...txt].reverse(), stare = e._k; e._k = [];
    z.forEach((c, i) => {
      const cyfra = /\d/.test(c); let k = stare[i];
      if (!k || k.cyfra !== cyfra) { k = { cyfra, c: 0, e: el('span', cyfra ? 'bek' : 'zn') }; if (cyfra) { k.s = el('span', 'ts', Array.from({ length: 20 }, (_, n) => `<i>${n % 10}</i>`).join('')); k.e.append(k.s); } }
      if (cyfra) {
        const z = k.c, na = +c; k.c = na; k.s.getAnimations().forEach(a => a.cancel()); k.s.style.transform = `translateY(${-na}em)`;
        const tylko = w => [...k.s.children].forEach((x, n) => x.style.visibility = w || n === na ? '' : 'hidden'); tylko(false); // po dojechaniu na bębnie zostaje jedna cyfra
        if (!spokoj.matches && (z !== na || pelnyObrot)) { tylko(true); k.s.animate([{ transform: `translateY(${-z}em)` }, { transform: `translateY(${-(na <= z ? na + 10 : na)}em)` }], { duration: 900 + (txt.length - i) * 170, easing: 'cubic-bezier(.22,.8,.2,1)' }).onfinish = () => tylko(false); }
      } else k.e.textContent = c;
      e._k.push(k);
    });
    e._w.replaceChildren(...e._k.map(k => k.e).reverse());
  }

  /* menu */
  const mg = $('.menu-g'), menu = o => { document.documentElement.classList.toggle('menu-otwarte', o); mg.setAttribute('aria-expanded', o); mg.textContent = o ? 'Zamknij' : 'Menu'; if (o) $('.nav a').focus(); };
  mg.addEventListener('click', () => menu(mg.getAttribute('aria-expanded') !== 'true'));
  document.addEventListener('keydown', e => {
    if (mg.getAttribute('aria-expanded') !== 'true') return;
    if (e.key === 'Escape') { menu(false); mg.focus(); }
    if (e.key === 'Tab') { const f = [...$$('.nav a').filter(x => x.offsetParent), mg], i = f.indexOf(document.activeElement); e.preventDefault(); f[(i + (e.shiftKey ? -1 : 1) + f.length) % f.length].focus(); }
  });
  matchMedia('(min-width:1001px)').addEventListener('change', e => e.matches && menu(false));

  function stan() {
    const h = Plan.hours(now.d);
    if (h && now.m < h[0]) return `Dziś otwieramy o ${hm(h[0])}.`;
    if (h && now.m < h[1]) return `Dziś otwarte do ${hm(h[1])}.`;
    let d = now.d; do d = Plan.add(d, 1); while (!Plan.hours(d));
    const s = Plan.holiday(now.d);
    return `${h ? 'Dziś już zamknięte' : s ? 'Dziś zamknięte, ' + s : 'Dziś zamknięte'}. Otwieramy ${blisko(d) || DB[Plan.dow(d)]} o ${hm(Plan.hours(d)[0])}.`;
  }
  swieze.push(() => $$('[data-stan]').forEach(e => e.textContent = tw(stan())));

  /* wybrana praca idzie do zapisu także z menu i stopki */
  const niesie = o => $$('[data-niesie]').forEach(a => a.href = adres('rezerwacja/', o));

  /* szukanie: początki słów bez ogonków i końcówek; najpierw trafienia w nazwie, potem w słowach kluczowych, na końcu w opisie */
  const slowa = t => t.toLowerCase().replace(/ł/g, 'l').normalize('NFD').replace(/[\u0300-\u036f]/g, '').split(/[^a-z0-9]+/).filter(w => w.length > 1);
  const GR = { hamulce: 'hamulec hamowanie hamulcowe hamulcowych', opony: 'opony opona koło koła gumy wulkanizacja', klima: 'klima klimatyzacja nawiew', elektryka: 'prąd elektryka', silnik: 'napęd motor', zawieszenie: 'stuka puka kierownica', przeglady: 'przegląd' };
  const rdzen = w => w.length > 5 ? w.slice(0, -2) : w.length > 4 ? w.slice(0, -1) : w;
  function waga(u, t) {
    const q = slowa(t), n = slowa(u.n), w = L => q.every(x => L.some(y => y.startsWith(rdzen(x)))), klucze = [...n, ...slowa(`${u.slowa || ''} ${u.szukaj || ''} ${GR[u.gr]}`)];
    const k = w(n) ? 0 : w(klucze) ? 1 : w([...klucze, ...slowa(u.opis)]) ? 2 : 3; return k * 10 - q.filter(x => n.includes(x)).length - !!u.slowa; // przy równych trafieniach wyżej najczęstsze usługi
  }
  const wCenniku = DANE.u.filter(u => u.lista !== false), szukaj = t => wCenniku.map(u => [waga(u, t), u]).filter(x => x[0] <= 20).sort((a, b) => a[0] - b[0]).map(x => x[1]);

  /* wolne godziny: jeden wiersz na dzień, to samo na stronie głównej i w zapisie. „Późniejsze terminy” dokłada kolejne dni. */
  const DNI = 28, wolneDni = u => Array.from({ length: DNI }, (_, i) => Plan.add(now.d, i)).filter(d => godziny(u, d).length);
  const godziny = (u, d) => Plan.slots(u, d, now, moje).filter((x, i, a) => !i || a[i - 1].s !== x.s);
  // o.dzien ma być widoczny, o.stala to wcześniej wybrana godzina, o.bez jest już pokazana wyżej, o.ile: tyle dni już widać
  function grafik(r, u, o, zrob) {
    const box = $('[data-godziny]', r), dalej = $('[data-pozniej]', r), te = (x, y) => y && x.d === y.d && x.s === y.s, fok = box.contains(document.activeElement) && document.activeElement.dataset.t;
    const w = [...new Set([...wolneDni(u), ...(o.stala ? [o.stala.d] : [])])].sort().map(d => [d, [...godziny(u, d).filter(x => !te(x, o.bez) && !te(x, o.stala)), ...(o.stala?.d === d ? [o.stala] : [])].sort((a, b) => a.s - b.s)]).filter(x => x[1].length);
    const ile = Math.max(o.ile || 3, w.findIndex(x => x[0] === o.dzien) + 1);
    box.replaceChildren(...w.slice(0, ile).map(([d, l]) => { const e = el('div', 'rzad', `<h3>${blisko(d) || DN[Plan.dow(d)]}, ${data(d)}</h3>`), g = el('div', 'godziny'); g.append(...l.map(x => { const e = zrob(x); e.classList.add('godz'); e.dataset.t = x.d + '-' + x.s; e.prepend(hm(x.s) + ' '); return e; })); e.append(g); return e; }));
    if (fok) ($(`[data-t="${fok}"]`, box) || $('.godz', box))?.focus({ preventScroll: true });
    dalej.hidden = w.length <= ile; dalej.onclick = () => { grafik(r, u, { ...o, ile: ile + 5 }, zrob); $('.godz', box.children[ile]).focus(); };
  }

  /* wybrana usługa; klimatyzacja pyta jeszcze o rocznik, bo od niego zależy cena */
  const zaznacz = (r, id) => { const roc = $('[data-rocznik]', r), k = !!job(id).rocznik; roc.hidden = !k; $$('.praca', r).forEach(b => b.setAttribute('aria-pressed', roc.contains(b) || !k ? b.dataset.praca === id : b.dataset.praca === 'klima')); };

  /* pierwszy ekran: najbliższy termin w całym warsztacie; stanowisko dobiera się dopiero do wybranej usługi */
  const naj = $('[data-naj]');
  if (naj) swieze.push(() => { const x = Plan.first(PRACE, now, moje); naj.href = adres('rezerwacja/', { d: x.d, s: x.s }); $('[data-naj-d]').textContent = pelny(x.d); const t = $('[data-naj-t]'); rolka(t, hm(x.s), !t._k); });

  /* wolne terminy dla wybranej usługi */
  const wy = $('[data-wybor]');
  if (wy) {
    let id = job(q.get('usluga'))?.id || $('.praca', wy).dataset.praca;
    function wybierz(ile) {
      const u = job(id), x = Plan.next(u, now, moje), nu = $('[data-nu]', wy); zaznacz(wy, id); niesie({ usluga: id });
      // Na ekranie jest jedna duża godzina: umówiona wizyta, a gdy jej nie ma, najbliższy wolny termin.
      $('[data-wizyty]', wy).replaceChildren(...moje.map(v => el('div', 'belka naj moja', `<span class="naj-t">${hm(v.s)}</span><span class="naj-d">Twoja wizyta: ${tw(job(v.u).n)}<br><span>${pelny(v.d)}</span></span>`)));
      $('[data-opis]', wy).innerHTML = `<h3>${tw(u.n)}</h3><p>${dlugo(u.min)}, ${cena(u)}</p>`;
      nu.hidden = moje.length > 0; nu.href = adres('rezerwacja/', { usluga: id, d: x.d, s: x.s }); rolka($('[data-nu-t]', wy), hm(x.s)); $('[data-nu-d]', wy).textContent = pelny(x.d);
      grafik(wy, u, { bez: moje.length ? null : x, ile }, g => { const a = el('a'); a.href = adres('rezerwacja/', { usluga: id, d: g.d, s: g.s }); a.setAttribute('aria-label', `Umów wizytę ${krotko(g.d)} o ${hm(g.s)}`); return a; });
    }
    $$('.praca', wy).forEach(b => b.onclick = () => { id = b.dataset.praca; wybierz(); }); inne(wy, id);
    swieze.push(() => wybierz($('[data-godziny]', wy).children.length));
  }
  // Na telefonie widać cztery usługi, chyba że wybrana jest dalej na liście.
  function inne(r, id) { const b = $('[data-inne]', r), p = $('.prace', r); if ($$('.praca', p).findIndex(x => x.dataset.praca === (job(id)?.rocznik ? 'klima' : id)) > 3) return; p.dataset.zwin = ''; b.hidden = false; b.onclick = () => { delete p.dataset.zwin; b.hidden = true; $$('.praca', p)[4].focus(); }; }

  /* karta auta i jej skrót na stronie głównej: jedna pamięć zgód */
  const zgody = () => { const z = pamiec('zapadka-karta'); return Array.isArray(z) ? DANE.karta.poz.map((_, i) => z[i] === true || z[i] === false ? z[i] : null) : [null, null]; };
  const doZaplaty = z => DANE.karta.przeglad + DANE.karta.poz.reduce((s, p, i) => s + (z[i] ? p.kwota : 0), 0);
  const male = t => t[0].toLowerCase() + t.slice(1), rozpis = z => z.some(Boolean) ? [`Przegląd ${zl(DANE.karta.przeglad)}`, ...DANE.karta.poz.filter((_, i) => z[i]).map(p => `${male(p.n)} ${zl(p.kwota)}`)].join(', ') : 'Koszt przeglądu.';
  const NAPRAWY = DANE.karta.poz.reduce((s, p) => s + p.min, 0), mini = $('[data-mini]');
  if (mini) {
    const f = z => { rolka($('[data-mini-suma]'), zl(doZaplaty(z))); $('[data-mini-tak]').setAttribute('aria-pressed', z[0] === true); $('[data-mini-nie]').setAttribute('aria-pressed', z[0] === false); $('[data-mini-stan]').textContent = tw(rozpis(z)); };
    const u = v => { const z = zgody(); z[0] = v; pamiec('zapadka-karta', z); f(z); }; $('[data-mini-tak]').onclick = () => u(true); $('[data-mini-nie]').onclick = () => u(false); swieze.push(() => f(zgody()));
  }
  const zna = $$('[data-znal]');
  if (zna.length) {
    const f = z => {
      const ile = z.filter(x => x === null).length, tak = z.filter(Boolean).length, e = ile ? 2 : tak ? 3 : 4, min = 720 + DANE.karta.poz.reduce((s, p, i) => s + (z[i] ? p.min : 0), 0), napr = doZaplaty(z) - DANE.karta.przeglad;
      zna.forEach((n, i) => { $('.para', n).hidden = z[i] !== null; const p = $('[data-decyzja]', n); p.hidden = z[i] === null; $('[data-wybor-t]', p).textContent = z[i] ? 'Naprawa zaakceptowana' : 'Bez naprawy'; });
      rolka($('[data-suma]'), zl(doZaplaty(z))); $$('.etapy li').forEach((l, i) => { l.className = i < e ? 'byl' : i === e ? 'jest' : ''; i === e ? l.setAttribute('aria-current', 'step') : l.removeAttribute('aria-current'); });
      $('[data-etap]').textContent = `Etap ${e + 1} z 5: ${$$('.etapy li')[e].textContent}`;
      const odbior = tw(`Do zapłaty${napr ? '' : ' za przegląd'}, odbiór ${krotko(Plan.karta(now, 720, NAPRAWY))} około ${hm(min)}`);
      $('[data-odbior]').textContent = odbior; $$('[data-razem]').forEach(e => { $('b', e).textContent = zl(doZaplaty(z)); $('span', e).textContent = odbior; });
      $$('[data-sklad]').forEach(e => e.textContent = tw(`Przegląd ${zl(DANE.karta.przeglad)}${napr ? ` + ${tak > 1 ? 'naprawy' : 'naprawa'} ${zl(napr)}` : ''}`));
    };
    zna.forEach((n, i) => { const u = v => { const z = zgody(); z[i] = v; pamiec('zapadka-karta', z); f(z); (v === null ? $('[data-tak]', n) : $('[data-zmien]', n)).focus({ preventScroll: true }); }; $('[data-tak]', n).onclick = () => u(true); $('[data-nie]', n).onclick = () => u(false); $('[data-zmien]', n).onclick = () => u(null); }); swieze.push(() => f(zgody()));
  }

  /* cennik */
  const sz = $('[data-szukaj]');
  if (sz) {
    const grupy = $$('.grupa'), pusto = $('[data-pusto]'), ileT = $('[data-ile]'), ile0 = ileT.textContent;
    const f = () => { // kolejność na stronie to kolejność trafień, a bez hasła zwykły cennik
      const l = (slowa(sz.value).length ? szukaj(sz.value) : wCenniku).map(u => u.id), m = p => (l.indexOf(p.dataset.id) + 1 || 99); let n = 0;
      pusto.before(...grupy.map(g => { const p = $$('.poz', g).sort((a, b) => m(a) - m(b)), t = p.filter(x => !(x.hidden = m(x) === 99)).length; $('ul', g).append(...p); g.hidden = !t; n += t; return [m(p[0]), g]; }).sort((a, b) => a[0] - b[0]).map(x => x[1]));
      const j = $$('.poz').filter(p => !p.hidden && job(p.dataset.id)); niesie(sz.value.trim() && j.length === 1 ? { usluga: j[0].dataset.id } : {});
      pusto.hidden = n > 0; ileT.textContent = sz.value.trim() ? `Znalezione usługi: ${n}` : ile0; };
    sz.addEventListener('input', f); sz.addEventListener('keydown', e => { if (e.key === 'Escape') { sz.value = ''; f(); } }); if (sz.value) f(); }

  /* opony: rozmiar, cena, sezon */
  const op = $('[data-opona]');
  if (op) {
    const r = roz ? { ...roz } : { w: 205, p: 55, d: 16, suv: false }; let scena = null, u, ost, wzor = true;
    // Gotowy kadr ma na boku 205/55 R16. Przy każdym innym rozmiarze stoi ta sama opona bez napisu, dopóki nie ruszy scena 3D.
    const kadr = t => { const i = $('.op-s img', op), ma = t === '205/55 R16'; i.alt = `Czarna opona, wybrany rozmiar ${t}`; if (ma === wzor || scena) return; wzor = ma; for (const a of ['srcset', 'src']) i.setAttribute(a, i.getAttribute(a).replace(/opona(-205)?-(\d+\.webp)/g, `opona${ma ? '-205' : ''}-$2`)); };
    const f = (co, pierwszy) => {
      for (const k in R) { const e = $(`[data-n="${k}"]`); rolka(e, String(r[k]), pierwszy); for (const z of [-1, 1]) $(`[data-krok="${k}${z}"]`).disabled = !rozOk({ ...r, [k]: r[k] + z * R[k][2] }); }
      u = job($('[name=jak]:checked', op).value); r.suv = $('[name=suv]', op).checked; const x = Plan.next(u, now, moje), t = `${r.w}/${r.p} R${r.d}`; kadr(t);
      rolka($('[data-cena]'), cena(u, r)); $('[data-cena-o]').textContent = tw(`${u.id === 'opony' ? 'cztery koła z wyważeniem, bez kosztu opon' : 'cztery koła'}, ${dlugo(u.min)}`);
      const o = { rozmiar: `${r.w}-${r.p}-${r.d}`, typ: r.suv ? 'suv' : null }; niesie({ usluga: u.id, ...o }); $('[data-umow]').href = adres('rezerwacja/', { usluga: u.id, ...o, d: x.d, s: x.s }); $('[data-umow-t]').textContent = `Umów wymianę ${krotko(x.d)} o\u00a0${hm(x.s)}`;
      // Cennik niżej na tej samej stronie: ta sama cena i ten sam rozmiar w rezerwacji.
      for (const id in DANE.felgi) { const w = $(`.poz[data-id="${id}"]`), c = $$('.poz-c > *', w); $('a', w).href = adres('rezerwacja/', { usluga: id, ...o }); c[0].textContent = cena(job(id), r); c[1].textContent = `${t}${r.suv ? ', SUV' : ''}, ${dlugo(job(id).min)}`; }
      ost = co || ost; if (scena) scena.ustaw(r, co);
    };
    for (const k in R) for (const z of [-1, 1]) $(`[data-krok="${k}${z}"]`).onclick = () => { r[k] += z * R[k][2]; f(k); };
    if (r.suv) $('[name=suv]', op).checked = true; if (q.get('usluga') === 'kola') $('[name=jak][value=kola]', op).checked = true;
    op.addEventListener('change', () => f()); f(null, true); swieze.push(() => f());
    const c = $('canvas', op), mocny = !navigator.connection?.saveData && (navigator.deviceMemory || 8) > 2 && (navigator.hardwareConcurrency || 8) > 2;
    // Na komputerze scena rusza po wczytaniu strony, na telefonie dopiero przy pierwszym dotknięciu; do tego czasu stoi gotowy kadr z tej samej sceny.
    const wlacz = () => {
      if (wlacz.byl) return; wlacz.byl = true; const r0 = { ...r };
      import(new URL(c.dataset.skrypt, document.baseURI).href).then(m => m.default(c, r0, spokoj.matches)).then(s => { if (!s) return; s.ustaw(r0); op.classList.add('zywa'); c.removeAttribute('aria-hidden'); c.tabIndex = 0; scena = s; window._opona = s; if (ost) s.ustaw(r, ost); }).catch(e => console.warn('Opona 3D:', e));
    };
    if (mocny) { if (matchMedia('(min-width:1001px) and (pointer:fine)').matches) addEventListener('load', () => (window.requestIdleCallback || setTimeout)(wlacz), { once: true }); else for (const e of ['pointerdown', 'keydown']) op.addEventListener(e, wlacz, { once: true }); }
  }

  /* kontakt: siedem dni ze świętami */
  const ty = $('[data-tydzien]');
  if (ty) swieze.push(() => { ty.innerHTML = Array.from({ length: 7 }, (_, i) => { const d = Plan.add(now.d, i), h = Plan.hours(d), s = Plan.holiday(d); return `<li><span>${blisko(d) || DN[Plan.dow(d)]}, ${data(d)}</span><b>${h ? `${hm(h[0])} do\u00a0${hm(h[1])}` : s || 'zamknięte'}</b></li>`; }).join(''); });

  /* zapis */
  const rez = $('[data-rez]');
  if (rez) {
    const K = n => $(`[data-krok="${n}"]`), s = { u: null, x: null, d: null, wyb: null, k: 1 }, uw = $('[data-uwaga]'), uwaga = t => { uw.textContent = t ? tw(t) : ''; uw.hidden = !t; };
    // Termin z adresu: prawdziwa data, od dziś do 28 dni, w godzinach otwarcia, pełny kwadrans. Reszta odpada.
    const chce = q.has('d') || q.has('s') ? { d: q.get('d'), s: +q.get('s') } : null, dn = chce && Plan.jest(chce.d) && Plan.diff(now.d, chce.d) >= 0 && Plan.diff(now.d, chce.d) < DNI && Plan.hours(chce.d);
    const dobry = dn && Number.isInteger(chce.s) && chce.s % 15 === 0 && chce.s >= dn[0] && chce.s < dn[1]; let zly = chce && !dobry; if (dobry) s.wyb = chce;
    const nazwa = u => tw(u.n) + (roz && DANE.felgi[u.id] ? ', ' + rozTxt(roz) : '');
    const nag = (n, t, d) => { const w = $('[data-w]', K(n)); w.hidden = !t; if (t) { const b = el('button', 'link', 'Zmień'); b.type = 'button'; b.setAttribute('aria-label', n === 1 ? 'Zmień usługę' : 'Zmień termin'); b.onclick = () => { zegarek(); krok(n, true); }; w.replaceChildren(el('span', '', tw(t) + (d ? `<small>${d}</small>` : '')), b); } };
    const ileKosztuje = () => `${dlugo(s.u.min)}, ${cena(s.u)}`, pasuje = c => c && Plan.start(s.u, c.d, c.s, 0, now, moje);
    function podsum() {
      const w = s.x || (s.u ? pasuje(s.wyb) : s.wyb), n = w || (s.u ? Plan.next(s.u, now, moje) : Plan.first(PRACE, now, moje));
      $('[data-p-h]').textContent = w ? 'Wybrany termin' : 'Najbliższy wolny termin'; rolka($('[data-p-t]'), hm(n.s), !podsum.byl); podsum.byl = 1; $('[data-p-d]').textContent = pelny(n.d);
      $('[data-p-o]').innerHTML = s.u ? `${nazwa(s.u)}<br>${ileKosztuje()}` : 'Wybierz usługę, aby zobaczyć czas i cenę.';
    }
    function krok(n, fok) {
      s.k = n; if (n === 1) uwaga(''); if (n < 3) { if (s.x) s.d = s.x.d; s.x = null; }
      [1, 2, 3].forEach(i => { K(i).toggleAttribute('data-zrobione', i < n); K(i).toggleAttribute('data-czeka', i > n); const h = $('h2', K(i)); h.dataset.t ||= h.textContent; h.textContent = i < n ? ['', 'Usługa', 'Termin'][i] : h.dataset.t; });
      nag(1, n > 1 && nazwa(s.u), n > 1 && ileKosztuje()); nag(2, n > 2 && `${pelny(s.x.d)}, ${hm(s.x.s)}`); if (n === 2) terminy(); podsum();
      if (fok) { $('h2', K(n)).focus({ preventScroll: true }); const g = K(n).getBoundingClientRect(); if (g.top < 0 || g.top > innerHeight * .4) K(n).scrollIntoView({ behavior: spokoj.matches ? 'auto' : 'smooth', block: 'start' }); }
    }
    function terminy(ile) {
      const w = pasuje(s.wyb); // wcześniej wybrana godzina zostaje na liście, nawet gdy lista układa się inaczej
      grafik(rez, s.u, { dzien: s.d, stala: w && { ...w, wyb: 1 }, ile }, g => { const b = el('button', '', g.wyb ? '<small>wybrana</small>' : ''); b.type = 'button'; b.setAttribute('aria-label', `${pelny(g.d)}, ${hm(g.s)}${g.wyb ? ', wybrana' : ''}`); if (g.wyb) b.setAttribute('aria-current', 'true'); b.onclick = () => termin(g); return b; });
    }
    const zajety = () => { s.x = s.wyb = null; krok(2, true); uwaga('Ten termin nie jest już dostępny. Wybierz inny.'); };
    function termin(x, fok = true) { zegarek(); if (!Plan.start(s.u, x.d, x.s, x.bay, now, moje)) return zajety(); uwaga(''); s.x = s.wyb = x; krok(3, fok); if (fok) $('#imie').focus({ preventScroll: true }); }
    function praca(id, fok = true) {
      zegarek(); s.u = job(id); s.x = null; zaznacz(rez, id); uwaga(''); const n = Plan.next(s.u, now, moje), x = pasuje(s.wyb); s.d = n.d;
      if (x) return termin(x, fok); // godzina wybrana wcześniej albo wzięta z adresu zostaje, jeśli pasuje do tej usługi
      if (!s.wyb && !zly) return krok(2, fok);
      const y = s.wyb && Plan.next(s.u, now, moje, s.wyb.d) || n, z = Plan.diff(now.d, y.d) < DNI ? y : n; zly = false; s.d = z.d; krok(2, fok);
      uwaga(`Ta usługa nie jest dostępna w wybranym terminie. Najbliższy wolny termin: ${pelny(z.d)}, ${hm(z.s)}.`);
    }
    const roc = $('[data-rocznik]', rez);
    $$('.praca', rez).forEach(b => b.onclick = () => { if (b.dataset.praca !== 'klima' || roc.contains(b)) return praca(b.dataset.praca); zaznacz(rez, 'klima'); const r = $$('.praca', roc); r.forEach(x => x.setAttribute('aria-pressed', 'false')); r[0].focus(); }); inne(rez, q.get('usluga'));
    const sr = $('[data-szukaj-rez]'), tr = $('[data-trafienia]');
    sr.addEventListener('input', () => { const t = sr.value.trim(), l = t.length > 1 ? szukaj(t).filter(u => u.min).slice(0, 6) : []; tr.replaceChildren(...l.map(u => { const li = el('li'), b = el('button', '', `<b>${u.n}</b><span>${cena(u)}</span>`); b.type = 'button'; b.onclick = () => praca(u.id); li.append(b); return li; })); if (!l.length && t.length > 1) tr.append(el('li', '', '<p>Brak wyników. Wybierz diagnostykę i opisz usterkę w uwagach.</p>')); });

    const form = $('[data-form]'), REG = {
      imie: v => (!/^\p{L}[\p{L} .'’-]*$/u.test(v.trim()) || v.match(/\p{L}/gu).length < 2) && 'Podaj imię, co najmniej dwie litery.',
      tel: v => !/^((\+|00)48)?[1-9]\d{8}$/.test(v.trim().replace(/(?<=\d)[\s-](?=\d)/g, '')) && 'Podaj 9 cyfr numeru, na przykład 600\u00a0000\u00a0000.',
      auto: v => (!/\p{L}{2}/u.test(v) || v.split(/\s+/).filter(x => /[\p{L}\d]/u.test(x)).length < 2) && 'Podaj markę i model, na przykład Skoda Octavia.',
      nr: v => v.trim() && !/^(?=.*[A-Z])(?=.*\d)[A-Z\d]{5,8}$/i.test(v.replace(/[\s-]/g, '')) && 'Sprawdź numer rejestracyjny, na przykład PL 1A234.',
      opis: v => v.length > 600 && 'Skróć opis do 600 znaków.' };
    const spr = i => { const f = form.elements[i], b = REG[i](f.value) || ''; $(`#${i}-b`).textContent = b; b ? f.setAttribute('aria-invalid', 'true') : f.removeAttribute('aria-invalid'); return !b; };
    // Błąd dopisany przy wyjściu z pola przesuwa przycisk spod palca i gubi kliknięcie, więc przy wysyłaniu pola sprawdza dopiero submit.
    let wysyla = false; $('[data-wyslij]').addEventListener('pointerdown', () => { wysyla = true; }); for (const k of ['pointerup', 'pointercancel']) addEventListener(k, () => { wysyla = false; });
    Object.keys(REG).forEach(i => { const f = form.elements[i]; f.addEventListener('blur', () => f.value && !wysyla && spr(i)); f.addEventListener('input', () => f.hasAttribute('aria-invalid') && spr(i)); });
    let wizyta = null;
    form.addEventListener('submit', e => {
      e.preventDefault(); const zle = Object.keys(REG).filter(i => !spr(i)); if (zle.length) return form.elements[zle[0]].focus();
      zegarek(); if (!Plan.start(s.u, s.x.d, s.x.s, s.x.bay, now, moje)) return zajety();
      wizyta = { ...s.x, n: s.u.n }; pamiec('zapadka', [...wizyty(), { u: s.u.id, d: s.x.d, bay: s.x.bay, s: s.x.s, e: s.x.e }]); moje = wizyty();
      const g = $('[data-gotowe]'); $('[data-g-d]').textContent = pelny(wizyta.d); $('[data-g-o]').innerHTML = `${nazwa(s.u)}<br>${ileKosztuje()}`;
      $('[data-na-dzien]').href = adres('', { usluga: s.u.id }) + '#wizyta'; rez.hidden = true; g.hidden = false; scrollTo(0, 0); $('[data-g-t]').textContent = hm(wizyta.s); $('#g-h').focus();
      const w = $('.winda', g), x = () => w.style.setProperty('--x', $('.pod', w).offsetHeight + 'px'); x(); addEventListener('resize', x); setTimeout(() => w.classList.add('gora-winda'), spokoj.matches ? 0 : 900);
    });
    $('[data-wyslij]').disabled = false;
    $('[data-ics]').onclick = () => {
      const x = wizyta, z = m => x.d.replace(/-/g, '') + 'T' + String(Math.floor(m / 60)).padStart(2, '0') + String(m % 60).padStart(2, '0') + '00';
      const t = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Zapadka//PL', 'BEGIN:VTIMEZONE', 'TZID:Europe/Warsaw', 'BEGIN:STANDARD', 'DTSTART:19701025T030000', 'RRULE:FREQ=YEARLY;BYMONTH=10;BYDAY=-1SU', 'TZOFFSETFROM:+0200', 'TZOFFSETTO:+0100', 'END:STANDARD', 'BEGIN:DAYLIGHT', 'DTSTART:19700329T020000', 'RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU', 'TZOFFSETFROM:+0100', 'TZOFFSETTO:+0200', 'END:DAYLIGHT', 'END:VTIMEZONE', 'BEGIN:VEVENT', `UID:${z(x.s)}-${x.bay}@zapadka.example`, `DTSTAMP:${new Date().toISOString().replace(/[-:]|\.\d+/g, '')}`, `DTSTART;TZID=Europe/Warsaw:${z(x.s)}`, `DTEND;TZID=Europe/Warsaw:${z(x.e)}`, `SUMMARY:Zapadka: ${x.n}`, 'LOCATION:Zatorze\\, Leszno', 'DESCRIPTION:Projekt koncepcyjny\\, termin przykładowy.', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
      const a = el('a'); a.href = URL.createObjectURL(new Blob([t], { type: 'text/calendar' })); a.download = 'zapadka-termin.ics'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1e3);
    };
    krok(1); if (job(q.get('usluga'))) praca(q.get('usluga'), false);
    swieze.push(() => { if (rez.hidden) return; if (s.k === 2) terminy($('[data-godziny]', rez).children.length); podsum(); });
  }

  /* Godziny w grafiku zmieniają się co kwadrans. Otwarta strona przelicza je sama, także po powrocie na kartę i przyciskiem wstecz. */
  const kwadrans = () => `${now.d} ${Math.floor(now.m / 15)} ${Math.ceil(now.m / 15)}`, licz = () => { moje = wizyty(); swieze.forEach(f => f()); }; let byl = kwadrans(); licz();
  const tik = () => { zegarek(); if (kwadrans() !== byl) { byl = kwadrans(); licz(); } }; setInterval(tik, 5e3); document.addEventListener('visibilitychange', tik);
  addEventListener('pageshow', e => { if (e.persisted) { zegarek(); licz(); } });
  if (wy && location.hash === '#wizyta') $('#wizyta').scrollIntoView();
})();
