// Reels Szkico „Od szkicu do strony” — motion bez cięć (referencje 15.12.2026, studio/video/REFERENCES.md):
// jeden obiekt przechodzi przez wszystkie sceny — czerwony grafit ołówka (#E8675F):
// chaos problemów klienta zbiega się w kropkę → kropka rysuje szkic strony → skanuje go w prawdziwą stronę →
// staje się kropką na końcu zdania → gałką przełącznika cen → czerwoną ścianą „STRONA” na dropie →
// przyciskiem „wyślij” w wiadomości → kropką w haśle na końcu. Muzyka Komiku 136 BPM, drop na b(24).
//   node studio/tools/flow_reel.js → studio/content/out/reel-flow.mp4 (+ okładka reel-flow-cover.jpg)
//   FRAMES=1,5.2 node studio/tools/flow_reel.js → klatki testowe studio/content/out/flow-test-*.jpg
// Zasady: tylko Jost, bez narożników i REC, kamera stoi, bez trzęsienia; render 120 kl./s → motion blur w 30.
const { chromium } = require('playwright');
const fs = require('node:fs'), path = require('node:path'), os = require('node:os'), { execFileSync, spawnSync } = require('node:child_process');
const { pathToFileURL } = require('node:url');
const ROOT = path.resolve(__dirname, '../..'), FPS = 30, RF = +(process.env.RF || 120), furl = p => pathToFileURL(path.resolve(ROOT, p)).href;
const MUSIC = 'komiku-action-techno.mp3', DROP = 45.496, PER = 0.4412, b = n => +(n * PER).toFixed(3), T = b(36), MS = +(DROP - b(24)).toFixed(3);
const OUT = path.join(ROOT, 'studio/content/out');
const SFX = [[4.5, 'pop_soft_1', .5], [11.4, 'swipe_1', .45], [13, 'whoosh_air_1', .5], [15, 'pop_click', .5], [16, 'snap_a', .35], [17, 'snap_c', .35],
  [18, 'whoosh_flyby_1', .45], [20, 'tick', .6], [22.2, 'riser_short_1', .4], [24, 'cine_impact', .55], [28, 'whoosh_fast_2', .45], [30.5, 'snap_b', .45],
  [31.8, 'triangle', .35], [33.2, 'logo_sting', .45]];
const LABELS = [['Strona z 2014 roku', 110, 640], ['Brak cennika', 700, 600], ['Nie ma Cię w Google', 640, 860], ['Nie działa na telefonie', 110, 1340], ['Tylko profil na Facebooku', 500, 1500]];
const SCREENS = ['polysk-detailing', 'oktan', 'komis-auto'];
// szkic strony: kolejne pociągnięcia ołówka (kropka przeskakuje między nimi jak podniesiony ołówek)
const R = (x, y, w, h, r) => `M${x + r},${y} H${x + w - r} Q${x + w},${y} ${x + w},${y + r} V${y + h - r} Q${x + w},${y + h} ${x + w - r},${y + h} H${x + r} Q${x},${y + h} ${x},${y + h - r} V${y + r} Q${x},${y} ${x + r},${y}`;
const SK = [R(300, 500, 480, 1000, 40), 'M340,580 H470', 'M690,572 H740', 'M690,592 H740', R(340, 640, 400, 320, 4), 'M340,640 L740,960', 'M740,640 L340,960',
  'M340,1020 H700', 'M340,1070 H600', R(340, 1130, 220, 80, 4), 'M340,1280 H740', 'M340,1320 H690', 'M340,1360 H720'];
const LOGO_L = furl('studio/brand/logo/szkico-lockup-light.svg');

