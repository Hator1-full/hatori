(() => {
  // Menu mobilne
  const toggle = document.querySelector('.nav-toggle');
  const nav = document.getElementById('nav');
  if (toggle && nav) {
    const set = (open) => { toggle.setAttribute('aria-expanded', String(open)); nav.classList.toggle('open', open); };
    toggle.addEventListener('click', () => set(toggle.getAttribute('aria-expanded') !== 'true'));
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') set(false); });
  }

  // Rok w stopce
  document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = new Date().getFullYear(); });

  // Przełącznik wielkości auta — ceny
  const fmt = (n) => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
  let size = 0;
  try { size = Number(localStorage.getItem('polysk-size')) || 0; } catch (e) { /* brak storage */ }
  const groups = document.querySelectorAll('.size-toggle');
  const apply = (s, animate) => {
    size = s;
    groups.forEach((g) => g.querySelectorAll('button').forEach((b) => {
      const on = Number(b.dataset.size) === s;
      b.setAttribute('aria-checked', String(on));
      b.tabIndex = on ? 0 : -1;
    }));
    document.querySelectorAll('[data-prices]').forEach((p) => {
      const v = p.dataset.od + fmt(p.dataset.prices.split('|')[s]);
      const pv = p.querySelector('.pv');
      if (!animate) { pv.textContent = v; return; }
      p.classList.add('is-changing');
      setTimeout(() => { pv.textContent = v; p.classList.remove('is-changing'); }, 160);
    });
    try { localStorage.setItem('polysk-size', String(s)); } catch (e) { /* brak storage */ }
  };
  groups.forEach((g) => {
    g.addEventListener('click', (e) => { const b = e.target.closest('button'); if (b) apply(Number(b.dataset.size), true); });
    g.addEventListener('keydown', (e) => {
      const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
      if (!d) return;
      e.preventDefault();
      const n = (size + d + 3) % 3;
      apply(n, true);
      g.querySelector(`[data-size="${n}"]`).focus();
    });
  });
  if (groups.length) apply(size, false);

  // Otwarte teraz? (czas lokalny Poznania)
  const opens = document.querySelectorAll('[data-open]');
  if (opens.length) {
    const parts = new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Warsaw', weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' })
      .formatToParts(new Date()).reduce((a, p) => (a[p.type] = p.value, a), {});
    const m = Number(parts.hour) * 60 + Number(parts.minute);
    const d = parts.weekday;
    const isOpen = (['Mon', 'Tue', 'Wed', 'Thu', 'Fri'].includes(d) && m >= 480 && m < 1080) || (d === 'Sat' && m >= 540 && m < 840);
    opens.forEach((open) => {
      open.textContent = isOpen ? 'Teraz otwarte' : 'Teraz zamknięte — zostaw wiadomość';
      open.classList.toggle('is-open', isOpen);
    });
  }

  // Formularz — wybór usługi z adresu i walidacja
  const form = document.querySelector('form[data-demo]');
  if (form) {
    const svc = new URLSearchParams(location.search).get('usluga');
    if (svc && form.service.querySelector(`option[value="${CSS.escape(svc)}"]`)) form.service.value = svc;
    const rules = [
      ['name', (v) => v.trim().length > 1],
      ['tel', (v) => v.replace(/\D/g, '').length >= 9],
    ];
    const check = (name, ok) => {
      const el = form.elements[name];
      const err = document.getElementById(`e-${name}`);
      el.setAttribute('aria-invalid', String(!ok));
      if (err) { err.classList.toggle('show', !ok); if (!ok) el.setAttribute('aria-describedby', err.id); }
      return ok;
    };
    rules.forEach(([n, fn]) => form.elements[n].addEventListener('blur', (e) => { if (e.target.value) check(n, fn(e.target.value)); }));
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      let first = null;
      rules.forEach(([n, fn]) => { if (!check(n, fn(form.elements[n].value)) && !first) first = form.elements[n]; });
      if (!check('rodo', form.rodo.checked) && !first) first = form.rodo;
      const status = form.querySelector('.form-status');
      if (first) { first.focus(); status.textContent = ''; return; }
      status.textContent = 'Dziękujemy! To wersja demo — wiadomość nie została wysłana.';
      form.reset();
    });
  }

  // Suwak przed / po
  document.querySelectorAll('.ba').forEach((ba) => {
    const r = ba.querySelector('.ba-range');
    const set = () => ba.style.setProperty('--pos', r.value + '%');
    r.addEventListener('input', set); set();
  });

  // Delikatne pojawianie się sekcji
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const els = document.querySelectorAll('.svc, .steps li, .review, .pr, .mosaic figure');
    const io = new IntersectionObserver((es) => es.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } }), { rootMargin: '0px 0px -8% 0px' });
    els.forEach((el) => { el.classList.add('reveal'); io.observe(el); });
  }
})();
