/* Beauty Studio Katrin: menu, cookies, kalkulator lasera, wiadomość do zapisu, mapa po zgodzie. Dane: data/salon.js (window.SALON). */

// Najtańsze pokrycie wybranych stref: pakiety (rozłączne, w całości wybrane) + reszta pojedynczo.
function bestPrice(sel, zones, packs) {
  const price = id => zones.find(z => z.id === id).price;
  const sum = [...sel].reduce((a, id) => a + price(id), 0);
  const usable = packs.filter(p => p.zones.every(z => sel.has(z)));
  let cost = sum, used = [];
  for (let m = 1; m < 1 << usable.length; m++) {
    const taken = new Set(), set = []; let c = 0, ok = true;
    usable.forEach((p, i) => {
      if (!ok || !(m >> i & 1)) return;
      if (p.zones.some(z => taken.has(z))) { ok = false; return; }
      p.zones.forEach(z => taken.add(z)); c += p.price; set.push(p);
    });
    if (!ok) continue;
    sel.forEach(id => { if (!taken.has(id)) c += price(id); });
    if (c < cost) { cost = c; used = set; }
  }
  return { sum, cost, packs: used };
}
if (typeof module === 'object') module.exports = { bestPrice };

if (typeof document !== 'undefined') (() => {
  const S = window.SALON || {}, $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const L = { uk: 'ua' }[document.documentElement.lang] || document.documentElement.lang;
  const I = JSON.parse(($('#i18n') || {}).textContent || '{}');
  const zl = n => n + ' zł';

  // nagłówek i menu
  const hdr = $('#hdr'), burger = $('#burger'), nav = $('#nav');
  const onScroll = () => hdr.classList.toggle('solid', scrollY > 8);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  const setMenu = open => { burger.setAttribute('aria-expanded', open); nav.classList.toggle('open', open); document.body.style.overflow = open ? 'hidden' : ''; };
  burger.addEventListener('click', () => setMenu(burger.getAttribute('aria-expanded') !== 'true'));
  addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { setMenu(false); burger.focus(); } });
  nav.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });

  // cookies: zgoda w localStorage; mapa Google tylko po zgodzie „marketingowe i mapy”
  const KEY = 'katrin-consent', box = $('#cookie'), opts = $('#cookie-opts'), an = $('#ck-an'), mk = $('#ck-mk'), setBtn = $('[data-ck=set]');
  const read = () => { try { return JSON.parse(localStorage.getItem(KEY)); } catch { return null; } };
  const save = c => { localStorage.setItem(KEY, JSON.stringify({ ...c, t: Date.now() })); box.hidden = true; if (c.marketing && mapWanted) showMap(); };
  const openBox = () => { const c = read() || {}; an.checked = !!c.analytics; mk.checked = !!c.marketing; box.hidden = false; };
  box.addEventListener('click', e => {
    const b = e.target.closest('[data-ck]'); if (!b) return;
    if (b.dataset.ck === 'all') save({ analytics: true, marketing: true });
    else if (b.dataset.ck === 'none') save({ analytics: false, marketing: false });
    else if (opts.hidden) { opts.hidden = false; setBtn.textContent = setBtn.dataset.save; setBtn.setAttribute('aria-expanded', 'true'); }
    else save({ analytics: an.checked, marketing: mk.checked });
  });
  $$('[data-cookie-settings]').forEach(b => b.addEventListener('click', () => { openBox(); opts.hidden = false; setBtn.textContent = setBtn.dataset.save; }));
  if (!read()) box.hidden = false;

  // mapa
  const map = $('#map'); let mapWanted = false;
  function showMap() {
    if (!map || map.classList.contains('on')) return;
    map.classList.add('on');
    map.innerHTML = `<iframe title="Google Maps" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=${map.dataset.q}&output=embed"></iframe>`;
  }
  if (map) {
    if ((read() || {}).marketing) showMap();
    map.addEventListener('click', e => {
      if (!e.target.closest('[data-map]')) return;
      // klik = zgoda tylko na mapy, zapisana razem z dotychczasowym wyborem
      const c = read() || { analytics: false }; mapWanted = true; save({ ...c, marketing: true });
    });
  }

  // kalkulator lasera
  const calc = $('[data-calc]');
  if (calc && S.laser_women) {
    const chips = $('#chips', calc), out = $('#calc-out'); let sex = 'women'; const sel = new Set();
    const data = () => sex === 'women' ? [S.laser_women, S.packages_women] : [S.laser_men, S.packages_men];
    const draw = () => {
      const [zones] = data();
      chips.innerHTML = zones.map(z => `<button type="button" class="chip" data-id="${z.id}" aria-pressed="${sel.has(z.id)}">${z[L]} <b>${zl(z.price)}</b></button>`).join('');
      result();
    };
    const result = () => {
      const [zones, packs] = data();
      if (!sel.size) { out.innerHTML = `<p class="note">${I.none}</p>`; return; }
      const r = bestPrice(sel, zones, packs), name = id => zones.find(z => z.id === id)[L];
      const list = [...sel].map(name).join(', ');
      const svc = `${I.laser}: ${list}`;
      out.innerHTML = `<dl><div><dt>${I.zones}</dt><dd>${sel.size}</dd></div>`
        + `<div><dt>${I.sum}</dt><dd class="${r.cost < r.sum ? 'old' : ''}">${zl(r.sum)}</dd></div>`
        + (r.cost < r.sum ? `<div class="calc-total"><dt>${I.best}</dt><dd>${zl(r.cost)}</dd></div>` : '') + `</dl>`
        + (r.cost < r.sum ? `<p class="calc-save">${I.save} ${zl(r.sum - r.cost)}</p><p class="calc-packs">${r.packs.map(p => I.pack + ': ' + p.zones.map(name).join(' + ')).join('<br>')}</p>` : '')
        + `<a class="btn btn-ink" href="../kontakt/?u=${encodeURIComponent(svc)}">${I.go}</a>`;
    };
    chips.addEventListener('click', e => {
      const b = e.target.closest('.chip'); if (!b) return;
      const id = b.dataset.id, z = data()[0].find(x => x.id === id);
      if (sel.has(id)) sel.delete(id); else { sel.add(id); (z.excl || '').split(' ').forEach(x => sel.delete(x)); }
      $$('.chip', chips).forEach(c => c.setAttribute('aria-pressed', sel.has(c.dataset.id)));
      result();
    });
    $$('[data-sex]', calc).forEach(b => b.addEventListener('click', () => {
      sex = b.dataset.sex; sel.clear();
      $$('[data-sex]', calc).forEach(x => x.setAttribute('aria-pressed', x === b));
      draw();
    }));
    if (location.hash === '#mezczyzni') $('[data-sex=men]', calc).click(); else { sel.add('pachy'); sel.add('bikini_gl'); draw(); } // przykład z pakietem od razu widoczny
  }

  // zapis: wiadomość SMS / WhatsApp składana z formularza (bez serwera)
  const form = $('#book');
  if (form) {
    const f = n => form.elements[n], prev = $('#f-prev');
    const u = new URLSearchParams(location.search).get('u');
    if (u) { const o = new Option(u, u, true, true); f('svc').add(o, 1); }
    const msg = () => [I.hello, `${I.svc}: ${f('svc').value || '…'}`, `${I.when}: ${f('day').value}${f('time').selectedIndex ? ', ' + f('time').value.toLowerCase() : ''}`,
      f('note').value.trim() && `${I.note}: ${f('note').value.trim()}`, `${I.name}: ${f('name').value.trim() || '…'}`].filter(Boolean).join('\n');
    const upd = () => { prev.textContent = msg(); };
    form.addEventListener('input', upd); form.addEventListener('change', upd); upd();
    const check = (el, err, text) => {
      const bad = !el.value.trim(); el.setAttribute('aria-invalid', bad); err.hidden = !bad; err.textContent = bad ? text : ''; return !bad;
    };
    form.addEventListener('submit', e => {
      e.preventDefault();
      const ok = [check(f('svc'), $('#e-svc'), I.err_svc), check(f('name'), $('#e-name'), I.err_name)];
      if (ok.includes(false)) { form.querySelector('[aria-invalid=true]').focus(); return; }
      const text = encodeURIComponent(msg());
      location.href = (e.submitter && e.submitter.value === 'wa') ? `${form.dataset.wa}?text=${text}` : `sms:${form.dataset.sms}?&body=${text}`;
    });
  }
})();
