import {rysunek} from './rysunek.js';
import {D} from './dane.js';
import {norm,licz,liczbaN,kody,cm,zl,ile,opis,doAdresu,zAdresu,maKonf,naMm,naScianie,scianaZ,zakresSciany,wezId,sklad,powod,ruchome} from './mebel.js';import {POLA} from './pola.js';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],baza=document.body.dataset.baza||'';
const tyg=n=>ile(n,'tydzień','tygodnie','tygodni'),dni=n=>ile(n,'dzień','dni','dni'),termin=b=>`${tyg(b.tyg)} od pomiaru, montaż ${dni(b.dni)}`;
const wpisz=(k,v,html)=>$$(`[data-b="${k}"]`).forEach(e=>html?e.innerHTML=v:e.textContent=v),esc=s=>String(s).replace(/[&<>"]/g,c=>'&#'+c.charCodeAt()+';');
const blad=(k,t)=>{const e=$(`[data-bl="${k}"]`);if(!e)return;e.textContent=t||'';e.hidden=!t;const i=document.getElementById(e.id.replace(/-bl$/,''))||$(`[name="${k}"]`);if(i.tagName==='FIELDSET')return;if(t)i.setAttribute('aria-invalid','true');else i.removeAttribute('aria-invalid')};
/** pole ma szerokość wpisanej liczby, więc liczba stoi na środku linii */
const dopasuj=i=>i.style.setProperty('--zn',Math.max(2,i.value.length));
const LICZBA='Wpisz liczbę w centymetrach, na przykład 320';

// menu na telefonie: okno przeglądarki samo zamyka się klawiszem Escape i oddaje fokus
{const m=$('[data-menu]');$('[data-menu-b]').addEventListener('click',()=>m.showModal());m.addEventListener('click',e=>{if(e.target.closest('[data-menu-z]'))m.close();else if(e.target.closest('a'))setTimeout(()=>m.open&&m.close())})}
// pierwszy ekran: linia wymiarowa jest polem, jej długość to szerokość ściany
{const f=$('[data-linia]');if(f){const i=$('input',f),[a,b]=zakresSciany(D),spr=()=>{const v=naMm(i.value);return v==null?LICZBA:v<a?`Podaj co najmniej ${cm(a)} cm`:v>b?`Robimy meble do ${cm(b)} cm szerokości`:''};
 const stan=()=>{const v=naMm(i.value);dopasuj(i);f.classList.toggle('pelna',!!i.value.trim());if(v!=null)f.style.setProperty('--t',Math.min(1,Math.max(0,(v-a)/(b-a))));else f.style.removeProperty('--t')};
 i.addEventListener('input',()=>{stan();if(i.getAttribute('aria-invalid')==='true'||/[^\d.,\s]/.test(i.value)||naMm(i.value)>b)blad('cm',i.value.trim()?spr():'')});i.addEventListener('blur',()=>{if(!i.value.trim())blad('cm')});f.addEventListener('click',e=>{if(!e.target.closest('button'))i.focus()});
 f.addEventListener('submit',e=>{e.preventDefault();const t=spr();blad('cm',t);if(t)return i.focus();location.href=`konfigurator/?cm=${i.value.trim()}`});
 addEventListener('pageshow',stan);stan()}}
// komoda, szafa, regał: jedno zdjęcie naraz
{const s=$('[data-slajdy]');s?.addEventListener('click',e=>{const b=e.target.closest('.tab');if(!b)return;$$('.tab',s).forEach((x,i)=>{const o=x===b;x.setAttribute('aria-pressed',o);for(const l of['.sl-o>div','.sl-p>div'])$$(l,s)[i].classList.toggle('ukr',!o)})})}
// materiały: ta sama komoda w wybranym wykończeniu
{const s=$('[data-materialy]');s?.addEventListener('change',e=>{$('[data-probki]').href=`../wycena/?probki=${e.target.value}`;const n=$$('[name=mt]',s).indexOf(e.target);for(const l of['.mt-g picture','.mt-l>div'])$$(l,s).forEach((x,i)=>x.classList.toggle('ukr',i!==n))})}

export function konfigurator(scena){
 const root=$('[data-scena]');root.dataset.baza=baza;
 const P=$('[data-panel]'),pop=new URLSearchParams(location.search);let c=zAdresu(location.search,D),wm=0,S,mowa=0,zap=0,czemu='';
 // na wąskim ekranie przykład na start jest krótszy, żeby było go widać
 if(!location.search&&matchMedia('(max-width:760px)').matches)c=norm({...c,w:1800},D);
 let sciana=scianaZ(location.search,c,D);const adres=()=>doAdresu(c)+(sciana===c.w?'':'&s='+sciana),zly=i=>i.getAttribute('aria-invalid')==='true';
 const TYT={komoda:'Komoda na wymiar',szafa:'Szafa na wymiar',regal:'Regał na wymiar'},NAZWA={w:'szerokości',h:'wysokości',g:'głębokości'},BIER={szafa:'Szafę',regal:'Regał',komoda:'Komodę'};
 const dr=$('[data-drzwi]',P),drT=()=>{dr.textContent=S.otwarte?'Zamknij':'Pokaż wnętrze';dr.disabled=!S.da;dr.hidden=S.plaska},pola=[$('#w'),$('#h'),$('#g')];
 function pokaz(typ){const b=licz(c,D),n=b.K.length,Z=D.typy[c.t],q=adres(),na=$('[data-sciana]'),nie=Object.values(D.typy).filter(x=>sciana<x.w[0]),uw=[nie.length?`Na ścianę ${cm(sciana)} cm robimy tylko regał. ${nie.map((x,i)=>i?x.n.toLowerCase():x.n).join(' i ')} mają co najmniej ${cm(nie[0].w[0])} cm.`:sciana===c.w?'':naScianie(sciana,c.t,D).uwaga,czemu].filter(Boolean).join(' ');na.textContent=uw;na.hidden=!uw;
  $$('[name=t]',P).forEach(i=>i.disabled=nie.includes(D.typy[i.value]));P.classList.toggle('regal',c.t==='regal');$('#z-fronty span').textContent=c.t==='regal'?'Wykończenie':'Fronty';{const u=$('#z-uchwyty'),brak=!ruchome(b).size;u.hidden=brak;if(brak&&u.getAttribute('aria-selected')==='true')idz($('#z-mebel'))}
  if(wm>=n)wm=n-1;
  wpisz('cena',zl(b.cena));wpisz('tyg',tyg(b.tyg));wpisz('dni',dni(b.dni));wpisz('tytul',TYT[c.t]);wpisz('wys',c.t==='komoda'?'Wysokość blatu':'Wysokość');$$('[data-wycena]').forEach(a=>a.href=`${baza}wycena/?${q}`);
  clearTimeout(mowa);mowa=setTimeout(()=>wpisz('mowa',`${opis(c,D)}. Cena ${zl(b.cena)}, ${termin(b)}.`),900);
  // wpisana zła wartość zostaje z opisem błędu, dopóki ktoś jej nie poprawi
  for(const i of pola){const v=c[i.dataset.wym];if(i!==document.activeElement&&(typ||!zly(i)||i._v!==v)){i.value=cm(v);blad(i.dataset.wym)}i._v=v}
  for(const k of['t','f','o'])$$(`[name=${k}]`,P).forEach(i=>i.checked=i.value===c[k]);
  pola.forEach(dopasuj);
  wpisz('modn',`Moduł ${wm+1} z ${n}`);wpisz('modl',`Wnętrze modułu ${wm+1}`);$$('.st',P).forEach(x=>x.hidden=n<2);
  $$('[data-wn]',P).forEach(l=>{const k=l.dataset.wn,i=$('input',l);l.hidden=!Z.moze.includes(k);i.checked=k===b.K[wm];$('span',l).textContent={p:c.t==='komoda'?'Drzwi':'Półki',o:c.t==='regal'?'Same półki':'Otwarte półki',d:'Drążek',s:'Szuflady',z:'Drzwi na dole'}[k]});
  S.wybierz(wm);S.opis();drT()}
 S=scena(root,{c,zmiana:n=>{const typ=n.t!==c.t,p=powod(c,n,D);czemu=typ?'':p||(n.u!==c.u&&n.w===c.w?'':czemu);if(!typ&&n.w!==c.w)sciana=n.w;c=n;pokaz(typ);clearTimeout(zap);zap=setTimeout(()=>history.replaceState(null,'','?'+adres()),250)},modul:i=>{wm=i;pokaz()}});
 // link z wartością, której nie robimy
 if(['w','h','g'].some(k=>pop.has(k)&&+pop.get(k)!==c[k])||pop.has('cm')&&naMm(pop.get('cm'))!==sciana||['t','f'].some(k=>pop.has(k)&&pop.get(k)!==c[k])){const u=$('[data-linkuwaga]');u.textContent='Link zawierał nieprawidłowe wartości. Ustawiliśmy najbliższe możliwe.';u.hidden=false}
 // pola z centymetrami: poprawne działa od razu, błąd staje pod polem
 for(const i of pola){const k=i.dataset.wym,probuj=kon=>{const v=naMm(i.value),z=D.typy[c.t][k];if(v==null){if(kon||/[^\d.,\s]/.test(i.value))blad(k,LICZBA);return}
   if(v<z[0]||v>z[1]){if(kon||v>z[1])blad(k,`${BIER[c.t]} robimy od ${cm(z[0])} do ${cm(z[1])} cm ${NAZWA[k]}`);return}blad(k);S.ustaw({[k]:v})},zle=()=>zly(i);i._probuj=()=>probuj(true);
  i.addEventListener('input',()=>{dopasuj(i);probuj(false)});i.addEventListener('change',()=>probuj(true));i.addEventListener('blur',()=>{if(!zle()){i.value=cm(c[k]);dopasuj(i)}});i.addEventListener('focus',()=>i.select());
  i.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();probuj(true);if(!zle())i.blur();return}const d={ArrowUp:10,ArrowDown:-10}[e.key];if(d){e.preventDefault();blad(k);S.ustaw({[k]:c[k]+d*(e.shiftKey?10:1)});i.value=cm(c[k]);dopasuj(i)}})}
 const Z=$$('[role=tab]',P);function idz(z,f){for(const x of $$('[role=tab]',P)){const o=x===z;x.setAttribute('aria-selected',o);x.tabIndex=o?0:-1;document.getElementById(x.getAttribute('aria-controls')).hidden=!o}root.dataset.zak=z.id.slice(2);if(f)z.focus();S.ruszaj()};
 for(const z of Z){z.addEventListener('click',()=>idz(z));z.addEventListener('keydown',e=>{const Z=$$('[role=tab]:not([hidden])',P),i=Z.indexOf(z),n={ArrowRight:i+1,ArrowLeft:i-1,Home:0,End:Z.length-1}[e.key];if(n!=null){e.preventDefault();idz(Z.at(n%Z.length),true)}})}
 dr.addEventListener('click',()=>{S.wszystkie(!S.otwarte);drT()});P.addEventListener('submit',e=>e.preventDefault());
 P.addEventListener('change',e=>{const i=e.target;if(i.name==='t'){wm=0;S.wszystkie(false);S.ustaw({t:i.value,w:naScianie(sciana,i.value,D).w,h:'',g:'',u:''})}else if(i.name==='f')S.ustaw({f:i.value,d:'',k:'jasny'});else if(i.name==='o')S.ustaw({o:i.value});else if(i.name==='wn'){const K=kody(c,D);K[wm]=i.value;S.ustaw({u:K.join('')});S.otworz(wm);drT()}});
 P.addEventListener('click',e=>{const b=e.target.closest('button');if(b?.dataset.kr){const k=b.dataset.kr;blad(k);S.ustaw({[k]:c[k]+ +b.dataset.d})}if(b?.dataset.m){const n=liczbaN(c,D);wm=(wm+ +b.dataset.m+n)%n;pokaz()}});
 // z błędnym wymiarem nie da się przejść do zapytania: pokazujemy pole z błędem
 for(const a of $$('[data-wycena]'))a.addEventListener('click',e=>{pola.forEach(i=>i._probuj());const z=pola.find(zly);if(!z)return;e.preventDefault();a.closest('dialog')?.close();if(z.id!=='w')idz($('#z-wymiary'));z.focus()});
 $('[data-link]').addEventListener('click',async()=>{const u=location.origin+location.pathname+'?'+adres(),o=$('[data-linkok]');try{await navigator.clipboard.writeText(u);o.textContent='Link skopiowany'}catch{o.textContent='Skopiuj adres z paska przeglądarki'}setTimeout(()=>o.textContent='',5000)});
 pokaz();S.start()}

