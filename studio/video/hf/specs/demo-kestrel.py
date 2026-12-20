import sys; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, cursor, vo, wt, subs, subs_js, vo_attach, SUB_CSS, HF
# Demo EN 16:9 do portfolio SaaS: fikcyjny produkt Kestrel (faktury). Ciemny świat (zaległe faktury) → logo → aplikacja.
L, T, end = vo('demo-kestrel', 'f', [.45, .35, .4, .35, .45, .2], start=.6)
DUR = round(end + 1.7, 2)
w = lambda i, s: wt(L, T, i, s)
A = dict(inv=w(0, 'invoices'), fri=w(0, 'friday'), meet=w(1, 'meet'), kes=w(1, 'kestrel'), runs=w(1, 'runs'),
         pick=w(2, 'pick'), cli=w(2, 'client'), add=w(2, 'add'), hrs=w(2, 'hours'), hit=w(2, 'hit'), send=w(2, 'send'),
         rem=w(3, 'reminds'), pol=w(3, 'politely'), tim=w(3, 'time'),
         pay=w(4, 'pay'), ping=w(4, 'ping'), mon=w(4, 'money'), acc=w(4, 'account'), k6=w(5, 'kestrel'), paid=w(5, 'paid'))
MARK = '<svg viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#0E7C6B"/><path d="M14 40c10-2 18-8 24-20l12 4c-6 3-10 7-12 12l10 2c-8 6-20 8-34 2z" fill="#F7F7F5"/></svg>'
css = SUB_CSS + r'''
html,body,#reel,#st{width:1920px!important;height:1080px!important}
#lt{position:absolute;inset:0;background:radial-gradient(80% 70% at 50% 40%,#FFFFFF 0%,#F2F3F1 60%,#E6E8E5 100%);opacity:0}
#sub{left:310px;width:1300px;top:928px;font-size:42px}#sub .ln{width:1300px}
#hook{position:absolute;left:0;top:96px;width:1920px;text-align:center;font-size:84px;font-weight:700;letter-spacing:-.03em;color:#F7F7F5}
#hook .r{color:#E8675F}
.card{position:absolute;top:380px;width:400px;height:300px;border-radius:10px;background:#F7F7F5;color:#111213;padding:30px 34px;box-shadow:0 40px 90px rgba(0,0,0,.45)}
.card small{display:block;font-size:24px;color:#5A5C5F}.card b{display:block;font-size:40px;margin-top:6px}.card em{display:block;font-style:normal;font-size:56px;font-weight:700;margin-top:10px;letter-spacing:-.02em}
.card .lt{position:absolute;left:34px;bottom:26px;font-size:24px;color:#B02E28;font-weight:600}
.stamp{position:absolute;right:22px;top:22px;padding:8px 16px;border-radius:4px;box-shadow:inset 0 0 0 4px #C2362F;color:#C2362F;font-size:30px;font-weight:800;letter-spacing:.04em;transform:rotate(-12deg);opacity:0}
#c1{left:300px}#c2{left:760px}#c3{left:1220px}
#big{position:absolute;left:640px;top:380px;height:150px;display:flex;align-items:center;gap:34px;transform-origin:0 0;opacity:0;z-index:40}
#big svg{width:150px;height:150px}#big span{font-size:150px;font-weight:700;letter-spacing:-.04em;color:#111213}
#tag{position:absolute;left:0;top:590px;width:1920px;text-align:center;font-size:64px;font-weight:600;letter-spacing:-.02em;color:#111213;opacity:0}
#foot{position:absolute;left:0;top:780px;width:1920px;display:flex;justify-content:center;align-items:center;gap:18px;font-size:28px;color:#55575A;opacity:0}
#foot img{height:42px}
#wrap{position:absolute;inset:0;perspective:2600px}
#cam{position:absolute;inset:0;transform-origin:50% 40%}
#win{position:absolute;left:280px;top:60px;width:1360px;height:800px;border-radius:14px;background:#FFFFFF;overflow:hidden;box-shadow:0 60px 140px rgba(17,18,19,.22),0 0 0 1px rgba(17,18,19,.07);color:#111213;opacity:0}
#bar{position:absolute;left:0;top:0;width:1360px;height:46px;background:#F1F2F0;box-shadow:inset 0 -1px 0 rgba(17,18,19,.08)}
#bar i{position:absolute;top:17px;width:12px;height:12px;border-radius:50%;background:#D4D6D3}
#bar u{position:absolute;left:520px;top:10px;width:320px;height:26px;border-radius:6px;background:#fff;font-size:16px;line-height:26px;text-align:center;text-decoration:none;color:#77797C}
#side{position:absolute;left:0;top:46px;width:250px;height:754px;background:#F7F8F6;box-shadow:inset -1px 0 0 rgba(17,18,19,.07)}
#slogo{position:absolute;left:30px;top:30px;display:flex;align-items:center;gap:12px;opacity:0}#slogo svg{width:44px;height:44px}#slogo span{font-size:34px;font-weight:700;letter-spacing:-.03em}
.nav{position:absolute;left:18px;width:214px;height:48px;border-radius:8px;font-size:22px;line-height:48px;padding-left:18px;color:#55575A}
.nav.on{background:#E3F0EC;color:#0B5E51;font-weight:600}
#main{position:absolute;left:250px;top:46px;width:1110px;height:754px}
#main h2{position:absolute;left:44px;top:30px;font-size:40px;font-weight:700;letter-spacing:-.02em}
#new{position:absolute;right:44px;top:30px;height:56px;padding:0 26px;border-radius:8px;background:#0E7C6B;color:#fff;font-size:22px;font-weight:600;line-height:56px}
.stat{position:absolute;top:110px;width:330px;height:110px;border-radius:10px;background:#F7F8F6;padding:18px 24px}
.stat small{display:block;font-size:19px;color:#5A5C5F}.stat b{display:block;font-size:42px;font-weight:700;letter-spacing:-.02em;margin-top:4px}
#s1{left:44px}#s2{left:394px}
#tbl{position:absolute;left:44px;top:250px;width:1022px}
.row{position:absolute;left:0;width:1022px;height:76px;display:flex;align-items:center;font-size:22px;box-shadow:inset 0 -1px 0 rgba(17,18,19,.08);background:#fff}
.row span{display:block;padding:0 16px}.c1{width:330px;font-weight:600}.c2{width:170px;color:#5A5C5F}.c3{width:190px;font-weight:600}.c4{width:180px}.c5{width:150px;color:#5A5C5F}
.hd{height:48px;font-size:17px;color:#6A6C6F;font-weight:600}.hd span{font-weight:600}
.pill{position:relative;display:inline-block;height:34px;width:112px;border-radius:17px;font-size:18px;font-weight:600;line-height:34px;text-align:center}
.pill i{position:absolute;inset:0;border-radius:17px;font-style:normal}
.od{background:#FBE7E5;color:#A1261F}.sn{background:#E6ECFA;color:#2A47A8}.pd{background:#DFF2E9;color:#11643F;opacity:0}
#drw{position:absolute;right:0;top:46px;width:500px;height:754px;background:#fff;box-shadow:-30px 0 80px rgba(17,18,19,.14);padding:36px 40px;z-index:20}
#drw h3{font-size:32px;font-weight:700;margin-bottom:26px}
.fl{margin-bottom:22px}.fl small{display:block;font-size:18px;color:#5A5C5F;margin-bottom:8px}
.fl div{height:60px;border-radius:8px;box-shadow:inset 0 0 0 2px rgba(17,18,19,.12);font-size:24px;line-height:60px;padding:0 18px;color:#111213}
#ddl{position:absolute;left:40px;top:196px;width:420px;background:#fff;border-radius:10px;box-shadow:0 24px 60px rgba(17,18,19,.18);padding:8px 0;opacity:0;z-index:5}
#ddl p{font-size:22px;padding:12px 20px}#ddl p.h{background:#E3F0EC}
#tot{display:flex;justify-content:space-between;font-size:24px;color:#5A5C5F;margin:10px 0 26px}#tot b{font-size:40px;color:#111213}
#snd{position:relative;height:64px;border-radius:8px;background:#0E7C6B;color:#fff;font-size:24px;font-weight:600;text-align:center;line-height:64px;overflow:hidden}
#snd i{position:absolute;inset:0;background:#11643F;font-style:normal;opacity:0}
#pop{position:absolute;left:700px;top:330px;width:380px;border-radius:12px;background:#fff;box-shadow:0 30px 70px rgba(17,18,19,.2);padding:24px 26px;opacity:0;z-index:15}
#pop h4{font-size:20px;color:#5A5C5F;font-weight:600;margin-bottom:14px}
.ev{position:relative;padding-left:44px;height:62px;font-size:21px}.ev b{display:block;font-weight:600}.ev small{font-size:17px;color:#6A6C6F}
.ev i{position:absolute;left:0;top:2px;width:28px;height:28px;border-radius:50%;box-shadow:inset 0 0 0 2px #C9CCC8}
.ev i s{position:absolute;inset:0;border-radius:50%;background:#0E7C6B;transform:scale(0)}
.ev i s svg{position:absolute;left:6px;top:7px;width:16px;height:14px}
#toast{position:absolute;right:30px;top:690px;width:400px;border-radius:12px;background:#111213;color:#F7F7F5;padding:18px 22px;display:flex;gap:16px;align-items:center;opacity:0;z-index:25}
#toast svg{width:44px;height:44px;flex:none}#toast small{display:block;font-size:17px;color:#A9ABAD}#toast b{font-size:22px}
.cur svg{width:46px;height:46px}.cur{width:46px;height:46px}
'''
CKS = '<svg viewBox="0 0 36 32"><path d="M4 16l9 9L32 5" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
rows = [('Brightwater', '#1039', '€1,450', 'Mar 2'), ('Moss & Co', '#1040', '€620', 'Mar 5'), ('Ostra Labs', '#1041', '€340', 'Mar 9')]
def row(i, c, top, st='od'):
    n, num, amt, due = c
    lab = {'od': 'Overdue', 'sn': 'Sent'}[st]
    return f'<div class="row" id="r{i}" style="top:{top}px"><span class="c1">{n}</span><span class="c2">{num}</span><span class="c3">{amt}</span><span class="c4"><b class="pill {st}">{lab}<i class="pill pd" id="pd{i}">Paid</i></b></span><span class="c5">{due}</span></div>'
