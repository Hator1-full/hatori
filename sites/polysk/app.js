(()=>{const D={"auta":[{"nazwa":"Małe","np":"Yaris, Clio, Golf"},{"nazwa":"Średnie","np":"Octavia, Passat, A4"},{"nazwa":"SUV lub van","np":"X5, Kodiaq, Multivan"}],"uslugi":[{"id":"korekta","nazwa":"Korekta lakieru","wizyta":"ogledziny","ceny":[1000,1200,1400],"od":true,"czas":"zwykle od 1 do 4 dni","opis":["Polerujemy cały lakier, żeby usunąć drobne rysy po myjni i przywrócić głębię koloru. Bardzo głębokie rysy zostają, ale są mniej widoczne.","Jeśli lakier jest mocno porysowany, potrzebne są dwa lub trzy etapy polerowania."],"wiecej":{"nazwa":"Kilka etapów","ceny":[1800,2100,2500]},"foto":"Detailer poleruje czarne drzwi auta maszyną z żółtym padem"},{"id":"ceramika","nazwa":"Powłoka ceramiczna","wizyta":"ogledziny","ceny":[2200,2500,3000],"od":true,"czas":"zwykle od 3 do 5 dni","opis":["Brud i woda słabiej trzymają się lakieru, więc auto łatwiej umyć i dłużej ma połysk. Powłoka nie chroni przed kamieniami i nie zastępuje mycia.","W cenie jest jeden etap polerowania przed nałożeniem."],"foto":"Krople wody na czarnym lakierze z powłoką"},{"id":"ppf","nazwa":"Folia ochronna na przód","wizyta":"ogledziny","ceny":[5000,5500,6200],"od":true,"czas":"zwykle od 3 do 4 dni","opis":["Bezbarwna folia PPF chroni lakier przed odpryskami od kamieni. Oklejamy zderzak, maskę, błotniki i lusterka.","Cena zależy też od kształtu zderzaka i maski."],"foto":"Układanie bezbarwnej folii na przednim błotniku"},{"id":"wnetrze","nazwa":"Czyszczenie wnętrza","wizyta":"wnetrze","ceny":[400,450,550],"od":true,"czas":"1 dzień","opis":["Pierzemy tapicerkę i dywaniki, czyścimy skórę, plastiki i szyby. Skórę na koniec impregnujemy.","Sierść i stare plamy wymagają więcej pracy, dlatego cenę potwierdzamy przy przyjęciu auta."],"foto":"Czyste czarne fotele ze skóry"},{"id":"mycie","nazwa":"Mycie ręczne","wizyta":"mycie","ceny":[200,250,300],"czas":"około 3 godzin","opis":["Myjemy karoserię, felgi i nadkola, usuwamy smołę i osad z klocków. Na koniec suszymy auto i nakładamy wosk w sprayu.","Mycie nie usuwa rys."],"foto":"Koło czarnego auta w pianie"}],"wizyty":{"ogledziny":{"przycisk":"Umów oględziny","dzien":"Dzień oględzin","opis":"Oględziny trwają około 30 minut i są bezpłatne. Po nich podamy cenę i ustalimy, kiedy zostawisz auto.","potw":"Przyjedź umytym autem, bo pod brudem nie widać rys. Oględziny potrwają około 30 minut. Po nich podamy cenę i ustalimy, kiedy zostawisz auto.","godziny":["9:00","11:00","13:00","15:00","17:00"],"sobota":["9:00","11:00","13:00"],"minuty":30},"wnetrze":{"przycisk":"Umów czyszczenie","dzien":"Dzień oddania auta","opis":"Auto zostawiasz rano, a odbierasz tego samego dnia od 17:00.","potw":"Odbiór tego samego dnia od 17:00. Przed przyjazdem opróżnij kabinę i bagażnik, zabierz też fotelik dziecięcy.","godziny":["8:00","9:00"],"sobota":[],"koniec":"17:00"},"mycie":{"przycisk":"Umów mycie","dzien":"Dzień mycia","opis":"Mycie trwa około 3 godzin. Możesz poczekać w studiu albo wrócić po auto.","potw":"Mycie potrwa około 3 godzin. Możesz poczekać w studiu albo wrócić po auto.","godziny":["8:00","11:00","14:00"],"sobota":["9:00","11:00"],"minuty":180}}};
/* Kalendarz i formularz: czyste funkcje, sprawdza je tools/test.mjs */
const zl = (n) => String(n).replace(/\B(?=(\d{3})+$)/g, '\u00a0') + '\u00a0zł';
const nb = (s) => s.replace(/(^|[\s(])([aiouwzAIOUWZ]) /g, '$1$2\u00a0').replace(/(\d) (dni|dzień|godzin|minut)/g, '$1\u00a0$2');
const usluga = (D, id) => D.uslugi.find((u) => u.id === id);
const wizyta = (D, id) => D.wizyty[usluga(D, id).wizyta];
const cena = (u, auto) => (u.od || auto === '' ? 'od\u00a0' : '') + zl(u.ceny[auto || 0]); // bez wielkości auta znamy tylko najniższą cenę

const iso = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
const data = (s) => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
const plus = (s, n) => { const d = data(s); d.setDate(d.getDate() + n); return iso(d); };
const nrDnia = (s) => { const [y, m, d] = s.split('-').map(Number); return Date.UTC(y, m - 1, d) / 864e5; };
function swieto(s) {
  const y = +s.slice(0, 4), a = y % 19, b = y / 100 | 0, c = y % 100, h = (19 * a + b - (b / 4 | 0) - ((b - ((b + 8) / 25 | 0) + 1) / 3 | 0) + 15) % 30,
    l = (32 + 2 * (b % 4) + 2 * (c / 4 | 0) - h - c % 4) % 7, m = (a + 11 * h + 22 * l) / 451 | 0, k = h + l - 7 * m + 114,
    e = `${y}-${String(k / 31 | 0).padStart(2, '0')}-${String(k % 31 + 1).padStart(2, '0')}`;
  return ['01-01', '01-06', '05-01', '05-03', '08-15', '11-01', '11-11', '12-24', '12-25', '12-26'].includes(s.slice(5)) || s === plus(e, 1) || s === plus(e, 60);
}
const otwarte = (s) => { const d = data(s).getDay(); return d === 0 || swieto(s) ? null : d === 6 ? [9, 14] : [8, 18]; };
/* Pierwszy dzień w kalendarzu: dzień po tym, w którym zdążymy jeszcze zadzwonić i potwierdzić (co najmniej godzina do zamknięcia). */
function pierwszy(t) {
  let s = iso(t); const o = otwarte(s);
  if (!o || t.getHours() + t.getMinutes() / 60 > o[1] - 1) do s = plus(s, 1); while (!otwarte(s));
  return plus(s, 1);
}
// shortcut: zajętość jest wyliczana z daty, bo to koncept; w prawdziwym studiu wchodzi tu odpowiedź serwera
const godziny = (s, w) => (!otwarte(s) ? [] : data(s).getDay() === 6 ? w.sobota : w.godziny).filter((g, i) => nrDnia(s) % 17 !== 13 && (nrDnia(s) * 3 + i * 2) % 7 !== 1);
const zajety = (s, w) => (!otwarte(s) ? 'zamknięte' : data(s).getDay() === 6 && !w.sobota.length ? 'w sobotę nie czyścimy wnętrz' : godziny(s, w).length ? '' : 'zajęte');
/* Co najmniej cztery tygodnie, do niedzieli. */
function okno(od) {
  const dni = [], pust = (data(od).getDay() + 6) % 7;
  while (dni.length + pust < 28 || (dni.length + pust) % 7) dni.push(plus(od, dni.length));
  return dni;
}
/* Czy termin nadal można zarezerwować w chwili t: formularz bywa otwarty długo. */
const wazny = (D, { usl, dzien, godz }, t) => { const w = wizyta(D, usl), d = !!dzien && okno(pierwszy(t)).includes(dzien) && !zajety(dzien, w); return { dzien: d, godz: d && godziny(dzien, w).includes(godz) }; };
/* Potwierdzona wizyta to kopia: późniejsze zmiany w formularzu jej nie ruszają. */
const zapis = ({ usl, auto, dzien, godz, f }) => ({ usl, auto, dzien, godz, f: { ...f } });
function ics(D, { usl, dzien, godz }, t) {
  const u = usluga(D, usl), w = wizyta(D, usl), [h, m] = godz.split(':').map(Number), k = h * 60 + m + (w.minuty || 0),
    x = (g) => dzien.replace(/-/g, '') + 'T' + g.replace(':', '').padStart(4, '0') + '00';
  return ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Polysk//Rezerwacja//PL', 'BEGIN:VEVENT', `UID:${x(godz)}@polysk.example`, `DTSTAMP:${t.toISOString().replace(/[-:]|\.\d+/g, '')}`,
    `DTSTART:${x(godz)}`, `DTEND:${x(w.koniec || `${k / 60 | 0}:${String(k % 60).padStart(2, '0')}`)}`, `SUMMARY:Połysk: ${u.nazwa}${u.wizyta === 'ogledziny' ? '\\, oględziny' : ''}`, 'LOCATION:Jeżyce\\, Poznań', 'DESCRIPTION:Projekt koncepcyjny\\, termin nie jest prawdziwy.', 'END:VEVENT', 'END:VCALENDAR', ''].join('\r\n');
}
/* Najpierw cały wpisany tekst, dopiero potem same cyfry: „-600000000” to nie numer. */
function bledy(f) {
  const e = {}, w = (n) => (f[n] || '').trim(), tel = w('tel').replace(/\s+/g, ' ').replace(/ ?([.-]) ?/g, '$1');
  if (!/^\p{L}[\p{L} .'’-]*\p{L}\.?$/u.test(w('imie'))) e.imie = 'Wpisz imię.';
  if (!/^(?:\(?(?:\+|00)?48\)?[ .-]?)?[1-9](?:[ .-]?\d){8}$/.test(tel)) e.tel = 'Numer telefonu powinien mieć 9 cyfr, na przykład 600\u00a0000\u00a0000.';
  if (!/^(?=.*\p{L})(?=.*[\p{L}\d].*[\p{L}\d])[\p{L}\d][\p{L}\d .,'’/&+()!-]*$/u.test(w('model'))) e.model = 'Podaj markę i model, na przykład Skoda Octavia.';
  return e;
}
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const root = document.documentElement; root.classList.add('js');
const spokoj = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* wybór wspólny dla wszystkich stron, żyje do zamknięcia karty; auto puste, dopóki klient sam go nie wskaże */
const S = { auto: '', usl: 'korekta', dzien: '', godz: '', f: {}, zapis: null };
try { Object.assign(S, JSON.parse(sessionStorage.polysk3 || '{}')); } catch { /* brak pamięci: strona działa dalej */ }
const sluchacze = [];
const ustaw = (o) => { Object.assign(S, o); try { sessionStorage.polysk3 = JSON.stringify(S); } catch { /* jw. */ } sluchacze.forEach((f) => f()); };

/* usługa z cennika idzie z klientem do formularza */
$$('a[data-usl]').forEach((a) => a.addEventListener('click', () => ustaw({ usl: a.dataset.usl, dzien: '', godz: '', zapis: null })));

/* menu */
const gora = $('.gora'), bm = $('.menu');
if (bm) {
  const m = (o) => { gora.classList.toggle('otw', o); bm.setAttribute('aria-expanded', o); bm.textContent = o ? 'Zamknij' : 'Menu'; document.body.style.overflow = o ? 'hidden' : ''; $('main').inert = $('.dol').inert = o; };
  bm.onclick = () => m(bm.getAttribute('aria-expanded') !== 'true');
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && gora.classList.contains('otw')) { m(false); bm.focus(); } });
  matchMedia('(min-width:900px)').addEventListener('change', () => m(false));
}

/* wielkość auta: ten sam wybór w cenniku i w formularzu, ceny idą za nim */
$$('[name=auto]').forEach((i) => {
  const syn = () => { if (S.auto !== '') i.checked = +i.value === S.auto; };
  i.addEventListener('change', () => ustaw({ auto: +i.value })); sluchacze.push(syn); syn();
});
const ceny = () => $$('[data-ceny]').forEach((c) => { c.textContent = zl(+c.dataset.ceny.split('|')[S.auto || 0]); });
sluchacze.push(ceny); ceny();

/* rezerwacja */
const rez = $('.rez-f');
if (rez) {
  const NAZ = ['nd', 'pn', 'wt', 'śr', 'cz', 'pt', 'sb'], fD = (s) => new Intl.DateTimeFormat('pl-PL', { weekday: 'long', day: 'numeric', month: 'long' }).format(data(s)).replace(/(\d) /, '$1\u00a0');
  const kal = $('[data-kal]'), godz = $('[data-godz]'), potw = $('.potw'), POLA = ['imie', 'tel', 'model'];
  const blad = (n, t) => { $('#b-' + n).textContent = t || ''; const el = rez.elements[n]; if (el && el.setAttribute) { if (t) el.setAttribute('aria-invalid', 'true'); else el.removeAttribute('aria-invalid'); } };
  let fok = '', od = '';
  const rys = () => {
    const w = wizyta(D, S.usl); od = pierwszy(new Date());
    $$('[name=usl]').forEach((i) => { i.checked = i.value === S.usl; });
    $$('[data-c]').forEach((c) => { c.textContent = cena(usluga(D, c.dataset.c), S.auto); });
    $('[data-r=dzien]').textContent = w.dzien; $('[data-r=opis]').textContent = nb(w.opis); $('[type=submit]', rez).textContent = w.przycisk;
    if (S.dzien && !wazny(D, S, new Date()).dzien) { const nie = S.dzien >= od && zajety(S.dzien, w); S.dzien = S.godz = ''; blad('dzien', nb(nie ? `Ten dzień jest niedostępny: ${nie}. Wybierz inny.` : 'Ten dzień nie jest już dostępny. Wybierz inny.')); }
    const dni = okno(od), pust = (data(od).getDay() + 6) % 7;
    if (!dni.includes(fok)) fok = S.dzien || dni.find((d) => !zajety(d, w));
    $('[data-kal-m]').textContent = [...new Set([od, dni.at(-1)].map((d) => new Intl.DateTimeFormat('pl-PL', { month: 'long', year: 'numeric' }).format(data(d))))].join(', ').replace(/^./, (l) => l.toUpperCase());
    kal.innerHTML = [1, 2, 3, 4, 5, 6, 0].map((i) => `<span class="dn" aria-hidden="true">${NAZ[i]}</span>`).join('') + '<span></span>'.repeat(pust) + dni.map((d) => {
      const nie = zajety(d, w);
      return `<button type="button" class="dz" data-d="${d}" tabindex="${d === fok ? 0 : -1}" aria-pressed="${d === S.dzien}"${nie ? ' aria-disabled="true"' : ''} aria-label="${fD(d)}, ${nie || 'wolne'}">${+d.slice(8)}</button>`;
    }).join('');
    godz.hidden = !S.dzien;
    if (S.dzien) {
      const hs = godziny(S.dzien, w); if (!hs.includes(S.godz)) S.godz = '';
      $('legend', godz).textContent = fD(S.dzien).replace(/^./, (l) => l.toUpperCase());
      $('div', godz).innerHTML = hs.map((h) => `<label class="op ram"><input type="radio" name="godz" value="${h}"${h === S.godz ? ' checked' : ''}><span><b>${h}</b></span></label>`).join('');
    }
    // potwierdzenie: tylko z zapisanej kopii, nigdy z bieżącego formularza
    const z = S.zapis; potw.hidden = !z; rez.hidden = $('.rez-g').hidden = !!z;
    if (z) {
      const u = usluga(D, z.usl), t = (k, v) => { $(`[data-p=${k}]`, potw).textContent = nb(v); };
      t('co', u.wizyta === 'ogledziny' ? 'Oględziny umówione' : 'Termin zapisany'); t('kiedy', `${fD(z.dzien)}, godzina ${z.godz}`.replace(/^./, (l) => l.toUpperCase()));
      t('usl', `${u.nazwa}, ${z.f.model.trim()}, ${cena(u, z.auto)}.`); t('potw', wizyta(D, z.usl).potw);
      t('kto', `Zadzwonimy pod ${z.f.tel.replace(/\D/g, '').slice(-9).replace(/(\d{3})(?=\d)/g, '$1\u00a0')}, żeby potwierdzić termin.`);
      const f = $('[data-p-foto]'); f.src = `../img/${u.id}-1100.webp`; f.alt = u.foto; f.hidden = false;
      $('[data-ics]').href = 'data:text/calendar;charset=utf-8,' + encodeURIComponent(ics(D, z, new Date()));
    }
  };
  // formularz bywa otwarty długo: po powrocie do karty sprawdzamy, czy dzień jest nadal dostępny
  const odswiez = () => { if (!document.hidden && od !== pierwszy(new Date())) rys(); };
  document.addEventListener('visibilitychange', odswiez); addEventListener('pageshow', odswiez);
  $$('[name=usl]').forEach((i) => i.addEventListener('change', () => { blad('dzien'); blad('godz'); ustaw({ usl: i.value }); }));
  $$('[name=auto]').forEach((i) => i.addEventListener('change', () => blad('auto')));
  const wybierz = (b) => {
    if (b.getAttribute('aria-disabled')) { blad('dzien', nb(`Ten dzień jest niedostępny: ${zajety(b.dataset.d, wizyta(D, S.usl))}.`)); return; }
    fok = b.dataset.d; blad('dzien'); blad('godz'); ustaw({ dzien: fok }); $(`[data-d="${fok}"]`, kal).focus();
  };
  kal.addEventListener('click', (e) => { const b = e.target.closest('.dz'); if (b) wybierz(b); });
  kal.addEventListener('keydown', (e) => {
    const k = { ArrowRight: 1, ArrowLeft: -1, ArrowDown: 7, ArrowUp: -7 }[e.key], b = e.target.closest('.dz'); if (!k || !b) return; e.preventDefault();
    const n = $(`[data-d="${plus(b.dataset.d, k)}"]`, kal); if (n) { b.tabIndex = -1; n.tabIndex = 0; fok = n.dataset.d; n.focus(); }
  });
  godz.addEventListener('change', (e) => { blad('godz'); ustaw({ godz: e.target.value }); $('input:checked', godz).focus(); });
  POLA.forEach((n) => {
    const el = rez.elements[n]; el.value = S.f[n] || '';
    el.addEventListener('input', () => { ustaw({ f: { ...S.f, [n]: el.value } }); if (el.getAttribute('aria-invalid')) blad(n, bledy(S.f)[n]); });
    el.addEventListener('blur', () => { if (el.value) blad(n, bledy(S.f)[n]); });
  });
  const naGore = (el) => { el.focus({ preventScroll: true }); scrollTo({ top: 0, behavior: 'instant' }); };
  rez.addEventListener('submit', (e) => {
    e.preventDefault(); const b = bledy(S.f); POLA.forEach((n) => blad(n, b[n]));
    blad('auto', S.auto === '' ? 'Wybierz wielkość auta.' : '');
    const byl = S.dzien; rys(); // rys sprawdza termin z bieżącą godziną i zdejmuje nieaktualny
    if (!S.dzien && !byl) blad('dzien', 'Wybierz dzień w kalendarzu.'); blad('godz', S.dzien && !S.godz ? 'Wybierz godzinę.' : '');
    const cel = S.auto === '' ? $('[name=auto]', rez) : !S.dzien ? $('.dz[tabindex="0"]', kal) : !S.godz ? $('input', godz) : rez.elements[Object.keys(b)[0]];
    if (cel) { cel.focus(); return; }
    ustaw({ zapis: zapis(S) }); naGore(potw);
  });
  $('[data-zmien]').onclick = () => { fok = ''; ustaw({ zapis: null }); naGore($('h1')); };
  $('[data-nowa]').onclick = () => { fok = ''; ustaw({ zapis: null, dzien: '', godz: '' }); naGore($('h1')); };
  sluchacze.push(rys); rys(); $('[type=submit]', rez).disabled = false;
}

/* lampa na pierwszym ekranie */
const lam = $('.lampa');
if (lam && !spokoj && !(navigator.connection && navigator.connection.saveData) && window.Worker && HTMLCanvasElement.prototype.transferControlToOffscreen) {
  // rysuje osobny wątek, bo samo uruchomienie grafiki zatrzymywało stronę; do tego czasu widać gotowy kadr
  const start = () => { const W = new Worker('paint.js?v=61a1ef12'), cv = $('canvas', lam).transferControlToOffscreen(); W.onmessage = ({ data: d }) => { if (d.views) graj(W, d.views); }; W.postMessage({ cv }, [cv]); };
  const gdy = () => (window.requestIdleCallback ? requestIdleCallback(start, { timeout: 1500 }) : setTimeout(start, 300));
  if (document.readyState === 'complete') gdy(); else addEventListener('load', gdy);
}
function graj(W, VIEWS) {
  const cv = $('canvas', lam), po = $('#po'), M = matchMedia('(max-aspect-ratio:5/8)');
  let w, h, V, A, q = 1, cel, poz, front = po.checked ? 1.35 : -1.35, wziete = false, widac = true, t = 0, tp = 0, suma = 0, ile = 0, id = 0, koniec = false, rw, rh, czeka = 0;
  // ten sam kadr co nieruchome zdjęcie pod spodem (object-fit: cover)
  const miara = (nowe) => {
    w = lam.clientWidth; h = lam.clientHeight; const a = w / h, T = M.matches, ka = T ? 900 / 1950 : 1.6, b = VIEWS[T ? 'tall' : 'wide'], s = T ? [.58, .38] : [.6, .48];
    V = { ...b, fov: a > ka ? b.fov * ka / a : b.fov };
    A = a > ka ? [s[0], .5 + (s[1] - .5) * a / ka] : [.5 + (s[0] - .5) * ka / a, s[1]];
    if (nowe || !wziete) { cel = nad(...A); poz = [...cel]; }
    const d = Math.min(2, Math.sqrt(5.5e6 / (w * h))) * q; rw = Math.round(w * d); rh = Math.round(h * d);
  };
  const rys = () => W.postMessage({ w: rw, h: rh, lamp: poz, front, view: { ...V, cam: [V.cam[0] + (poz[0] - A[0]) * .15, V.cam[1] - (poz[1] - A[1]) * .05, V.cam[2]] } });
  const klatka = (n) => {
    id = 0; if (koniec) return; if (!widac || document.hidden) { tp = 0; return; }
    const dt = tp ? Math.min((n - tp) / 1000, .1) : .016;
    tp = n;
    if (!wziete) { t += dt; const a = Math.min(1, t / 3); cel = nad(A[0] + .13 * a * Math.sin(t * .38) * Math.min(1.4, w / h), A[1] + .035 * a * (1 - Math.cos(t * .61))); }
    const k = 1 - Math.exp(-dt * (wziete ? 10 : 4)); poz = poz.map((x, i) => x + (cel[i] - x) * k);
    const fc = po.checked ? 1.35 : -1.35; front += Math.sign(fc - front) * Math.min(Math.abs(fc - front), dt * 1.7);
    const wolna = !czeka; if (wolna) { czeka = performance.now(); rys(); }
    if (!wolna || !wziete || front !== fc || Math.hypot(poz[0] - cel[0], poz[1] - cel[1]) > .0004) ruszaj(); else tp = 0;
  };
  W.onerror = () => stop();
  W.onmessage = ({ data: d }) => {
    if (d !== 'klatka') { stop(); return; }
    suma += performance.now() - czeka; czeka = 0; cv.classList.add('gra');
    // słabsza karta: mniej pikseli, a gdy i to nie pomaga, wraca nieruchomy kadr
    if (++ile === 24) { const sr = suma / ile; ile = suma = 0; if (sr > 30) { q *= .75; if (q < .4) stop(); else miara(); } }
  };
  // podpowiedź, fokus i strzałki istnieją tylko wtedy, gdy lampa naprawdę działa
  const pod = $('[data-lampa]'), stoi = pod.textContent;
  const lampa = (o) => {
    lam.classList.toggle('zywa', o); pod.textContent = o ? 'Przesuń lampę po drzwiach i\u00a0porównaj.' : stoi;
    if (o) { lam.tabIndex = 0; lam.setAttribute('role', 'group'); lam.setAttribute('aria-label', 'Czarne drzwi auta pod lampą. Lampę przesuwasz myszą, palcem albo strzałkami.'); } else ['tabindex', 'role', 'aria-label'].forEach((a) => lam.removeAttribute(a));
  };
  function stop() { koniec = true; cancelAnimationFrame(id); id = 0; W.terminate(); cv.classList.remove('gra'); lampa(false); }
  const ruszaj = () => { if (!id && !koniec) id = requestAnimationFrame(klatka); };
  // lampa nie wchodzi pod napisy, bo światło zjadłoby tekst
  const nad = (x, y) => {
    const r = lam.getBoundingClientRect();
    $$('.hero h1, .hero-p').forEach((n) => { const b = n.getBoundingClientRect(), g = (b.top - r.top - (n.matches('h1') ? 44 : 96)) / h; if (x * w > b.left - r.left - 40 && x * w < b.right - r.left + 40 && y > g) y = g; });
    return [x, y];
  };
  const swiec = (x, y) => { cel = nad(x, y); ruszaj(); };
  const stoj = () => { wziete = true; cel = [...poz]; ruszaj(); }; // porównanie ma sens tylko w tym samym miejscu
  const wez = (e) => { if (koniec) return; const r = lam.getBoundingClientRect(); wziete = true; swiec((e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height); };
  const hero = $('.hero');
  hero.addEventListener('pointermove', (e) => { if (!e.target.closest('.lampa')) { if (!wziete) stoj(); } else if (e.pointerType === 'mouse' || e.buttons) wez(e); });
  lam.addEventListener('pointerdown', wez);
  lam.addEventListener('keydown', (e) => { const d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key]; if (!d || koniec) return; e.preventDefault(); wziete = true; swiec(...cel.map((x, i) => Math.min(.97, Math.max(.03, x + d[i] * .04)))); });
  $$('[name=lakier]').forEach((r) => r.addEventListener('change', stoj));
  new IntersectionObserver(([e]) => { widac = e.isIntersecting; if (widac) ruszaj(); }).observe(lam);
  document.addEventListener('visibilitychange', ruszaj);
  let tr; addEventListener('resize', () => { clearTimeout(tr); tr = setTimeout(() => { if (lam.clientWidth !== w || Math.abs(lam.clientHeight - h) > 1) { miara(); ruszaj(); } }, 80); });
  lampa(true);
  miara(true); ruszaj();
}
})();