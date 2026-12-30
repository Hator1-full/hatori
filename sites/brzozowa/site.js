(() => {
'use strict';
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const NB = '\u00a0', q = new URLSearchParams(location.search), R = document.body.dataset.r;
const zl = n => Math.round(n).toString().replace(/\B(?=(\d{3})+$)/g, NB) + NB + 'zł';
const ile = (n, a, b, c) => n + NB + (n === 1 ? a : n % 10 > 1 && n % 10 < 5 && (n % 100 < 12 || n % 100 > 14) ? b : c);
const spokojnie = matchMedia('(prefers-reduced-motion:reduce)').matches;
const doMiejsca = (el, block = 'center') => el.scrollIntoView({block, behavior: spokojnie ? 'auto' : 'smooth'});
const el = (t, a = {}, ...d) => { const e = document.createElement(t); for (const k in a) k in e ? e[k] = a[k] : e.setAttribute(k, a[k]); e.append(...d); return e; };

/* menu */
const mb = $('.menu'), mn = $('#menu');
const menu = o => { mn.hidden = !o; document.body.classList.toggle('mopen', o); mb.setAttribute('aria-expanded', o); mb.textContent = o ? 'Zamknij' : 'Menu'; $$('main,footer').forEach(e => e.inert = o); };
mb.onclick = () => menu(mn.hidden);
addEventListener('keydown', e => { if (e.key === 'Escape' && !mn.hidden) { menu(false); mb.focus(); } });
matchMedia('(min-width:761px)').addEventListener('change', e => e.matches && menu(false));

/* mgła: płótno w małej rozdzielczości nad zdjęciem; d = gęstość 0..1 */
const CIEN = `precision mediump float;uniform vec2 r;uniform float t,d;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float f(vec2 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*n(p);p=p*2.03+vec2(17.,9.2);a*=.5;}return s;}
void main(){vec2 u=gl_FragCoord.xy/r;vec2 p=vec2(u.x*r.x/r.y,u.y*1.5)*1.7;
float w=f(p+vec2(t*.05,-t*.012)+1.3*f(p*.8-vec2(t*.035,t*.02)));
float e=mix(1.05,-.62,d),a=smoothstep(e,e+.6,w+.16*u.y*d);
a=max(a,.2*smoothstep(.42,.8,w)*smoothstep(.12,.4,u.y));
gl_FragColor=vec4(vec3(.7647,.7922,.8078)*a,a);}`;
const mgla = (host, d0) => {
  if (spokojnie) return null;
  const c = el('canvas', {ariaHidden: 'true'}), g = c.getContext('webgl', {alpha: true, antialias: false, powerPreference: 'low-power'});
  if (!g) return null;
  const pr = g.createProgram();
  for (const [t, s] of [[g.VERTEX_SHADER, 'attribute vec2 p;void main(){gl_Position=vec4(p,0,1);}'], [g.FRAGMENT_SHADER, CIEN]]) { const x = g.createShader(t); g.shaderSource(x, s); g.compileShader(x); g.attachShader(pr, x); }
  g.linkProgram(pr); if (!g.getProgramParameter(pr, g.LINK_STATUS)) return null;
  g.useProgram(pr); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.bindAttribLocation(pr, 0, 'p'); g.vertexAttribPointer(g.getAttribLocation(pr, 'p'), 2, g.FLOAT, false, 0, 0);
  const U = n => g.getUniformLocation(pr, n), ur = U('r'), ut = U('t'), ud = U('d');
  let d = d0, od = d0, dod = d0, start = 0, czas = 0, gotowe = null, widac = true, raf = 0, ost = 0, t = Math.random() * 90;
  const rozmiar = () => { const w = Math.min(520, Math.ceil(c.clientWidth / 2.6)), h = Math.ceil(w * c.clientHeight / Math.max(1, c.clientWidth)); if (w && h && (c.width !== w || c.height !== h)) { c.width = w; c.height = h; g.viewport(0, 0, w, h); } };
  const klatka = teraz => {
    raf = widac && !document.hidden ? requestAnimationFrame(klatka) : 0; const dt = Math.min(50, teraz - ost); if (czas === 0 && dt < 30) return; ost = teraz; t += dt / 1000 * (czas ? 2.2 : 1);
    if (czas) { const k = Math.min(1, (teraz - start) / czas), s = k * k * (3 - 2 * k); d = od + (dod - od) * s; if (k === 1) { czas = 0; gotowe && gotowe(); gotowe = null; } }
    g.uniform2f(ur, c.width, c.height); g.uniform1f(ut, t); g.uniform1f(ud, d); g.drawArrays(g.TRIANGLES, 0, 3);
  };
  const ruszaj = () => { if (!raf) { ost = performance.now(); raf = requestAnimationFrame(klatka); } };
  host.append(c); rozmiar(); new ResizeObserver(rozmiar).observe(c);
  new IntersectionObserver(([x]) => { widac = x.isIntersecting; if (widac) ruszaj(); }).observe(c); document.addEventListener('visibilitychange', ruszaj); ruszaj();
  return {c, do: (cel, ms) => new Promise(ok => { gotowe && gotowe(); od = d; dod = cel; start = performance.now(); czas = ms; gotowe = ok; ruszaj(); setTimeout(ok, ms + 400); })};
};
const zaladowany = i => Promise.race([i.decode().catch(() => {}), new Promise(ok => setTimeout(ok, 5000))]);
// w mgłę, zmiana, z mgły; szybkie kolejne wybory: liczy się ostatni
const przez = m => { let nr = 0; return async (zmien, odRazu) => { const moj = ++nr; if (!m || odRazu) { zmien(); m && m.do(0, 700); return; } await m.do(1, 620); if (moj !== nr) return; const i = zmien(); if (i) await zaladowany(i); if (moj === nr) m.do(0, 1300); }; };

/* pierwszy ekran: mgła raz się rozchodzi i odsłania auto */
const fo = $('.foto[data-mgla]');
if (fo) { const m = mgla(fo, .78); if (m) { fo.classList.add('czeka'); zaladowany($('img', fo)).then(() => requestAnimationFrame(() => { fo.classList.remove('czeka'); m.do(0, 2400); })); } }

/* godziny otwarcia; ten sam rozkład dla napisu i dla kalendarza */
const wielkanoc = r => { const a = r % 19, b = Math.floor(r / 100), c = r % 100, d = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25), g = Math.floor((b - f + 1) / 3), h = (19 * a + b - d - g + 15) % 30, i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451), n = h + l - 7 * m + 114; return new Date(r, Math.floor(n / 31) - 1, n % 31 + 1); };
const SWIETA = ['1-1', '1-6', '5-1', '5-3', '8-15', '11-1', '11-11', '12-24', '12-25', '12-26'];
const plus = (d, n) => new Date(d.getFullYear(), d.getMonth(), d.getDate() + n), ten = (a, b) => a.toDateString() === b.toDateString();
const swieto = d => { const w = wielkanoc(d.getFullYear()); return SWIETA.includes(`${d.getMonth() + 1}-${d.getDate()}`) || ten(d, plus(w, 1)) || ten(d, plus(w, 60)); };
const G = d => swieto(d) || d.getDay() === 0 ? null : d.getDay() === 6 ? [9, 14] : [9, 18];
const czasPL = () => new Date(new Date().toLocaleString('en-US', {timeZone: 'Europe/Warsaw'}));
let teraz = czasPL();
const napisy = [() => { const g = G(teraz), h = teraz.getHours() + teraz.getMinutes() / 60, tak = !!g && h >= g[0] && h < g[1], dalej = [1, 2, 3, 4, 5, 6].find(i => G(plus(teraz, i))), DN = ['w niedzielę', 'w poniedziałek', 'we wtorek', 'w środę', 'w czwartek', 'w piątek', 'w sobotę'];
  const txt = tak ? `Dziś otwarte do${NB}${g[1]}:00` : g && h < g[0] ? `Dziś otwieramy o${NB}9:00` : `Teraz zamknięte, otwieramy ${dalej === 1 ? 'jutro' : DN[plus(teraz, dalej).getDay()].replace(' ', NB)} o${NB}9:00`;
  $$('[data-stan]').forEach(e => e.textContent = txt); }];
