// Reels Szkico ze scenariusza (sceny), 1080×1920, 30 fps, muzyka + SFX. Zasady właściciela wbudowane:
// pierwsza klatka = okładka (nagłówek od razu), bez ramek i kropki REC, tylko Jost, napisy pod ekranem (nie na zrzucie),
// whoosh na każdym cięciu, riser przed planszą, uderzenie na planszy, pop na przycisku i punktach listy, ~-14 LUFS.
//   node studio/tools/reel.js spec.json            (spec: {out, scenes:[...]}, ścieżki względem katalogu repo)
//   node studio/tools/reel.js plan studio/content/plan-30.json [id...]   (wszystkie/wybrane rolki z planu: pole "reel")
// Sceny: title {t:[2 linie], kicker?, photo?} · site {site:'sites/oktan', cap} · phone {site, cap} ·
//        text {t, b?, photo?} · list {t, items:[...]} · end {t, kicker?, cta?}. Każda ma dur (s).
const { chromium } = require('playwright');
const fs = require('node:fs'), path = require('node:path'), os = require('node:os'), { execFileSync } = require('node:child_process');
const { pathToFileURL } = require('node:url');
const ROOT = path.resolve(__dirname, '../..'), FPS = 30;
const furl = p => pathToFileURL(path.resolve(ROOT, p)).href;
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const nb = s => esc(s).replace(/(^|[\s(„])([aiouwzAIOUWZ]) /g, '$1$2 ');

async function shots(b, site, tmp, cache) {
  if (cache[site]) return cache[site];
  const r = {};
  for (const [name, w, h, dpr] of [['d', 1440, 900, 1], ['m', 390, 844, 2]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: dpr });
    await p.goto(furl(path.join(site, 'index.html')), { waitUntil: 'networkidle' });
    await p.addStyleTag({ content: '*{animation:none!important;transition:none!important}[class*=cookie],[id*=cookie]{display:none!important}' });
    await p.evaluate(async () => { document.querySelectorAll('*').forEach(e => { const c = getComputedStyle(e); if (c.opacity === '0') e.style.opacity = 1; if (c.filter.includes('blur')) e.style.filter = 'none'; }); for (let y = 0; y < document.body.scrollHeight; y += 500) { scrollTo(0, y); await new Promise(r => setTimeout(r, 40)); } scrollTo(0, 0); document.querySelectorAll('*').forEach(e => { const c = getComputedStyle(e); if (c.opacity === '0') e.style.opacity = 1; if (c.filter.includes('blur')) e.style.filter = 'none'; if (c.transform !== 'none' && e.classList.contains('rv')) e.style.transform = 'none'; }); });
    await p.waitForTimeout(400);
    const f = path.join(tmp, `${Object.keys(cache).length}-${name}.png`);
    await p.screenshot({ path: f, fullPage: true }); await p.close();
    r[name] = pathToFileURL(f).href;
  }
  return (cache[site] = r);
}

