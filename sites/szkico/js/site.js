/* Szkico: menu, odsłanianie, baner cookies, kalkulator, formularz. Dane: data/config.js (window.SZKICO). */
(() => {
  const C = window.SZKICO || {}, $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const zl = n => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, '\u00a0') + '\u00a0zł';

  // nagłówek i menu
  const hdr = $('#hdr'), burger = $('#burger'), nav = $('#nav');
  const onScroll = () => hdr.classList.toggle('solid', scrollY > 40);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  burger.addEventListener('click', () => {
    const open = burger.getAttribute('aria-expanded') !== 'true';
    burger.setAttribute('aria-expanded', open); nav.classList.toggle('open', open); hdr.classList.toggle('menu', open);
  });
  addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) burger.click(); });

  // odsłanianie przy przewijaniu („ostrzenie”)
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
  $$('.rv').forEach((el, i) => { el.style.transitionDelay = (i % 4) * 70 + 'ms'; io.observe(el); });

  // ceny i kontakt z konfiguracji
  if (C.prices) $$('[data-price]').forEach(el => { const v = C.prices[el.dataset.price]; if (v != null) el.textContent = el.dataset.prefix + zl(v) + el.dataset.suffix; });
  const ct = C.contact || {};
  $$('[data-contact]').forEach(el => {
    const k = el.dataset.contact, v = ct[k];
    if (!v) { if (k !== 'email') el.hidden = true; return; }
    if (k === 'email') { el.href = 'mailto:' + v; el.textContent = v; }
    else if (k === 'phone') { el.innerHTML = `<a href="tel:${v.replace(/\s/g, '')}">${v}</a>`; }
    else if (k === 'instagram') { el.href = v; el.hidden = false; el.target = '_blank'; el.rel = 'noopener'; }
    else el.textContent = v;
  });
  $$('[data-contact-wrap]').forEach(el => { el.hidden = !ct[el.dataset.contactWrap]; });

  // cookies: zgoda w localStorage, analityka tylko po zgodzie
  const KEY = 'szkico-consent', box = $('#cookie'), opts = $('#cookie-opts'), an = $('#ck-an'), mk = $('#ck-mk'), setBtn = $('[data-ck=set]');
  const read = () => { try { return JSON.parse(localStorage.getItem(KEY)); } catch { return null; } };
  const apply = c => {
    if (c && c.analytics && C.analytics && C.analytics.ga4 && !window.gtag) {
      const s = document.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + C.analytics.ga4; document.head.appendChild(s);
      window.dataLayer = window.dataLayer || []; window.gtag = function () { dataLayer.push(arguments); };
      gtag('js', new Date()); gtag('config', C.analytics.ga4, { anonymize_ip: true });
    }
    // Meta Pixel: tylko po zgodzie „marketingowe”
    if (c && c.marketing && C.analytics && C.analytics.metaPixel && !window.fbq) {
      const n = window.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
      n.queue = []; n.loaded = true; n.version = '2.0'; window._fbq = n;
      const s = document.createElement('script'); s.async = true; s.src = 'https://connect.facebook.net/en_US/fbevents.js'; document.head.appendChild(s);
      fbq('init', C.analytics.metaPixel); fbq('track', 'PageView');
    }
  };
  // źródło wejścia z reklamy (utm) zapamiętane na czas wizyty, trafia do treści zapytania
  const utm = new URLSearchParams(location.search);
  if (utm.get('utm_campaign')) sessionStorage.setItem('szkico-utm', ['utm_source', 'utm_campaign', 'utm_content'].map(k => utm.get(k) || '-').join(' / '));
  const save = c => { localStorage.setItem(KEY, JSON.stringify({ ...c, t: Date.now() })); box.hidden = true; apply(c); };
  const show = () => { const c = read() || {}; an.checked = !!c.analytics; mk.checked = !!c.marketing; box.hidden = false; };
  box.addEventListener('click', e => {
    const b = e.target.closest('[data-ck]'); if (!b) return;
    if (b.dataset.ck === 'all') save({ analytics: true, marketing: true });
    else if (b.dataset.ck === 'none') save({ analytics: false, marketing: false });
    else if (opts.hidden) { opts.hidden = false; setBtn.textContent = 'Zapisz wybór'; setBtn.setAttribute('aria-expanded', 'true'); }
    else save({ analytics: an.checked, marketing: mk.checked });
  });
  $$('[data-cookie-settings]').forEach(b => b.addEventListener('click', () => { show(); opts.hidden = false; setBtn.textContent = 'Zapisz wybór'; }));
  const saved = read(); if (saved) apply(saved); else box.hidden = false;

  // kalkulator ceny strony
  const calc = $('#calc');
  if (calc) {
    const pod = $('#pod');
    const upd = () => {
      let once = 0, month = 0; const items = [];
      const n = Math.max(0, Math.min(30, parseInt(pod.value, 10) || 0)); if (String(n) !== pod.value) pod.value = n;
      $$('input:checked', calc).forEach(i => {
        const v = +i.dataset.cost; if (!v) return;
        i.dataset.unit ? month += v : once += v;
        items.push(i.value + ': ' + zl(v) + (i.dataset.unit || ''));
      });
      if (n) { once += n * +pod.dataset.cost; items.push(`${pod.dataset.label}: ${n} × ${zl(+pod.dataset.cost)}`); }
      $('#c-once').textContent = zl(once); $('#c-month').textContent = zl(month);
      $('#c-send').href = '../kontakt/?zestaw=' + encodeURIComponent(items.join('; '));
    };
    $$('[data-step]', calc).forEach(b => b.addEventListener('click', () => { pod.value = (parseInt(pod.value, 10) || 0) + +b.dataset.step; upd(); }));
    calc.addEventListener('input', upd); calc.addEventListener('change', upd); upd();
  }

  // formularz kontaktowy
  const f = $('#lead');
  if (f) {
    const q = new URLSearchParams(location.search), st = $('#lead-status'), hint = $('#contact-hint');
    if (q.get('temat')) $$('[name=temat]', f).forEach(i => { if (i.value === q.get('temat')) i.checked = true; });
    if (q.get('zestaw')) f.wiadomosc.value = 'Interesuje mnie: ' + q.get('zestaw') + '.\n\n';
    f.addEventListener('submit', async e => {
      e.preventDefault(); st.className = 'status'; st.textContent = '';
      $$('[aria-invalid]', f).forEach(i => i.removeAttribute('aria-invalid')); hint.classList.remove('err');
      const email = f.email.value.trim(), tel = f.telefon.value.replace(/[\s-]/g, '');
      let bad = null;
      if (!f.imie.value.trim()) { bad = f.imie; st.textContent = 'Podaj imię.'; }
      if (!email && !tel) { hint.classList.add('err'); hint.textContent = 'Podaj e-mail lub telefon, żebyśmy mogli odpowiedzieć.'; bad = bad || f.email; f.email.setAttribute('aria-invalid', 'true'); }
      if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { f.email.setAttribute('aria-invalid', 'true'); bad = bad || f.email; st.textContent = 'Sprawdź adres e-mail.'; }
      if (tel && !/^\+?\d{7,15}$/.test(tel)) { f.telefon.setAttribute('aria-invalid', 'true'); bad = bad || f.telefon; st.textContent = 'Sprawdź numer telefonu.'; }
      if (!f.zgoda.checked) { bad = bad || f.zgoda; st.textContent = st.textContent || 'Zaznacz zgodę na kontakt.'; }
      if (!f.imie.value.trim()) f.imie.setAttribute('aria-invalid', 'true');
      if (bad) { st.classList.add('err'); st.textContent = st.textContent || 'Uzupełnij zaznaczone pola.'; bad.focus(); return; }
      if (f.botcheck.value) return;
      const tematy = $$('[name=temat]:checked', f).map(i => i.value).join(', ') || 'nie wybrano';
      const text = `Imię: ${f.imie.value}\nFirma: ${f.firma.value}\nE-mail: ${email}\nTelefon: ${tel}\nTemat: ${tematy}\nObecna strona: ${f.link.value}\nŹródło: ${sessionStorage.getItem('szkico-utm') || 'bezpośrednio'}\n\n${f.wiadomosc.value}`;
      const key = C.form && C.form.web3formsKey;
      const lead = () => { if (window.fbq) fbq('track', 'Lead'); if (window.gtag) gtag('event', 'generate_lead'); };
      if (!key) {
        location.href = `mailto:${ct.email}?subject=${encodeURIComponent('Zapytanie ze strony: ' + tematy)}&body=${encodeURIComponent(text)}`;
        lead(); st.classList.add('ok'); st.textContent = 'Otwieramy Twój program pocztowy z gotową wiadomością.'; return;
      }
      const btn = f.querySelector('button[type=submit]'); btn.disabled = true; st.textContent = 'Wysyłanie…';
      try {
        const r = await fetch('https://api.web3forms.com/submit', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
          body: JSON.stringify({ access_key: key, subject: 'Szkico: ' + tematy, from_name: 'Strona Szkico', message: text, botcheck: '' }) });
        if (!r.ok) throw 0;
        f.reset(); lead(); st.classList.add('ok'); st.textContent = 'Dziękujemy. Odpowiemy zwykle w ciągu jednego dnia roboczego.';
      } catch { st.classList.add('err'); st.textContent = `Nie udało się wysłać. Napisz bezpośrednio: ${ct.email}`; }
      btn.disabled = false;
    });
  }
})();