// ostatnia wizyta zaczyna się godzinę przed zamknięciem, bo najdłuższa, z jazdą próbną, trwa 60 minut
// przykładowo zajęte godziny, stałe dla danego dnia
const zajete = (d, h) => (d.getDate() * 7 + h * 5 + d.getMonth()) % 4 === 0;
const godziny = d => { const g = G(d), dzis = ten(d, teraz); return g ? Array.from({length: g[1] - g[0]}, (_, i) => g[0] + i).map(h => [h, zajete(d, h) || dzis && h <= teraz.getHours() + 1]) : []; };
const wolneDni = ile => { const D = []; for (let i = 0; D.length < ile; i++) { const d = plus(teraz, i); if (godziny(d).some(x => !x[1])) D.push(d); } return D; };
const DP = ['niedziela', 'poniedziałek', 'wtorek', 'środa', 'czwartek', 'piątek', 'sobota'], MC = ['stycznia', 'lutego', 'marca', 'kwietnia', 'maja', 'czerwca', 'lipca', 'sierpnia', 'września', 'października', 'listopada', 'grudnia'];
const data = d => `${DP[d.getDay()]}, ${d.getDate()}${NB}${MC[d.getMonth()]}`;
napisy.push(() => { const t = $('[data-termin]'); if (t) { const d = wolneDni(1)[0]; t.textContent = `${data(d)}, godz.${NB}${godziny(d).find(x => !x[1])[0]}:00`; } });
// karta otwarta od rana po powrocie pokazuje bieżący czas w Polsce
const zegar = () => { teraz = czasPL(); napisy.forEach(n => n()); };
zegar(); document.addEventListener('visibilitychange', () => document.hidden || zegar()); addEventListener('pageshow', zegar);

