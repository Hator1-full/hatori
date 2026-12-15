// Reels Szkico z lektorem (ElevenLabs, studio/tools/vo.py) i animacją klatka po klatce. 1080×1920, 30 fps.
//   node studio/tools/vo_reel.js 3s|szkic   → studio/content/out/reel-vo-<nazwa>.mp4 + _cover.jpg + .srt
// Zasady właściciela: pierwsza klatka = okładka z nagłówkiem, tylko Jost, bez ramek-narożników i kropki REC,
// napisy pod telefonem (nie na zrzucie), whoosh na cięciach, riser + uderzenie na planszy, ~-14 LUFS, pik ≤ -1.5 dB.
const { chromium } = require('playwright');
const fs = require('node:fs'), path = require('node:path'), os = require('node:os'), { execFileSync } = require('node:child_process');
const { pathToFileURL } = require('node:url');
const ROOT = path.resolve(__dirname, '../..'), FPS = 30, TAIL = 2.2;
const furl = p => pathToFileURL(path.resolve(ROOT, p)).href;
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const nb = s => esc(s).replace(/(^|[\s(„])([aiouwzAIOUWZ]) /g, '$1$2&nbsp;');

// Oś czasu: linie lektora jedna po drugiej, z przerwą przed każdą (s).
function timeline(name, gaps) {
  const spec = JSON.parse(fs.readFileSync(path.join(ROOT, `studio/video/vo/reel-${name}.json`), 'utf8'));
  let t = 0; const L = {};
  for (const ln of spec.lines) {
    const m = JSON.parse(fs.readFileSync(path.join(ROOT, `studio/video/vo/reel-${name}/${ln.id}.json`), 'utf8'));
    t += gaps[ln.id] ?? 0.3;
    L[ln.id] = { s: t, e: t + m.dur, text: m.text, words: m.words.map(w => ({ w: w.w, s: t + w.s, e: t + w.e })), mp3: path.join(ROOT, `studio/video/vo/reel-${name}/${ln.id}.mp3`) };
    t += m.dur;
  }
  return { L, T: t + TAIL };
}
const wordAt = (ln, w) => (ln.words.find(x => x.w.toLowerCase().startsWith(w.toLowerCase())) || ln.words[0]);

async function shot(b, url, w, h, dpr, tmp, name) {
  const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: dpr });
  await p.goto(url, { waitUntil: 'networkidle' });
  await p.addStyleTag({ content: '*{animation:none!important;transition:none!important}[class*=cookie],[id*=cookie]{display:none!important}' });
  await p.evaluate(() => document.querySelectorAll('*').forEach(e => { const c = getComputedStyle(e); if (c.opacity === '0') e.style.opacity = 1; }));
  await p.waitForTimeout(500);
  const f = path.join(tmp, name + '.png'); await p.screenshot({ path: f }); await p.close();
  return pathToFileURL(f).href;
}

// ——— wspólne elementy strony-klatki ———
const anim = fs.readFileSync(path.join(ROOT, 'studio/brand/logo/szkico-anim.svg'), 'utf8')
  .replace(/<rect[^>]*\/>/, '').replace(/<animate[^>]*\/>/g, '').replace(/<animateMotion[\s\S]*?<\/animateMotion>/, '')
  .replace('<svg ', '<svg id="lg" ').replace(/<title>.*?<\/title>/, '');
