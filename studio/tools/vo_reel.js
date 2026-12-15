// Reels Szkico z lektorem (ElevenLabs, studio/tools/vo.py) i dynamiczną animacją klatka po klatce. 1080×1920, 30 fps.
//   node studio/tools/vo_reel.js 3s|szkic   → studio/content/out/reel-vo-<nazwa>.mp4 + _cover.jpg + .srt
// Zasady właściciela: pierwsza klatka = okładka z nagłówkiem, tylko Jost, bez ramek-narożników i kropki REC,
// napisy pod telefonem (nie na zrzucie), ~-14 LUFS, pik ≤ -1.5 dB.
// Montaż (uwaga właściciela 15.12: „dynamika ma być w efektach i animacjach, nie w drganiu tekstu; poziom montażysty z 10-letnim stażem”):
// bez trzęsienia kamery, pulsów w bit i „wskakującego” tekstu. Zamiast tego: tekst wjeżdża liniami spod maski, przejścia
// (przelot przez cyfrę, telefon odpada w 3D, odsłonięcie kołem na dropie, pionowy whip na planszę), telefon w lekkim 3D
// z odblaskiem na szkle, lupa wyrasta z podświetlonego miejsca, cena jak licznik bębnowy, prawdziwe rozmycie ruchu
// (render 60 kl./s, sąsiednie klatki mieszane do 30 kl./s).
const { chromium } = require('playwright');
const fs = require('node:fs'), path = require('node:path'), os = require('node:os'), { execFileSync, spawnSync } = require('node:child_process');
const { pathToFileURL } = require('node:url');
const ROOT = path.resolve(__dirname, '../..'), FPS = 30, RF = 60, TAIL = 2.0;  // RF: klatki renderu (2× → rozmycie ruchu)
const furl = p => pathToFileURL(path.resolve(ROOT, p)).href;
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const nb = s => esc(s).replace(/(^|[\s(„])([aiouwzAIOUWZ]) /g, '$1$2&nbsp;');

// miks: lektor -16 LUFS na frazę, muzyka -21 LUFS (właściciel 15.12: przy -30 za cicha, brak energii), pod głosem ducking;
// kontrola: głos min. VO_OVER LU nad podkładem w każdej frazie
const MUSIC_LUFS = -16, VO_OVER = 6;  // właściciel: muzyka ma być słyszalna (−21 = „nie słychać”), głos dalej wyraźnie wyżej

function timeline(name, gaps) {
  const spec = JSON.parse(fs.readFileSync(path.join(ROOT, `studio/video/vo/reel-${name}.json`), 'utf8'));
  let t = 0; const L = {};
  for (const ln of spec.lines) {
    const m = JSON.parse(fs.readFileSync(path.join(ROOT, `studio/video/vo/reel-${name}/${ln.id}.json`), 'utf8'));
    // właściciel: długie pauzy = utrata klienta. Fraza za frazą 0.12–0.2 s (dur = realny koniec dźwięku mowy), dłużej tylko przed dropem
    t += Object.keys(L).length ? Math.max(0.12, gaps[ln.id] ?? 0.15) : (gaps[ln.id] ?? 0.1);
    L[ln.id] = { fe: t + m.dur, s: t, e: t + m.dur, text: m.text, words: m.words.map(w => ({ w: w.w, s: t + w.s, e: t + w.e })), mp3: path.join(ROOT, `studio/video/vo/reel-${name}/${ln.id}.mp3`) };
    t += m.dur;
  }
  const ids = Object.keys(L);
  ids.slice(1).forEach((id, i) => { if (L[id].s < L[ids[i]].fe + 0.1) throw new Error(`fraza ${id} wchodzi na ${ids[i]}`); });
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
.head h1{font-size:112px;font-weight:600;line-height:1.04;letter-spacing:-.03em}.head h1 .sub{color:var(--sub);font-size:84px;line-height:1.08;margin-top:8px;letter-spacing:-.015em}
.ln{display:block;overflow:hidden;padding:.12em 0 .16em;margin:-.12em 0 -.16em}.li{display:block;transform:translateY(110%)}
.ttl{display:block}.w{display:inline-block;overflow:hidden;padding:.14em .03em .2em;margin:-.14em -.03em -.2em;vertical-align:top}.c{display:inline-block;transform:translateY(115%)}
.layer{position:absolute;inset:0;background:#111213;z-index:1}#before{z-index:2}#after{z-index:3}#plv{z-index:3}
#wipe{position:absolute;left:0;width:1080px;height:4px;background:#E8675F;z-index:45;opacity:0;transform-origin:0 50%}
.ph{transform-origin:50% 80%}
.sheen{position:absolute;inset:0;pointer-events:none;background:linear-gradient(105deg,transparent 35%,rgba(255,255,255,.22) 48%,rgba(255,255,255,.06) 54%,transparent 62%);transform:translateX(-120%)}
.ph{left:294px;top:560px;width:492px;height:1037px;border-radius:56px;border:12px solid #2A2C2F;overflow:hidden;background:#fff;z-index:5;box-shadow:0 60px 120px rgba(0,0,0,.5)}
.in{position:absolute;left:0;top:0;width:390px;height:844px;transform:scale(1.2);transform-origin:0 0;overflow:hidden}
.in img.full{position:absolute;left:0;top:0;width:390px}
.ov{position:absolute;left:0;top:0;width:390px;height:844px;overflow:visible}
.cap{left:80px;right:80px;top:1650px;text-align:center;font-size:60px;font-weight:600;line-height:1.14;letter-spacing:-.01em;z-index:15}
.cap i{font-style:normal}
#flash{inset:0;background:#fff;opacity:0;z-index:40;pointer-events:none}
.end{inset:0;background:#111213;opacity:0;z-index:30;display:flex;flex-direction:column;align-items:center;justify-content:center}
.end svg{width:860px;height:auto}
.end .t{font-size:64px;font-weight:540;color:#A4A7AA;margin-top:40px;letter-spacing:-.01em}
.end .cta{opacity:0;margin-top:90px;padding:34px 56px;background:#F7F7F5;color:#111213;font-size:52px;font-weight:600;border-radius:3px}
.end .s{margin-top:34px;font-size:38px;color:#A4A7AA;opacity:0}
.lens{position:absolute;left:50px;width:980px;overflow:hidden;opacity:0;z-index:7;border-radius:2px;box-shadow:0 0 0 1px rgba(247,247,245,.16),0 30px 80px rgba(0,0,0,.55)}
.lens>div{position:absolute;left:0;top:0;width:390px;height:844px;transform-origin:0 0}
.spot{position:absolute;left:0;top:0;width:0;height:0;opacity:0;border-radius:2px;box-shadow:0 0 0 3px var(--sp),0 0 0 2000px rgba(8,9,10,.62);pointer-events:none}
.pen{fill:none;stroke-linecap:round;stroke-linejoin:round}`;
const endCard = (t, s) => `<div class="abs end" id="end">${anim}<p class="t ln" id="et"><span class="li">${nb(t)}</span></p><p class="cta" id="cta">Napisz „STRONA”</p><p class="s" id="es">${nb(s)}</p></div>`;
// nagłówek: nadtytuł i podtytuł — maska linii; tytuł — litery w maskach słów (system ruchu: studio/video/MOTION.md)
const chars = h => esc(h).replace(/(^|\s)([aiouwzAIOUWZ]) /g, '$1$2 ').split(' ').map(w => `<span class="w">${[...w].map(c => `<span class="c">${c === ' ' ? '&nbsp;' : c}</span>`).join('')}</span>`).join(' ');
const head = (id, k, h, sub, cls) => `<div class="abs head" id="${id}" style="opacity:0">${k ? `<p class="k ln"><span class="li">${nb(k)}</span></p>` : ''}<h1${cls ? ` class="${cls}"` : ''}><span class="ttl">${chars(h)}</span>${sub ? `<span class="ln sub"><span class="li">${nb(sub)}</span></span>` : ''}</h1></div>`;

const LIB = `
const clamp=x=>Math.min(1,Math.max(0,x)), seg=(t,a,z)=>clamp((t-a)/(z-a));
const eo=x=>1-Math.pow(1-x,3), eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
let SEED=7;const rnd=()=>{SEED=(SEED*16807)%2147483647;return SEED/2147483647-.5};
function roughRect(x,y,w,h,j){const p=[[x,y],[x+w,y],[x+w,y+h],[x,y+h],[x,y]];let d='';
  for(let i=0;i<4;i++){const [a,b]=[p[i],p[i+1]];d+=(i?'L':'M')+(a[0]+rnd()*j)+' '+(a[1]+rnd()*j)+' Q'+((a[0]+b[0])/2+rnd()*j*1.5)+' '+((a[1]+b[1])/2+rnd()*j*1.5)+' '+(b[0]+rnd()*j)+' '+(b[1]+rnd()*j);}
  return d;}
function roughLine(x1,y1,x2,y2,j){return 'M'+(x1+rnd()*j)+' '+(y1+rnd()*j)+' Q'+((x1+x2)/2+rnd()*j*2)+' '+((y1+y2)/2+rnd()*j*2)+' '+(x2+rnd()*j)+' '+(y2+rnd()*j);}
function roughOval(x,y,w,h){const cx=x+w/2,cy=y+h/2,rx=w/2+14,ry=h/2+12;let d='';for(let i=0;i<=44;i++){const a=-2.2+i/44*Math.PI*2.25,k=1+rnd()*.05+i/44*.06;d+=(i?'L':'M')+(cx+Math.cos(a)*rx*k).toFixed(1)+' '+(cy+Math.sin(a)*ry*k).toFixed(1);}return d;}
function draw(el,p){if(!el._L){el._L=el.getTotalLength();el.style.strokeDasharray=el._L;}el.style.strokeDashoffset=el._L*(1-p);el.style.opacity=p>0?1:0;}
const ex=x=>x>=1?1:1-Math.pow(2,-10*x), exi=x=>x<=0?0:Math.pow(2,10*x-10), qio=x=>x<.5?16*x*x*x*x*x:1-Math.pow(-2*x+2,5)/2;
const lerp=(a,b,k)=>a+(b-a)*k;
const back=x=>{const c=1.2,d=x-1;return 1+(c+1)*d*d*d+c*d*d;};  // akcent: przelot ≤ ~4%
// tekst wg systemu ruchu: nadtytuł (linia) → litery tytułu (co 18 ms) → podtytuł (linia, follow-through); wyjście expo-in w górę, szybsze niż wejście
function text(el,t,t0,t1){const C=el.querySelectorAll('.c'),K=el.querySelector('.k .li'),S=el.querySelectorAll('.sub .li, :scope>.li, .lab .li');
  if(t<t0-.01||(t1!=null&&t>t1+.5)){el.style.opacity=0;return;}el.style.opacity=1;
  const out=(i)=>t1!=null?exi(seg(t,t1+i*.01,t1+i*.01+.35)):0;
  if(K){const a=ex(seg(t,t0,t0+.6));K.style.transform='translateY('+((1-a)*110-out(0)*110)+'%)';}
  const c0=t0+(K?.06:0);C.forEach((c,i)=>{const a=ex(seg(t,c0+i*.018,c0+i*.018+.6));c.style.transform='translateY('+((1-a)*115-out(i)*115)+'%)';});
  const s0=c0+Math.min(.25,C.length*.018)+.08;S.forEach((li,i)=>{const a=ex(seg(t,s0+i*.07,s0+i*.07+.65));li.style.transform='translateY('+((1-a)*110-out(C.length+i)*110)+'%)';});}
const lines=text;
// fakturowa przejście marki: czerwona linia ołówka rysuje się (0.22 s), potem przechodzi przez kadr (quint, 0.6 s);
// za nią odsłania się nowa warstwa, stara odjeżdża wolniej (paralaksa). dir: 'down' | 'up'
function wipe(t,t0,dir,inEl,outEl){const d=seg(t,t0,t0+.22),p=qio(seg(t,t0+.12,t0+.74)),w=document.getElementById('wipe');
  if(t<t0||p>=1){if(p>=1){inEl.style.clipPath='none';inEl.style.transform='none';}else{inEl.style.clipPath=dir==='down'?'inset(0 0 100% 0)':'inset(100% 0 0 0)';}
    if(!w._own||w._own===t0)w.style.opacity=0;if(outEl&&p>=1)outEl.style.transform='none';return;}
  w._own=t0;const y=dir==='down'?p*1920:(1-p)*1920;w.style.opacity=1;w.style.top=(y-2)+'px';w.style.transform='scaleX('+ex(d)+')';
  // krawędź maski dokładnie pod linią (maska liczy się przed przesunięciem warstwy, więc odejmujemy przesunięcie)
  const sg=dir==='down'?1:-1,ty=-sg*(1-p)*140,e=y-ty;inEl.style.transform='translateY('+ty+'px)';
  inEl.style.clipPath=dir==='down'?'inset(0 0 '+(1920-e)+'px 0)':'inset('+e+'px 0 0 0)';if(outEl)outEl.style.transform='translateY('+(sg*p*90)+'px)';}
// kamera stoi; tylko whip w górę na planszę (z przygotowaniem: krótkie zejście w dół przed ruchem)
function cam(t,out){const ant=Math.sin(Math.PI*seg(t,out-.22,out-.04))*34,q=qio(seg(t,out-.04,out+.42));document.getElementById('cam').style.transform='translateY('+(ant-q*1920)+'px)';}
function sheen(el,t,t0){el.style.transform='translateX('+lerp(-120,220,eio(seg(t,t0,t0+1)))+'%)';}
function caption(t,lines,skip){const c=document.getElementById('cap');let cur=null;
  for(const [id,l] of Object.entries(lines)){if(skip.includes(id))continue;if(t>=l.s-.1&&t<=l.e+.35)cur=[id,l];}
  if(!cur){c.innerHTML='';c._id=null;return;}
  const [id,l]=cur;if(c._id!==id){c.innerHTML=l.words.map(w=>'<i>'+w.w.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</i>').join(' ').replace(/(^|\\s)<i>([aiouwzAIOUWZ])<\\/i> /g,'$1<i>$2</i>&nbsp;');c._id=id;}
  [...c.children].forEach((e,i)=>{const w=l.words[i],k=seg(t,w.s-.08,w.s+.08);e.style.opacity=.3+.7*k;e.style.color=t>=w.s-.06&&t<w.e+.06?'var(--hl)':'';});
  c.style.opacity=seg(t,l.s-.12,l.s)*(1-seg(t,l.e+.2,l.e+.35));}
function endcard(t,a){const e=document.getElementById('end');const q=qio(seg(t,a-.04,a+.42));e.style.opacity=t>=a-.05?1:0;e.style.transform='translateY('+(1-q)*1920+'px)';
  const s=document.querySelector('#lg #s'),c=document.querySelector('#lg circle'),g=document.querySelector('#lg g');
  const p=eio(seg(t,a+.3,a+1.05));draw(s,p);const pt=s.getPointAtLength(s._L*p);c.setAttribute('cx',pt.x);c.setAttribute('cy',pt.y);
  g.setAttribute('opacity',seg(t,a+.95,a+1.2));lines(et,t,a+1.0);
  const w=ex(seg(t,a+1.35,a+1.95));cta.style.opacity=t>=a+1.35?1:0;cta.style.clipPath='inset(0 '+(100-w*100)+'% 0 0)';es.style.opacity=seg(t,a+1.7,a+2);}
`;

// ——— REEL 1: „Masz 3 sekundy” — przed / po (Action Techno, drop na „A tak wygląda strona…”) ———
async function reel3s(b, tmp) {
  const { L, T } = timeline('3s', { a1: 0.08, a2: 0.15, a3: 0.2, a4: 0.15, a5: 0.15, a6: 0.15, a7: 0.45, a8: 0.15, a9: 0.2 });
  const DROP = 45.496, PER = 0.4412, MS = DROP - L.a7.s;
  const B = beatGrid(DROP, PER, MS, T);
  const oktan = await shot(b, furl('sites/oktan/index.html'), 390, 844, 2, tmp, 'oktan');
  const W = { wych: wordAt(L.a6, 'Wychodzi'), cena: wordAt(L.a8, 'Cena'), tel: wordAt(L.a8, 'Telefon') };
  const H = L.a3.s - 0.08;                                  // koniec haczyka
  const N2 = snap(B.filter(x => x > 0.5 && x < H - 1), L.a2.s), N1 = snap(B.filter(x => x > N2 + .3 && x < H - .3), (L.a2.s + L.a2.e) / 2);
  const MINUS = Math.min(W.wych.e + .12, W.wych.s + .5), OUT = L.a9.s - .2;
  const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="${furl('design/fonts/jost/jost.css')}"><style>${CSS}
  body{--sub:#A4A7AA;--hl:#E8675F}
  #ringw{left:180px;top:610px;width:720px;height:720px;z-index:3}
  #num{left:180px;top:610px;width:720px;height:720px;z-index:4;clip-path:circle(320px at 50% 50%)}
  #nums canvas{display:block;width:720px;height:720px}
  .os{position:absolute;inset:0;background:#fff;font-family:'Liberation Serif','DejaVu Serif',serif;color:#444}
  .os-top{font:9px/1.2 Arial,sans-serif;padding:8px 10px;background:#ddd;color:#00e}.os-top u{margin-right:6px}
  .os-ban{background:#3a6ea5;color:#fff;text-align:center;font-size:25px;padding:26px 10px;letter-spacing:.04em}
  .os-img{height:150px;margin:14px;background:repeating-linear-gradient(45deg,#c9c9c9 0 10px,#d6d6d6 10px 20px)}
  .os p{font-size:10.5px;line-height:1.35;color:#9a9a9a;margin:10px 14px;text-align:justify}.os .os-pr{color:#777;font-size:11px;text-align:left}
  .os-foot{position:absolute;left:0;right:0;bottom:0;font:8px Arial,sans-serif;color:#aaa;background:#eee;padding:8px;text-align:center}
  #minus{left:0;right:0;top:820px;text-align:center;font-size:230px;font-weight:700;letter-spacing:-.045em;color:#E8675F;z-index:6;opacity:0}
  .red{color:#E8675F}
  </style></head><body>
  <img class="abs logo" src="${furl('studio/brand/logo/szkico-lockup-light.svg')}">
  <div id="cam">
  <div class="layer" id="hook">
  ${head('h0', '', 'Masz 3 sekundy.', 'Tyle klient daje Twojej stronie.')}
  <svg class="abs" id="ringw" viewBox="0 0 720 720"><circle cx="360" cy="360" r="340" fill="none" stroke="rgba(247,247,245,.12)" stroke-width="12"/><circle id="rg" cx="360" cy="360" r="340" fill="none" stroke="#E8675F" stroke-width="12" stroke-linecap="round" transform="rotate(-90 360 360)"/></svg>
  <div class="abs" id="num"><div id="nums"><canvas width="720" height="720"></canvas><canvas width="720" height="720"></canvas><canvas width="720" height="720"></canvas></div></div>
  <svg class="abs" style="left:180px;top:610px;width:720px;height:720px;z-index:5" viewBox="0 0 720 720"><circle id="rtip" r="13" fill="#E8675F"/></svg>
  </div>
  <div class="layer" id="before">
  ${head('k1', 'Przed', 'Brak ceny.', '', 'red')}${head('k2', 'Przed', 'Brak telefonu.', '', 'red')}${head('k3', 'Przed', 'Za mały tekst.', '', 'red')}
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
  <div class="lens" id="lz1"><div></div></div>
  <div class="abs" id="minus">${chars('-1 klient')}</div>
  </div>
  <div class="layer" id="after">
  ${head('k0', 'Po · projekt koncepcyjny OKTAN', 'Tak trzyma klienta.')}${head('k4', 'Po · projekt koncepcyjny OKTAN', 'Cena od razu.')}${head('k5', 'Po · projekt koncepcyjny OKTAN', 'Telefon jednym kliknięciem.')}
  <div class="abs ph" id="p2"><div class="in" id="i2"><img class="full" src="${oktan}">
    <div class="spot" id="sp2" style="--sp:#F7F7F5"></div></div><div class="sheen" id="sh2"></div></div>
  <div class="lens" id="lz2"><div><img src="${oktan}" style="position:absolute;left:0;top:0;width:390px;height:844px"></div></div>
  </div>
  <div id="wipe"></div>
  </div>
  <p class="abs cap" id="cap"></p>
  ${endCard('Od szkicu do strony.', 'Bezpłatna konsultacja 20 min · szkico.pl')}
  <script>${LIB}
  const L=${JSON.stringify(L)},W=${JSON.stringify(W)};
  const H=${H},N2=${N2},N1=${N1},MINUS=${MINUS},OUT=${OUT};
  let T1={};const R=id=>{const r=document.getElementById(id).getBoundingClientRect(),o=document.getElementById('i1').getBoundingClientRect();return [(r.x-o.x)/1.2,(r.y-o.y)/1.2,r.width/1.2,r.height/1.2]};
  // cyfry odliczania: środek WIDOCZNEGO kształtu cyfry (zmierzony po pikselach) = środek okręgu, co do piksela
  // (centrowanie po polu znaku dawało krzywe cyfry: „1” i „3” mają różne odstępy boczne)
  window.INK=[];function digits(){[...nums.children].forEach((cv,i)=>{const d=String(3-i),x=cv.getContext('2d'),f="600 470px 'Jost Variable'";
    const o=document.createElement('canvas');o.width=o.height=720;const c=o.getContext('2d');c.font=f;c.fillStyle='#fff';c.fillText(d,100,560);
    const D=c.getImageData(0,0,720,720).data;let l=720,r=0,tp=720,b=0;for(let y=0;y<720;y++)for(let X=0;X<720;X++)if(D[(y*720+X)*4+3]>128){l=Math.min(l,X);r=Math.max(r,X);tp=Math.min(tp,y);b=Math.max(b,y);}
    x.font=f;x.fillStyle='#F7F7F5';x.fillText(d,100+360-(l+r)/2,560+360-(tp+b)/2);
    const E=x.getImageData(0,0,720,720).data;let L2=720,R2=0,T2=720,B2=0;for(let y=0;y<720;y++)for(let X=0;X<720;X++)if(E[(y*720+X)*4+3]>128){L2=Math.min(L2,X);R2=Math.max(R2,X);T2=Math.min(T2,y);B2=Math.max(B2,y);}
    const dx=(L2+R2)/2-360,dy=(T2+B2)/2-360;if(Math.abs(dx)>1.5||Math.abs(dy)>1.5)throw new Error('cyfra '+d+' nie na środku: '+dx+','+dy);INK.push([d,dx,dy]);});}
  window.setup=()=>{digits();T1.pr=R('pr');T1.tx=R('tx');T1.nav=R('kt');lz1.firstElementChild.innerHTML=i1.querySelector('.os').outerHTML.replace(/ id="[^"]*"/g,'');};
  const P=6;
  // lupa wyrasta z podświetlonego miejsca na ekranie (FLIP) i wraca do niego przed następnym fragmentem
  function lens(el,sp,t,list,t1){let cur=null,s0=0,nx=t1;list.forEach(([a,r],i)=>{if(t>=a){cur=r;s0=a;nx=i+1<list.length?list[i+1][0]:t1;}});
    if(!cur||t>=nx){el.style.opacity=0;return;}const r=sp.getBoundingClientRect(),w=cur[2]+2*P,h=cur[3]+2*P,S=Math.min(4,980/w),FW=w*S,FH=h*S,FX=540-FW/2,FY=1080-FH/2;
    const k=back(seg(t,s0+.05,s0+.75))*(1-exi(seg(t,nx-.3,nx)));
    const x=lerp(r.left,FX,k),y=lerp(r.top,FY,k),ww=lerp(r.width,FW,k),hh=lerp(r.height,FH,k);
    el.style.left=x+'px';el.style.top=y+'px';el.style.width=ww+'px';el.style.height=hh+'px';
    el.firstElementChild.style.transform='scale('+(S*ww/FW)+') translate('+(P-cur[0])+'px,'+(P-cur[1])+'px)';el.style.opacity=clamp(Math.min(k,1)*6);}
  // podświetlenie: ekran przyciemniony, wskazany fragment w cienkiej ramce, płynnie przechodzi między fragmentami
  function spot(el,t,list,t1){let a=null,b=null,k=1;for(const [s0,r] of list)if(t>=s0){a=b||r;b=r;k=eio(seg(t,s0,s0+.4));}
    if(!b||t>=t1){el.style.opacity=0;return;}const r=a.map((v,i)=>v+(b[i]-v)*k);
    el.style.left=(r[0]-P)+'px';el.style.top=(r[1]-P)+'px';el.style.width=(r[2]+2*P)+'px';el.style.height=(r[3]+2*P)+'px';
    el.style.opacity=eo(seg(t,list[0][0],list[0][0]+.3))*(1-seg(t,t1-.2,t1));}
  window.upd=t=>{
    cam(t,OUT);
    // HAK (okładka: tytuł widoczny od pierwszej klatki). Postęp = czerwony grafit biegnący po okręgu.
    const pr=seg(t,0,H-.35),C=2*Math.PI*340;rg.style.strokeDasharray=C;rg.style.strokeDashoffset=C*(1-pr);
    const ang=-Math.PI/2+pr*2*Math.PI;rtip.setAttribute('cx',360+340*Math.cos(ang));rtip.setAttribute('cy',360+340*Math.sin(ang));rtip.style.opacity=pr<1?1:1-seg(t,H-.35,H-.2);
    // cyfry: zmiana z akcentem (lekki przelot i powrót), maska = okrąg
    nums.style.transform='translateY('+(-(back(seg(t,N2,N2+.55))+back(seg(t,N1,N1+.55)))*720)+'px)';
    text(h0,t,-1,H-.5);
    // PRZEJŚCIE 1: linia ołówka w dół, pod nią scena „przed”
    wipe(t,H-.3,'down',before,hook);
    // PRZED: telefon wjeżdża obrotem w 3D (follow-through po linii), powolny najazd, przed upadkiem krótko unosi się
    const pin=ex(seg(t,H+.1,H+.95)),ant=Math.sin(Math.PI*seg(t,W.wych.s-.05,W.wych.s+.13)),pout=exi(seg(t,W.wych.s+.13,W.wych.s+.65));
    p1.style.opacity=t>=H+.1&&pout<1?1:0;
    p1.style.transform='perspective(2400px) translateY('+((1-pin)*260-ant*26+pout*420)+'px) rotateX('+(pout*30)+'deg) rotateY('+(-34*(1-pin)-9+5*seg(t,H,W.wych.s))+'deg) scale('+((1.18-.18*pin)*(1+.03*eio(seg(t,H+.9,W.wych.s)))*(1+.015*ant)*(1-.35*pout))+')';
    const Q1=[[L.a3.s,T1.pr],[L.a4.s,T1.nav],[L.a5.s,T1.tx]];spot(sp1,t,Q1,W.wych.s);lens(lz1,sp1,t,Q1,W.wych.s);
    text(k1,t,H+.05,L.a4.s-.3);text(k2,t,L.a4.s-.06,L.a5.s-.3);text(k3,t,L.a5.s-.06,W.wych.s);
    // „-1 klient”: litery spod maski; tuż przed dropem ściska się (przygotowanie)
    text(minus,t,MINUS,L.a7.s+.3);minus.style.transform='scale('+(1-.04*Math.sin(Math.PI*seg(t,L.a7.s-.5,L.a7.s-.1)))+')';
    // PRZEJŚCIE 2 (drop): linia w górę, pod nią nowa strona
    wipe(t,L.a7.s-.45,'up',after,before);
    const in2=ex(seg(t,L.a7.s-.1,L.a7.s+.9));
    p2.style.transform='perspective(2400px) translateY('+((1-in2)*220)+'px) rotateY('+(16*(1-in2)-5+4*seg(t,L.a7.s,OUT))+'deg) scale('+((1.1-.1*in2)*(1+.025*eio(seg(t,L.a7.s+.9,OUT))))+')';
    sheen(sh2,t,L.a7.s+.4);
    const Q2=[[W.cena.s,[16,718,140,97]],[W.tel.s,[16,576,358,52]]];spot(sp2,t,Q2,OUT-.2);lens(lz2,sp2,t,Q2,OUT-.2);
    text(k0,t,L.a7.s,W.cena.s-.32);text(k4,t,W.cena.s-.08,W.tel.s-.32);text(k5,t,W.tel.s-.08,OUT+.6);
    caption(t,L,['a1','a2','a8']);endcard(t,OUT);
  };</script></body></html>`;
  // dźwięk po sensie (uwaga właściciela 15.12: losowy zestaw SFX = chaos): tykanie zegara przy odliczaniu,
  // whoosh przy zmianie sceny, jedno uderzenie na „-1 klient”, riser + uderzenie na nową stronę, akcent na logo, pop na przycisku
  const sfx = [['tick', 0.05, -12], ['tick', N2, -13], ['tick', N1, -13],
    ['whoosh_air_1', H - .3, -10], ['whoosh_fast_2', W.wych.s + .05, -10], ['boom_808', MINUS, -9],
    ['riser_short_1', L.a7.s - .95, -12], ['cine_impact', L.a7.s, -9],
    ['whoosh_air_1', OUT - .12, -11], ['drum_impact', OUT + 1.0, -10], ['pop_soft_1', OUT + 1.35, -8]];
  return { html, L, T, sfx, music: ['komiku-action-techno.mp3', MS], ring: [540, 970], ringT: [0.3, N2 + .7, N1 + .7] };
}

// ——— REEL 2: „Od szkicu do strony” — szkic rysuje się w rytm, potem staje się stroną (synthwave) ———
async function reelSzkic(b, tmp) {
  const { L, T } = timeline('szkic', { b1: 0.1, b2: 0.15, b3: 0.15, b4: 0.2, b5: 0.35, b6: 0.25, b7: 0.3 });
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
  const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="${furl('design/fonts/jost/jost.css')}"><style>${CSS}
  body{background:#F7F7F5;color:#111213;--sub:#5E6165;--hl:#B02E28}
  #dark{inset:0;background:#111213;opacity:0;z-index:1}
  .ph{background:transparent;border-color:transparent;box-shadow:none}
  #pho{z-index:6;overflow:visible}
  .lab{position:absolute;font-size:50px;font-weight:600;color:#B02E28;z-index:8;white-space:nowrap;opacity:0}
  #fill{position:absolute;inset:0;background:#111827;opacity:0}#fill div{position:absolute;transform-origin:0 50%}
  #real{position:absolute;inset:0;clip-path:inset(0 0 100% 0)}#real img{width:390px}
  #desk{left:60px;top:560px;width:960px;height:600px;z-index:4;overflow:hidden;border-radius:6px;box-shadow:0 40px 90px rgba(0,0,0,.45);opacity:0;transform-origin:100% 50%}
  #desk img{width:960px}
  #plv{z-index:20}#price{left:100px;right:100px;top:640px;z-index:12;color:#F7F7F5;opacity:0}
  #price .k{font-size:46px;color:#A4A7AA}
  #price .v{display:flex;align-items:baseline;width:fit-content;font-size:260px;font-weight:700;letter-spacing:-.045em;line-height:1.05}
  .od{display:inline-block;height:1.05em;overflow:hidden;vertical-align:top}.od span{display:block}
  #price .zl{display:inline-block;margin-left:.22em}
  #price .r,#price .r2{font-size:58px;font-weight:600;margin-top:24px;width:fit-content}#price .r2{color:#E8675F;margin-top:6px}
  </style></head><body>
  <div class="abs" id="dark"></div>
  <img class="abs logo" id="lgd" src="${furl('studio/brand/logo/szkico-lockup-dark.svg')}"><img class="abs logo" id="lgl" style="opacity:0" src="${furl('studio/brand/logo/szkico-lockup-light.svg')}">
  <div id="cam">
  ${head('h0', '', 'Od szkicu', 'do strony.')}${head('h1', '', 'Szkic.', 'Najpierw sam układ.')}${head('h2', '', 'Projekt.', 'Kolor i typografia.')}
  <div style="color:#F7F7F5;--sub:#A4A7AA">${head('h3', '', 'Strona.', 'Telefon i komputer.')}</div>
  <div class="abs" id="desk"><img src="${d}"><div class="sheen" id="shd"></div></div>
  <div class="abs ph" id="pho"><div class="in" id="in">
    <div id="fill">${Bk.map(([k, x, y, w, h]) => `<div id="f-${k}" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px"></div>`).join('')}</div>
    <div id="real"><img src="${m}"></div>
    <svg class="ov" id="sk" viewBox="0 0 390 844"></svg></div>
    <span class="lab ln" id="l1" style="left:-215px;top:190px"><span class="li">oferta</span></span><span class="lab ln" id="l2" style="left:-170px;top:690px"><span class="li">cena</span></span><span class="lab ln" id="l3" style="left:500px;top:490px"><span class="li">kontakt</span></span></div>
  <svg class="abs" style="left:0;top:0;width:1080px;height:1920px;z-index:9;pointer-events:none"><circle id="tip" r="10" fill="#C2362F" opacity="0"/></svg>
  <div class="layer" id="plv"><div class="abs" id="price"><p class="k ln" id="pk"><span class="li">Wizytówka od</span></p>
    <p class="v">${[7, 9, 9].map(() => `<span class="od"><span class="odc">${Array.from({ length: 30 }, (_, i) => `<span>${i % 10}</span>`).join('')}</span></span>`).join('')}<span class="zl ln" id="pz"><span class="li">zł</span></span></p>
    <p class="r ln" id="r1"><span class="li">Cena znana przed startem.</span></p><p class="r2 ln" id="r2"><span class="li">Domena w cenie.</span></p></div></div>
  <div id="wipe"></div>
  </div>
  <p class="abs cap" id="cap"></p>
  ${endCard('Od szkicu do strony.', 'Bezpłatna konsultacja 20 min · szkico.pl')}
  <script>${LIB}
  const L=${JSON.stringify(L)},W=${JSON.stringify(W)},Bk=${JSON.stringify(Bk)};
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
  const tipEl=()=>document.getElementById('tip');
  function wAt(w){const x=L.b6.words.find(v=>v.w.startsWith(w));return x?x.s-.05:L.b6.e-1;}
  window.upd=t=>{
    cam(t,OUT);
    // SZKIC: obrys od razu, potem jeden blok na bit
    let tip=null;G.forEach((g,gi)=>{const s=gi?SK[gi-1]:-1,k=gi?eio(seg(t,s,s+.3)):1;g.forEach((p,j)=>{const kk=clamp(k*g.length-j);draw(p,kk);if(kk>0&&kk<1)tip=p.getPointAtLength(p._L*kk);});});
    sk.style.opacity=t<REV+.05?1:0;
    // komputer wjeżdża z prawej, obracając się w 3D; telefon odsuwa się na pierwszy plan
    const dk=ex(seg(t,W.kom.s-.3,W.kom.s+.55)),rin=ex(seg(t,REV,REV+.6)),q=0;
    pho.style.transformOrigin='100% 100%';
    pho.style.transform='translateX('+(-q*1300)+'px) translate('+(dk*190)+'px,'+(dk*-90)+'px) scale('+((1-.22*dk)*(1+.14*(t>=REV?1-rin:0)))+')';
    if(tip&&t<REV){const r=document.getElementById('in').getBoundingClientRect();tipEl().setAttribute('cx',r.x+tip.x*r.width/390);tipEl().setAttribute('cy',r.y+tip.y*r.height/844);tipEl().setAttribute('opacity',1);}else tipEl().setAttribute('opacity',0);
    lines(l1,t,W.of.s-.05,FB[0]-.35);lines(l2,t,W.ce.s-.05,FB[0]-.35);lines(l3,t,W.ko.s-.05,FB[0]-.35);
    // PROJEKT: bloki wypełniają się po kolei
    fill.style.opacity=t<REV+.05?ex(seg(t,FB[0]-.1,FB[0]+.25)):0;
    Bk.forEach(([k],i)=>{document.getElementById('f-'+k).style.transform='scaleX('+ex(seg(t,FB[i],FB[i]+.35))+')';});
    // STRONA: ciemne tło rozlewa się kołem od telefonu, zrzut odsłania się z góry
    const dr=ex(seg(t,REV-.04,REV+.8));dark.style.opacity=t>=REV-.04?1:0;dark.style.clipPath='circle('+(dr*2300)+'px at 540px 1078px)';
    real.style.clipPath='inset(0 0 '+(100-ex(seg(t,REV,REV+.55))*100)+'% 0)';
    pho.style.borderColor=t>=REV?'#2A2C2F':'transparent';pho.style.boxShadow=t>=REV?'0 60px 120px rgba(0,0,0,.5)':'none';
    const lk=seg(t,REV+.1,REV+.45);lgd.style.opacity=1-lk;lgl.style.opacity=lk;
    document.body.style.setProperty('--hl',t>=REV+.2?'#E8675F':'#B02E28');cap.style.color=t>=REV+.2?'#F7F7F5':'#111213';
    desk.style.opacity=t>=W.kom.s-.3&&t<PR+.3?1:0;
    desk.style.transform='translateX('+(-q*1300)+'px) perspective(2400px) translateX('+(1-dk)*800+'px) rotateY('+(-38*(1-dk))+'deg)';sheen(shd,t,W.kom.s+.3);
    lines(h0,t,-1,L.b2.s-.35);lines(h1,t,L.b2.s-.12,L.b4.s-.35);lines(h2,t,L.b4.s-.12,REV-.45);lines(h3,t,REV+.08,PR-.3);
    // CENA: linia ołówka w górę odsłania planszę z ceną; cena jak licznik bębnowy
    wipe(t,PR-.3,'up',plv,null);
    price.style.opacity=t>=PR-.15?1:0;
    lines(pk,t,PR,OUT+.5);lines(pz,t,L.b6.s+.4,OUT+.5);
    [7,9,9].forEach((d,i)=>{const k=ex(seg(t,L.b6.s+.15+i*.12,L.b6.s+1.6+i*.12));price.querySelectorAll('.odc')[i].style.transform='translateY('+(-(d+20)*k*1.05)+'em)';price.querySelectorAll('.od')[i].style.opacity=t>=PR?1:0;});
    lines(r1,t,L.b6.s+1.6,OUT+.5);lines(r2,t,wAt('Domena'),OUT+.5);
    caption(t,L,['b6']);endcard(t,OUT);
  };
  </script></body></html>`;
  const sfx = [['swipe_1', L.b2.s - .1, -12], ['pop_soft_1', W.of.s, -12], ['pop_soft_1', W.ce.s, -12], ['pop_soft_1', W.ko.s, -12],
    ['whoosh_air_1', L.b4.s - .45, -15], ['riser_short_1', REV - .95, -12], ['cine_impact', REV, -9], ['whoosh_flyby_1', W.kom.s - .4, -11],
    ['whoosh_fast_2', PR - .3, -11], ['ticking', L.b6.s + .15, -14], ['drum_impact', L.b6.s + 1.6, -10],
    ['whoosh_air_1', OUT - .12, -11], ['boom_808', OUT + 1.0, -11], ['pop_soft_1', OUT + 1.35, -8]];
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
    await p.evaluate(() => document.fonts.load("600 100px 'Jost Variable'"));
    if (errs.length) throw new Error('błąd strony: ' + errs.join(' | '));
    await p.evaluate(() => window.setup()); await p.waitForTimeout(300);
    const frames = path.join(tmp, 'fr'); fs.mkdirSync(frames);
    const N = Math.round(R.T * RF), problems = new Set();
    for (let i = 0; i < N; i++) {
      await p.evaluate(t => window.upd(t), i / RF);
      if (errs.length) throw new Error(errs.join('\n'));
      // kontrola co 10 klatek: tekst w kadrze (cyfra odliczania jest przycięta maską okręgu, więc z niego nie wyjdzie)
      if (i % 10 === 0) (await p.evaluate(() => {
        const bad = [], vis = e => e && getComputedStyle(e).opacity > .05;
        const box = (e, q) => { if (q.width && (q.right > 1050 || q.left < 30 || q.bottom > 1900)) bad.push((e.id || e.className) + ' poza kadrem [' + [q.left, q.right, q.bottom].map(Math.round) + ']'); };
        document.querySelectorAll('.head,.cap,#minus,#price .k,#price .r,#price .r2').forEach(e => { if (!vis(e) || (e.closest('#cam') && e.closest('#cam').style.transform.includes('translateY(-') && !e.closest('#cam').style.transform.includes('translateY(-0px'))) return; const g = document.createRange(); g.selectNodeContents(e); box(e, g.getBoundingClientRect()); });
        const v = document.querySelector('#price .v'); if (v && vis(document.getElementById('price'))) box(v, v.getBoundingClientRect());
        return bad;
      })).forEach(x => problems.add(`${x} @${(i / RF).toFixed(1)}s`));
      await p.screenshot({ path: path.join(frames, String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 92 });
    }
    if (R.ring) {  // cyfra na środku okręgu — zmierzone na wyrenderowanych klatkach (jasne piksele w środku okręgu)
      const py = `import sys\nfrom PIL import Image\ncx,cy=${R.ring[0]},${R.ring[1]}\nfor f in sys.argv[1:]:\n  im=Image.open(f).convert('RGB');px=im.load();xs=[];ys=[]\n  for y in range(cy-300,cy+300,2):\n    for x in range(cx-300,cx+300,2):\n      r,g,b=px[x,y]\n      if (x-cx)**2+(y-cy)**2<290**2 and r>200 and g>200 and b>200: xs.append(x);ys.append(y)\n  print(f.split('/')[-1], round((min(xs)+max(xs))/2-cx,1), round((min(ys)+max(ys))/2-cy,1))`;
      const fr = R.ringT.map(t => path.join(frames, String(Math.round(t * RF)).padStart(5, '0') + '.jpg'));
      const o = execFileSync('python3', ['-c', py, ...fr], { encoding: 'utf8' }).trim();
      console.log('Cyfry w okręgu (odchylenie x y, px):', o.replace(/\n/g, ' | '));
      o.split('\n').forEach(l => { const [, dx, dy] = l.split(' ').map(Number); if (Math.abs(dx) > 6 || Math.abs(dy) > 6) throw new Error('Cyfra krzywo w okręgu: ' + l); });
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
    fx.push(`[mus][key]sidechaincompress=threshold=0.02:ratio=8:attack=12:release=300[duck]`);
    const k = vo.length + 2;
    R.sfx.forEach(([f, t, db], i) => { ins.push('-i', path.join(V, 'sfx', f + '.wav')); fx.push(`[${k + i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay=${Math.round(Math.max(0, t) * 1000)}:all=1,volume=${db - 8}dB[s${i}]`); });
    fx.push(`[duck]${R.sfx.map((_, i) => `[s${i}]`).join('')}amix=inputs=${R.sfx.length + 1}:normalize=0:duration=first,asplit=2[bed][bchk]`);
    fx.push(`[voc][bed]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.72:level=false:attack=2:release=60[a]`);
    const vw = path.join(tmp, 'v.wav'), bw = path.join(tmp, 'b.wav'), D = String(N / RF);
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(RF), '-i', path.join(frames, '%05d.jpg'), ...ins,
      '-filter_complex', [`[0:v]tmix=frames=2,fps=${FPS}[vid]`].concat(fx).join(';'), '-map', '[vid]', '-map', '[a]', '-t', D,
      '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', String(FPS), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out,
      '-map', '[vchk]', '-t', D, vw, '-map', '[bchk]', '-t', D, bw]);
    const rep = vo.map(l => { const d = Math.max(.4, l.e - l.s); const v = lufs(['-ss', String(l.s), '-t', String(d), '-i', vw]), b = lufs(['-ss', String(l.s), '-t', String(d), '-i', bw]); return [l.text.slice(0, 28), v, b, +(v - b).toFixed(1)]; });
    const worst = Math.min(...rep.map(r => r[3]));
    console.log(`Głos vs podkład (LU, min ${VO_OVER}):`, rep.map(r => r[3]).join(' '), '| SFX:', R.sfx.length);
    if (worst < VO_OVER) throw new Error('Podkład za głośny pod głosem: ' + JSON.stringify(rep.filter(r => r[3] < VO_OVER)));
    fs.copyFileSync(path.join(frames, '00000.jpg'), out.replace(/\.mp4$/, '_cover.jpg'));
    console.log('→', path.relative(ROOT, out), (N / RF).toFixed(1) + 's', 'kadry:', frames);
  } finally { await b.close(); }
}

render(process.argv[2] || '3s').catch(e => { console.error(e.stack || e); process.exit(1); });
