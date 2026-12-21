import sys; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, cursor, vo, wt, subs, subs_js, vo_attach, SUB_CSS, HF
# Demo EN 16:9 (portfolio SaaS), v2. Fikcyjny Kestrel. Ciągłość: 3 zaległe faktury → zlewają się w znak logo → logo leci do
# paska bocznego, aplikacja buduje się wokół → kamera 3D jedzie za kursorem → wszystko zwija się z powrotem w znak.
# Pozycje kursora i kamery liczone w JS z układu elementów (offset), nie na oko; tools/check_clicks.js sprawdza trafienia.
L, T, end = vo('demo-kestrel', 'f', [.55, .75, 1.3, .55, .6, .2], start=.6)
DUR = round(end + 1.9, 2)
w = lambda i, s: wt(L, T, i, s)
A = dict(inv=w(0, 'invoices'), fri=w(0, 'friday'), kes=w(1, 'kestrel'), runs=w(1, 'runs'),
         pick=w(2, 'pick'), cli=w(2, 'client'), add=w(2, 'add'), hrs=w(2, 'hours'), send=w(2, 'send'),
         pol=w(3, 'politely'), tim=w(3, 'time'), pay=w(4, 'pay'), ping=w(4, 'ping'), mon=w(4, 'money'), acc=w(4, 'account'), paid=w(5, 'paid'))
MARK = '<svg viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#0E7C6B"/><path d="M14 40c10-2 18-8 24-20l12 4c-6 3-10 7-12 12l10 2c-8 6-20 8-34 2z" fill="#F7F7F5"/></svg>'
ICO = {'d': '<path d="M3 3h7v7H3zM14 3h7v4h-7zM14 11h7v10h-7zM3 14h7v7H3z"/>', 'i': '<path d="M6 2h9l5 5v15H6zM14 2v6h6M9 13h8M9 17h6"/>',
       'c': '<path d="M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM2 21c0-4 3-7 7-7s7 3 7 7M17 11a3 3 0 1 0 0-6M22 21c0-3-2-6-5-6"/>',
       'p': '<path d="M2 6h20v12H2zM2 10h20M6 15h4"/>', 'r': '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>'}