cards = ''.join(f'<div class="card" id="c{i+1}"><small>Invoice {c[1]}</small><b>{c[0]}</b><em>{c[2]}</em><span class="lt" id="lt{i+1}">due {c[3]}</span><div class="stamp" id="sp{i+1}">OVERDUE</div></div>' for i, c in enumerate(rows))
ev = lambda i, b, s: f'<div class="ev"><i><s id="e{i}">{CKS}</s></i><b>{b}</b><small>{s}</small></div>'
body = f'''<div class="dark"></div><div id="lt"></div>
<div id="hook">Still chasing <span class="r">unpaid invoices?</span></div>
{cards}
<div id="wrap"><div id="cam"><div id="win">
 <div id="bar"><i style="left:20px"></i><i style="left:40px"></i><i style="left:60px"></i><u>app.kestrel.example</u></div>
 <div id="side"><div id="slogo">{MARK}<span>Kestrel</span></div>
  <div class="nav" style="top:110px">Dashboard</div><div class="nav on" style="top:164px">Invoices</div><div class="nav" style="top:218px">Clients</div><div class="nav" style="top:272px">Reports</div></div>
 <div id="main"><h2>Invoices</h2><div id="new">+ New invoice</div>
  <div class="stat" id="s1"><small>Received in March</small><b id="rcv">€12,480</b></div>
  <div class="stat" id="s2"><small>Outstanding</small><b id="out">€2,410</b></div>
  <div id="tbl"><div class="row hd" style="top:0"><span class="c1">Client</span><span class="c2">Invoice</span><span class="c3">Amount</span><span class="c4">Status</span><span class="c5">Due</span></div>
   {row(9, ('Halden Studio', '#1042', '€960', 'Mar 28'), 48, 'sn')}
   {''.join(row(i, c, 48 + 76 * i) for i, c in enumerate(rows))}
  </div></div>
 <div id="drw"><h3>New invoice</h3>
  <div class="fl"><small>Client</small><div id="fc"></div></div>
  <div id="ddl"><p>Brightwater</p><p id="oh">Halden Studio</p><p>Moss &amp; Co</p></div>
  <div class="fl"><small>Hours</small><div id="fh"></div></div>
  <div class="fl"><small>Rate</small><div>€80 / hour</div></div>
  <div id="tot"><span>Total</span><b id="tv">€0</b></div>
  <div id="snd">Send invoice<i>Sent ✓</i></div></div>
 <div id="pop"><h4>Invoice #1042</h4>{ev(1, 'Sent to Halden Studio', 'Mar 14, 9:02')}{ev(2, 'Friendly reminder', 'Mar 21, automatic')}{ev(3, 'Due date reminder', 'Mar 28, automatic')}</div>
 <div id="toast">{MARK}<div><small>Payment received</small><b>Halden Studio paid €960</b></div></div>
 {cursor()}
</div></div></div>
<div id="big">{MARK}<span>Kestrel</span></div>
<div id="tag">Get paid while you work.</div>
<div id="foot">Kestrel is a fictional product. Motion demo by <img src="assets/szkico-lockup-dark.svg" alt="szkico"></div>
{subs(L, key=('friday.', 'kestrel,', 'send.', 'politely', 'ping', 'paid'))}'''
js = subs_js(L, T) + f'const A={A},TT={T};' + r'''
const eur=n=>'€'+Math.round(n).toLocaleString('en-US');
const roll=(sel,a,b,t,d=.9)=>{const o={v:a};tl.to(o,{v:b,duration:d,ease:'power2.out',onUpdate:()=>{document.querySelector(sel).textContent=eur(o.v)}},t)};
const C='#cur',R='#rip';
// 1. ciemno: zaległe faktury
bIn('#hook',.1);
['#c1','#c2','#c3'].forEach((s,i)=>tl.fromTo(s,{opacity:0,y:120,rotation:[-6,3,-3][i],scale:.9},{opacity:1,y:0,rotation:[-3,1.5,2][i],scale:1,duration:.9,ease:'expo.out'},.35+i*.14));
[1,2,3].forEach(i=>{tl.fromTo('#sp'+i,{opacity:0,scale:2.2},{opacity:1,scale:1,duration:.22,ease:'power4.in'},A.inv+.05+(i-1)*.28);
 tl.to('#c'+i,{y:6,duration:.06,yoyo:true,repeat:1},A.inv+.27+(i-1)*.28)});
[1,2,3].forEach(i=>{const o={d:3};tl.to(o,{d:[21,17,12][i-1],duration:.8,ease:'power1.in',onUpdate:()=>{document.querySelector('#lt'+i).textContent=Math.round(o.d)+' days late'}},A.fri-.3)});
// 2. przejście: jasny świat, logo, okno aplikacji
const X=TT[1]-.35;
bOut('#hook',X-.1);
tl.to('#lt',{opacity:1,duration:.7,ease:'power2.inOut'},X);
['#c1','#c2','#c3'].forEach((s,i)=>tl.to(s,{opacity:0,y:-60,scale:.7,filter:'blur(14px)',duration:.5,ease:'expo.in'},X-.05+i*.05));
tl.set('#sub',{color:'#111213'},X+.4);
tl.fromTo('#big',{opacity:0,scale:.6,y:30},{opacity:1,scale:1,y:0,duration:.7,ease:'back.out(1.6)'},A.kes-.15);
tl.fromTo('#win',{opacity:0,y:260,rotationX:24,rotationY:-14,z:-300},{opacity:1,y:0,rotationX:0,rotationY:0,z:0,duration:1.3,ease:'expo.out'},A.runs-.35);
tl.to('#big',{x:-330,y:-284,scale:.229,duration:.8,ease:'power3.inOut'},A.runs-.15);
tl.set('#slogo',{opacity:1},A.runs+.65);tl.set('#big',{opacity:0},A.runs+.66);
tl.fromTo('#tbl .row:not(#r9)',{opacity:0,y:24},{opacity:1,y:0,duration:.5,stagger:.08,ease:'expo.out'},A.runs+.1);
tl.set('#r9',{opacity:0},0);
tl.fromTo('.stat',{opacity:0,y:20},{opacity:1,y:0,duration:.5,stagger:.1,ease:'expo.out'},A.runs+.2);
// 3. nowa faktura
tl.set("#drw",{x:520},0);tl.set(C,{x:900,y:640,opacity:0},0);tl.to(C,{opacity:1,duration:.2},A.pick-.9);
mv(C,1240,100,A.pick-.75,.7);clk(C,R,A.pick-.02);
tl.to('#drw',{x:0,duration:.6,ease:'expo.out'},A.pick+.08);
mv(C,1080,190,A.pick+.35,.55);clk(C,R,A.cli-.25);
tl.fromTo('#ddl',{opacity:0,y:-10},{opacity:1,y:0,duration:.22,ease:'expo.out'},A.cli-.18);
mv(C,1040,262,A.cli-.1,.35);tl.set('#oh',{className:'h'},A.cli+.2);clk(C,R,A.cli+.3);
tl.to('#ddl',{opacity:0,duration:.15},A.cli+.42);tl.call(()=>{},null,A.cli+.42);
typeIn(document.querySelector('#fc'),'Halden Studio',A.cli+.4,60);
mv(C,1080,300,A.cli+.5,.4);clk(C,R,A.add-.1);
typeIn(document.querySelector('#fh'),'12',A.add+.05,8);
roll('#tv',0,960,A.hrs-.05,.7);
mv(C,1110,640,A.hrs+.15,.55);clk(C,R,A.send-.05);
tl.to('#snd i',{opacity:1,duration:.15},A.send+.05);
tl.to('#drw',{x:520,duration:.5,ease:'expo.in'},A.send+.55);
tl.to(C,{opacity:0,duration:.2},A.send+.6);
tl.to('#tbl .row:not(.hd):not(#r9)',{y:'+=76',duration:.5,ease:'power3.inOut'},A.send+.95);
tl.fromTo('#r9',{opacity:0,x:-30},{opacity:1,x:0,duration:.5,ease:'expo.out'},A.send+1.1);
roll('#out',2410,3370,A.send+1.1,.6);
// 4. przypomnienia: najazd kamery na wiersz + oś czasu
tl.to('#cam',{scale:1.42,x:-180,y:60,duration:1.1,ease:'power3.inOut'},TT[3]-.35);
tl.fromTo('#pop',{opacity:0,x:-30,scale:.95},{opacity:1,x:0,scale:1,duration:.5,ease:'expo.out'},TT[3]-.05);
[['#e1',TT[3]+.1],['#e2',A.pol-.05],['#e3',A.tim-.1]].forEach(([s,t])=>tl.fromTo(s,{scale:0},{scale:1,duration:.35,ease:'back.out(2.4)'},t));
// 5. płatność
tl.to('#pop',{opacity:0,x:20,duration:.3,ease:'expo.in'},A.pay-.35);
tl.to('#cam',{scale:1,x:0,y:0,duration:.9,ease:'power3.inOut'},A.pay-.3);
tl.to('#pd9',{opacity:1,duration:.2},A.pay+.15);tl.fromTo('#r9 .pill',{scale:1},{scale:1.12,duration:.12,yoyo:true,repeat:1},A.pay+.15);
tl.fromTo('#toast',{opacity:0,y:30},{opacity:1,y:0,duration:.45,ease:'back.out(1.8)'},A.ping-.08);
roll('#rcv',12480,13440,A.mon-.1,.8);roll('#out',3370,2410,A.mon-.1,.8);
[0,1,2].forEach(i=>{tl.to('#pd'+i,{opacity:1,duration:.2},A.acc-.2+i*.16);tl.fromTo('#r'+i+' .pill',{scale:1},{scale:1.12,duration:.12,yoyo:true,repeat:1},A.acc-.2+i*.16)});
roll('#rcv',13440,15850,A.acc,.9);roll('#out',2410,0,A.acc,.9);
tl.to('#toast',{opacity:0,y:-20,duration:.3},A.acc+.6);
// 6. finał
const F=TT[5]-.25;
tl.to('#win',{opacity:0,scale:.9,y:-40,filter:'blur(10px)',duration:.6,ease:'expo.in'},F-.25);
tl.set('#big',{x:0,y:-60,scale:.6},F);
tl.to('#big',{opacity:1,y:-60,scale:1,duration:.8,ease:'expo.out'},F+.1);
bIn('#tag',A.paid-.25,{y:30});
tl.fromTo('#foot',{opacity:0},{opacity:1,duration:.6},A.paid+.6);
tl.set(['#win','#cam','#pop','#toast','#drw'],{opacity:0},F+.45);
'''
sfx = [('stamp', round(A['inv'] + .25 + i * .28, 2), .5, .35) for i in range(3)] + [
    ('whoosh', round(T[1] - .4, 2), .8, .3), ('pop', round(A['kes'] - .1, 2), .4, .3),
    ('click', round(A['pick'] - .02, 2), .3, .4), ('click', round(A['cli'] - .25, 2), .3, .4), ('click', round(A['cli'] + .3, 2), .3, .4),
    ('type', round(A['cli'] + .4, 2), .3, .25), ('click', round(A['send'] - .05, 2), .3, .4), ('whoosh', round(A['send'] + .55, 2), .6, .2),
    ('t_tick', round(T[3] + .1, 2), .3, .3), ('t_tick', round(A['pol'] - .05, 2), .3, .3), ('t_tick', round(A['tim'] - .1, 2), .3, .3),
    ('ding', round(A['ping'] - .08, 2), 1.2, .35), ('whoosh', round(T[5] - .45, 2), .8, .25), ('t_impact', round(T[5] - .1, 2), 1.2, .25)]
build('demo-kestrel', 'Kestrel: product demo', DUR, css, body, js, sfx=sfx, music=('hinacc0-for-presentation', 0, .16))
vo_attach('demo-kestrel', 'demo-kestrel', 'f', L, T)
p = HF / 'demo-kestrel/index.html'
p.write_text(p.read_text().replace('data-width="1080" data-height="1920"', 'data-width="1920" data-height="1080"').replace('lang="pl"', 'lang="en"'))
