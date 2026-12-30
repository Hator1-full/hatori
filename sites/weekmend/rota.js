// The whole planner, no DOM: the pages and the node test run the same code.
import data from './data.js';
export {data};
export const DAYS=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'];
const PRO={she:['She','her','stays','has','was','reaches'],he:['He','his','stays','has','was','reaches'],they:['They','their','stay','have','were','reach']};
const pro=p=>PRO[p.p||'they'];
/** 15 -> 3pm, the way a rota on a British kitchen wall says it. */
export const hh=h=>(h%12||12)+(h%24<12?'am':'pm');
export const gbp=n=>'£'+n.toLocaleString('en-GB',{minimumFractionDigits:n%1?2:0,maximumFractionDigits:2});
export const list=a=>a.length<2?a.join(''):a.slice(0,-1).join(', ')+' and '+a.at(-1);
export const who=(st,id)=>st.people.find(p=>p.id===id);
export const len=s=>s.to-s.from;
const start=s=>s.d*24+s.from,end=s=>s.d*24+s.to,on=(st,id)=>st.shifts.filter(s=>s.who===id);
export const hours=(st,id)=>on(st,id).reduce((a,s)=>a+len(s),0);
/** Adds an absence to a list: times of one day that overlap or touch become one. */
export const absent=(off,d,from,to)=>{const hit=off.filter(o=>o.d===d&&o.from<=to&&o.to>=from);return[...off.filter(o=>!hit.includes(o)),{d,from:Math.min(from,...hit.map(o=>o.from)),to:Math.max(to,...hit.map(o=>o.to))}]};
/** What is left of day `d` for this person, all absences together: '', 'Day off', 'Off from 5pm', 'Off until 12pm', 'Free 12pm to 5pm' or 'Busy 10am to 11am'. */
export const dayOff=(p,d)=>{
  const a=p.off.reduce((l,o)=>o.d===d?absent(l,d,o.from,o.to):l,[]).sort((x,y)=>x.from-y.from),z=a.at(-1);if(!z)return'';
  const early=a[0].from<=0,late=z.to>=24;
  return early&&late&&a.length<2?'Day off':early&&late&&a.length===2?`Free ${hh(a[0].to)} to ${hh(z.from)}`:a.length<2&&early?`Off until ${hh(z.to)}`:a.length<2&&late?`Off from ${hh(z.from)}`:`Busy ${a.map(o=>`${hh(o.from)} to ${hh(o.to)}`).join(', ')}`;
};

const nearest=(mine,s)=>mine.filter(x=>x.d!==s.d).map(x=>({by:x.id,gap:start(x)>start(s)?start(x)-end(s):start(s)-end(x)})).sort((a,b)=>a.gap-b.gap)[0];

/** Everything that stops person `id` from working shift `s`. `skip`: shifts they would hand over first. */
export function problems(st,id,s,skip=[]){
  const p=who(st,id),mine=on(st,id).filter(x=>x.id!==s.id&&!skip.includes(x.id)),out=[],{max,rest}=st.rules;
  if(s.skill&&!p.skills.includes(s.skill))out.push({k:'skill',t:data.skills[s.skill].no,s:data.skills[s.skill].lacks});
  const c=mine.find(x=>x.d===s.d);if(c)out.push({k:'clash',by:c.id,t:'Already working',s:`is already on from ${hh(c.from)} to ${hh(c.to)}`});
  const o=p.off.find(o=>o.d===s.d&&o.from<s.to&&o.to>s.from);if(o){const w=dayOff(p,s.d);out.push({k:'off',t:w,s:w==='Day off'?`has ${DAYS[s.d]} off`:w[0]==='F'?`is only f${w.slice(1)}`:`is ${w[0].toLowerCase()+w.slice(1)}`})}
  const r=nearest(mine,s);if(r&&r.gap<rest)out.push({k:'rest',by:r.by,gap:r.gap,t:`Only ${r.gap} h rest`,s:`would get only ${r.gap} hours of rest`});
  const h=mine.reduce((a,x)=>a+len(x),0)+len(s);if(h>max)out.push({k:'hours',h,t:`Over ${max} hours`,s:`would be at ${h} hours`});
  return out;
}
export function apply(st,moves){
  const n=structuredClone(st);
  for(const m of moves){
    const i=n.shifts.findIndex(s=>s.id===m.id),s=n.shifts[i];
    if(m.at)n.shifts.splice(i,1,{...s,to:m.at,who:m.to,id:s.id+'a'},{...s,from:m.at,who:m.and,id:s.id+'b'});else s.who=m.to;
  }
  return n;
}
/** Who can take shift `s`: first one person, then a chain of two moves. Fewest hours goes first. */
export function cover(st,s,not=[]){
  const free=st.people.filter(p=>!not.includes(p.id)).sort((a,b)=>hours(st,a.id)-hours(st,b.id));
  const one=free.find(p=>!problems(st,p.id,s).length);if(one)return[{id:s.id,to:one.id}];
  for(const p of free)for(const x of on(st,p.id)){
    if(problems(st,p.id,s,[x.id]).length)continue;
    const t=apply(st,[{id:s.id,to:p.id},{id:x.id,to:null}]),q=free.find(q=>q!==p&&!problems(t,q.id,x).length);
    if(q)return[{id:s.id,to:p.id},{id:x.id,to:q.id}];
  }
  return null;
}
/** Two people share one shift, at least three hours each. */
export function split(st,s,not=[]){
  const can=(a,b)=>st.people.filter(p=>!not.includes(p.id)&&!problems(st,p.id,{...s,from:a,to:b}).length);
  for(let t=s.from+3;t<=s.to-3;t++)for(const a of can(s.from,t))for(const b of can(t,s.to))if(a!==b)return{id:s.id,at:t,to:a.id,and:b.id};
  return null;
}

