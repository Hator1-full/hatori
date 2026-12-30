// Draws the rota as HTML text. build.py runs it in node for the static pages, site.js runs it in the browser.
import {data,DAYS,hours,who,hh,dayOff} from './rota.js';
export const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const days=st=>[...Array(data.kinds[st.kind].days).keys()],dateOf=(mon,d)=>new Date(mon.getFullYear(),mon.getMonth(),mon.getDate()+d),time=s=>`${hh(s.from)}–${hh(s.to)}`;
const say=(s,n)=>n?`${n}, ${DAYS[s.d]} ${s.say} shift, ${hh(s.from)} to ${hh(s.to)}. Ask for it off`:'';
/** One person a row. opts: now [ids just moved], why {shift:{person:reason}}, mon (Date of day 0) */
export function board(st,{now=[],why={},mon}={}){
  const D=days(st),open=st.shifts.filter(s=>!s.who),hd=new Set(Object.keys(why).map(k=>+k[0]));
  const block=s=>{const n=s.who&&who(st,s.who).name,tag=n?'button type="button" disabled':'div';
    return`<${tag} class="sh ${s.k}${now.includes(s.id)?' now':''}" data-s="${s.id}"${n?` aria-label="${esc(say(s,n))}"`:''}><b>${esc(s.name)}</b><small>${time(s)}</small></${n?'button':'div'}>`};
  const cell=(d,p)=>{const here=st.shifts.filter(s=>s.who===p.id&&s.d===d),w=Object.entries(why).filter(([k])=>+k[0]===d).map(([,v])=>v[p.id]).find(Boolean),of=dayOff(p,d);
    return`<div role="cell" class="rc">${here.map(block).join('')||(of?`<span class="of">${of}</span>`:w?`<span class="of wy">${w}</span>`:'')}</div>`};
  return`<div class="rota" role="table" aria-label="Rota for ${esc(st.name)}" style="--n:${D.length}"><div role="row" class="rh"><span role="columnheader"><span class="vh">Person</span></span>${D.map(d=>`<span role="columnheader"${hd.has(d)?' class="on"':''}>${DAYS[d].slice(0,3)}${mon?` ${dateOf(mon,d).getDate()}`:''}</span>`).join('')}</div>
${st.people.map(p=>`<div role="row" class="rr" data-p="${p.id}"><div role="rowheader" class="rn"><b>${esc(p.name)}</b><span>${hours(st,p.id)} h</span></div>${D.map(d=>cell(d,p)).join('')}</div>`).join('\n')}${open.length?`
<div role="row" class="rr none" data-p=""><div role="rowheader" class="rn"><b>No one yet</b></div>${D.map(d=>`<div role="cell" class="rc">${open.filter(s=>s.d===d).map(block).join('')}</div>`).join('')}</div>`:''}</div>`;
}
/** The same week on a phone: one day at a time. All days are on the page and `day` is the open one; without JS all of them show. `was`: who had a shift a moment ago. */
export function daily(st,{now=[],was={},day=0,mon}={}){
  const D=days(st);
  const row=s=>{const n=s.who&&who(st,s.who).name,o=was[s.id],lit=now.includes(s.id),tag=n?'button type="button" disabled':'div';
    return`<li><${tag} class="ds${lit?' now':''}${n?'':' free'}" data-s="${s.id}"${n?` aria-label="${esc(say(s,n))}"`:''}><span><b>${esc(s.name)}</b>${time(s)}</span><strong>${lit&&o?`<span class="o" aria-hidden="true">${esc(o)}</span>`:''}<span class="i">${n?esc(n):'No one yet'}</span></strong></${n?'button':'div'}></li>`};
  return`<div class="wd" role="group" aria-label="Day" style="--n:${D.length}">${D.map(d=>{const n=st.shifts.filter(s=>s.d===d&&!s.who).length;return`<button type="button" data-day="${d}" aria-pressed="${d===day}" disabled>${DAYS[d].slice(0,3)}${mon?`<b>${dateOf(mon,d).getDate()}</b>`:''}${n?`<i></i><span class="vh">, ${n} not covered</span>`:''}</button>`}).join('')}</div>
${D.map(d=>`<div class="dd" data-pane="${d}"${d===day?'':' hidden'}><h2 class="vh">${DAYS[d]}</h2><ul>${st.shifts.filter(s=>s.d===d).sort((a,b)=>a.from-b.from).map(row).join('')}</ul></div>`).join('\n')}`;
}
