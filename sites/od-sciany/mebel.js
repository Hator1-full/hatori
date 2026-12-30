// Serce strony: z wymiarów robi listę prawdziwych części. Z tej samej listy powstaje obraz, rysunek, cena i wydruk.
// Wszystko w milimetrach. x od lewej, y od podłogi, z = 0 to lico frontu, ściana jest na z = -g.
const T=18,BL=30,COK=80,SZP=2,WISI=220;
export const cm=mm=>(Math.round(mm)/10).toString().replace('.',',');
export const zl=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+$)/g,'\u00a0')+'\u00a0zł';
export const ile=(n,a,b,c)=>`${n}\u00a0${n===1?a:n%10>1&&n%10<5&&(n%100<12||n%100>14)?b:c}`;
const z10=n=>Math.round(n/10)*10,ogr=(v,a,b)=>Math.min(b,Math.max(a,v));
export const wezId=(l,id)=>l.find(x=>x.id===id);

/** z dowolnych danych (adres strony, formularz) robi poprawną konfigurację */
export function norm(q,D){
 const t=D.typy[q.t]?q.t:'komoda',P=D.typy[t],num=(v,[a,b],d)=>{const n=Math.round(+v);return v!==''&&v!=null&&Number.isFinite(n)?ogr(n,a,b):d};
 const c={t,w:num(q.w,P.w,P.def[0]),h:num(q.h,P.h,P.def[1]),g:num(q.g,P.g,P.def[2]),n:0,u:'',d:'',
  f:wezId(D.fronty,q.f)?q.f:P.front,k:wezId(D.korpusy,q.k)?q.k:'jasny',o:wezId(D.uchwyty,q.o)?q.o:'brak'};
 // regał może mieć drzwi w innym wykończeniu niż reszta
 if(t==='regal'&&q.d!==c.f&&wezId(D.fronty,q.d))c.d=q.d;
 const [a,b]=zakresN(c,D),n=Math.round(+q.n)||0;c.n=n?ogr(n,a,b):0;
 c.u=[...String(q.u||'')].slice(0,16).map((x,i)=>P.moze.includes(x)?x:P.wzor[i%P.wzor.length]).join('');
 return c}
/** ile miejsca zostaje na korpusy i gdzie się zaczynają */
const swiatlo=c=>c.t==='szafa'?[BL,c.w-BL]:c.t==='komoda'?[T,c.w-T]:[0,c.w];
export function zakresN(c,D){const [a,b]=swiatlo(c),m=D.typy[c.t].mod;return[Math.ceil((b-a)/m[2]),Math.max(1,Math.floor((b-a)/m[0]))]}
export const liczbaN=(c,D)=>{const [a,b]=zakresN(c,D),[p,q]=swiatlo(c);return ogr(c.n||Math.ceil((q-p)/D.typy[c.t].mod[1]),a,b)};
/** podział: granice korpusów w całych milimetrach, reszta rozłożona po jednym */
export function granice(c,D){const [a,b]=swiatlo(c),n=liczbaN(c,D),s=b-a,q=Math.floor(s/n),r=s-q*n,X=[a];for(let i=0;i<n;i++)X.push(X[i]+q+(i<r?1:0));return X}
export const kody=(c,D,n=liczbaN(c,D))=>{const P=D.typy[c.t];return Array.from({length:n},(_,i)=>c.u[i]||!c.u&&P.wzor[i]||P.nowy)};