// ---------- reading a message ----------
const WD='mon(?:day)?|tue(?:s(?:day)?)?|wed(?:s|nesday)?|thu(?:r(?:s(?:day)?)?)?|fri(?:day)?|sat(?:urday)?|sun(?:day)?',PART='mornings?|afternoons?|evenings?|nights?|weekends?|weeks?|shifts?|lunch(?:time)?|open(?:ing)?|clos(?:e|ing)',DAY_RE=new RegExp(`\\b(${WD})s?\\b`,'g');
const dayNo=w=>['mo','tu','we','th','fr','sa','su'].indexOf(w.slice(0,2)),span=(a,b)=>Array.from({length:Math.max(0,b-a+1)},(_,i)=>a+i);
// greetings and thanks name days and times without asking for anything
const CHAT=/^(morning|afternoon|evening)(?=[,!.]| (all|team|everyone|guys)\b)|\b(good|happy|nice|great|lovely) (morning|afternoon|evening|night|weekend|week|day|(mon|tues|wednes|thurs|fri|satur|sun)day)\b|\b(late|early) (notice|message|reply|text)\b|\bthanks?( you)? for [^,.!;]*/g;
const VAGUE=/\b(except|apart from|instead of|but not|unless|only|maybe|might|perhaps|possibly|probably|depends|either)\b|\bif (?!some|any|you|possible|that|need)|\bback (on|by|for|from)\b/;
// "can't" counts only before a verb about coming to work, a day or a time: "can't wait" and "can't remember" ask for nothing
const CANT=new RegExp(`\\b(?:can'?t|can ?not|couldn'?t|won'?t|unable to|not able to)(?= *(?:$|[^\\w' ])| (?:(?:really|actually|sadly|also|now|even|possibly|unfortunately) )?(?:do|work|make|come|cover|be|close|open|get|manage|help|attend|start|stay|finish|take|have|any|either|on|this|that|the|my|in|at|for|after|before|from|until|till|due|because|as|sorry|today|tomorrow|(?:${WD})s?|${PART})\\b)`,'g');
const STATE=new RegExp(`\\b(?:not free|not available|unavailable|not in|not coming|not around|not working|isn'?t (?:free|available)|(?:ill|sick)(?! of\\b)|unwell|poorly|not (?:feeling )?well|don'?t feel well|flu|fever|busy|(?<!\\b(?:right|straight|far|give|throw|put|take) )away|on holiday|(?<=(?:^|[^\\w' ] *|\\b(?:be|am|are|is|was|im|[^ ]+'(?:s|m|re)|days?|time|all|both|it|that|them|and|or|please|sorry|still|also|booked|(?:${WD})s?|${PART}) ))off|(?:need|want|like|keep|(?:can|could) i have) (?:\\w+ ){1,3}free)\\b`,'g');
// taking over a shift: "cover for me", "take my Friday", but not "take the keys" or "take Friday off"
const WORK=`(?:(?:covers?|fill in|step in|stand in)\\b|(?:takes?|do|have|works?|pick up)(?: (?:over|on|my|the|this|that|next|a|an|your|whole|all|of))* (?:(?:${WD})s?|${PART}|it|mine|one|day)\\b(?!(?: (?:and|or|all|(?:${WD})s?|${PART}))* (?:off|free)\\b))`;
const COVER=new RegExp(`\\b(?:some|any)(?:one|body)(?: (?:else|please|possibly|who|that|to|can|could|would|is|be|able|free|available|happy|willing|kindly|just))* ${WORK}`);
const YES=new RegExp(`\\b(?:(?:i can|i could|i'll|i will|(?:can|could) i|can)(?: (?:also|still|definitely|happily))* (?:${WORK}|(?:work|come|help|be in|be there)\\b)|happy to (?:work|cover|take|do|help)|(?:want|like|love) to work|free|available|extra (?:shift|hours)|more hours|pick up|(?:\\w*day|weekend|morning|afternoon|evening|night)s? (?:is|are|works|would be) (?:fine|ok|okay|good|possible))\\b`);
const ONES="i|you|he|she|it|we|they|there|no ?one|nobody|any\\w+|some\\w+|every\\w+",OWN="the|my|our|your|his|her|their|this|that";
const NOT=/\b(?:do|did|does|is|are|was|have|has|had|would|should|need|must|ca|could|wo)n'?t\b|\b(?:not|cannot|no longer|never)\b/;
const PARTS=[[/\b(mornings?|early|open(?:ing)?|breakfast)\b/,0,12],[/\b(afternoons?|lunch(?:time)?)\b/,12,17],[/\b(evenings?|nights?|late|clos(?:e|ing))\b/,17,24]];
const NUM=['one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve'];
const HOUR="(\\d{1,2})(:00)?(?: ?o'?clock)? ?(am|pm)?(?![\\d:])\\b";
/** "after A" and "before B" as [from, to] on a 24-hour clock, or why they can't be read. 06:00 and 17:00 are literal; an hour without am or pm counts only when one reading makes sense. */
function span24(a,b,half){
  const can=(m,first)=>{const n=+m[1];if(n>24)return[];if(m[3])return n<1||n>12?[]:[n%12+(m[3]==='pm'?12:0)];if(n>=12||m[1][0]==='0'||m[2]&&n>9)return[n];
    return half?[half==='pm'?n+12:n]:first&&!m[2]&&n<7?[n+12]:[n,n+12]};
  const fit=(a?can(a,true):[0]).flatMap(x=>(b?can(b):[24]).map(y=>[x,y])).filter(([x,y])=>x<y);
  return fit.length===1?fit[0]:fit.length?'ampm':'time';
}
const FILL=new RegExp(`\\b(?:hi|hello|hey|sorry|please|unfortunately|sadly|actually|also|still|really|very|just|now|again|feeling|feel|called|calling|in|on|at|for|to|of|the|a|an|my|be|am|is|are|will|would|not|need|want|like|can|could|have|has|having|get|got|take|taking|book|booked|booking|request|requesting|off|days?|time|all|whole|this|next|both|it|that|going|ok|okay|yes|no|too|bit|so|possible|team|guys|(?:${WD})s?|${PART})\\b|[^\\p{L}]+`,'gu');
const NAMED=n=>`(?<![\\p{L}])${n.toLowerCase().replace(/[.*+?^${}()|[\]\\]/g,'\\$&')}(?![\\p{L}])`;
/** Who the words at `i` are about, from the clause before them: me, other (the named colleague), we, else (a son, a boss, the day itself), or '' when nobody is named. `bare`: words such as "ill" or "off", which need a clean start. */
function subject(t,i,name,bare){
  const pre=t.slice(0,i).split(/[,.;:!?]|\b(?:and|but|so|because|since)\b/).at(-1),last=re=>[...pre.matchAll(re)].at(-1)?.index??-1;
  const at={me:last(/\b(?:i|im|me|myself)\b/g),we:last(/\bwe\b/g),other:name?Math.max(last(new RegExp(NAMED(name),'gu')),last(/\b(?:he|she|they)\b/g)):-1,
    else:Math.max(last(new RegExp(`\\b(?:(?:${OWN}) (?!i\\b)\\w+|${name?'it|you|there|every\\w+':'he|she|they|it|you|there|every\\w+'}|(?:${WD})s?|${PART})(?:'s| is| are| was| will| would| has| have| looks| gets| got| can| could) (?:\\w+ ){0,3}$`,'g')),bare?-1:last(new RegExp(`\\b(?:(?:the|my|our|your|his|her|their) (?!(?:${WD}|${PART})\\b)\\w+|it|you|he|she|they|no ?one|nobody|every\\w+) $`,'g'))-(name?.5:0))};
  const[k,v]=Object.entries(at).sort((a,b)=>b[1]-a[1])[0];
  return v>=0?k:bare&&pre.replace(FILL,'')?'else':'';
}
/** Turns a sentence into {kind, who, other, days, from, to, part}. Kinds: off, swap, give, take, mine, late, noday, nowho, unsure.
    Anything that can be read in two ways is `unsure` with a `why`, so the rota never changes on a guess. */
