// Reklamowy Reels Szkico „Cena się sypie” v2 — motion design wg studio/video/MOTION.md:
// zmiana scen czerwoną linią ołówka (track matte + paralaksa), litery z masek ze schodkiem, licznik-bęben 6 000 → 1 199 zł,
// cennik z liczeniem kwot, telefon w 3D z antycypacją i blikiem, ekrany wypychają się nawzajem, plusy z back-out,
// „STRONA” litera po literze, finał „wżuch” w górę. Synthwave 120 BPM (bit 0,4995 s), bez lektora.
//   node studio/tools/ad_cena.js → studio/content/out/reel-ad-cena.mp4
// Zasady: tylko Jost, bez narożników i REC, kamera stoi, bez trzęsienia; render 120 kl./s → motion blur (migawka 1/60 s) w 30.
const { chromium } = require('playwright');
const fs = require('node:fs'), path = require('node:path'), os = require('node:os'), { execFileSync, spawnSync } = require('node:child_process');
const { pathToFileURL } = require('node:url');
const ROOT = path.resolve(__dirname, '../..'), FPS = 30, RF = 120, furl = p => pathToFileURL(path.resolve(ROOT, p)).href;
const MUSIC = 'szegvari-synthwave-electropop.mp3', PER = 0.4995, b = n => +(n * PER).toFixed(3), T = b(28);
const PH = ['polysk-detailing', 'oktan', 'komis-auto', 'zlota-godzina', 'polysk-detailing', 'oktan', 'komis-auto'];
const ROWS = [['Landing page', 499, ''], ['Wizytówka', 799, ''], ['Strona firmowa', 1199, ''], ['Sklep', 1999, 'od ']];
const CHIPS = [['Domena w cenie', 'l', 700], ['Działa na telefonie', 'r', 930], ['Start w 3 tygodnie', 'l', 1160], ['Stała cena z góry', 'r', 1390]];
const LOGO_L = furl('studio/brand/logo/szkico-lockup-light.svg'), LOGO_D = furl('studio/brand/logo/szkico-lockup-dark.svg');
const col = () => `<span class="col"><span class="stk">${[0,1,2,3,4,5,6,7,8,9,0].map(d => `<i>${d}</i>`).join('')}</span></span>`;