/** Buduje mebel. X i kody można podać z zewnątrz, wtedy działa też w połowie ruchu. */
export function buduj(c,D,X=granice(c,D),K=kody(c,D,X.length-1)){
 const cz=[],ok={},uw=[],R=D.plyta,{t,w:W,h:H,g:G}=c;let korp=0,szuf=0,m=0;
 const okucie=(k,n)=>{ok[k]=(ok[k]||0)+n},uwaga=s=>uw.includes(s)||uw.push(s);
 // płyta: wymiar w bryle (dx,dy,dz), n nazwa, mat, okl = [ile długich, ile krótkich krawędzi]
 const p=(n,mat,x,y,z,dx,dy,dz,okl=[1,0],e={})=>{const q={n,mat,x,y,z,dx,dy,dz,okl,m,...e};cz.push(q);return q};
 const uch=c.o,lico=c.d?'drzwi':'front';
 const drzwi=(x0,x1,y0,y1,gdzie)=>{const wm=x1-x0,nd=Math.max(1,Math.ceil(wm/R.drzwi_max-1e-6)),s=wm/nd;
  for(let j=0;j<nd;j++){const prawy=nd>1?j%2===1:m===X.length-2&&m>0,x=x0+j*s+2,dx=s-4,y=y0+2,dy=y1-y0-4;
   const id=`d${m}${gdzie}${j}${nd}`,o={rola:'front',os:prawy?x+dx:x,kier:prawy?-1:1,id};
   p('Drzwi',lico,x,y,-T,dx,dy,T,[2,2],o);okucie('zawias',dy<=900?2:dy<=1600?3:dy<=2000?4:5);okucie('uchwyt',1);
   const hx=prawy?x:x+dx,k=prawy?1:-1,hy=gdzie==='g'?y+90:gdzie==='n'?y+dy-90:t==='komoda'?y+dy-90:ogr(1050,y+120,y+dy-120),r={...o,rola:'uchwyt',id:id+'u'};
   if(uch==='listwa')p('','metal',hx-(prawy?2:14),hy-90,-6,16,180,12,[0,0],r);
   if(uch==='reling'){p('','metal',hx+k*42-6,hy-110,26,12,220,12,[0,0],r);for(const q of[-80,80])p('','metal',hx+k*42-5,hy+q-5,0,10,10,28,[0,0],r)}
   if(uch==='galka')p('','metal',hx+k*42-14,hy-14,4,28,28,22,[0,0],{...r,kolo:1})}
  if(wm/nd>R.drzwi_max+.01)uwaga('blad')};
 const czoloSzuflady=(x0,x1,y0,y1)=>{const nk=x1-x0-2*T>R.szuflada_max?2:1,s=(x1-x0)/nk;for(let j=0;j<nk;j++){const x=x0+j*s+2,dx=s-4,y=y0+2,dy=y1-y0-4,o={rola:'szuflada',id:`s${m}${Math.round(y0)}${j}${nk}`};
   p('Front szuflady',lico,x,y,-T,dx,dy,T,[2,2],o);okucie('uchwyt',1);szuf++;okucie('prowadnica',1);
   if(uch==='listwa')p('','metal',x+dx/2-90,y+dy-10,-6,180,12,12,[0,0],o);if(uch==='reling'){p('','metal',x+dx/2-110,y+dy-46,26,220,12,12,[0,0],o);for(const q of[-80,80])p('','metal',x+dx/2+q-5,y+dy-45,0,10,10,28,[0,0],o)}if(uch==='galka')p('','metal',x+dx/2-14,y+dy-56,4,28,28,22,[0,0],{...o,kolo:1})}
  if(nk>1)uwaga(`Szuflady mają najwyżej ${cm(R.szuflada_max)} cm szerokości. W szerszym module są dwie obok siebie.`)};
 // skrzynia: dwa boki, dwa wieńce, plecy; zwraca wnętrze
 const korpus=(x0,x1,y0,y1,zp,mat)=>{const g=G+zp,z=-G,iw=x1-x0-2*T;korp++;
  p('Bok korpusu',mat,x0,y0,z,T,y1-y0,g);p('Bok korpusu',mat,x1-T,y0,z,T,y1-y0,g);
  p('Wieniec',mat,x0+T,y0,z,iw,T,g);p('Wieniec',mat,x0+T,y1-T,z,iw,T,g);
  p('Plecy',mat==='front'?'plecyf':'hdf',x0+2,y0+2,z,x1-x0-4,y1-y0-4,R.hdf,[0,0],{rola:'plecy'});
  return{x:x0+T,iw,y:y0+T,hi:y1-y0-2*T,mat,g:g-R.hdf-17}};
 const pion=(k,y,h,n='Podpora')=>p(n,k.mat,k.x+k.iw/2-T/2,y,-G+R.hdf,T,h,k.g);
 const polka=(k,y,ruchoma=true)=>{p('Półka',k.mat,k.x+1,y,-G+R.hdf,k.iw-2,T,k.g,[1,0],{rola:'polka'});if(ruchoma)okucie('podporka',k.iw>R.polka_max?6:4)};
 const polki=(k,y0,h,odst)=>{const n=Math.max(1,Math.round(h/odst)-1),s=(h-n*T)/(n+1);for(let i=1;i<=n;i++)polka(k,y0+i*s+(i-1)*T);
  if(k.iw>R.polka_max){for(let i=0;i<=n;i++)pion(k,y0+i*(s+T),s);uwaga(`Półki dłuższe niż ${cm(R.polka_max)} cm mają podporę na środku, żeby się nie uginały.`)}return[n,s]};
 const drazek=(k,y)=>{if(G<R.wieszak){for(let i=0;i<Math.max(1,Math.round(k.iw/420));i++){const n=Math.max(1,Math.round(k.iw/420));p('','chrom',k.x+k.iw*(i+.5)/n-8,y,-G+60,16,16,G-120,[0,0],{rola:'okucie'})}okucie('wysuwany',Math.max(1,Math.round(k.iw/420)));uwaga(`Przy głębokości ${cm(G)} cm ubrania wiszą na drążkach wysuwanych do przodu.`)}
  else{p('','chrom',k.x,y,-G/2-10,k.iw,24,14,[0,0],{rola:'okucie'});okucie('drazek',k.iw/1000);if(k.iw>R.polka_max){p('','chrom',k.x+k.iw/2-5,y+20,-G/2-8,10,46,10,[0,0],{rola:'okucie'})}}};
 const nizsze=(x0,x1,y0,y1,k)=>{ // wnętrze modułu szafy
  const q=korpus(x0,x1,y0,y1,-T-SZP,k==='o'?'front':'korpus');
  if(k==='d'){const y=q.y+q.hi-330;polka(q,y,false);if(q.iw>R.polka_max){pion(q,y+T,330-T);uwaga(`Półki dłuższe niż ${cm(R.polka_max)} cm mają podporę na środku, żeby się nie uginały.`)}drazek(q,y-62);q.rzeczy=['ubrania',y-62]}
  if(k==='p'||k==='o'){const[n,s]=polki(q,q.y,q.hi,k==='o'?430:390);q.rzeczy=['polki',n,s]}
  if(k==='s'){const hs=190,nk=q.iw>R.szuflada_max?2:1;for(let i=0;i<3;i++)for(let j=0;j<nk;j++){const s=(q.iw-(nk-1)*T)/nk;p('Front szuflady',q.mat,q.x+j*(s+T)+3,q.y+i*hs+3,-T-SZP-40,s-6,hs-6,T,[2,2],{rola:'wszuflada'});szuf++;okucie('prowadnica',1)}
   if(nk>1){pion(q,q.y,3*hs,'Przegroda');uwaga(`Szuflady mają najwyżej ${cm(R.szuflada_max)} cm szerokości. W szerszym module są dwie obok siebie.`)}
   polka(q,q.y+3*hs,false);const y=q.y+3*hs+T,h=q.y+q.hi-y;if(h>1150){const yy=q.y+q.hi-330;polka(q,yy,false);if(q.iw>R.polka_max)pion(q,yy+T,330-T);drazek(q,yy-62);q.rzeczy=['koszule',yy-62,y]}else polki(q,y,h,390)}
  if(k!=='o')drzwi(x0,x1,y0,y1,'d');return q};
 const wn=[];
 if(t==='szafa'){const y0=COK,gora=H-BL,Hk=gora-y0,dziel=Hk>R.drzwi_h,y1=dziel?y0+2100:gora;
  for(m=0;m<K.length;m++){wn.push(nizsze(X[m],X[m+1],y0,y1,K[m]));if(dziel){korpus(X[m],X[m+1],y1,gora,-T-SZP,'korpus');drzwi(X[m],X[m+1],y1,gora,'g')}}
  if(dziel)uwaga(`Drzwi mają najwyżej ${cm(R.drzwi_h)} cm wysokości. Nad nimi jest nadstawka na rzadziej używane rzeczy.`);
  m=-1;for(const x of[0,W-BL])kawalki(H,R.dl).forEach(([a,d])=>p('Blenda boczna','front',x,a,-T,BL,d,T,[2,0]));
  kawalki(W-2*BL,R.dl).forEach(([a,d])=>{p('Blenda górna','front',BL+a,H-BL,-T,d,BL,T,[2,0]);p('Cokół','front',BL+a,0,-58,d,COK,T,[1,0])});
  uw.push(`Po bokach i u góry zostawiamy ${cm(BL)} cm na nierówności ścian. Szczelinę zakrywa blenda docinana na miejscu.`)}
 if(t==='regal'){const zp=K.some(k=>k!=='o')?-T-SZP:0,y0=60;
  for(m=0;m<K.length;m++){const x0=X[m],x1=X[m+1],k=K[m],q=korpus(x0,x1,y0,H,zp,'front');let y=q.y;
   if(k!=='o'&&q.hi>900){const h=k==='s'?600:680;polka(q,y0+h-T,false);if(k==='z'){drzwi(x0,x1,y0,y0+h,'n');if(q.iw>R.polka_max)pion(q,q.y,h-2*T)}else for(let i=0;i<3;i++)czoloSzuflady(x0,x1,y0+i*200,y0+(i+1)*200);y=y0+h}
   const[n,s]=polki(q,y,q.y+q.hi-y,340);q.rzeczy=['ksiazki',n,s,y];wn.push(q)}
  m=-1;kawalki(W-20,R.dl).forEach(([a,d])=>p('Cokół','front',10+a,0,zp-58,d,60,T,[1,0]));uw.push('Każdy moduł regału mocujemy do ściany w dwóch miejscach.')}
 if(t==='komoda'){const y0=WISI,y1=H-T;for(m=0;m<K.length;m++){const x0=X[m],x1=X[m+1],k=K[m],q=korpus(x0,x1,y0,y1,-T-SZP,k==='o'?'front':'korpus');
   if(k==='s'){const n=Math.max(1,Math.round((y1-y0)/300));for(let i=0;i<n;i++)czoloSzuflady(x0,x1,y0+(y1-y0)*i/n,y0+(y1-y0)*(i+1)/n)}else{const[n,s]=polki(q,q.y,q.hi,300);q.rzeczy=['polki',n,s];if(k==='p')drzwi(x0,x1,y0,y1,'k')}wn.push(q)}
  m=-1;kawalki(W,R.dl).forEach(([a,d])=>p('Blat','front',a,H-T,-G,d,T,G,[1,2]));for(const x of[0,W-T])p('Bok zewnętrzny','front',x,y0,-G,T,y1-y0,G);
  okucie('zawieszka',2*K.length);okucie('led',W/1000);uw.push(`Komoda wisi ${cm(WISI)} cm nad podłogą na stalowej szynie. Pod spodem jest taśma LED.`)}
 {const d=cz.find(q=>q.n==='Drzwi');if(d)uw.push(`Drzwi mają po ${cm(d.dx)} cm szerokości. Przy module szerszym niż ${cm(R.drzwi_max)} cm montujemy dwa skrzydła.`)}
 okucie('laczniki',Math.max(0,K.length-1));
 return{cz,ok,uw:uw.filter(s=>s!=='blad'),korp,szuf,X,K,wn,blad:uw.includes('blad')}}
