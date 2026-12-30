import * as R from './rota.js';import * as B from './board.js';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],root=document.body.dataset.root,calm=matchMedia('(prefers-reduced-motion:reduce)'),phone=matchMedia('(max-width:900px)'),upcoming=()=>R.iso(R.nextMonday(),'-'),KEY='weekmend-rota';
const live=el=>$$('[disabled]',el).forEach(x=>x.disabled=false),setText=(el,t)=>{if(el)el.textContent=t},curl=t=>t.replace(/'/g,'’'),bubble=(c,t)=>{const p=document.createElement('p');p.className=c;p.textContent=curl(t);return p};

// ---------- a rota on the page ----------
/** Keeps one week, draws it and moves the shifts between rows (FLIP). */
function rota(scope,{st}){
  const host=$('[data-board]',scope),band=$('[data-say]',scope),form=$('[data-msg]',scope),past=[];let timer,wait,again,pick=null,day=0;
  const bad=()=>Object.fromEntries(R.warnings(api.st).flatMap(w=>w.ids.map(id=>[id,w.t])));
  /** Forgets everything unfinished: the running answer, its offers and the shift in hand. Every new state starts here. */
  const still=()=>{clearTimeout(timer);wait=again=pick=null};
  const draw=(week,o={})=>{
    const row=x=>x.closest('.rr')?.dataset.p,was=new Map($$('[data-s]',host).map(x=>[x.dataset.s,[x.getBoundingClientRect(),row(x)]])),f=document.activeElement,keep=host.contains(f)&&f.dataset.s;
    if(o.day!=null)day=o.day;else if(o.hot?.length||o.now?.length)day=+(o.hot?.[0]??o.now[0])[0];
    day=Math.min(day,R.data.kinds[week.kind].days-1);host.innerHTML=phone.matches?B.daily(week,{mon:R.monday(week),live:true,bad:bad(),...o,day}):B.board(week,{btn:true,mon:R.monday(week),me:form.who.value,bad:bad(),pick,...o});
    if(keep)$(`[data-s="${keep}"]`,host)?.focus({preventScroll:true});
    if(calm.matches)return;let n=0;
    for(const x of $$('[data-s]',host)){const a=was.get(x.dataset.s)||was.get(x.dataset.s.slice(0,-1)),b=x.getBoundingClientRect();if(!a?.[0].width||a[1]===row(x))continue;const dy=a[0].top-b.top,dx=a[0].left-b.left;
      x.style.zIndex=10;const k=x.animate([{transform:`translate(${dx}px,${dy}px)`},{transform:`translate(${dx*.4}px,${dy*.4}px) scale(1.03)`,offset:.5},{transform:'none'}],{duration:760,delay:140*n++,easing:'cubic-bezier(.6,0,.2,1)',fill:'backwards'});k.onfinish=()=>x.style.zIndex=''}
  };
  const say=(t,{read='',opts=[],undo=false,cancel=false}={})=>{
    if(!band)return;band.classList.remove('in');void band.offsetWidth;band.classList.add('in');setText($('[data-r]',band),read);setText($('[data-t]',band),t);const o=$('[data-o]',band);o.textContent='';
    const add=(l,f,c='')=>{const b=document.createElement('button');b.type='button';b.className='btn '+c;b.textContent=l;b.onclick=f;o.append(b)};
    opts.forEach(p=>add(p.label,()=>{if(!p.force&&!R.fine(api.st,p.moves))return renew();commit(R.apply(api.st,p.moves),p.say);log(null,p.label,p.say);say(p.say,{undo:true});draw(api.st,{now:p.moves.flatMap(m=>m.at?[m.id+'a',m.id+'b']:[m.id])})},'go'));if(undo&&past.length)add('Undo',api.undo);if(cancel)add('Cancel',()=>unpick());
  };
  // an offer on the screen is worked out again with the rules as they are now
  const renew=()=>{if(!again)return;const a=again(api.st);say(a.say,{opts:a.opts,undo:true})};
  const commit=n=>{still();past.push(api.st);if(past.length>60)past.shift();n.log=api.st.log;api.st=n;api.change?.()};
  const log=(name,text,said)=>{api.st={...api.st,log:[{name,text,said},...api.st.log].slice(0,20)};api.change?.()};
  const unpick=()=>{const id=pick;pick=null;draw(api.st);say('No changes made.');if(id)$(`[data-s="${id}"]`,host)?.focus()};
  const api={st,draw:o=>draw(api.st,o),say,commit,log,past,
    /** New rules: the week stays, a waiting offer is worked out again. */
    rules(r){const keep=again;commit({...api.st,rules:r});again=keep;draw(api.st);renew()},
    undo(){if(!past.length)return;still();api.st=past.pop();api.change?.();draw(api.st);say('Change undone.',{undo:true})},
    send(text,from){
      clearTimeout(timer);pick=null;const before=api.st,q=R.handle(before,text,from),d=Math.round((R.cost(q.st)-R.cost(before))*100)/100,open=q.st.shifts.some(s=>!s.who);
      const done=()=>{wait=null;const gone=q.st.shifts.find(s=>!s.who&&before.shifts.find(x=>x.id===s.id)?.who);if(gone&&!q.moves.length)day=gone.d;else if(q.focus)day=+q.focus[0][0];draw(api.st,{why:q.why,now:q.moves.map(m=>m.id)});say(q.say,{read:q.read?`Read as: ${q.read}.${q.moves.length&&!open&&d?` The week costs ${R.gbp(Math.abs(d))} ${d>0?'more':'less'}.`:''}`:'',opts:q.opts,undo:q.st!==before});
        // the row that needs a person must not stay below the fold
        const hid=innerWidth>900?host.getBoundingClientRect().bottom+20-innerHeight:0;if(hid>0&&open)scrollBy({top:hid,behavior:calm.matches?'auto':'smooth'})};
      if(q.st!==before)commit(q.st);again=q.ok?null:q.again;if(q.kind!=='unsure'&&q.kind!=='mine')log(R.who(before,from).name,text,q.say);
      const hot=q.st===before?q.focus:before.shifts.filter(s=>R.who(q.st,s.who)&&q.st.shifts.find(x=>x.id===s.id)?.who!==s.who).map(s=>s.id);
      if(!hot?.length||calm.matches){done();return q}
      draw(before,{hot,why:q.st===before?{}:q.why});say(q.st===before?'Checking the swap.':'Checking who is available.',{read:q.read&&`Read as: ${q.read}.`});
      if(q.st===before)trade(hot);
      timer=setTimeout(wait=done,q.st===before?1150:1050);return q;
    }};
  /** A refused swap: both shifts set off towards each other and come back. */
  const trade=ids=>{const[a,b]=ids.map(i=>$(`[data-s="${i}"]`,host));if(!a||!b)return;const dy=b.getBoundingClientRect().top-a.getBoundingClientRect().top;for(const[x,y]of[[a,dy],[b,-dy]])x.animate([{transform:'none'},{transform:`translateY(${y*.72}px)`,offset:.45},{transform:`translateY(${y*.72}px)`,offset:.6},{transform:'none'}],{duration:1150,easing:'ease-in-out'})};

  const choose=(id,focus,drag)=>{clearTimeout(timer);if(phone.matches)return ask(id);wait=null;pick=id;draw(api.st,{drag});const s=api.st.shifts.find(x=>x.id===id);say(`${s.who?R.who(api.st,s.who).name:'Unassigned'}, ${R.DAYS[s.d]} ${R.hh(s.from)} to ${R.hh(s.to)}. Choose who takes this shift.`,{cancel:true});if(focus)($('.slot.ok',host)||$('[data-to]',host))?.focus({preventScroll:true})};
  const move=(id,to)=>{
    const s=api.st.shifts.find(x=>x.id===id),from=s.who;pick=null;to=to||null;if(to===from)return unpick();
    const x=to&&api.st.shifts.find(y=>y.who===to&&y.d===s.d),old=new Set(R.warnings(api.st).map(w=>w.shift+w.k)),n=R.apply(api.st,[{id,to},...(x?[{id:x.id,to:from}]:[])]),w=R.warnings(n).find(w=>!old.has(w.shift+w.k)),nm=i=>R.who(n,i).name;
    const t=(x&&from?`${nm(to)} and ${nm(from)} swapped shifts on ${R.DAYS[s.d]}.`:to?`${nm(to)} now has the ${R.label(s)}.`:`The ${R.label(s)} is now unassigned.`)+(w?` ${R.refuse(n,R.who(n,w.who),n.shifts.find(y=>y.id===w.shift),w,true)} The shift stays marked.`:to?' This change breaks no rules.':'');
    commit(n);log(null,'Manual change',t);draw(api.st,{now:to?[id,x&&x.id].filter(Boolean):[]});say(t,{undo:true});$(`[data-s="${id}"]`,host)?.focus({preventScroll:true});band.scrollIntoView({block:phone.matches?'start':'nearest',behavior:calm.matches?'auto':'smooth'});
  };
  // on a phone the choice opens from the bottom: names with reasons, and leaving the shift empty as a separate button
  const sheet=document.createElement('dialog');sheet.className='sheet';sheet.setAttribute('aria-labelledby','sheet-t');scope.append(sheet);
  const ask=id=>{if(wait)wait();sheet.innerHTML=B.sheet(api.st,id);sheet.dataset.id=id;sheet.showModal();$('h2',sheet).focus()};
  sheet.addEventListener('click',e=>{const b=e.target.closest('[data-to]');if(b||e.target===sheet||e.target.closest('[data-x]'))sheet.close();if(b)move(sheet.dataset.id,b.dataset.to)});
  phone.addEventListener('change',()=>{if(phone.matches===!$('.rota',host))return;pick=null;sheet.close();draw(api.st)});
  let drag=null,skip=false;
  host.addEventListener('click',e=>{if(skip)return;const w=e.target.closest('[data-day]');if(w){day=+w.dataset.day;$$('[data-day]',host).forEach(b=>b.setAttribute('aria-pressed',b===w));$$('[data-pane]',host).forEach(x=>x.hidden=+x.dataset.pane!==day);return}
    const t=e.target.closest('[data-to]'),s=e.target.closest('[data-s]');if(pick&&t)move(pick,t.dataset.to);else if(s)s.dataset.s===pick?unpick():choose(s.dataset.s,e.detail===0)});
  host.addEventListener('keydown',e=>{if(!pick)return;const L=$$('[data-to]',host),i=L.indexOf(document.activeElement);if(e.key==='Escape'){e.preventDefault();unpick()}else if((e.key==='ArrowDown'||e.key==='ArrowUp')&&L.length){e.preventDefault();L[(i+(e.key==='ArrowDown'?1:-1)+L.length)%L.length].focus()}});
  host.addEventListener('pointerdown',e=>{const s=e.target.closest('[data-s]');if(!s||phone.matches||e.pointerType==='touch'||e.button)return;const r=s.getBoundingClientRect();drag={id:s.dataset.s,x:e.clientX,y:e.clientY,l:r.left,t:r.top,w:r.width,h:r.height,html:s.outerHTML}});
  addEventListener('pointermove',e=>{if(!drag)return;const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
    if(!drag.g){if(Math.hypot(dx,dy)<7)return;pick=null;choose(drag.id,false,true);const g=document.createElement('div');g.innerHTML=drag.html;drag.g=g.firstChild;drag.g.classList.add('ghost');drag.g.removeAttribute('data-s');drag.g.tabIndex=-1;Object.assign(drag.g.style,{left:drag.l+'px',top:drag.t+'px',width:drag.w+'px',height:drag.h+'px'});document.body.append(drag.g)}
    e.preventDefault();drag.g.style.transform=`translate(${dx}px,${dy}px)`;const over=document.elementFromPoint(e.clientX,e.clientY)?.closest('.rr');$$('.over',host).forEach(x=>x!==over&&x.classList.remove('over'));if(over&&host.contains(over))over.classList.add('over')});
  const drop=e=>{if(!drag)return;const d=drag;drag=null;if(!d.g)return;d.g.remove();skip=true;setTimeout(()=>skip=false);const row=e.type==='pointerup'&&document.elementFromPoint(e.clientX,e.clientY)?.closest('.rr');if(row&&host.contains(row))move(d.id,row.dataset.p);else unpick()};
  addEventListener('pointerup',drop);addEventListener('pointercancel',drop);host.addEventListener('dragstart',e=>e.preventDefault());host.addEventListener('selectstart',e=>drag&&e.preventDefault());
  addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='z'&&!e.shiftKey&&!/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName)&&past.length){e.preventDefault();api.undo()}});
  const go=(t,from)=>{const q=api.send(t,from);if(innerWidth<=900)band.scrollIntoView({block:'start',behavior:calm.matches?'auto':'smooth'});return q};
  form.addEventListener('submit',e=>{e.preventDefault();const t=form.t.value.trim();if(!t){say('Please write a message, for example "Can\'t do Friday".');form.t.focus();return}if(matchMedia('(pointer:coarse)').matches)form.t.blur();go(t,form.who.value)});
  form.who.addEventListener('change',()=>draw(api.st));live(form);
  scope.addEventListener('click',e=>{const b=e.target.closest('[data-try]');if(!b)return;const t=$('span',b).textContent;form.who.value=b.dataset.try;form.t.value=t;go(t,b.dataset.try)});
  $$('[data-try]',scope).forEach(b=>b.disabled=false);
  return api;
}
const logList=(el,st)=>{el.textContent='';for(const l of st.log){const li=document.createElement('li'),b=document.createElement('b');if(l.text){b.textContent=l.name?`${l.name}: ${l.text}`:l.text;li.append(b,document.createElement('br'))}li.append(l.said);el.append(li)}};