ico = lambda k: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">{ICO[k]}</svg>'
CKS = '<svg viewBox="0 0 36 32"><path d="M4 16l9 9L32 5" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
css = SUB_CSS + r'''
html,body,#reel,#st{width:1920px!important;height:1080px!important}
#lt{position:absolute;inset:0;background:radial-gradient(70% 80% at 50% 35%,#FFFFFF 0%,#EEF1EE 58%,#DCE2DE 100%);opacity:0}
#floor{position:absolute;left:260px;top:880px;width:1400px;height:120px;border-radius:50%;background:radial-gradient(closest-side,rgba(17,40,34,.22),rgba(17,40,34,0));opacity:0}
#sb{position:absolute;left:0;top:900px;width:1920px;height:180px;z-index:29;opacity:0;background:linear-gradient(rgba(232,237,234,0),rgba(232,237,234,.94) 45%,#E4E9E6)}
#sub{left:160px;width:1600px;top:978px;font-size:40px;z-index:31}#sub .ln{width:1600px}
#hook{position:absolute;left:0;top:110px;width:1920px;text-align:center;font-size:88px;font-weight:700;letter-spacing:-.035em;color:#F7F7F5;line-height:1.05}
#hook .r{color:#E8675F}
#pile{position:absolute;inset:0;perspective:1800px}
.card{position:absolute;top:380px;width:420px;height:300px;border-radius:14px;background:#F7F7F5;color:#111213;padding:30px 34px;box-shadow:0 50px 110px rgba(0,0,0,.5)}
.card small{display:block;font-size:24px;color:#5A5C5F}.card b{display:block;font-size:42px;margin-top:6px;letter-spacing:-.02em}.card em{display:block;font-style:normal;font-size:60px;font-weight:700;margin-top:8px;letter-spacing:-.03em}
.card .lt{position:absolute;left:34px;bottom:28px;font-size:24px;color:#B02E28;font-weight:600}
.stamp{position:absolute;right:22px;top:22px;padding:8px 16px;border-radius:4px;box-shadow:inset 0 0 0 4px #C2362F;color:#C2362F;font-size:28px;font-weight:800;letter-spacing:.05em;transform:rotate(-12deg);opacity:0}
#c1{left:280px}#c2{left:750px}#c3{left:1220px}
#big{position:absolute;left:0;top:0;height:160px;display:flex;align-items:center;gap:36px;transform-origin:0 0;z-index:40}
#bm{width:160px;height:160px;flex:none;opacity:0}#bm svg{width:160px;height:160px}
#bw{overflow:hidden;height:180px;display:flex;align-items:center}#bw span{display:block;font-size:160px;font-weight:700;letter-spacing:-.045em;color:#111213;line-height:1}
#tag{position:absolute;left:0;top:640px;width:1920px;text-align:center;font-size:66px;font-weight:600;letter-spacing:-.025em;color:#111213}
#tag .m{display:inline-block;overflow:hidden;vertical-align:top;padding:0 .12em;height:1.25em}#tag .m i{display:block;font-style:normal}
#foot{position:absolute;left:0;top:800px;width:1920px;display:flex;justify-content:center;align-items:center;gap:16px;font-size:26px;color:#55575A;opacity:0}
#foot img{height:40px}
#wrap{position:absolute;inset:0;perspective:2400px;perspective-origin:50% 40%}
#cam{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0}
#win{position:absolute;left:160px;top:56px;width:1600px;height:860px;border-radius:16px;background:#FFFFFF;overflow:hidden;color:#111213;opacity:0;
 box-shadow:0 2px 4px rgba(17,40,34,.06),0 30px 60px rgba(17,40,34,.12),0 80px 160px rgba(17,40,34,.16),0 0 0 1px rgba(17,40,34,.08)}
#bar{position:absolute;left:0;top:0;width:1600px;height:44px;background:#F3F5F3;box-shadow:inset 0 -1px 0 rgba(17,18,19,.07)}
#bar i{position:absolute;top:16px;width:12px;height:12px;border-radius:50%;background:#D3D7D4}
#bar u{position:absolute;left:620px;top:9px;width:360px;height:26px;border-radius:7px;background:#fff;font-size:15px;line-height:26px;text-align:center;text-decoration:none;color:#7A7D80}
#side{position:absolute;left:0;top:44px;width:260px;height:816px;background:#F7F9F7;box-shadow:inset -1px 0 0 rgba(17,18,19,.06)}
#slogo{position:absolute;left:28px;top:26px;height:44px;display:flex;align-items:center;gap:12px;opacity:0}#slogo .mk{width:44px;height:44px}#slogo .mk svg{width:44px;height:44px}
#slogo span{font-size:30px;font-weight:700;letter-spacing:-.03em}
.nav{position:absolute;left:16px;width:228px;height:46px;border-radius:9px;font-size:20px;line-height:46px;padding-left:52px;color:#55585B}
.nav svg{position:absolute;left:18px;top:13px;width:20px;height:20px}
.nav.on{background:#E2F0EC;color:#0B5E51;font-weight:600}
#ws{position:absolute;left:16px;bottom:20px;width:228px;height:60px;border-radius:10px;background:#fff;box-shadow:0 0 0 1px rgba(17,18,19,.07);font-size:18px;padding:10px 0 0 62px;line-height:1.2}
#ws i{position:absolute;left:12px;top:12px;width:36px;height:36px;border-radius:9px;background:#111213;color:#fff;font-style:normal;font-weight:700;text-align:center;line-height:36px;font-size:16px}
#ws small{display:block;color:#7A7D80;font-size:15px}
#main{position:absolute;left:260px;top:44px;width:1340px;height:816px}
#srch{position:absolute;left:44px;top:22px;width:420px;height:46px;border-radius:10px;background:#F3F5F3;font-size:18px;line-height:46px;padding-left:46px;color:#8A8D90}
#srch svg{position:absolute;left:16px;top:14px;width:18px;height:18px}
#av{position:absolute;right:44px;top:24px;width:42px;height:42px;border-radius:50%;background:#C9D8D2;color:#0B5E51;font-weight:700;text-align:center;line-height:42px;font-size:17px}
#main h2{position:absolute;left:44px;top:96px;font-size:40px;font-weight:700;letter-spacing:-.025em}
#new{position:absolute;right:44px;top:94px;height:54px;padding:0 24px;border-radius:9px;background:#0E7C6B;color:#fff;font-size:20px;font-weight:600;line-height:54px;overflow:hidden}
#new i{position:absolute;inset:0;background:#0A5F52;opacity:0}#new span{position:relative}
.stat{position:absolute;top:172px;width:404px;height:128px;border-radius:12px;background:#F7F9F7;padding:18px 24px;overflow:hidden}
.stat small{display:block;font-size:17px;color:#5A5D60}.stat b{display:block;font-size:42px;font-weight:700;letter-spacing:-.025em;margin-top:4px}
.stat svg{position:absolute;right:20px;bottom:22px;width:150px;height:50px}
#s1{left:44px}#s2{left:468px}#s3{left:892px}
#ok2{position:absolute;inset:0;padding:18px 24px;background:#E3F3EB;opacity:0}#ok2 b{color:#11643F}
#tbl{position:absolute;left:44px;top:322px;width:1252px}
.row{position:absolute;left:0;width:1252px;height:64px;display:flex;align-items:center;font-size:20px;box-shadow:inset 0 -1px 0 rgba(17,18,19,.07);background:#fff}
.row>span{display:block;padding:0 14px;white-space:nowrap}.c1{width:380px;font-weight:600;display:flex!important;align-items:center;gap:14px}.c2{width:170px;color:#5A5D60}.c3{width:190px;font-weight:600}.c4{width:210px}.c5{width:180px;color:#5A5D60}.c6{width:120px;color:#9A9DA0}
.ai{width:34px;height:34px;border-radius:50%;flex:none;font-size:14px;font-weight:700;color:#fff;text-align:center;line-height:34px}
.hd{height:42px;font-size:15px;color:#74777A;font-weight:600;background:#fff}.hd>span{font-weight:600}
.pill{position:relative;display:inline-block;height:32px;width:110px;border-radius:16px;font-size:17px;font-weight:600;line-height:32px;text-align:center;overflow:hidden}
.pill i{position:absolute;inset:0;font-style:normal}
.od{background:#FBE7E5;color:#A1261F}.sn{background:#E6ECFA;color:#2A47A8}.pd{background:#DCF1E6;color:#11643F}.pill i.pd{opacity:0}
#hl{position:absolute;inset:0;background:#E9F5F1;opacity:0}
#drw{position:absolute;left:1080px;top:44px;width:520px;height:816px;background:#fff;box-shadow:-30px 0 80px rgba(17,40,34,.14);padding:34px 40px;z-index:20}
#drw h3{font-size:30px;font-weight:700;letter-spacing:-.02em;margin-bottom:24px}
.fl{position:relative;margin-bottom:20px}.fl small{display:block;font-size:17px;color:#5A5D60;margin-bottom:8px}
.fld{position:relative;height:58px;border-radius:9px;box-shadow:inset 0 0 0 1.5px rgba(17,18,19,.14);font-size:22px;line-height:58px;padding:0 18px;color:#111213;display:flex;align-items:center;gap:12px}
.fld .ring{position:absolute;inset:-4px;border-radius:12px;box-shadow:0 0 0 3px rgba(14,124,107,.35),inset 0 0 0 2px #0E7C6B;opacity:0}
.fld .ph{color:#9A9DA0}.fld .ai{width:30px;height:30px;line-height:30px;font-size:13px}
.car{display:inline-block;width:2px;height:28px;background:#0E7C6B;margin-left:2px;opacity:0}
#ddl{position:absolute;left:0;top:92px;width:440px;background:#fff;border-radius:12px;box-shadow:0 24px 60px rgba(17,40,34,.18),0 0 0 1px rgba(17,18,19,.06);padding:8px;opacity:0;z-index:5}
#ddl p{position:relative;font-size:20px;height:54px;padding:0 14px;display:flex;align-items:center;gap:12px;border-radius:8px}
#hov{position:absolute;left:8px;top:8px;width:424px;height:54px;border-radius:8px;background:#E2F0EC}
.li{display:flex;justify-content:space-between;font-size:19px;color:#5A5D60;padding:14px 0;box-shadow:inset 0 -1px 0 rgba(17,18,19,.07)}
#tot{display:flex;justify-content:space-between;align-items:baseline;font-size:22px;color:#5A5D60;margin:20px 0 24px}#tot b{font-size:44px;color:#111213;letter-spacing:-.03em}
#snd{position:relative;height:62px;border-radius:9px;background:#0E7C6B;color:#fff;font-size:22px;font-weight:600;text-align:center;line-height:62px;overflow:hidden}
#snd .hv{position:absolute;inset:0;background:#0A5F52;opacity:0}#snd span{position:relative}
#snd .ok{position:absolute;inset:0;background:#11643F;clip-path:inset(0 100% 0 0);display:flex;align-items:center;justify-content:center;gap:12px}
#snd .ok svg{width:24px;height:22px}
#pop{position:absolute;left:0;top:0;width:390px;border-radius:14px;background:#fff;box-shadow:0 30px 80px rgba(17,40,34,.2),0 0 0 1px rgba(17,18,19,.06);padding:22px 24px 8px;opacity:0;z-index:15}
#pop h4{font-size:17px;color:#5A5D60;font-weight:600;margin-bottom:16px}
.ev{position:relative;padding-left:46px;height:70px;font-size:20px}.ev b{display:block;font-weight:600}.ev small{font-size:16px;color:#74777A}
.ev i{position:absolute;left:0;top:0;width:28px;height:28px;border-radius:50%;box-shadow:inset 0 0 0 2px #CBD0CD;background:#fff}
.ev i s{position:absolute;inset:0;border-radius:50%;background:#0E7C6B;transform:scale(0)}
.ev i s svg{position:absolute;left:7px;top:8px;width:14px;height:12px}
.vl{position:absolute;left:13px;top:30px;width:2px;height:40px;background:#0E7C6B;transform:scaleY(0);transform-origin:50% 0}
#mail{position:absolute;left:0;top:0;width:390px;border-radius:12px;background:#fff;box-shadow:0 24px 60px rgba(17,40,34,.18),0 0 0 1px rgba(17,18,19,.06);padding:18px 22px;opacity:0;z-index:16;font-size:17px;line-height:1.45;color:#3A3D40}
#mail b{display:block;font-size:18px;color:#111213;margin-bottom:6px}#mail small{display:block;color:#8A8D90;font-size:14px;margin-bottom:8px}
#toast{position:absolute;right:36px;bottom:36px;width:420px;border-radius:14px;background:#111213;color:#F7F7F5;padding:18px 22px;display:flex;gap:16px;align-items:center;opacity:0;z-index:25;box-shadow:0 30px 70px rgba(17,18,19,.35)}
#toast .mk{width:44px;height:44px;flex:none}#toast .mk svg{width:44px;height:44px}#toast small{display:block;font-size:16px;color:#A9ABAD}#toast b{font-size:21px}
.cur{width:46px;height:46px;pointer-events:none}.cur svg{width:46px;height:46px}
.rip{left:-46px;top:-46px}
#bw span{width:470px}#new{width:178px;padding:0!important;text-align:center}
#drw h3{height:40px;line-height:40px}.fl small{height:22px;line-height:22px}.li{height:50px;line-height:50px;padding:0!important}#tot{height:56px}#pop h4{height:22px;line-height:22px}
#tag,#foot,#big,#sb,#sub,#hook,#pile,#floor,#lt{pointer-events:none}
'''
AVC = {'Brightwater': '#3E6FB0', 'Moss & Co': '#5E8A4A', 'Ostra Labs': '#A0623B', 'Halden Studio': '#7A4FA0', 'Linden Bakery': '#B08A2E', 'Juniper Dental': '#2F8C8C', 'Coast Ferry': '#4A5A8A'}
ini = lambda n: ''.join(p[0] for p in n.replace('&', '').split()[:2]).upper()
av = lambda n: f'<i class="ai" style="background:{AVC[n]}">{ini(n)}</i>'
OD = [('Brightwater', '#1039', '€1,450', 'Mar 2'), ('Moss & Co', '#1040', '€620', 'Mar 5'), ('Ostra Labs', '#1041', '€340', 'Mar 9')]
PD = [('Linden Bakery', '#1036', '€1,200', 'Feb 26'), ('Juniper Dental', '#1037', '€890', 'Feb 27'), ('Coast Ferry', '#1038', '€2,300', 'Feb 28')]
def row(rid, c, top, st):
    n, num, amt, due = c
    lab = {'od': 'Overdue', 'sn': 'Sent', 'pd': 'Paid'}[st]
    tail = '' if st == 'pd' else f'<i class="pd" id="p{rid}">Paid</i>'
    hl = '<i id="hl"></i>' if rid == 'h' else ''
    return f'<div class="row" id="r{rid}" style="top:{top}px">{hl}<span class="c1">{av(n)}{n}</span><span class="c2">{num}</span><span class="c3">{amt}</span><span class="c4"><b class="pill {st}" id="pl{rid}">{lab}{tail}</b></span><span class="c5">{due}</span><span class="c6">···</span></div>'
