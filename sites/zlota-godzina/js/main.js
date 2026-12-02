/* Złota Godzina — skrypty strony
   1. Menu mobilne
   2. Kalkulator złotej godziny (pozycja słońca dla Krakowa)
   3. Portfolio: filtry + lightbox
   4. Formularz kontaktowy: walidacja + złota godzina dla wybranej daty */

const KRAKOW = { lat: 50.0614, lon: 19.9366 };
const TZ = 'Europe/Warsaw';

/* ---------- 1. Menu ---------- */
(() => {
  const nav = document.querySelector('.nav');
  const open = document.querySelector('.menu-toggle');
  const close = nav?.querySelector('.close');
  if (!nav || !open) return;
  const set = (state) => {
    nav.classList.toggle('open', state);
    open.setAttribute('aria-expanded', String(state));
    document.body.style.overflow = state ? 'hidden' : '';
    if (state) nav.querySelector('a')?.focus(); else open.focus();
  };
  open.addEventListener('click', () => set(true));
  close?.addEventListener('click', () => set(false));
  nav.addEventListener('keydown', (e) => { if (e.key === 'Escape') set(false); });
})();

/* ---------- 2. Słońce ---------- */
const rad = Math.PI / 180;

/** Wysokość słońca nad horyzontem (stopnie) w danej chwili — uproszczony algorytm NOAA, dokładność ~1 min. */
function sunAltitude(ms, lat, lon) {
  const d = ms / 86400000 + 2440587.5 - 2451545.0;
  const g = (357.529 + 0.98560028 * d) * rad;
  const q = 280.459 + 0.98564736 * d;
  const L = (q + 1.915 * Math.sin(g) + 0.020 * Math.sin(2 * g)) * rad;
  const e = (23.439 - 0.00000036 * d) * rad;
  const ra = Math.atan2(Math.cos(e) * Math.sin(L), Math.cos(L));
  const dec = Math.asin(Math.sin(e) * Math.sin(L));
  const gmst = (18.697374558 + 24.06570982441908 * d) % 24;
  const H = (gmst * 15 + lon) * rad - ra;
  return Math.asin(Math.sin(lat * rad) * Math.sin(dec) + Math.cos(lat * rad) * Math.cos(dec) * Math.cos(H)) / rad;
}

/** Początek doby w Warszawie (ms UTC) dla daty kalendarzowej y-m-d. */
function warsawMidnight(y, m, d) {
  let t = Date.UTC(y, m, d);
  for (let i = 0; i < 2; i++) {
    const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: TZ, hourCycle: 'h23', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' })
      .formatToParts(new Date(t)).map((x) => [x.type, x.value]));
    const shown = Date.UTC(+p.year, +p.month - 1, +p.day, +p.hour, +p.minute);
    t -= shown - Date.UTC(y, m, d);
  }
  return t;
}

/** Złota godzina (słońce od +6° do −4°), wschód i zachód dla jednego dnia. */
function goldenDay(y, m, d, { lat, lon } = KRAKOW) {
  const start = warsawMidnight(y, m, d);
  const minutes = Math.round((warsawMidnight(y, m, d + 1) - start) / 60000);
  const alt = [];
  for (let i = 0; i <= minutes; i++) alt.push(sunAltitude(start + i * 60000, lat, lon));
  const noon = alt.indexOf(Math.max(...alt));
  const span = (from, to, test) => {
    let a = -1, b = -1;
    for (let i = from; i <= to; i++) if (test(alt[i])) { if (a < 0) a = i; b = i; }
    return a < 0 ? null : { from: start + a * 60000, to: start + (b + 1) * 60000 };
  };
  const inGold = (v) => v <= 6 && v >= -4;
  const up = (v) => v >= -0.833;
  const day = span(0, minutes, up);
  return {
    start, end: start + minutes * 60000,
    morning: span(0, noon, inGold),
    evening: span(noon, minutes, inGold),
    sunrise: day?.from ?? null, sunset: day?.to ?? null,
  };
}

