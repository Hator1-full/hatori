import * as C from './core.js?9f911e2f';
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const AUTA = JSON.parse($('#auta').textContent), ID = Object.keys(AUTA), ROOT = document.documentElement.dataset.root;
const spokojnie = matchMedia('(prefers-reduced-motion: reduce)');
const txt = (el, t) => { if (el && el.textContent !== t) el.textContent = t; };
/** tylko całe liczby bez znaku: „-500” i „12,5” to błąd, a nie 500 i 125 */
const liczba = (v, max) => { const s = String(v).trim(); return /^\d{1,4}$/.test(s) && +s <= max ? +s : NaN; };

/* ---------- stan: jeden na całą stronę, żyje w karcie przeglądarki ---------- */
const PUSTY = { auto: 'gt3', a: '', b: '', chce: 1, miejsce: 'salon', godz: 12, adres: '', imie: '', tel: '', mail: '', uwagi: '', wiek: '', rodo: false, rez: null };
let stan = { ...PUSTY };
try { stan = { ...PUSTY, ...JSON.parse(sessionStorage.getItem('oktan') || '{}') }; } catch { /* zepsuty zapis = pusty stan */ }
const zapisz = o => { Object.assign(stan, o); try { sessionStorage.setItem('oktan', JSON.stringify(stan)); } catch { /* tryb prywatny */ } };
const wymog = () => AUTA[stan.auto].wiek + '/' + AUTA[stan.auto].prawko;
const porzadek = () => {
  if (!AUTA[stan.auto]) stan.auto = 'gt3';
  const a = C.parse(stan.a), b = C.parse(stan.b);
  if (stan.a && (!a || (stan.b && (!b || b <= a)) || !C.wolneOd(stan.auto, a, b || C.plus(a, 1)))) Object.assign(stan, { a: '', b: '', chce: 1 }); // sam odbiór bez zwrotu zostaje: termin jest w trakcie wyboru
  if (!stan.a) stan.b = '';
  if (stan.wiek !== wymog()) stan.wiek = ''; // zgoda dotyczy konkretnego wieku i stażu
  if (!['salon', 'lotnisko', 'adres'].includes(stan.miejsce)) stan.miejsce = 'salon';
  stan.chce = Math.min(60, Math.max(1, Math.round(stan.chce) || 1));
  stan.godz = stan.godz >= 6 && stan.godz <= 22 ? Math.round(stan.godz) : 12;
};
const q = new URLSearchParams(location.search);
if ([...q].length) {
  if (AUTA[q.get('auto')]) stan.auto = q.get('auto');
  // wejście z policzoną ceną: czego nie ma w linku, wraca do domyślnych, żeby kwota się nie zmieniła
  if (q.has('doby') || q.has('od')) Object.assign(stan, { a: q.get('od') || '', b: q.get('do') || '', chce: liczba(q.get('doby'), 60) || 1, miejsce: q.get('miejsce') || 'salon', godz: +q.get('godz') || 12 });
  history.replaceState(null, '', location.pathname + location.hash);
}
porzadek(); if (stan.b) stan.chce = C.diff(C.parse(stan.a), C.parse(stan.b)); zapisz({});
const zlyTermin = q.has('od') && !stan.a;
const noce = () => stan.b ? C.diff(C.parse(stan.a), C.parse(stan.b)) : 0;
const okres = () => `Od ${C.dzien(C.parse(stan.a), false)} do ${C.dzien(C.parse(stan.b), false)}`;
/** jeden rachunek dla strony auta i rezerwacji; bez dnia zwrotu nie ma sumy, jest tylko cena za dobę */
const rach = () => stan.b ? C.rachunek(AUTA[stan.auto], { n: noce(), miejsce: stan.miejsce, pozaGodz: C.poza(C.parse(stan.a), stan.godz) }) : null;
const rabat = A => `od 3 dób ${C.zl(C.stawka(A.cena, 3))}, od 7 dób ${C.zl(C.stawka(A.cena, 7))}`;
addEventListener('pageshow', e => { if (e.persisted) location.reload(); }); // strona z pamięci „wstecz” ma stary stan i nadpisałaby nowszy

/* ---------- menu ---------- */
const mb = $('.menu'), sz = $('#szuflada');
if (mb) {
  const przelacz = o => { sz.hidden = !o; mb.setAttribute('aria-expanded', o); txt(mb.firstChild, o ? 'Zamknij' : 'Menu'); document.documentElement.classList.toggle('stop', o); $('#tresc').inert = o; $('.stopka').inert = o; };
  mb.addEventListener('click', () => przelacz(sz.hidden));
  sz.addEventListener('click', e => { if (e.target.closest('a')) przelacz(false); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && !sz.hidden) { przelacz(false); mb.focus(); } });
  matchMedia('(min-width:700px)').addEventListener('change', () => przelacz(false));
}

