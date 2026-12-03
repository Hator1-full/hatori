(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const fmt = (n) => String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ' ');

  // Menu mobilne
  const toggle = $('.nav-toggle');
  const nav = $('#nav');
  if (toggle && nav) {
    const set = (open) => { toggle.setAttribute('aria-expanded', String(open)); nav.classList.toggle('open', open); };
    toggle.addEventListener('click', () => set(toggle.getAttribute('aria-expanded') !== 'true'));
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') set(false); });
  }

  $$('[data-year]').forEach((el) => { el.textContent = new Date().getFullYear(); });

  // Rata: annuitet, 9,9% rocznie
  const RATE = 0.099 / 12;
  const monthly = (loan, n) => (loan <= 0 ? 0 : loan * RATE / (1 - Math.pow(1 + RATE, -n)));
  $$('[data-rate]').forEach((el) => { el.textContent = fmt(monthly(Number(el.dataset.rate) * 0.8, 60)); });

  // Segmentowe przełączniki (radiogroup)
  const segInit = (group, onChange) => {
    const btns = $$('button', group);
    const select = (b, focus) => {
      btns.forEach((x) => { const on = x === b; x.setAttribute('aria-checked', String(on)); x.tabIndex = on ? 0 : -1; });
      if (focus) b.focus();
      onChange(b.dataset.v);
    };
    btns.forEach((b) => { b.tabIndex = b.getAttribute('aria-checked') === 'true' ? 0 : -1; });
    group.addEventListener('click', (e) => { const b = e.target.closest('button'); if (b) select(b); });
    group.addEventListener('keydown', (e) => {
      const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
      if (!d) return;
      e.preventDefault();
      const i = btns.findIndex((x) => x.getAttribute('aria-checked') === 'true');
      select(btns[(i + d + btns.length) % btns.length], true);
    });
    return { set: (v) => { const b = btns.find((x) => x.dataset.v === v) || btns[0]; select(b); } };
  };

  // Filtry samochodów
  const list = $('#cars');
  const form = $('#filters');
  if (list && form) {
    const cards = $$('.car', list);
    const total = cards.length;
    const state = { nadwozie: '', paliwo: '', cena: '', sort: 'new' };
    const params = new URLSearchParams(location.search);
    Object.keys(state).forEach((k) => { if (params.has(k)) state[k] = params.get(k); });
    const sorters = {
      new: (a, b) => b.dataset.yr - a.dataset.yr || a.dataset.km - b.dataset.km,
      cheap: (a, b) => a.dataset.price - b.dataset.price,
      exp: (a, b) => b.dataset.price - a.dataset.price,
      km: (a, b) => a.dataset.km - b.dataset.km,
    };
    const word = (n) => (n === 1 ? 'auto' : (n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 10 || n % 100 >= 20)) ? 'auta' : 'aut');
    const apply = () => {
      let shown = 0;
      cards.forEach((c) => {
        const ok = (!state.nadwozie || c.dataset.body === state.nadwozie)
          && (!state.paliwo || c.dataset.fuel === state.paliwo)
          && (!state.cena || Number(c.dataset.price) <= Number(state.cena));
        c.hidden = !ok;
        if (ok) shown += 1;
      });
      cards.slice().sort(sorters[state.sort] || sorters.new).forEach((c) => list.appendChild(c));
      $('#count').innerHTML = `Pokazujemy <b>${shown}</b> z ${total} ${word(total)}`;
      $('#empty').hidden = shown > 0;
      const dirty = state.nadwozie || state.paliwo || state.cena;
      $('#reset').hidden = !dirty;
      const q = new URLSearchParams();
      Object.entries(state).forEach(([k, v]) => { if (v && !(k === 'sort' && v === 'new')) q.set(k, v); });
      history.replaceState(null, '', `${location.pathname}${q.toString() ? `?${q}` : ''}${location.hash}`);
    };
    const seg = segInit($('.seg', form), (v) => { state.nadwozie = v; apply(); });
    ['paliwo', 'cena', 'sort'].forEach((k) => {
      const el = form.elements[k];
      if (state[k] && el.querySelector(`option[value="${CSS.escape(state[k])}"]`)) el.value = state[k]; else if (k !== 'sort') state[k] = '';
      el.addEventListener('change', () => { state[k] = el.value; apply(); });
    });
    form.addEventListener('submit', (e) => e.preventDefault());
    $('#reset').addEventListener('click', () => {
      form.elements.paliwo.value = ''; form.elements.cena.value = '';
      state.paliwo = ''; state.cena = '';
      seg.set('');
    });
    seg.set(['suv', 'kombi', 'hatchback', 'sedan'].includes(state.nadwozie) ? state.nadwozie : '');
  }

  // Kalkulator rat na stronie auta
  const calc = $('form[data-calc]');
  if (calc) {
    const price = $('#k-price');
    const down = $('#k-down');
    const downR = $('#k-down-range');
    const months = $('#k-months');
    const err = $('#k-down-err');
    const btns = $$('.seg-months button', calc);
    const num = (el) => Math.max(0, Math.round(Number(String(el.value).replace(/\s/g, '').replace(',', '.')) || 0));
    const mies = (n) => (n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 10 || n % 100 >= 20) ? 'miesiące' : 'miesięcy');
    const run = () => {
      const p = num(price);
      let d = num(down);
      const tooMuch = d > p;
      err.classList.toggle('show', tooMuch);
      down.setAttribute('aria-invalid', String(tooMuch));
      if (tooMuch) d = p;
      const n = Number(months.value);
      const loan = p - d;
      const r = monthly(loan, n);
      $('#k-down-pct').textContent = `${p ? Math.round(d / p * 100) : 0}% ceny`;
      $('#k-months-out').textContent = `${n} ${mies(n)}`;
      btns.forEach((b) => b.setAttribute('aria-pressed', String(Number(b.dataset.m) === n)));
      $('#k-rate').textContent = fmt(r);
      $('#k-loan').textContent = `${fmt(loan)} zł`;
      $('#k-int').textContent = `${fmt(Math.max(0, r * n - loan))} zł`;
      $('#k-total').textContent = `${fmt(r * n)} zł`;
      $('#k-ask').href = `kontakt.html?usluga=finansowanie&auto=${calc.dataset.auto}&cena=${p}&wklad=${d}&okres=${n}`;
    };
    const fromPct = () => { down.value = Math.round(num(price) * Number(downR.value) / 100 / 100) * 100; };
    downR.addEventListener('input', () => { fromPct(); run(); });
    down.addEventListener('input', () => { const p = num(price); downR.value = p ? Math.min(70, Math.round(num(down) / p * 20) * 5) : 0; run(); });
    price.addEventListener('input', () => { fromPct(); run(); });
    months.addEventListener('input', run);
    btns.forEach((b) => b.addEventListener('click', () => { months.value = b.dataset.m; run(); }));
    calc.addEventListener('submit', (e) => e.preventDefault());
    run();
  }

  // Podnawigacja usług — podświetlenie aktywnej sekcji
  const sub = $$('.subnav a');
  if (sub.length) {
    const secs = sub.map((a) => $(a.hash)).filter(Boolean);
    let raf = 0;
    const mark = () => {
      raf = 0;
      const mid = innerHeight * 0.4;
      const cur = secs.filter((s) => s.getBoundingClientRect().top <= mid && s.getBoundingClientRect().bottom > mid).pop();
      sub.forEach((a) => a.classList.toggle('on', !!cur && a.hash === `#${cur.id}`));
    };
    addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(mark); }, { passive: true });
    mark();
  }

  // Pomoc drogowa — lokalizacja SMS-em
  const locBtn = $('#share-loc');
  if (locBtn) {
    const status = $('#loc-status');
    if (!('geolocation' in navigator)) locBtn.hidden = true;
    locBtn.addEventListener('click', () => {
      status.textContent = 'Ustalamy Twoją lokalizację…';
      navigator.geolocation.getCurrentPosition((pos) => {
        const { latitude: la, longitude: lo } = pos.coords;
        const body = `Potrzebuję pomocy drogowej. Moja lokalizacja: https://maps.google.com/?q=${la.toFixed(5)},${lo.toFixed(5)}`;
        status.textContent = 'Gotowe — otwieramy SMS z Twoją lokalizacją.';
        location.href = `sms:+48600000024${/iPhone|iPad|Mac/.test(navigator.userAgent) ? '&' : '?'}body=${encodeURIComponent(body)}`;
      }, () => {
        status.textContent = 'Nie udało się pobrać lokalizacji. Zadzwoń i podaj adres lub numer drogi.';
      }, { enableHighAccuracy: true, timeout: 10000 });
    });
  }

  // Otwarte teraz? (czas lokalny Łodzi)
  const open = $('[data-open]');
  if (open) {
    const parts = new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Warsaw', weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' })
      .formatToParts(new Date()).reduce((a, p) => (a[p.type] = p.value, a), {});
    const m = Number(parts.hour) * 60 + Number(parts.minute);
    const d = parts.weekday;
    const isOpen = (['Mon', 'Tue', 'Wed', 'Thu', 'Fri'].includes(d) && m >= 480 && m < 1080) || (d === 'Sat' && m >= 540 && m < 840);
    open.textContent = isOpen ? '● Teraz otwarte' : 'Teraz zamknięte — zostaw wiadomość';
    open.classList.toggle('is-open', isOpen);
  }

  // Formularz — temat i auto z adresu, walidacja
  const f = $('form[data-demo]');
  if (f) {
    const q = new URLSearchParams(location.search);
    const pick = (sel, v) => { if (v && sel.querySelector(`option[value="${CSS.escape(v)}"]`)) sel.value = v; };
    pick(f.service, q.get('usluga'));
    pick(f.auto, q.get('auto'));
    if (q.get('okres') && f.msg && !f.msg.value) {
      const n = (v) => fmt(Number(v) || 0);
      f.msg.value = `Proszę o ofertę kredytu: cena ${n(q.get('cena'))} zł, wkład własny ${n(q.get('wklad'))} zł, okres ${Number(q.get('okres')) || ''} mies.`;
    }
    const rules = [['name', (v) => v.trim().length > 1], ['tel', (v) => v.replace(/\D/g, '').length >= 9]];
    const check = (name, ok) => {
      const el = f.elements[name];
      const err = document.getElementById(`e-${name}`);
      el.setAttribute('aria-invalid', String(!ok));
      if (err) { err.classList.toggle('show', !ok); if (!ok) el.setAttribute('aria-describedby', err.id); else el.removeAttribute('aria-describedby'); }
      return ok;
    };
    rules.forEach(([n, fn]) => f.elements[n].addEventListener('blur', (e) => { if (e.target.value) check(n, fn(e.target.value)); }));
    f.addEventListener('submit', (e) => {
      e.preventDefault();
      let first = null;
      rules.forEach(([n, fn]) => { if (!check(n, fn(f.elements[n].value)) && !first) first = f.elements[n]; });
      if (!check('rodo', f.rodo.checked) && !first) first = f.rodo;
      const st = $('.form-status', f);
      if (first) { first.focus(); st.textContent = ''; return; }
      st.textContent = 'Dziękujemy! To wersja demo — wiadomość nie została wysłana.';
      f.reset();
    });
  }

  // Delikatne pojawianie się
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const els = $$('.svc, .review, .values li, .steps li, .price-list li');
    const io = new IntersectionObserver((es) => es.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } }), { rootMargin: '0px 0px -6% 0px' });
    els.forEach((el) => { el.classList.add('reveal'); io.observe(el); });
  }
})();