const fmtTime = (ms) => new Intl.DateTimeFormat('pl-PL', { timeZone: TZ, hour: '2-digit', minute: '2-digit' }).format(ms);
const fmtDate = (ms) => new Intl.DateTimeFormat('pl-PL', { timeZone: TZ, day: 'numeric', month: 'long' }).format(ms);
const warsawYMD = (ms) => {
  const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: TZ, year: 'numeric', month: 'numeric', day: 'numeric' })
    .formatToParts(ms).map((x) => [x.type, x.value]));
  return [+p.year, +p.month - 1, +p.day];
};
const range = (s) => s ? `${fmtTime(s.from)}–${fmtTime(s.to)}` : '—';
function inWords(ms) {
  const min = Math.max(1, Math.round(ms / 60000));
  const h = Math.floor(min / 60), m = min % 60;
  return h ? `${h} godz. ${m} min` : `${m} min`;
}

/** Widżet: najbliższa złota godzina (dziś wieczorem, a jeśli minęła — jutro rano). */
function renderGolden(el) {
  const now = Date.now();
  const [y, m, d] = warsawYMD(now);
  const today = goldenDay(y, m, d);
  let label, slot, note, dayInfo = today;

  if (today.morning && now < today.morning.to) {
    slot = today.morning; label = 'Dziś rano';
  } else if (today.evening && now < today.evening.to) {
    slot = today.evening; label = 'Dziś wieczorem';
  } else {
    const tomorrow = goldenDay(y, m, d + 1);
    slot = tomorrow.morning; label = 'Jutro rano'; dayInfo = tomorrow;
  }
  if (now >= slot.from && now < slot.to) note = `Trwa teraz — jeszcze ${inWords(slot.to - now)}.`;
  else note = `Zaczyna się za ${inWords(slot.from - now)}.`;
  if (dayInfo === today && slot === today.morning && today.evening) note += ` Wieczorem: ${range(today.evening)}.`;

  el.querySelector('[data-g-label]').textContent = `${label}, ${fmtDate(slot.from)}`;
  el.querySelector('[data-g-time]').innerHTML = `<span>${fmtTime(slot.from)}</span>–${fmtTime(slot.to)}`;
  el.querySelector('[data-g-note]').textContent = note;

  const bar = el.querySelector('.daybar');
  if (bar) {
    const pos = (t) => `${((t - dayInfo.start) / (dayInfo.end - dayInfo.start)) * 100}%`;
    const width = (a, b) => `${((b - a) / (dayInfo.end - dayInfo.start)) * 100}%`;
    const seg = (cls, s) => s ? `<span class="${cls}" style="left:${pos(s.from)};width:${width(s.from, s.to)}"></span>` : '';
    const nowMark = now >= dayInfo.start && now <= dayInfo.end ? `<span class="daybar-now" style="left:${pos(now)}"></span>` : '';
    bar.innerHTML =
      `<span class="daybar-track">${seg('daybar-day', { from: dayInfo.sunrise, to: dayInfo.sunset })}${seg('daybar-gold', dayInfo.morning)}${seg('daybar-gold', dayInfo.evening)}</span>${nowMark}` +
      `<span class="daybar-labels"><span>wschód ${fmtTime(dayInfo.sunrise)}</span><span>zachód ${fmtTime(dayInfo.sunset)}</span></span>`;
    bar.setAttribute('aria-label', `Wschód słońca ${fmtTime(dayInfo.sunrise)}, zachód ${fmtTime(dayInfo.sunset)}. Złota godzina rano ${range(dayInfo.morning)}, wieczorem ${range(dayInfo.evening)}.`);
  }
}
document.querySelectorAll('[data-golden]').forEach((el) => {
  renderGolden(el);
  setInterval(() => renderGolden(el), 60000);
});

