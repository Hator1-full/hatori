/* JoyFleet — interações. Contactos de demonstração: substituir pelos reais. */
(() => {
  const CFG = { wa: '351900000000', email: 'ola@joyfleet.pt' };
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  requestAnimationFrame(() => document.documentElement.classList.add('loaded'));

  /* ---- envio: WhatsApp / e-mail ---- */
  const send = (via, text, subject) => {
    if (via === 'wa') window.open('https://wa.me/' + CFG.wa + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
    else location.href = 'mailto:' + CFG.email + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(text);
  };
  const required = form => {
    let first = null;
    $$('[data-req]', form).forEach(f => {
      const el = $('input,textarea', f);
      const bad = !el.value.trim();
      f.classList.toggle('bad', bad);
      el.setAttribute('aria-invalid', bad);
      if (bad && !first) first = el;
      el.addEventListener('input', () => { if (el.value.trim()) { f.classList.remove('bad'); el.removeAttribute('aria-invalid'); } }, { once: true });
    });
    if (first) first.focus();
    return !first;
  };

  /* ---- menu (telemóvel) ---- */
  const mb = $('.menu-btn'), sheet = $('#sheet');
  const setMenu = on => { mb.setAttribute('aria-expanded', on); mb.setAttribute('aria-label', on ? 'Fechar menu' : 'Abrir menu'); sheet.classList.toggle('on', on); };
  mb.addEventListener('click', () => setMenu(mb.getAttribute('aria-expanded') !== 'true'));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && sheet.classList.contains('on')) { setMenu(false); mb.focus(); } });
  sheet.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });

  /* ---- revelar ao rolar ---- */
  const rv = $$('.rv');
  if ('IntersectionObserver' in window && !reduce) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
    rv.forEach(el => io.observe(el));
  } else rv.forEach(el => el.classList.add('in'));

  /* ---- barra de ação ---- */
  const bar = $('.actionbar');
  const anchor = $('[data-hero-cta]') || $('.page-head');
  if (bar && anchor && 'IntersectionObserver' in window) {
    new IntersectionObserver(([e]) => bar.classList.toggle('on', !e.isIntersecting && e.boundingClientRect.top < 0)).observe(anchor);
  }

  /* ---- rota: a linha acompanha o scroll ---- */
  $$('[data-route]').forEach(ol => {
    const stops = $$('.stop', ol);
    const sec = ol.closest('.route');
    const upd = () => {
      const vh = innerHeight;
      if (window.matchMedia('(max-width:1080px)').matches) {
        stops.forEach(s => s.classList.toggle('on', s.getBoundingClientRect().top < vh * .72));
        return;
      }
      const r = ol.getBoundingClientRect();
      const p = Math.min(1, Math.max(0, (vh * .85 - r.top) / (vh * .55)));
      sec.style.setProperty('--p', reduce ? 1 : p.toFixed(3));
      stops.forEach((s, i) => s.classList.toggle('on', reduce || p >= i / (stops.length - 1) - .001));
    };
    let t = false;
    addEventListener('scroll', () => { if (!t) { t = true; requestAnimationFrame(() => { upd(); t = false; }); } }, { passive: true });
    addEventListener('resize', upd);
    upd();
  });

  /* ---- diálogo "Perguntar por este carro" ---- */
  const dlg = $('#ask');
  let car = null, opener = null;
  const closeDlg = () => { dlg.close(); };
  if (dlg) {
    dlg.addEventListener('close', () => { document.body.classList.remove('lock'); if (opener) opener.focus(); });
    dlg.addEventListener('click', e => { if (e.target === dlg) closeDlg(); });
    $('[data-close]', dlg).addEventListener('click', closeDlg);
    document.addEventListener('click', e => {
      const b = e.target.closest('[data-ask]');
      if (!b) return;
      opener = b;
      car = { name: b.dataset.car, spec: b.dataset.spec, p: b.dataset.p.replace(/&nbsp;| | /g, ' ') };
      $('#ask-t').textContent = car.name;
      $('[data-k=spec]', dlg).textContent = b.dataset.spec;
      $('[data-k=p]', dlg).textContent = car.p;
      const img = $('.ask-top img', dlg); img.src = b.dataset.img; img.alt = car.name;
      $$('.f', dlg).forEach(f => f.classList.remove('bad'));
      document.body.classList.add('lock');
      dlg.showModal();
      const n = $('#ask-n');
      if (matchMedia('(hover:hover)').matches) n.focus(); else $('.x', dlg).focus();
    });
    $$('[data-send]', dlg).forEach(btn => btn.addEventListener('click', () => {
      const form = $('form', dlg);
      if (!required(form)) return;
      const qs = $$('input[name=t]:checked', form).map(i => i.value);
      const msg = $('#ask-m').value.trim();
      const text = `Olá JoyFleet! Tenho interesse no ${car.name} (${car.spec.replace(/ | /g, ' ')}, ${car.p}).` +
        (qs.length ? '\n' + qs.join(' ') : '') + (msg ? '\n\n' + msg : '') + '\n\n' + $('#ask-n').value.trim();
      send(btn.dataset.send, text, 'Pergunta: ' + car.name);
    }));
  }

  /* ---- viaturas: filtros ---- */
  const list = $('[data-list]');
  if (list) {
    const cards = $$('.car', list);
    const fuel = $('#fuel'), sort = $('#sort'), count = $('[data-count]'), empty = $('[data-empty]');
    let type = '';
    const apply = () => {
      let n = 0;
      cards.forEach(c => {
        const ok = (!type || c.dataset.type === type) && (!fuel.value || c.dataset.fuel === fuel.value);
        c.hidden = !ok; if (ok) { n++; c.classList.add('in'); }
      });
      const k = sort.value;
      const by = { pa: (a, b) => a.dataset.price - b.dataset.price, pd: (a, b) => b.dataset.price - a.dataset.price, km: (a, b) => a.dataset.km - b.dataset.km, '': (a, b) => cards.indexOf(a) - cards.indexOf(b) }[k];
      [...cards].sort(by).forEach(c => list.appendChild(c));
      count.textContent = n === 1 ? '1 viatura' : n + ' viaturas';
      empty.classList.toggle('on', n === 0);
      const params = new URLSearchParams();
      if (type) params.set('tipo', type); if (fuel.value) params.set('combustivel', fuel.value); if (k) params.set('ordem', k);
      history.replaceState(null, '', params.toString() ? '?' + params : location.pathname);
    };
    $$('.chip').forEach(ch => ch.addEventListener('click', () => {
      type = ch.dataset.t;
      $$('.chip').forEach(o => o.setAttribute('aria-pressed', o === ch));
      apply();
    }));
    fuel.addEventListener('change', apply); sort.addEventListener('change', apply);
    const u = new URLSearchParams(location.search);
    if (u.get('tipo')) { const ch = $(`.chip[data-t="${CSS.escape(u.get('tipo'))}"]`); if (ch) ch.click(); }
    if (u.get('combustivel')) fuel.value = u.get('combustivel');
    if (u.get('ordem')) sort.value = u.get('ordem');
    if (u.get('combustivel') || u.get('ordem')) apply();
  }

  /* ---- encomenda: pré-visualização da mensagem ---- */
  const order = $('#order');
  if (order) {
    const pv = $('[data-preview]'), len = $('[data-len]');
    const q = new URLSearchParams(location.search).get('q');
    if (q) order.car.value = q.slice(0, 120);
    const val = n => (order[n] && order[n].value || '').trim();
    const sel = n => { const s = order[n]; return s.value ? s.options[s.selectedIndex].text.replace(/ /g, ' ') : ''; };
    const radio = n => { const r = $(`input[name=${n}]:checked`, order); return r && r.value !== 'Indiferente' ? r.value : ''; };
    const build = () => {
      const lines = [];
      lines.push('Olá JoyFleet! Gostava de encomendar um carro.');
      lines.push('');
      lines.push('Carro: ' + (val('car') || '…'));
      const y = val('year'); if (y) lines.push('Ano: a partir de ' + y);
      const k = sel('km'); if (k) lines.push('Quilómetros: ' + k);
      const b = sel('budget'); if (b) lines.push('Orçamento: ' + b);
      const f = radio('fuel'); if (f) lines.push('Combustível: ' + f);
      const g = radio('gear'); if (g) lines.push('Caixa: ' + g);
      const n = val('note'); if (n) lines.push('', n);
      lines.push('', (val('name') || '…') + (val('city') ? ', ' + val('city') : ''));
      return lines.join('\n');
    };
    const render = () => {
      const t = build();
      pv.textContent = t;
      len.textContent = t.split('\n').filter(Boolean).length + ' linhas';
    };
    order.addEventListener('input', render); order.addEventListener('change', render);
    order.addEventListener('submit', e => e.preventDefault());
    render();
    $$('[data-order]').forEach(btn => btn.addEventListener('click', () => {
      if (!required(order)) return;
      send(btn.dataset.order, build(), 'Encomenda: ' + val('car'));
    }));
  }

  /* ---- contacto ---- */
  const msg = $('#msg');
  if (msg) {
    $$('[data-msg]').forEach(btn => btn.addEventListener('click', () => {
      if (!required(msg)) return;
      const topic = $('input[name=topic]:checked', msg).value;
      const text = `Olá JoyFleet! Assunto: ${topic}.\n\n${msg.text.value.trim()}\n\n${msg.name.value.trim()}`;
      send(btn.dataset.msg, text, 'JoyFleet: ' + topic);
    }));
    msg.addEventListener('submit', e => e.preventDefault());
  }

  /* ---- horário: aberto agora? (hora de Lisboa) ---- */
  const hours = $('[data-hours]');
  if (hours) {
    const now = new Date(new Date().toLocaleString('en-US', { timeZone: 'Europe/Lisbon' }));
    const d = now.getDay(), m = now.getHours() * 60 + now.getMinutes();
    let open = false;
    $$('li', hours).forEach(li => {
      const today = li.dataset.days.split(',').map(Number).includes(d);
      li.classList.toggle('today', today);
      if (today && li.dataset.open) {
        const [a, b] = li.dataset.open.split('-').map(x => { const [h, mm] = x.split(':').map(Number); return h * 60 + mm; });
        open = m >= a && m < b;
      }
    });
    const st = $('[data-status]');
    st.textContent = open ? 'Aberto agora' : 'Fechado agora';
    st.classList.toggle('open', open);
  }
})();