// kontakt
{const f=$('[data-form]');if(f){const q=new URLSearchParams(location.search),prob=q.has('probki');let mebel=null;const wybrane=()=>$$('[name=probka]:checked',f).map(i=>wezId(D.fronty,i.value).n),licznik=()=>{$('[data-ilep]').textContent=`Wybrano ${wybrane().length} z 3`};
 if(maKonf(location.search)){const c=zAdresu(location.search,D),b=licz(c,D);$('h1').textContent='Wyślij do wyceny';$('[data-wst]').textContent='Projekt mebla dołączymy do formularza. Odpowiadamy w ciągu dwóch dni roboczych.';$('[data-num]').hidden=$('[data-bezk]').hidden=true;$('[data-jest]').hidden=false;const s=scianaZ(location.search,c,D);$('[data-konf]').href=`${baza}konfigurator/?${doAdresu(c)}${s===c.w?'':'&s='+s}`;
  wpisz('opis',opis(c,D));wpisz('cena',zl(b.cena));wpisz('termin','z montażem, '+tyg(b.tyg)+' od pomiaru');wpisz('front',rysunek(c,D),true);const sk=sklad(c,D);wpisz('sklad',sk.map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join(''),true);$$('[data-wycena]').forEach(a=>a.href=location.href);mebel=[['Mebel',opis(c,D)],...sk,['Cena z montażem',zl(b.cena)],['Termin',termin(b)]];if(s!==c.w){mebel.unshift(['Szerokość ściany',cm(s)+' cm']);wpisz('sciana',`Szerokość ściany: ${cm(s)} cm`)}}
 else if(q.get('firma')==='1'){$('h1').textContent='Meble dla firm';$('[data-wst]').textContent='Napisz, jakich mebli potrzebujesz i ile sztuk. Odpowiadamy w ciągu dwóch dni roboczych.';$('label[for=f-msc]').textContent='Miejscowość obiektu';$('[data-bezk]').hidden=true;$('[data-ile]').hidden=false}
 else if(prob){$('h1').textContent='Zamów próbki';$('[data-wst]').textContent='Wybierz trzy próbki, wyślemy je bezpłatnie. O adres zapytamy przez telefon.';$('[data-bezk]').hidden=true;const fs=$('[data-pr]');fs.hidden=false;const w=$(`[value="${wezId(D.fronty,q.get('probki'))?.id}"]`,fs);if(w)w.checked=true;licznik();$('label[for=f-msc]').textContent='Miejscowość';$('[data-zg]').textContent='wysyłki próbek';$('[data-wyslij]').textContent='Zamów próbki'}
 const T={...POLA,ile:v=>/^\d{1,4}$/.test(v)&&+v>=10?'':'Wpisz liczbę sztuk, co najmniej 10.',ws:v=>{const m=naMm(v);return!v?'':m==null?LICZBA+'.':m<600||m>6000?'Robimy meble od 60 do 600 cm szerokości.':''}};
 const spr=k=>{const i=k==='probki'?$('[data-pr]'):f.elements[k];if(i.closest('[hidden]'))return true;const t=k==='probki'?(wybrane().length===3?'':`Wybierz trzy próbki. Teraz ${wybrane().length===1?'jest':'są'} ${wybrane().length}.`.replace('Teraz są 0.','').replace(/są ([5-8])/,'jest $1').trim()):k==='zgoda'?(i.checked?'':'Zaznacz zgodę na kontakt.'):T[k](i.value.trim().replace(/\s+/g,' '));blad(k,t);return!t},P=['probki','imie','tel','mail','msc','ile','ws','zgoda'];let raz=false;
 f.addEventListener('focusout',e=>{const k=e.target.name;if(P.includes(k)&&k!=='zgoda'&&(raz||e.target.value))spr(k)});f.addEventListener('change',e=>{if(e.target.name==='zgoda'&&raz)spr('zgoda');if(e.target.name==='probka'){licznik();if(raz)spr('probki')}});f.addEventListener('input',e=>{if(e.target.getAttribute('aria-invalid')==='true')spr(e.target.name)});
 f.addEventListener('submit',e=>{e.preventDefault();raz=true;const zle=P.filter(k=>!spr(k));if(zle.length)return(zle[0]==='probki'?$('[data-pr] input'):f.elements[zle[0]]).focus();
  // migawka: potwierdzenie pokazuje to, co było w chwili wysłania
  const v=k=>f.elements[k].value.trim(),d=[...(mebel||[]),['Kontakt',`${v('imie')}, ${v('tel')}`],['Miejscowość',v('msc')]];if(v('ws')&&!$('[data-bezk]').hidden)d.unshift(['Szerokość ściany',v('ws')+' cm']);if(!$('[data-ile]').hidden)d.unshift(['Liczba sztuk',v('ile')]);if(prob)d.unshift(['Próbki',wybrane().join(', ')]);if(v('uwagi'))d.push(['Wiadomość',v('uwagi')]);
  $('[data-okt]').textContent='Odpowiemy w ciągu dwóch dni roboczych.';$('[data-okd]').innerHTML=d.map(([a,b])=>`<div><dt>${a}</dt><dd>${esc(b)}</dd></div>`).join('');f.hidden=$('[data-jest]').hidden=true;$('[data-ok]').hidden=false;document.body.classList.add('wyslane');$('[data-ok]').focus();scrollTo({top:0})});
 $('[data-wyslij]').disabled=false}}