/* ---------- 3. Portfolio ---------- */
(() => {
  const gallery = document.querySelector('.gallery');
  if (!gallery) return;
  const items = [...gallery.querySelectorAll('a')];
  const buttons = [...document.querySelectorAll('.filters button')];

  buttons.forEach((b) => {
    const cat = b.dataset.filter;
    const n = cat === 'all' ? items.length : items.filter((a) => a.dataset.cat === cat).length;
    b.insertAdjacentHTML('beforeend', `<span class="count">${n}</span>`);
    b.addEventListener('click', () => {
      buttons.forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
      items.forEach((a) => { a.hidden = cat !== 'all' && a.dataset.cat !== cat; });
      history.replaceState(null, '', cat === 'all' ? location.pathname : `#${cat}`);
    });
  });
  const initial = buttons.find((b) => `#${b.dataset.filter}` === location.hash);
  initial?.click();

  const dlg = document.querySelector('.lightbox');
  const img = dlg.querySelector('img');
  const cap = dlg.querySelector('[data-lb-cap]');
  const pos = dlg.querySelector('[data-lb-pos]');
  let list = [], i = 0;
  const show = () => {
    const a = list[i];
    img.src = a.href;
    img.alt = a.querySelector('img').alt;
    cap.textContent = a.querySelector('.cap')?.textContent ?? '';
    pos.textContent = `${i + 1} / ${list.length}`;
  };
  const step = (n) => { i = (i + n + list.length) % list.length; show(); };
  items.forEach((a) => a.addEventListener('click', (e) => {
    e.preventDefault();
    list = items.filter((x) => !x.hidden);
    i = list.indexOf(a);
    show();
    dlg.showModal();
  }));
  dlg.querySelector('.lb-prev').addEventListener('click', () => step(-1));
  dlg.querySelector('.lb-next').addEventListener('click', () => step(1));
  dlg.querySelector('.lb-close').addEventListener('click', () => dlg.close());
  dlg.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft') step(-1);
    if (e.key === 'ArrowRight') step(1);
  });
  dlg.addEventListener('click', (e) => { if (e.target === dlg || e.target.classList.contains('lb-stage')) dlg.close(); });
  let x0 = null;
  dlg.addEventListener('touchstart', (e) => { x0 = e.touches[0].clientX; }, { passive: true });
  dlg.addEventListener('touchend', (e) => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 50) step(dx < 0 ? 1 : -1);
    x0 = null;
  });
})();

/* ---------- 4. Formularz ---------- */
(() => {
  const form = document.querySelector('#booking');
  if (!form) return;

  const date = form.querySelector('#date');
  const dateHint = form.querySelector('#date-hint');
  const today = warsawYMD(Date.now());
  date.min = `${today[0]}-${String(today[1] + 1).padStart(2, '0')}-${String(today[2]).padStart(2, '0')}`;
  const updateDate = () => {
    if (!date.value) { dateHint.textContent = 'Podpowiem, o której tego dnia jest najlepsze światło.'; return; }
    const [y, m, d] = date.value.split('-').map(Number);
    const g = goldenDay(y, m - 1, d);
    dateHint.textContent = `Złota godzina tego dnia: wieczorem ${range(g.evening)}, rano ${range(g.morning)}.`;
  };
  date.addEventListener('change', updateDate);
  updateDate();

  const messages = {
    name: 'Wpisz imię, żebym wiedziała, jak się do Ciebie zwracać.',
    email: 'Wpisz adres e-mail w formacie nazwa@domena.pl.',
    type: 'Wybierz rodzaj sesji.',
    consent: 'Zaznacz zgodę, żebym mogła odpowiedzieć na wiadomość.',
  };
  const check = (field) => {
    const err = form.querySelector(`#${field.id}-error`);
    const ok = field.checkValidity();
    field.setAttribute('aria-invalid', String(!ok));
    if (err) err.textContent = ok ? '' : messages[field.name] ?? field.validationMessage;
    return ok;
  };
  form.querySelectorAll('[required]').forEach((f) => f.addEventListener('blur', () => check(f)));

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const fields = [...form.querySelectorAll('[required]')];
    const bad = fields.filter((f) => !check(f));
    if (bad.length) { bad[0].focus(); return; }

    const status = form.querySelector('.form-status');
    const btn = form.querySelector('button[type="submit"]');
    btn.disabled = true;
    btn.textContent = 'Wysyłam…';

    // Wersja demonstracyjna nie wysyła danych. Na stronie klienta ustaw w action adres Formspree
    // (https://formspree.io/f/…) i usuń data-demo — wtedy wiadomość trafi na e-mail fotografa.
    let sent = form.dataset.demo === 'true';
    if (!sent) {
      try {
        const res = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
        sent = res.ok;
      } catch { sent = false; }
    }
    status.hidden = false;
    status.textContent = sent
      ? `Dziękuję, ${form.name.value.trim()}! Wiadomość wysłana. Odpiszę na ${form.email.value.trim()} w ciągu jednego dnia roboczego.`
      : 'Nie udało się wysłać wiadomości. Sprawdź połączenie z internetem albo napisz bezpośrednio na kontakt@zlotagodzina.pl.';
    if (sent) form.reset(), updateDate();
    btn.disabled = false;
    btn.textContent = 'Wyślij zapytanie';
    status.focus();
  });
})();