/* katalog: pola filtrują, górne auto zmienia się przez mgłę */
const fi = $('[data-filtr]');
if (fi) {
  const lista = $('[data-lista]'), W = $$('.wz', lista), st = $('[data-wynik]'), re = $('[data-reset]'), m = mgla(lista, 0), zmiana = przez(m);
  if (m) { const wys = () => { const w = $('.wz:not([hidden])', lista); if (w) m.c.style.height = w.offsetHeight + 18 + 'px'; }; wys(); new ResizeObserver(wys).observe(W[0]); addEventListener('resize', wys); }
  for (const s of $$('select', fi)) if ([...s.options].some(o => o.value === q.get(s.name))) s.value = q.get(s.name);
  const NAPED = {benzyna: 'silnik benzynowy', diesel: 'silnik Diesla', elektryczny: 'napęd elektryczny'};
  const roznice = (d, f) => [f.nadwozie && d.nadwozie !== f.nadwozie && `nadwozie ${d.nadwozie}`, f.paliwo && d.paliwo !== f.paliwo && NAPED[d.paliwo], f.cena && +d.cena > +f.cena && `cena wyższa o${NB}${zl(d.cena - f.cena)}`].filter(Boolean);
  const kara = (d, f) => (f.nadwozie && d.nadwozie !== f.nadwozie ? 3 : 0) + (f.paliwo && d.paliwo !== f.paliwo ? 4 : 0) + (f.cena ? Math.max(0, d.cena / f.cena - 1) * 10 : 0);
  // podobne = zgadza się nadwozie albo paliwo, a cena jest wyższa najwyżej o jedną czwartą
  const podobne = (d, f) => !(f.nadwozie && f.paliwo && d.nadwozie !== f.nadwozie && d.paliwo !== f.paliwo) && !(f.cena && d.cena > f.cena * 1.25);
  const licz = () => {
    const f = Object.fromEntries(new FormData(fi)), ok = W.filter(w => !roznice(w.dataset, f).length), blisko = ok.length ? null : W.filter(w => podobne(w.dataset, f)).sort((a, b) => kara(a.dataset, f) - kara(b.dataset, f))[0], pok = ok.length ? ok : blisko ? [blisko] : [];
    const opis = blisko ? `Takiego auta teraz nie mamy. Najbliżej jest ${blisko.dataset.naz}: ${roznice(blisko.dataset, f).join(', ')}.` : !ok.length ? 'Takiego ani podobnego auta teraz nie mamy. Zmień nadwozie, paliwo albo cenę.' : ile(ok.length, 'auto', 'auta', 'aut');
    return {f, pok, opis};
  };
  // liczba, linki i zdjęcia zmieniają się razem; do tej chwili stara lista nie przyjmuje kliknięć
  const ustaw = ({f, pok, opis}) => { st.textContent = opis; re.hidden = !Object.values(f).some(Boolean); lista.inert = false; W.forEach(w => w.hidden = !pok.includes(w)); lista.prepend(...pok); if (m) m.c.hidden = !pok.length; if (!pok.length) return null; const i = $('img', pok[0]); i.loading = 'eager'; return i; };
  const pokaz = () => { const w = licz(), {f, pok} = w, p = new URLSearchParams(Object.entries(f).filter(x => x[1])); history.replaceState(null, '', location.pathname + (p.size ? '?' + p : ''));
    lista.inert = true; zmiana(() => ustaw(w), [pok[0], undefined, null].includes($('.wz:not([hidden])', lista))); };
  fi.onchange = pokaz; fi.onsubmit = e => e.preventDefault();
  re.onclick = () => { $$('select', fi).forEach(s => s.selectedIndex = 0); pokaz(); $('select', fi).focus({preventScroll: true}); };
  ustaw(licz());
}