const CSS = `*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;font-family:'Jost Variable';position:relative;background:#111213;color:#F7F7F5}
.abs{position:absolute}.logo{left:100px;top:100px;height:52px;z-index:20}
.head{left:100px;right:100px;top:220px;z-index:10}
.head h1{font-size:112px;font-weight:560;line-height:1.02;letter-spacing:-.025em}.head h1 span{display:block;color:var(--sub);font-size:84px;line-height:1.08;margin-top:8px;letter-spacing:-.015em}
.ph{left:294px;top:560px;width:492px;height:1037px;border-radius:56px;border:12px solid #2A2C2F;overflow:hidden;background:#fff;z-index:5}
.in{position:absolute;left:0;top:0;width:390px;height:844px;transform:scale(1.2);transform-origin:0 0;overflow:hidden}
.in img.full{position:absolute;left:0;top:0;width:390px}
.ov{position:absolute;left:0;top:0;width:390px;height:844px;overflow:visible}
.cap{left:90px;right:90px;top:1650px;text-align:center;font-size:58px;font-weight:540;line-height:1.14;letter-spacing:-.01em;z-index:15}
.cap i{font-style:normal;transition:none}
.end{inset:0;background:#111213;opacity:0;z-index:30;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0}
.end svg{width:860px;height:auto}
.end .t{font-size:64px;font-weight:540;color:#A4A7AA;margin-top:40px;letter-spacing:-.01em}
.end .cta{margin-top:90px;padding:34px 56px;background:#F7F7F5;color:#111213;font-size:52px;font-weight:560;border-radius:3px}
.end .s{margin-top:34px;font-size:38px;color:#A4A7AA}
.pen{fill:none;stroke-linecap:round;stroke-linejoin:round}`;
const endCard = (t, s) => `<div class="abs end" id="end">${anim}<p class="t">${nb(t)}</p><p class="cta" id="cta">Napisz „STRONA”</p><p class="s">${nb(s)}</p></div>`;

// skrypt strony: narzędzia wspólne (szum ołówka, kółka, napisy, plansza końcowa)
const LIB = `
const clamp=(x)=>Math.min(1,Math.max(0,x)), seg=(t,a,z)=>clamp((t-a)/(z-a));
const eo=x=>1-Math.pow(1-x,3), eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2, back=x=>1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2);
let SEED=7;const rnd=()=>{SEED=(SEED*16807)%2147483647;return SEED/2147483647-.5};
function roughRect(x,y,w,h,j){const p=[[x,y],[x+w,y],[x+w,y+h],[x,y+h],[x,y]];let d='';
  for(let i=0;i<4;i++){const [a,b]=[p[i],p[i+1]];d+=(i?'L':'M')+(a[0]+rnd()*j)+' '+(a[1]+rnd()*j)+' Q'+((a[0]+b[0])/2+rnd()*j*1.5)+' '+((a[1]+b[1])/2+rnd()*j*1.5)+' '+(b[0]+rnd()*j)+' '+(b[1]+rnd()*j);}
  return d;}
function roughLine(x1,y1,x2,y2,j){return 'M'+(x1+rnd()*j)+' '+(y1+rnd()*j)+' Q'+((x1+x2)/2+rnd()*j*2)+' '+((y1+y2)/2+rnd()*j*2)+' '+(x2+rnd()*j)+' '+(y2+rnd()*j);}
function roughOval(x,y,w,h){const cx=x+w/2,cy=y+h/2,rx=w/2+16,ry=h/2+14;let d='';for(let i=0;i<=44;i++){const a=-2.2+i/44*Math.PI*2.25,k=1+rnd()*.05+i/44*.06;d+=(i?'L':'M')+(cx+Math.cos(a)*rx*k).toFixed(1)+' '+(cy+Math.sin(a)*ry*k).toFixed(1);}return d;}
function draw(el,p){if(!el._L){el._L=el.getTotalLength();el.style.strokeDasharray=el._L;}el.style.strokeDashoffset=el._L*(1-p);el.style.opacity=p>0?1:0;}
function caption(t,lines,skip){const c=document.getElementById('cap');let cur=null;
  for(const [id,l] of Object.entries(lines)){if(skip.includes(id))continue;if(t>=l.s-.12&&t<=l.e+.45)cur=[id,l];}
  if(!cur){c.innerHTML='';c._id=null;return;}
  const [id,l]=cur;if(c._id!==id){c.innerHTML=l.words.map(w=>'<i>'+w.w.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</i>').join(' ').replace(/(^|\\s)<i>([aiouwzAIOUWZ])<\\/i> /g,'$1<i>$2</i>&nbsp;');c._id=id;}
  [...c.children].forEach((e,i)=>{const w=l.words[i];e.style.opacity=t>=w.s-.04?1:.3;e.style.color=t>=w.s-.04&&t<w.e+.08?'var(--hl)':'';});
  c.style.opacity=seg(t,l.s-.12,l.s+.05)*(1-seg(t,l.e+.3,l.e+.45));}
function endcard(t,a){const e=document.getElementById('end');e.style.opacity=seg(t,a,a+.3);
  const s=document.querySelector('#lg #s'),c=document.querySelector('#lg circle'),g=document.querySelector('#lg g');
  const p=eio(seg(t,a+.15,a+1.45));draw(s,p);const pt=s.getPointAtLength(s._L*p);c.setAttribute('cx',pt.x);c.setAttribute('cy',pt.y);
  g.setAttribute('opacity',seg(t,a+1.2,a+1.7));
  document.querySelector('#end .t').style.opacity=seg(t,a+1.4,a+1.8);
  const k=seg(t,a+1.7,a+2.05);const cta=document.getElementById('cta');cta.style.opacity=k;cta.style.transform='scale('+(.85+.15*back(k))+')';
  document.querySelector('#end .s').style.opacity=seg(t,a+1.9,a+2.3);}
`;