/* ---------- dolny pasek na telefonie: tylko wtedy, gdy ceny nie ma już na ekranie ---------- */
const pasek = (el, bloki) => {
  if (!el) return; const w = new Set();
  const o = new IntersectionObserver(E => { E.forEach(e => w[e.isIntersecting ? 'add' : 'delete'](e.target)); el.classList.toggle('widac', !w.size); });
  $$(bloki).forEach(x => o.observe(x));
};
pasek($('.dok'), '.wstep .btn,.stawki,.wynik,.dalej,.stopka'); pasek($('.pasek'), '#p-adres,#s-kierowca,#s-uwagi,.zaplata,.kwit,.gotowe,.stopka'); // przy polach do wpisywania paska nie ma, żeby nie zasłaniał błędów

/* ---------- najbliższy wolny dzień ---------- */
$$('[data-wolny]').forEach(el => {
  const d = C.pierwszy(el.dataset.wolny); if (!d) return; txt(el, C.krotko(d));
  if (C.doplata(d)) { const s = document.createElement('small'); s.textContent = `, odbiór +${C.zl(C.POZA)}`; el.append(s); }
});

/* ---------- scena ---------- */
const scena = $('#scena');
if (scena) {
  const okno = $('.okno', scena), slajdy = $$('.slajd', scena), N = slajdy.length, linki = $$('.wybor nav a', scena), ruszt = $('.wybor nav', scena);
  const rezerw = $$('.gora a, .szuflada a, .stopka a').filter(a => /rezerwacja\/$/.test(a.pathname));
  const nr = id => slajdy.findIndex(s => s.id === id), wrap = i => (i + N) % N;
  let akt = Math.max(0, slajdy.findIndex(s => s.classList.contains('on'))), ruch = null; const pierwsze = akt;

  // sąsiednie auta wczytują się dopiero, gdy pierwsze już stoi
  const pomalowane = new Set();
  const wczytaj = i => $$('img', slajdy[i]).forEach(m => { m.loading = 'eager'; });
  const gotowy = i => { wczytaj(i); return Promise.race([Promise.all($$('img', slajdy[i]).map(m => m.decode().catch(() => { }))), new Promise(r => setTimeout(r, 1200))]); };
  const zapas = () => { if (!navigator.connection?.saveData) (window.requestIdleCallback || setTimeout)(async () => {
    // sąsiad maluje się raz pod spodem, żeby pierwsze przejście nie czekało na kartę graficzną
    for (const i of [wrap(akt + 1), wrap(akt - 1)]) { await gotowy(i); if (ruch || i === akt || pomalowane.has(i)) continue; pomalowane.add(i); const s = slajdy[i]; s.inert = true; s.classList.add('zaraz'); await new Promise(r => setTimeout(r, 120)); s.classList.remove('zaraz'); s.inert = false; }
  }); };

  /** p 0..1: nowe auto odsłania się od strony, w którą jedziesz; litery jadą szybciej niż zdjęcie, więc przesuwają się za autem */
  const rysuj = (z, na, d, p) => {
    const w = 1 - p, f = (el, x, n) => { $$('.kadr', el).forEach(k => k.style.translate = `${x}% 0`); $('.nazwa', el).style.translate = `${n}cqw 0`; };
    slajdy[na].style.clipPath = d > 0 ? `inset(0 0 0 ${w * 100}%)` : `inset(0 ${w * 100}% 0 0)`;
    f(slajdy[na], d * w * 16, d * w * 52); f(slajdy[z], -d * p * 12, -d * p * 34);
  };
  const czysc = i => { const s = slajdy[i]; s.classList.remove('idzie'); s.style.clipPath = ''; $$('.kadr,.nazwa', s).forEach(k => k.style.translate = ''); };
  const opis = (i, glos = true) => {
    const id = slajdy[i].id;
    $$('.info', scena).forEach(x => x.classList.toggle('on', x.dataset.i === id));
    linki.forEach((a, j) => { if (j === i) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
    rezerw.forEach(a => { a.search = '?auto=' + id; });
    const l = linki[i]; if (ruszt.scrollWidth > ruszt.clientWidth + 4) ruszt.scrollTo({ left: l.offsetLeft, behavior: spokojnie.matches ? 'auto' : 'smooth' });
    if (glos) txt($('#glos'), `${AUTA[id].marka} ${AUTA[id].model}, ${C.zl(AUTA[id].cena)} za dobę`);
  };
  const koniec = (z, na) => {
    ruch = null; czysc(z); czysc(na); slajdy[z].classList.toggle('on', z === na); slajdy[na].classList.add('on');
    akt = na; zapas(); zapisz({ auto: slajdy[na].id }); document.dispatchEvent(new Event('oktan:auto'));
  };
  const jedz = (z, na, d, p0, cel, wolno) => {
    let t0 = 0, n = wolno ? 4 : 0; const T = wolno ? 420 : 900, r = ruch = { z, na, d, stop: () => { cancelAnimationFrame(r.id); koniec(z, cel ? na : z); if (!cel) czysc(na), slajdy[na].classList.remove('on'); } };
    const e = wolno ? t => 1 - (1 - t) ** 3 : t => t < .5 ? 8 * t ** 4 : 1 - (-2 * t + 2) ** 4 / 2;
    const krok = t => { if (n++ < 4 || !t0) t0 = t; /* kilka klatek na wczytanie zdjęcia do karty, dopiero potem ruch */ const k = Math.min(1, (t - t0) / T); rysuj(z, na, d, p0 + (cel - p0) * e(k)); if (k < 1) r.id = requestAnimationFrame(krok); else r.stop(); };
    r.id = requestAnimationFrame(krok);
  };
  let bilet = 0;
  const idz = async (na, d, adres = 'replace') => {
    if (ruch) ruch.stop();
    if (na < 0) return;
    if (na === akt) { ++bilet; return opis(akt, false); } // powrót, zanim tamto auto się wczytało
    d ||= na > akt ? 1 : -1; const z = akt, moj = ++bilet;
    if (adres) history[adres + 'State'](null, '', '#' + slajdy[na].id);
    opis(na);
    await gotowy(na); if (moj !== bilet) return;
    if (spokojnie.matches || document.hidden || okno.getBoundingClientRect().bottom < 0) return koniec(z, na);
    slajdy[na].classList.add('idzie'); rysuj(z, na, d, .001); jedz(z, na, d, 0, 1, false);
  };

  linki.forEach((a, i) => a.addEventListener('click', e => { if (e.metaKey || e.ctrlKey) return; e.preventDefault(); idz(i, 0, 'push'); }));
  $$('.strz', scena).forEach(b => b.addEventListener('click', () => { const k = +b.dataset.krok; idz(wrap(akt + k), k); }));
  const zAdresu = () => { const i = nr(location.hash.slice(1)); idz(i < 0 ? pierwsze : i, 0, ''); };
  addEventListener('popstate', zAdresu); addEventListener('hashchange', zAdresu);
  addEventListener('keydown', e => {
    if (e.altKey || e.ctrlKey || e.metaKey || !['ArrowLeft', 'ArrowRight'].includes(e.key) || e.target.closest('input,select,textarea,summary') || scrollY > innerHeight * .7 || !sz.hidden) return;
    e.preventDefault(); const k = e.key === 'ArrowRight' ? 1 : -1; idz(wrap(akt + k), k);
  });

  /* przeciąganie palcem i myszą */
  document.addEventListener('oktan:wybor', () => idz(nr(stan.auto))); // auto wybrane w cenniku niżej
  let c = null;
  okno.addEventListener('pointerdown', e => { if (e.button || !e.isPrimary) return; if (ruch) ruch.stop(); c = { x: e.clientX, y: e.clientY, t: e.timeStamp, id: e.pointerId, d: 0, na: -1, dx: 0 }; });
  okno.addEventListener('pointermove', e => {
    if (!c || e.pointerId !== c.id) return; c.dx = e.clientX - c.x;
    if (!c.on) { if (Math.abs(c.dx) < 8 || Math.abs(c.dx) < Math.abs(e.clientY - c.y)) return; c.on = true; ++bilet; okno.setPointerCapture(c.id); okno.classList.add('ciag'); }
    const d = c.dx < 0 ? 1 : -1;
    if (d !== c.d) { if (c.na >= 0) czysc(c.na); c.d = d; c.na = wrap(akt + d); wczytaj(c.na); slajdy[c.na].classList.add('idzie'); }
    rysuj(akt, c.na, d, Math.min(1, Math.abs(c.dx) / okno.clientWidth));
  });
  const pusc = e => {
    if (!c || e.pointerId !== c.id) return; const k = c; c = null; okno.classList.remove('ciag'); if (!k.on) return;
    const cicho = x => { x.preventDefault(); x.stopPropagation(); }; addEventListener('click', cicho, true); setTimeout(() => removeEventListener('click', cicho, true), 60);
    const p = Math.min(1, Math.abs(k.dx) / okno.clientWidth), v = Math.abs(k.dx) / Math.max(1, e.timeStamp - k.t), cel = e.type === 'pointerup' && (p > .22 || (v > .45 && p > .04)) ? 1 : 0;
    if (cel) { history.replaceState(null, '', '#' + slajdy[k.na].id); opis(k.na); }
    if (spokojnie.matches) { czysc(akt); czysc(k.na); return cel && koniec(akt, k.na); }
    jedz(akt, k.na, k.d, p, cel, true);
  };
  okno.addEventListener('pointerup', pusc); okno.addEventListener('pointercancel', pusc);
  okno.addEventListener('dragstart', e => e.preventDefault());

  opis(akt, false); zapisz({ auto: slajdy[akt].id }); if (document.readyState === 'complete') zapas(); else addEventListener('load', zapas);
}

/* ---------- rachunek ---------- */
function pozycje(dl, r) {
  dl.replaceChildren(...r.pozycje.map(p => {
    const d = document.createElement('div'), t = document.createElement('dt'), s = document.createElement('small'), k = document.createElement('dd');
    t.textContent = p.co; s.textContent = p.jak; t.append(s); k.textContent = C.zl(p.ile); d.append(t, k); return d;
  }));
}

/* ---------- kalendarz ---------- */
function kalendarz(el, { auto, zmiana }) {
  const M = ['styczeń', 'luty', 'marzec', 'kwiecień', 'maj', 'czerwiec', 'lipiec', 'sierpień', 'wrzesień', 'październik', 'listopad', 'grudzień'];
  const strz = d => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`;
  el.innerHTML = `<div class="kal-gora"><button type="button" aria-label="Poprzedni miesiąc">${strz('M15 4 7 12l8 8')}</button><p aria-live="polite"></p><button type="button" aria-label="Następny miesiąc">${strz('m9 4 8 8-8 8')}</button></div><div class="miesiace"></div><p class="legenda"><span>12 wolny</span><span><s>12</s> zajęty</span></p>`;
  const [wst, nast] = $$('.kal-gora button', el), msg = $('.kal-gora p', el), box = $('.miesiace', el), T = C.today(), kon = C.plus(T, 180);
  const m0 = new Date(T.getFullYear(), T.getMonth(), 1), poczatek = C.parse(stan.a) || C.pierwszy(auto()) || T;
  let widok = new Date(poczatek.getFullYear(), poczatek.getMonth(), 1), fokus = null, ile2 = null;
  const kom = t => txt(msg, t), dwa = () => getComputedStyle($$('.mies', box)[1] || box).display !== 'none';
  const zdanie = () => stan.b ? `${okres()}, ${C.doby(noce())}` : stan.a ? `Odbiór: ${C.dzien(C.parse(stan.a))}. Zaznacz dzień zwrotu.` : 'Zaznacz dzień odbioru.';
  const rysuj = () => {
    const a = C.parse(stan.a), b = C.parse(stan.b), id = auto(); box.replaceChildren();
    for (let m = 0; m < 2; m++) {
      const p = new Date(widok.getFullYear(), widok.getMonth() + m, 1), mies = document.createElement('div'); mies.className = 'mies';
      const ile = new Date(p.getFullYear(), p.getMonth() + 1, 0).getDate(); let h = '';
      for (let i = 1; i <= ile; i++) {
        const d = new Date(p.getFullYear(), p.getMonth(), i), w = C.wolny(id, d), zaj = !w && d > T, k = [];
        if (zaj) k.push('z'); if (a && +d === +a) k.push('a'); if (b && +d === +b) k.push('b'); if (a && d > a && d < b) k.push('w');
        h += `<button type="button" class="d ${k.join(' ')}" data-d="${C.iso(d)}" tabindex="-1"${w ? '' : ' aria-disabled="true"'}${k.some(x => 'abw'.includes(x)) ? ' aria-pressed="true"' : ''} aria-label="${C.dzien(d)}, ${w ? 'wolny' : zaj ? 'zajęty' : 'niedostępny'}"${i === 1 ? ` style="grid-column-start:${(p.getDay() + 6) % 7 + 1}"` : ''}>${i}</button>`;
      }
      mies.innerHTML = `<p class="mies-n">${M[p.getMonth()]} ${p.getFullYear()}</p><div class="dni">${['pn', 'wt', 'śr', 'cz', 'pt', 'sb', 'nd'].map(x => `<i aria-hidden="true">${x}</i>`).join('')}${h}</div>`; box.append(mies);
    }
    ile2 = dwa(); const W = $$('.mies', box).slice(0, ile2 ? 2 : 1), szukaj = s => W.map(m => $(s, m)).find(Boolean); // fokus tylko w miesiącu, który widać
    ((fokus && szukaj(`[data-d="${fokus}"]`)) || szukaj('.d.a') || szukaj('.d:not([aria-disabled])') || szukaj('.d')).tabIndex = 0;
    wst.disabled = widok <= m0; nast.disabled = new Date(widok.getFullYear(), widok.getMonth() + (ile2 ? 2 : 1), 1) > kon;
  };
  const przesun = n => { widok = new Date(widok.getFullYear(), widok.getMonth() + n, 1); fokus = null; rysuj(); };
  wst.addEventListener('click', () => przesun(-1)); nast.addEventListener('click', () => przesun(1));
  box.addEventListener('click', e => {
    const t = e.target.closest('.d'); if (!t) return; const d = C.parse(t.dataset.d), id = auto(), a = C.parse(stan.a); let info = '';
    fokus = t.dataset.d;
    if (a && !stan.b && d > a) { // drugi klik: dopiero wolny zwrot zatwierdza termin
      if (C.wolneOd(id, a, d)) zapisz({ b: C.iso(d), chce: C.diff(a, d) });
      else info = 'Po drodze jest zajęty dzień. Wybierz wcześniejszy zwrot.';
    } else if (t.getAttribute('aria-disabled')) info = d > T ? 'Tego dnia auto jest zajęte.' : 'Najwcześniej wydajemy auto jutro.';
    else if (!C.wolny(id, C.plus(d, 1))) info = 'Dzień później auto jest zajęte. Wybierz wcześniejszy odbiór.';
    else zapisz({ a: C.iso(d), b: '', chce: 1 });
    rysuj(); $(`[data-d="${fokus}"]`, box)?.focus({ preventScroll: true }); kom(info || zdanie()); zmiana();
  });
  box.addEventListener('keydown', e => {
    const t = e.target.closest('.d'), k = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -7, ArrowDown: 7 }[e.key]; if (!t || !(k || /^(Page|Home|End)/.test(e.key))) return; e.preventDefault(); e.stopPropagation();
    let d = C.parse(t.dataset.d); const tyg = (d.getDay() + 6) % 7;
    d = k ? C.plus(d, k) : e.key === 'Home' ? C.plus(d, -tyg) : e.key === 'End' ? C.plus(d, 6 - tyg) : new Date(d.getFullYear(), d.getMonth() + (e.key === 'PageDown' ? 1 : -1), Math.min(d.getDate(), 28));
    if (d < m0 || d > kon) return; fokus = C.iso(d);
    const ost = new Date(widok.getFullYear(), widok.getMonth() + (dwa() ? 2 : 1), 1);
    if (d < widok) widok = new Date(d.getFullYear(), d.getMonth(), 1); else if (d >= ost) widok = new Date(d.getFullYear(), d.getMonth() - (dwa() ? 1 : 0), 1);
    rysuj(); $(`[data-d="${fokus}"]`, box).focus();
  });
  rysuj(); kom(zdanie());
  new ResizeObserver(() => { if (dwa() !== ile2) rysuj(); }).observe(el);
  return { odswiez(info) { fokus = null; const a = C.parse(stan.a); if (a && (a < widok || a >= new Date(widok.getFullYear(), widok.getMonth() + (dwa() ? 2 : 1), 1))) widok = new Date(a.getFullYear(), a.getMonth(), 1); rysuj(); kom(info || zdanie()); } };
}

/* ---------- cennik na stronie głównej i wolne dni na stronie auta: ten sam blok ceny ---------- */
const tIdz = $('#t-idz');
if (tIdz) {
  const sel = $('#t-auto'), ile = $$('input[name=ile]'), box = $('[data-kal]'); let kal = null;
  if (!sel) { stan.auto = new URL(tIdz.href).searchParams.get('auto'); porzadek(); zapisz({}); }
  const daty = () => !ile.length || ile.find(x => x.checked).value === 'daty'; // na stronie auta są tylko daty
  const pokaz = () => {
    const A = AUTA[stan.auto], d = daty(), t = d ? null : C.termin(stan.auto, +ile.find(x => x.checked).value), n = d ? noce() : +ile.find(x => x.checked).value;
    const r = d ? rach() : C.rachunek(A, { n, pozaGodz: !!t && !!C.doplata(t[0]) }), w = (r?.pozycje.slice(1) ?? []).filter(p => p.ile).map(p => `${p.co[0].toLowerCase() + p.co.slice(1)} ${C.zl(p.ile)}`);
    const bez = t && C.doplata(t[0]) ? C.termin(stan.auto, n, true) : null;
    txt($('#t-opis'), !d ? (t ? `Najbliższy wolny termin: od ${C.dzien(t[0], false)} do ${C.dzien(t[1], false)}.${bez ? ` Bez dopłaty od ${C.dzien(bez[0], false)}.` : ''}` : 'Na tyle dób auto nie jest teraz wolne. Wybierz krótszy wynajem albo zadzwoń.') : stan.b ? `Odbiór: ${C.dzien(C.parse(stan.a))}, zwrot: ${C.dzien(C.parse(stan.b))}.` : stan.a ? `Odbiór: ${C.dzien(C.parse(stan.a))}. Zaznacz jeszcze dzień zwrotu.` : 'Zaznacz dzień odbioru i dzień zwrotu.');
    txt($('#t-suma'), C.zl(r ? r.suma : A.cena)); txt($('#t-jak'), r ? `za ${n === 1 ? 'jedną dobę' : `${C.doby(n)}, czyli ${C.zl(r.stawka)} za dobę`}${w.length ? `. W tym ${w.join(', ')}` : ''}` : `za dobę, ${rabat(A)}`);
    txt($('#t-kaucja'), `${C.zl(A.kaucja)}, zwracana po oględzinach auta`); txt($('#t-km'), C.limitKm(A));
    if (sel) { sel.value = stan.auto; txt(tIdz, d && stan.b ? 'Zarezerwuj' : 'Wybierz termin'); }
    tIdz.setAttribute('aria-disabled', d && !!stan.a && !stan.b);
    tIdz.href = `${ROOT}rezerwacja/?auto=${stan.auto}` + (!d ? `&doby=${n}` : stan.b ? `&od=${stan.a}&do=${stan.b}&miejsce=${stan.miejsce}&godz=${stan.godz}` : '');
  };
  const daj = info => { if (daty()) { if (kal) kal.odswiez(info); else { box.hidden = false; kal = kalendarz(box, { auto: () => stan.auto, zmiana: pokaz }); } } box.hidden = !daty(); pokaz(); };
  const auto = () => { const byl = stan.a; porzadek(); zapisz({}); daj(byl && !stan.a ? 'Tamten termin jest przy tym aucie zajęty. Zaznacz nowy.' : ''); };
  tIdz.addEventListener('click', e => { if (daty() && stan.a && !stan.b) { e.preventDefault(); $('.d[tabindex="0"]').focus(); } });
  ile.forEach(x => x.addEventListener('change', () => daj()));
  sel?.addEventListener('change', () => { zapisz({ auto: sel.value }); auto(); document.dispatchEvent(new Event('oktan:wybor')); });
  document.addEventListener('oktan:auto', auto); daj();
}

/* ---------- rezerwacja ---------- */
const form = $('#form');
if (form) {
  const f = form.elements, rez = $('#rez'), got = $('#gotowe');
  if (!stan.a) { const s = C.termin(stan.auto, stan.chce); if (s) zapisz({ a: C.iso(s[0]), b: C.iso(s[1]) }); }
  const GDZIE = { salon: 'u nas przy Racławickiej', lotnisko: 'na Lotnisku Chopina', adres: 'pod twoim adresem' };
  const kwit = (p, r, A) => { pozycje($(`#${p}-poz`), r ?? { pozycje: [{ co: 'Wynajem za dobę', jak: rabat(A), ile: A.cena }] }); $(`#${p}-suma`).parentElement.hidden = !r; if (r) txt($(`#${p}-suma`), C.zl(r.suma)); txt($(`#${p}-kaucja`), `Do tego kaucja ${C.zl(A.kaucja)}. ${C.KAUCJA}`); txt($(`#${p}-km`), `${C.limitKm(A)}. Rozliczamy je przy zwrocie.`); };
  const godziny = () => {
    const a = C.parse(stan.a) || C.plus(C.today(), 1), g = C.godziny(a), w = [], p = [];
    for (let h = 6; h <= 22; h++) (C.poza(a, h) ? p : w).push(`<option value="${h}">${h}:00</option>`);
    f.godz.innerHTML = (w.length ? `<optgroup label="W godzinach pracy">${w.join('')}</optgroup>` : '') + `<optgroup label="Poza godzinami, +${C.zl(C.POZA)}">${p.join('')}</optgroup>`;
    f.godz.value = stan.godz;
    txt($('#h-godz'), `${C.dzien(a)[0].toUpperCase() + C.dzien(a).slice(1)}: ${g ? `otwarte od ${g[0]}:00 do ${g[1]}:00` : `zamknięte, odbiór po umówieniu z dopłatą ${C.zl(C.POZA)}`}.`);
  };
  const licz = () => {
    const A = AUTA[stan.auto], r = rach(), b = C.parse(stan.b); kwit('k', r, A);
    txt($('#w-auto'), A.lista); txt($('#w-cena'), `${C.zl(A.cena)} za dobę`); $$('[data-auto]', form).forEach(x => { x.parentElement.hidden = x.dataset.auto === stan.auto; });
    txt($('#h-zwrot'), b ? `Zwrot: ${C.dzien(b)} do ${stan.godz}:00. ${C.zwrot(b, stan.godz)}` : '');
    const src = `${ROOT}img/${stan.auto}-d-1600.webp`; if (!$('#k-foto').src.endsWith(src.split('/').pop())) $('#k-foto').src = src;
    txt($('#k-auto'), A.model); txt($('#k-termin'), stan.b ? `${okres()}, odbiór o ${stan.godz}:00 ${GDZIE[stan.miejsce]}` : stan.a ? `Odbiór: ${C.dzien(C.parse(stan.a))}, zaznacz dzień zwrotu` : 'Wybierz termin w kalendarzu');
    txt($('#z-kaucja'), C.zl(A.kaucja)); txt($('#p-kaucja'), `i kaucja ${C.zl(A.kaucja)}`);
    txt($('#b-suma'), r ? ` za ${C.zl(r.suma)}` : ''); txt($('#p-opis'), r ? 'Razem' : 'Za dobę'); txt($('#p-suma'), C.zl(r ? r.suma : A.cena));
    txt($('#lot-c'), noce() >= 3 ? 'bez dopłaty, bo bierzesz auto na co najmniej 3 doby' : `${C.zl(C.DOWOZ)}, od 3 dób bez dopłaty`);
    txt($('#t-wiek'), `Mam skończone ${A.wiek} lat i prawo jazdy od co najmniej ${A.prawko} lat.`); $('#p-adres').hidden = stan.miejsce !== 'adres';
  };
  const wpisz = () => { ['adres', 'imie', 'tel', 'mail', 'uwagi'].forEach(k => f[k].value = stan[k]); f.wiek.checked = !!stan.wiek; f.rodo.checked = stan.rodo; f.auto.value = stan.auto; f.miejsce.value = stan.miejsce; godziny(); licz(); };
  const kal = kalendarz($('[data-kal]', form), { auto: () => stan.auto, zmiana: () => { blad('termin', ''); godziny(); licz(); } });

  const blad = (k, t) => { txt($('#e-' + k), t); const p = f[k]; if (p && p.setAttribute) { if (t) p.setAttribute('aria-invalid', 'true'); else p.removeAttribute('aria-invalid'); } return !t; };
  const REG = {
    adres: v => stan.miejsce !== 'adres' || C.POLA.adres(v) ? '' : 'Wpisz ulicę i numer budynku, na przykład Puławska 12.',
    imie: v => C.POLA.imie(v) ? '' : 'Wpisz imię i nazwisko, tak jak w prawie jazdy.',
    tel: v => C.POLA.tel(v) ? '' : 'Podaj 9 cyfr albo numer z kierunkowym, na przykład +49.',
    mail: v => C.POLA.mail(v) ? '' : 'Sprawdź adres, powinien wyglądać jak imie@poczta.pl.',
  };
  let wcisniety = false; addEventListener('pointerdown', () => { wcisniety = true; }, true); for (const z of ['pointerup', 'pointercancel']) addEventListener(z, () => { wcisniety = false; }, true); // błąd pojawia się dopiero po puszczeniu, żeby przycisk nie uciekł spod palca
  const sprawdz = k => blad(k, REG[k](f[k].value));
  Object.keys(REG).forEach(k => {
    f[k].addEventListener('input', () => { zapisz({ [k]: f[k].value }); if (f[k].getAttribute('aria-invalid')) sprawdz(k); });
    f[k].addEventListener('blur', () => { const s = () => { if (f[k].value) sprawdz(k); }; if (wcisniety) addEventListener('pointerup', () => setTimeout(s), { once: true }); else s(); });
  });
  f.uwagi.addEventListener('input', () => zapisz({ uwagi: f.uwagi.value }));
  const lista = $('#w-lista'), zmien = $('#w-zmien'), rozwin = o => { lista.hidden = !o; zmien.setAttribute('aria-expanded', o); };
  zmien.addEventListener('click', () => rozwin(lista.hidden));
  $$('[data-auto]', lista).forEach(x => x.addEventListener('click', () => {
    const id = x.dataset.auto, n = noce() || stan.chce, a = C.parse(stan.a); let info = ''; zapisz({ auto: id });
    if (!a || !C.wolneOd(id, a, C.parse(stan.b) || C.plus(a, 1))) {
      const s = C.termin(id, n); zapisz(s ? { a: C.iso(s[0]), b: C.iso(s[1]) } : { a: '', b: '' });
      if (a) info = s ? `Tamten termin jest zajęty. Pierwszy wolny: ${C.dzien(s[0])}, ${C.doby(n)}${C.doplata(s[0]) ? `, odbiór z dopłatą ${C.zl(C.POZA)}` : ''}.` : 'Na tyle dób to auto nie jest teraz wolne. Zaznacz krótszy termin.';
    }
    porzadek(); zapisz({}); f.auto.value = id; f.wiek.checked = !!stan.wiek; kal.odswiez(info); godziny(); licz(); rozwin(false); zmien.focus();
  }));
  $$('[name=miejsce]', form).forEach(r => r.addEventListener('change', () => { zapisz({ miejsce: r.value }); blad('adres', ''); licz(); }));
  f.godz.addEventListener('change', () => { zapisz({ godz: +f.godz.value }); licz(); });
  ['wiek', 'rodo'].forEach(k => f[k].addEventListener('change', () => { zapisz({ [k]: k === 'wiek' ? (f.wiek.checked ? wymog() : '') : f.rodo.checked }); if (f[k].checked) blad(k, ''); }));

  form.addEventListener('submit', e => {
    e.preventDefault(); const byl = stan.a; porzadek(); if (byl && !stan.a) kal.odswiez('Tego terminu nie da się już wybrać.'); const zle = [];
    if (!blad('termin', stan.b ? '' : stan.a ? 'Zaznacz w kalendarzu dzień zwrotu.' : 'Zaznacz w kalendarzu dzień odbioru i zwrotu.')) zle.push($('.d[tabindex="0"]', form));
    Object.keys(REG).forEach(k => { if (!sprawdz(k)) zle.push(f[k]); });
    if (!blad('wiek', f.wiek.checked ? '' : 'Bez tego nie możemy wydać auta.')) zle.push(f.wiek);
    if (!blad('rodo', f.rodo.checked ? '' : 'Potrzebujemy zgody, żeby odpowiedzieć na rezerwację.')) zle.push(f.rodo);
    txt($('#e-form'), zle.length ? (zle.length === 1 ? 'Popraw jedno pole zaznaczone na czerwono.' : `Popraw zaznaczone pola: ${zle.length}.`) : '');
    if (zle.length) { zle[0].focus({ preventScroll: true }); zle[0].closest('.pole,.zgoda,fieldset').scrollIntoView({ block: 'center', behavior: spokojnie.matches ? 'auto' : 'smooth' }); return; }
    const { rez, ...kopia } = stan; // migawka: późniejsze zmiany w formularzu jej nie ruszają
    zapisz({ rez: { ...kopia, rachunek: rach() } }); history.pushState(null, '', '#potwierdzenie'); widok();
  });

  const widok = () => {
    const tak = location.hash === '#potwierdzenie' && !!stan.rez; rez.hidden = tak; rez.style.display = tak ? 'none' : ''; got.hidden = !tak;
    if (!tak) { if (location.hash === '#potwierdzenie') history.replaceState(null, '', location.pathname); wpisz(); return; }
    const S = stan.rez, A = AUTA[S.auto], a = C.parse(S.a), b = C.parse(S.b);
    $('#g-foto').src = `${ROOT}img/${S.auto}-d-1600.webp`; $('#g-foto').srcset = `${ROOT}img/${S.auto}-d-1600.webp 1600w, ${ROOT}img/${S.auto}-d-2400.webp 2400w`;
    txt($('#g-tyt'), `Twoja rezerwacja: ${A.lista}`); txt($('#g-opis'), `Zadzwonimy pod numer ${S.tel.trim()}, żeby potwierdzić termin, a\u00a0umowę wyślemy na ${S.mail.trim()}.`);
    $('#g-dane').replaceChildren(...[['Kierowca', S.imie.trim()], ['Odbiór', `${C.dzien(a)}, ${S.godz}:00, ${S.miejsce === 'adres' ? S.adres.trim() : GDZIE[S.miejsce]}`], ['Zwrot', `${C.dzien(b)}, do\u00a0${S.godz}:00. ${C.zwrot(b, S.godz)}`], ['Uwagi', S.uwagi.trim()]].filter(x => x[1]).map(([k, v]) => { const d = document.createElement('div'), t = document.createElement('dt'), w = document.createElement('dd'); t.textContent = k; w.textContent = v; d.append(t, w); return d; }));
    kwit('g', S.rachunek, A); scrollTo(0, 0); got.focus({ preventScroll: true });
  };
  addEventListener('popstate', widok);
  $('#g-zmien').addEventListener('click', () => { const { rachunek, ...S } = stan.rez; zapisz({ ...S, rez: null }); porzadek(); kal.odswiez(); history.replaceState(null, '', location.pathname); widok(); scrollTo(0, 0); });
  $('#g-nowa').addEventListener('click', e => { // drugi klik kasuje, pierwszy pyta
    if (!e.target.dataset.pewne) { e.target.dataset.pewne = 1; txt(e.target, 'Skasować wpisane dane?'); return; }
    stan = { ...PUSTY }; zapisz({}); location.href = ROOT || './'; });
  widok(); if (zlyTermin) kal.odswiez('Termin z linku jest niedostępny. Pokazujemy najbliższy wolny.'); $('[type=submit]', form).disabled = false;
}
