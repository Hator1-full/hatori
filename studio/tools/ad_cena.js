// Reklamowy Reels Szkico „Cena się sypie” (inny styl niż Reels w bit): hak ceną rynku w 1. klatce,
// skreślenie czerwoną linią ołówka, licznik 6 000 → 1 199 zł, cennik w bit, telefon z realizacjami i plusami,
// „Śrem i okolice”, „STRONA” pisane literami. Muzyka: synthwave 120 BPM (bit 0,4995 s), bez lektora.
//   node studio/tools/ad_cena.js → studio/content/out/reel-ad-cena.mp4 + _cover.jpg
// Zasady: tylko Jost, bez narożników i REC, kamera stoi (ruch tylko elementów), tekst w kadrze (kontrola co klatkę).
const { chromium } = require('playwright');
const fs = require('node:fs'), path = require('node:path'), os = require('node:os'), { execFileSync, spawnSync } = require('node:child_process');
const { pathToFileURL } = require('node:url');
const ROOT = path.resolve(__dirname, '../..'), FPS = 30, RF = 60, furl = p => pathToFileURL(path.resolve(ROOT, p)).href;
const MUSIC = 'szegvari-synthwave-electropop.mp3', PER = 0.4995, b = n => +(n * PER).toFixed(3), T = b(31);
const PH = ['polysk-detailing', 'oktan', 'komis-auto', 'zlota-godzina', 'polysk-detailing', 'oktan', 'komis-auto', 'zlota-godzina'];
const ROWS = [['Landing page', '499 zł'], ['Wizytówka', '799 zł'], ['Strona firmowa', '1 199 zł'], ['Sklep', 'od 1 999 zł']];
const CHIPS = [['Domena w cenie', 'l', 760], ['Działa na telefonie', 'r', 980], ['Start w 3 tygodnie', 'l', 1200], ['Stała cena z góry', 'r', 1420]];

