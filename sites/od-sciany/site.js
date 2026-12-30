import {rysunek} from './rysunek.js';
import {D} from './dane.js';
import {licz,liczbaN,kody,cm,zl,ile,opis,doAdresu,zAdresu,maKonf,naMm,wezId,sklad,ruchome,norm} from './mebel.js';import {POLA} from './pola.js';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],baza=document.body.dataset.baza||'';
const tyg=n=>ile(n,'tydzień','tygodnie','tygodni'),dni=n=>ile(n,'dzień','dni','dni');
const wpisz=(k,v,html)=>$$(`[data-b="${k}"]`).forEach(e=>html?e.innerHTML=v:e.textContent=v),esc=s=>String(s).replace(/[&<>"]/g,c=>'&#'+c.charCodeAt()+';');
const blad=(k,t)=>{const e=$(`[data-bl="${k}"]`);e.textContent=t||'';e.hidden=!t;const i=document.getElementById(e.id.replace(/-bl$/,''));if(t)i.setAttribute('aria-invalid','true');else i.removeAttribute('aria-invalid')};

// menu na telefonie: okno przeglądarki samo zamyka się klawiszem Escape i oddaje fokus
{const m=$('[data-menu]');$('[data-menu-b]').addEventListener('click',()=>m.showModal());m.addEventListener('click',e=>{if(e.target.closest('[data-menu-z]'))m.close();else if(e.target.closest('a'))setTimeout(()=>m.open&&m.close())})}
// szafa, komoda, regał: jeden obraz naraz
{const s=$('[data-slajdy]');s?.addEventListener('click',e=>{const b=e.target.closest('.wybor button');if(!b)return;$$('.wybor button',s).forEach((x,i)=>{const o=x===b;x.setAttribute('aria-pressed',o);for(const l of['.sl-o>*','.sl-p>*'])$$(l,s)[i].classList.toggle('ukr',!o)})})}

export function konfigurator(scena){
 const root=$('[data-scena]');root.dataset.baza=baza;
 const P=$('[data-panel]'),pop=new URLSearchParams(location.search);let c=zAdresu(location.search,D),wm=0,S,mowa=0,zap=0;
 // na wąskim ekranie przykład na start jest krótszy, żeby było go widać
 if(!location.search&&matchMedia('(max-width:760px)').matches)c=norm({...c,w:1800},D);
 const zly=i=>i.getAttribute('aria-invalid')==='true',NAZWA={w:'szerokości',h:'wysokości',g:'głębokości'},BIER={szafa:'Szafę',regal:'Regał',komoda:'Komodę'};
 const dr=$('[data-drzwi]'),pola=[$('#w'),$('#h'),$('#g')];
 function pokaz(typ){const b=licz(c,D),n=b.K.length,Z=D.typy[c.t],F=wezId(D.fronty,c.f),q=doAdresu(c);if(wm>=n)wm=n-1;
  wpisz('cena',zl(b.cena));wpisz('tyg',tyg(b.tyg));wpisz('dni',dni(b.dni));wpisz('szer',cm(c.w)+' cm');wpisz('wys',c.t==='komoda'?'Wysokość blatu':'Wysokość');wpisz('lico',c.t==='regal'?'Wykończenie':'Fronty');wpisz('fr',`${F.n}, ${F.rodzaj}`);$('[data-led]').hidden=c.t!=='komoda';$$('[data-wycena]').forEach(a=>a.href=`${baza}wycena/?${q}`);
  clearTimeout(mowa);mowa=setTimeout(()=>wpisz('mowa',`${opis(c,D)}. Cena orientacyjna ${zl(b.cena)}.`),900);
  // wpisana zła wartość zostaje z opisem błędu, dopóki ktoś jej nie poprawi
  for(const i of pola){const v=c[i.id];if(i!==document.activeElement&&(typ||!zly(i)||i._v!==v)){i.value=cm(v);blad(i.id)}i._v=v}
  for(const k of['t','f','o'])$$(`[name=${k}]`,P).forEach(i=>i.checked=i.value===c[k]);
  $('[data-uch]').hidden=!ruchome(b).size;wpisz('modn',n>1?`sekcja ${wm+1} z ${n}`:'');$$('.st',P).forEach(x=>x.hidden=n<2);
  $$('[data-wn]',P).forEach(l=>{const k=l.dataset.wn,i=$('input',l);l.hidden=!Z.moze.includes(k);i.checked=k===b.K[wm];$('span',l).textContent={p:c.t==='komoda'?'Drzwi':'Półki',o:c.t==='regal'?'Same półki':'Bez drzwi',d:'Drążek',s:'Szuflady',z:'Drzwi na dole'}[k]});
  S.opis();dr.textContent=S.otwarte?'Zamknij':'Otwórz';dr.hidden=S.plaska||!S.da}
 const sekcja=i=>{const n=liczbaN(c,D);wm=(i+n)%n;S.wybierz(wm);S.otworz(wm);pokaz()};
 S=scena(root,{c,zmiana:n=>{const typ=n.t!==c.t;c=n;pokaz(typ);clearTimeout(zap);zap=setTimeout(()=>history.replaceState(null,'','?'+doAdresu(c)),250)},
  // dotknięcie sekcji otwiera ją i podpowiada, co można w niej zmienić; drugie zamyka
  modul:i=>{if(S.otwarta===i){S.wszystkie(false);pokaz()}else sekcja(i)}});
 // link z wartością, której nie robimy
 $('[data-linkuwaga]').hidden=!['t','w','h','g','f'].some(k=>pop.has(k)&&pop.get(k)!==String(c[k]));
 // pola z centymetrami: poprawne działa od razu, błąd staje pod polem
 for(const i of pola){const k=i.id,probuj=kon=>{const v=naMm(i.value),z=D.typy[c.t][k];if(v==null){if(kon||/[^\d.,\s]/.test(i.value))blad(k,'Wpisz liczbę w centymetrach');return}
   if(v<z[0]||v>z[1]){if(kon||v>z[1])blad(k,`${BIER[c.t]} robimy od ${cm(z[0])} do ${cm(z[1])} cm ${NAZWA[k]}`);return}blad(k);S.ustaw({[k]:v})};i._probuj=()=>probuj(true);
  i.addEventListener('input',()=>probuj(false));i.addEventListener('change',()=>probuj(true));i.addEventListener('blur',()=>{if(!zly(i))i.value=cm(c[k])});i.addEventListener('focus',()=>i.select());
  i.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();probuj(true);if(!zly(i))i.blur();return}const d={ArrowUp:10,ArrowDown:-10}[e.key];if(d){e.preventDefault();blad(k);S.ustaw({[k]:c[k]+d*(e.shiftKey?10:1)});i.value=cm(c[k])}})}
 dr.addEventListener('click',()=>{S.wybierz(-1);S.wszystkie(!S.otwarte);pokaz()});P.addEventListener('submit',e=>e.preventDefault());
 P.addEventListener('change',e=>{const i=e.target;if(i.name==='t'){wm=0;S.wybierz(-1);S.wszystkie(false);S.ustaw({t:i.value,h:'',g:'',u:'',n:0,d:''})}else if(i.name==='f')S.ustaw({f:i.value,d:'',k:'jasny'});else if(i.name==='o')S.ustaw({o:i.value});else if(i.name==='wn'){const K=kody(c,D);K[wm]=i.value;S.ustaw({u:K.join('')});S.wybierz(wm);S.otworz(wm);pokaz()}});
 P.addEventListener('click',e=>{const b=e.target.closest('button');if(b?.dataset.kr){const k=b.dataset.kr;blad(k);S.ustaw({[k]:c[k]+ +b.dataset.d})}if(b?.dataset.m)sekcja(wm+ +b.dataset.m)});
 // z błędnym wymiarem nie da się przejść do zapytania: pokazujemy pole z błędem
 for(const a of $$('[data-wycena]'))a.addEventListener('click',e=>{pola.forEach(i=>i._probuj());const z=pola.find(zly);if(!z){try{sessionStorage.setItem('mebel',JSON.stringify([doAdresu(c),S.zdjecie()]))}catch{}return}e.preventDefault();a.closest('dialog')?.close();z.focus()});
 $('[data-link]').addEventListener('click',async()=>{const u=location.origin+location.pathname+'?'+doAdresu(c),o=$('[data-linkok]');try{await navigator.clipboard.writeText(u);o.textContent='Link skopiowany'}catch{o.textContent='Skopiuj adres z paska przeglądarki'}setTimeout(()=>o.textContent='',5000)});
 pokaz();S.start()}