// ---------- home ----------
const hero=$('[data-hero]');
if(hero){
  const roz=$('[data-roz]'),ul=$('.tydz',hero),dots=$('.typ',roz),re=$('[role=status]',roz),E=R.data.evenings,day=d=>$(`[data-d="${d}"]`,ul);
  hero.addEventListener('animationend',e=>e.target.matches('.o')&&e.target.remove());
  let st=R.handle(R.example(),E[4][0],'ola').st,msg=$('.me',roz),T=[],now=4;const asked=new Set([4]),left={};
  if(!calm.matches)hero.classList.add('play');
  // a name changes by rolling up, with the same two keyframes the first message uses
  const name=(d,t)=>{const b=$('b',day(d)),was=($('.i',b)||b).textContent;if(was===t)return;b.textContent='';for(const[c,x]of[['o',was],['i',t]]){const s=document.createElement('span');s.className=c;s.textContent=x;if(c==='o')s.setAttribute('aria-hidden','true');b.append(s)}};
  // a long answer pushes the week down instead of lying on it
  const room=()=>hero.style.setProperty('--more',Math.max(0,re.offsetTop+re.offsetHeight-roz.clientHeight-parseFloat(getComputedStyle(roz).marginBottom)+24)+'px');
  const why=$('[data-why]'),told=$('[data-notice]'),opening={st,ul:ul.innerHTML,me:msg.textContent,re:re.innerHTML,why:why.innerHTML,told:told.innerHTML};
  // a font that arrives late, or a turned phone, changes the bubbles under a finished answer
  const size=new ResizeObserver(room);
  const ask=d=>{
    T.forEach(clearTimeout);hero.classList.remove('play');
    const s=st.shifts.find(x=>x.id===d+'-close'),D=R.DAYS[d],back=!s.who,from=s.who||left[d],text=back?`I can do ${D} evening after all`:asked.has(d)?`Sorry, can't do ${D} evening after all`:E[d][0],before=st,q=R.handle(st,text,from),say=R.brief(q,before,asked.has(d)?'No problem':E[d][1]);
    st=q.st;if(!back)left[d]=from;asked.add(d);
    // the green moves to the pressed day
    const p=$('.pill',ul),a=p.getBoundingClientRect(),to=day(d);for(const b of $$('button',ul))b.setAttribute('aria-pressed',b===to);to.prepend(p);const z=p.getBoundingClientRect();
    if(!calm.matches&&now!==d)p.animate([{transform:`translate(${a.left-z.left}px,${a.top-z.top}px)`},{transform:'none'}],{duration:480,easing:'cubic-bezier(.3,.9,.3,1)'});now=d;
    const done=()=>{for(let i=0;i<7;i++){const w=st.shifts.find(x=>x.id===i+'-close').who;name(i,w?R.who(st,w).name:'?');day(i).classList.toggle('q',!w);day(i).setAttribute('aria-label',B.dayLabel(st,i))}
      dots.classList.remove('on');re.replaceChildren(bubble('we',say));room();why.innerHTML=B.verdicts(q,before,d+'-close');told.innerHTML=B.notice(q,before,d+'-close')};
    hero.classList.add('live');const m=bubble('me',text);msg.replaceWith(m);size.observe(msg=m);re.textContent='';dots.classList.remove('on');
    if(calm.matches)return done();
    dots.style.top=re.offsetTop+'px';T=[setTimeout(()=>dots.classList.add('on'),420),setTimeout(done,1250)];
  };
  ul.addEventListener('click',e=>{const b=e.target.closest('[data-d]');if(b)ask(+b.dataset.d)});live(ul);
  const fresh=$('[data-fresh]');fresh.disabled=false;fresh.onclick=()=>{T.forEach(clearTimeout);st=opening.st;now=4;asked.clear();asked.add(4);for(const k in left)delete left[k];hero.classList.remove('play');hero.classList.add('live');dots.classList.remove('on');
    ul.innerHTML=opening.ul;live(ul);const m=bubble('me',opening.me);msg.replaceWith(m);size.observe(msg=m);re.innerHTML=opening.re;why.innerHTML=opening.why;told.innerHTML=opening.told;room()};
  room();size.observe(re);size.observe(msg);addEventListener('resize',room);
}
// ---------- how it works ----------
const stuck=$('[data-stuck]');
if(stuck){
  const st=R.example(),i=$('#rd'),o=$('[data-ro]'),sel=$('#ck'),nd=$('[data-nd]'),mx=$('[data-mx]');i.disabled=sel.disabled=false;
  // the table is about the shift the message frees, or the one picked by hand
  const table=(id,r,say)=>{sel.value=id;nd.innerHTML=id?B.need(st,id,r):'';if(!id)nd.append(bubble('nd-p',say));mx.hidden=!id;if(id)mx.innerHTML=B.matrix(st,id)};
  const read=()=>{const t=i.value,r=R.read(t,st,'ola'),q=R.handle(st,t,'ola'),s=R.readBack(r,st),none=['unsure','noday','nowho','late'].includes(r.kind);o.innerHTML=B.facts(r,st);setText($('[data-rt]'),curl(s?s+'.':t.trim()?q.say:'Enter a message above.'));
    table(r.kind==='off'&&R.hit(st,r)[0]?.id||'',r,none?'Nothing is checked until the message is clear.':q.say)};
  i.oninput=read;i.form.onsubmit=e=>e.preventDefault();sel.onchange=()=>table(sel.value);
  const sp=$('[data-split]'),opt=R.handle(st,"Can't work Sunday, something came up",'jun').opts[0];sp.disabled=false;sp.onclick=()=>{$('[data-so]').append(bubble('we',opt.say));sp.hidden=true};
}
// ---------- pricing ----------
const LIM={people:[1,99],places:[1,20]},whole=(k,t)=>/^\d+$/.test(t)&&+t>=LIM[k][0]&&+t<=LIM[k][1]?+t:null,pence=n=>Math.round(n*100)/100;
/** The price in words and rows. The calculator and the last step of the set-up show the same one. */
const bill=({people,places,yearly})=>{
  const P=R.data.price,c=R.price(people,places,yearly),k=yearly&&c.year?P.yearMonths:1,more=Math.max(0,people-P.free),rows=[[people>P.free?`First ${P.free} people`:people===1?'One person':`${people} people`,R.gbp(0)]];
  if(more)rows.push([more===1?'1 more person':`${more} more at ${R.gbp(P.person*k)}`,R.gbp(more*P.person*k)]);if(places>1)rows.push([places===2?'1 extra location':`${places-1} extra locations at ${R.gbp(P.place*k)}`,R.gbp((places-1)*P.place*k)]);if(k>1)rows.push([`Save ${R.gbp(c.saved)} a year`,`${12-P.yearMonths} months free`]);
  return{sum:R.gbp(pence(k>1?c.year:c.month)),per:k>1?'a year, in one payment':c.month?'a month':'a month, with no time limit',rows:rows.map(([a,b])=>`<tr><th scope="row">${a}</th><td>${b}</td></tr>`).join('')}};