rows = row('h', ('Halden Studio', '#1042', '€960', 'Mar 28'), 42, 'sn') + ''.join(row(i, c, 42 + 64 * i, 'od') for i, c in enumerate(OD)) + ''.join(row(3 + i, c, 42 + 64 * (3 + i), 'pd') for i, c in enumerate(PD))
cards = ''.join(f'<div class="card" id="c{i+1}"><small>Invoice {c[1]}</small><b>{c[0]}</b><em>{c[2]}</em><span class="lt" id="lt{i+1}">due {c[3]}</span><div class="stamp" id="sp{i+1}">OVERDUE</div></div>' for i, c in enumerate(OD))
ev = lambda i, b, s, line=True: f'<div class="ev"><i><s id="e{i}">{CKS}</s></i>{f"<u class=vl id=v{i}></u>" if line else ""}<b>{b}</b><small>{s}</small></div>'
SPK = '<svg viewBox="0 0 150 50" fill="none"><path id="spk" d="M2 42 L22 36 L42 39 L62 28 L82 31 L102 20 L122 22 L148 6" stroke="#0E7C6B" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
body = f'''<div class="dark"></div><div id="lt"></div><div id="floor"></div>
<div id="hook">Still chasing <span class="r">unpaid invoices?</span></div>
<div id="pile">{cards}</div>
<div id="wrap"><div id="cam"><div id="win">
 <div id="bar"><i style="left:20px"></i><i style="left:40px"></i><i style="left:60px"></i><u>app.kestrel.example/invoices</u></div>
 <div id="side"><div id="slogo"><span class="mk">{MARK}</span><span>Kestrel</span></div>
  <div class="nav" style="top:100px">{ico('d')}Dashboard</div><div class="nav on" style="top:152px">{ico('i')}Invoices</div><div class="nav" style="top:204px">{ico('c')}Clients</div><div class="nav" style="top:256px">{ico('p')}Payments</div><div class="nav" style="top:308px">{ico('r')}Reports</div>
  <div id="ws"><i>N</i>Studio Nord<small>Free trial · 12 days</small></div></div>
 <div id="main"><div id="srch"><svg viewBox="0 0 24 24" fill="none" stroke="#8A8D90" stroke-width="2.4" stroke-linecap="round"><circle cx="10" cy="10" r="7"/><path d="M15 15l6 6"/></svg>Search invoices</div><div id="av">AN</div>
  <h2>Invoices</h2><div id="new"><i></i><span>+ New invoice</span></div>
  <div class="stat" id="s1"><small>Received in March</small><b id="rcv">€12,480</b>{SPK}</div>
  <div class="stat" id="s2"><small>Outstanding</small><b id="out">€2,410</b><div id="ok2"><small>Outstanding</small><b>€0</b></div></div>
  <div class="stat" id="s3"><small>Avg. time to get paid</small><b id="avg">9 days</b></div>
  <div id="tbl"><div class="row hd" style="top:0"><span class="c1">Client</span><span class="c2">Invoice</span><span class="c3">Amount</span><span class="c4">Status</span><span class="c5">Due</span><span class="c6"></span></div>{rows}</div></div>
 <div id="drw"><h3>New invoice</h3>
  <div class="fl" id="flc"><small>Client</small><div class="fld" id="fc"><i class="ring"></i><span class="ph" id="fcp">Select a client</span><span id="fcv" style="display:none;align-items:center;gap:12px">{av('Halden Studio')}Halden Studio</span></div>
   <div id="ddl"><u id="hov"></u><p id="o0">{av('Brightwater')}Brightwater</p><p id="o1">{av('Coast Ferry')}Coast Ferry</p><p id="o2">{av('Halden Studio')}Halden Studio</p><p id="o3">{av('Juniper Dental')}Juniper Dental</p></div></div>
  <div class="fl"><small>Item</small><div class="fld">Brand design sprint</div></div>
  <div class="fl" id="flh"><small>Hours</small><div class="fld" id="fh"><i class="ring"></i><span id="fhv"></span><i class="car" id="car"></i></div></div>
  <div class="li"><span>Rate</span><span>€80 / hour</span></div><div class="li"><span>Due in</span><span>14 days</span></div>
  <div id="tot"><span>Total</span><b id="tv">€0</b></div>
  <div id="snd"><i class="hv"></i><span>Send invoice</span><div class="ok">{CKS}Sent to Halden Studio</div></div></div>
 <div id="pop"><h4>#1042 · Halden Studio</h4>{ev(1, 'Invoice sent', 'Mar 14 · 9:02')}{ev(2, 'Friendly reminder', 'Mar 21 · sent automatically')}{ev(3, 'Due date reminder', 'Mar 28 · sent automatically', False)}</div>
 <div id="mail"><small>To: billing@halden.example</small><b>Quick reminder: invoice #1042</b>Hi! Just a friendly nudge that invoice #1042 for €960 is due on March 28. You can pay in one click below.</div>
 <div id="toast"><span class="mk">{MARK}</span><div><small>Payment received · just now</small><b>Halden Studio paid €960</b></div></div>
 {cursor()}
</div></div></div>
<div id="big"><span id="bm">{MARK}</span><span id="bw"><span>Kestrel</span></span></div>
<div id="tag"><span class="m"><i>Get</i></span><span class="m"><i>paid</i></span><span class="m"><i>while</i></span><span class="m"><i>you</i></span><span class="m"><i>work.</i></span></div>
<div id="foot">Kestrel is a fictional product. Motion demo by <img src="assets/szkico-lockup-dark.svg" alt="szkico"></div>
<div id="sb"></div>
{subs(L, key=('friday.', 'kestrel,', 'send.', 'politely', 'ping', 'paid'))}'''
js = subs_js(L, T) + f'const A={A},TT={T};' + r'''
const $=s=>document.querySelector(s);
const eur=n=>'€'+Math.round(n).toLocaleString('en-US');
const roll=(sel,a,b,t,d=.9,f=eur)=>{const o={v:a};tl.to(o,{v:b,duration:d,ease:'power2.out',onUpdate:()=>{$(sel).textContent=f(o.v)}},t)};
// geometria: pozycja elementu w układzie okna #win (offsety nie zależą od transformacji)
const WX=160,WY=56;
const P=el=>{el=typeof el=='string'?$(el):el;let x=0,y=0,e=el;while(e&&e.id!=='win'){x+=e.offsetLeft;y+=e.offsetTop;e=e.offsetParent}return{x,y,w:el.offsetWidth,h:el.offsetHeight,cx:x+el.offsetWidth/2,cy:y+el.offsetHeight/2}};
const TIP=[5,4];  // czubek kursora w jego pudełku 46px
const C='#cur',R='#rip';window.__clicks=[];
const go=(sel,t,d=.7,dx=0,dy=0)=>{const p=P(sel);const x=p.cx-TIP[0]+dx,y=p.cy-TIP[1]+dy;
 tl.to(C,{x,duration:d,ease:'power2.inOut'},t);tl.to(C,{y,duration:d,ease:'power3.inOut'},t)};   // różne krzywe x/y = łuk
const hit=(sel,t)=>{clk(C,R,t);window.__clicks.push([t+.02,sel])};
const cam=(sel,s,t,d=1,o={})=>{const p=P(sel);const sx=WX+p.cx+(o.dx||0),sy=WY+p.cy+(o.dy||0);
 tl.to('#cam',{x:960-sx*s,y:470-sy*s,scale:s,rotationY:o.ry||0,rotationX:o.rx||0,duration:d,ease:'power3.inOut'},t)};
tl.set('#cam',{transformOrigin:'0 0'},0);
// 1. ciemno: zaległe faktury
bIn('#hook',.08);
['#c1','#c2','#c3'].forEach((s,i)=>tl.fromTo(s,{opacity:0,y:160,z:-200,rotationX:30,rotation:[-8,4,-4][i]},{opacity:1,y:0,z:0,rotationX:0,rotation:[-3,1.5,2.5][i],duration:1,ease:'expo.out'},.3+i*.12));
[1,2,3].forEach(i=>{const t=A.inv+.02+(i-1)*.26;tl.fromTo('#sp'+i,{opacity:0,scale:2.4},{opacity:1,scale:1,duration:.2,ease:'power4.in'},t);
 tl.fromTo('#c'+i,{scale:1},{scale:.97,duration:.07,yoyo:true,repeat:1,ease:'power2.out'},t+.2)});
[1,2,3].forEach(i=>{const o={d:3};tl.to(o,{d:[21,17,12][i-1],duration:.9,ease:'power1.in',onUpdate:()=>{$('#lt'+i).textContent=Math.round(o.d)+' days late'}},A.fri-.45)});
tl.to('#pile',{scale:1.04,duration:3.2,ease:'none'},.4);
// 2. karty zlewają się w znak, logo, aplikacja buduje się wokół
const X=TT[1]-.5, BX=960-(160+36+ $('#bw span').offsetWidth)/2, BY=380;
tl.set('#big',{x:BX,y:BY},0);
bOut('#hook',X-.15);
tl.to('#lt',{opacity:1,duration:.8,ease:'power2.inOut'},X+.15);tl.to('#sb',{opacity:1,duration:.6},X+.3);tl.set('#sub',{color:'#111213'},X+.45);
['#c1','#c2','#c3'].forEach((s,i)=>{const c=$(s);const tx=BX+80-(c.offsetLeft+210),ty=BY+80-(380+150);
 tl.to(s,{x:tx,y:ty,rotation:0,scale:.38,borderRadius:60,duration:.55,ease:'power3.in'},X+i*.06);tl.to(s,{opacity:0,duration:.12},X+.5+i*.06)});
tl.fromTo('#bm',{opacity:0,scale:.5,rotation:-20},{opacity:1,scale:1,rotation:0,duration:.6,ease:'back.out(2)'},X+.55);
tl.fromTo('#bw span',{yPercent:110},{yPercent:0,duration:.7,ease:'expo.out'},A.kes-.05);
tl.set('#bw span',{yPercent:110},0);
// logo do paska bocznego: cel policzony z pozycji #slogo, skala = wysokość znaku
const sl=P('#slogo'),SC=44/160;
tl.fromTo('#win',{opacity:0,y:300,rotationX:28,rotationY:-10,z:-400},{opacity:1,y:0,rotationX:0,rotationY:0,z:0,duration:1.4,ease:'expo.out'},A.runs-.5);
tl.fromTo('#floor',{opacity:0},{opacity:1,duration:1},A.runs-.3);
const LG=A.runs-.25,LE=LG+.9;
tl.to('#big',{x:WX+sl.x,y:WY+sl.y,scale:SC,duration:.9,ease:'power3.inOut'},LG);
tl.set('#slogo',{opacity:1},LE);tl.set('#big',{opacity:0},LE);window.__logo=[LE-.02,'#big','#slogo'];
tl.set('#rh',{opacity:0},0);
tl.fromTo('#tbl .row:not(#rh)',{opacity:0,y:22},{opacity:1,y:0,duration:.55,stagger:.06,ease:'expo.out'},A.runs+.05);
tl.fromTo('.stat',{opacity:0,y:20},{opacity:1,y:0,duration:.55,stagger:.08,ease:'expo.out'},A.runs+.15);
tl.fromTo('.nav,#srch,#av,#new,#main h2,#ws',{opacity:0},{opacity:1,duration:.5,stagger:.03},A.runs-.1);
// 3. nowa faktura — kamera jedzie za kursorem
tl.set('#drw',{x:540},0);
tl.set(C,{x:P('#new').cx+260,y:P('#new').cy+380,opacity:0},0);
const N0=TT[2]-1.0;
cam('#new',1.18,N0-.2,.98,{dx:-260,dy:120,ry:-3});
tl.to(C,{opacity:1,duration:.25},N0);go('#new',N0,.65);
tl.to('#new i',{opacity:1,duration:.15},N0+.55);hit('#new',N0+.72);
tl.to('#drw',{x:0,duration:.7,ease:'expo.out'},N0+.82);
cam('#drw',1.32,N0+.8,1.1,{dy:40,ry:2});
go('#fc',A.pick-.35,.5);hit('#fc',A.pick+.12);
tl.to('#fc .ring',{opacity:1,duration:.15},A.pick+.14);
tl.fromTo('#ddl',{opacity:0,y:-8,scale:.98},{opacity:1,y:0,scale:1,duration:.25,ease:'expo.out'},A.pick+.18);
const o2=P('#o2'),o0=P('#o0');
go('#o2',A.pick+.3,.45);tl.to('#hov',{y:o2.y-o0.y,duration:.4,ease:'power3.inOut'},A.pick+.35);
hit('#o2',A.cli+.32);
tl.to('#ddl',{opacity:0,duration:.15},A.cli+.45);tl.set('#ddl',{display:'none'},A.cli+.6);tl.set('#fcp',{display:'none'},A.cli+.45);tl.set('#fcv',{display:'flex'},A.cli+.45);
tl.fromTo('#fcv',{opacity:0,x:-8},{opacity:1,x:0,duration:.3,ease:'expo.out',immediateRender:false},A.cli+.45);
tl.to('#fc .ring',{opacity:0,duration:.2},A.add-.15);tl.set('#fc .ring',{opacity:0},A.add+.07);
go('#fh',A.add-.35,.45);hit('#fh',A.add+.08);
tl.to('#fh .ring',{opacity:1,duration:.15},A.add+.1);tl.to('#car',{opacity:1,duration:.01,repeat:5,yoyo:true,repeatDelay:.25},A.add+.12);
typeIn($('#fhv'),'12',A.add+.25,7);
roll('#tv',0,960,A.hrs-.05,.75);
tl.to('#fh .ring',{opacity:0,duration:.2},A.hrs+.6);tl.set('#fh .ring',{opacity:0},A.hrs+.82);
go('#snd',A.hrs+.15,.6);tl.to('#snd .hv',{opacity:1,duration:.15},A.hrs+.7);hit('#snd',A.send);
tl.to('#snd .ok',{clipPath:'inset(0 0% 0 0)',duration:.45,ease:'power3.inOut'},A.send+.08);
tl.to(C,{opacity:0,duration:.25},A.send+.7);
tl.to('#drw',{x:540,duration:.6,ease:'expo.in'},A.send+.75);
cam('#tbl',1.0,A.send+.85,.5,{dy:-60});
tl.to('#tbl .row:not(.hd):not(#rh)',{y:'+=64',duration:.55,ease:'power3.inOut'},A.send+1.1);
tl.fromTo('#rh',{opacity:0,x:-40},{opacity:1,x:0,duration:.55,ease:'expo.out'},A.send+1.3);
tl.fromTo('#hl',{opacity:1},{opacity:0,duration:1.2},A.send+1.5);
roll('#out',2410,3370,A.send+1.3,.6);
// 4. przypomnienia: najazd na wiersz, oś czasu rośnie, mail wysuwa się z punktu 2
const pl=P('#plh');
const rh=P('#rh'),PX=rh.x+400,PY=rh.y+rh.h+12;
cam('#rh',1.45,TT[3]-.45,1.1,{dx:-180,dy:150,ry:-4,rx:2});
tl.fromTo('#pop',{opacity:0,x:PX-30,y:PY,scale:.96},{opacity:1,x:PX,y:PY,scale:1,duration:.5,ease:'expo.out'},TT[3]-.1);
tl.fromTo('#e1',{scale:0},{scale:1,duration:.35,ease:'back.out(2.4)'},TT[3]+.15);
tl.to('#v1',{scaleY:1,duration:.4,ease:'power2.inOut'},TT[3]+.35);
tl.fromTo('#e2',{scale:0},{scale:1,duration:.35,ease:'back.out(2.4)'},A.pol-.15);
const e2=P('#e2'),MX=PX+140,MY=PY+(e2.y-P('#pop').y)+64;
tl.fromTo('#mail',{opacity:0,x:MX,y:MY-20,scale:.9},{opacity:1,x:MX,y:MY,scale:1,duration:.45,ease:'expo.out'},A.pol-.05);
tl.to('#v2',{scaleY:1,duration:.4,ease:'power2.inOut'},A.pol+.35);
tl.to('#mail',{opacity:0,y:MY+14,duration:.3,ease:'expo.in'},A.tim-.35);tl.set('#mail',{opacity:0},A.tim-.35+.3);
tl.fromTo('#e3',{scale:0},{scale:1,duration:.35,ease:'back.out(2.4)'},A.tim-.1);
// 5. płatność
tl.to('#pop',{opacity:0,x:PX+20,duration:.3,ease:'expo.in'},A.pay-.4);
cam('#tbl',1.0,A.pay-.35,.95,{dy:-60});
tl.to('#ph',{opacity:1,duration:.25},A.pay+.2);tl.fromTo('#plh',{scale:1},{scale:1.12,duration:.12,yoyo:true,repeat:1},A.pay+.2);
tl.fromTo('#toast',{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:'back.out(1.6)'},A.ping-.1);
roll('#rcv',12480,13440,A.mon-.1,.8);roll('#out',3370,2410,A.mon-.1,.8);
[0,1,2].forEach(i=>{const t=A.acc-.25+i*.15;tl.to('#p'+i,{opacity:1,duration:.22},t);tl.fromTo('#pl'+i,{scale:1},{scale:1.12,duration:.12,yoyo:true,repeat:1},t)});
roll('#rcv',13440,15850,A.acc,.9);roll('#out',2410,0,A.acc,.9);tl.to('#ok2',{opacity:1,duration:.3},A.acc+.85);
roll('#avg',9,4,A.acc+.1,.9,v=>Math.round(v)+' days');
tl.fromTo('#spk',{clipPath:'inset(0 30% 0 0)'},{clipPath:'inset(0 0% 0 0)',duration:.9,ease:'power2.out'},A.mon);
tl.to('#toast',{opacity:0,y:20,duration:.3},A.acc+.9);
// 6. finał: okno zwija się w znak
const F=TT[5]-.45;
tl.to('#cam',{scale:.9,y:'+=20',rotationX:10,rotationY:-14,duration:.6,ease:'power2.in'},F-.2);
tl.to('#win',{opacity:0,filter:'blur(8px)',duration:.4,ease:'power2.in'},F+.15);tl.to('#floor',{opacity:0,duration:.4},F+.15);
tl.set('#big',{x:BX,y:BY-40,scale:1,opacity:1},F+.2);tl.set('#bw span',{yPercent:110},F+.2);
tl.fromTo('#bm',{opacity:0,scale:.4,rotation:-25},{opacity:1,scale:1,rotation:0,duration:.6,ease:'back.out(2)',immediateRender:false},F+.25);
tl.to('#bw span',{yPercent:0,duration:.7,ease:'expo.out'},F+.45);
tl.set('#tag .m i',{yPercent:110},0);
tl.to('#tag .m i',{yPercent:0,duration:.6,stagger:.07,ease:'expo.out'},A.paid-.3);
tl.fromTo('#foot',{opacity:0},{opacity:1,duration:.6},A.paid+.7);
tl.set(['#win','#pop','#toast','#mail'],{opacity:0},F+.6);
'''
sfx = [('stamp', round(A['inv'] + .2 + i * .26, 2), .5, .3) for i in range(3)] + [
    ('whoosh', round(T[1] - .5, 2), .8, .28), ('pop', round(T[1] + .05, 2), .4, .3), ('whoosh', round(A['runs'] - .4, 2), .8, .2),
    ('click', round(T[2] - .28, 2), .3, .4), ('click', round(A['pick'] + .12, 2), .3, .4), ('click', round(A['cli'] + .32, 2), .3, .4),
    ('click', round(A['add'] + .08, 2), .3, .4), ('type', round(A['add'] + .25, 2), .3, .25), ('click', round(A['send'], 2), .3, .4),
    ('pop', round(A['send'] + .5, 2), .3, .25), ('t_tick', round(T[3] + .15, 2), .3, .3), ('t_tick', round(A['pol'] - .15, 2), .3, .3),
    ('t_tick', round(A['tim'] - .1, 2), .3, .3), ('ding', round(A['ping'] - .1, 2), 1.2, .35), ('whoosh', round(T[5] - .55, 2), .8, .25),
    ('t_impact', round(T[5] - .2, 2), 1.2, .22)]
build('demo-kestrel', 'Kestrel: product demo', DUR, css, body, js, sfx=sfx, music=('loyalty-sunglasses', round(30.2 - (T[1] - .5), 2), .35))
vo_attach('demo-kestrel', 'demo-kestrel', 'f', L, T)
p = HF / 'demo-kestrel/index.html'
p.write_text(p.read_text().replace('data-width="1080" data-height="1920"', 'data-width="1920" data-height="1080"').replace('lang="pl"', 'lang="en"'))
