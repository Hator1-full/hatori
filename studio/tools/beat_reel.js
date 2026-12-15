// Reels Szkico „w bit” — według referencji właściciela (studio/video/REFERENCES.md): bez lektora, tylko muzyka,
// jedno słowo na ekran, każda zmiana słowa = cięcie w bit + odwrócenie tła (papier ↔ grafit), tempo przyspiesza,
// jeden akcent czerwony, flip-montaż prawdziwych realizacji w ekranie (≈15 stron na sekundę), plansza końcowa.
//   node studio/tools/beat_reel.js  → studio/content/out/reel-beat.mp4 + _cover.jpg
// Zasady: tylko Jost, bez narożników i REC, bez trzęsienia; tekst nie wychodzi poza kadr (kontrola co klatkę).
const { chromium } = require('playwright');
const fs = require('node:fs'), path = require('node:path'), os = require('node:os'), { execFileSync, spawnSync } = require('node:child_process');
const { pathToFileURL } = require('node:url');
const ROOT = path.resolve(__dirname, '../..'), FPS = 30, RF = 60;
const furl = p => pathToFileURL(path.resolve(ROOT, p)).href;

// muzyka: Action Techno od dropu (energia od pierwszej klatki), bit 0.4412 s
// Scenariusz z pliku JSON (studio/video/beat/<id>.json): node studio/tools/beat_reel.js [plik] → studio/content/out/<id>.mp4
const S = process.argv[2] ? JSON.parse(fs.readFileSync(process.argv[2], 'utf8')) : {}, ID = S.id || 'reel-beat';
const MUSIC = 'komiku-action-techno.mp3', MS = S.ms ?? 45.496, PER = 0.4412, b = n => +(n * PER).toFixed(3);
const P = '#F7F7F5', G = '#111213', R_P = '#B02E28', R_G = '#E8675F';
// [słowo, start w bitach, tło, akcent?]
const WORDS = S.words || [['Robimy', 0, P], ['strony,', 2, G], ['które', 4, P], ['zatrzymują', 5, G], ['klienta', 6, P, 1],
  ['Wizytówka', 16, P], ['od', 17, G], ['799 zł', 18, P, 1], ['Potrzebujesz', 20, G], ['strony?', 21, P, 1]];
const MONT = [8, 16], END = b(22), T = +(END + 3.4).toFixed(2);
const SITES = S.sites || ['oktan', 'polysk-detailing', 'slodowa', 'siejak-hair', 'bokobrody', 'motoweiss', 'skrzycki', 'komis-auto', 'zlota-godzina', 'h3lo-visual'];
// flip: najpierw strona na bit, potem pół bitu, potem co 2 klatki (jak w referencji), stop na Oktan
const FLIP = []; { let t = b(MONT[0]); const e = b(MONT[1]) - .45;
  for (let i = 0; t < e; i++) { FLIP.push([+t.toFixed(3), SITES[i % SITES.length]]); t += i < 2 ? PER : i < 5 ? PER / 2 : i < 9 ? PER / 4 : 2 / FPS; }
  FLIP.push([+e.toFixed(3), S.stop || SITES[0]]); }