function kawalki(L,max){const n=Math.max(1,Math.ceil(L/max)),s=L/n;return Array.from({length:n},(_,i)=>[i*s,s])}

const OKUCIA={zawias:['Zawias z cichym domykiem','szt.'],prowadnica:['Prowadnice szuflady, pełny wysuw','kpl.'],uchwyt:['','szt.'],drazek:['Drążek na wieszaki','m'],wysuwany:['Drążek wysuwany','szt.'],zawieszka:['Zawieszka na szynie','szt.'],led:['Taśma LED z zasilaczem','m'],podporka:['Podpórka półki','szt.'],laczniki:['Śruby łączące korpusy','kpl.']};
/** lista części, okucia, cena i termin */
export function licz(c,D){
 const b=buduj(c,D),S=D.stawki,F=wezId(D.fronty,c.f),Fd=wezId(D.fronty,c.d)||F,Ko=wezId(D.korpusy,c.k),U=wezId(D.uchwyty,c.o),r=D.plyta.rozkroj;
 const M=new Map();let pk=0,ph=0,pf=0,kf=0,ok=0,of=0;
 for(const q of b.cz){if(!q.n)continue;const plecy=q.rola==='plecy',[g,...d]=[q.dx,q.dy,q.dz].map(Math.round).sort((a,b)=>a-b),[kr,dl]=d,m2=kr*dl/1e6,ob=(q.okl[0]*dl+q.okl[1]*kr)/1000,fr=q.mat==='front'||q.mat==='drzwi',Fq=q.mat==='drzwi'?Fd:F;
  if(plecy)ph+=m2;else if(fr){pf+=m2;kf+=m2*Fq.cena*(q.rola==='front'||q.rola==='szuflada'?1:S.czesc);of+=ob}else{pk+=m2;ok+=ob}
  const mat=plecy?'HDF 3 mm':fr?Fq.rodzaj+' '+Fq.n.toLowerCase():(Ko.rodzaj||'laminat')+' '+Ko.n.toLowerCase(),k=[q.n,dl,kr,mat].join('|'),e=M.get(k);e?e.szt++:M.set(k,{n:q.n,dl,kr,gr:plecy?D.plyta.hdf:T,mat,szt:1,ob})}
 const poz=[['Korpusy i plecy',z10((pk*Ko.cena+ph*S.hdf)*r+ok*S.obrzeze)],['Fronty i części widoczne',z10(kf+of*S.obrzeze)]];
 const o=b.ok,cen={zawias:S.zawias,prowadnica:S.prowadnica,uchwyt:U.cena,drazek:S.drazek,wysuwany:S.wysuwany,zawieszka:S.zawieszka,led:S.led,podporka:S.podporka,laczniki:S.laczniki};
 poz.push(['Okucia',z10(Object.entries(o).reduce((s,[k,n])=>s+n*cen[k],0))]);
 const nf=b.cz.filter(q=>q.rola==='front'||q.rola==='szuflada').length;
 poz.push(['Praca w warsztacie',z10(b.korp*S.korpus+nf*S.front+b.szuf*S.szuflada)],['Transport i montaż',z10(S.dojazd+b.K.length*S.modul)]);
 const cena=poz.reduce((s,x)=>s+x[1],0),tyg=Math.max(F.tyg,Fd.tyg)+(b.korp>6)+(b.korp>12),dni=Math.max(1,Math.ceil(b.K.length/4));
 const okucia=Object.entries(o).filter(([,n])=>n>0).map(([k,n])=>({n:k==='uchwyt'?(c.o==='brak'?'Otwieranie na docisk':'Uchwyt: '+U.n.toLowerCase()):OKUCIA[k][0],ile:k==='drazek'||k==='led'?Math.ceil(n*10)/10:n,j:OKUCIA[k][1]}));
 const kol=['Bok korpusu','Wieniec','Plecy','Półka','Podpora','Przegroda','Drzwi','Front szuflady','Blenda boczna','Blenda górna','Cokół','Blat','Bok zewnętrzny'];
 const lista=[...M.values()].sort((a,b)=>kol.indexOf(a.n)-kol.indexOf(b.n)||b.dl-a.dl);
 return{...b,lista,okucia,poz,cena,tyg,dni,m2:{korpus:pk,hdf:ph,front:pf},ark:Math.ceil(pk*r/D.plyta.arkusz)+Math.ceil(pf*r/D.plyta.arkusz),sztuk:lista.reduce((s,x)=>s+x.szt,0)}}