const pr=$('[data-price]');
if(pr){
  live(pr);const v={people:12,places:1,yearly:false},wrong=new Set,at=k=>$(`[data-n=${k}]`),name={people:n=>n===1?'1 person':`${n} people`,places:n=>n===1?'1 location':`${n} locations`};
  const show=()=>{v.yearly=$('[name=yearly]:checked').value==='1';const b=bill(v);
    setText($('[data-big]'),b.sum);setText($('[data-per]'),wrong.size?`${b.per}, for ${name.people(v.people)} at ${name.places(v.places)}. Correct the number to update this price.`:b.per);$('[data-bill]').innerHTML=b.rows;$('.pr-r').classList.toggle('old',wrong.size>0);
    for(const k in LIM)$$(`[data-st=${k}]`).forEach(b=>b.disabled=+b.dataset.by<0?v[k]<=LIM[k][0]:v[k]>=LIM[k][1])};
  // every field keeps its own error until that field is right
  const set=(k,ok)=>{const e=$('#e-'+k);e.hidden=ok;e.textContent=ok?'':`Enter a whole number from ${LIM[k][0]} to ${LIM[k][1]}.`;if(ok){wrong.delete(k);at(k).removeAttribute('aria-invalid')}else{wrong.add(k);at(k).setAttribute('aria-invalid','true')}show()};
  $$('[data-n]',pr).forEach(i=>{const k=i.dataset.n;i.oninput=()=>{const t=i.value.trim();if(!t)return;const n=whole(k,t);if(n)v[k]=n;set(k,!!n)};i.onblur=()=>{if(!wrong.has(k)||!i.value.trim()){i.value=v[k];set(k,true)}}});
  $$('[data-st]').forEach(b=>b.onclick=()=>{const k=b.dataset.st;v[k]=Math.min(LIM[k][1],Math.max(LIM[k][0],v[k]+ +b.dataset.by));at(k).value=v[k];set(k,true)});
  $$('[name=yearly]').forEach(r=>r.onchange=show);pr.addEventListener('submit',e=>{const[k]=wrong;if(k){e.preventDefault();at(k).focus()}else for(const k in LIM)at(k).value=v[k]});show();
}
// ---------- saved week ----------
const save=st=>{try{localStorage.setItem(KEY,JSON.stringify(st));return true}catch{return false}};
const load=()=>{try{const s=JSON.parse(localStorage.getItem(KEY)),n=(v,a,b)=>typeof v==='number'&&v>=a&&v<=b,t=v=>typeof v==='string'&&v.length>0&&v.length<=60,time=x=>Number.isInteger(x.d)&&n(x.d,0,6)&&n(x.from,0,24)&&n(x.to,0,24)&&x.to>x.from,ids=new Set(s.people.map(p=>p.id));
  if(Object.hasOwn(R.data.kinds,s.kind)&&t(s.name)&&Array.isArray(s.log)&&s.log.every(l=>typeof l.said==='string')&&n(s.rules.max,8,60)&&n(s.rules.rest,0,14)&&s.people.length&&ids.size===s.people.length&&s.people.every(p=>t(p.id)&&t(p.name)&&p.skills.every(k=>Object.hasOwn(R.data.skills,k))&&p.off.every(time)&&n(p.wage,0,200))&&s.shifts.length&&new Set(s.shifts.map(x=>x.id)).size===s.shifts.length&&s.shifts.every(x=>t(x.id)&&x.id[0]===String(x.d)&&time(x)&&['open','mid','close'].includes(x.k)&&t(x.name)&&t(x.say)&&(x.skill===null||Object.hasOwn(R.data.skills,x.skill))&&(x.who===null||ids.has(x.who)))){
    if(!(/^\d{4}-\d\d-\d\d$/.test(s.mon)&&R.iso(R.monday(s),'-')===s.mon&&R.monday(s).getDay()===1))s.mon=upcoming();if(s.last&&!(typeof s.last==='object'&&Object.values(s.last).every(v=>n(v,-1e4,0))))delete s.last;return s}}catch{}return null};