const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="${furl('design/fonts/jost/jost.css')}"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;font-family:'Jost Variable';position:relative;background:radial-gradient(110% 70% at 50% 45%,#1C1E20 0%,#111213 60%,#0A0B0B 100%);color:#F7F7F5}
.L{position:absolute;inset:0}svg.L{width:1080px;height:1920px}
.w{display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.1em;margin-bottom:-.1em}.w>span,.ch{display:inline-block}
#hook{top:230px;left:90px;right:60px;font-size:76px;font-weight:600;line-height:1.12;letter-spacing:-.01em;position:absolute}#hook .g{color:#8F9296;font-weight:500}
.lab{position:absolute;font-size:34px;color:#B5B8BB;white-space:nowrap;transform-origin:left center}.lab b{position:absolute;left:-26px;top:50%;width:12px;height:12px;margin-top:-6px;border-radius:50%;background:#F7F7F5}
.cap{position:absolute;left:90px;top:270px;font-size:84px;font-weight:600;letter-spacing:-.015em;white-space:nowrap}
#cap2{color:#111213}#per{display:inline-block;width:.28em}
#paper{background:radial-gradient(110% 70% at 50% 45%,#FBFBF9 0%,#F1F1EE 65%,#E5E5E1 100%)}
#ph{position:absolute;left:284px;top:484px;width:512px;height:1032px;perspective:1600px}
#bez{position:absolute;inset:0;border-radius:56px;background:#0E0F10;box-shadow:0 60px 130px rgba(17,18,19,.35)}
#scr{position:absolute;left:16px;top:16px;width:480px;height:1000px;border-radius:40px;overflow:hidden}
#scr img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:top}
#gl{position:absolute;inset:0;background:linear-gradient(105deg,transparent 35%,rgba(255,255,255,.26) 48%,transparent 60%);background-size:300% 100%}
#scan{position:absolute;left:300px;width:480px;height:6px;margin-top:-3px;background:#E8675F;border-radius:3px}
#note{position:absolute;left:0;right:0;top:1585px;text-align:center;font-size:32px;color:#56585B}
#tg{color:#111213}#tgh{position:absolute;left:0;right:0;top:560px;text-align:center;font-size:58px;font-weight:600}
.tl{position:absolute;top:792px;font-size:46px;font-weight:500;white-space:nowrap}#tl1{right:680px}#tl2{left:680px}
#trk{position:absolute;left:420px;top:764px;width:240px;height:112px;border-radius:56px;transform-origin:center}
.pr{position:absolute;left:0;right:0;top:930px;text-align:center;font-size:220px;font-weight:650;letter-spacing:-.035em;line-height:1.1;white-space:nowrap}
.chip{position:absolute;font-size:40px;font-weight:500;background:#111213;color:#F7F7F5;padding:22px 34px;border-radius:2px;white-space:nowrap;box-shadow:0 24px 60px rgba(17,18,19,.25)}
.chip.l{left:110px;transform-origin:left center}.chip.r{right:110px;transform-origin:right center}
#cur{position:absolute;left:0;top:0;width:64px;height:64px}
#wall{background:#C2362F}#wn{position:absolute;left:90px;top:600px;font-size:120px;font-weight:500}
#ws{position:absolute;left:0;right:0;top:760px;text-align:center;font-size:225px;font-weight:650;letter-spacing:-.02em;white-space:nowrap}
#wsub{position:absolute;left:0;right:0;top:1060px;text-align:center;font-size:54px;white-space:nowrap}
#dmh{position:absolute;left:0;right:0;top:640px;text-align:center;font-size:38px;color:#A4A7AA}
#inp{position:absolute;left:90px;top:1250px;width:770px;height:100px;border-radius:50px;background:#1E2022;padding:0 44px;font-size:48px;line-height:100px;white-space:nowrap}
#ph1{color:#8A8D90}#typ{font-weight:600}#car{display:inline-block;width:3px;height:52px;background:#F7F7F5;vertical-align:middle;margin-left:4px}
.bub{position:absolute;font-size:46px;line-height:1.3;padding:26px 36px;border-radius:30px;max-width:760px}
#b1{right:90px;top:860px;background:#C2362F;font-weight:600;border-bottom-right-radius:6px;transform-origin:right bottom}
#b2{left:90px;top:1010px;background:#1E2022;border-bottom-left-radius:6px;transform-origin:left bottom}
#dots{position:absolute;left:90px;top:1010px;background:#1E2022;border-radius:30px;padding:30px 36px;display:flex;gap:14px}#dots i{width:16px;height:16px;border-radius:50%;background:#A4A7AA}
#arr{position:absolute;left:0;top:0;width:46px;height:46px}
#end .lk{position:absolute;left:50%;top:700px;height:140px;transform:translateX(-50%)}
#slog{position:absolute;left:0;right:0;top:920px;text-align:center;font-size:74px;font-weight:600;white-space:nowrap}#per2{display:inline-block;width:.26em}
#cta{position:absolute;left:0;right:0;top:1080px;text-align:center;font-size:44px;color:#C9CACB;white-space:nowrap}
#url{position:absolute;left:0;right:0;top:1160px;text-align:center;font-size:38px;color:#A4A7AA}
#dot{position:absolute;left:0;top:0;border-radius:50%;background:#E8675F}
</style></head><body>
<div class="L" id="chaos">
  <svg class="L" id="cs">${LABELS.map((_, i) => `<path id="cv${i}" fill="none" stroke="rgba(247,247,245,.28)" stroke-width="2"/><circle id="pu${i}" r="5" fill="#F7F7F5"/>`).join('')}</svg>
  ${LABELS.map(([t], i) => `<p class="lab" id="lb${i}"><b></b>${t}</p>`).join('')}
  <h1 id="hook" class="sp">Klienci szukają Cię w&nbsp;Google <span class="g">i&nbsp;trafiają do konkurencji.</span></h1>
</div>
<div class="L" id="paper"></div>
<p class="cap sp" id="cap1">Najpierw szkic,</p>
<div id="ph"><div id="bez"></div><div id="scr">${SCREENS.map((s, i) => `<img id="im${i}" src="${furl(`sites/portfolio/${s}-m.webp`)}">`).join('')}<div id="gl"></div></div></div>
<svg class="L" id="sk">${SK.map((d, i) => `<path id="sk${i}" d="${d}" fill="none" stroke="#F7F7F5" stroke-opacity=".85" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>`).join('')}</svg>
<div id="scan"></div>
<p class="cap sp" id="cap2">potem strona<span id="per"></span></p><p id="note">Projekty koncepcyjne Szkico</p>
<div class="L" id="tg"><p id="tgh" class="sp">Ile kosztuje strona?</p><p class="tl" id="tl1">Wizytówka</p><div id="trk"></div><p class="tl" id="tl2">Strona firmowa</p>
  <p class="pr sp" id="pa">799 zł</p><p class="pr sp" id="pb">1&nbsp;199 zł</p>
  <p class="chip l" id="c0" style="top:1250px">Domena w cenie</p><p class="chip r" id="c1" style="top:1370px">Działa na telefonie</p><p class="chip l" id="c2" style="top:1490px">Stała cena z góry</p>
  <svg id="cur" viewBox="0 0 32 32"><path d="M6 3 L6 26 L12 20 L16 29 L20 27 L16 18 L24 18 Z" fill="#111213" stroke="#F7F7F5" stroke-width="2" stroke-linejoin="round"/></svg></div>
<div class="L" id="dm"><p id="dmh">Wiadomość do @szkico.pl</p>
  <p class="bub" id="b1">STRONA</p><div id="dots"><i></i><i></i><i></i></div><p class="bub" id="b2">Cześć! Umówmy bezpłatną konsultację (20&nbsp;min).</p>
  <div id="inp"><span id="ph1">Napisz wiadomość…</span><span id="typ"></span><span id="car"></span></div></div>
<div class="L" id="end"><img class="lk" src="${LOGO_L}"><p id="slog" class="sp">Od szkicu do strony<span id="per2"></span></p>
  <p id="cta" class="sp">Napisz „STRONA” · bezpłatna konsultacja</p><p id="url">szkico.pl · domena w cenie</p></div>
<div class="L" id="wall"><p id="wn" class="sp">Napisz</p><p id="ws">${'STRONA'.split('').map(c => `<span class="w"><span>${c}</span></span>`).join('')}</p><p id="wsub" class="sp">w wiadomości na Instagramie</p></div>
<div id="dot"></div>
<svg id="arr" viewBox="0 0 24 24"><path d="M12 19 V5 M5 12 L12 5 L19 12" fill="none" stroke="#F7F7F5" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
<script>
const P=${PER},b=n=>n*P,cl=x=>Math.min(1,Math.max(0,x)),sg=(t,a,z)=>cl((t-a)/(z-a)),L=(a,z,q)=>a+(z-a)*q,
 eo=x=>x>=1?1:1-Math.pow(2,-10*x),ei=x=>x<=0?0:Math.pow(2,10*x-10),qio=x=>x<.5?16*x**5:1-Math.pow(-2*x+2,5)/2,cio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,
 bo=x=>{const c=1.5;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const $=id=>document.getElementById(id),C=[540,1060],LAB=${JSON.stringify(LABELS)};
document.querySelectorAll('.sp').forEach(el=>{const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();
  c.textContent.split(/( )/).forEach(w=>{if(!w)return;if(w===' '){f.append(w);return}const o=document.createElement('span');o.className='w';const i=document.createElement('span');
  [...w].forEach(ch=>{const s=document.createElement('span');s.className='ch';s.textContent=ch;i.append(s)});o.append(i);f.append(o)});c.replaceWith(f)}else if(c.id!=='per'&&c.id!=='per2')walk(c)})};walk(el)});
