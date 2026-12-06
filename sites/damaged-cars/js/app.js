/* Dentlist — builds pre-filtered damaged-car searches for each marketplace.
   Listings are never copied: every link opens the marketplace's own results page.
   Each builder declares which filters it can put into the URL (`fills`);
   the rest the visitor sets on the marketplace itself. */
(() => {
  const PLN_PER_EUR = 4.432; // NBP, 2 Dec 2026

  const slug = (s) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase()
    .replace(/ł/g, 'l').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
  const words = (...parts) => parts.filter(Boolean).join(' ').trim();
  const qs = (pairs) => {
    const p = pairs.filter(([, v]) => v !== '' && v != null)
      .map(([k, v]) => `${encodeURIComponent(k)}=${encodeURIComponent(v)}`);
    return p.length ? `?${p.join('&')}` : '';
  };
  const path = (...segs) => segs.filter(Boolean).map((s) => `/${s}`).join('');
  const pln = (eur) => (eur ? Math.round(eur * PLN_PER_EUR) : '');

  // f = { make, model, year, price (EUR), km }; make/model already slugged in f.mk / f.md
  // "tested" = opened on the live site on 6 Dec 2026 and returned the right cars.
  const AS24_EU = 'D,A,B,E,F,I,L,NL';
  const autoscout = (f, cy) => `https://www.autoscout24.de/lst${path(f.mk)}` + qs([
    ['atype', 'C'], ['cy', cy], ['damaged_listing', 'damaged-only'],
    ['kwd', f.model], ['fregfrom', f.year], ['priceto', f.price], ['kmto', f.km],
  ]);

  const SITES = [
    // ---------- Poland ----------
    {
      id: 'otomoto', name: 'Otomoto', host: 'otomoto.pl', country: 'pl', kind: 'Classifieds',
      fills: ['damaged', 'model', 'year', 'price', 'km'],
      url: (f) => `https://www.otomoto.pl/osobowe${path(f.mk, f.mk && f.md)}` + qs([
        ['search[filter_enum_damaged]', '1'],
        ['search[filter_float_year:from]', f.year],
        ['search[filter_float_price:to]', pln(f.price)],
        ['search[filter_float_mileage:to]', f.km],
      ]),
    },
    {
      // OLX's own search pages: /samochody/volkswagen/q-golf-uszkodzony/
      id: 'olx', name: 'OLX', host: 'olx.pl', country: 'pl', kind: 'Classifieds',
      fills: ['damaged', 'model', 'year', 'price', 'km'],
      url: (f) => `https://www.olx.pl/motoryzacja/samochody${path(f.mk)}/q-${slug(words(f.mk ? '' : f.make, f.model, 'uszkodzony'))}/` + qs([
        ['search[filter_float_year:from]', f.year],
        ['search[filter_float_price:to]', pln(f.price)],
        ['search[filter_float_milage:to]', f.km],
      ]),
    },
    {
      id: 'allegro', name: 'Allegro', host: 'allegro.pl', country: 'pl', kind: 'Marketplace',
      fills: ['damaged', 'model'],
      url: (f) => 'https://allegro.pl/kategoria/samochody-osobowe-4029' + qs([
        ['string', words(f.make, f.model, 'uszkodzony')],
      ]),
    },
    {
      id: 'allegro-lokalnie', name: 'Allegro Lokalnie', host: 'allegrolokalnie.pl', country: 'pl', kind: 'Classifieds',
      fills: ['damaged', 'model'],
      url: (f) => {
        const q = words(f.make, f.model);
        return q
          ? `https://allegrolokalnie.pl/oferty/motoryzacja/q/${encodeURIComponent(q)}/uszkodzone`
          : 'https://allegrolokalnie.pl/oferty/motoryzacja/samochody-149/uszkodzone';
      },
    },
    {
      // Sprzedajemy's search-by-phrase pages: /temat/vw+golf+uszkodzony
      id: 'sprzedajemy', name: 'Sprzedajemy', host: 'sprzedajemy.pl', country: 'pl', kind: 'Classifieds',
      fills: ['damaged', 'model'],
      url: (f) => `https://sprzedajemy.pl/motoryzacja/samochody-osobowe/temat/${slug(words(f.make, f.model, 'uszkodzony')).replace(/-/g, '+')}`,
    },
    // ---------- Germany ----------
    {
      id: 'autoscout', name: 'AutoScout24', host: 'autoscout24.de', country: 'de', kind: 'Classifieds', tested: true,
      fills: ['damaged', 'model', 'year', 'price', 'km'],
      url: (f) => autoscout(f, 'D'),
    },
    {
      id: 'kleinanzeigen', name: 'Kleinanzeigen', host: 'kleinanzeigen.de', country: 'de', kind: 'Classifieds', tested: true,
      fills: ['damaged', 'model', 'year', 'price', 'km'],
      url: (f) => {
        const mk = f.mk.replace(/-/g, '_');
        const segs = [mk, f.price ? `preis::${f.price}` : '', f.md].filter(Boolean).join('/');
        const attrs = [
          mk && `autos.marke_s:${mk}`,
          'autos.schaden_s:ja',
          f.year && `autos.ez_i:${f.year}%2C`,
          f.km && `autos.km_i:%2C${f.km}`,
        ].filter(Boolean).join('+');
        return `https://www.kleinanzeigen.de/s-autos/${segs ? `${segs}/` : ''}${f.md ? 'k0' : ''}c216+${attrs}`;
      },
    },
    {
      id: 'mobile', name: 'mobile.de', host: 'mobile.de', country: 'de', kind: 'Classifieds',
      fills: ['damaged', 'model'],
      url: (f) => `https://suchen.mobile.de/auto/${[f.mk, f.mk && f.md, 'unfallwagen'].filter(Boolean).join('-')}.html`,
    },
    // ---------- Lithuania ----------
    {
      id: 'autoplius', name: 'Autoplius', host: 'autoplius.lt', country: 'lt', kind: 'Classifieds',
      fills: ['model'],
      url: (f) => 'https://autoplius.lt/skelbimai/naudoti-automobiliai' + qs([
        ['category_id', '2'], ['qt', slug(words(f.make, f.model))],
      ]),
    },
    {
      id: 'autogidas', name: 'Autogidas', host: 'autogidas.lt', country: 'lt', kind: 'Classifieds',
      fills: ['model'],
      url: (f) => `https://autogidas.lt/skelbimai/automobiliai${path(f.mk, f.mk && f.md)}/`,
    },
    {
      id: 'skelbiu', name: 'Skelbiu', host: 'skelbiu.lt', country: 'lt', kind: 'Classifieds',
      fills: ['damaged', 'model'],
      url: (f) => `https://www.skelbiu.lt/paieska/${slug(words(f.make, f.model, 'dauztas'))}/`,
    },
    // ---------- Europe-wide and salvage auctions ----------
    {
      id: 'autoscout-eu', name: 'AutoScout24 Europe', host: 'autoscout24.de', country: 'auction', kind: '8 countries · classifieds', tested: true,
      fills: ['damaged', 'model', 'year', 'price', 'km'],
      url: (f) => autoscout(f, AS24_EU),
    },
    {
      id: 'copart', name: 'Copart Germany', host: 'copart.de', country: 'auction', kind: 'Auction · account needed',
      fills: ['damaged', 'model'],
      url: (f) => {
        const q = words(f.make, f.model);
        return q ? `https://www.copart.de/lotSearchResults?free=true&query=${encodeURIComponent(q)}` : 'https://www.copart.de/en/vehicleFinder';
      },
    },
    {
      id: 'ecarstrade', name: 'eCarsTrade', host: 'ecarstrade.com', country: 'auction', kind: 'Dealer auction · account needed',
      fills: ['damaged'],
      url: () => 'https://ecarstrade.com/pl/selection/damaged',
    },
  ];

  const GROUPS = [
    { id: 'pl', title: 'Poland', note: 'Prices converted to złoty at 4.4320 per euro (NBP, 2 December 2026).' },
    { id: 'de', title: 'Germany', note: 'Prices in euro.' },
    { id: 'lt', title: 'Lithuania', note: 'Prices in euro.' },
    { id: 'auction', title: 'Europe-wide and auctions', note: 'AutoScout24 across 8 countries, plus insurance write-off auctions that need an account to bid.' },
  ];

  const FILTERS = [
    ['damaged', 'Damaged only'],
    ['model', 'Make and model'],
    ['year', 'Year'],
    ['price', 'Price'],
    ['km', 'Mileage'],
  ];

  const ICON_CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>';
  const ICON_DASH = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 12h12"/></svg>';
  const ICON_OUT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/></svg>';

  const form = document.getElementById('search');
  const out = document.getElementById('results-groups');
  const total = document.getElementById('results-count');
  const summary = document.getElementById('results-summary');
  const plnHint = document.getElementById('price-pln');
  const copyBtn = document.getElementById('copy-link');
  const copyStatus = document.getElementById('copy-status');

  const num = (v) => {
    const n = parseInt(String(v).replace(/\s/g, ''), 10);
    return Number.isFinite(n) && n > 0 ? n : '';
  };

  function readForm() {
    const d = new FormData(form);
    const make = (d.get('make') || '').trim();
    const model = (d.get('model') || '').trim();
    const countries = d.getAll('country');
    return {
      make, model, mk: slug(make), md: slug(model),
      year: num(d.get('year')), price: num(d.get('price')), km: num(d.get('km')),
      countries,
    };
  }

  function fillForm(params) {
    for (const key of ['make', 'model', 'year', 'price', 'km']) {
      if (params.has(key)) form.elements[key].value = params.get(key);
    }
    if (params.has('in')) {
      const set = new Set(params.get('in').split(','));
      form.querySelectorAll('input[name="country"]').forEach((c) => { c.checked = set.has(c.value); });
    }
  }

  function syncUrl(f) {
    const p = new URLSearchParams();
    if (f.make) p.set('make', f.make);
    if (f.model) p.set('model', f.model);
    if (f.year) p.set('year', f.year);
    if (f.price) p.set('price', f.price);
    if (f.km) p.set('km', f.km);
    if (f.countries.length !== 4) p.set('in', f.countries.join(','));
    const s = p.toString();
    try { history.replaceState(null, '', s ? `?${s}#results` : location.pathname); } catch { /* sandboxed viewer */ }
  }

  function describe(f) {
    const bits = [];
    bits.push(words(f.make, f.model) || 'Any make');
    if (f.year) bits.push(`from ${f.year}`);
    if (f.price) bits.push(`up to €${f.price.toLocaleString('en-GB')}`);
    if (f.km) bits.push(`under ${f.km.toLocaleString('en-GB')} km`);
    return bits.join(', ');
  }

  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  function card(site, f) {
    const asked = { damaged: true, model: !!f.make, year: !!f.year, price: !!f.price, km: !!f.km };
    const chips = FILTERS.filter(([k]) => k === 'damaged' || asked[k]).map(([k, label]) => {
      const ok = site.fills.includes(k);
      return `<li class="${ok ? 'on' : 'off'}">${ok ? ICON_CHECK : ICON_DASH}<span>${label}${ok ? '' : '<span class="sr"> (set on the site)</span>'}</span></li>`;
    }).join('');
    const missing = FILTERS.some(([k]) => asked[k] && !site.fills.includes(k));
    return `<article class="site">
      <header class="site-head">
        <span class="mono" aria-hidden="true">${esc(site.name.slice(0, 2))}</span>
        <div><h4>${esc(site.name)}</h4><p>${esc(site.host)} · ${esc(site.kind)}</p></div>
      </header>
      <ul class="chips" aria-label="Filters applied">${chips}</ul>
      ${missing ? '<p class="hint">Grey filters: set them on the site after it opens.</p>' : ''}
      <a class="btn btn-open" href="${esc(site.url(f))}" target="_blank" rel="noopener noreferrer">Open ${esc(site.name)} results ${ICON_OUT}<span class="sr"> (opens in a new tab)</span></a>
    </article>`;
  }

  function render() {
    const f = readForm();
    plnHint.textContent = f.price ? `≈ ${pln(f.price).toLocaleString('pl-PL')} zł on Polish sites` : 'Converted to złoty for Polish sites';
    let count = 0;
    out.innerHTML = GROUPS.filter((g) => f.countries.includes(g.id)).map((g) => {
      const list = SITES.filter((s) => s.country === g.id);
      count += list.length;
      return `<section class="group" aria-labelledby="g-${g.id}">
        <div class="group-head">
          <h3 id="g-${g.id}">${g.title} <span class="count">${list.length} sites</span></h3>
          <p class="muted">${g.note}</p>
        </div>
        <div class="site-grid">${list.map((s) => card(s, f)).join('')}</div>
      </section>`;
    }).join('') || '<p class="empty">Pick at least one country above to see marketplaces.</p>';
    total.textContent = count;
    summary.textContent = describe(f);
    return f;
  }

  const params = new URLSearchParams(location.search);
  fillForm(params);
  render();

  form.addEventListener('input', () => syncUrl(render()));
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    syncUrl(render());
    document.getElementById('results').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  });
  form.addEventListener('reset', () => setTimeout(() => { syncUrl(render()); }, 0));

  copyBtn.addEventListener('click', async () => {
    syncUrl(readForm());
    try {
      await navigator.clipboard.writeText(location.href);
      copyStatus.textContent = 'Link copied. Send it to anyone to open this exact search.';
    } catch {
      copyStatus.textContent = `Copy this link: ${location.href}`;
    }
  });
})();
