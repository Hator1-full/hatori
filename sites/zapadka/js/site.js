const DANE={"u":[{"id":"opony","n":"Wymiana opon","min":60,"cena":160,"od":true,"bay":[4],"przed":"Przywieź opony, które mamy założyć."},{"id":"kola","n":"Wymiana kół","min":45,"cena":110,"od":true,"bay":[4],"przed":"Przywieź koła, które mamy założyć."},{"id":"przebita","n":"Naprawa przebitej opony","min":45,"cena":70,"bay":[4]},{"id":"geometria","n":"Geometria kół","min":60,"cena":200,"od":true,"bay":[3]},{"id":"przechowanie","n":"Przechowanie opon","cena":150,"od":true},{"id":"diagnostyka","n":"Diagnostyka komputerowa","min":60,"cena":150,"bay":[1,2]},{"id":"kontrola","n":"Kontrola hamulców i zawieszenia","min":45,"cena":120,"bay":[1,2,3]},{"id":"trasa","n":"Przegląd przed trasą","min":60,"cena":150,"bay":[1,2,3]},{"id":"zakup","n":"Kontrola auta przed zakupem","min":90,"cena":300,"bay":[1,2],"przed":"Umów się ze sprzedającym w warsztacie na tę godzinę."},{"id":"ozonowanie","n":"Ozonowanie wnętrza","min":45,"cena":120,"bay":[1,2,3]},{"id":"klimatyzacja","n":"Serwis klimatyzacji","pyt":"Serwis klimatyzacji."},{"id":"hamulce","n":"Hamulce","pyt":"Naprawa hamulców: "},{"id":"zawieszenie","n":"Zawieszenie","pyt":"Naprawa zawieszenia: "},{"id":"olej","n":"Wymiana oleju i filtrów","pyt":"Wymiana oleju i filtrów."},{"id":"rozrzad","n":"Rozrząd i sprzęgło","pyt":"Rozrząd lub sprzęgło: "},{"id":"rozruch","n":"Akumulator i rozruch","pyt":"Problem z rozruchem: "}],"felgi":{"opony":{"15":160,"16":180,"17":210,"18":240,"19":270,"20":320},"kola":{"15":110,"16":120,"17":140,"18":160,"19":180,"20":200}},"suv":20};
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
  // Jedyna lista godzin, dla strony opon i dla zapisu: prace układane jedna za drugą od początku każdego wolnego okna.
  const slots = (job, s, now, mine) => job.bay.flatMap(bay => free(s, bay, now, mine).flatMap(w => {
    const o = []; for (let t = w.s; t + job.min <= w.e; t += job.min) o.push({ d: s, bay, s: t, e: t + job.min }); return o;
  })).sort((a, b) => a.s - b.s || a.bay - b.bay);
  // Jedna godzina z adresu albo wybrana wcześniej: pasuje, gdy praca mieści się w wolnym oknie któregoś ze stanowisk dla tej usługi.
  function start(job, d, s, bay, now, mine) {
    const b = s % 15 ? 0 : job.bay.find(b => (!bay || b === bay) && free(d, b, now, mine).some(w => s >= w.s && s + job.min <= w.e)); return b ? { d, bay: b, s, e: s + job.min } : null;
  }
  function next(job, now, mine, from = now.d) { for (let i = 0; i < 45; i++) { const x = slots(job, add(from, i), now, mine)[0]; if (x) return x; } return null; }
  return { now, jest, add, diff, hm, holiday, hours, dow, busy, free, slots, start, next, easter };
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

  const job = id => DANE.u.find(u => u.id === id && u.min);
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
  const rozTxt = r => `${r.w}/${r.p} R${r.d}${r.suv ? ', SUV' : ''}`;
  // Jedna cena na całej stronie: z rozmiarem dokładna, bez rozmiaru z cennika. Felgi 13 i 14 cali kosztują tyle co 15.
  const cena = (u, r = roz) => r && DANE.felgi[u.id] ? zl(DANE.felgi[u.id][Math.max(15, r.d)] + (r.suv ? DANE.suv : 0)) : (u.od ? 'od\u00a0' : '') + zl(u.cena);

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

  const DNI = 28, wolneDni = u => Array.from({ length: DNI }, (_, i) => Plan.add(now.d, i)).filter(d => godziny(u, d).length);
  const godziny = (u, d) => Plan.slots(u, d, now, moje).filter((x, i, a) => !i || a[i - 1].s !== x.s);

  /* opony: rozmiar, cena, zapis */
  const op = $('[data-opona]');
  if (op) {
    const r = roz ? { ...roz } : { w: 205, p: 55, d: 16, suv: false }; let scena = null, u, ost, wzor = true;
    // Gotowy kadr ma na boku 205/55 R16. Przy każdym innym rozmiarze stoi ta sama opona bez napisu, dopóki nie ruszy scena 3D.
    const kadr = t => { const i = $('.op-s img', op), ma = t === '205/55 R16'; i.alt = `Czarna opona, wybrany rozmiar ${t}`; if (ma === wzor || scena) return; wzor = ma; for (const a of ['srcset', 'src']) i.setAttribute(a, i.getAttribute(a).replace(/opona(-205)?-(\d+\.webp)/g, `opona${ma ? '-205' : ''}-$2`)); };
    const f = (co, pierwszy) => {
      for (const k in R) { const e = $(`[data-n="${k}"]`); rolka(e, String(r[k]), pierwszy); for (const z of [-1, 1]) $(`[data-krok="${k}${z}"]`).disabled = !rozOk({ ...r, [k]: r[k] + z * R[k][2] }); }
      u = job($('[name=jak]:checked', op).value); r.suv = $('[name=suv]', op).checked; const x = Plan.next(u, now, moje), t = `${r.w}/${r.p} R${r.d}`; kadr(t);
      rolka($('[data-cena]'), cena(u, r)); $('[data-cena-o]').textContent = tw(`cztery koła z wyważeniem${u.id === 'opony' ? ', bez ceny opon' : ''}`);
      const o = { rozmiar: `${r.w}-${r.p}-${r.d}`, typ: r.suv ? 'suv' : null }; niesie({ usluga: u.id, ...o }); $('[data-umow]').href = adres('rezerwacja/', { usluga: u.id, ...o, d: x.d, s: x.s }); $('[data-umow-t]').textContent = `Umów wymianę ${krotko(x.d)} o\u00a0${hm(x.s)}`; $('[data-nowe]').href = adres('rezerwacja/', { wycena: 'opony', ...o });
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

  /* wspólne dla obu formularzy: sprawdzanie pól i ekran po wysłaniu */
  const spacje = v => v.trim().replace(/(?<=\d)[\s-](?=\d)/g, ''), slowoiczlon = v => /\p{L}{2}/u.test(v) && v.split(/\s+/).filter(x => /[\p{L}\d]/u.test(x)).length > 1;
  const tel = v => !/^((\+|00)48)?[1-9]\d{8}$/.test(spacje(v)) && 'Podaj 9 cyfr numeru, na przykład 600\u00a0000\u00a0000.', auto = v => !slowoiczlon(v) && 'Podaj markę i model, na przykład Skoda Octavia.', dlugi = v => v.length > 600 && 'Skróć opis do 600 znaków.';
  // Oznaczenie opony, z odstępami, małymi literami i indeksem nośności: 205/55 R16 91H, 195 65r15.
  const rozmiar = v => { const m = /^\s*(\d{3})\D{1,3}(\d\d)\s*z?r?\s*(\d\d)(?!\d)/i.exec(v); return m && +m[1] >= 125 && +m[1] <= 355 && +m[2] >= 25 && +m[2] <= 85 && +m[3] >= 12 && +m[3] <= 24; };
  const REG = {
    imie: v => (!/^\p{L}[\p{L} .'’-]*$/u.test(v.trim()) || v.match(/\p{L}/gu).length < 2) && 'Podaj imię, co najmniej dwie litery.',
    tel, tel2: tel, auto, marka: auto, uwagi: dlugi,
    opis: v => (v.match(/\p{L}/gu) || []).length < 5 || /:\s*$/.test(v) ? 'Napisz w kilku słowach, co się dzieje.' : dlugi(v),
    rok: v => (!/^\d{4}$/.test(v.trim()) || +v < 1950 || +v > +now.d.slice(0, 4) + 1) && 'Podaj rok z czterech cyfr, na przykład 2016.',
    silnik: v => v.trim().replace(/[^\p{L}\d]/gu, '').length < 3 && 'Podaj pojemność i paliwo, na przykład 2.0 diesel.',
    vin: v => !/^[A-HJ-NPR-Z\d]{17}$/i.test(v.replace(/[\s-]/g, '')) && 'VIN ma 17 znaków i nie zawiera liter I, O ani Q.',
    rozmiar: v => !rozmiar(v) && 'Podaj rozmiar z boku opony, na przykład 205/55 R16.' };
  function formularz(form, gotowy) {
    const pola = [...form.elements].filter(f => REG[f.name]), widoczne = () => pola.filter(f => f.offsetParent);
    const spr = f => { const b = REG[f.name](f.value) || ''; $(`#${f.id}-b`).textContent = b; b ? f.setAttribute('aria-invalid', 'true') : f.removeAttribute('aria-invalid'); return !b; };
    // Błąd dopisany przy wyjściu z pola przesuwa przycisk spod palca i gubi kliknięcie, więc przy wysyłaniu pola sprawdza dopiero submit.
    let wysyla = false; const b = $('[data-wyslij]', form); b.addEventListener('pointerdown', () => { wysyla = true; }); for (const k of ['pointerup', 'pointercancel']) addEventListener(k, () => { wysyla = false; });
    pola.forEach(f => { f.addEventListener('blur', () => f.value && !wysyla && spr(f)); f.addEventListener('input', () => f.hasAttribute('aria-invalid') && spr(f)); });
    form.addEventListener('submit', e => { e.preventDefault(); const zle = widoczne().filter(f => !spr(f)); zle.length ? zle[0].focus() : gotowy(); });
    b.disabled = false;
  }

  /* zapis i wycena */
  const rez = $('[data-rez]');
  if (rez) {
    const g = $('[data-gotowe]'), h1 = $('h1', rez), lead = $('[data-lead]'), wybrane = $('[data-wybrane]');
    function koniec(tytul, d, o, pod, ics) {
      $('#g-h').textContent = tw(tytul); $('[data-g-d]').textContent = tw(d); $('[data-g-o]').innerHTML = o; $('[data-pod]').textContent = tw(pod); $('[data-ics]').hidden = !ics; $('[data-glowna]').hidden = ics;
      rez.hidden = true; g.hidden = false; scrollTo(0, 0); $('#g-h').focus();
      const w = $('.winda', g), x = () => w.style.setProperty('--x', $('.pod', w).offsetHeight + 'px'); x(); addEventListener('resize', x); setTimeout(() => w.classList.add('gora-winda'), spokoj.matches ? 0 : 900);
    }

    /* zapis: usługa, dzień z godzinami, dane */
    const K = n => $(`[data-krok="${n}"]`), s = { u: null, x: null, d: null, wyb: null, k: 1 }, uw = $('[data-uwaga]'), uwaga = t => { uw.textContent = t ? tw(t) : ''; uw.hidden = !t; };
    // Termin z adresu: prawdziwa data, od dziś do 28 dni, w godzinach otwarcia, pełny kwadrans. Reszta odpada.
    const chce = q.has('d') || q.has('s') ? { d: q.get('d'), s: +q.get('s') } : null, dn = chce && Plan.jest(chce.d) && Plan.diff(now.d, chce.d) >= 0 && Plan.diff(now.d, chce.d) < DNI && Plan.hours(chce.d);
    const dobry = dn && Number.isInteger(chce.s) && chce.s % 15 === 0 && chce.s >= dn[0] && chce.s < dn[1]; let zly = chce && !dobry; if (dobry) s.wyb = chce;
    const nazwa = u => tw(u.n) + (roz && DANE.felgi[u.id] ? ', ' + rozTxt(roz) : '');
    const nag = (n, t) => { const w = $('[data-w]', K(n)); w.hidden = !t; if (t) { const b = el('button', 'link', 'Zmień'); b.type = 'button'; b.setAttribute('aria-label', n === 1 ? 'Zmień usługę' : 'Zmień termin'); b.onclick = () => { zegarek(); krok(n, true); }; w.replaceChildren(el('span', '', tw(t)), b); } };
    const pasuje = c => c && Plan.start(s.u, c.d, c.s, 0, now, moje);
    function podsum() {
      const w = !$('[data-panel=zapis]').hidden && s.u && s.k > 1; wybrane.hidden = !w; lead.hidden = !!w; if (!w) return;
      const bez = DANE.felgi[s.u.id] && !roz, l = [['Usługa', nazwa(s.u)], ...(s.x ? [['Termin', `${pelny(s.x.d)}, ${hm(s.x.s)}`]] : []), ['Cena', cena(s.u) + (bez ? `<a href="${adres('opony/', { usluga: s.u.id })}">Sprawdź cenę dla swojego rozmiaru</a>` : '')], ['Czas', `około ${dlugo(s.u.min)}`]];
      wybrane.innerHTML = l.map(([a, b]) => `<div${a === 'Cena' || a === 'Czas' ? '' : ' class="dubel"'}><dt>${a}</dt><dd>${b}</dd></div>`).join('');
    }
    function krok(n, fok) {
      s.k = n; if (n === 1) uwaga(''); if (n < 3) { if (s.x) s.d = s.x.d; s.x = null; }
      [1, 2, 3].forEach(i => { K(i).toggleAttribute('data-zrobione', i < n); K(i).toggleAttribute('data-czeka', i > n); const h = $('h2', K(i)); h.dataset.t ||= h.textContent; h.textContent = i < n ? ['', 'Usługa', 'Termin'][i] : h.dataset.t; });
      nag(1, n > 1 && nazwa(s.u)); nag(2, n > 2 && `${pelny(s.x.d)}, ${hm(s.x.s)}`); if (n === 2) terminy(); podsum();
      if (fok) { $('h2', K(n)).focus({ preventScroll: true }); const g = K(n).getBoundingClientRect(); if (g.top < 0 || g.top > innerHeight * .4) K(n).scrollIntoView({ behavior: spokoj.matches ? 'auto' : 'smooth', block: 'start' }); }
    }
    // Jeden dzień naraz, strzałki przeskakują tylko po dniach z wolną godziną. Wcześniej wybrana godzina zostaje na liście, nawet gdy lista układa się inaczej.
    function terminy() {
      const w = pasuje(s.wyb), dni = [...new Set([...wolneDni(s.u), ...(w ? [w.d] : [])])].sort(), box = $('[data-godziny]'), fok = box.contains(document.activeElement) && document.activeElement.dataset.t; if (!dni.includes(s.d)) s.d = dni.find(d => d > s.d) || dni[0];
      const i = dni.indexOf(s.d); $('[data-dzien-t]').textContent = pelny(s.d);
      $$('[data-dzien]').forEach(b => { const c = dni[i + +b.dataset.dzien]; b.disabled = !c; b.onclick = () => { uwaga(''); s.d = c; terminy(); if (b.disabled) $(`[data-dzien="${-b.dataset.dzien}"]`).focus(); }; });
      const l = godziny(s.u, s.d); if (w && w.d === s.d && !l.some(x => x.s === w.s)) l.push(w);
      box.replaceChildren(...l.sort((a, b) => a.s - b.s).map(x => { const wyb = w && x.d === w.d && x.s === w.s, b = el('button', 'godz', hm(x.s) + (wyb ? '<small>wybrana</small>' : '')); b.type = 'button'; b.dataset.t = x.d + '-' + x.s; b.setAttribute('aria-label', `${pelny(x.d)}, ${hm(x.s)}${wyb ? ', wybrana' : ''}`); if (wyb) b.setAttribute('aria-current', 'true'); b.onclick = () => termin(x); return b; }));
      if (fok) ($(`[data-t="${fok}"]`, box) || $('.godz', box))?.focus({ preventScroll: true });
    }
    const zajety = () => { s.x = s.wyb = null; krok(2, true); uwaga('Ten termin nie jest już dostępny. Wybierz inny.'); };
    function termin(x, fok = true) { zegarek(); if (!Plan.start(s.u, x.d, x.s, x.bay, now, moje)) return zajety(); uwaga(''); s.x = s.wyb = x; krok(3, fok); if (fok) $('#imie').focus({ preventScroll: true }); }
    function praca(id, fok = true) {
      zegarek(); s.u = job(id); s.x = null; $$('.praca', rez).forEach(b => b.setAttribute('aria-pressed', b.dataset.praca === id)); uwaga(''); const n = Plan.next(s.u, now, moje), x = pasuje(s.wyb); s.d = n.d;
      if (x) return termin(x, fok); // godzina wybrana wcześniej albo wzięta z adresu zostaje, jeśli pasuje do tej usługi
      if (!s.wyb && !zly) return krok(2, fok);
      const y = s.wyb && Plan.next(s.u, now, moje, s.wyb.d) || n, z = Plan.diff(now.d, y.d) < DNI ? y : n; zly = false; s.d = z.d; krok(2, fok);
      uwaga(`Ta usługa nie jest dostępna w wybranym terminie. Najbliższy wolny termin: ${pelny(z.d)}, ${hm(z.s)}.`);
    }
    $$('.praca', rez).forEach(b => b.onclick = () => praca(b.dataset.praca));
    let wizyta = null;
    formularz($('[data-form=zapis]'), () => {
      zegarek(); if (!Plan.start(s.u, s.x.d, s.x.s, s.x.bay, now, moje)) return zajety();
      wizyta = { ...s.x, n: s.u.n }; pamiec('zapadka', [...wizyty(), { u: s.u.id, d: s.x.d, bay: s.x.bay, s: s.x.s, e: s.x.e }]); moje = wizyty();
      koniec('Wizyta umówiona', `${pelny(wizyta.d)}, ${hm(wizyta.s)}`, `${nazwa(s.u)}, ${cena(s.u)}`, `${s.u.przed || ''} Zaparkuj na placu i zgłoś się do biura.`, true);
    });
    $('[data-ics]').onclick = () => {
      const x = wizyta, z = m => x.d.replace(/-/g, '') + 'T' + String(Math.floor(m / 60)).padStart(2, '0') + String(m % 60).padStart(2, '0') + '00';
      const t = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Zapadka//PL', 'BEGIN:VTIMEZONE', 'TZID:Europe/Warsaw', 'BEGIN:STANDARD', 'DTSTART:19701025T030000', 'RRULE:FREQ=YEARLY;BYMONTH=10;BYDAY=-1SU', 'TZOFFSETFROM:+0200', 'TZOFFSETTO:+0100', 'END:STANDARD', 'BEGIN:DAYLIGHT', 'DTSTART:19700329T020000', 'RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU', 'TZOFFSETFROM:+0100', 'TZOFFSETTO:+0200', 'END:DAYLIGHT', 'END:VTIMEZONE', 'BEGIN:VEVENT', `UID:${z(x.s)}-${x.bay}@zapadka.example`, `DTSTAMP:${new Date().toISOString().replace(/[-:]|\.\d+/g, '')}`, `DTSTART;TZID=Europe/Warsaw:${z(x.s)}`, `DTEND;TZID=Europe/Warsaw:${z(x.e)}`, `SUMMARY:Zapadka: ${x.n}`, 'LOCATION:Zatorze\\, Leszno', 'DESCRIPTION:Projekt koncepcyjny\\, termin przykładowy.', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
      const a = el('a'); a.href = URL.createObjectURL(new Blob([t], { type: 'text/calendar' })); a.download = 'zapadka-termin.ics'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1e3);
    };

    /* wycena: bez godziny, bo czas i cena naprawy zależą od auta; o nowe opony pytamy rozmiarem zamiast danymi auta */
    const W = $('[data-form=wycena]'), nowe = q.get('wycena') === 'opony', dane = () => { const v = $('[name=dane]:checked', W).value; $$('[data-auto]', W).forEach(e => { e.hidden = nowe || (e.dataset.auto && e.dataset.auto !== v); }); };
    W.addEventListener('change', dane); dane(); $('[data-gdy-opony]').hidden = !nowe;
    if (nowe) { $('[data-opis-l]').textContent = 'Jakich opon szukasz'; $('#opis').placeholder = 'Komplet zimowych, klasa średnia'; if (roz) $('#rozmiar').value = rozTxt(roz); } else { $('#opis').placeholder = 'Stuka z przodu, gdy jadę po nierównościach'; $('#opis').value = (q.get('wycena') === 'wymiana' ? 'Wymiana opon: ' : DANE.u.find(u => u.id === q.get('wycena'))?.pyt) || ''; }
    formularz(W, () => { const t = spacje($('#tel2').value).slice(-9).replace(/(\d{3})(?=\d)/g, '$1\u00a0'); koniec('Dziękujemy za\u00a0zapytanie', `Oddzwonimy na numer ${t} najpóźniej następnego dnia roboczego.`, nowe ? 'Podamy cenę opon i termin dostawy.' : 'Podamy cenę części i\u00a0robocizny oraz czas naprawy. Jeśli usterkę trzeba najpierw znaleźć, umówimy kontrolę.', nowe ? 'Opony zamawiamy dopiero po Twojej zgodzie na cenę.' : 'Naprawę zaczynamy dopiero po Twojej zgodzie na cenę.', false); });

    /* przełącznik na górze: ta sama strona, dwa formularze */
    function tryb(t) {
      $$('[data-tryb]').forEach(b => b.setAttribute('aria-pressed', b.dataset.tryb === t)); $$('[data-panel]').forEach(p => { p.hidden = p.dataset.panel !== t; });
      h1.textContent = t === 'zapis' ? 'Umów wizytę' : nowe ? 'Zapytaj o\u00a0cenę opon' : 'Zapytaj o\u00a0cenę naprawy'; lead.textContent = t === 'zapis' ? 'Opony, diagnostyka i\u00a0kontrola auta na wybraną godzinę.' : nowe ? 'Oddzwonimy z\u00a0ceną i\u00a0terminem dostawy.' : 'Oddzwonimy z\u00a0ceną części i\u00a0robocizny.'; podsum();
    }
    $$('[data-tryb]').forEach(b => b.onclick = () => tryb(b.dataset.tryb)); if (nowe) $('[data-tryb=wycena]').textContent = 'Zapytaj o cenę opon';
    krok(1); tryb(q.has('wycena') ? 'wycena' : 'zapis'); if (q.get('dodaj') === 'przechowanie') $('#uwagi').value = 'Proszę o przechowanie zdjętych opon.'; if (job(q.get('usluga'))) praca(q.get('usluga'), false);
    swieze.push(() => { if (!rez.hidden && s.k === 2) terminy(); });
  }

  /* Godziny w grafiku zmieniają się co kwadrans. Otwarta strona przelicza je sama, także po powrocie na kartę i przyciskiem wstecz. */
  const kwadrans = () => `${now.d} ${Math.floor(now.m / 15)} ${Math.ceil(now.m / 15)}`, licz = () => { moje = wizyty(); swieze.forEach(f => f()); }; let byl = kwadrans(); licz();
  const tik = () => { zegarek(); if (kwadrans() !== byl) { byl = kwadrans(); licz(); } }; setInterval(tik, 5e3); document.addEventListener('visibilitychange', tik);
  addEventListener('pageshow', e => { if (e.persisted) { zegarek(); licz(); } });
})();