const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="${furl('design/fonts/jost/jost.css')}"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;font-family:'Jost Variable';position:relative;background:${P}}
.bg{position:absolute;inset:0}
.bg.p{background:radial-gradient(120% 80% at 50% 40%,#FBFBF9 0%,#F2F2EF 60%,#E6E6E2 100%)}
.bg.g{background:radial-gradient(120% 80% at 50% 40%,#1B1D1F 0%,#111213 60%,#0A0B0B 100%)}
.wd{position:absolute;left:0;right:0;top:0;height:1920px;display:flex;align-items:center;justify-content:center;font-weight:600;letter-spacing:-.03em;line-height:1.08;opacity:0;white-space:nowrap}
.wd span{display:inline-block}
.logo{position:absolute;left:100px;top:100px;height:52px}
#mont{position:absolute;inset:0;opacity:0}
#mk{position:absolute;left:0;right:0;top:600px;text-align:center;color:#F7F7F5;font-size:52px;font-weight:600;letter-spacing:-.01em}
#scr{position:absolute;left:70px;top:740px;width:940px;height:600px;background:#1F2124;border-radius:14px;padding:12px;box-shadow:0 50px 120px rgba(0,0,0,.55)}
#scr img{position:absolute;left:12px;top:12px;width:916px;height:576px;object-fit:cover;object-position:top;border-radius:4px;opacity:0}
#mn{position:absolute;left:0;right:0;top:1390px;text-align:center;color:#A4A7AA;font-size:38px;font-weight:450}
#end{position:absolute;inset:0;opacity:0}
#end .lk{position:absolute;left:50%;top:760px;height:150px;transform:translateX(-50%)}
#end .t{position:absolute;left:0;right:0;top:960px;text-align:center;color:#A4A7AA;font-size:54px;font-weight:450}
#end .cta{position:absolute;left:50%;top:1100px;transform:translateX(-50%);background:#F7F7F5;color:#111213;font-size:52px;font-weight:600;padding:26px 52px;border-radius:2px;white-space:nowrap}
#end .s{position:absolute;left:0;right:0;top:1270px;text-align:center;color:#A4A7AA;font-size:36px;font-weight:450}
</style></head><body>
<div class="bg p" id="bgp"></div><div class="bg g" id="bgg" style="opacity:0"></div>
<img class="logo" id="lgd" src="${furl('studio/brand/logo/szkico-lockup-dark.svg')}"><img class="logo" id="lgl" style="opacity:0" src="${furl('studio/brand/logo/szkico-lockup-light.svg')}">
${WORDS.map(([w, , bg, a], i) => `<div class="wd" id="w${i}" style="color:${a ? (bg === P ? R_P : R_G) : (bg === P ? G : P)};font-size:${a ? 210 : 170}px"><span>${w}</span></div>`).join('')}
<div id="mont"><p id="mk">${S.mk || '10 projektów · 10 branż'}</p><div id="scr">${SITES.map(s => `<img id="s-${s}" src="${furl(`sites/portfolio/${s}-d.webp`)}">`).join('')}</div><p id="mn">${S.mn || 'Projekty koncepcyjne'}</p></div>
<div id="end"><img class="lk" src="${furl('studio/brand/logo/szkico-lockup-light.svg')}"><p class="t" id="et">${S.et || 'Od szkicu do strony.'}</p><p class="cta" id="cta">Napisz „STRONA”</p><p class="s" id="es">Bezpłatna konsultacja 20&nbsp;min · szkico.pl</p></div>
<script>
const clamp=x=>Math.min(1,Math.max(0,x)),seg=(t,a,z)=>clamp((t-a)/(z-a)),ex=x=>x>=1?1:1-Math.pow(2,-10*x),qio=x=>x<.5?16*x**5:1-Math.pow(-2*x+2,5)/2;
const W=${JSON.stringify(WORDS.map(([w, s, bg, a]) => [b(s), bg === P ? 'p' : 'g', a ? 1 : 0]))},MONT=[${b(MONT[0])},${b(MONT[1])}],FLIP=${JSON.stringify(FLIP)},END=${END},PER=${PER};
// koniec słowa = start następnego zdarzenia
const nextAt=i=>i+1<W.length?Math.min(W[i+1][0],W[i][0]<MONT[0]&&W[i+1][0]>MONT[0]?MONT[0]:1e9):END;
window.upd=t=>{
  let bg='p';
  W.forEach(([s,k,a],i)=>{const el=document.getElementById('w'+i),e=nextAt(i),on=t>=s&&t<e;el.style.opacity=on?1:0;if(!on)return;bg=k;
    // wjazd z dołu z rozmyciem (ruch krótki i szybki, bez odbić); akcent wjeżdża ze skali
    const q=i?ex(seg(t,s,s+(a?.32:.22))):1;  // pierwsze słowo stoi od klatki 0 (okładka)
    const sp=el.firstElementChild;
    sp.style.transform=a?'scale('+(1.12-.12*q)+')':'translateY('+((1-q)*140)+'px)';sp.style.filter='blur('+((1-q)*14).toFixed(2)+'px)';});
  const mo=t>=MONT[0]&&t<MONT[1];if(mo)bg='g';mont.style.opacity=mo?1:0;
  if(mo){let cur=FLIP[0][1];for(const [s,n] of FLIP)if(t>=s)cur=n;document.querySelectorAll('#scr img').forEach(im=>im.style.opacity=im.id==='s-'+cur?1:0);
    const q=ex(seg(t,MONT[0],MONT[0]+.4));scr.style.transform='translateY('+(1-q)*160+'px) scale('+(1.02-.02*q+.04*seg(t,MONT[0],MONT[1]))+')';scr.style.filter='blur('+((1-q)*12).toFixed(1)+'px)';
    mk.style.opacity=seg(t,MONT[0]+.15,MONT[0]+.35);mn.style.opacity=seg(t,MONT[0]+.3,MONT[0]+.5);}
  const en=t>=END;if(en)bg='g';end.style.opacity=en?1:0;
  if(en){const lk=end.querySelector('.lk'),q=ex(seg(t,END,END+.4));lk.style.transform='translateX(-50%) translateY('+(1-q)*120+'px)';lk.style.filter='blur('+((1-q)*12).toFixed(1)+'px)';
    et.style.opacity=seg(t,END+.35,END+.6);const c=ex(seg(t,END+.6,END+1.1));cta.style.clipPath='inset(0 '+(100-c*100)+'% 0 0)';es.style.opacity=seg(t,END+.9,END+1.2);}
  bgp.style.opacity=bg==='p'?1:0;bgg.style.opacity=bg==='g'?1:0;lgd.style.opacity=bg==='p'&&!en?1:0;lgl.style.opacity=bg==='g'&&!en?1:0;
};
</script></body></html>`;

(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'breel-')), fr = path.join(tmp, 'fr'); fs.mkdirSync(fr);
  fs.writeFileSync(path.join(tmp, 'f.html'), html);
  const br = await chromium.launch(), p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(pathToFileURL(path.join(tmp, 'f.html')).href, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.load("600 100px 'Jost Variable'")); await p.evaluate(() => document.fonts.ready);
  if (errs.length) throw new Error(errs.join(' | '));
  const N = Math.round(T * RF), bad = new Set();
  for (let i = 0; i < N; i++) {
    await p.evaluate(t => window.upd(t), i / RF);
    // kontrola: słowo/teksty w kadrze (margines 40 px), po ustaleniu ruchu
    (await p.evaluate(() => [...document.querySelectorAll('.wd span,#mk,#mn,#end p')].filter(e => getComputedStyle(e.closest('.wd,#mont,#end')).opacity > .05)
      .map(e => { const g = document.createRange(); g.selectNodeContents(e); const r = g.getBoundingClientRect(); return r.width && (r.left < 40 || r.right > 1040) ? e.textContent + ' [' + Math.round(r.left) + ',' + Math.round(r.right) + ']' : null; }).filter(Boolean)))
      .forEach(x => bad.add(x));
    await p.screenshot({ path: path.join(fr, String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 92 });
  }
  await br.close();
  if (bad.size) throw new Error('Tekst poza kadrem: ' + [...bad].join('; '));
  const out = path.join(ROOT, `studio/content/out/${ID}.mp4`);
  const m = path.join(ROOT, 'studio/video/music', MUSIC);
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(RF), '-i', path.join(fr, '%05d.jpg'), '-ss', String(MS), '-t', String(T), '-i', m,
    '-filter_complex', `[0:v]tmix=frames=2,fps=${FPS}[v];[1:a]aresample=48000,afade=t=out:st=${T - 1.2}:d=1.2,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.72:level=false[a]`,
    '-map', '[v]', '-map', '[a]', '-t', String(T), '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', String(FPS), '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out]);
  fs.copyFileSync(path.join(fr, '00000.jpg'), out.replace(/\.mp4$/, '_cover.jpg'));
  if (S.cover) { // okładka do siatki profilu: cały hak w strefie 3:4 (studio/content/covers/covers.html, sekcja gen)
    const b2 = await chromium.launch(), p2 = await b2.newPage({ viewport: { width: 1080, height: 1920 } }), u = new URLSearchParams({ c: 'gen', h: S.cover.h, p: S.cover.p || '', t: S.cover.t || '' });
    await p2.goto(furl('studio/content/covers/covers.html') + '?' + u); await p2.evaluate(() => document.fonts.ready); await p2.waitForTimeout(300);
    await p2.screenshot({ path: out.replace(/\.mp4$/, '_cover.jpg'), type: 'jpeg', quality: 92 }); await b2.close(); }
  const o = spawnSync('ffmpeg', ['-hide_banner', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], { encoding: 'utf8' }).stderr;
  console.log('→', path.relative(ROOT, out), T + 's', (o.match(/I:\s+-?[\d.]+ LUFS/g) || []).pop(), (o.match(/Peak:\s+-?[\d.]+/g) || []).pop(), 'kadry:', fr);
})().catch(e => { console.error(e.stack || e); process.exit(1); });