const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="${furl('design/fonts/jost/jost.css')}"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;font-family:'Jost Variable';position:relative;background:#111213;color:#F7F7F5}
.sc{position:absolute;inset:0;opacity:0}
.ink{background:radial-gradient(110% 70% at 50% 42%,#1C1E20 0%,#111213 60%,#0A0B0B 100%)}
.pap{background:radial-gradient(110% 70% at 50% 42%,#FBFBF9 0%,#F1F1EE 65%,#E5E5E1 100%);color:#111213}
.logo{position:absolute;left:90px;top:110px;height:50px}
/* 1. hak */
#h1a{position:absolute;left:90px;top:640px;font-size:80px;font-weight:500;color:#C9CACB}
#num{position:absolute;left:80px;top:740px;font-size:250px;font-weight:650;letter-spacing:-.035em;line-height:1;white-space:nowrap;font-variant-numeric:tabular-nums}
#zl{font-size:150px;font-weight:600;margin-left:24px;letter-spacing:-.02em}
#strike{position:absolute;left:70px;top:862px;height:16px;width:0;background:#E8675F;border-radius:8px;transform:rotate(-4deg);transform-origin:left center}
#lead{position:absolute;left:0;right:0;top:640px;padding-left:90px;font-size:80px;font-weight:500;opacity:0;color:#F7F7F5}
#note{position:absolute;left:90px;right:90px;top:1120px;font-size:32px;color:#A4A7AA;line-height:1.4}
/* 2. cennik */
#rows{position:absolute;left:90px;right:90px;top:620px}
.row{display:flex;justify-content:space-between;align-items:baseline;padding:34px 0;border-top:1px solid rgba(247,247,245,.14);font-size:64px;font-weight:500;opacity:0}
.row i{font-style:normal;color:#E8675F;font-weight:600}
#rh{position:absolute;left:90px;top:500px;font-size:56px;font-weight:500;color:#C9CACB}
/* 3. telefon */
#ph{position:absolute;left:330px;top:600px;width:420px;height:908px;border-radius:52px;background:#0E0F10;padding:14px;box-shadow:0 60px 120px rgba(17,18,19,.35)}
#ph img{position:absolute;left:14px;top:14px;width:392px;height:880px;border-radius:40px;object-fit:cover;object-position:top;opacity:0}
.chip{position:absolute;font-size:42px;font-weight:500;background:#111213;color:#F7F7F5;padding:22px 32px;border-radius:2px;white-space:nowrap;opacity:0;box-shadow:0 20px 50px rgba(17,18,19,.25)}
.chip.l{left:60px}.chip.r{right:60px}
#cap{position:absolute;left:0;right:0;top:1560px;text-align:center;font-size:36px;color:#56585B}
#t3{position:absolute;left:0;right:0;top:420px;text-align:center;font-size:66px;font-weight:600;letter-spacing:-.01em}
/* 4. Śrem */
.mk{overflow:hidden;position:absolute;left:0;right:0;text-align:center}
.mk span{display:inline-block}
#srem{top:700px;font-size:300px;font-weight:650;letter-spacing:-.04em;line-height:1.1}
#okol{top:1060px;font-size:96px;font-weight:500;color:#A4A7AA;line-height:1.2}
/* 5. STRONA */
#np{position:absolute;left:0;right:0;top:640px;text-align:center;font-size:110px;font-weight:500;color:#56585B}
#st{position:absolute;left:0;right:0;top:790px;text-align:center;font-size:250px;font-weight:650;letter-spacing:-.02em;color:#B02E28;white-space:nowrap;line-height:1.1}
#cur{display:inline-block;width:16px;height:200px;background:#111213;margin-left:14px;vertical-align:-14px}
#sub{position:absolute;left:0;right:0;top:1150px;text-align:center;font-size:44px;color:#56585B}
/* 6. plansza */
#e .lk{position:absolute;left:50%;top:760px;height:140px;transform:translateX(-50%)}
#e .t{position:absolute;left:0;right:0;top:960px;text-align:center;color:#A4A7AA;font-size:52px}
#e .cta{position:absolute;left:50%;top:1090px;transform:translateX(-50%);background:#F7F7F5;color:#111213;font-size:52px;font-weight:600;padding:26px 52px;border-radius:2px;white-space:nowrap}
#e .s{position:absolute;left:0;right:0;top:1260px;text-align:center;color:#A4A7AA;font-size:36px}
</style></head><body>
<div class="sc ink" id="s1"><img class="logo" src="${furl('studio/brand/logo/szkico-lockup-light.svg')}">
  <p id="h1a">Strona firmowa za</p><p id="lead">W Szkico:</p>
  <div id="num"><span id="nv">6 000</span><span id="zl">zł?</span></div><div id="strike"></div>
  <p id="note">Średnia cena strony firmowej w Polsce wg cenauslug.pl, 2026</p></div>
<div class="sc ink" id="s2"><img class="logo" src="${furl('studio/brand/logo/szkico-lockup-light.svg')}"><p id="rh">Ceny stałe, znane przed startem</p>
  <div id="rows">${ROWS.map(([a, c]) => `<div class="row"><span>${a}</span><i>${c}</i></div>`).join('')}</div></div>
<div class="sc pap" id="s3"><img class="logo" src="${furl('studio/brand/logo/szkico-lockup-dark.svg')}"><p id="t3">W cenie</p>
  <div id="ph">${PH.slice(0, 4).map(s => `<img id="p-${s}" src="${furl(`sites/portfolio/${s}-m.webp`)}">`).join('')}</div>
  ${CHIPS.map(([c, s, y], i) => `<p class="chip ${s}" id="c${i}" style="top:${y}px">${c}</p>`).join('')}
  <p id="cap">Projekty koncepcyjne Szkico</p></div>
<div class="sc ink" id="s4"><img class="logo" src="${furl('studio/brand/logo/szkico-lockup-light.svg')}">
  <p class="mk" id="srem"><span>Śrem</span></p><p class="mk" id="okol"><span>i okolice</span></p></div>
<div class="sc pap" id="s5"><img class="logo" src="${furl('studio/brand/logo/szkico-lockup-dark.svg')}">
  <p id="np">Napisz</p><p id="st"><span id="stv"></span><span id="cur"></span></p><p id="sub">w wiadomości · bezpłatna konsultacja 20&nbsp;min</p></div>
<div class="sc ink" id="e"><img class="lk" src="${furl('studio/brand/logo/szkico-lockup-light.svg')}"><p class="t">Od szkicu do strony.</p><p class="cta">Napisz „STRONA”</p><p class="s">szkico.pl · Śrem i okolice</p></div>
<script>
const P=${PER},b=n=>n*P,cl=x=>Math.min(1,Math.max(0,x)),sg=(t,a,z)=>cl((t-a)/(z-a)),ex=x=>x>=1?1:1-Math.pow(2,-10*x),
 bo=x=>{const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},qio=x=>x<.5?16*x**5:1-Math.pow(-2*x+2,5)/2;
const SC=[['s1',0,b(7)],['s2',b(7),b(11)],['s3',b(11),b(19)],['s4',b(19),b(22)],['s5',b(22),b(28)],['e',b(28),1e9]];
const PH=${JSON.stringify(PH)},fmt=n=>{const s=String(Math.round(n));return s.length>3?s.slice(0,-3)+'\u00a0'+s.slice(-3):s};
const rise=(el,t,a,d,px)=>{const q=ex(sg(t,a,a+d));el.style.opacity=q>0?Math.min(1,q*1.6):0;el.style.transform='translateY('+((1-q)*px)+'px)';el.style.filter='blur('+((1-q)*10).toFixed(1)+'px)'};
window.upd=t=>{
  SC.forEach(([id,a,z])=>document.getElementById(id).style.opacity=t>=a&&t<z?1:0);
  // 1. hak: cena rynku od 1. klatki, skreślenie na bit 2, licznik w dół do 1 199 na bit 6
  const k=ex(sg(t,b(2),b(2)+.28));strike.style.width=(k*820)+'px';strike.style.opacity=1-sg(t,b(3),b(3)+.2);
  const c=qio(sg(t,b(3),b(6)));nv.textContent=fmt(6000-(6000-1199)*c);
  const done=t>=b(6);zl.textContent=t>=b(3)?'zł':'zł?';num.style.color=done?'#E8675F':'#F7F7F5';
  const s=done?bo(sg(t,b(6),b(6)+.35)):1;num.style.transform='scale('+(0.9+0.1*s)+')';num.style.transformOrigin='left center';
  h1a.style.opacity=1-sg(t,b(3),b(3)+.15);lead.style.opacity=sg(t,b(3)+.1,b(3)+.3);
  note.style.opacity=1-sg(t,b(3),b(3)+.2);
  // 2. cennik: wiersz na bit
  document.querySelectorAll('.row').forEach((r,i)=>{const q=ex(sg(t,b(7+i),b(7+i)+.3));r.style.opacity=q;r.style.transform='translateX('+((1-q)*-120)+'px)'});
  rh.style.opacity=sg(t,b(7),b(7)+.2);
  // 3. telefon: wjazd od dołu, ekran zmienia się co bit, plusy co 2 bity
  const pq=ex(sg(t,b(11),b(11)+.45));ph.style.transform='translateY('+((1-pq)*700)+'px)';
  const pi=Math.min(PH.length-1,Math.max(0,Math.floor((t-b(11))/P)));
  document.querySelectorAll('#ph img').forEach(im=>im.style.opacity=im.id==='p-'+PH[pi]?1:0);
  document.querySelectorAll('.chip').forEach((ch,i)=>{const a=b(12+2*i),q=bo(sg(t,a,a+.32));ch.style.opacity=t>=a?1:0;ch.style.transform='scale('+(0.6+0.4*q)+')'});
  rise(t3,t,b(11),.35,60);cap.style.opacity=sg(t,b(12),b(12)+.3);
  // 4. Śrem: litery wyjeżdżają z maski
  const sq=ex(sg(t,b(19),b(19)+.4));srem.firstChild.style.transform='translateY('+((1-sq)*110)+'%)';
  const oq=ex(sg(t,b(20),b(20)+.4));okol.firstChild.style.transform='translateY('+((1-oq)*110)+'%)';
  // 5. STRONA pisane literami, co pół bitu
  rise(np,t,b(22),.35,60);const L='STRONA',n=Math.max(0,Math.min(6,Math.floor((t-b(23))/(P/2))+1));stv.textContent=t>=b(23)?L.slice(0,n):'';
  cur.style.opacity=(n>=6&&Math.floor(t/.3)%2)?0:1;sub.style.opacity=sg(t,b(26),b(26)+.3);
  // 6. plansza
  const eq=ex(sg(t,b(28),b(28)+.4)),lk=document.querySelector('#e .lk');lk.style.transform='translateX(-50%) translateY('+((1-eq)*100)+'px)';
  document.querySelector('#e .t').style.opacity=sg(t,b(28)+.3,b(28)+.5);const cq=ex(sg(t,b(29),b(29)+.5));document.querySelector('#e .cta').style.clipPath='inset(0 '+(100-cq*100)+'% 0 0)';
  document.querySelector('#e .s').style.opacity=sg(t,b(29)+.3,b(29)+.6);
};
</script></body></html>`;

(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'adc-')), fr = path.join(tmp, 'fr'); fs.mkdirSync(fr);
  fs.writeFileSync(path.join(tmp, 'f.html'), html);
  const br = await chromium.launch(), p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(pathToFileURL(path.join(tmp, 'f.html')).href, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.load("600 100px 'Jost Variable'")); await p.evaluate(() => document.fonts.ready);
  if (errs.length) throw new Error(errs.join(' | '));
  const N = Math.round(T * RF), bad = new Set();
  for (let i = 0; i < N; i++) {
    await p.evaluate(t => window.upd(t), i / RF);
    (await p.evaluate(() => [...document.querySelectorAll('.sc p,.sc .row,#num')].filter(e => getComputedStyle(e.closest('.sc')).opacity > .05 && getComputedStyle(e).opacity > .05)
      .map(e => { const r = e.getBoundingClientRect(); return r.width && (r.left < 30 || r.right > 1050) ? e.textContent.slice(0, 20) + ' [' + Math.round(r.left) + ',' + Math.round(r.right) + ']' : null; }).filter(Boolean)))
      .forEach(x => bad.add(x));
    await p.screenshot({ path: path.join(fr, String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 92 });
  }
  await br.close();
  if (bad.size) console.warn('UWAGA tekst poza kadrem: ' + [...bad].slice(0, 12).join('; '));
  const out = path.join(ROOT, 'studio/content/out/reel-ad-cena.mp4'), m = path.join(ROOT, 'studio/video/music', MUSIC);
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(RF), '-i', path.join(fr, '%05d.jpg'), '-t', String(T), '-i', m,
    '-filter_complex', `[0:v]tmix=frames=2,fps=${FPS}[v];[1:a]aresample=48000,afade=t=out:st=${T - 1.2}:d=1.2,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.72:level=false[a]`,
    '-map', '[v]', '-map', '[a]', '-t', String(T), '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', String(FPS), '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out]);
  const o = spawnSync('ffmpeg', ['-hide_banner', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], { encoding: 'utf8' }).stderr;
  console.log('→', path.relative(ROOT, out), T + 's', (o.match(/I:\s+-?[\d.]+ LUFS/g) || []).pop(), (o.match(/Peak:\s+-?[\d.]+/g) || []).pop(), 'kadry:', fr);
})().catch(e => { console.error(e.stack || e); process.exit(1); });
