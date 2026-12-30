// Cennik i kalendarz: jedno źródło dla sceny, stron aut i rezerwacji. Bez DOM, sprawdza to tools/core.test.mjs
export const DAY = 864e5, POZA = 100, DOWOZ = 150, KM_DOBA = 250;
/** jedno zdanie o kilometrach, wszędzie takie samo */
export const limitKm = auto => `${KM_DOBA}\u00a0km na dobę w cenie, każdy kolejny kilometr\u00a0${auto.nadkm}\u00a0zł`;
/** jedno zdanie o kaucji na stronie auta, w rezerwacji i w potwierdzeniu */
export const KAUCJA = 'Blokujemy ją na karcie przy odbiorze albo przyjmujemy przelewem najpóźniej dzień wcześniej. Zwalniamy po oględzinach auta.';
/** pola kontaktowe: true, gdy wpis wygląda na prawdziwy */
export const POLA = {
  imie: v => /^\p{L}[\p{L}'’.-]*(\s+\p{L}[\p{L}'’.-]*)+$/u.test(v.trim()),
  tel: v => { const t = v.trim(), s = t.replace(/[\s().-]/g, ''); return /^[+(\d]/.test(t) && (/^(\+48|0048|48)?[1-9]\d{8}$/.test(s) || (/^\+[1-9]\d{7,14}$/.test(s) && !s.startsWith('+48'))); },
  mail: v => /^[\p{L}\d_%+'-]+(\.[\p{L}\d_%+'-]+)*@([\p{L}\d]([\p{L}\d-]*[\p{L}\d])?\.)+\p{L}{2,}$/u.test(v.trim()),
  adres: v => /\p{L}{3}\D*\d{1,3}\p{L}?(?![\d\p{L}])/u.test(v.replace(/\d\d-\d{3}|\bwarszawa\b/gi, ' ')), // ulica i numer budynku, samo miasto z kodem nie wystarczy
};
export const key = d => d.getFullYear() * 1e4 + (d.getMonth() + 1) * 100 + d.getDate();
export const plus = (d, n) => new Date(d.getFullYear(), d.getMonth(), d.getDate() + n);
export const diff = (a, b) => Math.round((b - a) / DAY);
export const iso = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
export const parse = s => { const m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(s || ''); if (!m) return null; const d = new Date(+m[1], m[2] - 1, +m[3]); return iso(d) === s ? d : null; };
export const today = () => { const d = new Date(); d.setHours(0, 0, 0, 0); return d; };

const MIES = ['stycznia', 'lutego', 'marca', 'kwietnia', 'maja', 'czerwca', 'lipca', 'sierpnia', 'września', 'października', 'listopada', 'grudnia'];
const DNI = ['niedziela', 'poniedziałek', 'wtorek', 'środa', 'czwartek', 'piątek', 'sobota'];
export const dzien = (d, tyg = true) => (tyg ? DNI[d.getDay()] + ' ' : '') + d.getDate() + '\u00a0' + MIES[d.getMonth()];
const DNI3 = ['niedz.', 'pon.', 'wt.', 'śr.', 'czw.', 'pt.', 'sob.'];
export const krotko = d => DNI3[d.getDay()] + '\u00a0' + dzien(d, false);
export const zl = n => String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '\u00a0') + '\u00a0zł';
export const km = n => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, '\u00a0') + '\u00a0km';
export const doby = n => n + '\u00a0' + (n === 1 ? 'doba' : n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 10 || n % 100 > 20) ? 'doby' : 'dób');

const SWIETA = new Set(['1-1', '6-1', '1-5', '3-5', '15-8', '1-11', '11-11', '24-12', '25-12', '26-12']);
const wielkanoc = r => { const a = r % 19, b = r / 100 | 0, c = r % 100, h = (19 * a + b - (b >> 2) - ((b - ((b + 8) / 25 | 0) + 1) / 3 | 0) + 15) % 30, l = (32 + 2 * (b % 4) + 2 * (c >> 2) - h - c % 4) % 7, m = (a + 11 * h + 22 * l) / 451 | 0, k = h + l - 7 * m + 114; return new Date(r, (k / 31 | 0) - 1, k % 31 + 1); };
// poniedziałek wielkanocny i Boże Ciało; Wielkanoc i Zielone Świątki to i tak niedziele
export const swieto = d => SWIETA.has(`${d.getDate()}-${d.getMonth() + 1}`) || [1, 60].includes(diff(wielkanoc(d.getFullYear()), d));
export const godziny = d => swieto(d) ? null : d.getDay() === 0 ? null : d.getDay() === 6 ? [10, 16] : [9, 20];
export const poza = (d, h) => { const g = godziny(d); return !g || h < g[0] || h >= g[1]; };

