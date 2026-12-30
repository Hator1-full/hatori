/* Szkico: menu, odsłanianie, baner cookies, kalkulator, formularz. Dane: data/config.js (window.SZKICO). */
(() => {
  const C = window.SZKICO || {}, $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const EN = document.documentElement.lang === 'en', t = (pl, en) => EN ? en : pl, ROOT = new URL('../', document.currentScript.src);
  const zl = n => { const s = String(n).replace(/\B(?=(\d{3})+(?!\d))/g, t('\u00a0', ',')); return t(s + '\u00a0zł', '$' + s); }, PRICES = t(C.prices, C.pricesEn);

  // nagłówek i menu
  const hdr = $('#hdr'), burger = $('#burger'), nav = $('#nav');
  const h3 = $('.hero3d');
  const onScroll = () => { const over = h3 && scrollY < h3.offsetHeight - 76; hdr.classList.toggle('night', !!over && scrollY > 40); hdr.classList.toggle('solid', !over && scrollY > 40); };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  burger.addEventListener('click', () => {
    const open = burger.getAttribute('aria-expanded') !== 'true';
    burger.setAttribute('aria-expanded', open); nav.classList.toggle('open', open); hdr.classList.toggle('menu', open);
  });
  nav.addEventListener('click', e => { if (e.target.closest('a') && nav.classList.contains('open')) burger.click(); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) burger.click(); });

  // zakładki na stronie usług: adres z # otwiera właściwą część, bez JS widać wszystkie
  const tabs = $$('.tabs a');
  if (tabs.length) {
    const show = () => {
      const el = location.hash.length > 1 && document.getElementById(location.hash.slice(1)), p = el && el.closest('.panel');
      if (!p) return;
      $$('.panel').forEach(x => { x.classList.toggle('on', x === p); if (x !== p) $$('video', x).forEach(v => v.pause()); });
      tabs.forEach(a => p.querySelector(a.hash) ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
      el.scrollIntoView({ behavior: 'instant' });
    };
    addEventListener('hashchange', show); show();
  }

  // odsłanianie przy przewijaniu („ostrzenie”)
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
  $$('.rv').forEach((el, i) => { el.style.transitionDelay = (i % 4) * 70 + 'ms'; io.observe(el); });

  // pierwszy ekran 3D: moduł dopiero po załadowaniu strony; bez WebGL, przy ograniczonym ruchu lub oszczędzaniu danych zostaje obraz
  const hero = $('.hero3d');
  if (hero) {
    const cv = $('#scene'), base = cv.dataset.base;
    hero.style.setProperty('--tb', $('.hero-in').offsetHeight + 'px');
    const still = () => { hero.classList.add('still'); cv.remove(); const i = new Image(); i.className = 'hero-still'; i.alt = ''; i.src = base + (innerWidth < 861 ? 'still-m.webp' : 'still.webp'); $('.hero-pin').prepend(i); };
    const gl = () => { try { return !!document.createElement('canvas').getContext('webgl2'); } catch { return false; } };
    if (matchMedia('(prefers-reduced-motion:reduce)').matches || (navigator.connection || {}).saveData || !gl()) still();
    else {
      // moduł i tekstury pobierają się równolegle, scena rusza po załadowaniu strony
      ['ok-bg', 'ok-ui', 'ok-sk-bg', 'ok-sk-ui', 'ok-m', 'znak'].forEach(n => { const i = new Image(); i.crossOrigin = 'anonymous'; i.src = base + n + '.webp'; });
      const mod = import(new URL('js/hero3d.js', ROOT)); mod.catch(() => {});
      const go = () => mod.then(m => m.start(hero, cv, base)).catch(still);
      document.readyState === 'complete' ? go() : addEventListener('load', go);
    }
  }

  // karty prac: obrót za kursorem i przewijanie strony w ramce
  if (matchMedia('(hover:hover) and (prefers-reduced-motion:no-preference)').matches) $$('.work').forEach(w => {
    const t = $('.tilt', w), box = $('.shot', t); let tall;
    w.addEventListener('pointerenter', () => {
      if (tall) return;
      tall = new Image(); tall.alt = ''; tall.className = 'tall'; tall.onload = () => { box.append(tall); tall.style.setProperty('--dy', box.clientHeight - tall.offsetHeight + 'px'); requestAnimationFrame(() => tall.classList.add('on')); }; tall.src = t.dataset.tall;
    });
    w.addEventListener('pointermove', e => { const r = w.getBoundingClientRect(); t.style.setProperty('--ry', ((e.clientX - r.left) / r.width - .5) * 9 + 'deg'); t.style.setProperty('--rx', (.5 - (e.clientY - r.top) / r.height) * 7 + 'deg'); });
    w.addEventListener('pointerleave', () => { t.style.setProperty('--rx', '0deg'); t.style.setProperty('--ry', '0deg'); });
  });

  // realizacje: film z ekranu rusza po najechaniu, na telefonie zostaje obraz
  if (matchMedia('(hover:hover) and (prefers-reduced-motion:no-preference)').matches) $$('.praca').forEach(w => {
    const v = $('video', w);
    v.addEventListener('playing', () => v.classList.add('on'));
    w.addEventListener('pointerenter', () => v.play().catch(() => {}));
    w.addEventListener('pointerleave', () => { v.pause(); v.classList.remove('on'); });
  });

  // przed i po
  const ba = $('#ba');
  if (ba) {
    const inp = $('input', ba), set = v => ba.style.setProperty('--x', v + '%'); let touched = false;
    ['input', 'pointerdown', 'focus'].forEach(n => inp.addEventListener(n, () => { touched = true; set(inp.value); }));
    // jednorazowy ruch suwaka pokazuje, że da się go przesunąć
    if (!matchMedia('(prefers-reduced-motion:reduce)').matches) new IntersectionObserver((es, o) => { if (!es[0].isIntersecting) return; o.disconnect(); let t0;
      const step = t => { if (touched) return; t0 = t0 || t; const k = Math.min(1, (t - t0) / 2600), e = k < .5 ? 90 - 82 * (1 - Math.cos(k * 2 * Math.PI)) / 2 : 8 + 34 * (1 - Math.cos((k - .5) * 2 * Math.PI)) / 2; set(e); if (k < 1) requestAnimationFrame(step); }; requestAnimationFrame(step); }, { threshold: .5 }).observe(ba);
  }

  // filmy: jeden naraz, sterowanie pojawia się po starcie
  $$('.film-box').forEach(b => {
    const v = $('video', b), btn = $('.play', b);
    btn.addEventListener('click', () => { v.controls = true; btn.hidden = true; v.play(); v.focus(); });
    v.addEventListener('play', () => $$('video').forEach(o => o !== v && o.pause()));
    v.addEventListener('ended', () => { v.controls = false; btn.hidden = false; v.load(); });
  });

  // ceny i kontakt z konfiguracji
  if (PRICES) $$('[data-price]').forEach(el => { const v = PRICES[el.dataset.price]; if (v != null) el.textContent = el.dataset.prefix + zl(v) + el.dataset.suffix; });
  const ct = C.contact || {};
  $$('[data-contact]').forEach(el => {
    const k = el.dataset.contact, v = (EN && ct[k + 'En']) || ct[k];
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
  const save = c => { try { localStorage.setItem(KEY, JSON.stringify({ ...c, t: Date.now() })); } catch {} box.hidden = true; apply(c); };
  const show = () => { const c = read() || {}; an.checked = !!c.analytics; mk.checked = !!c.marketing; box.hidden = false; };
  box.addEventListener('click', e => {
    const b = e.target.closest('[data-ck]'); if (!b) return;
    if (b.dataset.ck === 'all') save({ analytics: true, marketing: true });
    else if (b.dataset.ck === 'none') save({ analytics: false, marketing: false });
    else if (opts.hidden) { opts.hidden = false; setBtn.textContent = t('Zapisz wybór', 'Save choice'); setBtn.setAttribute('aria-expanded', 'true'); }
    else save({ analytics: an.checked, marketing: mk.checked });
  });
  $$('[data-cookie-settings]').forEach(b => b.addEventListener('click', () => { show(); opts.hidden = false; setBtn.textContent = t('Zapisz wybór', 'Save choice'); }));
  const saved = read(); if (saved) apply(saved); else box.hidden = false;

  // kalkulator ceny strony
  const calc = $('#calc');
  if (calc) {
    const pod = $('#pod'), send = $('#c-send'), to = send.getAttribute('href');
    const upd = () => {
      let once = 0, month = 0; const items = [];
      const n = pod ? Math.max(0, Math.min(30, parseInt(pod.value, 10) || 0)) : 0; if (pod && String(n) !== pod.value) pod.value = n;
      $$('input:checked', calc).forEach(i => {
        const v = +i.dataset.cost; if (!v) return;
        i.dataset.unit ? month += v : once += v;
        items.push(i.value + ': ' + zl(v) + (i.dataset.unit || ''));
      });
      if (n) { once += n * +pod.dataset.cost; items.push(`${pod.dataset.label}: ${n} × ${zl(+pod.dataset.cost)}`); }
      $('#c-once').textContent = zl(once); if ($('#c-month')) $('#c-month').textContent = zl(month);
      send.href = to + '?zestaw=' + encodeURIComponent(items.join('; '));
    };
    $$('[data-step]', calc).forEach(b => b.addEventListener('click', () => { pod.value = (parseInt(pod.value, 10) || 0) + +b.dataset.step; upd(); }));
    calc.addEventListener('input', upd); calc.addEventListener('change', upd); upd();
  }

  // formularz kontaktowy
  const f = $('#lead');
  if (f) {
    const q = new URLSearchParams(location.search), st = $('#lead-status'), hint = $('#contact-hint');
    if (q.get('temat')) $$('[name=temat]', f).forEach(i => { if (i.value === q.get('temat')) i.checked = true; });
    if (q.get('zestaw')) f.wiadomosc.value = t('Interesuje mnie: ', 'I’m interested in: ') + q.get('zestaw') + '.\n\n';
    f.addEventListener('submit', async e => {
      e.preventDefault(); st.className = 'status'; st.textContent = '';
      $$('[aria-invalid]', f).forEach(i => i.removeAttribute('aria-invalid')); hint.classList.remove('err');
      const email = f.email.value.trim(), tel = f.telefon.value.replace(/[\s-]/g, '');
      let bad = null;
      const v = n => f[n] ? f[n].value.trim() : ''; // krótki formularz (test/) nie ma wszystkich pól
      if (f.imie && !v('imie')) { bad = f.imie; st.textContent = t('Podaj imię.', 'Enter your name.'); }
      if (!email && !tel) { hint.classList.add('err'); hint.textContent = t('Podaj e-mail lub telefon, żebyśmy mogli odpowiedzieć.', 'Leave an email or a phone number so we can reply.'); bad = bad || f.email; f.email.setAttribute('aria-invalid', 'true'); }
      if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { f.email.setAttribute('aria-invalid', 'true'); bad = bad || f.email; st.textContent = t('Sprawdź adres e-mail.', 'Check the email address.'); }
      if (tel && !/^\+?\d{7,15}$/.test(tel)) { f.telefon.setAttribute('aria-invalid', 'true'); bad = bad || f.telefon; st.textContent = t('Sprawdź numer telefonu.', 'Check the phone number.'); }
      if (!f.zgoda.checked) { bad = bad || f.zgoda; st.textContent = st.textContent || t('Zaznacz zgodę na kontakt.', 'Tick the box to agree to be contacted.'); }
      if (f.link.required && !/^\S+\.\S{2,}$/.test(v('link'))) { f.link.setAttribute('aria-invalid', 'true'); bad = f.link; st.textContent = t('Podaj adres strony, np. mojafirma.pl.', 'Enter the website address.'); }
      if (f.imie && !v('imie')) f.imie.setAttribute('aria-invalid', 'true');
      if (bad) { st.classList.add('err'); st.textContent = st.textContent || t('Uzupełnij zaznaczone pola.', 'Complete the marked fields.'); bad.focus(); return; }
      if (f.botcheck.value) return;
      const tematy = $$('[name=temat]:checked', f).map(i => i.value).join(', ') || 'nie wybrano';
      const text = `Imię: ${v('imie')}\nFirma: ${v('firma')}\nE-mail: ${email}\nTelefon: ${tel}\nTemat: ${tematy}\nObecna strona: ${v('link')}\nŹródło: ${sessionStorage.getItem('szkico-utm') || 'bezpośrednio'}\n\n${v('wiadomosc')}`;
      const key = C.form && C.form.web3formsKey;
      const lead = () => { if (window.fbq) fbq('track', 'Lead'); if (window.gtag) gtag('event', 'generate_lead'); };
      if (!key) {
        location.href = `mailto:${ct.email}?subject=${encodeURIComponent('Zapytanie ze strony: ' + tematy)}&body=${encodeURIComponent(text)}`;
        lead(); st.classList.add('ok'); st.textContent = t('Otwieramy Twój program pocztowy z gotową wiadomością.', 'Opening your email app with the message ready.'); return;
      }
      const btn = f.querySelector('button[type=submit]'); btn.disabled = true; st.textContent = t('Wysyłanie…', 'Sending…');
      try {
        const r = await fetch('https://api.web3forms.com/submit', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
          body: JSON.stringify({ access_key: key, subject: 'Szkico: ' + tematy, from_name: 'Strona Szkico', message: text, botcheck: '' }) });
        if (!r.ok) throw 0;
        f.reset(); lead(); st.classList.add('ok'); st.textContent = t('Dziękujemy. Odpowiemy zwykle w ciągu jednego dnia roboczego.', 'Thank you. We usually reply within one working day.');
      } catch { st.classList.add('err'); st.textContent = t('Nie udało się wysłać. Napisz bezpośrednio: ', 'Could not send. Please write to us directly: ') + ct.email; }
      btn.disabled = false;
    });
  }
})();
