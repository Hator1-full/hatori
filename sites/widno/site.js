const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const R = document.body.dataset.r, NB = '\u00a0', q = new URLSearchParams(location.search), D = $('#dane') && JSON.parse($('#dane').textContent);
const zl = n => String(n).replace(/\B(?=(\d{3})+$)/g, NB) + NB + 'zł';
// odnośnik do wizyty w nagłówku pamięta wybrane mieszkanie
const dlaMieszkania = nr => $$('[data-wizyta]').forEach(a => a.href = `${R}kontakt/${nr ? '?m=' + nr : ''}`);

/* ---------- menu na telefonie ---------- */
const mm = $('.mm'); $('[data-menu]').onclick = () => { mm.showModal(); document.documentElement.classList.add('stoi'); }; $('[data-zamknij]').onclick = () => mm.close(); mm.onclose = () => document.documentElement.classList.remove('stoi'); $$('.mm li a').forEach(a => a.onclick = () => mm.close());
addEventListener('resize', () => innerWidth > 760 && mm.open && mm.close());

/* ---------- wybór mieszkania na domu ---------- */
const wy = $('[data-wybor]');
if (wy) {
  const dom = $$('.dom', wy), O = $$('.o', wy);
  const wybierz = nr => {
    const m = D.m[nr], karta = $('[data-a]', wy); $('[data-n]', wy).textContent = nr; $('[data-f]', wy).textContent = m.f; $('[data-c]', wy).textContent = m.c + (m.s === 'rezerwacja' ? ', rezerwacja' : ''); karta.href = `mieszkania/${nr}/`; dlaMieszkania(m.s === 'sprzedane' ? 0 : nr);
    $$('.num input', wy).forEach(i => i.checked = +i.value === nr); O.forEach(o => o.classList.toggle('jest', +o.dataset.nr === nr));
    // reszta kadru ciemnieje, wybrane mieszkanie zostaje w świetle
    $$('.ob', wy).forEach(s => { const o = $(`.o[data-nr="${nr}"]`, s), b = s.viewBox.baseVal; $('.cien', s).setAttribute('d', o ? `M0 0H${b.width}V${b.height}H0Z${o.getAttribute('d')}` : ''); });
  };
  // oba widoki czekają wczytane i zdekodowane, żeby przewijanie i zmiana widoku nie szarpały
  const gotowy = d => { const i = $('img', d); i.loading = 'eager'; return i.decode().catch(() => {}); };
  const zapas = () => dom.forEach(gotowy); document.readyState === 'complete' ? zapas() : addEventListener('load', zapas, {once: true});
  wy.addEventListener('change', async e => { if (e.target.name !== 'widok') return wybierz(+e.target.value);
    await gotowy(dom.find(d => d.dataset.u === e.target.value)); if (!e.target.checked) return;
    dom.forEach(d => d.hidden = d.dataset.u !== e.target.value); const I = $$(`[data-u=${e.target.value}] .num input`, wy); if (!I.some(i => i.checked)) wybierz(+(I.find(i => D.m[i.value].s === 'wolne') || I[0]).value); });
  O.forEach(o => { o.onclick = () => wybierz(+o.dataset.nr); const nad = v => e => e.pointerType === 'mouse' && O.forEach(x => x.classList.toggle('nad', v && x.dataset.nr === o.dataset.nr)); o.onpointerenter = nad(true); o.onpointerleave = nad(false); });
  $$('.widoki input', wy).forEach(i => i.checked = i.value === 'park'); wybierz(+$('[data-n]', wy).textContent);
}

/* ---------- lista mieszkań ---------- */
const lf = $('.filtr');
if (lf) {
  const P = [...lf.elements.pokoje], pokaz = () => { const w = P.find(i => i.checked); $$('.wiersz').forEach(li => li.hidden = !!w.value && li.dataset.p !== w.value); $('[data-licz]').textContent = w.dataset.il; history.replaceState(null, '', w.value ? '?pokoje=' + w.value : location.pathname); };
  (P.find(i => i.value === q.get('pokoje')) || P[0]).checked = true; lf.onchange = pokaz; lf.onsubmit = e => e.preventDefault(); lf.hidden = false; pokaz();
}