export function read(text,st,sender){
  const t=text.toLowerCase().replace(/[’`´]/g,"'").trim().replace(CHAT,' ').replace(/\bill (?=(take|do|cover|be|work|swap|have|need|pick)\b)/g,"i'll ").replace(new RegExp(`\\b(after|before|from|until|till|to) (${NUM.join('|')})\\b`,'g'),(_,a,w)=>`${a} ${NUM.indexOf(w)+1}`).replace(/\b(noon|midday)\b/g,'12pm').replace(/\b(until|till|to) midnight\b/g,'$1 24');
  const r={kind:'unsure',who:sender,days:[],from:0,to:24},ask=why=>({...r,kind:'unsure',why});
  if(VAGUE.test(t))return ask('vague');
  if(/^(when|what|which|how many|am i|do i|show)\b/.test(t))return{...r,kind:'mine'};
  if(/^(why|who)\b/.test(t))return r;
  // days
  const found=[...t.matchAll(DAY_RE)],no=found.map(m=>dayNo(m[1])),lead=found.length?/\b(until|till|before|after|from|between)\s*$/.exec(t.slice(0,found[0].index))?.[1]:'';let d=[...no],range=false;
  for(let i=0;i+1<found.length;i++){const gap=t.slice(found[i].index+found[i][0].length,found[i+1].index);if(/^\s*(to|till|until|through|-|–|—)\s*$/.test(gap)||lead==='between'&&/^\s*and\s*$/.test(gap)){range=true;if(no[i]>=no[i+1])return ask('vague');d.push(...span(no[i],no[i+1]))}}
  if(found.length===1){const x=no[0];d=/^(until|till|before)$/.test(lead)?span(0,x-1):lead==='after'?span(x+1,6):lead==='from'||/^ onwards?\b/.test(t.slice(found[0].index+found[0][0].length))?span(x,6):d}
  else if(lead&&!(range&&/from|between/.test(lead)))return ask('vague');
  if(/\bweekend\b/.test(t))d.push(5,6);
  if(!found.length&&/\b(all|this|next|whole|entire) week\b/.test(t))d=span(0,6);
  r.days=[...new Set(d)].sort((a,b)=>a-b);
  if(/\bbe ((a|\w+) )?((bit|little|min(ute)?s?|hours?) )?late\b|\brunning (\w+ ){0,3}late\b/.test(t))return{...r,kind:'late'};
  if(/\b(today|tonight|tomorrow)\b/.test(t))return ask('today');
  // part of the day: `part` names a shift, exact hours are taken literally
  const parts=PARTS.map(([re,a,b])=>[re.exec(t),a,b]).filter(x=>x[0]);if(parts.length>1)return ask('each');
  if(parts[0]){[,r.from,r.to]=parts[0];r.part=true}
  const a=new RegExp(`\\b(?:after|from) ${HOUR}`).exec(t),b=new RegExp(`\\b(?:before|until|till|to) ${HOUR}`).exec(t);
  // whatever digits are left are a time we can't read, such as 10:30 or 9-5
  let left=t;for(const m of[a,b])if(m)left=left.replace(m[0],' ');for(const p of st.people)left=left.replace(p.name.toLowerCase(),' ');
  if(/\d|\b(half|quarter|midnight)\b/.test(left))return ask('time');
  if(a||b){const x=span24(a,b,parts[0]?r.from<12?'am':'pm':'');if(x==='ampm'||x==='time')return ask(x);r.part=false;[r.from,r.to]=x}
  const at0=(parts[0]?.[0]||a||b)?.index;if(found.length>1&&at0<found.at(-1).index&&at0>found[0].index)return ask('each');
  // people
  const at=n=>new RegExp(NAMED(n),'u').exec(t),named=st.people.map(p=>[p,at(p.name)]).filter(x=>x[1]&&x[0].id!==sender);
  if(named.length>1)return ask('two');
  const other=named[0],end=other&&other[1].index+other[1][0].length,after=other?t.slice(end):'';
  if(/\b(can'?t|cannot|won'?t|don'?t|not)\b.*\b(swap|switch|trade|exchange)\b/.test(t))return r;
  if(/\b(swap|switch|trade|exchange)\b/.test(t))return!other?{...r,kind:'nowho'}:r.days.length>1?ask('one'):{...r,kind:r.days.length?'swap':'noday',other:other[0].id};
  const nm=other?.[0].name.toLowerCase(),helped=COVER.test(t),free=t.replace(CANT,' ').replace(STATE,'off').replace(/\b(some|any)(one|body)\b[^,.;?]*/g,' '),not=NOT.test(free),helps=/^('ll| can| could| will| said| is (happy|free|available))\b/;
  const crew=st.people.map(p=>NAMED(p.name)).join('|');
  // a question about the rota is not a request to change it
  const asks=new RegExp(`(?:^|[,.;:!?] *|\\b(?:hi|hey|hello|and|but|so|also)(?: \\w+)?,? )(?:(?:is|are|was|were|did|does|do|will|would|should)(?:n'?t)? (?:${ONES}|${OWN}|(?:${WD})|${crew})|(?:has|have) (?:${ONES}|${crew}))(?![\\p{L}])(?! (?:be )?(?:ok|okay|fine|alright|all right|possible|a problem)\\b)[^,.;!?]*`,'u').exec(t)?.[0];
  if(asks&&!helped&&(asks.search(DAY_RE)>=0||asks.search(STATE)>=0))return r;
  if(other&&!NOT.test(t)&&!/\bhave\b.*\boff\b/.test(t)&&(/\b(can|could|would|will) $/.test(t.slice(0,other[1].index))||helps.test(after)||/^ (to )?(covers?|takes?)\b/.test(after))&&new RegExp(`\\b${WORK}`).test(after))
    return/\bi(?:'ll| can| could) \w/.test(t)?ask('mixed'):{...r,kind:r.days.length?'give':'noday',other:other[0].id};
  // time off: who says so, person by person. Words about anybody else are not a request
  const whom=new Set;let prev='me';for(const[i,bare]of[...[...t.matchAll(CANT)].map(m=>[m.index,false]),...[...t.matchAll(STATE)].map(m=>[m.index,true])].sort((x,y)=>x[0]-y[0])){const w=subject(t,i,nm,bare);if(w!=='else')whom.add(prev=w||prev)}
  if(whom.size||helped){
    if(whom.size>1||whom.has('we')||nm&&new RegExp(`${NAMED(nm)} (?:and|&) (?:i|me)\\b|\\b(?:i|me) (?:and|&) ${NAMED(nm)}`,'u').test(t))return ask('two');
    if(YES.test(free)||other&&!whom.has('other')&&helps.test(after))return ask('mixed');
    if(not||/\b(?:can'?t|can ?not|won'?t|couldn'?t) (?:take|have|get|be)\b[^,.;]*\boff\b/.test(t)||r.days.length>1&&/\bor\b/.test(t)&&!/\b(can'?t|can ?not|won'?t|couldn'?t|unable|not)\b/.test(t))return ask('vague');
    // "Hi Tom can't do Friday": Tom may be the one who can't, or the one who is told
    if(whom.has('other')&&new RegExp(`\\b(?:hi|hey|hello|dear) ${NAMED(nm)} `,'u').test(t))return ask('vague');
    if(whom.has('other')||!whom.size&&nm&&new RegExp(`\\bfor ${NAMED(nm)}|${NAMED(nm)}'s`,'u').test(t))r.who=other[0].id;
    return{...r,kind:r.days.length?'off':'noday'};
  }
  if(/\bwhen (?:(?:do|am|will) i|i(?:'m| am| start| work| finish))\b/.test(t))return{...r,kind:'mine'};
  // nobody can offer somebody else's time
  const yes=YES.exec(t);if(yes&&/^(?:me|)$/.test(subject(t,yes.index,nm,false)))return not?ask('mixed'):{...r,kind:r.days.length?'take':'noday'};
  return r;
}
const partWord=r=>r.from===0&&r.to===24?'':r.from===0&&r.to===12?' morning':r.from===12&&r.to===17?' afternoon':r.from===17&&r.to===24?' evening':r.from===0?` before ${hh(r.to)}`:r.to===24?` after ${hh(r.from)}`:` ${hh(r.from)} to ${hh(r.to)}`;

// ---------- answering ----------
export const label=s=>`${DAYS[s.d]} ${s.say} shift`;
function fits(st,p,s){ // one true sentence about why this person can do it; st is the week after the move
  const[He,,stay,has,was,reach]=pro(p),h=hours(st,p.id),before=on(st,p.id).filter(x=>end(x)<=start(s)&&x.id!==s.id).map(end),g=before.length?start(s)-Math.max(...before):99,M=st.rules.max;
  return`${He} ${h<M?`${stay} under ${M} hours`:`${reach} ${M} hours, the limit,`} and ${g<48?`${has} had ${g} hours of rest`:`${was} off the day before`}.`;
}
/** The rule in one plain sentence. */
function refuse(st,p,s,b){
  if(b.k==='rest'){const x=st.shifts.find(y=>y.id===b.by),[a,c]=start(x)<start(s)?[x,s]:[s,x];return`${p.name} would finish at ${hh(a.to)} on ${DAYS[a.d]} and start at ${hh(c.from)} on ${DAYS[c.d]}. That is ${b.gap} hours of rest, and the minimum is ${st.rules.rest}.`}
  if(b.k==='hours')return`${p.name} would be at ${b.h} hours, and the limit is ${st.rules.max}.`;
  return`${p.name} ${b.s}.`;
}
function whyNot(st,s,not){
  const g={};for(const p of st.people)if(!not.includes(p.id)){const b=problems(st,p.id,s)[0];if(b)(g[b.k==='skill'?'skill':p.id]??=[]).push([p,b])}
  return Object.entries(g).map(([k,a])=>k==='skill'&&a.length>1?`${list(a.map(x=>x[0].name))} ${data.skills[s.skill].lackMany}`:`${a[0][0].name} ${a[0][1].s}`).join('; ')+'.';
}
// somebody already on that day needs no second reason
const reason=b=>(b.find(x=>x.k==='clash')||b[0])?.t||'';
export const reasons=(st,s,not=[])=>Object.fromEntries(st.people.filter(p=>!not.includes(p.id)).map(p=>[p.id,reason(problems(st,p.id,s))]));

/** What can still be done about shift `s`, which nobody can take whole. `not`: who can't work it. */
function offer(st,s,not){
  const sp=split(st,s,not),nm=i=>who(st,i).name;
  if(sp)return{say:`No one is free for the whole ${label(s)}. ${nm(sp.to)} can work until ${hh(sp.at)} and ${nm(sp.and)} can take over.`,opts:[{label:`Split between ${nm(sp.to)} and ${nm(sp.and)}`,moves:[sp],say:`${nm(sp.to)} works ${sp.at-s.from} hours and ${nm(sp.and)} works ${s.to-sp.at}. The shift is covered.`}]};
  return{say:`No one can cover the ${label(s)}. ${whyNot(st,s,not)} The manager decides what happens next.`,opts:[]};
}

/** The shifts of the sender that a message touches. */
export const hit=(st,r)=>st.shifts.filter(s=>s.who===r.who&&r.days.includes(s.d)&&s.from<r.to&&s.to>r.from);
/** The one entry point: a message in, a new week and an honest sentence out. */
export function handle(st,text,sender){
  const r=read(text,st,sender),me=who(st,r.who),out={st,r,kind:r.kind,moves:[],why:{},opts:[],ok:false,say:''};
  const no=(say,opts=[])=>Object.assign(out,{say,opts});
  if(r.kind==='mine'){const a=on(st,me.id).sort((x,y)=>start(x)-start(y));return Object.assign(out,{ok:true,say:a.length?`${me.name} is on ${list(a.map(s=>`${DAYS[s.d]} ${hh(s.from)} to ${hh(s.to)}`))}. That is ${hours(st,me.id)} hours.`:`${me.name} has no shifts this week.`})}
  if(r.kind==='late')return no("Being late does not change the rota. If you can't work at all, please say which day and I will look for cover.");
  if(r.kind==='nowho')return no('Please say who you want to swap with, for example "Can I swap Saturday with Ola?"'.replace('Ola',st.people.find(p=>p.id!==sender)?.name||'Ola'));
  if(r.kind==='noday')return no('Please say which day, for example "Can\'t do Friday evening".');
  if(r.kind==='unsure')return no({
    vague:'That message is not clear enough to change the rota. Please send one request, for example "Can\'t do Friday".',
    mixed:'There seem to be two requests in that message. Please send them one at a time, for example "Can\'t do Friday".',
    each:'The times in that message are different for each day. Please send one message for each day.',
    one:'Please name one day for the swap, for example "Can I swap Saturday with Ola?".'.replace('Ola',st.people.find(p=>p.id!==sender)?.name||'Ola'),
    two:'That message mentions two people. Please send one message for each person.',
    today:'Please name the day, for example "Can\'t do Monday".',
    time:'I could not read the time. Please write it in full hours, for example "Can\'t do Friday after 5pm".',
    ampm:'Please add am or pm to the time, for example "Can\'t do Friday after 8pm".'
  }[r.why]||'I could not understand that message, so nothing has changed. You can ask for time off, report sickness or request a swap.');
  const free=who(out.st=structuredClone(st),me.id);

  if(r.kind==='take'){
    // "Friday evening" names the shift, "after 8pm" is meant literally: then the hours must cover all of it
    const open=st.shifts.filter(s=>!s.who&&r.days.includes(s.d)&&s.from<r.to&&s.to>r.from),all=open.filter(s=>r.part?(Math.min(s.to,r.to)-Math.max(s.from,r.from))*2>=len(s):r.from<=s.from&&r.to>=s.to);
    if(open.length&&!all.length){out.st=st;return no(`Thanks, ${me.name}. The ${label(open[0])} runs from ${hh(open[0].from)} to ${hh(open[0].to)} and needs one person for all of it, so nothing has changed.`)}
    for(const x of r.days){const s=r.part&&all.find(s=>s.d===x),a=Math.min(r.from,s?s.from:24),b=Math.max(r.to,s?s.to:0);free.off=free.off.flatMap(o=>o.d!==x||o.to<=a||o.from>=b?[o]:[{...o,to:a},{...o,from:b}].filter(o=>o.to>o.from))}
    const gap=all.find(s=>!problems(out.st,me.id,s).length)||all[0];
    if(!gap)return Object.assign(out,{ok:true,say:`Noted. ${me.name} is free on ${list(r.days.map(x=>DAYS[x]))}${partWord(r)}, and every shift that day is already covered.`});
    const b=problems(out.st,me.id,gap)[0];if(b)return no(`Thanks, but that is not possible. ${refuse(out.st,me,gap,b)}`);
    out.moves=[{id:gap.id,to:me.id}];out.st=apply(out.st,out.moves);return Object.assign(out,{ok:true,say:`${me.name} takes the ${label(gap)}. ${fits(out.st,me,gap)}`});
  }
  const mine=hit(st,r);
  if(r.kind==='swap'||r.kind==='give'){
    const o=who(st,r.other);out.st=st;
    if(!mine.length)return no(`${me.name} isn't on ${list(r.days.map(x=>DAYS[x]))}${partWord(r)}, so there is nothing to hand over.`);
    const s=mine[0],x=r.kind==='swap'&&st.shifts.find(y=>y.who===o.id&&y.d===s.d);
    if(mine.length>1)return no(`That covers ${mine.length} shifts. Name one day and I'll check it with ${o.name}.`);
    const mv=x?[{id:s.id,to:o.id},{id:x.id,to:me.id}]:[{id:s.id,to:o.id}],free1=apply(st,mv.map(m=>({id:m.id,to:null}))),bo=problems(free1,o.id,s)[0],bm=x&&problems(free1,me.id,x)[0];
    if(bo||bm){
      const p=bo?o:me,z=bo?s:x,alt=cover(st,s,[me.id,o.id]);
      return no(`${x?'This swap is not possible.':`${o.name} can't take it.`} ${refuse(free1,p,z,bo||bm)}`,alt&&alt.length===1?[{label:`Give it to ${who(st,alt[0].to).name} instead`,moves:alt,say:`${who(st,alt[0].to).name} takes the ${label(s)}.`}]:[]);
    }
    out.moves=mv;out.st=apply(st,mv);
    return Object.assign(out,{ok:true,say:x?`Swap confirmed. ${o.name} takes the ${label(s)} and ${me.name} takes the ${x.say} one. Both get at least ${st.rules.rest} hours’ rest.`:`${o.name} takes it. ${fits(out.st,o,s)}`});
  }
  // off: note the time, free the shifts, cover them one by one
  for(const d of r.days)free.off=absent(free.off,d,r.from,r.to);
  if(!mine.length)return Object.assign(out,{ok:true,say:`${me.name} isn't on then, so the rota stays as it is. I've noted the time and won't plan ${me.p==='he'?'him':me.p==='she'?'her':'them'} in.`});
  out.st=apply(out.st,mine.map(s=>({id:s.id,to:null})));const done=[],stuck=[];
  for(const s of mine){
    out.why[s.id]=reasons(out.st,s,[me.id]);const mv=cover(out.st,s,[me.id]);
    if(mv){out.st=apply(out.st,mv);out.moves.push(...mv);done.push([s,mv]);if(mv[1])out.why[mv[1].id]={}}else stuck.push(s);
  }
  out.ok=!stuck.length;const say=[];
  if(done.length===1){
    const[s,mv]=done[0],p=who(st,mv[0].to);
    if(mv[1]){const x=st.shifts.find(y=>y.id===mv[1].id),q=who(st,mv[1].to);say.push(`${p.name} takes the ${label(s)}, and ${q.name} takes ${pro(p)[1]} ${x.d===s.d?x.say+' shift':label(x)}. Both stay within ${st.rules.max} hours.`)}
    else say.push(`${p.name} takes ${mine.length>1?DAYS[s.d]:'it'}. ${fits(out.st,p,s)}`);
  }else if(done.length){
    const by={};for(const[,mv]of done)for(const m of mv)(by[m.to]??=new Set).add(DAYS[st.shifts.find(s=>s.id===m.id).d]);const n=Object.entries(by);
    say.push(list(n.map(([id,d])=>`${who(st,id).name} takes ${list([...d])}`))+`. ${n.length===1?'That stays':n.length===2?'Both stay':'All of them stay'} within ${st.rules.max} hours, with at least ${st.rules.rest} hours’ rest.`);
  }
  if(stuck.length){const id=stuck[0].id,x=offer(out.st,out.st.shifts.find(s=>s.id===id),[me.id]);out.opts=x.opts;say.push(stuck.length>1?x.say.replace(/^No one can cover the/,`No one can cover ${stuck.length} of these shifts, starting with the`):x.say)}
  out.say=say.join(' ');return out;
}

/** The same answer the way a colleague would text it: one short line for one dropped shift. `hi` opens it. */
export function brief(q,before,hi='No problem'){
  const me=who(before,q.r.who).name,[a,b]=q.moves,nm=m=>who(before,m.to);
  if(!a)return`Sorry, ${me}. No one else can do it, so I’ve let your manager know.`;
  const x=b&&before.shifts.find(y=>y.id===b.id);
  return`${hi}, ${me}. ${nm(a).name} has it${b?`, and ${nm(b).name} takes ${pro(nm(a))[1]} ${x.d===q.r.days[0]?x.say+' shift':label(x)}`:''}.`;
}

// ---------- making weeks ----------
const shiftsFor=kind=>{const k=data.kinds[kind];return Array.from({length:k.days},(_,d)=>k.shifts.map(s=>({id:`${d}-${s.k}`,d,...s,who:null}))).flat()};
export const example=()=>({kind:'cafe',name:data.kinds.cafe.example,rules:{...data.rules},people:structuredClone(data.people),shifts:shiftsFor('cafe').map(s=>({...s,who:data.week[s.k][s.d]}))});
export function make(kind,name,people){
  let st={kind,name,rules:{...data.rules},people:people.map((p,i)=>({off:[],...p,id:'p'+i})),shifts:shiftsFor(kind)};
  for(const s of st.shifts){const mv=cover(st,s);if(mv)st=apply(st,mv)}
  return st;
}
/** Which shifts nobody has, in one sentence. */
export const needs=st=>{const a=st.shifts.filter(s=>!s.who),n=a.map(s=>`${DAYS[s.d]} ${s.say}`);return!a.length?'':a.length<2?`The ${n[0]} shift needs cover.`:a.length<4?`The ${list(n)} shifts need cover.`:`${a.length} shifts need cover, starting with the ${n[0]} shift.`};
/** Monday of the week after `now`. */
export const nextMonday=(now=new Date)=>{const d=new Date(now.getFullYear(),now.getMonth(),now.getDate());d.setDate(d.getDate()+(8-(d.getDay()||7)));return d};
/** £ a month before VAT. */
export const price=people=>Math.max(0,people-data.price.free)*data.price.person;