const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="${furl('design/fonts/jost/jost.css')}"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;font-family:'Jost Variable';position:relative;background:#111213;color:#F7F7F5}
.sc{position:absolute;inset:0;display:none;overflow:hidden}.in{position:absolute;inset:0}
.ink{background:radial-gradient(110% 70% at 50% 42%,#1C1E20 0%,#111213 60%,#0A0B0B 100%)}
.pap{background:radial-gradient(110% 70% at 50% 42%,#FBFBF9 0%,#F1F1EE 65%,#E5E5E1 100%);color:#111213}
.logo{position:absolute;left:90px;top:110px;height:50px}
.w{display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.08em;margin-bottom:-.08em}.w>span{display:inline-block}.ch{display:inline-block}
#wipe{position:absolute;top:-200px;height:2320px;width:10px;background:#E8675F;left:-40px;transform:rotate(8deg);z-index:50;border-radius:5px}
/* 1 */
.gd{position:absolute;background:rgba(247,247,245,.11);transform-origin:left center}
#h1a{position:absolute;left:90px;top:640px;font-size:80px;font-weight:500;color:#C9CACB;white-space:nowrap}
#lead{position:absolute;left:90px;top:640px;font-size:80px;font-weight:500;white-space:nowrap}
#num{position:absolute;left:80px;top:740px;font-size:250px;font-weight:650;letter-spacing:-.035em;line-height:1;white-space:nowrap;display:flex;align-items:flex-start;transform-origin:left center}
.col{display:inline-block;height:1.02em;overflow:hidden}.stk{display:flex;flex-direction:column}.stk i{font-style:normal;height:1.02em;line-height:1.02em}
.gap{display:inline-block;width:.24em}
#zl{font-size:150px;font-weight:600;margin-left:26px;margin-top:84px;letter-spacing:-.02em}
#strike{position:absolute;left:70px;top:868px;height:16px;width:820px;background:#E8675F;border-radius:8px;transform:rotate(-4deg) scaleX(0);transform-origin:left center}
#note{position:absolute;left:90px;right:90px;top:1120px;font-size:32px;color:#A4A7AA;line-height:1.4}
/* 2 */
#rh{position:absolute;left:90px;top:500px;font-size:56px;font-weight:500;color:#C9CACB;white-space:nowrap}
#rows{position:absolute;left:90px;right:90px;top:620px}
.row{position:relative;display:flex;justify-content:space-between;align-items:baseline;padding:36px 0;font-size:66px;font-weight:500;overflow:hidden}
.row .hl{position:absolute;left:0;right:0;top:0;height:1px;background:rgba(247,247,245,.16);transform-origin:left;transform:scaleX(0)}
.row .a,.row i{display:inline-block}.row i{font-style:normal;color:#E8675F;font-weight:600;font-variant-numeric:tabular-nums}
/* 3 */
#t3{position:absolute;left:0;right:0;top:400px;text-align:center;font-size:70px;font-weight:600;letter-spacing:-.01em;white-space:nowrap}
#stage{position:absolute;left:0;right:0;top:560px;height:1000px;perspective:1800px}
#ph{position:absolute;left:330px;top:40px;width:420px;height:908px;border-radius:52px;background:#0E0F10;padding:14px;box-shadow:0 70px 140px rgba(17,18,19,.38);transform-style:preserve-3d}
#scr{position:absolute;left:14px;top:14px;width:392px;height:880px;border-radius:40px;overflow:hidden;background:#000}
#scr img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:top;visibility:hidden}
#gl{position:absolute;inset:0;border-radius:40px;background:linear-gradient(105deg,transparent 35%,rgba(255,255,255,.28) 48%,transparent 60%);background-size:300% 100%;pointer-events:none}
.chip{position:absolute;font-size:38px;z-index:3;font-weight:500;background:#111213;color:#F7F7F5;padding:22px 32px;border-radius:2px;white-space:nowrap;box-shadow:0 24px 60px rgba(17,18,19,.28);opacity:0}
.chip.l{left:40px;transform-origin:right center}.chip.r{right:40px;transform-origin:left center}
#cap{position:absolute;left:0;right:0;top:1600px;text-align:center;font-size:36px;color:#56585B}
/* 4 */
#np{position:absolute;left:0;right:0;top:640px;text-align:center;font-size:110px;font-weight:500;color:#A4A7AA}
#st{position:absolute;left:0;right:0;top:810px;text-align:center;font-size:215px;font-weight:650;letter-spacing:-.02em;color:#E8675F;white-space:nowrap;line-height:1.1}
#st .w{padding:0 .01em}
#sub{position:absolute;left:0;right:0;top:1170px;text-align:center;font-size:46px;color:#A4A7AA;white-space:nowrap}
/* 5 */
#e .lk{position:absolute;left:50%;top:760px;height:140px;transform:translateX(-50%)}
#e .t{position:absolute;left:0;right:0;top:960px;text-align:center;color:#A4A7AA;font-size:52px}
#e .cta{position:absolute;left:50%;top:1090px;transform:translateX(-50%);background:#F7F7F5;color:#111213;font-size:52px;font-weight:600;padding:26px 52px;border-radius:2px;white-space:nowrap}
#e .s{position:absolute;left:0;right:0;top:1260px;text-align:center;color:#A4A7AA;font-size:38px}
</style></head><body>
<div class="sc ink" id="s1"><div class="in"><img class="logo" src="${LOGO_L}">
  <div class="gd" style="left:0;right:0;top:600px;height:1px" id="g1"></div><div class="gd" style="left:0;right:0;top:1060px;height:1px" id="g2"></div>
  <div class="gd" style="left:80px;top:0;bottom:0;width:1px;transform-origin:center top" id="g3"></div>
  <p id="h1a" class="sp">Strona firmowa za</p><p id="lead" class="sp">W Szkico:</p>
  <div id="num">${col()}<span class="gap"></span>${col()}${col()}${col()}<span id="zl">zł?</span></div><div id="strike"></div>
  <p id="note">Średnia cena strony firmowej w Polsce wg cenauslug.pl, 2026</p></div></div>
<div class="sc ink" id="s2"><div class="in"><img class="logo" src="${LOGO_L}"><p id="rh" class="sp">Ceny stałe, znane przed startem</p>
  <div id="rows">${ROWS.map(([a, , pre]) => `<div class="row"><span class="hl"></span><span class="a">${a}</span><i data-pre="${pre}"></i></div>`).join('')}</div></div></div>
<div class="sc pap" id="s3"><div class="in"><img class="logo" src="${LOGO_D}"><p id="t3" class="sp">Co dostajesz w cenie</p>
  <div id="stage"><div id="ph"><div id="scr">${PH.map((s, i) => `<img id="p${i}" src="${furl(`sites/portfolio/${s}-m.webp`)}">`).join('')}<div id="gl"></div></div></div></div>
  ${CHIPS.map(([c, s, y], i) => `<p class="chip ${s}" id="c${i}" style="top:${y}px">${c}</p>`).join('')}
  <p id="cap">Projekty koncepcyjne Szkico</p></div></div>
<div class="sc ink" id="s4"><div class="in"><img class="logo" src="${LOGO_L}">
  <p id="np" class="sp">Napisz</p><p id="st">${'STRONA'.split('').map(c => `<span class="w"><span>${c}</span></span>`).join('')}</p><p id="sub" class="sp">w wiadomości · bezpłatna konsultacja 20&nbsp;min</p></div></div>
<div class="sc" id="e"><div class="in ink" id="ein"><img class="lk" src="${LOGO_L}"><p class="t">Od szkicu do strony.</p><p class="cta">Napisz „STRONA”</p><p class="s">szkico.pl · domena w cenie</p></div></div>
<div id="wipe"></div>
<script>
const P=${PER},b=n=>n*P,cl=x=>Math.min(1,Math.max(0,x)),sg=(t,a,z)=>cl((t-a)/(z-a)),
 eo=x=>x>=1?1:1-Math.pow(2,-10*x),ei=x=>x<=0?0:Math.pow(2,10*x-10),qio=x=>x<.5?16*x**5:1-Math.pow(-2*x+2,5)/2,
 bo=x=>{const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const $=id=>document.getElementById(id),PH=${JSON.stringify(PH)},ROWS=${JSON.stringify(ROWS)};
// litery w maskach (słowo = maska, litera = schodek 18 ms)
document.querySelectorAll('.sp').forEach(el=>{el.innerHTML=el.innerHTML.split(/( |&nbsp;)/).map(w=>w===' '?' ':w==='&nbsp;'?'&nbsp;':'<span class="w"><span>'+[...w].map(c=>'<span class="ch">'+c+'</span>').join('')+'</span></span>').join('')});
const letters=(el,t,a,out)=>{const cs=el.querySelectorAll('.ch');cs.forEach((c,i)=>{const q=eo(sg(t,a+i*.018,a+i*.018+.6)),o=out?ei(sg(t,out+i*.01,out+i*.01+.35)):0;
  c.style.transform='translateY('+((1-q)*110-o*110)+'%)'})};
// sceny: [id, start, koniec]; przejście czerwoną linią wokół granicy (±0,3 s)
const SC=[['s1',0,b(7)],['s2',b(7),b(11)],['s3',b(11),b(19)],['s4',b(19),b(25)],['e',b(25),1e9]],W=.4,cio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const fmt=n=>{const s=String(Math.round(n));return s.length>3?s.slice(0,-3)+'\\u00a0'+s.slice(-3):s};
window.upd=t=>{
  // przejścia
  let wx=-60;SC.forEach(([id,a,z],i)=>{const el=$(id),inn=el.firstElementChild,last=i===SC.length-1;
    const vis=t>=a-(i?W:0)&&t<z+(last?0:id==='s4'?.6:W);el.style.display=vis?'block':'none';el.style.zIndex=i;el.style.clipPath='none';inn.style.transform='none';
    if(i&&i<4&&t>=a-W&&t<a+W){const p=cio(sg(t,a-W,a+W)),x=p*1300-110;wx=x;el.style.clipPath='polygon(0 0,'+(x+135)+'px 0,'+(x-135)+'px 1920px,0 1920px)';inn.style.transform='translateX('+((1-p)*140)+'px)'}
    if(i<3&&t>=z-W&&t<z+W){const p=cio(sg(t,z-W,z+W));inn.style.transform='translateX('+(-p*90)+'px)'}});
  $('wipe').style.left=wx+'px';$('wipe').style.opacity=wx>-60&&wx<1140?1:0;
  // 1. hak
  [['g1',0,.7],['g2',.12,.8],['g3',.2,.9]].forEach(([g,a,z])=>{const q=eo(sg(t,a,z));$(g).style.transform=g==='g3'?'scaleY('+q+')':'scaleX('+q+')'});
  letters($('h1a'),t,-1,b(3)-.05);letters($('lead'),t,b(3)+.1);
  $('strike').style.transform='rotate(-4deg) scaleX('+eo(sg(t,b(2),b(2)+.3))+')';$('strike').style.opacity=1-sg(t,b(3),b(3)+.15);
  const V=6000-(6000-1199)*qio(sg(t,b(3),b(6)));
  document.querySelectorAll('#num .stk').forEach((s,j)=>{const k=3-j,pw=10**k,low=V%pw,car=k?Math.max(0,low-(pw-1)):V%1;s.style.transform='translateY('+(-(Math.floor(V/pw)%10+car)*1.02)+'em)'});
  const done=t>=b(6);$('num').style.color=done?'#E8675F':'#F7F7F5';$('zl').textContent=t>=b(3)?'zł':'zł?';
  const pre=t<b(6)&&t>=b(6)-.13?-.03*sg(t,b(6)-.13,b(6)):0;$('num').style.transform='scale('+(done?0.94+0.06*bo(sg(t,b(6),b(6)+.45)):1+pre)+')';
  $('note').style.opacity=1-sg(t,b(3),b(3)+.2);
  // 2. cennik
  letters($('rh'),t,b(7));
  document.querySelectorAll('.row').forEach((r,i)=>{const a=b(7)+.15+i*P*.9,q=eo(sg(t,a,a+.6));r.querySelector('.hl').style.transform='scaleX('+q+')';
    r.querySelector('.a').style.transform='translateY('+((1-q)*120)+'%)';const it=r.querySelector('i');it.style.transform='translateY('+((1-eo(sg(t,a+.1,a+.7)))*120)+'%)';
    it.textContent=it.dataset.pre+fmt(ROWS[i][1]*qio(sg(t,a+.1,a+.75)))+' zł'});
  // 3. telefon: antycypacja w dół, wjazd od dołu w 3D, blik, ekrany wypychają się co bit, plusy z back-out
  letters($('t3'),t,b(11)+.05);
  const q3=eo(sg(t,b(11),b(11)+.85)),y=(1-q3)*1100,ry=-26+20*q3+1.5*Math.sin((t-b(11))*.9)*q3;
  $('ph').style.transform='translateY('+y+'px) rotateY('+ry+'deg) rotateX('+(6*(1-q3))+'deg)';
  $('gl').style.backgroundPosition=(100-200*qio(sg(t,b(12),b(12)+.9)))+'% 0';
  const si=Math.max(0,Math.min(PH.length-1,Math.floor((t-b(11))/P)));
  document.querySelectorAll('#scr img').forEach((im,i)=>{const a=b(11+i),q=qio(sg(t,a,a+.32));
    if(i===si){im.style.visibility='visible';im.style.transform='translateY('+(i?(1-q)*100:0)+'%)';im.style.filter='none';im.style.zIndex=2}
    else if(i===si-1&&q<1){im.style.visibility='visible'}
    else if(i===si-1){im.style.visibility='hidden'}else im.style.visibility='hidden';
    if(i===si-1){const qn=qio(sg(t,b(11+si),b(11+si)+.32));im.style.visibility=qn<1?'visible':'hidden';im.style.transform='translateY('+(-qn*30)+'%)';im.style.filter='brightness('+(1-.5*qn)+')';im.style.zIndex=1}});
  document.querySelectorAll('.chip').forEach((ch,i)=>{const a=b(12+2*i)-.05,q=sg(t,a,a+.5),s=ch.classList.contains('l')?-1:1;
    ch.style.opacity=q>0?Math.min(1,q*4):0;ch.style.transform='translateX('+(s*(1-eo(q))*260+s*-14*sg(t,a,b(19)))+'px) scale('+(.7+.3*bo(q))+')'});
  $('cap').style.opacity=sg(t,b(12),b(12)+.4);
  // 4. STRONA
  letters($('np'),t,b(19)+.1);
  document.querySelectorAll('#st .w>span').forEach((c,i)=>{const a=b(20)+i*P/2,q=eo(sg(t,a,a+.45));c.style.transform='translateY('+((1-q)*112)+'%)'});
  letters($('sub'),t,b(23));
  // 5. finał: wżuch w górę
  const q5=cio(sg(t,b(25)-.15,b(25)+.6));$('ein').style.transform='translateY('+((1-q5)*1920)+'px)';
  document.querySelector('#e .t').style.opacity=sg(t,b(25)+.35,b(25)+.6);const cq=eo(sg(t,b(26),b(26)+.5));document.querySelector('#e .cta').style.clipPath='inset(0 '+(100-cq*100)+'% 0 0)';
  document.querySelector('#e .s').style.opacity=sg(t,b(26)+.3,b(26)+.6);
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
  const only = process.env.FRAMES ? process.env.FRAMES.split(',').map(Number) : null;
  const N = Math.round(T * RF), bad = new Set();
  for (let i = 0; i < N; i++) {
    if (only && !only.some(s => Math.round(s * RF) === i)) continue;
    await p.evaluate(t => window.upd(t), i / RF);
    if (errs.length) throw new Error(errs.join(' | '));
    (await p.evaluate(() => [...document.querySelectorAll('#h1a,#lead,#num,#rh,.row,#t3,.chip,#np,#st,#sub')].filter(e => e.closest('.sc').style.display === 'block' && !e.closest('.sc').style.clipPath.startsWith('polygon') && getComputedStyle(e).opacity > .5)
      .map(e => { const g = document.createRange(); g.selectNodeContents(e); const r = g.getBoundingClientRect(); return r.width && (r.left < 30 || r.right > 1050) ? e.textContent.slice(0, 20) + ' [' + Math.round(r.left) + ',' + Math.round(r.right) + ']' : null; }).filter(Boolean)))
      .forEach(x => bad.add(x));
    await p.screenshot({ path: path.join(only ? ROOT + '/studio/content/out' : fr, only ? `adc-test-${i}.jpg` : String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 92 });
  }
  await br.close();
  if (bad.size) console.warn('UWAGA tekst poza kadrem: ' + [...bad].slice(0, 12).join('; '));
  if (only) return;
  const out = path.join(ROOT, 'studio/content/out/reel-ad-cena.mp4'), m = path.join(ROOT, 'studio/video/music', MUSIC);
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(RF), '-i', path.join(fr, '%05d.jpg'), '-t', String(T), '-i', m,
    '-filter_complex', `[0:v]tmix=frames=2,fps=${FPS}[v];[1:a]aresample=48000,afade=t=out:st=${T - 1.2}:d=1.2,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.72:level=false[a]`,
    '-map', '[v]', '-map', '[a]', '-t', String(T), '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', String(FPS), '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out]);
  const o = spawnSync('ffmpeg', ['-hide_banner', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], { encoding: 'utf8' }).stderr;
  console.log('→', path.relative(ROOT, out), T + 's', (o.match(/I:\s+-?[\d.]+ LUFS/g) || []).pop(), (o.match(/Peak:\s+-?[\d.]+/g) || []).pop());
})().catch(e => { console.error(e.stack || e); process.exit(1); });
