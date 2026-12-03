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
      const keep = params.get('rata');
      if (keep) q.set('rata', keep);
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

  // Kalkulator raty
  const calc = $('.calc');
  if (calc) {
    const car = $('#c-car');
    const price = $('#c-price');
    const priceWrap = $('#c-price-wrap');
    const down = $('#c-down');
    let months = 60;
    const run = () => {
      const opt = car.selectedOptions[0];
      const custom = !opt.value;
      priceWrap.hidden = !custom;
      const p = custom ? Math.max(0, Number(price.value) || 0) : Number(opt.dataset.price);
      const dp = p * Number(down.value) / 100;
      $('#c-down-out').textContent = `${down.value}% · ${fmt(dp)} zł`;
      $('#c-rate').textContent = fmt(monthly(p - dp, months));
      $('#c-loan').textContent = `${fmt(p - dp)} zł`;
      $('#c-dp').textContent = `${fmt(dp)} zł`;
      $('#c-ask').href = `kontakt.html?usluga=finansowanie${custom ? '' : `&auto=${opt.value}`}`;
    };
    segInit($('#c-months'), (v) => { months = Number(v); run(); });
    [car, price, down].forEach((el) => el.addEventListener('input', run));
    car.addEventListener('change', run);
    const pre = new URLSearchParams(location.search).get('rata');
    if (pre && car.querySelector(`option[value="${CSS.escape(pre)}"]`)) car.value = pre;
    run();
    // Przycisk „Rata” na karcie na tej samej stronie
    $$('[data-calc]').forEach((a) => a.addEventListener('click', (e) => {
      e.preventDefault();
      car.value = a.dataset.calc; run();
      $('#rata').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
      car.focus({ preventScroll: true });
    }));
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