export const doAdresu=c=>new URLSearchParams(Object.entries(c).filter(([,v])=>v!==''&&v!==0)).toString();
/** "312", "312,5" w centymetrach → milimetry; wszystko inne → null */
export const naMm=s=>/^\s*\d{1,4}([.,]\d)?\s*$/.test(s)?Math.round(parseFloat(s.replace(',','.'))*10):null;
/** ?w=3200 w milimetrach z konfiguratora albo ?cm=320 wprost z formularza na pierwszym ekranie */
export const zAdresu=(s,D)=>{const q=Object.fromEntries(new URLSearchParams(s));if(q.cm!=null&&q.w==null)q.w=naMm(q.cm)??'';
 // mebel nie może być szerszy od ściany: na bardzo wąską zostaje regał
 const v=q.s!=null?+q.s:q.cm!=null&&naMm(q.cm);if(v>=D.typy.regal.w[0]&&v<(D.typy[q.t]||D.typy.komoda).w[0]){q.t='regal';q.w=v}
 return norm(q,D)};
/** najwęższy i najszerszy mebel, jaki robimy: tyle może mieć ściana na pierwszym ekranie */
export const zakresSciany=D=>[Math.min(...Object.values(D.typy).map(t=>t.w[0])),Math.max(...Object.values(D.typy).map(t=>t.w[1]))];
/** szerokość ściany z adresu, gdy mebel jest węższy lub szerszy od niej; bez niej ściana = mebel */
export const scianaZ=(s,c,D)=>{const q=new URLSearchParams(s),[a,b]=zakresSciany(D),v=q.has('s')?+q.get('s'):q.has('cm')&&!q.has('w')?naMm(q.get('cm')):null;return Number.isInteger(v)&&v>=Math.max(a,c.w)&&v<=b?v:c.w};
export const maKonf=s=>/[?&](w|cm)=/.test(s);
/** komoda wisi, więc jej własna wysokość to blat minus prześwit pod spodem */
export const korpusH=c=>c.t==='komoda'?c.h-WISI:c.h;
export function opis(c,D){const F=wezId(D.fronty,c.f);return`${D.typy[c.t].n} ${cm(c.w)} × ${cm(korpusH(c))} × ${cm(c.g)} cm${c.t==='komoda'?`, blat ${cm(c.h)} cm nad podłogą`:''}, ${F.n.toLowerCase()} (${F.rodzaj})${c.d?`, drzwi: ${wezId(D.fronty,c.d).n.toLowerCase()} (${wezId(D.fronty,c.d).rodzaj})`:''}`}
/** co jest w kolejnych modułach, od lewej, i jakie są uchwyty; trafia do zapytania i potwierdzenia */
export function sklad(c,D){const b=buduj(c,D),N={komoda:{p:'szafka z drzwiami',s:'szuflady',o:'otwarte półki'},szafa:{d:'drążek',p:'półki',s:'szuflady i drążek',o:'otwarte półki'},regal:{o:'półki',z:'półki i drzwi na dole',s:'półki i szuflady na dole'}}[c.t];
 return[[b.K.length>1?'Moduły od lewej':'Wnętrze',b.K.map((k,i)=>(b.K.length>1?i+1+'. ':'')+N[k]).join(', ')],...(ruchome(b).size?[['Uchwyty',c.o==='brak'?'bez uchwytów, otwieranie na docisk':wezId(D.uchwyty,c.o).n.toLowerCase()]]:[])]}
