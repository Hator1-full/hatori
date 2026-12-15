// Reels Szkico z lektorem (ElevenLabs, studio/tools/vo.py) i dynamiczną animacją klatka po klatce. 1080×1920, 30 fps.
//   node studio/tools/vo_reel.js 3s|szkic   → studio/content/out/reel-vo-<nazwa>.mp4 + _cover.jpg + .srt
// Zasady właściciela: pierwsza klatka = okładka z nagłówkiem, tylko Jost, bez ramek-narożników i kropki REC,
// napisy pod telefonem (nie na zrzucie), ~-14 LUFS, pik ≤ -1.5 dB.
// Dynamika (uwaga właściciela 15.12: „nudne, te same dźwięki, spokojna muzyka”): energiczna muzyka z dropem,
// cięcia i akcenty w rytm, potrząsanie kamery na uderzeniach, najazdy, błyski, glitch, inne SFX w każdej rolce,
// elementy nigdy nie wychodzą poza swoje kontenery (cyfra mieści się w okręgu).
const { chromium } = require('playwright');
const fs = require('node:fs'), path = require('node:path'), os = require('node:os'), { execFileSync, spawnSync } = require('node:child_process');
const { pathToFileURL } = require('node:url');
const ROOT = path.resolve(__dirname, '../..'), FPS = 30, TAIL = 2.0;
const furl = p => pathToFileURL(path.resolve(ROOT, p)).href;
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const nb = s => esc(s).replace(/(^|[\s(„])([aiouwzAIOUWZ]) /g, '$1$2&nbsp;');

// miks: lektor -16 LUFS na frazę, muzyka -21 LUFS (właściciel 15.12: przy -30 za cicha, brak energii), pod głosem ducking;
// kontrola: głos min. VO_OVER LU nad podkładem w każdej frazie
const MUSIC_LUFS = -21, VO_OVER = 9;

function timeline(name, gaps) {
  const spec = JSON.parse(fs.readFileSync(path.join(ROOT, `studio/video/vo/reel-${name}.json`), 'utf8'));
  let t = 0; const L = {};
  for (const ln of spec.lines) {
    const m = JSON.parse(fs.readFileSync(path.join(ROOT, `studio/video/vo/reel-${name}/${ln.id}.json`), 'utf8'));
    // pauza ≥ 0.3 s: plik frazy trwa jeszcze 0.22 s po ostatniej literze, następna fraza nie może wejść na poprzednią
    t += Object.keys(L).length ? Math.max(0.3, gaps[ln.id] ?? 0.3) : (gaps[ln.id] ?? 0.1);
    L[ln.id] = { fe: t + m.dur + 0.22, s: t, e: t + m.dur, text: m.text, words: m.words.map(w => ({ w: w.w, s: t + w.s, e: t + w.e })), mp3: path.join(ROOT, `studio/video/vo/reel-${name}/${ln.id}.mp3`) };
    t += m.dur;
  }
  const ids = Object.keys(L);
  ids.slice(1).forEach((id, i) => { if (L[id].s < L[ids[i]].fe + 0.05) throw new Error(`fraza ${id} wchodzi na ${ids[i]}`); });
  return { L, T: t + TAIL };
}
const wordAt = (ln, w) => (ln.words.find(x => x.w.toLowerCase().startsWith(w.toLowerCase())) || ln.words[0]);
// siatka bitów w czasie rolki: muzyka startuje od `start` w pliku, bit o okresie `per` przechodzi przez `ref`
const beatGrid = (ref, per, start, T) => { const out = []; let b = ref - Math.floor((ref - start) / per) * per; for (; b - start < T; b += per) out.push(+(b - start).toFixed(3)); return out; };
const snap = (B, t) => B.reduce((a, b) => Math.abs(b - t) < Math.abs(a - t) ? b : a, B[0]);

async function shot(b, url, w, h, dpr, tmp, name) {
  const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: dpr });
  await p.goto(url, { waitUntil: 'networkidle' });
  await p.addStyleTag({ content: '*{animation:none!important;transition:none!important}[class*=cookie],[id*=cookie]{display:none!important}' });
  await p.evaluate(() => document.querySelectorAll('*').forEach(e => { const c = getComputedStyle(e); if (c.opacity === '0') e.style.opacity = 1; }));
  await p.waitForTimeout(500);
  const f = path.join(tmp, name + '.png'); await p.screenshot({ path: f }); await p.close();
  return pathToFileURL(f).href;
}

const anim = fs.readFileSync(path.join(ROOT, 'studio/brand/logo/szkico-anim.svg'), 'utf8')
  .replace(/<rect[^>]*\/>/, '').replace(/<animate[^>]*\/>/g, '').replace(/<animateMotion[\s\S]*?<\/animateMotion>/, '')
  .replace('<svg ', '<svg id="lg" ').replace(/<title>.*?<\/title>/, '');