async function render(b, spec) {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'reel-')), cache = {};
  let t0 = 0;
  const S = [];
  for (const s of spec.scenes) {
    const sc = { ...s, a: t0, z: t0 + s.dur };
    if (s.type === 'site' || s.type === 'phone') sc.img = await shots(b, s.site, tmp, cache);
    S.push(sc); t0 += s.dur;
  }
  const T = t0, out = path.resolve(ROOT, spec.out);
  const photo = id => furl(`studio/brand/photos/${id}.webp`);
  const fit = (t, cls) => { const n = Math.max(...t.map(x => x.length)), base = cls === 'big' ? 118 : 92; return Math.round(base * Math.min(1, (cls === 'big' ? 15 : 17) / Math.max(n, 1)) ** 0.85); };
  const head = (t, cls = 'big') => `<h1 class="${cls}" style="font-size:${Math.max(64, fit(t, cls))}px">${t.map((x, i) => i ? `<span>${nb(x)}</span>` : nb(x)).join('')}</h1>`;
  const body = S.map((s, i) => {
    const bg = s.photo ? `<div class="bg" style="background-image:url(${photo(s.photo)})"></div>` : '';
    const k = s.kicker ? `<p class="meta">${nb(s.kicker)}</p>` : '';
    let inner = '';
    if (s.type === 'site') inner = `<div class="scr d"><img src="${s.img.d}"></div><p class="cap">${nb(s.cap || '')}</p>`;
    else if (s.type === 'phone') inner = `<div class="scr m"><img src="${s.img.m}"></div><p class="cap">${nb(s.cap || '')}</p>`;
    else if (s.type === 'list') inner = `<div class="tx">${k}${head(s.t, 'mid')}<ol>${s.items.map(x => `<li>${nb(x)}</li>`).join('')}</ol></div>`;
    else if (s.type === 'end') inner = `<div class="tx">${k}${head(s.t)}<span class="cta">${nb(s.cta || 'Link w bio')}</span></div>`;
    else inner = `<div class="tx">${k}${head(s.t)}${s.b ? `<p class="b">${nb(s.b)}</p>` : ''}</div>`;
    return `<section class="sc ${s.type}" id="s${i}">${bg}${inner}</section>`;
  }).join('');
  const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="${furl('design/fonts/jost/jost.css')}"><style>
  *{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;background:#111213;overflow:hidden;font-family:'Jost Variable';color:#F7F7F5;position:relative}
  .logo{position:absolute;left:100px;top:100px;height:52px;z-index:5}
  .sc{position:absolute;inset:0;opacity:0}
  .bg{position:absolute;inset:0;background:center/cover}.bg::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(17,18,19,.55),rgba(17,18,19,.72) 50%,rgba(17,18,19,.92))}
  .tx{position:absolute;left:100px;right:100px;top:50%;transform:translateY(-50%)}
  .meta{font-size:34px;color:#A4A7AA;margin-bottom:30px}
  .big{font-size:118px;font-weight:540;line-height:1.0;letter-spacing:-.02em}.mid{font-size:92px;font-weight:540;line-height:1.02;letter-spacing:-.02em}
  .big span,.mid span{display:block;color:#A4A7AA}
  .b{font-size:46px;line-height:1.3;color:#D3D5D7;margin-top:40px}
  ol{list-style:none;margin-top:50px;border-top:1px solid rgba(247,247,245,.16)}
  li{font-size:50px;font-weight:500;padding:26px 0;border-bottom:1px solid rgba(247,247,245,.16)}
  .cta{display:inline-block;margin-top:60px;padding:30px 44px;background:#F7F7F5;color:#111213;font-size:44px;font-weight:500;border-radius:3px}
  .scr{position:absolute;overflow:hidden;background:#000;box-shadow:0 30px 80px rgba(0,0,0,.5)}.scr img{position:absolute;left:0;top:0;width:100%}
  .scr.d{left:60px;right:60px;top:240px;height:1060px}
  .scr.m{left:50%;width:520px;margin-left:-260px;top:200px;height:1110px;border-radius:44px;border:10px solid #2A2C2F}
  .cap{position:absolute;left:100px;right:100px;top:1400px;font-size:62px;font-weight:540;line-height:1.1;letter-spacing:-.01em}
  </style></head><body><img class="logo" src="${furl('studio/brand/logo/szkico-lockup-light.svg')}">${body}</body></html>`;
  fs.writeFileSync(path.join(tmp, 'f.html'), html);
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto(pathToFileURL(path.join(tmp, 'f.html')).href, { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300);
  // kontrola: napisy nie wychodzą poza kadr, nagłówki mieszczą się w szerokości
  const over = await p.evaluate(() => [...document.querySelectorAll('.tx,.cap')].filter(e => { e.closest('.sc').style.opacity = 1; const r = e.getBoundingClientRect(); const bad = r.top < 190 || r.bottom > 1820 || e.scrollWidth > e.clientWidth + 2; e.closest('.sc').style.opacity = 0; return bad; }).map(e => e.closest('.sc').id));
  if (over.length) throw new Error(`${spec.out}: tekst wychodzi poza kadr w scenach ${over.join(', ')}`);
  const dims = await p.evaluate(() => [...document.querySelectorAll('.scr img')].map(i => i.naturalHeight / i.naturalWidth));
  const frames = path.join(tmp, 'frames'); fs.mkdirSync(frames);
  for (let i = 0; i < Math.round(T * FPS); i++) {
    await p.evaluate(([t, S, dims]) => {
      const ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
      const seg = (a, z) => Math.min(1, Math.max(0, (t - a) / (z - a)));
      let di = 0;
      S.forEach((s, i) => {
        const el = document.getElementById('s' + i), last = i === S.length - 1;
        const fin = i === 0 ? 1 : seg(s.a, s.a + .35), fout = last ? 1 : 1 - seg(s.z - .3, s.z);
        const o = t >= s.a - .001 && t < s.z + (last ? 1 : 0) ? Math.min(fin, fout) : 0;
        el.style.opacity = o;
        const tx = el.querySelector('.tx'); if (tx) tx.style.filter = i === 0 ? 'none' : `blur(${(1 - fin) * 10}px)`;
        if (s.type === 'site' || s.type === 'phone') {
          const box = el.querySelector('.scr'), img = box.querySelector('img'), r = dims[di++];
          const w = s.type === 'site' ? 960 : 500, h = s.type === 'site' ? 1060 : 1090;
          const max = Math.max(0, Math.min(w * r - h, s.type === 'site' ? 2600 : 3200));
          img.style.transform = `translateY(${-ease(seg(s.a + .4, s.z - .4)) * max}px)`;
          if (s.type === 'phone') box.style.transform = `translateY(${(1 - ease(seg(s.a, s.a + .5))) * 60}px)`;
        }
        if (s.type === 'list') el.querySelectorAll('li').forEach((li, j) => { li.style.opacity = seg(s.a + .5 + j * .45, s.a + .75 + j * .45); });
        if (s.type === 'end') el.querySelector('.cta').style.opacity = seg(s.a + .4, s.a + .7);
      });
    }, [i / FPS, S.map(({ a, z, type }) => ({ a, z, type })), dims]);
    await p.screenshot({ path: path.join(frames, String(i).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 92 });
  }
  await p.close();
  // dźwięk
  const sfx = [['whoosh_air_1', 0.05, -9]];
  const W = ['whoosh_fast_2', 'whoosh_flyby_1', 'swipe_1'], LEAD = { whoosh_fast_2: .22, whoosh_flyby_1: .45, swipe_1: .1 };
  S.forEach((s, i) => {
    if (i && s.type !== 'end') { const w = W[(i - 1) % W.length]; sfx.push([w, Math.max(0, s.a - LEAD[w]), w === 'swipe_1' ? -12 : -7]); }
    if (s.type === 'list') s.items.forEach((_, j) => sfx.push(['pop_soft_1', s.a + .5 + j * .45, -11]));
    if (s.type === 'end') { sfx.push(['riser_short_1', Math.max(0, s.a - .95), -10], ['boom_sub_1', s.a, -6], ['pop_soft_1', s.a + .42, -8]); }
  });
  const V = path.join(ROOT, 'studio/video');
  const ins = ['-i', path.join(V, 'music/holiznacc0-not-it-lofi.mp3')];
  const fx = [`[1:a]atrim=0.4:${T + 0.4},asetpts=PTS-STARTPTS,afade=t=in:d=0.4,afade=t=out:st=${Math.max(0, T - 1.6)}:d=1.6,volume=-8dB[m]`];
  sfx.forEach(([f, t, db], i) => { ins.push('-i', path.join(V, 'sfx', f + '.wav')); fx.push(`[${i + 2}:a]aresample=48000,aformat=channel_layouts=stereo,adelay=${Math.round(t * 1000)}:all=1,volume=${db}dB[s${i}]`); });
  fx.push(`[m]${sfx.map((_, i) => `[s${i}]`).join('')}amix=inputs=${sfx.length + 1}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]`);
  fs.mkdirSync(path.dirname(out), { recursive: true });
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(frames, '%04d.jpg'), ...ins,
    '-filter_complex', fx.join(';'), '-map', '0:v', '-map', '[a]', '-t', String(T),
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', String(FPS), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out]);
  // okładka = pierwsza klatka (JPEG dla Instagram API)
  fs.copyFileSync(path.join(frames, '0000.jpg'), out.replace(/\.mp4$/, '_cover.jpg'));
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('→', path.relative(ROOT, out), `${T}s`);
}

(async () => {
  const a = process.argv.slice(2);
  let specs;
  if (a[0] === 'plan') {
    const plan = JSON.parse(fs.readFileSync(path.resolve(ROOT, a[1]), 'utf8')), ids = a.slice(2);
    specs = plan.items.filter(i => i.reel && (!ids.length || ids.includes(i.id)))
      .map(i => ({ out: `studio/content/out/${i.file}`, scenes: i.reel }));
  } else specs = [JSON.parse(fs.readFileSync(a[0], 'utf8'))];
  const b = await chromium.launch();
  try { for (const s of specs) await render(b, s); } finally { await b.close(); }
})().catch(e => { console.error(e.message || e); process.exit(1); });
