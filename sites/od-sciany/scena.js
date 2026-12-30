// Żywy mebel: obraz z bryla.js, wymiary na wierzchu, chwytanie końców linii, otwieranie, płynne przejścia między układami.
import {D} from './dane.js';import {buduj,granice,kody,norm,cm,ruchome} from './mebel.js';import {bryla,przygotuj,rzut} from './bryla.js';
const spokoj=matchMedia('(prefers-reduced-motion: reduce)');
/** mebel stoi na środku; bardzo szeroki przesuwa się w lewo, żeby po prawej zmieściła się wysokość i otwarte drzwi (o), i oddala kamerę */
export function kadr(W,H,{w,h,t},{gora,dol,o=0}){const m=W<=760,L=m?20:48,pr=m?46:96,wys=h+(t==='komoda'?(m?230:270):0),s=Math.min((W-L-pr)/w,(H-gora-dol)/wys,m?.3:Math.max(.3,(W-L-pr)/2600))*1000;return{w:W,h:H,s,cx:Math.max(L+w/2000*s,Math.min(W/2,W-pr-o*16-w/2000*s)),base:H-dol,d:Math.max(4.2,3.5+w*.00042),yc:t==='komoda'?1.2:1.35}}
export function scena(root,{c,zmiana=()=>{},modul,gotowa=()=>{}}){
 const cv=document.createElement('canvas');cv.setAttribute('aria-hidden','true');root.prepend(cv);
 const svg=root.querySelector('.wymy'),guz=root.querySelector('.moduly'),us={x:root.querySelector('[data-kraw=x]'),y:root.querySelector('[data-kraw=y]')};
 let B=null,plan=null,raf=0,ost=0,q=null,ciag=false,wybr=-1,moze=new Set;const st={w:c.w,h:c.h,g:c.g,fr:null,K:null,o:{}},otw=new Set;
 const ulamki=()=>{const X=granice(c,D),a=X[0],s=X.at(-1)-a;return X.map(x=>(x-a)/s)};st.fr=ulamki();st.K=kody(c,D);
 const bez=()=>{root.classList.remove('zywa');root.classList.add('plaska');B=null;cv.remove();plan=document.createElement('div');plan.className='plan';root.prepend(plan);root.insertAdjacentHTML('beforeend','<p class="uwaga-p">Zdjęcie przykładowe. Cena dotyczy Twoich wymiarów.</p>');rysuj();zmiana(c);gotowa(false)};
 // bez WebGL: gotowy kadr z tego samego silnika. Ułamek: jaką część szerokości obrazu zajmuje mebel, osobno dla telefonu
 const KADR={komoda:[.9,.83],szafa:[.3181,.7576],regal:[.3313,.7892]};
 const pokazKadr=()=>{const n=`${root.dataset.baza}img/wyk-${c.t}`;if(plan.dataset.n===n)return;plan.dataset.n=n;plan.innerHTML=`<picture><source media="(max-width:760px)" srcset="${n}-m-1000.webp"><img src="${n}-2000.webp" alt=""></picture>`};
 const start=async()=>{const prog=await przygotuj(cv);B=prog&&bryla(cv,D,root.dataset.baza||'',{utrata:bez,prog});if(!B)return bez();rysuj();B.gotowaTekstura().then(()=>requestAnimationFrame(()=>{root.classList.add('zywa');gotowa(true)}))};
 function rysuj(){const W=root.clientWidth,H=root.clientHeight,m=W<=760;q=kadr(W,H,{w:st.w,h:st.h,t:c.t},{gora:m?76:80,dol:m?plan?114:62:74,o:st.o[st.K.length-1]||0});
  const v={...c,w:st.w,h:st.h,g:st.g},[a,b]=c.t==='szafa'?[30,st.w-30]:c.t==='komoda'?[18,st.w-18]:[0,st.w],X=st.fr.map(f=>a+f*(b-a));
  if(B){B.rozmiar(W,H,devicePixelRatio||1);B.ustaw({c:v,b:buduj(v,D,X,st.K),otwarte:i=>st.o[i]||0,kadr:q})}
  if(plan){pokazKadr();const w=KADR[c.t][+m],l=(1-w)/2,ih=W*(m?1.15:.475),b=q.base;plan.style.top=b-ih*(m?.82:.875)+'px';for(const[k,x]of Object.entries({l:l*W,r:(l+w)*W,t:0,b,sz:w*W}))root.style.setProperty('--'+k,x+'px');return}
  const L=q.cx-st.w/2000*q.s,R=q.cx+st.w/2000*q.s,F=q.base,T=F-st.h/1000*q.s;for(const[k,x]of Object.entries({l:L,r:R,t:T,b:F,sz:R-L}))root.style.setProperty('--'+k,x+'px');root.classList.toggle('waska',R-L<150);
  // wysokość po prawej: jasna na ścianie, ciemna na podłodze
  const x=R+(m?14:26)+(st.o[st.K.length-1]||0)*Math.min(rzut(q,st.w/2000,0,.46)[0]-R,W-R-(m?46:62)),S=rzut(q,0,0,-st.g/1000)[1];root.style.setProperty('--yx',x+'px');const ja=`M${x-7} ${T}h14M${x} ${T}V${S}`,ci=`M${x} ${S}V${F}M${x-7} ${F}h14`,tx=`<text class="ja" transform="translate(${x+(m?17:20)} ${(T+S)/2}) rotate(-90)">${cm(c.h)}</text>`;
  svg.innerHTML=`<path class="ja" d="${ja}"/><path d="${ci}"/>${tx}`;
  const n=X.length-1;while(guz.children.length>n)guz.lastChild.remove();while(guz.children.length<n){const b=document.createElement('button');b.type='button';guz.append(b)}
  [...guz.children].forEach((b,i)=>{b.style.cssText=`left:${q.cx+(X[i]-st.w/2)/1000*q.s}px;width:${(X[i+1]-X[i])/1000*q.s}px;top:${T}px;height:${F-T-(c.t==='komoda'?.22*q.s:0)}px`;b.setAttribute('aria-label',`Sekcja ${i+1} z ${n}: ${D.wnetrza[st.K[i]].toLowerCase()}`);b.setAttribute('aria-pressed',wybr===i)})}
 // przy dokładaniu sekcji ostatnia pęka na pół, potem wszystkie się wyrównują
 function dopasuj(){const cel=ulamki(),K=kody(c,D);while(st.fr.length<cel.length)st.fr.splice(-1,0,(st.fr.at(-2)+1)/2);while(st.fr.length>cel.length)st.fr.splice(-2,1);st.K=K;moze=ruchome(buduj(c,D));for(const k of[...otw])if(!moze.has(k))otw.delete(k);return cel}
 function klatka(t){raf=0;const dt=Math.min(.05,(t-ost)/1000||.016);ost=t;const cel=dopasuj();let r=false;const ku=(v,n,tau,eps)=>{if(spokoj.matches||Math.abs(n-v)<eps)return n;r=true;return v+(n-v)*(1-Math.exp(-dt/tau))};
  for(const k of['w','h','g'])st[k]=ku(st[k],c[k],ciag?.035:.1,.6);st.fr=st.fr.map((f,i)=>i===0?0:i===cel.length-1?1:ku(f,cel[i],.13,.0004));for(let i=0;i<st.K.length;i++)st.o[i]=ku(st.o[i]||0,otw.has(i)?1:0,.19,.002);
  rysuj();if(r)raf=requestAnimationFrame(klatka)}
 const ruszaj=()=>{if(!raf){ost=performance.now();raf=requestAnimationFrame(klatka)}};
 const ustaw=(n,cicho)=>{
  // przy zmianie wymiaru układ zostaje, a dokładana sekcja ma zwykłe półki
  if(n.w!=null&&n.w!==c.w&&n.u==null&&!n.t){const u=kody(c,D).join('');if(u.length>c.u.length)n.u=u}
  c=norm({...c,...n},D);ruszaj();if(!cicho)zmiana(c)};
 // końce linii: mysz, palec, klawiatura
 for(const[k,el]of Object.entries(us)){const os=k==='y'?'h':'w';el._opis=()=>{const Z=D.typy[c.t][os];for(const[a,v]of[['min',Z[0]/10],['max',Z[1]/10],['now',Math.round(c[os]/10)],['text',cm(c[os])+' cm']])el.setAttribute('aria-value'+a,v)};el._opis();
  el.addEventListener('pointerdown',e=>{if(e.button)return;e.preventDefault();el.setPointerCapture(e.pointerId);el.focus({preventScroll:true});ciag=true;root.classList.add('ciag');let p=k==='y'?e.clientY:e.clientX,v=c[os];
   const m=e=>{const n=k==='y'?e.clientY:e.clientX,z=D.typy[c.t][os];v+=(k==='y'?p-n:2*(n-p))/q.s*1000;p=n;v=Math.min(z[1]+60,Math.max(z[0]-60,v));ustaw({[os]:Math.round(v/10)*10})},u=()=>{ciag=false;root.classList.remove('ciag');for(const[t,f]of[['pointermove',m],['pointerup',u],['pointercancel',u]])el.removeEventListener(t,f)};
   for(const[t,f]of[['pointermove',m],['pointerup',u],['pointercancel',u]])el.addEventListener(t,f)});
  el.addEventListener('keydown',e=>{const z=D.typy[c.t][os],kr=e.shiftKey?100:10,d={ArrowRight:kr,ArrowUp:kr,ArrowLeft:-kr,ArrowDown:-kr,PageUp:100,PageDown:-100}[e.key];if(d)ustaw({[os]:c[os]+d});else if(e.key==='Home')ustaw({[os]:z[0]});else if(e.key==='End')ustaw({[os]:z[1]});else return;e.preventDefault()})}
 guz.addEventListener('click',e=>{const b=e.target.closest('button');if(b)modul?.([...guz.children].indexOf(b))});
 moze=ruchome(buduj(c,D));new ResizeObserver(()=>{if(!raf)rysuj()}).observe(root);rysuj();
 return{start,ustaw,/** sam mebel, bez pustej ściany obok */zdjecie(){const L=Math.max(0,q.cx-st.w/2000*q.s-48),R=q.cx+st.w/2000*q.s,F=q.base,T=F-st.h/1000*q.s,y=Math.max(0,T-(c.t==='komoda'?.42:.12)*q.s);return B?.zdjecie(L,y,Math.min(q.w,R+48)-L,Math.min(q.h,F+34)-y)},opis(){for(const e of Object.values(us))e._opis()},wybierz(i){wybr=i;ruszaj()},wszystkie(o){otw.clear();if(o)moze.forEach(i=>otw.add(i));ruszaj()},/** otwiera tylko tę sekcję, resztę zamyka */otworz(i){moze=ruchome(buduj(c,D));otw.clear();if(moze.has(i))otw.add(i);ruszaj()},get plaska(){return!!plan},get otwarte(){return otw.size>0},get da(){return ruchome(buduj(c,D)).size>0},get otwarta(){return otw.size===1?[...otw][0]:-1}}}