/* strona auta: galeria */
const gal = $('[data-gal]');
if (gal) {
  const u = $('ul', gal), L = [...u.children]; let nr = 0, st = 0;
  const pisz = i => { nr = i; $('[data-gn]', gal).textContent = `${i + 1} z ${L.length}`; L.forEach((x, k) => k === i ? x.removeAttribute('aria-hidden') : x.setAttribute('aria-hidden', 'true')); };
  const idz = i => { pisz((i + L.length) % L.length); u.scrollTo({left: L[nr].offsetLeft - L[0].offsetLeft, behavior: spokojnie ? 'auto' : 'smooth'}); };
  $$('[data-g]', gal).forEach(b => b.onclick = () => idz(nr + +b.dataset.g));
  u.onkeydown = e => { const k = {ArrowRight: 1, ArrowLeft: -1}[e.key]; if (k) { e.preventDefault(); idz(nr + k); } };
  // po przesunięciu palcem numer bierze się z miejsca, w którym lista stanęła
  const stoi = () => pisz(Math.round(u.scrollLeft / (L[1].offsetLeft - L[0].offsetLeft)));
  if ('onscrollend' in window) u.onscrollend = stoi; else u.onscroll = () => { clearTimeout(st); st = setTimeout(stoi, 140); };
}

/* dolny pasek na telefonie: tylko gdy na ekranie nie ma dużego przycisku, a przy następnym aucie i niżej już nie */
const pa = $('.pasek');
if (pa) { const wid = new Set(), io = new IntersectionObserver(E => { E.forEach(x => x.isIntersecting ? wid.add(x.target) : wid.delete(x.target)); pa.classList.toggle('poza', wid.size > 0); }); $$('.au-g .btn,.um .btn,.nast,footer').forEach(b => io.observe(b)); }