const CSS = `*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;font-family:'Jost Variable';position:relative;background:#111213;color:#F7F7F5}
.abs{position:absolute}.logo{left:100px;top:100px;height:52px;z-index:20}
#cam{position:absolute;inset:0;transform-origin:540px 1000px;z-index:2}
.head{left:100px;right:100px;top:220px;z-index:10}
.head .k{font-size:40px;font-weight:450;color:var(--sub);margin-bottom:14px}
.head h1{font-size:112px;font-weight:600;line-height:1.04;letter-spacing:-.03em;transform-origin:0 60%}.head h1 span{display:block;color:var(--sub);font-size:84px;line-height:1.08;margin-top:8px;letter-spacing:-.015em}
.ph{left:294px;top:560px;width:492px;height:1037px;border-radius:56px;border:12px solid #2A2C2F;overflow:hidden;background:#fff;z-index:5}
.in{position:absolute;left:0;top:0;width:390px;height:844px;transform:scale(1.2);transform-origin:0 0;overflow:hidden}
.in img.full{position:absolute;left:0;top:0;width:390px}
.ov{position:absolute;left:0;top:0;width:390px;height:844px;overflow:visible}
.cap{left:80px;right:80px;top:1650px;text-align:center;font-size:60px;font-weight:600;line-height:1.14;letter-spacing:-.01em;z-index:15}
.cap i{font-style:normal;display:inline-block}
#flash{inset:0;background:#fff;opacity:0;z-index:40;pointer-events:none}
.end{inset:0;background:#111213;opacity:0;z-index:30;display:flex;flex-direction:column;align-items:center;justify-content:center}
.end svg{width:860px;height:auto}
.end .t{font-size:64px;font-weight:540;color:#A4A7AA;margin-top:40px;letter-spacing:-.01em}
.end .cta{margin-top:90px;padding:34px 56px;background:#F7F7F5;color:#111213;font-size:52px;font-weight:600;border-radius:3px}
.end .s{margin-top:34px;font-size:38px;color:#A4A7AA}
.lens{position:absolute;left:50px;width:980px;overflow:hidden;opacity:0;z-index:7;border-radius:2px;box-shadow:0 0 0 1px rgba(247,247,245,.16),0 30px 80px rgba(0,0,0,.55)}
.lens>div{position:absolute;left:0;top:0;width:390px;height:844px;transform-origin:0 0}
.spot{position:absolute;left:0;top:0;width:0;height:0;opacity:0;border-radius:2px;box-shadow:0 0 0 3px var(--sp),0 0 0 2000px rgba(8,9,10,.62);pointer-events:none}
.pen{fill:none;stroke-linecap:round;stroke-linejoin:round}`;
const endCard = (t, s) => `<div class="abs end" id="end">${anim}<p class="t">${nb(t)}</p><p class="cta" id="cta">Napisz „STRONA”</p><p class="s">${nb(s)}</p></div><div class="abs" id="flash"></div>`;

const LIB = `
const clamp=x=>Math.min(1,Math.max(0,x)), seg=(t,a,z)=>clamp((t-a)/(z-a));
const eo=x=>1-Math.pow(1-x,3), eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2, back=x=>1+2.4*Math.pow(x-1,3)+1.4*Math.pow(x-1,2);
let SEED=7;const rnd=()=>{SEED=(SEED*16807)%2147483647;return SEED/2147483647-.5};
function roughRect(x,y,w,h,j){const p=[[x,y],[x+w,y],[x+w,y+h],[x,y+h],[x,y]];let d='';
  for(let i=0;i<4;i++){const [a,b]=[p[i],p[i+1]];d+=(i?'L':'M')+(a[0]+rnd()*j)+' '+(a[1]+rnd()*j)+' Q'+((a[0]+b[0])/2+rnd()*j*1.5)+' '+((a[1]+b[1])/2+rnd()*j*1.5)+' '+(b[0]+rnd()*j)+' '+(b[1]+rnd()*j);}
  return d;}
function roughLine(x1,y1,x2,y2,j){return 'M'+(x1+rnd()*j)+' '+(y1+rnd()*j)+' Q'+((x1+x2)/2+rnd()*j*2)+' '+((y1+y2)/2+rnd()*j*2)+' '+(x2+rnd()*j)+' '+(y2+rnd()*j);}
function roughOval(x,y,w,h){const cx=x+w/2,cy=y+h/2,rx=w/2+14,ry=h/2+12;let d='';for(let i=0;i<=44;i++){const a=-2.2+i/44*Math.PI*2.25,k=1+rnd()*.05+i/44*.06;d+=(i?'L':'M')+(cx+Math.cos(a)*rx*k).toFixed(1)+' '+(cy+Math.sin(a)*ry*k).toFixed(1);}return d;}
function draw(el,p){if(!el._L){el._L=el.getTotalLength();el.style.strokeDasharray=el._L;}el.style.strokeDashoffset=el._L*(1-p);el.style.opacity=p>0?1:0;}
// kamera: puls na bitach + wstrząsy na uderzeniach (IMP: [czas, siła])
function camera(t,B,IMP,extra){let p=0;for(const b of B){if(b<=t)p=Math.max(p,Math.exp(-(t-b)/.1));}
  let x=0,y=0,r=0;for(const [ti,a] of IMP){if(t>=ti&&t<ti+.6){const d=Math.exp(-(t-ti)/.13)*a;x+=Math.sin((t-ti)*95)*22*d;y+=Math.cos((t-ti)*77)*16*d;r+=Math.sin((t-ti)*60)*.6*d;}}
  document.getElementById('cam').style.transform='translate('+x+'px,'+y+'px) rotate('+r+'deg) scale('+((1+.022*p)*(extra||1))+')';}
// powolny najazd w każdej frazie (obraz cały czas żyje), reset na początku nowej frazy = cięcie w rytm lektora
function push(t,L){let ss=0;for(const k in L)if(L[k].s<=t)ss=L[k].s;return 1+.04*Math.min(1,(t-ss)/2.4);}
function flash(t,FL){let o=0;for(const [ti,a,c] of FL){if(t>=ti){const v=a*Math.exp(-(t-ti)/.12);if(v>o){o=v;document.getElementById('flash').style.background=c||'#fff';}}}document.getElementById('flash').style.opacity=o;}
// wejście „z uderzeniem”: skala z góry + rozmycie
function slam(el,t,t0,t1,from){if(t<t0||(t1&&t>=t1)){el.style.opacity=0;return;}const k=eo(seg(t,t0,t0+.16));el.style.opacity=1;el.style.transform='scale('+(1+(from||.45)*(1-k))+')';el.style.filter=k<1?'blur('+(1-k)*14+'px)':'none';}
function glitch(el,t,a,z){if(t>=a&&t<z){const f=Math.floor(t*30);const j=((f*7919)%13-6)*3;el.style.filter='drop-shadow('+(8+j)+'px 0 0 rgba(232,40,60,.85)) drop-shadow('+(-8-j)+'px 0 0 rgba(40,210,255,.8))';return j;}return 0;}
function caption(t,lines,skip){const c=document.getElementById('cap');let cur=null;
  for(const [id,l] of Object.entries(lines)){if(skip.includes(id))continue;if(t>=l.s-.1&&t<=l.e+.35)cur=[id,l];}
  if(!cur){c.innerHTML='';c._id=null;return;}
  const [id,l]=cur;if(c._id!==id){c.innerHTML=l.words.map(w=>'<i>'+w.w.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</i>').join(' ').replace(/(^|\\s)<i>([aiouwzAIOUWZ])<\\/i> /g,'$1<i>$2</i>&nbsp;');c._id=id;}
  [...c.children].forEach((e,i)=>{const w=l.words[i],k=seg(t,w.s-.06,w.s+.06);e.style.opacity=.25+.75*k;e.style.transform='translateY('+(1-eo(k))*14+'px) scale('+(.92+.08*eo(k))+')';e.style.color=t>=w.s-.06&&t<w.e+.06?'var(--hl)':'';});
  c.style.opacity=seg(t,l.s-.1,l.s)*(1-seg(t,l.e+.25,l.e+.35));}
function endcard(t,a){const e=document.getElementById('end');const k=seg(t,a,a+.18);e.style.opacity=k;e.style.transform='translateY('+(1-eo(k))*120+'px)';
  const s=document.querySelector('#lg #s'),c=document.querySelector('#lg circle'),g=document.querySelector('#lg g');
  const p=eio(seg(t,a+.1,a+.85));draw(s,p);const pt=s.getPointAtLength(s._L*p);c.setAttribute('cx',pt.x);c.setAttribute('cy',pt.y);
  const gk=seg(t,a+.8,a+1.0);g.setAttribute('opacity',gk);
  slam(document.querySelector('#end .t'),t,a+.95,0,.3);slam(document.getElementById('cta'),t,a+1.3,0,.35);slam(document.querySelector('#end .s'),t,a+1.55,0,.2);}
`;