// Zajęte dni są przykładowe, ale stałe dla auta i daty: liczone od stycznia 2026, nie od dziś.
const cache = {};
export function zajete(id) {
  if (cache[id]) return cache[id];
  let h = 2166136261; for (const c of id) h = Math.imul(h ^ c.charCodeAt(0), 16777619);
  const rnd = () => { h = Math.imul(h ^ (h >>> 15), 2246822507); h = Math.imul(h ^ (h >>> 13), 3266489909); return ((h ^= h >>> 16) >>> 0) / 4294967296; };
  const s = new Set(), koniec = plus(today(), 200);
  for (let d = new Date(2026, 0, 2 + Math.floor(rnd() * 5)); d < koniec;) {
    const n = 1 + Math.floor(rnd() * 5);
    for (let i = 0; i < n; i++) s.add(key(plus(d, i)));
    d = plus(d, n + 3 + Math.floor(rnd() * 9));
  }
  return cache[id] = s;
}
export const wolny = (id, d) => d > today() && diff(today(), d) <= 180 && !zajete(id).has(key(d));
export const wolneOd = (id, a, b) => { for (let d = a; d <= b; d = plus(d, 1)) if (!wolny(id, d)) return false; return true; };
/** dopłata za odbiór danego dnia, domyślnie w południe */
export const doplata = (d, h = 12) => poza(d, h) ? POZA : 0;
/** Najbliższy termin na n dób, który da się zarezerwować, także z odbiorem w niedzielę i święto (wtedy z dopłatą). bez = tylko bez dopłaty. Tego samego używa scena, cennik, strona auta i rezerwacja. */
export function termin(id, n = 1, bez = false) { for (let i = 1; i <= 180 - n; i++) { const d = plus(today(), i); if (!(bez && doplata(d)) && wolneOd(id, d, plus(d, n))) return [d, plus(d, n)]; } return null; }
/** jak oddać auto danego dnia o danej godzinie */
export const zwrot = (d, h) => poza(d, h) ? 'Mamy wtedy zamknięte, więc zostaw auto na placu przy Racławickiej i wrzuć kluczyk do skrytki.' : 'Oddajesz auto u nas przy Racławickiej.';
export const pierwszy = id => termin(id)?.[0] ?? null;

const r10 = n => Math.round(n / 10) * 10;
export const stawka = (cena, n) => r10(cena * (n >= 7 ? .8 : n >= 3 ? .9 : 1));

/** auto {cena, nadkm, kaucja}, n dób, miejsce salon|lotnisko|adres, poza bool -> pozycje rachunku i suma */
export function rachunek(auto, { n, miejsce = 'salon', pozaGodz = false }) {
  const st = stawka(auto.cena, n), p = [];
  p.push({ co: `Wynajem, ${doby(n)}`, jak: n >= 3 ? `${zl(st)} za dobę zamiast ${zl(auto.cena)}, bo bierzesz auto na ${n >= 7 ? 'tydzień lub dłużej' : 'co najmniej 3 doby'}` : `${zl(auto.cena)} za dobę`, ile: n * st });
  if (miejsce !== 'salon') {
    const gratis = miejsce === 'lotnisko' && n >= 3;
    p.push({ co: miejsce === 'lotnisko' ? 'Podstawienie na Lotnisko Chopina' : 'Podstawienie w Warszawie', jak: gratis ? 'od 3 dób bez dopłaty' : miejsce === 'lotnisko' ? 'od 3 dób byłoby bez dopłaty' : 'pod dom, biuro albo hotel', ile: gratis ? 0 : DOWOZ });
  }
  if (pozaGodz) p.push({ co: 'Odbiór poza godzinami pracy', jak: 'także w niedziele i święta', ile: POZA });
  return { pozycje: p, suma: p.reduce((s, x) => s + x.ile, 0), kaucja: auto.kaucja, stawka: st };
}