/* ---------- wizyta ---------- */
const wf = $('[data-wiz]');
if (wf) {
  // jedno źródło godzin otwarcia i świąt
  const swieta = y => { const a = y % 19, b = y / 100 | 0, c = y % 100, h = (19 * a + b - (b >> 2) - ((b - ((b + 8) / 25 | 0) + 1) / 3 | 0) + 15) % 30, l = (32 + 2 * (b % 4) + 2 * (c >> 2) - h - c % 4) % 7, m = (a + 11 * h + 22 * l) / 451 | 0, k = h + l - 7 * m + 114, W = new Date(y, (k / 31 | 0) - 1, k % 31 + 1), plus = n => { const d = new Date(W); d.setDate(d.getDate() + n); return `${d.getMonth() + 1}-${d.getDate()}`; }; return ['1-1', '1-6', '5-1', '5-3', '8-15', '11-1', '11-11', '12-24', '12-25', '12-26', plus(0), plus(1), plus(60)]; };
  const godziny = d => swieta(d.getFullYear()).includes(`${d.getMonth() + 1}-${d.getDate()}`) ? null : d.getMonth() === 11 && d.getDate() === 31 ? (d.getDay() ? [10, 14] : null) : D.godz[d.getDay()];
  const teraz = () => new Date(new Date().toLocaleString('en-US', {timeZone: 'Europe/Warsaw'}));
  const wolne = d => { const o = godziny(d), n = teraz(); if (!o || d < new Date(n.getFullYear(), n.getMonth(), n.getDate())) return []; const dzis = d.toDateString() === n.toDateString(), L = []; for (let h = o[0]; h < o[1]; h++) if (!dzis || h * 60 >= n.getHours() * 60 + n.getMinutes() + 120) L.push(h); return L; };
  const dn = new Intl.DateTimeFormat('pl-PL', {weekday: 'long'}), dm = new Intl.DateTimeFormat('pl-PL', {day: 'numeric', month: 'long'}), sz = wf.elements.m, dni = $('[data-dni]', wf), god = $('[data-godz]', wf); let L = [];
  const rad = (n, v, t) => { const l = document.createElement('label'), i = document.createElement('input'), s = document.createElement('span'); i.type = 'radio'; i.name = n; i.value = v; i.required = true; s.append(...t); l.append(i, s); return l; }, B = t => Object.assign(document.createElement('b'), {textContent: t});
  const wybD = () => { const e = $('[name=dzien]:checked', wf); return e && L[+e.value]; }, wybG = () => { const e = $('[name=godz]:checked', wf); return e && +e.value; };
  const kartaM = () => {
    const m = D.m[+sz.value], k = $('[data-karta]'); k.hidden = !m; $('[data-dom-foto]').hidden = !!m; dlaMieszkania(m ? sz.value : 0); if (!m) return; const im = $('img', k); im.srcset = im.srcset.replace(/\/m\d+-/g, `/m${sz.value}-`); im.src = im.src.replace(/\/m\d+-/, `/m${sz.value}-`);
    $('[data-k-n]').textContent = 'Mieszkanie ' + sz.value; $('[data-k-f]').textContent = `${m.f}, ${zl(m.c)}`;
  };
  const blad = (id, t, pole) => { const b = $('#b-' + id); b.textContent = t || ''; b.hidden = !t; (pole || $$(`[name=${id}]`, wf)[0]?.closest('fieldset'))?.toggleAttribute('data-zle', !!t); if (pole) pole.setAttribute('aria-invalid', !!t); return t ? 1 : 0; };
  const rysG = () => { const d = wybD(), byl = wybG(); god.replaceChildren(...(d ? wolne(d).map(h => rad('godz', h, [h + ':00'])) : [])); if (!d) god.append(Object.assign(document.createElement('p'), {textContent: 'Najpierw wybierz dzień.'})); $$('[name=godz]', wf).forEach(e => { if (+e.value === byl) e.checked = true; }); };
  const dniOd = () => { const N = [], d = teraz(); d.setHours(12, 0, 0, 0); while (N.length < 8) { if (wolne(d).length) N.push(new Date(d)); d.setDate(d.getDate() + 1); } return N; }, stan = N => N.map(d => d.toDateString() + wolne(d)).join(); let klucz = '';
  // po powrocie na kartę: minione dni i godziny znikają, reszta wyboru zostaje
  const odswiez = () => { const d = wybD(), h = wybG(); if (stan(dniOd()) === klucz) return; rysD(); const i = L.findIndex(x => d && x.toDateString() === d.toDateString()); if (i >= 0) { $$('[name=dzien]', wf)[i].checked = true; rysG(); $$('[name=godz]', wf).forEach(e => e.checked = +e.value === h); } kartaM(); };
  document.addEventListener('visibilitychange', () => document.visibilityState === 'visible' && !wf.hidden && odswiez()); addEventListener('pageshow', () => !wf.hidden && odswiez());
  const rysD = () => { L = dniOd(); klucz = stan(L); dni.replaceChildren(...L.map((d, i) => rad('dzien', i, [B(dn.format(d)), dm.format(d)]))); rysG(); };
  const nm = /^\d{1,3}$/.test(q.get('m')) ? +q.get('m') : 0; if (D.m[nm]) sz.value = nm; else if (q.has('m')) { const n = nm, b = $('#b-m'); b.textContent = n > 0 && n < D.m.length ? `Mieszkanie ${+n} jest już sprzedane. Wybierz inne z${NB}listy.` : 'Nie znamy tego mieszkania. Wybierz je z listy.'; b.hidden = false; }
  rysD(); kartaM(); sz.onchange = () => { $('#b-m').hidden = true; kartaM(); };
  wf.addEventListener('change', e => { if (e.target.name === 'dzien') { rysG(); blad('dzien', ''); } if (e.target.name === 'godz') blad('godz', ''); });
  const telOk = v => { v = v.trim(); if (!/^\+?[\d\s()-]+$/.test(v) || /^[-)]/.test(v)) return false; const c = v.replace(/[\s()-]/g, ''); return /^(\+48|0048)?[1-9]\d{8}$/.test(c) || /^\+(?!48)[1-9]\d{8,13}$/.test(c); }; // 9 cyfr albo numer z zagranicy z kodem kraju
  const imieOk = v => /^\p{L}+(?:[ '’-]\p{L}+)*$/u.test(v.trim().replace(/\s+/g, ' ')) && v.match(/\p{L}/gu).length > 1;
  const {imie, tel} = wf.elements; imie.oninput = () => imieOk(imie.value) && blad('imie', '', imie); tel.oninput = () => telOk(tel.value) && blad('tel', '', tel);
  wf.onsubmit = e => {
    e.preventDefault(); const d = wybD(), h = wybG(), byl = d && wolne(d); let n = 0; odswiez(); // termin sprawdzamy z zegarem w Warszawie w chwili wysyłania
    n += blad('dzien', !d ? 'Wybierz dzień wizyty.' : byl.length ? '' : 'Ten dzień nie jest już dostępny. Wybierz inny.');
    n += blad('godz', !d || !byl.length ? '' : h == null ? 'Wybierz godzinę wizyty.' : byl.includes(h) ? '' : 'Ta godzina nie jest już dostępna. Wybierz inną.');
    n += blad('imie', imieOk(imie.value) ? '' : imie.value.trim() ? 'Wpisz imię literami, na przykład Anna.' : 'Wpisz imię.', imie);
    n += blad('tel', telOk(tel.value) ? '' : tel.value.trim() ? 'Wpisz 9 cyfr, na przykład 600 000 000. Numer z zagranicy zacznij od plusa i kodu kraju.' : 'Wpisz numer telefonu.', tel);
    if (n) { const z = $('[data-zle] input,input[data-zle]', wf) || $('[data-zle]', wf); z.focus(); return; }
    $('[data-pod]').textContent = `${sz.value ? 'Mieszkanie ' + sz.value : 'Mieszkania do wyboru na miejscu'}, ${dn.format(d)} ${dm.format(d)} o${NB}${h}:00.`;
    const k = $('.gotowe'); wf.hidden = true; k.hidden = false; k.focus(); k.scrollIntoView({block: 'center'});
  };
  $('[data-od-nowa]').onclick = () => { wf.reset(); $('.gotowe').hidden = true; wf.hidden = false; rysD(); kartaM(); sz.focus(); };
  $('[type=submit]', wf).disabled = false;
}