// ——— REEL 1: „Masz 3 sekundy” — przed / po ———
async function reel3s(b, tmp) {
  const { L, T } = timeline('3s', { a1: 0.12, a2: 0.15, a3: 0.45, a4: 0.3, a5: 0.3, a6: 0.35, a7: 0.55, a8: 0.35, a9: 0.55 });
  const oktan = await shot(b, furl('sites/oktan/index.html'), 390, 844, 2, tmp, 'oktan');
  const W = { wych: wordAt(L.a6, 'Wychodzi'), cena: wordAt(L.a8, 'Cena'), tel: wordAt(L.a8, 'Telefon') };
  const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="${furl('design/fonts/jost/jost.css')}"><style>${CSS}
  body{--sub:#A4A7AA;--hl:#E8675F}
  #num{left:0;right:0;top:640px;text-align:center;font-size:820px;font-weight:600;line-height:1;letter-spacing:-.04em;z-index:4}
  #ring{left:140px;top:600px;width:800px;height:800px;z-index:3}
  .os{position:absolute;inset:0;background:#fff;font-family:'Liberation Serif','DejaVu Serif',serif;color:#444}
  .os-top{font:9px/1.2 Arial,sans-serif;padding:8px 10px;background:#ddd;color:#00e}.os-top u{margin-right:6px}
  .os-ban{background:#3a6ea5;color:#fff;text-align:center;font-size:25px;padding:26px 10px;letter-spacing:.04em}
  .os-img{height:150px;margin:14px;background:repeating-linear-gradient(45deg,#c9c9c9 0 10px,#d6d6d6 10px 20px)}
  .os p{font-size:10.5px;line-height:1.35;color:#9a9a9a;margin:10px 14px;text-align:justify}
  .os .os-pr{color:#777;font-size:11px;text-align:left}
  .os-foot{position:absolute;left:0;right:0;bottom:0;font:8px Arial,sans-serif;color:#aaa;background:#eee;padding:8px;text-align:center}
  .tag{font-size:40px;color:#A4A7AA;margin-top:18px;font-weight:450}
  </style></head><body>
  <img class="abs logo" src="${furl('studio/brand/logo/szkico-lockup-light.svg')}">
  <div class="abs head" id="h0"><h1>Masz 3 sekundy.<span>Tyle klient daje Twojej stronie.</span></h1></div>
  <div class="abs head" id="h1" style="opacity:0"><h1>Przed.</h1><p class="tag">Typowa strona sprzed lat (przykład)</p></div>
  <div class="abs head" id="h2" style="opacity:0"><h1>Po.</h1><p class="tag">Strona od Szkico (projekt koncepcyjny OKTAN)</p></div>
  <svg class="abs" id="ring" viewBox="0 0 800 800"><circle cx="400" cy="400" r="380" fill="none" stroke="rgba(247,247,245,.12)" stroke-width="10"/><circle id="rg" cx="400" cy="400" r="380" fill="none" stroke="#E8675F" stroke-width="10" stroke-linecap="round" transform="rotate(-90 400 400)"/></svg>
  <div class="abs" id="num">3</div>
  <div class="abs ph" id="p1"><div class="in" id="i1"><div class="os">
    <div class="os-top"><u>Strona główna</u><u>O firmie</u><u>Galeria</u><u>Kontakt</u></div>
    <div class="os-ban">WITAMY NA STRONIE<br>NASZEJ FIRMY</div><div class="os-img"></div>
    <p id="tx">Nasza firma działa na rynku od wielu lat. Oferujemy szeroki zakres usług na najwyższym poziomie, z dbałością o każdy szczegół oraz indywidualnym podejściem do każdego klienta. Zapraszamy do zapoznania się z naszą ofertą.</p>
    <p class="os-pr" id="pr">Cennik: ceny ustalane indywidualnie. Prosimy o kontakt.</p>
    <p>Posiadamy wieloletnie doświadczenie oraz nowoczesny sprzęt. Realizujemy zlecenia dla klientów indywidualnych i firm. Zachęcamy do odwiedzenia zakładki Galeria, gdzie prezentujemy wybrane realizacje z ostatnich lat.</p>
    <div class="os-img" style="height:120px"></div>
    <p>Posiadamy wieloletnie doświadczenie oraz wykwalifikowaną kadrę. Działamy na terenie całego województwa. Gwarantujemy terminowość i konkurencyjne ceny.</p>
    <p>Szczegóły oferty oraz dane kontaktowe znajdą Państwo w zakładce Kontakt. Odpowiadamy na wiadomości w ciągu kilku dni roboczych.</p><div class="os-foot">© 2009 Wszelkie prawa zastrzeżone</div></div>
    <svg class="ov" viewBox="0 0 390 844"><path class="pen" id="c1" stroke="#C2362F" stroke-width="3.2"/><path class="pen" id="c2" stroke="#C2362F" stroke-width="3.2"/><path class="pen" id="c3" stroke="#C2362F" stroke-width="3.2"/></svg></div></div>
  <div class="abs" id="minus" style="left:0;right:0;top:860px;text-align:center;font-size:250px;font-weight:600;letter-spacing:-.04em;color:#E8675F;opacity:0">-1 klient</div>
  <div class="abs ph" id="p2" style="opacity:0"><div class="in"><img class="full" src="${oktan}">
    <svg class="ov" viewBox="0 0 390 844"><path class="pen" id="d1" stroke="#F7F7F5" stroke-width="3.4"/><path class="pen" id="d2" stroke="#F7F7F5" stroke-width="3.4"/></svg></div></div>
  <p class="abs cap" id="cap"></p>
  ${endCard('Od szkicu do strony.', 'Bezpłatna konsultacja 20 min · szkico.pl')}
  <script>${LIB}
  const L=${JSON.stringify(L)},W=${JSON.stringify(W)};
  const R=id=>{const r=document.getElementById(id).getBoundingClientRect(),o=document.getElementById('i1').getBoundingClientRect();return [(r.x-o.x)/1.2,(r.y-o.y)/1.2,r.width/1.2,r.height/1.2]};
  window.setup=()=>{const [x,y,w,h]=R('pr');c1.setAttribute('d',roughOval(x,y,w,h));
    c2.setAttribute('d',roughOval(150,0,230,26));const t=R('tx');c3.setAttribute('d',roughOval(t[0],t[1],t[2],t[3]));
    d1.setAttribute('d',roughOval(16,718,140,97));window.TX=t;d2.setAttribute('d',roughOval(16,576,358,52));};
  window.upd=t=>{
    const hook=L.a3.s-.25, n=t<hook/3?3:t<hook*2/3?2:1, n0=(3-n)*hook/3;
    num.textContent=n; const nk=seg(t,n0,n0+.25);
    num.style.transform='scale('+(n===3?1:1.18-.18*eo(nk))+')';
    const out=1-seg(t,hook-.25,hook);num.style.opacity=out;ring.style.opacity=out;h0.style.opacity=out;
    const C=2*Math.PI*380;rg.style.strokeDasharray=C;rg.style.strokeDashoffset=C*seg(t,0,hook);
    // PRZED
    const pin=eo(seg(t,hook-.1,hook+.4)),pgo=eio(seg(t,W.wych.e,W.wych.e+.45));
    p1.style.opacity=t<hook-.1||pgo>=1?0:1;p1.style.transform='translateY('+(1-pin)*120+'px) translateX('+(-pgo*1250)+'px) rotate('+(-pgo*9)+'deg)';
    h1.style.opacity=seg(t,hook,hook+.35)*(1-seg(t,W.wych.e,W.wych.e+.3));
    draw(c1,eo(seg(t,L.a3.s,L.a3.s+.55)));draw(c2,eo(seg(t,L.a4.s,L.a4.s+.55)));
    const z=eio(seg(t,L.a5.s,L.a5.s+.45))*(1-eio(seg(t,L.a6.s-.05,L.a6.s+.35)));
    const tr=window.TX;i1.style.transformOrigin='0 0';
    i1.style.transform='scale('+(1.2*(1+z*.7))+') translate(0px,'+(-z*(tr[1]-90))+'px)';
    draw(c3,eo(seg(t,L.a5.s+.4,L.a5.s+.9)));
    const mk=seg(t,W.wych.e+.25,W.wych.e+.5);minus.style.opacity=mk*(1-seg(t,L.a7.s-.45,L.a7.s-.2));minus.style.transform='scale('+(.8+.2*back(mk))+')';
    // PO
    const qin=back(seg(t,L.a7.s-.3,L.a7.s+.25));p2.style.opacity=t>L.a7.s-.3?1:0;
    p2.style.transform='translateX('+(1-qin)*900+'px) rotate('+(1-qin)*7+'deg)';
    h2.style.opacity=seg(t,L.a7.s-.1,L.a7.s+.3);
    draw(d1,eo(seg(t,W.cena.s,W.cena.s+.5)));draw(d2,eo(seg(t,W.tel.s,W.tel.s+.5)));
    caption(t,L,['a1','a2']);endcard(t,L.a9.s-.15);
  };</script></body></html>`;
  const sfx = [['whoosh_air_1', 0.02, -12], ['pop_soft_1', L.a2.s, -12], ['pop_soft_1', (L.a2.s + L.a2.e) / 2, -12],
    ['whoosh_fast_2', L.a3.s - 0.6, -10], ['swipe_1', L.a3.s, -15], ['swipe_1', L.a4.s, -15], ['whoosh_flyby_1', L.a5.s - .2, -14],
    ['whoosh_fast_2', W.wych.e - .1, -8], ['pop_soft_1', W.wych.e + .27, -8], ['whoosh_flyby_1', L.a7.s - .6, -9], ['pop_soft_1', W.cena.s + .1, -11], ['pop_soft_1', W.tel.s + .1, -11],
    ['riser_short_1', L.a9.s - 1.1, -12], ['boom_sub_1', L.a9.s - .1, -7], ['pop_soft_1', L.a9.s + 1.75, -9]];
  return { html, L, T, sfx, nocap: [] };
}

// ——— REEL 2: „Od szkicu do strony” — szkic rysuje się na prawdziwym układzie, potem staje się stroną ———
async function reelSzkic(b, tmp) {
  const { L, T } = timeline('szkic', { b1: 0.15, b2: 0.3, b3: 0.25, b4: 0.35, b5: 0.25, b6: 0.45, b7: 0.5 });
  const m = await shot(b, furl('sites/polysk-detailing/index.html'), 390, 844, 2, tmp, 'pm');
  const d = await shot(b, furl('sites/polysk-detailing/index.html'), 1440, 900, 1, tmp, 'pd');
  const W = { of: wordAt(L.b3, 'Oferta'), ce: wordAt(L.b3, 'cena'), ko: wordAt(L.b3, 'kontakt'), kom: wordAt(L.b5, 'komputerze') };
  // bloki układu Połysk (telefon 390×844, z DOM strony)
  const B = [['bar', 0, 0, 390, 34], ['head', 0, 34, 390, 72], ['logo', 16, 50, 120, 40], ['burger', 326, 46, 48, 48], ['h1', 16, 154, 358, 83], ['lead', 16, 257, 358, 110],
    ['btn', 16, 399, 358, 48], ['btn2', 16, 459, 358, 48], ['stats', 16, 570, 358, 66], ['img', 16, 667, 358, 177]];
  const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="${furl('design/fonts/jost/jost.css')}"><style>${CSS}
  body{background:#F7F7F5;color:#111213;--sub:#5E6165;--hl:#B02E28}
  #dark{inset:0;background:#111213;opacity:0;z-index:1}
  .ph{background:transparent;border-color:transparent}
  #pho{left:294px;top:560px;width:492px;height:1037px;z-index:6;overflow:visible}
  .lab{position:absolute;font-size:46px;font-weight:560;color:#B02E28;z-index:8;white-space:nowrap}
  #fill{position:absolute;inset:0;opacity:0}#fill div{position:absolute}
  #real{position:absolute;inset:0;clip-path:inset(0 0 100% 0)}#real img{width:390px}
  #desk{left:60px;top:560px;width:960px;height:600px;z-index:4;overflow:hidden;border-radius:6px;box-shadow:0 40px 90px rgba(0,0,0,.45);opacity:0}
  #desk img{width:960px}
  #price{left:100px;right:100px;top:700px;z-index:12;opacity:0;color:#F7F7F5}
  #price .k{font-size:44px;color:#A4A7AA}#price .v{font-size:250px;font-weight:600;letter-spacing:-.04em;line-height:1.05}
  #price .r{font-size:54px;font-weight:500;margin-top:20px}#price .r span{color:#A4A7AA}
  </style></head><body>
  <div class="abs" id="dark"></div>
  <img class="abs logo" id="lgd" src="${furl('studio/brand/logo/szkico-lockup-dark.svg')}"><img class="abs logo" id="lgl" style="opacity:0" src="${furl('studio/brand/logo/szkico-lockup-light.svg')}">
  <div class="abs head" id="h0"><h1>Od szkicu<span>do strony.</span></h1></div>
  <div class="abs head" id="h1" style="opacity:0"><h1>Szkic.<span>Najpierw sam układ.</span></h1></div>
  <div class="abs head" id="h2" style="opacity:0"><h1>Projekt.<span>Kolor i typografia.</span></h1></div>
  <div class="abs head" id="h3" style="opacity:0;color:#F7F7F5;--sub:#A4A7AA"><h1>Strona.<span>Telefon i komputer.</span></h1></div>
  <div class="abs" id="desk"><img src="${d}"></div>
  <div class="abs ph" id="pho"><div class="in" id="in">
    <div id="fill">${B.map(([k, x, y, w, h]) => `<div id="f-${k}" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px"></div>`).join('')}</div>
    <div id="real"><img src="${m}"></div>
    <svg class="ov" id="sk" viewBox="0 0 390 844"></svg></div>
    <span class="lab" id="l1" style="left:-190px;top:200px">oferta</span><span class="lab" id="l2" style="left:-150px;top:700px">cena</span><span class="lab" id="l3" style="left:500px;top:500px">kontakt</span></div>
  <svg class="abs" id="tipw" style="left:0;top:0;width:1080px;height:1920px;z-index:9;pointer-events:none"><circle id="tip" r="9" fill="#C2362F" opacity="0"/></svg>
  <div class="abs" id="price"><p class="k">Wizytówka od</p><p class="v"><span id="pv">0</span> zł</p><p class="r">Cena znana przed startem.<span><br>Domena w cenie.</span></p></div>
  <p class="abs cap" id="cap"></p>
  ${endCard('Od szkicu do strony.', 'Bezpłatna konsultacja 20 min · szkico.pl')}
  <script>${LIB}
  const L=${JSON.stringify(L)},W=${JSON.stringify(W)},B=${JSON.stringify(B)};
  const NS='http://www.w3.org/2000/svg';let P=[];
  window.setup=()=>{const add=(d,w)=>{const p=document.createElementNS(NS,'path');p.setAttribute('d',d);p.setAttribute('class','pen');p.setAttribute('stroke','#111213');p.setAttribute('stroke-width',w||2.2);sk.appendChild(p);P.push(p);return p;};
    add(roughRect(2,2,386,840,3),3);
    for(const [k,x,y,w,h] of B){
      if(k==='bar'||k==='head'){add(roughLine(0,y+h,390,y+h,2));continue;}
      if(k==='burger'){for(let i=0;i<3;i++)add(roughLine(x+12,y+16+i*8,x+36,y+16+i*8,1.2));continue;}
      if(k==='h1'){add(roughLine(x,y+22,x+300,y+22,2),4.5);add(roughLine(x,y+62,x+330,y+62,2),4.5);continue;}
      if(k==='lead'){for(let i=0;i<4;i++)add(roughLine(x,y+14+i*27,x+(i===3?160:345),y+14+i*27,1.5),1.4);continue;}
      if(k==='stats'){for(let i=0;i<3;i++){add(roughLine(x+i*122,y+14,x+i*122+60,y+14,1.5),4);add(roughLine(x+i*122,y+44,x+i*122+100,y+44,1.5),1.4);}continue;}
      add(roughRect(x,y,w,h,2.5),2.2);if(k==='img'){add(roughLine(x,y,x+w,y+h,2));add(roughLine(x+w,y,x,y+h,2));}
    }
    const F={bar:'#0E1424',head:'#ffffff',logo:'#1F2937',burger:'#EEF1F5',h1:'#E5E7EB',lead:'#9AA3B2',btn:'#2563EB',btn2:'#374151',stats:'#1F2A3D',img:'#2B3446'};
    for(const k in F)document.getElementById('f-'+k).style.background=F[k];
    document.getElementById('fill').style.background='#111827';};
  window.upd=t=>{
    // szkic: od 0 do końca b3
    const dk=eio(seg(t,W.kom.s-.45,W.kom.s+.2));
    const a=0.05,z=L.b3.e-.2,n=P.length;let tipAt=null;
    P.forEach((p,i)=>{const s=a+(z-a)*Math.pow(i/n,1.15),e=a+(z-a)*Math.pow((i+1)/n,1.15),k=i?eio(seg(t,s,e)):1;draw(p,k);
      if(k>0&&k<1){const pt=p.getPointAtLength(p._L*k);tipAt=pt;}});
    const io=1-seg(t,L.b5.s+.2,L.b5.s+.6);sk.style.opacity=io;
    if(tipAt&&t<z){const r=document.getElementById('in').getBoundingClientRect();tip.setAttribute('cx',r.x+tipAt.x*r.width/390);tip.setAttribute('cy',r.y+tipAt.y*r.height/844);tip.setAttribute('opacity',1);}else tip.setAttribute('opacity',0);
    [['l1',W.of],['l2',W.ce],['l3',W.ko]].forEach(([id,w])=>{const e=document.getElementById(id);const k=seg(t,w.s-.05,w.s+.2);e.style.opacity=k*(1-seg(t,L.b4.s,L.b4.s+.3));e.style.transform='translateY('+(1-eo(k))*14+'px)';});
    // projekt: wypełnienia
    const fk=seg(t,L.b4.s-.1,L.b4.s+.5);fill.style.opacity=fk*(1-seg(t,L.b5.s+.6,L.b5.s+.9));
    // strona: odsłonięcie od góry, z ołówkiem na krawędzi
    const rv=eio(seg(t,L.b5.s-.05,L.b5.s+.75));real.style.clipPath='inset(0 0 '+(100-rv*100)+'% 0)';
    pho.style.borderColor=rv>0?'rgba(42,44,47,'+rv+')':'transparent';
    // telefon + komputer
    const sc=1-.22*dk;pho.style.transformOrigin='100% 100%';pho.style.transform='translate('+(dk*190)+'px,'+(dk*120)+'px) scale('+sc+')';
    desk.style.opacity=dk;desk.style.transform='translateY('+(1-dk)*60+'px)';
    const dark=eio(seg(t,L.b5.s-.1,L.b5.s+.4));document.getElementById('dark').style.opacity=dark;lgd.style.opacity=1-dark;lgl.style.opacity=dark;
    document.body.style.setProperty('--hl',dark>.5?'#E8675F':'#B02E28');cap.style.color=dark>.5?'#F7F7F5':'#111213';
    // nagłówki
    h0.style.opacity=1-seg(t,L.b2.s-.5,L.b2.s-.3);
    h1.style.opacity=seg(t,L.b2.s-.25,L.b2.s+.05)*(1-seg(t,L.b4.s-.25,L.b4.s));
    h2.style.opacity=seg(t,L.b4.s+.02,L.b4.s+.3)*(1-seg(t,L.b5.s-.2,L.b5.s+.05));
    h3.style.opacity=seg(t,L.b5.s+.08,L.b5.s+.35)*(1-seg(t,L.b6.s-.5,L.b6.s-.2));
    // cena
    const pk=seg(t,L.b6.s-.35,L.b6.s);const hide=eio(pk);pho.style.opacity=1-hide;desk.style.opacity=dk*(1-hide);
    price.style.opacity=pk;price.style.transform='translateY('+(1-eo(pk))*50+'px)';
    pv.textContent=Math.round(799*eo(seg(t,L.b6.s+.3,L.b6.s+2.2)));
    caption(t,L,['b6']);endcard(t,L.b7.s-.2);
  };</script></body></html>`;
  const sfx = [['whoosh_air_1', 0.02, -13], ['swipe_1', L.b2.s - .1, -14], ['pop_soft_1', W.of.s, -13], ['pop_soft_1', W.ce.s, -13], ['pop_soft_1', W.ko.s, -13],
    ['whoosh_fast_2', L.b4.s - .25, -10], ['whoosh_flyby_1', L.b5.s - .45, -9], ['swipe_1', W.kom.s - .3, -12], ['whoosh_fast_2', L.b6.s - .4, -10],
    ['riser_short_1', L.b7.s - 1.15, -12], ['boom_sub_1', L.b7.s - .2, -7], ['pop_soft_1', L.b7.s + 1.6, -9]];
  return { html, L, T, sfx };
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
    const bad = await p.evaluate(() => [...document.querySelectorAll('.head,.cap,#price')].filter(e => { const o = e.style.opacity; e.style.opacity = 1; const r = e.getBoundingClientRect(); e.style.opacity = o; return r.right > 1000 || (e.classList.contains('head') && r.bottom > 540); }).map(e => e.id || e.className));
    if (bad.length) throw new Error('tekst poza miejscem: ' + bad.join(', '));
    const frames = path.join(tmp, 'fr'); fs.mkdirSync(frames);
    const N = Math.round(R.T * FPS);
    for (let i = 0; i < N; i++) {
      await p.evaluate(t => window.upd(t), i / FPS);
      if (errs.length) throw new Error(errs.join('\n'));
      await p.screenshot({ path: path.join(frames, String(i).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 92 });
    }
    // napisy .srt (dla Instagrama / kontroli)
    const ts = s => new Date(s * 1000).toISOString().slice(11, 23).replace('.', ',');
    fs.mkdirSync(path.dirname(out), { recursive: true });
    fs.writeFileSync(out.replace(/\.mp4$/, '.srt'), Object.values(R.L).map((l, i) => `${i + 1}\n${ts(l.s)} --> ${ts(l.e + .3)}\n${l.text}\n`).join('\n'));
    // dźwięk: lektor 0 dB, muzyka pod spodem (ściszana pod głosem), SFX
    const V = path.join(ROOT, 'studio/video'), ins = ['-i', path.join(V, 'music/holiznacc0-not-it-lofi.mp3')], fx = [];
    fx.push(`[1:a]atrim=0.4:${R.T + 0.4},asetpts=PTS-STARTPTS,afade=t=in:d=0.3,afade=t=out:st=${R.T - 1.4}:d=1.4,volume=-15dB[mus]`);
    const vo = Object.values(R.L);
    vo.forEach((l, i) => { ins.push('-i', l.mp3); fx.push(`[${i + 2}:a]aresample=48000,aformat=channel_layouts=stereo,adelay=${Math.round(l.s * 1000)}:all=1,apad[v${i}]`); });
    fx.push(`${vo.map((_, i) => `[v${i}]`).join('')}amix=inputs=${vo.length}:normalize=0:duration=longest,atrim=0:${R.T},asplit=2[voc][key]`);
    fx.push(`[mus][key]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[duck]`);
    const k = vo.length + 2;
    R.sfx.forEach(([f, t, db], i) => { ins.push('-i', path.join(V, 'sfx', f + '.wav')); fx.push(`[${k + i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay=${Math.round(Math.max(0, t) * 1000)}:all=1,volume=${db}dB[s${i}]`); });
    fx.push(`[voc][duck]${R.sfx.map((_, i) => `[s${i}]`).join('')}amix=inputs=${R.sfx.length + 2}:normalize=0:duration=first,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.72:level=false:attack=2:release=60[a]`);
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(frames, '%04d.jpg'), ...ins,
      '-filter_complex', fx.join(';'), '-map', '0:v', '-map', '[a]', '-t', String(N / FPS),
      '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', String(FPS), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out]);
    fs.copyFileSync(path.join(frames, '0000.jpg'), out.replace(/\.mp4$/, '_cover.jpg'));
    console.log('→', path.relative(ROOT, out), (N / FPS).toFixed(1) + 's', 'kadry kontrolne:', frames);
    return frames;
  } finally { await b.close(); }
}

render(process.argv[2] || '3s').catch(e => { console.error(e.stack || e); process.exit(1); });
