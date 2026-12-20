import sys, json; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, cursor, vo, wt, subs, subs_js, vo_attach, SUB_CSS
# ПРОЦЕСС: droga zapytania z formularza. Ciemny świat (spam, czekanie) → przewinięcie → jasny świat (tabela, powiadomienie, SMS).
L, T, end = vo('reel-zapytanie', 'z', [.2, .4, .2, .2, .25, .16, .2])
DUR = round(end + 1.4, 2)
w = lambda i, s: wt(L, T, i, s)
A = dict(form=w(0, 'formul'), spam=w(1, 'spam'), czeka=w(1, 'czeka'), tab=w(2, 'tabeli'), pow=w(3, 'powiad'), sms=w(3, 'sms'), dzis=w(3, 'dziś'),
         gub=w(4, 'gubi'), chc=w(5, 'chcesz'), napisz=w(6, 'napisz'), slowo=w(6, 'zapytanie'))
css = SUB_CSS + r'''
#lt{position:absolute;inset:0;background:radial-gradient(90% 60% at 50% 45%,#FFFFFF 0%,#F4F4F1 55%,#E9E9E5 100%);opacity:0}
#hook{position:absolute;left:0;top:46px;width:1080px;text-align:center;font-weight:700;letter-spacing:-.03em;line-height:1.04}
#hook .a{font-size:80px}#hook .b{font-size:96px;color:#E8675F}
#wrap{position:absolute;inset:0;perspective:2400px}
.phone{position:absolute;width:570px;height:1150px;border-radius:70px;background:#0A0A0B;padding:16px;box-shadow:0 60px 140px rgba(0,0,0,.5),0 0 0 2px #2C2D2F inset}
.scr{position:absolute;left:16px;top:16px;right:16px;bottom:16px;border-radius:56px;overflow:hidden;background:#F7F7F5;color:#111213}
#ph{left:255px;top:270px}
#ph .t{position:absolute;left:40px;top:90px;font-size:44px;font-weight:700;letter-spacing:-.02em}
.f{position:absolute;left:40px;width:458px}.f small{display:block;font-size:24px;color:#56585B;margin-bottom:8px}
.f div{height:84px;border-radius:8px;background:#fff;box-shadow:inset 0 0 0 2px rgba(17,18,19,.12);font-size:32px;line-height:84px;padding:0 22px}
#f1{top:200px}#f2{top:340px}#f3{top:480px}#f3 div{height:200px;line-height:1.3;padding-top:22px}
#snd{position:absolute;left:40px;top:740px;width:458px;height:110px;border-radius:8px;background:#B02E28;color:#fff;font-size:40px;font-weight:700;display:flex;align-items:center;justify-content:center}
#env{position:absolute;left:470px;top:1000px;width:140px;height:100px;opacity:0;z-index:20}
#env svg{width:140px;height:100px}
#spam{position:absolute;left:160px;top:1020px;width:300px;height:220px;opacity:0;z-index:10}
#spam .bx{position:absolute;left:0;top:60px;width:300px;height:160px;background:#3A3B3E;border-radius:6px}
#spam .lb{position:absolute;left:0;top:110px;width:300px;text-align:center;font-size:44px;font-weight:700;color:#A9AAAC}
#clk{position:absolute;left:640px;top:980px;width:240px;height:240px;border-radius:50%;box-shadow:inset 0 0 0 8px #F7F7F5;opacity:0;z-index:10}
#clk i{position:absolute;left:116px;top:40px;width:8px;height:84px;background:#F7F7F5;border-radius:4px;transform-origin:4px 80px}
#clk i.m{top:64px;height:60px;transform-origin:4px 56px;background:#E8675F}
#days{position:absolute;left:600px;top:1240px;width:320px;text-align:center;font-size:40px;font-weight:600;color:#A9AAAC;opacity:0;z-index:10}
#sheet{position:absolute;left:90px;top:330px;width:900px;height:620px;background:#fff;border-radius:6px;box-shadow:0 50px 120px rgba(17,18,19,.18),0 0 0 1px rgba(17,18,19,.06);opacity:0;z-index:8;overflow:hidden}
.row{position:absolute;left:0;width:900px;height:92px;display:flex;font-size:28px;color:#111213;box-shadow:inset 0 -1px 0 rgba(17,18,19,.1)}
.row span{display:block;padding:0 20px;line-height:92px;white-space:nowrap;overflow:hidden;box-shadow:inset -1px 0 0 rgba(17,18,19,.1)}
.row .c1{width:150px}.row .c2{width:150px}.row .c3{width:200px}.row .c4{width:205px}.row .c5{width:195px;box-shadow:none}
.hd{background:#111213;color:#F7F7F5;font-weight:600}
.st{font-weight:600;color:#1E7A44}
#rN{background:#FFF4F3}#rN span{opacity:0}
#nt{position:absolute;left:60px;top:1000px;width:440px;height:150px;border-radius:24px;background:#111213;color:#F7F7F5;padding:26px 30px;opacity:0;z-index:12;box-shadow:0 30px 70px rgba(17,18,19,.3)}
#nt small{display:block;font-size:24px;color:#A9AAAC}#nt b{font-size:32px}
#sm{position:absolute;left:560px;top:1000px;width:460px;height:200px;border-radius:24px;background:#fff;color:#111213;padding:22px 28px;opacity:0;z-index:12;box-shadow:0 30px 70px rgba(17,18,19,.18)}
#sm small{display:block;font-size:24px;color:#56585B}#sm div{margin-top:10px;font-size:30px;line-height:1.25;background:#ECEAE4;border-radius:18px;padding:14px 18px}
#ok{position:absolute;left:390px;top:440px;width:300px;height:300px;border-radius:50%;background:#B02E28;opacity:0;z-index:15;display:flex;align-items:center;justify-content:center}
#ok svg{width:150px;height:150px}
#offer{position:absolute;left:190px;top:820px;width:700px;height:150px;border-radius:6px;background:#111213;color:#F7F7F5;padding:24px 36px;opacity:0;z-index:15}
#offer small{display:block;font-size:26px;color:#A9AAAC}#offer b{font-size:50px;font-weight:700}#offer b span{color:#E8675F}
#dm{position:absolute;left:140px;top:560px;width:800px;height:150px;border-radius:75px;background:#fff;box-shadow:0 30px 80px rgba(17,18,19,.16);opacity:0;z-index:16}
#dmt{position:absolute;left:60px;top:0;line-height:150px;font-size:56px;font-weight:700;color:#111213}
#dms{position:absolute;right:20px;top:20px;width:110px;height:110px;border-radius:50%;background:#B02E28;display:flex;align-items:center;justify-content:center}
#dms svg{width:56px;height:56px}
#bub{position:absolute;right:140px;top:420px;height:110px;border-radius:55px;background:#B02E28;color:#fff;font-size:52px;font-weight:700;line-height:110px;padding:0 50px;opacity:0;z-index:16}
#lg{position:absolute;left:390px;top:1150px;width:300px;height:78px;opacity:0;z-index:25}
#tag{position:absolute;left:0;width:1080px;top:1250px;text-align:center;font-size:30px;color:#56585B;opacity:0;z-index:25}
'''
ENV = '<svg viewBox="0 0 140 100"><rect x="4" y="4" width="132" height="92" rx="8" fill="#B02E28"/><path d="M8 10l62 48 62-48" fill="none" stroke="#fff" stroke-width="8" stroke-linejoin="round"/></svg>'
OK = '<svg viewBox="0 0 150 150"><path d="M30 78l32 32 60-66" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SEND = '<svg viewBox="0 0 56 56"><path d="M8 27L48 8 36 48 26 32z" fill="#fff"/></svg>'
row = lambda i, c, cls='': f'<div class="row {cls}" id="{i}">' + ''.join(f'<span class="c{k+1}{" st" if k == 4 and cls == "" else ""}">{v}</span>' for k, v in enumerate(c)) + '</div>'
rows = [('Data', 'Imię', 'Telefon', 'Pytanie', 'Status')]
old = [('18.12', 'Marek', '601 ··· 214', 'Wosk, cena?', 'Oddzwonione'), ('19.12', 'Kasia', '512 ··· 880', 'Termin w sob.', 'Oddzwonione'), ('20.12', 'Piotr', '698 ··· 031', 'Pranie foteli', 'Oddzwonione')]
SHEET = row('rH', rows[0], 'hd').replace('class="row hd"', 'class="row hd" style="top:0"')
SHEET += ''.join(row(f'r{k}', r).replace('class="row "', f'class="row" style="top:{92*(k+1)}px"') for k, r in enumerate(old))
SHEET += row('rN', ('dziś', 'Ania', '600 ··· 457', 'Mycie SUV-a?', 'Nowe'), 'n').replace('class="row n"', 'class="row" style="top:368px"')
body = f'''
<div class="dark">
 <div id="lt"></div>
 <div id="hook"><div class="a">Klient wysłał formularz.</div><div class="b">I&nbsp;co dalej?</div></div>
 <div id="wrap"><div class="phone" id="ph"><div class="scr">
  <div class="t">Zapytaj o&nbsp;termin</div>
  <div class="f" id="f1"><small>Imię</small><div id="v1"></div></div>
  <div class="f" id="f2"><small>Telefon</small><div id="v2"></div></div>
  <div class="f" id="f3"><small>Wiadomość</small><div id="v3"></div></div>
  <div id="snd">Wyślij</div>
 </div></div>
 <div id="sheet">{SHEET}</div></div>
 <div id="env">{ENV}</div>
 <div id="spam"><div class="bx"></div><div class="lb">SPAM</div></div>
 <div id="clk"><i></i><i class="m"></i></div><div id="days">czeka…</div>
 <div id="nt"><small>Nowe zapytanie · teraz</small><b>Ania: Mycie SUV-a?</b></div>
 <div id="sm"><small>SMS do klienta</small><div>Dziękujemy! Oddzwonimy jeszcze dziś.</div></div>
 <div id="ok">{OK}</div>
 <div id="offer"><small>Odpowiedź na&nbsp;każde zapytanie</small><b>od <span>249 zł</span></b></div>
 <div id="bub">ZAPYTANIE</div>
 <div id="dm"><div id="dmt"></div><div id="dms">{SEND}</div></div>
 <img id="lg" src="assets/szkico-lockup-dark.svg" alt=""><div id="tag">Firma w&nbsp;rolce jest wymyślona</div>
 {subs(L, {'formularz', 'spamie', 'czeka', 'tabeli', 'powiadomienie', 'sms,', 'sms', 'gubi', 'zapytanie'})}
 {cursor()}
</div>
'''
js = subs_js(L, T) + f'const A={json.dumps(A)};' + r'''
/* 1: hak od klatki 0; telefon z formularzem, pola wypełniają się same, tap „Wyślij”, koperta wylatuje */
tl.fromTo('#hook',{scale:1.04},{scale:1,duration:.8,ease:'expo.out'},0);
tl.fromTo('#ph',{rotationX:26,rotationY:18,y:260,z:-300,opacity:0},{rotationX:6,rotationY:8,y:0,z:0,opacity:1,duration:1.2,ease:'expo.out'},0);
typeIn(document.getElementById('v1'),'Ania',.5,14);typeIn(document.getElementById('v2'),'600 123 457',.85,26);typeIn(document.getElementById('v3'),'Ile kosztuje mycie SUV-a?',1.35,30);
tl.set('#cur',{x:700,y:1300},1.6);tl.to('#cur',{opacity:1,duration:.2},1.6);mv('#cur',520,1060,1.75,.45);clk('#cur','#rip',A.form+.3);
tl.to('#snd',{scale:.94,duration:.08,yoyo:true,repeat:1},A.form+.3);
tl.fromTo('#env',{opacity:0,x:-60,y:0,scale:.4},{opacity:1,x:-60,y:-260,scale:1,duration:.45,ease:'back.out(2)'},A.form+.45);
tl.to('#cur',{opacity:0,duration:.2},A.form+.6);
bOut('#hook',T[1]-.2,{y:-40});
/* 2: koperta spada do spamu, telefon gaśnie, zegar kręci się */
tl.to('#ph',{opacity:.2,scale:.9,y:-60,duration:.6,ease:'power3.inOut'},T[1]-.1);
tl.fromTo('#spam',{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:'expo.out'},T[1]);
tl.to('#env',{x:-330,y:100,rotation:-25,scale:.6,duration:.6,ease:'power3.in'},A.spam-.4);tl.to('#env',{opacity:0,duration:.1},A.spam+.2);
tl.fromTo('#spam .bx',{scaleY:1},{scaleY:.9,duration:.1,yoyo:true,repeat:1,immediateRender:false},A.spam+.2);
tl.fromTo('#clk',{opacity:0,scale:.6},{opacity:1,scale:1,duration:.45,ease:'back.out(2)'},A.czeka-.3);
tl.fromTo('#clk i',{rotation:0},{rotation:720,duration:2,ease:'power1.inOut',immediateRender:false},A.czeka-.2);
tl.fromTo('#clk i.m',{rotation:0},{rotation:2880,duration:2,ease:'power1.inOut',immediateRender:false},A.czeka-.2);
tl.fromTo('#days',{opacity:0},{opacity:1,duration:.3},A.czeka);
/* 3: przewinięcie: jasny świat, koperta wraca i wpada do tabeli jako nowy wiersz */
tl.to(['#spam','#clk','#days'],{opacity:0,duration:.25},T[2]-.3);tl.set(['#spam','#clk','#days'],{opacity:0},T[2]);
tl.to('#lt',{opacity:1,duration:.35},T[2]-.25);tl.set('#sub',{color:'#111213'},T[2]-.1);
tl.to('#ph',{opacity:0,duration:.25},T[2]-.25);tl.set('#ph',{opacity:0},T[2]+.05);
tl.fromTo('#sheet',{opacity:0,rotationX:30,y:120},{opacity:1,rotationX:10,y:0,duration:.8,ease:'expo.out'},T[2]-.1);
tl.set('#env',{x:0,y:-820,rotation:0,scale:1},T[2]);tl.to('#env',{opacity:1,duration:.1},T[2]+.2);
tl.to('#env',{x:-200,y:-300,scale:.5,duration:.6,ease:'power3.in'},A.tab-.5);tl.to('#env',{opacity:0,duration:.1},A.tab+.1);tl.set('#env',{opacity:0},A.tab+.2);
tl.fromTo('#rN span',{opacity:0,x:-20},{opacity:1,x:0,duration:.3,stagger:.1,ease:'expo.out',immediateRender:false},A.tab+.1);
/* 4: powiadomienie właściciela i SMS do klienta */
tl.fromTo('#nt',{opacity:0,y:-80},{opacity:1,y:0,duration:.5,ease:'back.out(1.8)'},A.pow);
tl.fromTo('#sm',{opacity:0,y:80},{opacity:1,y:0,duration:.5,ease:'back.out(1.8)'},A.sms);
tl.fromTo('#sm div',{scale:.8},{scale:1,duration:.35,ease:'back.out(2)',immediateRender:false},A.sms+.2);
/* 5: odhaczone + cena usługi */
tl.to(['#nt','#sm'],{opacity:0,y:40,duration:.3},T[4]-.2);tl.set(['#nt','#sm'],{opacity:0},T[4]+.1);
tl.to('#sheet',{opacity:.3,scale:.92,duration:.5,ease:'power3.inOut'},T[4]-.1);
tl.fromTo('#ok',{opacity:0,scale:.3},{opacity:1,scale:1,duration:.55,ease:'back.out(2.4)'},A.gub-.2);
tl.fromTo('#offer',{opacity:0,y:60},{opacity:1,y:0,duration:.5,ease:'expo.out'},A.gub+.2);
/* 6–7: chcesz tak samo? → wiadomość „ZAPYTANIE” pisana i wysłana */
tl.to(['#ok','#offer','#sheet'],{opacity:0,y:-60,duration:.35,ease:'expo.in'},A.chc-.2);tl.set(['#ok','#offer','#sheet'],{opacity:0},A.chc+.2);
tl.fromTo('#dm',{opacity:0,y:60},{opacity:1,y:0,duration:.5,ease:'expo.out'},A.chc+.2);
''' + "typeIn(document.getElementById('dmt'),'ZAPYTANIE',A.slowo-.1,16);" + r'''
tl.set('#cur',{x:900,y:1000},A.slowo+.4);tl.to('#cur',{opacity:1,duration:.2},A.slowo+.4);mv('#cur',890,640,A.slowo+.5,.35);clk('#cur','#rip',A.slowo+.9);
tl.to('#dmt',{opacity:0,duration:.1},A.slowo+1);tl.set('#dmt',{opacity:0},A.slowo+1.1);
tl.fromTo('#bub',{opacity:0,y:140,scale:.7},{opacity:1,y:0,scale:1,duration:.5,ease:'back.out(2)'},A.slowo+1);
tl.to('#cur',{opacity:0,duration:.2},A.slowo+1.2);tl.set('#cur',{opacity:0},A.slowo+1.4);tl.set('#rip',{opacity:0},A.slowo+1.3);
bIn('#lg',A.slowo+1.3,{y:20});tl.fromTo('#tag',{opacity:0},{opacity:1,duration:.4},A.slowo+1.5);
'''
sfx = [('whoosh', .05, .5, .22), ('type', .5, 1.5, .28), ('click', A['form'] + .3, .06, .5), ('pop', A['form'] + .45, .14, .3),
       ('whoosh', A['spam'] - .4, .5, .2), ('boing', A['spam'] + .2, .5, .22), ('t_tick', A['czeka'] - .2, 1.8, .25),
       ('t_rewind', T[2] - .35, .5, .3), ('whoosh', A['tab'] - .5, .5, .2), ('pop', A['tab'] + .1, .14, .3),
       ('ding', A['pow'], .4, .28), ('es_ring', A['sms'], .5, .2), ('t_impact', A['gub'] - .2, .5, .3), ('question', A['chc'], .5, .22),
       ('type', A['slowo'] - .1, .6, .3), ('click', A['slowo'] + .9, .06, .45), ('pop', A['slowo'] + 1, .14, .35), ('stamp', A['slowo'] + 1.3, .4, .28)]
build('reel-zapytanie', 'Co się dzieje z formularzem z Twojej strony', DUR, css, body, js, sfx, music=('anonymous420-first-tech', 6, .14))
vo_attach('reel-zapytanie', 'reel-zapytanie', 'z', L, T)
print('DUR', DUR, A)
