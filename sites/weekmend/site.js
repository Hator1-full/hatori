import * as R from './rota.js';import * as B from './board.js';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],root=document.body.dataset.root,calm=matchMedia('(prefers-reduced-motion:reduce)'),phone=matchMedia('(max-width:900px)'),KEY='weekmend-team';
const live=el=>$$('[disabled]',el).forEach(x=>x.disabled=false),curl=t=>t.replace(/'/g,'’'),bubble=(c,t)=>{const p=document.createElement('p');p.className=c;p.textContent=curl(t);return p};

// ---------- the week and its conversation: the same on the first page and in the demo ----------
const own=()=>{try{const s=JSON.parse(sessionStorage.getItem(KEY)),K=Object.hasOwn(R.data.kinds,s.kind)&&R.data.kinds[s.kind],t=v=>typeof v==='string'&&v.length>0&&v.length<=40;
  if(K&&t(s.name)&&s.people.length>1&&s.people.length<13&&s.people.every(p=>t(p.name)&&Array.isArray(p.skills)))return R.make(s.kind,s.name,s.people.map(p=>({name:p.name,skills:p.skills.filter(k=>K.skills.includes(k))})))}catch{}return null};
const wk=$('[data-week]');
if(wk){
  const home=wk.dataset.week==='home',mine=!home&&new URLSearchParams(location.search).has('team')&&own(),host=$('[data-board]',wk),roz=$('[data-roz]',wk),re=$('[role=status]',roz),offers=$('[data-o]',roz),undo=$('[data-undo]',wk),reset=$('[data-reset]',wk),form=$('[data-msg]',wk);
  const mon=home?undefined:R.nextMonday(),first=home?R.handle(R.example(),R.data.drops.close[4],'ola'):null,start=home?first.st:mine||R.example();
  let st=start,past=[],day=home?4:+(st.shifts.find(s=>!s.who)?.d??0),timer,wait=null;const hello=[$('.me',roz)?.textContent,re.textContent];
  const shown=home&&{now:['4-close'],why:first.why};let last=shown||{};const draw=(o={})=>{last=o;
    const was=new Map($$('[data-s]',host).filter(x=>x.offsetWidth).map(x=>[x.dataset.s,[x.getBoundingClientRect(),x.closest('.rr')?.dataset.p]])),f=host.contains(document.activeElement)&&document.activeElement.dataset.s;
    host.innerHTML=phone.matches?B.daily(st,{day,mon,...o}):B.board(st,{mon,...o});live(host);undo.hidden=reset.hidden=!past.length;
    if(f)$(`[data-s="${f}"]`,host)?.focus({preventScroll:true});
    // a shift travels from one row to another
    if(!calm.matches)for(const x of $$('.rr [data-s]',host)){const a=was.get(x.dataset.s)||was.get(x.dataset.s.slice(0,-1)),b=x.getBoundingClientRect();if(!a||a[1]===x.closest('.rr').dataset.p)continue;
      x.style.zIndex=10;x.animate([{transform:`translate(${a[0].left-b.left}px,${a[0].top-b.top}px)`},{transform:'none'}],{duration:760,easing:'cubic-bezier(.6,0,.2,1)'}).onfinish=()=>x.style.zIndex=''}
  };
  const talk=(me,we,opts=[])=>{$('.typ',roz)?.remove();$('.me',roz)?.remove();if(me)roz.prepend(bubble('me',me));re.replaceChildren(...(we?[bubble('we',we)]:[]));
    offers?.replaceChildren(...opts.map(p=>{const b=document.createElement('button');b.type='button';b.className='btn lite';b.textContent=p.label;b.onclick=()=>{const was=st;past.push(st);st=R.apply(st,p.moves);talk(null,p.say);draw({now:p.moves.flatMap(m=>m.at?[m.id+'a',m.id+'b']:[m.id]),was:names(was)})};return b}))};
  const names=w=>Object.fromEntries(w.shifts.filter(s=>s.who).map(s=>[s.id,R.who(w,s.who).name]));
  /** A message comes in, is answered a second later, and then the week changes. A second message finishes the first one at once. */
  const send=(text,from,hi)=>{
    wait?.();wk.classList.add('live');const before=st,q=R.handle(st,text,from),said=home?R.brief(q,before,hi):q.say;
    talk(text,'');if(roz.getBoundingClientRect().top<0||wk.dataset.week==='demo'&&phone.matches)roz.scrollIntoView({block:'start',behavior:calm.matches?'auto':'smooth'});
    const go=wait=()=>{clearTimeout(timer);wait=null;if(q.st!==before){past.push(before);st=q.st}const lost=q.st.shifts.find(s=>!s.who&&before.shifts.find(x=>x.id===s.id)?.who);if(lost)day=lost.d;else if(q.moves.length)day=before.shifts.find(s=>s.id===q.moves[0].id).d;else day=(q.r&&R.hit(before,q.r)[0]?.d)??day;
      talk(text,said,home?[]:q.opts);draw({now:q.moves.map(m=>m.id),why:q.why,was:names(before)})};
    if(calm.matches)return wait();
    const d=bubble('we dots','');d.setAttribute('aria-hidden','true');d.append(...[1,2,3].map(()=>document.createElement('i')));setTimeout(()=>wait===go&&re.append(d),350);timer=setTimeout(go,1250);
  };
  host.addEventListener('click',e=>{const w=e.target.closest('[data-day]');if(w){day=+w.dataset.day;$$('[data-day]',host).forEach(b=>b.setAttribute('aria-pressed',b===w));$$('[data-pane]',host).forEach(x=>x.hidden=+x.dataset.pane!==day);return}
    const id=e.target.closest('button[data-s]')?.dataset.s;if(!id)return;wait?.();const s=st.shifts.find(x=>x.id===id);if(s?.who)send(R.data.drops[s.k][s.d],s.who,R.data.hi[s.d])});
  undo.onclick=()=>{wait?.();if(past.length){st=past.pop();wk.classList.add('live');talk(null,'That change is undone.');draw()}};
  reset.onclick=()=>{wait?.();past=[];st=start;day=home?4:0;wk.classList.add('live');talk(...hello);draw(home?shown:{})};
  phone.addEventListener('change',()=>draw(last));
  if(form){
    const P=st.people;$('[data-wk]').textContent='Week of '+mon.toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long'});
    if(mine){
      $('[data-dn]').textContent=st.name;form.who.innerHTML=P.map(p=>`<option value="${p.id}">${B.esc(p.name)}</option>`).join('');form.t.value="Can't do Thursday, sorry";
      $('[data-tries]').innerHTML=[[P[1],"Can't do Monday or Tuesday, I'm away"],[P[0],`Can I swap Wednesday with ${P[1].name}?`]].map(([p,t])=>`<button type="button" class="try" data-try="${p.id}">${B.esc(p.name)}: <span>${B.esc(t)}</span></button>`).join('');
      const gap=st.shifts.filter(s=>!s.who).length;hello[1]=`Your first week is ready, with example shift times. ${gap?`${R.needs(st)} No one on the team can take ${gap>1?'them':'it'} within the rules.`:'Every shift is covered.'} This is a concept project, so nothing was sent.`;talk(null,hello[1])}
    form.addEventListener('submit',e=>{e.preventDefault();const t=form.t.value.trim();if(!t){talk(null,'Please write a message, for example "Can\'t do Friday".');form.t.focus();return}if(matchMedia('(pointer:coarse)').matches)form.t.blur();send(t,form.who.value)});
    $('[data-tries]').addEventListener('click',e=>{const b=e.target.closest('[data-try]');if(b)send(form.t.value=$('span',b).textContent,form.who.value=b.dataset.try)});
    live(form);live($('[data-tries]'));draw();
  }else live(host);
}
// ---------- pricing ----------
const pr=$('[data-price]');
if(pr){
  let n=12;const i=$('#p-people'),e=$('#e-people'),MAX=250;live(pr);
  const show=()=>{$('[data-big]').textContent=R.gbp(R.price(n));$$('[data-by]').forEach(b=>b.disabled=n+ +b.dataset.by<1||n+ +b.dataset.by>MAX)};
  const set=v=>{const ok=/^\d+$/.test(v)&&+v>0&&+v<=MAX;e.hidden=ok;e.textContent=ok?'':`Enter a whole number from 1 to ${MAX}.`;ok?i.removeAttribute('aria-invalid'):i.setAttribute('aria-invalid','true');if(ok){n=+v;show()}};
  i.oninput=()=>i.value.trim()&&set(i.value.trim());i.onblur=()=>{i.value=n;set(String(n))};$$('[data-by]').forEach(b=>b.onclick=()=>{i.value=n+ +b.dataset.by;set(i.value)});show();
}
// ---------- set-up ----------
const sf=$('[data-sf]');
if(sf){
  const box=$('[data-team]'),more=$('[data-add]'),kind=()=>$('[name=kind]:checked').value,K=()=>R.data.kinds[kind()];
  const people=()=>$$('.tm',box).map(r=>({name:$('[type=text]',r).value.trim().replace(/\s+/g,' '),skills:$$('[type=checkbox]:checked',r).map(c=>c.value)}));
  const add=(on=K().skills,name='')=>{const i=box.children.length+1,r=document.createElement('div');r.className='tm';r.innerHTML=`<input type="text" maxlength="20" autocomplete="off" aria-label="Name of person ${i}" placeholder="First name" value="${B.esc(name)}">${K().skills.map(s=>`<label><input type="checkbox" value="${s}"${on.includes(s)?' checked':''}>${R.data.skills[s].label}</label>`).join('')}<button type="button" data-rm aria-label="Remove person ${i}">Remove</button>`;box.append(r);more.disabled=box.children.length>=12;return r};
  const fill=()=>{const N=people().map(p=>p.name),S=K().skills;box.textContent='';$('[data-kn]').textContent=K().note;for(let i=0;i<Math.max(5,N.length);i++)add(i<2?[S[0]]:S,N[i])};
  const err=(id,t,f)=>{const e=$('#'+id);e.hidden=!t;e.textContent=t||'';if(f){f.setAttribute('aria-describedby',id);t?f.setAttribute('aria-invalid','true'):f.removeAttribute('aria-invalid')}return t?f||e:null};
  const team=()=>{const P=people(),rows=$$('.tm [type=text]',box),few=P.filter(p=>p.name).length<2,at=few?P.findIndex(p=>!p.name):P.findIndex((p,i)=>p.name&&(!/\p{L}/u.test(p.name)||/^(mon|tues?|wed|thu|thurs?|fri|sat|sun|weekend)(day)?$/i.test(p.name)||P.findIndex(q=>q.name.toLowerCase()===p.name.toLowerCase())<i)),n=P[at]?.name;rows.forEach(r=>r.removeAttribute('aria-invalid'));
    return few||at>=0?err('e-team',few?'Add at least two people.':!/\p{L}/u.test(n)?'A name needs at least one letter.':P.findIndex(q=>q.name.toLowerCase()===n.toLowerCase())<at?`Two people are called ${n}. Add an initial, for example ${n} B.`:`${n} is also a day of the week. Add an initial, for example ${n} B.`,rows[at]):err('e-team','')};
  sf.addEventListener('submit',e=>{e.preventDefault();const n=sf.venue.value.trim(),bad=[err('e-name',n.match(/\p{L}/gu)?.length>1?'':'Enter your business name.',sf.venue),team()].find(Boolean);if(bad)return bad.focus();
    try{sessionStorage.setItem(KEY,JSON.stringify({kind:kind(),name:n,people:people().filter(p=>p.name)}));location.href=root+'demo/?team=1'}catch{const x=$('[data-se]');x.hidden=false;x.textContent='This browser does not let pages keep any data, so the rota can’t open. Allow site data or try another browser.'}});
  more.onclick=()=>$('input',add()).focus();
  box.addEventListener('click',e=>{const b=e.target.closest('[data-rm]');if(!b)return;b.parentNode.remove();$$('.tm',box).forEach((r,i)=>{$('[type=text]',r).setAttribute('aria-label',`Name of person ${i+1}`);$('[data-rm]',r).setAttribute('aria-label',`Remove person ${i+1}`)});more.disabled=false;($('[type=text]',box)||more).focus()});
  $$('[name=kind]').forEach(r=>r.onchange=fill);fill();live(sf);
}