// ——— REEL 1: „Masz 3 sekundy” — przed / po (Action Techno, drop na „A tak wygląda strona…”) ———
async function reel3s(b, tmp) {
  const { L, T } = timeline('3s', { a1: 0.08, a2: 0.12, a3: 0.32, a4: 0.25, a5: 0.25, a6: 0.25, a7: 0.95, a8: 0.25, a9: 0.4 });
  const DROP = 45.496, PER = 0.4412, MS = DROP - L.a7.s;
  const B = beatGrid(DROP, PER, MS, T);
  const oktan = await shot(b, furl('sites/oktan/index.html'), 390, 844, 2, tmp, 'oktan');
  const W = { wych: wordAt(L.a6, 'Wychodzi'), cena: wordAt(L.a8, 'Cena'), tel: wordAt(L.a8, 'Telefon') };
  const H = L.a3.s - 0.08;                                  // koniec haczyka
  const N2 = snap(B.filter(x => x > 0.5 && x < H - 1), L.a2.s), N1 = snap(B.filter(x => x > N2 + .3 && x < H - .3), (L.a2.s + L.a2.e) / 2);
  const MINUS = W.wych.e + .12, OUT = L.a9.s - .2;
  const IMP = [[MINUS, .5], [L.a7.s, .6]];
  const FL = [[L.a7.s, .5, '#fff']];
  const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="${furl('design/fonts/jost/jost.css')}"><style>${CSS}
  body{--sub:#A4A7AA;--hl:#E8675F}
  #ringw{left:180px;top:610px;width:720px;height:720px;z-index:3}
  #num{left:180px;top:610px;width:720px;height:720px;display:flex;align-items:center;justify-content:center;font-size:470px;font-weight:600;line-height:1;letter-spacing:-.04em;z-index:4;padding-bottom:30px}
  .os{position:absolute;inset:0;background:#fff;font-family:'Liberation Serif','DejaVu Serif',serif;color:#444}
  .os-top{font:9px/1.2 Arial,sans-serif;padding:8px 10px;background:#ddd;color:#00e}.os-top u{margin-right:6px}
  .os-ban{background:#3a6ea5;color:#fff;text-align:center;font-size:25px;padding:26px 10px;letter-spacing:.04em}
  .os-img{height:150px;margin:14px;background:repeating-linear-gradient(45deg,#c9c9c9 0 10px,#d6d6d6 10px 20px)}
  .os p{font-size:10.5px;line-height:1.35;color:#9a9a9a;margin:10px 14px;text-align:justify}.os .os-pr{color:#777;font-size:11px;text-align:left}
  .os-foot{position:absolute;left:0;right:0;bottom:0;font:8px Arial,sans-serif;color:#aaa;background:#eee;padding:8px;text-align:center}
  #minus{left:0;right:0;top:820px;text-align:center;font-size:230px;font-weight:700;letter-spacing:-.045em;color:#E8675F;z-index:6}
  .red{color:#E8675F}
  </style></head><body>
  <img class="abs logo" src="${furl('studio/brand/logo/szkico-lockup-light.svg')}">
  <div id="cam">
  <div class="abs head" id="h0"><h1>Masz 3 sekundy.<span>Tyle klient daje Twojej stronie.</span></h1></div>
  ${[['k1', 'Przed', 'Brak ceny.'], ['k2', 'Przed', 'Brak telefonu.'], ['k3', 'Przed', 'Za mały tekst.'], ['k4', 'Po · projekt koncepcyjny OKTAN', 'Cena od razu.'], ['k5', 'Po · projekt koncepcyjny OKTAN', 'Telefon jednym kliknięciem.']]
    .map(([id, k, h]) => `<div class="abs head" id="${id}" style="opacity:0"><p class="k">${nb(k)}</p><h1${id < 'k4' ? ' class="red"' : ''}>${nb(h)}</h1></div>`).join('')}
  <div class="abs head" id="k0" style="opacity:0"><p class="k">Po · projekt koncepcyjny OKTAN</p><h1>Tak trzyma klienta.</h1></div>
  <svg class="abs" id="ringw" viewBox="0 0 720 720"><circle cx="360" cy="360" r="340" fill="none" stroke="rgba(247,247,245,.12)" stroke-width="12"/><circle id="rg" cx="360" cy="360" r="340" fill="none" stroke="#E8675F" stroke-width="12" stroke-linecap="round" transform="rotate(-90 360 360)"/></svg>
  <div class="abs" id="num">3</div>
  <div class="abs ph" id="p1" style="opacity:0"><div class="in" id="i1"><div class="os">
    <div class="os-top"><u>Strona główna</u><u>O firmie</u><u>Galeria</u><u>Kontakt</u></div>
    <div class="os-ban">WITAMY NA STRONIE<br>NASZEJ FIRMY</div><div class="os-img"></div>
    <p id="tx">Nasza firma działa na rynku od wielu lat. Oferujemy szeroki zakres usług na najwyższym poziomie, z dbałością o każdy szczegół oraz indywidualnym podejściem do każdego klienta. Zapraszamy do zapoznania się z naszą ofertą.</p>
    <p class="os-pr" id="pr">Cennik: ceny ustalane indywidualnie.<br><span id="kt" style="display:inline-block;margin-top:9px">Prosimy o kontakt.</span></p>
    <p>Posiadamy wieloletnie doświadczenie oraz nowoczesny sprzęt. Realizujemy zlecenia dla klientów indywidualnych i firm. Zachęcamy do odwiedzenia zakładki Galeria, gdzie prezentujemy wybrane realizacje z ostatnich lat.</p>
    <div class="os-img" style="height:120px"></div>
    <p>Szczegóły oferty oraz dane kontaktowe znajdą Państwo w zakładce Kontakt. Odpowiadamy na wiadomości w ciągu kilku dni roboczych.</p>
    <div class="os-foot">© 2009 Wszelkie prawa zastrzeżone</div></div>
    <div class="spot" id="sp1" style="--sp:#E8675F"></div></div></div>
  <div class="lens" id="lz1"><div></div></div><div class="lens" id="lz2"><div><img src="${oktan}" style="position:absolute;left:0;top:0;width:390px;height:844px"></div></div>
  <div class="abs" id="minus" style="opacity:0">-1 klient</div>
  <div class="abs ph" id="p2" style="opacity:0"><div class="in" id="i2"><img class="full" src="${oktan}">
    <div class="spot" id="sp2" style="--sp:#F7F7F5"></div></div></div>
  </div>
  <p class="abs cap" id="cap"></p>
  ${endCard('Od szkicu do strony.', 'Bezpłatna konsultacja 20 min · szkico.pl')}
  <script>${LIB}
  const L=${JSON.stringify(L)},W=${JSON.stringify(W)},B=${JSON.stringify(B)},IMP=${JSON.stringify(IMP)},FL=${JSON.stringify(FL)};
  const H=${H},N2=${N2},N1=${N1},MINUS=${MINUS},OUT=${OUT};
  let T1={};const R=id=>{const r=document.getElementById(id).getBoundingClientRect(),o=document.getElementById('i1').getBoundingClientRect();return [(r.x-o.x)/1.2,(r.y-o.y)/1.2,r.width/1.2,r.height/1.2]};
  window.setup=()=>{T1.pr=R('pr');T1.tx=R('tx');T1.nav=R('kt');lz1.firstElementChild.innerHTML=i1.querySelector('.os').outerHTML.replace(/ id="[^"]*"/g,'');
  };
  // lupa: wskazany fragment w powiększeniu nad przyciemnionym telefonem (żeby dało się go przeczytać)
  function lens(el,t,list,t1){let cur=null,s0=0;for(const [a,r] of list)if(t>=a){cur=r;s0=a;}
    if(!cur||t>=t1){el.style.opacity=0;return;}const P=5,w=cur[2]+2*P,h=cur[3]+2*P,S=Math.min(4,980/w),W=w*S,Hh=h*S;
    el.style.width=W+'px';el.style.height=Hh+'px';el.style.left=(540-W/2)+'px';el.style.top=(1080-Hh/2)+'px';
    el.firstElementChild.style.transform='scale('+S+') translate('+(P-cur[0])+'px,'+(P-cur[1])+'px)';
    const k=eo(seg(t,s0+.12,s0+.34)),o=t1-t<.2?(t1-t)/.2:1;el.style.opacity=k*o;el.style.transform='translateY('+(1-k)*40+'px) scale('+(.94+.06*k)+')';}
  // podświetlenie: ekran przyciemniony, wskazany fragment jasny w cienkiej ramce (płynnie przechodzi między fragmentami)
  function spot(el,t,list,t1){let a=null,b=null,k=1;for(const [s0,r] of list)if(t>=s0){a=b||r;b=r;k=eio(seg(t,s0,s0+.28));}
    if(!b||t>=t1){el.style.opacity=0;return;}const P=6,r=a.map((v,i)=>v+(b[i]-v)*k);
    el.style.left=(r[0]-P)+'px';el.style.top=(r[1]-P)+'px';el.style.width=(r[2]+2*P)+'px';el.style.height=(r[3]+2*P)+'px';
    el.style.opacity=eo(seg(t,list[0][0],list[0][0]+.2));}
  // najazd na fragment telefonu: punkt (x,y w px strony 390) ląduje w środku ekranu telefonu
  // najazd WEWNĄTRZ ekranu telefonu (telefon nie rośnie, nie zasłania nagłówka ani napisów)
  function zoomIn(inner,pt,k,s){const S=1+(s-1)*k;let tx=(195-S*pt[0])*k,ty=(422-S*pt[1])*k;
    tx=Math.min(0,Math.max(390-390*S,tx));ty=Math.min(0,Math.max(844-844*S,ty));
    inner.style.transformOrigin='0 0';inner.style.transform='scale(1.2) translate('+tx+'px,'+ty+'px) scale('+S+')';}
  const mid=r=>[r[0]+r[2]/2,r[1]+r[3]/2];
  window.upd=t=>{
    // HAK: odliczanie w okręgu (cyfra zawsze wewnątrz: maks. skala 1.08)
    const n=t<N2?3:t<N1?2:1,n0=n===3?-1:n===2?N2:N1;num.textContent=n;
    const nk=eo(seg(t,n0,n0+.18));num.style.transform='scale('+(1+.08*(1-nk))+')';
    const out=t<H?1:0;num.style.opacity=out;ringw.style.opacity=out;h0.style.opacity=out;
    const C=2*Math.PI*340;rg.style.strokeDasharray=C;rg.style.strokeDashoffset=C*seg(t,0,H);
    num.style.filter='none';
    // PRZED: twarde cięcie, najazdy na problemy
    const show1=t>=H&&t<W.wych.e+.28;p1.style.opacity=show1?1:0;
    const Q1=[[L.a3.s,T1.pr],[L.a4.s,T1.nav],[L.a5.s,T1.tx]];spot(sp1,t,Q1,W.wych.s);lens(lz1,t,Q1,W.wych.s);
    const enter=eo(seg(t,H,H+.16));const go=eio(seg(t,W.wych.e,W.wych.e+.25));
    p1.style.transform='translateX('+(-go*1400)+'px) scale('+(1+.3*(1-enter))+')';
    p1.style.filter=go>0?'blur('+go*18+'px)':(enter<1?'blur('+(1-enter)*12+'px)':'none');
    slam(k1,t,L.a3.s,L.a4.s,.2);slam(k2,t,L.a4.s,L.a5.s,.2);slam(k3,t,L.a5.s,W.wych.e,.2);
    slam(minus,t,MINUS,L.a7.s-.05,.6);
    // PO: drop
    const in2=eo(seg(t,L.a7.s,L.a7.s+.2));p2.style.opacity=t>=L.a7.s&&t<OUT+.95?1:0;
    const Q2=[[W.cena.s,[16,718,140,97]],[W.tel.s,[16,576,358,52]]];spot(sp2,t,Q2,OUT-.3);lens(lz2,t,Q2,OUT-.3);
    p2.style.transform='scale('+(1+.4*(1-in2))+')';p2.style.filter=in2<1?'blur('+(1-in2)*16+'px)':'none';
    slam(k0,t,L.a7.s,W.cena.s-.05,.2);slam(k4,t,W.cena.s-.05,W.tel.s-.05,.2);slam(k5,t,W.tel.s-.05,OUT+1,.2);
    camera(t,B,IMP,push(t,L));flash(t,FL);
    caption(t,L,['a1','a2','a8']);endcard(t,OUT+.1);
  };</script></body></html>`;
  // dźwięk po sensie (uwaga właściciela 15.12: losowy zestaw SFX = chaos): tykanie zegara przy odliczaniu,
  // whoosh przy zmianie sceny, jedno uderzenie na „-1 klient”, riser + uderzenie na nową stronę, akcent na logo, pop na przycisku
  const sfx = [['tick', 0.05, -12], ['tick', N2, -13], ['tick', N1, -13],
    ['whoosh_air_1', H - .15, -10], ['whoosh_fast_2', W.wych.e - .12, -10], ['boom_808', MINUS, -9],
    ['riser_short_1', L.a7.s - .95, -12], ['cine_impact', L.a7.s, -9],
    ['whoosh_air_1', OUT - .1, -11], ['drum_impact', OUT + .9, -10], ['pop_soft_1', OUT + 1.32, -8]];
  return { html, L, T, sfx, music: ['komiku-action-techno.mp3', MS] };
}

// ——— REEL 2: „Od szkicu do strony” — szkic rysuje się w rytm, potem staje się stroną (synthwave) ———
async function reelSzkic(b, tmp) {
  const { L, T } = timeline('szkic', { b1: 0.1, b2: 0.2, b3: 0.15, b4: 0.25, b5: 0.75, b6: 0.35, b7: 0.35 });
  const PER = 0.3715, MS = 24.0, B = beatGrid(0.557, PER, MS, T);
  const m = await shot(b, furl('sites/polysk-detailing/index.html'), 390, 844, 2, tmp, 'pm');
  const d = await shot(b, furl('sites/polysk-detailing/index.html'), 1440, 900, 1, tmp, 'pd');
  const W = { of: wordAt(L.b3, 'Oferta'), ce: wordAt(L.b3, 'cena'), ko: wordAt(L.b3, 'kontakt'), kom: wordAt(L.b5, 'komputerze') };
  const Bk = [['bar', 0, 0, 390, 34], ['head', 0, 34, 390, 72], ['logo', 16, 50, 120, 40], ['burger', 326, 46, 48, 48], ['h1', 16, 154, 358, 83], ['lead', 16, 257, 358, 110],
    ['btn', 16, 399, 358, 48], ['btn2', 16, 459, 358, 48], ['stats', 16, 570, 358, 66], ['img', 16, 667, 358, 177]];
  // każdy blok szkicu rysuje się w jednym bicie; bloki wypełnienia też w bitach
  const sk = B.filter(x => x > 0.15 && x < L.b3.e - .2); const step = Math.max(1, Math.floor(sk.length / Bk.length));
  const SK = Bk.map((_, i) => sk[Math.min(sk.length - 1, i * step)]);
  const FB = Bk.map((_, i) => +(L.b4.s - .05 + i * (L.b5.s - .3 - L.b4.s) / Bk.length).toFixed(3));
  const REV = L.b5.s - .02, PR = L.b6.s - .12, OUT = L.b7.s - .25;
  const IMP = [[REV, .6]];
  const FL = [[REV, .5, '#fff']];
  const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="${furl('design/fonts/jost/jost.css')}"><style>${CSS}
  body{background:#F7F7F5;color:#111213;--sub:#5E6165;--hl:#B02E28}
  #dark{inset:0;background:#111213;opacity:0;z-index:1}
  .ph{background:transparent;border-color:transparent}
  #pho{z-index:6;overflow:visible}
  .lab{position:absolute;font-size:50px;font-weight:600;color:#B02E28;z-index:8;white-space:nowrap}
  #fill{position:absolute;inset:0;background:#111827;opacity:0}#fill div{position:absolute;transform-origin:0 50%}
  #real{position:absolute;inset:0;clip-path:inset(0 0 100% 0)}#real img{width:390px}
  #desk{left:60px;top:560px;width:960px;height:600px;z-index:4;overflow:hidden;border-radius:6px;box-shadow:0 40px 90px rgba(0,0,0,.45);opacity:0}
  #desk img{width:960px}
  #price{left:100px;right:100px;top:640px;z-index:12;color:#F7F7F5}
  #price .k{font-size:46px;color:#A4A7AA}#price .v{width:fit-content;font-size:260px;font-weight:700;letter-spacing:-.045em;line-height:1.05;transform-origin:0 60%}
  #price .r{font-size:58px;font-weight:600;margin-top:24px;transform-origin:0 50%;width:fit-content}#price .r2{font-size:58px;font-weight:600;color:#E8675F;transform-origin:0 50%;width:fit-content}
  </style></head><body>
  <div class="abs" id="dark"></div>
  <img class="abs logo" id="lgd" src="${furl('studio/brand/logo/szkico-lockup-dark.svg')}"><img class="abs logo" id="lgl" style="opacity:0" src="${furl('studio/brand/logo/szkico-lockup-light.svg')}">
  <div id="cam">
  <div class="abs head" id="h0"><h1>Od szkicu<span>do strony.</span></h1></div>
  <div class="abs head" id="h1" style="opacity:0"><h1>Szkic.<span>Najpierw sam układ.</span></h1></div>
  <div class="abs head" id="h2" style="opacity:0"><h1>Projekt.<span>Kolor i typografia.</span></h1></div>
  <div class="abs head" id="h3" style="opacity:0;color:#F7F7F5;--sub:#A4A7AA"><h1>Strona.<span>Telefon i komputer.</span></h1></div>
  <div class="abs" id="desk"><img src="${d}"></div>
  <div class="abs ph" id="pho"><div class="in" id="in">
    <div id="fill">${Bk.map(([k, x, y, w, h]) => `<div id="f-${k}" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px"></div>`).join('')}</div>
    <div id="real"><img src="${m}"></div>
    <svg class="ov" id="sk" viewBox="0 0 390 844"></svg></div>
    <span class="lab" id="l1" style="left:-215px;top:190px">oferta</span><span class="lab" id="l2" style="left:-170px;top:690px">cena</span><span class="lab" id="l3" style="left:500px;top:490px">kontakt</span></div>
  <svg class="abs" style="left:0;top:0;width:1080px;height:1920px;z-index:9;pointer-events:none"><circle id="tip" r="10" fill="#C2362F" opacity="0"/></svg>
  <div class="abs" id="price" style="opacity:0"><p class="k">Wizytówka od</p><p class="v"><span id="pv">0</span> zł</p><p class="r" id="r1">Cena znana przed startem.</p><p class="r2" id="r2">Domena w cenie.</p></div>
  </div>
  <p class="abs cap" id="cap"></p>
  ${endCard('Od szkicu do strony.', 'Bezpłatna konsultacja 20 min · szkico.pl')}
  <script>${LIB}
  const L=${JSON.stringify(L)},W=${JSON.stringify(W)},Bk=${JSON.stringify(Bk)},B=${JSON.stringify(B)},IMP=${JSON.stringify(IMP)},FL=${JSON.stringify(FL)};
  const SK=${JSON.stringify(SK)},FB=${JSON.stringify(FB)},REV=${REV},PR=${PR},OUT=${OUT};
  const NS='http://www.w3.org/2000/svg';const G=[];
  window.setup=()=>{let cur;const add=(d,w)=>{const p=document.createElementNS(NS,'path');p.setAttribute('d',d);p.setAttribute('class','pen');p.setAttribute('stroke','#111213');p.setAttribute('stroke-width',w||2.2);sk.appendChild(p);cur.push(p);return p;};
    cur=[];G.push(cur);add(roughRect(2,2,386,840,3),3);
    for(const [k,x,y,w,h] of Bk){cur=[];G.push(cur);
      if(k==='bar'||k==='head'){add(roughLine(0,y+h,390,y+h,2));continue;}
      if(k==='burger'){for(let i=0;i<3;i++)add(roughLine(x+12,y+16+i*8,x+36,y+16+i*8,1.2));continue;}
      if(k==='h1'){add(roughLine(x,y+22,x+300,y+22,2),4.5);add(roughLine(x,y+62,x+330,y+62,2),4.5);continue;}
      if(k==='lead'){for(let i=0;i<4;i++)add(roughLine(x,y+14+i*27,x+(i===3?160:345),y+14+i*27,1.5),1.4);continue;}
      if(k==='stats'){for(let i=0;i<3;i++){add(roughLine(x+i*122,y+14,x+i*122+60,y+14,1.5),4);add(roughLine(x+i*122,y+44,x+i*122+100,y+44,1.5),1.4);}continue;}
      add(roughRect(x,y,w,h,2.5),2.2);if(k==='img'){add(roughLine(x,y,x+w,y+h,2));add(roughLine(x+w,y,x,y+h,2));}}
    const F={bar:'#0E1424',head:'#ffffff',logo:'#1F2937',burger:'#EEF1F5',h1:'#E5E7EB',lead:'#9AA3B2',btn:'#2563EB',btn2:'#374151',stats:'#1F2A3D',img:'#2B3446'};
    for(const k in F)document.getElementById('f-'+k).style.background=F[k];};
  window.upd=t=>{
    // SZKIC: grupa 0 (obrys telefonu) od razu, potem jeden blok na bit
    let tip=null;G.forEach((g,gi)=>{const s=gi?SK[gi-1]:-1,k=gi?eio(seg(t,s,s+.3)):1;g.forEach((p,j)=>{const kk=clamp(k*g.length-j);draw(p,kk);if(kk>0&&kk<1)tip=p.getPointAtLength(p._L*kk);});});
    sk.style.opacity=t<REV+.05?1:0;
    const dk=eio(seg(t,W.kom.s-.2,W.kom.s+.12)),sc=1-.22*dk;
    pho.style.transformOrigin='100% 100%';
    const rin=eo(seg(t,REV,REV+.2));
    pho.style.transform='translate('+(dk*190)+'px,'+(dk*120)+'px) scale('+(sc*(1+.18*(t>=REV?1-rin:0)))+')';
    if(tip&&t<REV){const r=document.getElementById('in').getBoundingClientRect();tipEl().setAttribute('cx',r.x+tip.x*r.width/390);tipEl().setAttribute('cy',r.y+tip.y*r.height/844);tipEl().setAttribute('opacity',1);}else tipEl().setAttribute('opacity',0);
    [['l1',W.of],['l2',W.ce],['l3',W.ko]].forEach(([id,w])=>slam(document.getElementById(id),t,w.s-.04,FB[0]-.12,.6));
    // PROJEKT: bloki wypełniają się po kolei w bitach
    fill.style.opacity=t<REV+.05?eo(seg(t,FB[0]-.08,FB[0]+.12)):0;
    Bk.forEach(([k],i)=>{const e=document.getElementById('f-'+k),kk=eo(seg(t,FB[i],FB[i]+.14));e.style.transform='scaleX('+kk+')';});
    // STRONA: błysk + odsłonięcie
    real.style.clipPath='inset(0 0 '+(100-eo(seg(t,REV,REV+.28))*100)+'% 0)';
    pho.style.borderColor=t>=REV?'#2A2C2F':'transparent';
    document.getElementById('dark').style.opacity=t>=REV?1:0;lgd.style.opacity=t>=REV?0:1;lgl.style.opacity=t>=REV?1:0;
    document.body.style.setProperty('--hl',t>=REV?'#E8675F':'#B02E28');cap.style.color=t>=REV?'#F7F7F5':'#111213';
    desk.style.opacity=t<PR?dk:0;desk.style.transform='translateX('+(1-dk)*700+'px)';desk.style.filter=dk>0&&dk<1?'blur('+(1-dk)*14+'px)':'none';
    h0.style.opacity=t<L.b2.s-.05?1:0;slam(h1,t,L.b2.s-.05,L.b4.s-.05,.2);slam(h2,t,L.b4.s-.05,REV,.2);slam(h3,t,REV,PR,.2);
    // CENA: twarde cięcie, licznik w rytm
    pho.style.opacity=t<PR?1:0;slam(price,t,PR,OUT+.9,.25);
    pv.textContent=Math.round(799*eo(seg(t,L.b6.s+.25,L.b6.s+1.5)));
    const pk=seg(t,L.b6.s+1.5,L.b6.s+1.68);document.querySelector('#price .v').style.transform='scale('+(1+.12*(pk>0?1-eo(pk):0))+')';
    slam(r1,t,L.b6.s+1.75,0,.3);slam(r2,t,wordAt('Domena'),0,.4);
    camera(t,t<PR?B:[],IMP,t<PR?push(t,L):1);flash(t,FL);
    caption(t,L,['b6']);endcard(t,OUT+.1);
  };
  const tipEl=()=>document.getElementById('tip');
  function wordAt(w){const x=L.b6.words.find(v=>v.w.startsWith(w));return x?x.s-.05:L.b6.e-1;}
  </script></body></html>`;
  const sfx = [['swipe_1', L.b2.s - .1, -12], ['pop_soft_1', W.of.s, -12], ['pop_soft_1', W.ce.s, -12], ['pop_soft_1', W.ko.s, -12],
    ['whoosh_air_1', L.b4.s - .2, -11], ['riser_short_1', REV - .95, -12], ['cine_impact', REV, -9], ['whoosh_flyby_1', W.kom.s - .4, -11],
    ['whoosh_fast_2', PR - .2, -11], ['ticking', L.b6.s + .2, -14], ['drum_impact', L.b6.s + 1.5, -10],
    ['whoosh_air_1', OUT - .1, -11], ['boom_808', OUT + .9, -11], ['pop_soft_1', OUT + 1.32, -8]];
  return { html, L, T, sfx, music: ['szegvari-synthwave-electropop.mp3', MS] };
}

async function render(name) {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'vreel-'));
  const b = await chromium.launch();
  try {
    const R = await (name === '3s' ? reel3s : reelSzkic)(b, tmp);
    const out = path.join(ROOT, `studio/content/out/reel-vo-${name}.mp4`);
    fs.writeFileSync(path.join(tmp, 'f.html'), R.html);
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => m.type() === 'error' && errs.push(m.text()));
    await p.goto(pathToFileURL(path.join(tmp, 'f.html')).href, { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready);
    await p.evaluate(() => window.setup()); await p.waitForTimeout(300);
    const frames = path.join(tmp, 'fr'); fs.mkdirSync(frames);
    const N = Math.round(R.T * FPS), problems = new Set();
    for (let i = 0; i < N; i++) {
      await p.evaluate(t => window.upd(t), i / FPS);
      if (errs.length) throw new Error(errs.join('\n'));
      // kontrola co 5 klatek: cyfra w okręgu, nagłówki nad telefonem, tekst w kadrze
      if (i % 5 === 0) (await p.evaluate(() => {
        const bad = [], vis = e => e && getComputedStyle(e).opacity > .05;
        const n = document.getElementById('num'), r = document.getElementById('ringw');
        if (vis(n) && vis(r)) { const a = n.getBoundingClientRect(), c = r.getBoundingClientRect(); const g = n.firstChild && document.createRange(); if (g) { g.selectNodeContents(n); const q = g.getBoundingClientRect(); const ink = [q.width * .8, q.height * .72]; if (Math.hypot(ink[0] / 2, ink[1] / 2) > c.width / 2 - 14) bad.push('cyfra poza okręgiem'); } }
        document.querySelectorAll('.head,.cap,#price,#minus').forEach(e => { if (!vis(e) || /blur/.test(e.style.filter)) return; const g = document.createRange(); g.selectNodeContents(e); const q = g.getBoundingClientRect(); if (q.width && (q.right > 1050 || q.left < 30 || q.bottom > 1900)) bad.push((e.id || e.className) + ' poza kadrem [' + [q.left, q.right, q.bottom].map(Math.round) + ']'); });
        return bad;
      })).forEach(x => problems.add(`${x} @${(i / FPS).toFixed(1)}s`));
      await p.screenshot({ path: path.join(frames, String(i).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 92 });
    }
    if (problems.size) console.warn('UWAGA:', [...problems].slice(0, 12).join('; '));
    const ts = s => new Date(s * 1000).toISOString().slice(11, 23).replace('.', ',');
    fs.mkdirSync(path.dirname(out), { recursive: true });
    fs.writeFileSync(out.replace(/\.mp4$/, '.srt'), Object.values(R.L).map((l, i) => `${i + 1}\n${ts(l.s)} --> ${ts(l.e + .3)}\n${l.text}\n`).join('\n'));
    // DŹWIĘK (uwaga właściciela 15.12: „głos cichy, muzyka głośna”): lektor jest najważniejszy.
    // Każda fraza lektora → -16 LUFS, muzyka → -30 LUFS i dodatkowo ściszana pod głosem, SFX pod głosem.
    // Kontrola: w każdej frazie podkład (muzyka+SFX) musi być ≥ 12 LU ciszej niż głos, inaczej błąd.
    const V = path.join(ROOT, 'studio/video'), [mf, ms] = R.music;
    const lufs = args => { const o = spawnSync('ffmpeg', ['-hide_banner', ...args, '-af', 'ebur128', '-f', 'null', '-'], { encoding: 'utf8' }).stderr; const m = [...o.matchAll(/I:\s+(-?[\d.]+) LUFS/g)]; return m.length ? +m[m.length - 1][1] : -70; };
    const musL = lufs(['-ss', String(ms), '-t', String(R.T), '-i', path.join(V, 'music', mf)]);
    const ins = ['-i', path.join(V, 'music', mf)], fx = [];
    fx.push(`[1:a]atrim=${ms}:${ms + R.T},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.15,afade=t=out:st=${R.T - 1.2}:d=1.2,volume=${(MUSIC_LUFS - musL).toFixed(1)}dB[mus]`);
    const vo = Object.values(R.L);
    vo.forEach((l, i) => { ins.push('-i', l.mp3); fx.push(`[${i + 2}:a]aresample=48000,aformat=channel_layouts=stereo,volume=${(-16 - lufs(['-i', l.mp3])).toFixed(1)}dB,adelay=${Math.round(l.s * 1000)}:all=1,apad[v${i}]`); });
    fx.push(`${vo.map((_, i) => `[v${i}]`).join('')}amix=inputs=${vo.length}:normalize=0:duration=longest,atrim=0:${R.T},asplit=3[voc][key][vchk]`);
    fx.push(`[mus][key]sidechaincompress=threshold=0.03:ratio=8:attack=10:release=350[duck]`);
    const k = vo.length + 2;
    R.sfx.forEach(([f, t, db], i) => { ins.push('-i', path.join(V, 'sfx', f + '.wav')); fx.push(`[${k + i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay=${Math.round(Math.max(0, t) * 1000)}:all=1,volume=${db - 8}dB[s${i}]`); });
    fx.push(`[duck]${R.sfx.map((_, i) => `[s${i}]`).join('')}amix=inputs=${R.sfx.length + 1}:normalize=0:duration=first,asplit=2[bed][bchk]`);
    fx.push(`[voc][bed]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.72:level=false:attack=2:release=60[a]`);
    const vw = path.join(tmp, 'v.wav'), bw = path.join(tmp, 'b.wav'), D = String(N / FPS);
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(frames, '%04d.jpg'), ...ins,
      '-filter_complex', fx.join(';'), '-map', '0:v', '-map', '[a]', '-t', D,
      '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', String(FPS), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out,
      '-map', '[vchk]', '-t', D, vw, '-map', '[bchk]', '-t', D, bw]);
    const rep = vo.map(l => { const d = Math.max(.4, l.e - l.s); const v = lufs(['-ss', String(l.s), '-t', String(d), '-i', vw]), b = lufs(['-ss', String(l.s), '-t', String(d), '-i', bw]); return [l.text.slice(0, 28), v, b, +(v - b).toFixed(1)]; });
    const worst = Math.min(...rep.map(r => r[3]));
    console.log(`Głos vs podkład (LU, min ${VO_OVER}):`, rep.map(r => r[3]).join(' '), '| SFX:', R.sfx.length);
    if (worst < VO_OVER) throw new Error('Podkład za głośny pod głosem: ' + JSON.stringify(rep.filter(r => r[3] < VO_OVER)));
    fs.copyFileSync(path.join(frames, '0000.jpg'), out.replace(/\.mp4$/, '_cover.jpg'));
    console.log('→', path.relative(ROOT, out), (N / FPS).toFixed(1) + 's', 'kadry:', frames);
  } finally { await b.close(); }
}

render(process.argv[2] || '3s').catch(e => { console.error(e.stack || e); process.exit(1); });