/* pola formularzy */
const blad = (f, n, t) => { const b = $(`[data-bl=${n}]`, f), p = f.elements[n]?.nodeType ? f.elements[n] : b.closest('fieldset'); b.textContent = t; b.id ||= 'bl-' + n; p.setAttribute('aria-describedby', b.id); t ? p.setAttribute('aria-invalid', 'true') : p.removeAttribute('aria-invalid'); return !t; };
const telOk = v => /^(\+?48|0048)?[1-9]\d{8}$/.test(v.trim().replace(/(\d)[ \u00a0-](?=\d)/g, '$1')), imieOk = v => /^\p{L}+([ '’-]\p{L}+)*$/u.test(v) && v.length > 1, kmOk = v => /^[1-9]\d{0,6}$|^[1-9]\d{0,2}([ .\u00a0])\d{3}(\1\d{3})?$/.test(v.trim()) && +v.replace(/\D/g, '') <= 1500000;
const pierwszy = f => { const x = $('[aria-invalid=true]', f); if (x) { (x.matches('fieldset') ? $('.godzs input:enabled', x) || $('input:enabled', x) : x).focus({preventScroll: true}); doMiejsca(x); } };
const czysc = f => f.addEventListener('input', e => { if (e.target.getAttribute('aria-invalid')) blad(f, e.target.name, ''); });

/* oględziny */
const og = $('[data-ogl]');
if (og) {
  const f = $('form', og), DN = ['ndz.', 'pon.', 'wt.', 'śr.', 'czw.', 'pt.', 'sob.'], CZAS = {'Na placu': 45, 'Z jazdą próbną': 60, 'Wideorozmowa': 20}; let D = [], klucz = '';
  if (AUTA.some(a => a.id === q.get('auto'))) f.auto.value = q.get('auto');
  const godz = () => $('[data-godz]').replaceChildren(...(D[f.elements.dzien.value] ? godziny(D[f.elements.dzien.value]) : []).map(([h, x]) => el('label', {}, el('input', {type: 'radio', name: 'godz', value: String(h), disabled: x}), el('span', {}, h + ':00', x ? el('i', {className: 'vh'}, ' zajęte') : ''))));
  const stan = () => { const d = D[f.elements.dzien.value], h = f.elements.godz && f.elements.godz.value; return {auto: AUTA.find(a => a.id === f.auto.value), d, h, typ: f.typ.value, imie: f.imie.value.trim(), tel: f.tel.value.trim()}; };
  const kiedy = s => s.d ? data(s.d) + (s.h ? `, godz.${NB}${s.h}:00` : '') : 'Wybierz dzień i godzinę';
  // terminy na teraz, z zachowaniem wyboru; true = wybrany termin już przepadł
  const przelicz = () => {
    teraz = czasPL(); const N = wolneDni(8), k = JSON.stringify(N.map(d => [+d, godziny(d)])); if (k === klucz) return false;
    const s = klucz ? stan() : {}; klucz = k; D = N;
    $('[data-dni]').replaceChildren(...D.map((d, i) => el('label', {}, el('input', {type: 'radio', name: 'dzien', value: String(i), checked: !!s.d && ten(d, s.d)}), el('span', {}, el('small', {}, DN[d.getDay()]), `${d.getDate()}.${String(d.getMonth() + 1).padStart(2, '0')}`)))); godz();
    if (!s.h) return false; const g = $(`[name=godz][value="${s.h}"]:enabled`, f); if (g) g.checked = true; return !g;
  };
  const MINAL = 'Ten termin już minął. Wybierz inny.', wroc = () => { if (przelicz()) blad(f, 'termin', MINAL); };
  // stare zdjęcie znika od razu po zmianie auta, nowe pokazuje się dopiero wczytane
  const ram = $('[data-foto]', og); let nrF = 0, widoczne = AUTA[0].id;
  const foto = async () => { const a = stan().auto; if (a.id === widoczne) return; widoczne = a.id; const nr = ++nrF, z = $('picture', ram), nowe = z.cloneNode(); nowe.innerHTML = z.innerHTML.replace(/[a-z0-9]+(?=-1-(t-)?\d)/g, a.foto); z.style.visibility = 'hidden'; await zaladowany($('img', nowe)); if (nr === nrF) { nowe.style.visibility = ''; $('picture', ram).replaceWith(nowe); } };
  f.onchange = e => { if (e.target.name === 'dzien') godz(); if (/dzien|godz/.test(e.target.name)) blad(f, 'termin', ''); foto(); };
  czysc(f); let zapis = null;
  f.onsubmit = e => {
    e.preventDefault(); const minal = przelicz(), s = stan();
    const ok = [blad(f, 'termin', minal ? MINAL : !s.d ? 'Wybierz dzień i godzinę.' : !s.h ? 'Wybierz godzinę.' : ''), blad(f, 'imie', imieOk(s.imie) ? '' : 'Wpisz imię.'), blad(f, 'tel', telOk(s.tel) ? '' : 'Wpisz 9 cyfr numeru.')].every(Boolean);
    if (!ok) return pierwszy(f);
    zapis = s; $('[data-podsum]').replaceChildren(...[['Auto', s.auto.nazwa], ['Termin', kiedy(s)], ['Rodzaj', `${s.typ}, ${CZAS[s.typ]}${NB}minut`], ['Imię', s.imie], ['Telefon', s.tel]].map(([a, b]) => el('div', {}, el('dt', {}, a), el('dd', {}, b))));
    $('[data-gdzie]').textContent = s.typ === 'Wideorozmowa' ? 'Zadzwonimy o umówionej godzinie i pokażemy auto na żywo.' : `Auto będzie czekało na placu przy ul.${NB}Brzozowej w${NB}Poznaniu.`; f.hidden = true; og.classList.add('gotowe'); $('h1', og).textContent = 'Termin zarezerwowany'; const k = $('[data-ok]'); k.hidden = false; k.focus({preventScroll: true}); doMiejsca($('h1', og), 'start');
  };
  $('[data-zmien]').onclick = () => { f.hidden = false; og.classList.remove('gotowe'); $('h1', og).textContent = 'Umów oględziny'; $('[data-ok]').hidden = true; wroc(); ($('.dni input:checked') || $('.dni input')).focus({preventScroll: true}); doMiejsca($('.dni')); };
  $('[data-ics]').onclick = () => {
    const {d, auto, typ} = zapis, h = +zapis.h, p = n => String(n).padStart(2, '0'), t = (min = 0) => `${d.getFullYear()}${p(d.getMonth() + 1)}${p(d.getDate())}T${p(h + Math.floor(min / 60))}${p(min % 60)}00`;
    const ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Brzozowa Auto//PL', 'BEGIN:VEVENT', `UID:${t()}-${auto.id}@brzozowa-auto.example`, `DTSTAMP:${new Date().toISOString().replace(/[-:]|\.\d+/g, '')}`, `DTSTART;TZID=Europe/Warsaw:${t()}`, `DTEND;TZID=Europe/Warsaw:${t(CZAS[typ])}`, `SUMMARY:Oględziny ${auto.nazwa}, ${typ.toLowerCase()}`, typ === 'Wideorozmowa' ? 'LOCATION:Rozmowa wideo' : 'LOCATION:ul. Brzozowa\\, Poznań', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
    const u = URL.createObjectURL(new Blob([ics], {type: 'text/calendar'})); el('a', {href: u, download: 'ogledziny.ics'}).click(); setTimeout(() => URL.revokeObjectURL(u), 2000);
  };
  przelicz(); foto(); document.addEventListener('visibilitychange', () => document.hidden || wroc()); addEventListener('pageshow', () => { if (f.elements.dzien.value && !$('.godzs input')) godz(); wroc(); foto(); }); $('.btn', f).disabled = false;
}

/* sprzedaj auto */
const sp = $('[data-spr]');
if (sp) {
  const f = $('form', sp), F = []; ['auto', 'rok'].forEach(n => { if (q.get(n)) f[n].value = q.get(n).slice(0, f[n].maxLength); });
  const W = $$('[name=wady]', f), nic = W.at(-1), inna = W.at(-2), pg = $('[data-podgl]'), opis = $('[data-plik]').textContent;
  W.forEach(w => w.onchange = () => { if (w.checked) w === nic ? W.forEach(x => x !== nic && (x.checked = false)) : nic.checked = false; blad(f, 'wady', ''); if (!inna.checked) blad(f, 'opis', ''); });
  const podgl = () => { pg.replaceChildren(...F.map((p, i) => el('button', {type: 'button', ariaLabel: 'Usuń zdjęcie ' + (i + 1), onclick() { F.splice(i, 1); podgl(); }}, el('img', {src: p, alt: ''}), 'Usuń'))); $('[data-plik]').textContent = F.length ? `${ile(F.length, 'zdjęcie', 'zdjęcia', 'zdjęć')} z 6` : opis; };
  // data: zamiast blob:, bo CSP strony z demo przepuszcza tylko data:
  const czytaj = p => new Promise(ok => { const r = new FileReader(); r.onload = () => ok(r.result); r.onerror = () => ok(''); r.readAsDataURL(p); });
  const otworz = async p => { const d = await czytaj(p), i = new Image(); i.src = d; try { await i.decode(); return d; } catch { return ''; } };
  // pliki po kolei: w pamięci jest naraz jeden duży obraz, a limit liczy się po każdym
  const wy = $('button.btn', f); let kolejka = Promise.resolve(), trwa = 0;
  const dodaj = async P => {
    let zle = 0, duze = 0, ponad = 0;
    for (const p of P) { if (F.length > 5) ponad++; else if (p.size > 15e6) duze++; else { const d = await otworz(p); d ? F.push(d) : zle++; podgl(); } }
    const odp = [['Nie da się otworzyć', zle], ['Większe niż 15 MB', duze], ['Ponad limit sześciu zdjęć', ponad]].filter(x => x[1]);
    $('[data-bl=foto]').textContent = odp.length ? 'Nie dodaliśmy wszystkich plików. ' + odp.map(x => `${x[0]}: ${x[1]}.`).join(' ') : '';
  };
  $('#s-foto').onchange = e => { const P = [...e.target.files]; e.target.value = ''; trwa++; kolejka = kolejka.then(() => dodaj(P)).finally(() => trwa--); };
  czysc(f); $('button.btn', f).disabled = false;
  f.onsubmit = e => {
    e.preventDefault(); const r = f.rok.value.trim(), km = f.km.value.replace(/\D/g, ''), max = teraz.getFullYear();
    const ok = [blad(f, 'auto', /\p{L}{2}/u.test(f.auto.value) && f.auto.value.trim().length > 2 ? '' : 'Wpisz markę i model.'), blad(f, 'rok', /^\d{4}$/.test(r) && r >= 1950 && r <= max ? '' : `Wpisz rok od 1950 do ${max}.`), blad(f, 'km', kmOk(f.km.value) ? '' : 'Wpisz pełny przebieg, na przykład 158 000.'), blad(f, 'tel', telOk(f.tel.value) ? '' : 'Wpisz 9 cyfr numeru.'), blad(f, 'wady', W.some(w => w.checked) ? '' : 'Zaznacz wady albo „Brak wad”.'), blad(f, 'opis', !inna.checked || /\p{L}{3}/u.test(f.opis.value) ? '' : 'Opisz tę usterkę.')].every(Boolean);
    if (!ok) return pierwszy(f);
    // potwierdzenie dopiero, gdy wszystkie wybrane zdjęcia są wczytane
    if (trwa) { const n = wy.textContent; wy.disabled = true; wy.textContent = 'Wczytujemy zdjęcia'; return kolejka.then(() => { wy.disabled = false; wy.textContent = n; const b = $('[data-bl=foto]'); b.textContent ? doMiejsca(b) : f.requestSubmit(); }); }
    $('[data-pods]').textContent = `${f.auto.value.trim()}, ${r}, ${zl(+km).replace('zł', 'km')}. ${nic.checked ? 'Bez zgłoszonych wad.' : 'Zgłoszone wady: ' + W.filter(x => x.checked).map(x => x.value.toLowerCase()).join(', ') + '.'}${f.opis.value.trim() ? ` Opis: ${f.opis.value.trim().replace(/[.\s]+$/, '')}.` : ''}${F.length ? ` Zdjęcia: ${F.length}.` : ''} Oddzwonimy pod numer ${f.tel.value.trim()} w${NB}ciągu jednego dnia roboczego.`;
    f.hidden = true; const k = $('[data-koniec]'); k.hidden = false; k.focus({preventScroll: true}); doMiejsca(k);
  };
}
})();