/** moduły, w których naprawdę są drzwi albo wysuwane fronty */
export const ruchome=b=>new Set(b.cz.filter(q=>q.n&&(q.rola==='front'||q.rola==='szuflada')).map(q=>q.m));
/** dlaczego cena skoczyła: zmieniła się liczba modułów albo konstrukcja */
export function powod(a,c,D){if(a.t!==c.t)return'';const x=buduj(a,D),y=buduj(c,D),n=y.K.length,m=x.K.length,P=D.typy[c.t],r=[];
 if(n!==m)r.push(`${P.n} ma teraz ${ile(n,'moduł','moduły','modułów')} zamiast ${m}${n>m?`, bo jeden moduł ma do ${cm(P.mod[c.n?2:1])} cm szerokości. ${n-m>1?'W nowych':'W nowym'} są półki`:''}.`);
 const w=s=>s.replace(/\d+(,\d)?/g,''),S=x.uw.map(w);for(const s of y.uw)if(!/^Drzwi mają po/.test(s)&&!S.includes(w(s)))r.push(s);return r.join(' ')}
/** która szuflada wyjeżdża (najwyższa w każdym module, razem z uchwytem) i na ile milimetrów pozwala głębokość */
export function wysuw(b,c){const g={};for(const q of b.cz)if(q.rola==='szuflada'&&q.n&&(!g[q.m]||q.y>=g[q.m].y))g[q.m]=q.y===g[q.m]?.y?{y:q.y,id:[...g[q.m].id,q.id]}:{y:q.y,id:[q.id]};return{id:new Set(Object.values(g).flatMap(x=>x.id)),mm:Math.min(330,Math.round((c.g-60)*.8))}}
/** szerokość mebla na danej ścianie i jedno zdanie, gdy mebel jej nie zajmie */
export function naScianie(s,t,D){const[a,b]=D.typy[t].w,kogo={komoda:'komodę',szafa:'szafę',regal:'regał'}[t],w=ogr(s,a,b);return{w,uwaga:w===s?'':`Ściana ma ${cm(s)} cm, a ${kogo} robimy ${s>b?'do '+cm(b):'od '+cm(a)} cm.`}}
/** zamówienie seryjne: cena netto za sztukę bez pomiaru, z rabatem za liczbę */
export function seria(c,n,D){const L=licz(c,D),r=D.serie.filter(([a])=>n>=a).pop()?.[1]||0,szt=z10(L.cena/(1+D.vat/100)*(1-r/100));return{szt,r,razem:szt*n,ark:Math.ceil((L.m2.korpus+L.m2.front)*D.plyta.rozkroj*n/D.plyta.arkusz),tyg:L.tyg+3+Math.ceil(Math.max(0,n-10)/20),L}}
