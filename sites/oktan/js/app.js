(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const CARS = window.OKTAN_CARS;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const app = $('#app');

  /* ---------- wejście ---------- */
  const start = () => requestAnimationFrame(() => requestAnimationFrame(() => app.classList.add('ready')));
  const heroImg = $('.hero-media img');
  if (heroImg.complete) start(); else { heroImg.addEventListener('load', start, { once: true }); setTimeout(start, 1500); }

  /* ---------- nagłówek ---------- */
  const top = $('#top'), mbar = $('#mbar'), hero = $('.hero'), book = $('#rezerwacja');
  let lastY = scrollY;
  const onScroll = () => {
    const y = scrollY, past = y > hero.offsetHeight - 80;
    top.classList.toggle('solid', past);
    top.classList.toggle('hide', past && y > lastY + 4 && !document.body.classList.contains('nav-open'));
    if (y < lastY - 4) top.classList.remove('hide');
    lastY = y;
    const b = book.getBoundingClientRect();
    mbar.classList.toggle('off', y < innerHeight * .8 || (b.top < innerHeight && b.bottom > 0));
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* ---------- menu mobilne ---------- */
  const burger = $('.burger'), drawer = $('#drawer');
  const setNav = open => {
    document.body.classList.toggle('nav-open', open);
    burger.setAttribute('aria-expanded', open); burger.setAttribute('aria-label', open ? 'Zamknij menu' : 'Otwórz menu');
    drawer.setAttribute('aria-hidden', !open);
    if (open) top.classList.remove('hide');
  };
  burger.addEventListener('click', () => setNav(!document.body.classList.contains('nav-open')));
  $$('#drawer a').forEach(a => a.addEventListener('click', () => setNav(false)));
  addEventListener('keydown', e => { if (e.key === 'Escape') setNav(false); });

  /* ---------- zmieniające się modele w nagłówku ---------- */
  const rot = $('#rot'), words = $$('span', rot);
  let wi = 0;
  const fit = () => { rot.style.width = words[wi].offsetWidth + 'px'; };
  rot.style.transition = 'width .9s cubic-bezier(.16,1,.3,1)';
  document.fonts?.ready.then(fit); fit(); addEventListener('resize', fit);
  if (!reduce) setInterval(() => {
    if (document.hidden) return;
    const prev = words[wi]; wi = (wi + 1) % words.length;
    prev.classList.remove('on'); prev.classList.add('out');
    words[wi].classList.remove('out'); words[wi].classList.add('on');
    setTimeout(() => prev.classList.remove('out'), 1000);
    fit();
  }, 2600);

  /* ---------- paralaksa zdjęcia w hero ---------- */
  if (!reduce) {
    let ticking = false;
    addEventListener('scroll', () => {
      if (ticking) return; ticking = true;
      requestAnimationFrame(() => {
        const y = Math.min(scrollY, innerHeight);
        if (app.classList.contains('ready')) heroImg.style.transform = `translateY(${y * .25}px) scale(${1 + y / innerHeight * .06})`;
        ticking = false;
      });
    }, { passive: true });
  }

  /* ---------- flota: poziome przewijanie ---------- */
  const fleet = $('#flota'), pin = $('.fleet-pin'), track = $('#track'), prog = $('#prog');
  const wideMQ = matchMedia('(min-width: 901px)');
  const sizeFleet = () => {
    if (!wideMQ.matches) { fleet.style.height = ''; track.style.transform = ''; return; }
    const dist = Math.max(0, track.scrollWidth - innerWidth);
    fleet.style.height = (innerHeight + dist) + 'px';
    moveFleet();
  };
  const moveFleet = () => {
    if (!wideMQ.matches) return;
    const r = fleet.getBoundingClientRect(), dist = Math.max(0, track.scrollWidth - innerWidth);
    const p = Math.min(1, Math.max(0, -r.top / Math.max(1, fleet.offsetHeight - innerHeight)));
    track.style.transform = `translate3d(${-p * dist}px,0,0)`;
    prog.style.setProperty('--p', p.toFixed(4));
  };
  addEventListener('scroll', () => requestAnimationFrame(moveFleet), { passive: true });
  addEventListener('resize', sizeFleet); wideMQ.addEventListener('change', sizeFleet);
  addEventListener('load', sizeFleet); sizeFleet();

  /* ---------- liczniki ---------- */
  const count = el => {
    const raw = el.dataset.count, dec = raw.includes(','), end = parseFloat(raw.replace(',', '.'));
    if (reduce) return;
    const t0 = performance.now(), dur = 1400;
    const step = t => {
      const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 4), v = end * e;
      el.textContent = dec ? v.toFixed(1).replace('.', ',') : Math.round(v);
      if (k < 1) requestAnimationFrame(step); else el.textContent = raw;
    };
    requestAnimationFrame(step);
  };

  /* ---------- pojawianie się ---------- */
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    e.target.classList.add('in'); io.unobserve(e.target);
  }), { rootMargin: '0px 0px -8% 0px' });
  $$('.rv, .clip').forEach(el => io.observe(el));
  const cio = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    $$('[data-count]', e.target).forEach(count); cio.unobserve(e.target);
  }), { threshold: .4 });
  $$('.car').forEach(c => cio.observe(c));

  /* ---------- warunki (akordeon) ---------- */
  $$('.qa button').forEach(b => b.addEventListener('click', () => {
    const qa = b.parentElement, open = !qa.classList.contains('open');
    qa.classList.toggle('open', open); b.setAttribute('aria-expanded', open);
  }));

  /* ---------- kalendarz dostępności ---------- */
  const DAY = 864e5;
  const today = new Date(); today.setHours(0, 0, 0, 0);
  const key = d => `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`;
  const addDays = (d, n) => new Date(d.getFullYear(), d.getMonth(), d.getDate() + n);
  const dayDiff = (a, b) => Math.round((b - a) / DAY);
  // zajęte dni (dane testowe): stałe dla danego auta, generowane od dzisiaj na 5 miesięcy
  const seeded = s => { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return () => ((h = Math.imul(h ^ (h >>> 15), 2246822507) ^ Math.imul(h ^ (h >>> 13), 3266489909)) >>> 0) / 4294967296; };
  const busy = {};
  Object.keys(CARS).forEach(id => {
    const rnd = seeded(id + today.getFullYear() + today.getMonth()), set = new Set();
    let d = addDays(today, Math.floor(rnd() * 3));
    while (dayDiff(today, d) < 155) {
      const len = 1 + Math.floor(rnd() * 4);
      for (let i = 0; i < len; i++) set.add(key(addDays(d, i)));
      d = addDays(d, len + 3 + Math.floor(rnd() * 10));
    }
    busy[id] = set;
  });

  const monthsEl = $('#months'), msg = $('#cal-msg'), prevB = $('#cal-prev'), nextB = $('#cal-next');
  const MONTHS = ['styczeń', 'luty', 'marzec', 'kwiecień', 'maj', 'czerwiec', 'lipiec', 'sierpień', 'wrzesień', 'październik', 'listopad', 'grudzień'];
  const MON_GEN = ['stycznia', 'lutego', 'marca', 'kwietnia', 'maja', 'czerwca', 'lipca', 'sierpnia', 'września', 'października', 'listopada', 'grudnia'];
  const DOW = ['Pn', 'Wt', 'Śr', 'Cz', 'Pt', 'Sb', 'Nd'];
  let car = 'gt3', view = new Date(today.getFullYear(), today.getMonth(), 1), sel = { a: null, b: null };
  const maxView = new Date(today.getFullYear(), today.getMonth() + 4, 1);
  const isBusy = d => busy[car].has(key(d));
  const fmtD = d => `${d.getDate()} ${MON_GEN[d.getMonth()]}`;

  const render = () => {
    monthsEl.innerHTML = '';
    for (let m = 0; m < 2; m++) {
      const first = new Date(view.getFullYear(), view.getMonth() + m, 1);
      const box = document.createElement('div'); box.className = 'month';
      box.innerHTML = `<h4>${MONTHS[first.getMonth()]} ${first.getFullYear()}</h4><div class="dow" aria-hidden="true">${DOW.map(d => `<span>${d}</span>`).join('')}</div>`;
      const grid = document.createElement('div'); grid.className = 'days'; grid.setAttribute('role', 'grid');
      const lead = (first.getDay() + 6) % 7;
      for (let i = 0; i < lead; i++) grid.appendChild(document.createElement('span'));
      const n = new Date(first.getFullYear(), first.getMonth() + 1, 0).getDate();
      for (let i = 1; i <= n; i++) {
        const d = new Date(first.getFullYear(), first.getMonth(), i), b = document.createElement('button');
        b.type = 'button'; b.className = 'day'; b.textContent = i; b.dataset.t = d.getTime();
        const past = d < today, bz = !past && isBusy(d);
        let label = `${i} ${MON_GEN[d.getMonth()]}`;
        if (past) { b.classList.add('past'); b.disabled = true; label += ', niedostępny'; }
        else if (bz) { b.classList.add('busy'); b.disabled = true; label += ', zajęty'; }
        else label += ', wolny';
        if (+d === +today) b.classList.add('today');
        if (sel.a && +d === +sel.a) b.classList.add('start');
        if (sel.b ? +d === +sel.b : (sel.a && +d === +sel.a)) b.classList.add('end');
        if (sel.a && sel.b && d > sel.a && d < sel.b) b.classList.add('in');
        if (sel.a && (+d === +sel.a || (sel.b && d >= sel.a && d <= sel.b))) b.setAttribute('aria-pressed', 'true');
        b.setAttribute('aria-label', label);
        grid.appendChild(b);
      }
      box.appendChild(grid); monthsEl.appendChild(box);
    }
    prevB.disabled = view <= new Date(today.getFullYear(), today.getMonth(), 1);
    nextB.disabled = view >= maxView;
  };

  const rangeFree = (a, b) => { for (let d = a; d <= b; d = addDays(d, 1)) if (isBusy(d)) return false; return true; };
  monthsEl.addEventListener('click', e => {
    const b = e.target.closest('.day'); if (!b || b.disabled) return;
    const d = new Date(+b.dataset.t);
    msg.textContent = '';
    if (!sel.a || sel.b) sel = { a: d, b: null };
    else if (d < sel.a) sel = { a: d, b: null };
    else if (!rangeFree(sel.a, d)) { msg.textContent = 'W tym zakresie są zajęte dni. Wybierz krótszy termin albo inne daty.'; sel = { a: d, b: null }; }
    else sel.b = d;
    render(); summary();
    const again = $$('.day', monthsEl).find(x => +x.dataset.t === +d); again?.focus();
  });
  prevB.addEventListener('click', () => { view = new Date(view.getFullYear(), view.getMonth() - 1, 1); render(); });
  nextB.addEventListener('click', () => { view = new Date(view.getFullYear(), view.getMonth() + 1, 1); render(); });

  /* ---------- wybór auta ---------- */
  const setCar = id => {
    car = id; $$('input[name="car"]').forEach(i => { i.checked = i.value === id; });
    if (sel.a && !rangeFree(sel.a, sel.b || sel.a)) { sel = { a: null, b: null }; msg.textContent = 'Wybrany termin jest zajęty dla tego auta. Zaznacz nowe daty.'; }
    render(); summary();
  };
  $$('input[name="car"]').forEach(i => i.addEventListener('change', () => setCar(i.value)));
  $$('[data-pick]').forEach(a => a.addEventListener('click', () => setCar(a.dataset.pick)));

  /* ---------- podsumowanie i cena ---------- */
  const zl = n => String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' zł';
  const r10 = n => Math.round(n / 10) * 10;
  const days = () => sel.a ? Math.max(1, dayDiff(sel.a, sel.b || sel.a)) : 0;
  const dob = n => n === 1 ? 'doba' : (n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 10 || n % 100 >= 20)) ? 'doby' : 'dób';
  /* godzina odbioru: sloty z godzin pracy w dniu odbioru + własna godzina z dopłatą */
  const hourSel = $('#f-hour'), timeWrap = $('#time-wrap'), timeIn = $('#f-time'), hourHint = $('#hour-hint'), timeErr = $('#e-time');
  const OPEN = { 1: [9, 20], 2: [9, 20], 3: [9, 20], 4: [9, 20], 5: [9, 20], 6: [10, 16] };
  const DAYS_LOC = ['w niedzielę', 'w poniedziałek', 'we wtorek', 'w środę', 'w czwartek', 'w piątek', 'w sobotę'];
  const OTHER = 'inna', OFF_FEE = 100;
  let hoursFor = null;
  const syncTime = () => { timeWrap.hidden = hourSel.value !== OTHER; };
  const fillHours = () => {
    const wd = sel.a ? sel.a.getDay() : -1;
    if (hoursFor === wd) return; hoursFor = wd;
    const prev = hourSel.value, o = OPEN[wd === -1 ? 1 : wd], opts = [];
    if (o) for (let h = o[0]; h < o[1]; h++) opts.push(`${h}:00`);
    hourSel.innerHTML = opts.map(v => `<option>${v}</option>`).join('') + `<option value="${OTHER}">Inna godzina…</option>`;
    hourSel.value = opts.includes(prev) || prev === OTHER ? prev : (o ? (opts.includes('16:00') ? '16:00' : opts[opts.length - 1]) : OTHER);
    hourHint.textContent = wd === -1 ? 'Salon: Pn–Pt 9:00–20:00, Sb 10:00–16:00.' : o ? `Salon ${DAYS_LOC[wd]} czynny ${o[0]}:00–${o[1]}:00.` : 'W niedzielę salon jest zamknięty: wybierz własną godzinę (z dopłatą).';
    syncTime();
  };
  const pickupTime = () => hourSel.value === OTHER ? timeIn.value : hourSel.value;
  const offHours = () => {
    if (hourSel.value !== OTHER || !timeIn.value) return false;
    const o = OPEN[sel.a ? sel.a.getDay() : 1]; if (!o) return true;
    const [h, m] = timeIn.value.split(':').map(Number), t = h + m / 60;
    return t < o[0] || t >= o[1];
  };
  hourSel.addEventListener('change', () => { syncTime(); summary(); if (!timeWrap.hidden) timeIn.focus(); });
  timeIn.addEventListener('input', () => { timeErr.classList.toggle('show', false); timeIn.setAttribute('aria-invalid', 'false'); summary(); });
  const addrWrap = $('#addr-wrap');
  const syncAddr = () => { addrWrap.hidden = $('input[name="pickup"]:checked').value !== 'dowoz'; };

  const calc = () => {
    const c = CARS[car], n = days(), rate = n >= 7 ? r10(c.p * .8) : n >= 3 ? r10(c.p * .9) : c.p;
    const dowoz = $('input[name="pickup"]:checked').value === 'dowoz' ? 150 : 0;
    const off = offHours() ? OFF_FEE : 0;
    return { c, n, rate, dowoz, off, total: n * rate + dowoz + off };
  };
  const summary = () => {
    fillHours();
    const { c, n, rate, dowoz, off, total } = calc();
    $('#s-img').src = c.img; $('#s-name').textContent = c.n;
    $('#s-dates').textContent = !sel.a ? 'Wybierz daty w kalendarzu' : !sel.b || +sel.b === +sel.a ? `Odbiór ${fmtD(sel.a)}, zwrot następnego dnia. Zaznacz dzień zwrotu, jeśli chcesz dłużej.` : `Odbiór ${fmtD(sel.a)}, zwrot ${fmtD(sel.b)}`;
    const lines = [];
    if (n) {
      lines.push([`${n} ${dob(n)} × ${zl(c.p)}`, zl(n * c.p)]);
      if (rate < c.p) lines.push([`Rabat ${n >= 7 ? '20' : '10'}% za dłuższy wynajem`, `−${zl(n * (c.p - rate))}`]);
      lines.push([`Limit kilometrów`, `${String(n * 250).replace(/\B(?=(\d{3})+(?!\d))/g, ' ')} km`]);
    }
    if (dowoz) lines.push(['Podstawienie w Warszawie', zl(dowoz)]);
    if (off) lines.push([`Odbiór poza godzinami pracy (${timeIn.value})`, zl(off)]);
    $('#s-lines').innerHTML = lines.map(([a, b]) => `<li><span>${a}</span><b>${b}</b></li>`).join('');
    $('#s-total').textContent = n ? zl(total) : '—';
    $('#s-note').textContent = `Kaucja zwrotna ${zl(c.k)}, pobierana przy odbiorze.`;
  };
  $$('input[name="pickup"]').forEach(i => i.addEventListener('change', () => { syncAddr(); summary(); }));

  /* ---------- formularz ---------- */
  const form = $('#form'), done = $('#done');
  const rules = {
    name: v => v.trim().length >= 3 && /\s/.test(v.trim()),
    tel: v => v.replace(/\D/g, '').replace(/^48/, '').length === 9,
    mail: v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()),
  };
  const check = n => {
    const el = form.elements[n], ok = rules[n](el.value), err = $('#e-' + n);
    el.setAttribute('aria-invalid', !ok); err.classList.toggle('show', !ok);
    if (!ok) el.setAttribute('aria-describedby', err.id); else el.removeAttribute('aria-describedby');
    return ok;
  };
  Object.keys(rules).forEach(n => form.elements[n].addEventListener('blur', e => { if (e.target.value) check(n); }));
  form.addEventListener('submit', e => {
    e.preventDefault();
    const fErr = $('#e-form'); fErr.classList.remove('show');
    let first = null;
    Object.keys(rules).forEach(n => { if (!check(n) && !first) first = form.elements[n]; });
    ['age', 'rodo'].forEach(n => { const ok = form.elements[n].checked; $('#c-' + n).setAttribute('aria-invalid', !ok); if (!ok && !first) first = form.elements[n]; });
    if (hourSel.value === OTHER && !timeIn.value) { timeIn.setAttribute('aria-invalid', 'true'); timeErr.classList.add('show'); if (!first) first = timeIn; }
    if (!sel.a) { fErr.textContent = 'Zaznacz w kalendarzu dzień odbioru.'; fErr.classList.add('show'); if (!first) { monthsEl.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' }); return; } }
    if (first) { if (!fErr.classList.contains('show')) { fErr.textContent = 'Uzupełnij zaznaczone pola.'; fErr.classList.add('show'); } first.focus(); return; }
    const btn = $('#send'); btn.disabled = true; btn.firstChild.textContent = 'Wysyłanie… ';
    setTimeout(() => {
      const { c, n, total } = calc();
      $('#done-txt').textContent = `${c.n}: odbiór ${fmtD(sel.a)}, zwrot ${fmtD(addDays(sel.a, n))} (${n} ${dob(n)}), godzina ${pickupTime()}${$('input[name="pickup"]:checked').value === 'dowoz' ? (form.elements.addr.value.trim() ? ', pod adres ' + form.elements.addr.value.trim() : ', z podstawieniem') : ', w salonie'}, razem ${zl(total)}. Oddzwonimy na numer ${form.elements.tel.value.trim()}, żeby potwierdzić termin. To strona demonstracyjna: zapytanie nie zostało nigdzie wysłane.`;
      form.style.display = 'none'; done.classList.add('show'); done.focus();
      btn.disabled = false; btn.firstChild.textContent = 'Wyślij zapytanie o rezerwację ';
    }, 900);
  });
  ['age', 'rodo'].forEach(n => form.elements[n].addEventListener('change', () => $('#c-' + n).removeAttribute('aria-invalid')));
  $('#again').addEventListener('click', () => { form.reset(); sel = { a: null, b: null }; hoursFor = null; syncAddr(); render(); summary(); done.classList.remove('show'); form.style.display = ''; });

  /* ---------- status otwarcia w stopce ---------- */
  const st = $('#status'), now = new Date(), wd = now.getDay(), h = now.getHours() + now.getMinutes() / 60;
  const open = (wd >= 1 && wd <= 5 && h >= 9 && h < 20) || (wd === 6 && h >= 10 && h < 16);
  st.classList.toggle('open', open); st.textContent = open ? `Teraz otwarte, do ${wd === 6 ? '16:00' : '20:00'}` : 'Teraz zamknięte';

  render(); summary();
})();