// ---------- demo ----------
const dm=$('[data-demo]');
if(dm){
  const fresh=()=>({...R.example(),mon:upcoming()}),d=rota(dm,{st:load()||fresh()}),form=$('[data-msg]',dm),undo=$('[data-undo]'),nw=$('[data-nw]');
  let seen='';const same=()=>d.st.name+JSON.stringify(d.st.people.map(p=>[p.id,p.name]));
  const team=()=>{seen=same();const P=d.st.people,o=P.map(p=>`<option value="${B.esc(p.id)}">${B.esc(p.name)}</option>`).join('');form.who.innerHTML=o;$('#ex').innerHTML='<option value="">Everyone</option>'+o;setText($('[data-dn]'),d.st.name);
    const own=P[0].id!=='ola',T=own?[[P[1]||P[0],"I'm ill, can't do Tuesday"],[P[0],P[1]?`Can I swap Wednesday with ${P[1].name}?`:'When am I on?'],[P[2]||P[0],'When am I on?']]:R.data.messages.slice(1).map(([w,t])=>[R.who(d.st,w),t]);
    $('[data-tries]',dm).innerHTML=T.map(([p,t])=>`<button type="button" class="try" data-try="${B.esc(p.id)}">${B.esc(p.name)}: <span>${B.esc(t)}</span></button>`).join('');form.t.value=own?"Can't do Thursday, sorry":R.data.messages[0][1]};
  const facts=()=>{
    if(seen!==same())team();const st=d.st,W=R.warnings(st),open=st.shifts.filter(s=>!s.who).length;undo.disabled=!d.past.length;nw.hidden=st.mon===upcoming();setText($('[data-wk]'),'Week of '+R.monday(st).toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long'}));
    setText($('[data-sum]'),`${st.people.reduce((a,p)=>a+R.hours(st,p.id),0)} hours, ${R.gbp(R.cost(st))} in wages${open?`, ${open} unassigned`:''}`);
    for(const k in st.rules)setText($(`[data-ro=${k}]`),st.rules[k]);
    const gap=R.needs(st);$('[data-warn]').innerHTML=(gap?`<p>${gap}${W.length?'':' All other shifts meet your rules.'}</p>`:'')+(W.length?W.map(w=>`<p class="bw">${B.esc(R.refuse(st,R.who(st,w.who),st.shifts.find(s=>s.id===w.shift),w,true))}</p>`).join(''):gap?'':'<p>This week meets all your rules.</p>');
    logList($('[data-log]'),st);$('[data-lg]').hidden=!st.log.length;
  };
  d.change=()=>{facts();save(d.st)};live(dm.parentNode);facts();
  // the first day that needs a person is the one that opens
  const first=()=>+(d.st.shifts.find(s=>!s.who)?.id[0]??0);d.draw({day:first()});
  undo.onclick=d.undo;$('[data-reset]').onclick=()=>{seen='';d.commit(fresh());d.st.log=[];d.change();d.draw({day:0});d.say('The example week is restored.',{undo:true})};
  nw.onclick=()=>{d.commit(R.nextWeek(d.st,upcoming()));d.draw({day:first()});d.say(['A new week for the same team and rules.',R.needs(d.st)].join(' ').trim(),{undo:true})};
  $$('[data-rule]').forEach(b=>b.onclick=()=>{const k=b.dataset.rule,L={max:[8,60],rest:[0,14]}[k],v=Math.min(L[1],Math.max(L[0],d.st.rules[k]+ +b.dataset.by));if(v!==d.st.rules[k])d.rules({...d.st.rules,[k]:v})});
  const file=(name,type,text)=>{const a=document.createElement('a'),u=URL.createObjectURL(new Blob([text],{type}));a.href=u;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),2000)},who=()=>$('#ex').value||undefined,stem=()=>'rota-'+(who()?R.who(d.st,who()).name:d.st.name).toLowerCase().normalize('NFD').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
  $('[data-ics]').onclick=()=>file(stem()+'.ics','text/calendar',R.ics(d.st,R.monday(d.st),who()));$('[data-csv]').onclick=()=>file(stem()+'.csv','text/csv',R.csv(d.st,R.monday(d.st),who()));
  if(new URLSearchParams(location.search).has('new')&&d.st.people[0].id==='p0'){const gap=R.needs(d.st),n=$('[data-note]');n.hidden=false;n.textContent=`${d.st.name} is set up. ${gap?`${gap} No one is available within your rules.`:'All shifts are covered.'} This is a concept project, nothing was sent.`;history.replaceState(null,'','./')}
}
// ---------- set-up ----------
const sf=$('[data-sf]');
if(sf){
  let step=1;const heads=['Your business','Your team','Your rota and price'],next=$('[data-next]'),back=$('[data-back]'),box=$('[data-team]'),host=$('[data-strip]'),prev=$('[data-prev]'),kind=()=>$('[name=kind]:checked').value,K=()=>R.data.kinds[kind()];
  // what was chosen on the pricing page comes along in the address
  const from=new URLSearchParams(location.search),plan={people:whole('people',from.get('people')),places:whole('places',from.get('places'))||1,yearly:from.get('yearly')==='1'};
  const people=()=>$$('.tm',box).map(r=>({name:$('[type=text]',r).value.trim().replace(/\s+/g,' '),skills:$$('[type=checkbox]:checked',r).map(c=>c.value)}));
  const pay=()=>{const t=sf.pay.value.trim().replace(',','.');return/^\d{1,3}(\.\d{1,2})?$/.test(t)&&+t>=1&&+t<=200?+t:null};
  // the same strip as on the first page, filled by the same planner
  const preview=()=>{const P=people().filter(p=>p.name),k=K().shifts[2];prev.hidden=step<2||!P.length;if(prev.hidden)return;const st=R.make(kind(),'x',P.map(p=>({...p,wage:13.5})));host.style.setProperty('--n',K().days);host.innerHTML=B.names(st);setText($('[data-ph]'),`Your first week, ${k.say} shifts`)};
  // read out once a change is finished, not on every letter
  const tell=()=>{if(prev.hidden)return setText($('[data-pv]'),'');const L=$$('li',host),n=L.filter(x=>!$('.vh',x)).length;setText($('[data-pv]'),`First week updated. ${n} of ${L.length} ${K().shifts[2].say} shifts are covered.`)};
  const add=(name='',on=K().skills)=>{const i=box.children.length,r=document.createElement('div');r.className='tm';r.innerHTML=`<input type="text" maxlength="20" autocomplete="off" aria-label="Name of person ${i+1}" value="${B.esc(name)}" placeholder="First name">${K().skills.map(s=>`<label><input type="checkbox" value="${s}"${on.includes(s)?' checked':''}>${R.data.skills[s].label}</label>`).join('')}<button type="button" data-rm aria-label="Remove person ${i+1}">Remove</button>`;box.append(r);$('[data-add]').disabled=box.children.length>=12;return r};
  const fill=()=>{box.textContent='';const S=K().skills;for(let i=0;i<4;i++)add('',i<2?[S[0]]:S)};
  const err=(id,t,f)=>{const e=$('#'+id);e.hidden=!t;e.textContent=t||'';if(f){f.setAttribute('aria-describedby',id);t?f.setAttribute('aria-invalid','true'):f.removeAttribute('aria-invalid');if(t)f.focus()}return!t};
  const check={1:()=>{const n=sf.venue.value.trim();return err('e-name',n.match(/\p{L}/gu)?.length>1?'':'Enter your business name, at least two letters.',sf.venue)},
    2:()=>{const okPay=err('e-pay',pay()?'':'Enter an hourly rate from £1 to £200, for example 13.50.',sf.pay),P=people(),rows=$$('.tm',box),F=P.filter(p=>p.name),dup=P.findIndex((p,i)=>p.name&&P.findIndex(q=>q.name.toLowerCase()===p.name.toLowerCase())<i),odd=P.findIndex(p=>p.name&&!/\p{L}/u.test(p.name)),day=P.findIndex(p=>/^(mon|tues?|wed|thu|thurs?|fri|sat|sun|weekend)(day)?$/i.test(p.name)),i=F.length<2?P.findIndex(p=>!p.name):odd>=0?odd:dup>=0?dup:day;
      rows.forEach(r=>$('[type=text]',r).removeAttribute('aria-invalid'));
      return err('e-team',F.length<2?'Add at least two people.':odd>=0?'A name needs at least one letter.':dup>=0?`Two people are called ${P[dup].name}. Add an initial, for example ${P[dup].name} B.`:day>=0?`${P[day].name} is also a day of the week. Add an initial, for example ${P[day].name} B.`:'',i>=0?$('[type=text]',rows[i]):null)&&okPay},3:()=>true};
  const made=()=>R.make(kind(),sf.venue.value.trim(),people().filter(p=>p.name).map(p=>({...p,wage:pay()})));
  const show=(n,move=true)=>{step=n;$$('[data-step]',sf).forEach(x=>x.hidden=+x.dataset.step!==n);back.hidden=n===1;next.textContent=n<3?'Next':'Open the rota';setText($('[data-sn]'),`Step ${n} of 3`);setText($('[data-sh]'),heads[n-1]);if(n===2&&!box.children.length)fill();
    if(n===3){const st=made(),a=st.shifts.length,o=st.shifts.filter(s=>!s.who).length,p={...plan,people:Math.max(plan.people||0,st.people.length)},b=bill(p);
      setText($('[data-recap]'),o?`${a-o} of ${a} shifts are covered. ${R.needs(st)} No one is available within your rules.`:`All ${a} shifts are covered within your rules.`);
      setText($('[data-big]'),b.sum);setText($('[data-per]'),b.per);$('[data-bill]').innerHTML=b.rows;
      setText($('[data-plan]'),p.places>1||p.people>st.people.length?`This price is for ${p.people} people at ${p.places===1?'one location':`${p.places} locations`}, as you chose on the pricing page. The demo rota has the ${st.people.length} people you added.`:'')}
    // the week is the subject of the last step, before it only a preview below the form
    n===3?$('[data-recap]').after(prev):sf.after(prev);preview();if(move)$(n===1?'#s-name':n===2?'.tm [type=text]':'[data-sh]').focus()};
  sf.addEventListener('submit',e=>{e.preventDefault();if(!check[step]())return;if(step<3)return show(step+1);
    if(save({...made(),mon:upcoming()}))location.href=root+'demo/?new=1';else{const x=$('[data-se]');x.hidden=false;x.textContent='This browser does not let pages save anything, so the rota cannot open. Allow site data or try another browser.'}});
  back.onclick=()=>show(step-1);$('[data-add]').onclick=()=>{$('input',add()).focus();preview();tell()};
  box.addEventListener('click',e=>{const b=e.target.closest('[data-rm]');if(!b)return;b.parentNode.remove();$$('.tm',box).forEach((r,i)=>{$('[type=text]',r).setAttribute('aria-label',`Name of person ${i+1}`);$('[data-rm]',r).setAttribute('aria-label',`Remove person ${i+1}`)});$('[data-add]').disabled=false;($('[type=text]',box)||$('[data-add]')).focus();preview();tell()});
  sf.addEventListener('input',e=>{if(e.target.name==='kind')box.textContent='';preview()});box.addEventListener('change',tell);
  sf.venue.value=(from.get('venue')||'').slice(0,40);next.disabled=false;$$('[data-add]').forEach(b=>b.disabled=false);show(1,false);
}
// ---------- privacy ----------
const fg=$('[data-forget]');
if(fg){const has=()=>{try{return!!localStorage.getItem(KEY)}catch{return false}},s=$('[data-fs]');fg.disabled=!has();if(!has())s.textContent='There is no saved data in this browser.';fg.onclick=()=>{try{localStorage.removeItem(KEY)}catch{}fg.disabled=true;s.textContent='Deleted. The demo will open with the example week.'}}
