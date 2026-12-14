// Reels „realizacja w 16 s”: przewijanie prawdziwej strony (komputer + telefon) w kadrze 1080×1920, napisy, plansza końcowa.
//   node studio/tools/make_reel.js sites/oktan "Wynajem aut sportowych" studio/video/out/reel-oktan.mp4
// Wymaga ffmpeg. Dźwięk: muzyka studio/video/music + efekty studio/video/sfx (CC0, patrz studio/video/CREDITS.md).
const { chromium } = require('playwright');
const fs = require('node:fs'), path = require('node:path'), { execFileSync } = require('node:child_process');
const { pathToFileURL } = require('node:url');

(async () => {
  const [siteDir, niche, out] = process.argv.slice(2);
  const ROOT = path.resolve(__dirname, '../..');
  const tmp = fs.mkdtempSync(path.join(require('node:os').tmpdir(), 'reel-'));
  const b = await chromium.launch();
  const url = pathToFileURL(path.resolve(siteDir, 'index.html')).href;
  // 1. zrzuty całej strony
  for (const [name, w, h, dpr] of [['d', 1440, 900, 1], ['m', 390, 844, 2]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: dpr });
    await p.goto(url, { waitUntil: 'networkidle' });
    await p.addStyleTag({ content: '*{animation:none!important;transition:none!important}[class*=cookie],[id*=cookie]{display:none!important}' });
    await p.evaluate(async () => { document.querySelectorAll('*').forEach(e => { if (getComputedStyle(e).opacity === '0') e.style.opacity = 1; }); for (let y = 0; y < document.body.scrollHeight; y += 500) { scrollTo(0, y); await new Promise(r => setTimeout(r, 40)); } scrollTo(0, 0); });
    await p.waitForTimeout(400);
    await p.screenshot({ path: path.join(tmp, name + '.png'), fullPage: true });
    await p.close();
  }
  // 2. klatki
  const C = [
    [0, 3, `${niche}.`, 'Strona dla'],
    [3, 9, 'Strona na komputerze: pierwszy ekran, oferta, cennik.', ''],
    [9, 13, 'Na telefonie wszystko pod kciukiem.', ''],
    [13, 16, 'Twoja branża następna?', 'Projekt koncepcyjny']
  ];
  const fontCss = ['jost/jost.css'].map(f => `<link rel="stylesheet" href="${pathToFileURL(path.join(ROOT, 'design/fonts', f)).href}">`).join('');
  const img = n => pathToFileURL(path.join(tmp, n + '.png')).href;
  const logo = pathToFileURL(path.join(ROOT, 'studio/brand/logo/orto-lockup-light.svg')).href;
  const html = `<!doctype html><html><head><meta charset="utf-8">${fontCss}<style>
  *{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:#111213;overflow:hidden;font-family:'Jost Variable';color:#F7F7F5;position:relative}
  .rec{position:absolute;right:100px;top:98px;width:20px;height:20px;border-radius:50%;background:#C2362F}
  .scr{position:absolute;overflow:hidden;background:#000;box-shadow:0 30px 80px rgba(0,0,0,.5)}
  .scr img{position:absolute;left:0;top:0;width:100%}
  #d{left:60px;right:60px;top:240px;height:1060px}
  #m{left:50%;width:520px;margin-left:-260px;top:200px;height:1110px;border-radius:44px;border:10px solid #2A2C2F}
  .cap{position:absolute;left:100px;right:100px;bottom:300px;font-size:62px;font-weight:540;line-height:1.08;letter-spacing:-.01em}
  .cap small{display:block;font:400 30px 'Jost Variable';color:#A4A7AA;margin-bottom:18px;letter-spacing:0}
  .big{position:absolute;left:100px;right:100px;top:760px;font-size:120px;font-weight:540;line-height:1;letter-spacing:-.02em}
  .big span{display:block;color:#A4A7AA}
  .meta{position:absolute;left:100px;top:660px;font:400 32px 'Jost Variable';color:#A4A7AA}
  .logo{position:absolute;left:100px;top:100px;height:52px}
  .end-cta{position:absolute;left:100px;top:1120px;padding:30px 44px;background:#F7F7F5;color:#111213;font-size:44px;font-weight:500;border-radius:3px}
  </style></head><body><i class="rec" id="rec"></i><img class="logo" src="${logo}">
  <div id="stage"></div></body></html>`;
  fs.writeFileSync(path.join(tmp, 'f.html'), html);
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto(pathToFileURL(path.join(tmp, 'f.html')).href); await p.evaluate(() => document.fonts.ready);
  const FPS = 30, T = 16;
  const ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
  await p.evaluate(([C, dImg, mImg]) => {
    window.C = C; window.dImg = dImg; window.mImg = mImg;
    const st = document.getElementById('stage');
    st.innerHTML = `<div class="scr" id="d"><img src="${dImg}"></div><div class="scr" id="m"><img src="${mImg}"></div><p class="meta" id="meta"></p><h1 class="big" id="big"></h1><p class="cap" id="cap"></p><span class="end-cta" id="cta">Link w bio</span>`;
  }, [C, img('d'), img('m')]);
  await p.waitForTimeout(500);
  const dims = await p.evaluate(() => [...document.querySelectorAll('.scr img')].map(i => i.naturalHeight / i.naturalWidth));
  const frames = path.join(tmp, 'frames'); fs.mkdirSync(frames);
  for (let i = 0; i < FPS * T; i++) {
    const t = i / FPS;
    await p.evaluate(([t, dims, e]) => {
      const ease = new Function('x', e);
      const $ = id => document.getElementById(id), seg = (a, z) => Math.min(1, Math.max(0, (t - a) / (z - a)));
      const fade = (a, z, d = .35) => Math.min(seg(a, a + d), 1 - seg(z - d, z));
      // tytuł
      const f0 = 1 - seg(2.65, 3); $('big').innerHTML = 'Strona dla<span>' + C[0][2] + '</span>'; $('big').style.opacity = f0; $('big').style.filter = 'none';
      $('meta').textContent = 'Realizacja · 16 s'; $('meta').style.opacity = f0;
      // komputer
      const f1 = fade(3, 9); $('d').style.opacity = f1;
      const dH = 960 * dims[0], dMax = Math.min(dH - 1010, 2600);
      $('d').querySelector('img').style.transform = `translateY(${-ease(seg(3.4, 8.6)) * dMax}px)`;
      // telefon
      const f2 = fade(9, 13); $('m').style.opacity = f2; $('m').style.transform = `translateY(${(1 - ease(seg(9, 9.5))) * 60}px)`;
      const mH = 500 * dims[1], mMax = Math.min(mH - 1106, 3200);
      $('m').querySelector('img').style.transform = `translateY(${-ease(seg(9.4, 12.6)) * mMax}px)`;
      // napisy
      const cur = C.find(c => t >= c[0] && t < c[1]) || C[3];
      const fc = fade(cur[0], cur[1]);
      $('cap').innerHTML = cur === C[0] ? '' : cur === C[3] ? '' : cur[2]; $('cap').style.opacity = fc;
      // koniec
      const f3 = seg(13, 13.4);
      if (t >= 13) { $('big').innerHTML = 'Twoja branża<span>następna?</span>'; $('big').style.opacity = f3; $('big').style.filter = `blur(${(1 - f3) * 10}px)`; $('meta').textContent = 'Projekt koncepcyjny · ORTO'; $('meta').style.opacity = f3; }
      $('cta').style.opacity = t >= 13 ? f3 : 0;
      $('rec').style.opacity = (Math.floor(t * 1.2) % 2) ? .25 : 1;
    }, [t, dims, 'return ' + ease.toString().replace(/^x => /, '')]);
    await p.screenshot({ path: path.join(frames, String(i).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 92 });
  }
  await b.close();
  // 3. wideo + napisy
  fs.mkdirSync(path.dirname(out), { recursive: true });
  // dźwięk: [plik, start s, głośność dB]; whoosh kończy się na cięciu, riser prowadzi do planszy, sub-boom na planszę
  const V = path.join(ROOT, 'studio/video');
  const SFX = [['whoosh_air_1', 0.05, -9], ['whoosh_fast_2', 2.78, -6], ['swipe_1', 6.0, -14], ['whoosh_flyby_1', 8.55, -7],
    ['riser_short_1', 12.05, -10], ['boom_sub_1', 13.0, -6], ['pop_soft_1', 13.42, -8]];
  const ins = ['-i', path.join(V, 'music/holiznacc0-not-it-lofi.mp3')], fx = [`[1:a]atrim=0.4:${T + 0.4},asetpts=PTS-STARTPTS,afade=t=in:d=0.4,afade=t=out:st=${T - 1.6}:d=1.6,volume=-8dB[m]`];
  SFX.forEach(([f, t, db], i) => { ins.push('-i', path.join(V, 'sfx', f + '.wav')); fx.push(`[${i + 2}:a]aresample=48000,aformat=channel_layouts=stereo,adelay=${Math.round(t * 1000)}:all=1,volume=${db}dB[s${i}]`); });
  fx.push(`[m]${SFX.map((_, i) => `[s${i}]`).join('')}amix=inputs=${SFX.length + 1}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]`);
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(frames, '%04d.jpg'), ...ins,
    '-filter_complex', fx.join(';'), '-map', '0:v', '-map', '[a]', '-t', String(T),
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out]);
  const ts = s => `00:00:${String(Math.floor(s)).padStart(2, '0')},${String(Math.round((s % 1) * 1000)).padStart(3, '0')}`;
  const srt = C.map((c, i) => `${i + 1}\n${ts(c[0])} --> ${ts(c[1])}\n${(c[3] ? c[3] + '. ' : '') + c[2]}\n`).join('\n');
  fs.writeFileSync(out.replace(/\.mp4$/, '.srt'), srt);
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-ss', '5', '-i', out, '-frames:v', '1', out.replace(/\.mp4$/, '_frame5s.jpg')]);
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('→', out);
})();