// kontakt
/** obraz z konfiguratora, jeśli dotyczy tego samego mebla; z cudzego linku zostaje rysunek */
const zdjecie=a=>{try{const[b,u]=JSON.parse(sessionStorage.getItem('mebel'));return a===b&&/^data:image\/webp;base64,[\w+/=]+$/.test(u)&&`<img src="${u}" alt="Zaprojektowany mebel">`}catch{}};
{const f=$('[data-form]');if(f){let mebel=[];
 if(maKonf(location.search)){const c=zAdresu(location.search,D),b=licz(c,D),sk=sklad(c,D);$('h1').textContent='Wyślij do wyceny';$('[data-wst]').textContent='Projekt dołączymy do zapytania. Oddzwonimy w ciągu dwóch dni roboczych i umówimy pomiar.';$('[data-num]').hidden=true;$('[data-jest]').hidden=false;$('[data-konf]').href=`${baza}konfigurator/?${doAdresu(c)}`;
  wpisz('opis',opis(c,D));wpisz('cena',zl(b.cena));wpisz('front',zdjecie(doAdresu(c))||rysunek(c,D),true);wpisz('sklad',sk.map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join(''),true);$$('[data-wycena]').forEach(a=>a.href=location.href);mebel=[['Mebel',opis(c,D)],...sk,['Cena orientacyjna',zl(b.cena)]]}
 const P=['imie','tel','msc'],spr=k=>{const t=POLA[k](f.elements[k].value.trim().replace(/\s+/g,' '));blad(k,t);return!t};let raz=false;
 f.addEventListener('focusout',e=>{const k=e.target.name;if(P.includes(k)&&(raz||e.target.value))spr(k)});f.addEventListener('input',e=>{if(e.target.getAttribute('aria-invalid')==='true')spr(e.target.name)});
 f.addEventListener('submit',e=>{e.preventDefault();raz=true;const zle=P.filter(k=>!spr(k));if(zle.length)return f.elements[zle[0]].focus();
  // migawka: potwierdzenie pokazuje to, co było w chwili wysłania
  const v=k=>f.elements[k].value.trim(),d=[...mebel,['Kontakt',`${v('imie')}, ${v('tel')}`],['Miejscowość',v('msc')]];if(v('uwagi'))d.push(['Wiadomość',v('uwagi')]);
  $('[data-okd]').innerHTML=d.map(([a,b])=>`<div><dt>${a}</dt><dd>${esc(b)}</dd></div>`).join('');f.hidden=$('[data-jest]').hidden=true;$('[data-ok]').hidden=false;document.body.classList.add('wyslane');$('[data-ok]').focus();scrollTo({top:0})});
 $('[data-wyslij]').disabled=false}}
