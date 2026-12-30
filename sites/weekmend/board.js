// Draws the rota as HTML text. build.py runs it in node for the static pages, site.js runs it in the browser.
import {data,DAYS,hours,cost,len,gbp,list,who,problems,apply,cover,restAround,hh,plain,nobody,dayOff,hit} from './rota.js';
export const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const up=w=>w[0].toUpperCase()+w.slice(1),dateOf=(mon,d)=>new Date(mon.getFullYear(),mon.getMonth(),mon.getDate()+d);
/** The reason `w` person `p` can't take shift `s`, as a short line next to the name. */
const verdict=(st,p,s,w)=>{if(w.k==='rest')return`Only ${w.gap} hours of rest`;if(w.k!=='clash')return up(plain(p,s,w).replace(/^is |^has the | too$/g,''));const c=st.shifts.find(y=>y.id===w.by);return`Working ${hh(c.from)} to ${hh(c.to)}`};
/** opts: days, btn (shifts are buttons), me (sender's row), why {shift:{person:reason}}, hot [shift ids being moved], now [ids just moved], pick (shift being moved), drag (it is moved by mouse: whole rows are targets), bad {shift: the rule it breaks}, mon (Date of day 0) */
export function board(st,o={}){
  const days=o.days||[...Array(data.kinds[st.kind].days).keys()],why=o.why||{},hot=new Set(o.hot||[]),now=new Set(o.now||[]),bad=o.bad||{},ps=o.pick&&st.shifts.find(s=>s.id===o.pick),pal=Object.fromEntries(ps?choices(st,ps.id).map(c=>[c.id,c]):[]),hd=new Set(Object.keys(why).map(k=>+k[0]).concat(ps?[ps.d]:[]));
  const block=(s,c)=>{const go=c&&(c.ok||o.drag),cls=`sh ${s.k}${hot.has(s.id)?' hot':now.has(s.id)?' now':''}${bad[s.id]?' bad':''}${s.id===o.pick?' up':''}${len(s)<5?' half':''}`,flag=bad[s.id]||(s.who&&!hot.has(s.id)&&!now.has(s.id)&&Object.entries(why).filter(([k,w])=>+k[0]===s.d&&w[s.who]&&w[s.who]!=='Already working').map(([,w])=>w[s.who])[0]);
    const inside=`<b><span>${s.from}</span><i>–</i><span>${s.to}</span></b><small>${esc(c?c.no||c.act:flag||s.name)}</small>`;
    if(!o.btn)return`<div class="${cls}" data-s="${s.id}">${inside}</div>`;
    const n=s.who?who(st,s.who).name:'Unassigned';
    return`<button type="button" class="${cls}${c?.ok?' to':''}" data-s="${s.id}"${go?` data-to="${s.who}"`:''} aria-pressed="${s.id===o.pick}" aria-label="${esc(go?`${c.act}: ${n}. ${c.say}`:`${n}, ${DAYS[s.d]} ${s.name}, ${hh(s.from)} to ${hh(s.to)}${bad[s.id]?`, breaks a rule: ${bad[s.id]}`:''}`)}">${inside}</button>${c&&!go?slot(c):''}`};
  // the same choice the phone offers: the reason first, and breaking a rule is a button of its own
  const slot=(c,alone)=>`<button type="button" class="slot ${c.ok?'ok':'no'}" data-to="${esc(c.id)}" aria-label="${esc(`${c.act}: ${c.name}. ${c.say}`)}">${alone&&c.no?`<span>${esc(c.no)}</span>`:''}${o.drag&&c.no?'':`<b>${c.act}</b>`}</button>`;
  const row=p=>{
    const h=hours(st,p.id),c=ps&&pal[p.id],cells=days.map(d=>{
      const here=st.shifts.filter(s=>s.who===p.id&&s.d===d),w=Object.entries(why).filter(([k])=>+k[0]===d).map(([,v])=>v[p.id]).find(Boolean);
      const free=c&&ps.d===d&&!here.length?slot(c,true):'';
      const note=!here.length&&!free?(w?`<span class="wy">${w}</span>`:dayOff(p,d)?`<span class="of">${dayOff(p,d)}</span>`:''):'';
      return`<div role="cell" class="rc${hd.has(d)?' on':''}">${here.map(s=>block(s,ps?.d===d&&c)).join('')}${free}${note}</div>`}).join('');
    return`<div role="row" class="rr${o.me===p.id?' me':''}" data-p="${p.id}"><div role="rowheader" class="rn"><b>${esc(p.name)}</b><span>${h} h</span></div>${cells}</div>`};
  const open=st.shifts.filter(s=>!s.who&&days.includes(s.d)),cell=d=>{const a=open.filter(s=>s.d===d),t=ps&&ps.d===d&&ps.who&&o.btn;return`<div role="cell" class="rc${hd.has(d)?' on':''}">${a.map(s=>block(s)).join('')}${t&&!a.length?`<button type="button" class="slot ok" data-to="" aria-label="Leave the shift unassigned"><b>Leave empty</b></button>`:''}</div>`};
  return`<div class="rota" role="table" aria-label="Rota for ${esc(st.name)}" style="--n:${days.length}"><div role="row" class="rh"><span role="columnheader" class="rv">${esc(st.name)}</span>${days.map(d=>`<span role="columnheader" class="${hd.has(d)?'on':''}"><abbr title="${DAYS[d]}">${DAYS[d].slice(0,3)}</abbr> <i>${o.mon?dateOf(o.mon,d).getDate():'&nbsp;'}</i></span>`).join('')}</div>
${st.people.map(row).join('\n')}
<div role="row" class="rr none${open.length?' has':''}" data-p=""><div role="rowheader" class="rn"><b>Unassigned</b>${open.length?`<span>${open.length} open</span>`:''}</div>${open.length||(ps&&ps.who&&o.btn)?days.map(cell).join(''):`<div role="cell" class="rc all" aria-colspan="${days.length}"><span>All shifts are covered</span></div>`}</div></div>`;
}
/** The same week on a phone: one day at a time, every shift in words. All days are on the page and `o.day` is the open one; without JS all of them show. */
export function daily(st,o={}){
  const days=[...Array(data.kinds[st.kind].days).keys()],cur=o.day||0,lit=new Set([...(o.hot||[]),...(o.now||[])]),bad=o.bad||{};
  const row=s=>{const p=s.who&&who(st,s.who),w=p&&bad[s.id]&&problems(st,p.id,s)[0];
    return`<li><button type="button" class="ds${lit.has(s.id)?' now':''}${p?'':' free'}${bad[s.id]?' bad':''}" data-s="${s.id}" aria-haspopup="dialog"${o.live?'':' disabled'}><span><b>${hh(s.from)} to ${hh(s.to)}</b>${up(s.say)} shift</span><strong>${p?esc(p.name):'Unassigned'}</strong>${bad[s.id]?`<em>${w?esc(verdict(st,p,s,w)):'Breaks a rule'}</em>`:''}</button></li>`};
  const away=d=>st.people.filter(p=>dayOff(p,d)).map(p=>{const n=dayOff(p,d);return`${esc(p.name)} ${n==='Day off'?'has the day off':n[0]==='B'?n.replace('Busy','is busy'):n.replace('Free','is free')}.`}).join(' ');
  return`<div class="wd" role="group" aria-label="Day" style="--n:${days.length}">${days.map(d=>{const n=st.shifts.filter(s=>s.d===d&&!s.who).length;return`<button type="button" data-day="${d}" aria-pressed="${d===cur}"${o.live?'':' disabled'}><span>${DAYS[d].slice(0,3)} </span><b>${o.mon?dateOf(o.mon,d).getDate():'&nbsp;'}</b>${n?`<i></i><span class="vh">, ${n} unassigned</span>`:''}</button>`}).join('')}</div>
${days.map(d=>`<div class="dd" data-pane="${d}"${d===cur?'':' hidden'}><h2>${DAYS[d]}</h2><ul>${st.shifts.filter(s=>s.d===d).sort((a,b)=>a.from-b.from).map(row).join('')}</ul>${away(d)?`<p>${away(d)}</p>`:''}</div>`).join('\n')}`;
}
/** Everybody who could take shift `id`, with the reason next to the name. People who break no rule come first. */
export function choices(st,id){
  const s=st.shifts.find(x=>x.id===id),from=s.who&&who(st,s.who);
  return st.people.filter(p=>p.id!==s.who).map(p=>{
    const x=st.shifts.find(y=>y.who===p.id&&y.d===s.d),n=apply(st,[{id,to:p.id},...(x?[{id:x.id,to:s.who}]:[])]),w=problems(n,p.id,s)[0],v=x&&from&&problems(n,from.id,x)[0],on=x&&`Working ${hh(x.from)} to ${hh(x.to)}`,ok=!w&&!v&&!(x&&!from);
    return{id:p.id,name:p.name,ok,h:hours(st,p.id),no:!x||from?w?w.t:v?`${from.name}: ${v.t}`:'':'Already on',say:!x?w?verdict(n,p,s,w):`Available, ${hours(st,p.id)} hours this week`:!from?`${on}, that shift would be unassigned`:w?`${on}, ${p.name} ${w.s}`:v?`${on}, ${from.name} ${v.s}`:`${on}, both can swap`,act:x?from?ok?'Swap':'Swap anyway':'Move':w?'Assign anyway':'Assign'}}).sort((a,b)=>b.ok-a.ok||(a.ok?a.h-b.h:0));
}
/** The bottom sheet for one shift: names with reasons, and leaving the shift empty as an action of its own. */
export function sheet(st,id){
  const s=st.shifts.find(x=>x.id===id),n=s.who&&esc(who(st,s.who).name);
  return`<h2 id="sheet-t" tabindex="-1">${DAYS[s.d]} ${s.say} shift</h2><p>${hh(s.from)} to ${hh(s.to)}, ${n?`assigned to ${n}`:'unassigned'}</p><ul>${choices(st,id).map(c=>`<li><button type="button" data-to="${esc(c.id)}"${c.ok?' class="ok"':''}><span><b>${esc(c.name)}</b>${esc(c.say)}</span><i>${c.act}</i></button></li>`).join('')}</ul><div class="sheet-b">${n?`<button type="button" class="btn lite" data-to="">Unassign ${n}</button>`:''}<button type="button" class="btn lite" data-x>Cancel</button></div>`;
}
/** The late shifts of a new week, only to be read: a day and a name. */
export const names=st=>st.shifts.filter(s=>s.k==='close').map(s=>`<li><div><span>${DAYS[s.d].slice(0,3)}</span> ${s.who?`<b>${esc(who(st,s.who).name)}</b>`:'<b aria-hidden="true">?</b><span class="vh">needs cover</span>'}</div></li>`).join('');
/** The week in one line: who has the late shift each day. `on` is the day being talked about. */
export function strip(st,on){
  return[...Array(data.kinds[st.kind].days).keys()].map(d=>{const s=st.shifts.find(x=>x.id===d+'-close'),n=s.who?who(st,s.who).name:'?';
    return`<li><button type="button" data-d="${d}" aria-pressed="${d===on}" aria-label="${esc(dayLabel(st,d))}" disabled>${d===on?'<i class="pill"></i>':''}<span>${DAYS[d].slice(0,3)}</span> <b>${esc(n)}</b></button></li>`}).join('');
}
export const dayLabel=(st,d)=>{const s=st.shifts.find(x=>x.id===d+'-close');return`${DAYS[d].slice(0,3)} ${s.who?`${who(st,s.who).name}, evening shift. Request it off`:'?, evening shift unassigned. Offer to work it'}`};
/** Why each colleague can or cannot take the shift. `q` is the answer of handle(): a dropped shift, or one that was taken back. */
export function verdicts(q,before,id){
  const s=before.shifts.find(x=>x.id===id),me=q.kind==='take'?null:q.r.who,[a,b]=q.moves,t={...q.st,shifts:before.shifts.map(x=>x.id===id?{...x,who:null}:x)},nm=i=>who(before,i).name,x=b&&before.shifts.find(y=>y.id===b.id);
  const rows=before.people.filter(p=>p.id!==me).map(p=>{const w=problems(t,p.id,s)[0];
    return{name:p.name,on:p.id===a?.to,h:hours(q.st,p.id),say:p.id===a?.to?(b?`Available once ${nm(b.to)} takes the ${x.say} shift`:'Gets the shift'):p.id===b?.to?`Takes ${nm(a.to)}'s ${x.say} shift`:w?verdict(t,p,s,w):'Available'}});
  return`<table class="who"><caption>${DAYS[s.d]} evening${a?'':', no one available'}</caption><thead><tr><th scope="col">Person</th><th scope="col">Hours<span> this week</span></th><th scope="col">Result</th></tr></thead><tbody>${rows.sort((x,y)=>y.on-x.on).map(r=>`<tr${r.on?' class="on"':''}><th scope="row">${esc(r.name)}</th><td>${r.h} hours</td><td>${esc(r.say.replace(/'/g,'’'))}</td></tr>`).join('')}</tbody></table>`;
}
/** The message the manager gets about that shift: the result, and what it does to the wages. */
export function notice(q,before,id){
  const s=before.shifts.find(x=>x.id===id),nm=i=>who(before,i).name,[a,b]=q.moves,x=b&&before.shifts.find(y=>y.id===b.id),c=Math.round((cost(q.st)-cost(before))*100)/100,time=`${hh(s.from)} to ${hh(s.to)}`;
  const say=!a?nobody(q,s):q.kind==='take'?`${nm(a.to)} is working after all, ${time}.`:`${nm(a.to)} takes over from ${nm(q.r.who)}, ${time}.${b?` ${nm(b.to)} takes ${nm(a.to)}'s ${x.say} shift.`:''}`;
  return`<p class="we">${esc(`${DAYS[s.d]} evening is ${a?'covered':'not covered'}. ${say} ${c?`Wages this week are ${gbp(cost(q.st))}, ${gbp(Math.abs(c))} ${c>0?'more':'less'} than before.`:`Wages this week stay at ${gbp(cost(q.st))}.`}`.replace(/'/g,'’'))}</p>`;
}
/** What was understood from a message, as four plain fields. `r` is the answer of read(). */
export function facts(r,st){
  const ask={off:'Time off',swap:'Shift swap',give:'Handover',take:'Extra shift',mine:'Own shifts',late:'Late arrival'}[r.kind],whole=r.from<=0&&r.to>=24;
  return[['Person',who(st,r.who).name+(r.other&&ask?` and ${who(st,r.other).name}`:'')],['Request',ask||'Not clear'],['Day',!ask||!r.days.length?'Not given':r.days.length>2?`${r.days.length} days`:r.days.map(d=>r.days.length>1?DAYS[d].slice(0,3):DAYS[d]).join(', ')],['Time',!ask||!r.days.length?'Not given':whole?'All day':r.to>=24?`From ${hh(r.from)}`:r.from<=0?`Until ${hh(r.to)}`:`${hh(r.from)} to ${hh(r.to)}`]].map(([k,v])=>`<div><dt>${k}</dt><dd>${esc(v)}</dd></div>`).join('');
}
/** What has to be covered: the time off from the message, the full shift and the limits. `r` is left out when the shift was picked by hand. */
export function need(st,id,r){
  const s=st.shifts.find(x=>x.id===id),n=r?hit(st,r).length:1,time=r&&(r.from<=0&&r.to>=24?'all day':r.to>=24?`from ${hh(r.from)}`:r.from<=0?`until ${hh(r.to)}`:`${hh(r.from)} to ${hh(r.to)}`);
  return`<dl class="nd">${[...(r?[[`${who(st,r.who).name} is away`,`${DAYS[s.d]}, ${time}`]]:[]),['Full shift to cover',`${r?'':DAYS[s.d]+', '}${hh(s.from)} to ${hh(s.to)}`],['Limits',`${st.rules.max} hours maximum, ${st.rules.rest} hours’ rest`]].map(([k,v])=>`<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join('')}</dl>${n>1?`<p class="nd-p">${n} shifts need cover. This is the first one.</p>`:''}`;
}
/** Every person against every rule for one shift. */
export function matrix(st,id){
  const s=st.shifts.find(x=>x.id===id),asks=s.who,t={...st,shifts:st.shifts.map(x=>x===s?{...s,who:null}:x)},mv=cover(t,t.shifts.find(x=>x.id===id),[asks]),pickd=mv&&mv.length===1?mv[0].to:null,paid=mv?` The shift costs ${gbp(len(s)*who(st,mv[0].to).wage)}.`:'',pass=t.people.filter(p=>p.id!==asks&&!problems(t,p.id,s).length).length,td=(ok,v)=>ok?`<td>${v}</td>`:`<td class="n"><u>${v}</u><span class="vh"> (stops it)</span></td>`;
  return`<table class="mx"><thead><tr><th scope="col">Person</th><th scope="col">${s.skill?data.skills[s.skill].label:'Skill'}</th><th scope="col">Free</th><th scope="col">Rest</th><th scope="col">Hours</th><th scope="col" class="mp">Cost</th></tr></thead><tbody>${st.people.filter(p=>p.id!==asks).map(p=>{const b=Object.fromEntries(problems(t,p.id,s).map(x=>[x.k,x])),g=restAround(t,p.id,s);
    return`<tr class="${p.id===pickd?'win':''}"><th scope="row">${esc(p.name)}${p.id===pickd?' <span>Assigned</span>':''}</th>${td(!b.skill,b.skill?'No':'Yes')}${td(!b.off&&!b.clash,b.clash?'No':b.off?.t||'Yes')}${td(!b.rest,g==null?'All week':g+' h')}${td(!b.hours,`${hours(t,p.id)+len(s)}<span class="lim"> of ${st.rules.max}</span>`)}<td class="mp">${gbp(len(s)*p.wage)}</td></tr>`}).join('')}</tbody></table><p class="mxs">${pickd?pass>1?`${['Two','Three','Four','Five'][pass-2]} people are available. ${esc(who(st,pickd).name)} has the most hours left this week and gets the shift.${paid}`:`${esc(who(st,pickd).name)} is the only person available.${paid}`:mv?`No one is available directly. ${esc(who(st,mv[0].to).name)} can take the shift if ${esc(who(st,mv[1].to).name)} takes ${who(st,mv[0].to).p==='he'?'his':'her'} ${st.shifts.find(y=>y.id===mv[1].id).say} shift.${paid}`:'No one is available. The shift stays unassigned and the manager is told why.'}</p>`;
}