const letters=(el,t,a,out)=>{el.querySelectorAll('.ch').forEach((c,i)=>{const q=a==null?1:eo(sg(t,a+i*.018,a+i*.018+.6)),o=out?ei(sg(t,out+i*.01,out+i*.01+.35)):0;c.style.transform='translateY('+((1-q)*115-o*115)+'%)'})};
const show=(id,v)=>{$(id).style.display=v?'block':'none'};
// krzywe chaosu: od środka do węzła etykiety
const CV=LAB.map(([,x,y],i)=>{const p=$('cv'+i);p.setAttribute('d','M'+C[0]+','+C[1]+' C'+C[0]+','+((C[1]+y)/2)+' '+x+','+((C[1]+y)/2)+' '+x+','+y);return [p,p.getTotalLength()]});
const SKP=[...document.querySelectorAll('#sk path')].map(p=>[p,p.getTotalLength()]),SKL=SKP.reduce((s,[,l])=>s+l,0),HOP=.05;
const center=el=>{const r=el.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]};
let dot=[540,1060,0];
window.upd=t=>{
  // —— 1. chaos (0–b4.5)
  show('chaos',t<b(5));letters($('hook'),t,null,b(3.2));
  const conv=cio(sg(t,b(3),b(4.5)));
  CV.forEach(([p,l],i)=>{const s=l*(1-conv);p.setAttribute('stroke-dasharray',s+' '+(l+10));
    const lp=p.getPointAtLength(s),lb=$('lb'+i);lb.style.left=(lp.x+26)+'px';lb.style.top=(lp.y-24)+'px';lb.style.transform='scale('+(1-conv*.7)+')';lb.style.opacity=1-sg(conv,.55,.9);
    const ph=((t*.55+i*.21)%1),pp=p.getPointAtLength(s*(1-ph)),pu=$('pu'+i);pu.setAttribute('cx',pp.x);pu.setAttribute('cy',pp.y);pu.setAttribute('opacity',conv>.05?0:Math.sin(ph*Math.PI)*.9)});
  if(t<b(4.5))dot=[540,1060,16*bo(sg(t,b(3.6),b(4.5)))];
  // —— 2. szkic (b5–b11): kropka rysuje
  const dq=sg(t,b(5),b(11)),SN=SKP.length;let acc=0,tot=SKL+HOP*SKL*SN;
  const drawn=dq*tot;show('sk',t>=b(4.5)&&t<b(13.4));
  SKP.forEach(([p,l],i)=>{const a=acc,z=acc+l;const s=Math.max(0,Math.min(l,drawn-a));p.setAttribute('stroke-dasharray',s+' '+(l+10));
    if(t>=b(5)&&t<b(11)&&drawn>=a&&drawn<z){const q=p.getPointAtLength(s);dot=[q.x,q.y,14]}
    if(t>=b(5)&&t<b(11)&&drawn>=z&&drawn<z+HOP*SKL&&i<SN-1){const q0=p.getPointAtLength(l),q1=SKP[i+1][0].getPointAtLength(0),h=cio((drawn-z)/(HOP*SKL));dot=[L(q0.x,q1.x,h),L(q0.y,q1.y,h)-Math.sin(h*Math.PI)*40,14]}
    acc=z+HOP*SKL});
  if(t>=b(4.5)&&t<b(5)){const q=cio(sg(t,b(4.5),b(5))),s0=SKP[0][0].getPointAtLength(0);dot=[L(540,s0.x,q),L(1060,s0.y,q),L(16,14,q)]}
  $('sk').style.opacity=1-sg(t,b(11.6),b(13));
  show('cap1',t>=b(5)&&t<b(13));letters($('cap1'),t,b(5.2),b(12.4));
  // —— 3. skan w prawdziwą stronę (b11–b13), papier z kropki (b13–b14)
  if(t>=b(11)&&t<b(11.4)){const q=qio(sg(t,b(11),b(11.4)));dot=[L(720,540,q),L(1360,500,q),14]}
  const scq=qio(sg(t,b(11.4),b(13)));if(t>=b(11.4)&&t<b(13))dot=[540,L(500,1500,scq),14];
  show('scan',t>=b(11.4)&&t<b(13.1));$('scan').style.top=L(500,1500,scq)+'px';
  show('ph',t>=b(11.4)&&t<b(19));
  $('scr').style.clipPath='inset(0 0 '+((1-scq)*100)+'% 0 round 40px)';$('scr').style.borderRadius='40px';
  const bz=eo(sg(t,b(13),b(13.9)));$('bez').style.opacity=bz;$('bez').style.transform='scale('+(1.04-.04*bz)+')';
  const pc=cio(sg(t,b(13),b(14)));show('paper',t>=b(13)&&t<b(24.6));$('paper').style.clipPath='circle('+(pc*2300)+'px at 540px 1500px)';
  if(t>=b(13)&&t<b(14))dot=[540,1500,14*(1-sg(t,b(13),b(13.3)))+14*sg(t,b(13.6),b(14))];
  // telefon: lekki 3D, blik, ekrany wypychają się w bok, wyjazd w górę
  const ry=-7*eo(sg(t,b(13),b(14.6))),ex=ei(sg(t,b(18),b(18.9)));
  $('ph').style.transform='translateY('+(-1500*ex)+'px) scale('+(1-.12*ex)+')';$('bez').parentNode.style.transformStyle='preserve-3d';
  $('bez').style.transform+=' rotateY('+ry+'deg)';$('scr').style.transform='rotateY('+ry+'deg)';
  $('gl').style.backgroundPosition=(100-200*qio(sg(t,b(14),b(15.2))))+'% 0';
  [0,1,2].forEach(i=>{const im=$('im'+i),qi=i?qio(sg(t,b(15+i),b(15+i)+.38)):1,qn=i<2?qio(sg(t,b(16+i),b(16+i)+.38)):0;
    im.style.transform='translateX('+((1-qi)*100-qn*35)+'%)';im.style.filter='brightness('+(1-.5*qn)+')';im.style.zIndex=i;im.style.display=qi>0&&qn<1?'block':'none'});
  show('cap2',t>=b(13.8)&&t<b(19));letters($('cap2'),t,b(14),b(18));
  show('note',t>=b(14)&&t<b(19));$('note').style.opacity=sg(t,b(14.5),b(15.2))*(1-sg(t,b(18),b(18.4)));
  const per=center($('per'));per[1]+=24;
  if(t>=b(14)&&t<b(18)){const q=cio(sg(t,b(14.2),b(15))),mx=L(540,per[0],q),my=L(1500,per[1],q)-Math.sin(q*Math.PI)*260;dot=[mx,my,L(14,13,q)*(t>=b(15)?.9+.1*bo(sg(t,b(15),b(15.5))):1)]}
  // —— 4. przełącznik cen (b18–b24)
  show('tg',t>=b(18.4)&&t<b(24.8));letters($('tgh'),t,b(18.6));
  const kq=bo(sg(t,b(20),b(20.9))),tq=sg(t,b(18.7),b(19.4));
  $('trk').style.transform='scaleX('+eo(tq)+')';$('trk').style.background=sg(t,b(20),b(20.5))>.5?'#111213':'#CFCFCA';
  ['tl1','tl2'].forEach((id,i)=>{const e=$(id),q=eo(sg(t,b(18.9)+i*.08,b(19.9)+i*.08));e.style.opacity=q;e.style.transform='translateX('+((1-q)*(i?60:-60))+'px)';
    e.style.color=(t>=b(20.4))===(i===1)?'#111213':'#6B6E71'});
  if(t>=b(18)&&t<b(23.4)){const q=cio(sg(t,b(18),b(19))),kx=L(476,604,kq);dot=[L(per[0],kx,q),L(per[1],820,q)-Math.sin(q*Math.PI)*200,L(13,42,q)*(t>=b(20)&&t<b(20.3)?.86:1)]}
  letters($('pa'),t,b(19.2),b(20));letters($('pb'),t,b(20.9));show('pa',t<b(21.2));
  [0,1,2].forEach(i=>{const q=sg(t,b(21+i*.5),b(21+i*.5)+.5),c=$('c'+i);c.style.opacity=Math.min(1,q*4);c.style.transform='translateX('+((1-eo(q))*(i%2?160:-160))+'px) scale('+(.7+.3*bo(q))+')'});
  const cq=qio(sg(t,b(19),b(19.9))),cl2=sg(t,b(20),b(20.9));
  $('cur').style.transform='translate('+(L(L(900,486,cq),614,eo(cl2))-6)+'px,'+(L(1400,830,cq)-4)+'px) scale('+(t>=b(20)&&t<b(20.25)?.85:1)+')';$('cur').style.opacity=1-sg(t,b(21),b(21.5));
  // —— 5. ściana na dropie (b24–b28.9): z gałki na cały kadr, potem w przycisk „wyślij”
  const wo=eo(sg(t,b(24),b(24)+.55)),wc=cio(sg(t,b(28),b(29))),wr=t<b(28)?L(42,2300,wo):L(2300,46,wc),wx=L(604,930,wc),wy=L(820,1300,wc);
  show('wall',t>=b(23.9)&&t<b(29));$('wall').style.clipPath='circle('+wr+'px at '+wx+'px '+wy+'px)';
  if(t>=b(23.4)&&t<b(24))dot=[604,820,42*(1-.12*sg(t,b(23.4),b(24)))];
  letters($('wn'),t,b(24.3),b(27.6));letters($('wsub'),t,b(27),b(27.8));
  document.querySelectorAll('#ws .w>span').forEach((c,i)=>{const a=b(24.6)+i*P/2,q=eo(sg(t,a,a+.45)),o=ei(sg(t,b(27.7)+i*.02,b(27.7)+i*.02+.35));c.style.transform='translateY('+((1-q)*115-o*115)+'%)'});
  // —— 6. wiadomość (b28–b32)
  show('dm',t>=b(28)&&t<b(33));const dmo=ei(sg(t,b(32),b(32.6)));$('dm').style.transform='translateY('+(-260*dmo)+'px)';$('dm').style.opacity=1-dmo;
  const ty=Math.floor(6*sg(t,b(29.2),b(30.3))),sent=t>=b(30.5);$('typ').textContent=sent?'':'STRONA'.slice(0,ty);$('ph1').style.display=ty&&!sent?'none':'inline';
  $('car').style.opacity=(Math.floor(t/0.42)%2||t<b(30.3))&&!sent?1:0;
  const bq=eo(sg(t,b(30.5),b(31.3)));$('b1').style.opacity=sent?1:0;$('b1').style.transform='translate('+((1-bq)*-250)+'px,'+((1-bq)*330)+'px) scale('+(.6+.4*bq)+')';
  $('dots').style.display=t>=b(31)&&t<b(31.8)?'flex':'none';document.querySelectorAll('#dots i').forEach((d,i)=>{d.style.transform='translateY('+(-10*Math.max(0,Math.sin((t*7-i*.9))))+'px)'});
  const rq=sg(t,b(31.8),b(31.8)+.5);$('b2').style.opacity=rq>0?1:0;$('b2').style.transform='scale('+(.6+.4*bo(rq))+')';
  if(t>=b(29)&&t<b(32.4))dot=[930,1300,46*(t>=b(30.5)&&t<b(30.75)?.84:1)];
  // —— 7. finał: kropka w haśle
  show('end',t>=b(32.4));const p2=center($('per2'));p2[1]+=22;
  const lg=eo(sg(t,b(32.6),b(33.4)));document.querySelector('#end .lk').style.opacity=lg;document.querySelector('#end .lk').style.transform='translateX(-50%) translateY('+((1-lg)*40)+'px)';
  letters($('slog'),t,b(32.7));letters($('cta'),t,b(33.6));$('url').style.opacity=sg(t,b(34.2),b(34.8));
  if(t>=b(32.4)){const q=cio(sg(t,b(32.4),b(33.2)));dot=[L(930,p2[0],q),L(1300,p2[1],q)-Math.sin(q*Math.PI)*300,L(46,13,q)*(t>=b(33.2)?.9+.1*bo(sg(t,b(33.2),b(33.7))):1)]}
  // kropka + strzałka „wyślij”
  const d=$('dot');d.style.width=d.style.height=(2*dot[2])+'px';d.style.transform='translate('+(dot[0]-dot[2])+'px,'+(dot[1]-dot[2])+'px)';
  d.style.display=dot[2]>.5&&!(t>=b(24)&&t<b(29))?'block':'none';
  const ar=$('arr');ar.style.display=t>=b(29)&&t<b(32.5)?'block':'none';ar.style.transform='translate('+(930-23)+'px,'+(1300-23)+'px) scale('+(dot[2]/46)+')';
};
</script></body></html>`;

(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'flow-')), fr = path.join(tmp, 'fr'); fs.mkdirSync(fr);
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
    (await p.evaluate(() => [...document.querySelectorAll('#hook,.lab,.cap,#note,#tgh,.tl,.pr,.chip,#wn,#ws,#wsub,#dmh,.bub,#inp,#slog,#cta,#url')]
      .filter(e => e.offsetParent !== null && getComputedStyle(e).display !== 'none' && +getComputedStyle(e).opacity > .5)
      .map(e => { const g = document.createRange(); g.selectNodeContents(e); const r = g.getBoundingClientRect(); return r.width && (r.left < 24 || r.right > 1056) && r.bottom > 0 && r.top < 1920 ? e.textContent.slice(0, 20) + ' [' + Math.round(r.left) + ',' + Math.round(r.right) + ']' : null; }).filter(Boolean)))
      .forEach(x => bad.add(x));
    await p.screenshot({ path: only ? path.join(OUT, `flow-test-${(i / RF).toFixed(2)}.jpg`) : path.join(fr, String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 92 });
  }
  if (!only) { await p.evaluate(t => window.upd(t), 1.0); await p.screenshot({ path: path.join(OUT, 'reel-flow-cover.jpg'), type: 'jpeg', quality: 92 }); }
  await br.close();
  if (bad.size) console.warn('UWAGA tekst poza kadrem: ' + [...bad].slice(0, 12).join('; '));
  if (only) return;
  const out = path.join(OUT, 'reel-flow.mp4'), m = path.join(ROOT, 'studio/video/music', MUSIC);
  const ins = ['-framerate', String(RF), '-i', path.join(fr, '%05d.jpg'), '-ss', String(MS), '-t', String(T), '-i', m];
  SFX.forEach(([, f]) => ins.push('-i', path.join(ROOT, 'studio/video/sfx', f + '.wav')));
  const sf = SFX.map(([at, , v], i) => `[${i + 2}:a]aresample=48000,volume=${v},adelay=${Math.round(b(at) * 1000)}:all=1[s${i}]`).join(';');
  const fc = `[0:v]tmix=frames=${RF / 60},fps=${FPS}[v];[1:a]aresample=48000,afade=t=in:d=0.3,afade=t=out:st=${(T - 1.2).toFixed(2)}:d=1.2[m];${sf};` +
    `[m]${SFX.map((_, i) => `[s${i}]`).join('')}amix=inputs=${SFX.length + 1}:normalize=0:duration=first,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.72:level=false[a]`;
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', ...ins, '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-t', String(T),
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', String(FPS), '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out]);
  const o = spawnSync('ffmpeg', ['-hide_banner', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], { encoding: 'utf8' }).stderr;
  console.log('→', path.relative(ROOT, out), T + 's', (o.match(/I:\s+-?[\d.]+ LUFS/g) || []).pop(), (o.match(/Peak:\s+-?[\d.]+/g) || []).pop());
})().catch(e => { console.error(e.stack || e); process.exit(1); });
