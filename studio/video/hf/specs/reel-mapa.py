import sys, json; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, cursor, vo, wt, subs, subs_js, vo_attach, SUB_CSS
# ОХВАТ: «Klient szuka mechanika, a znajduje Twojego sąsiada.» Mapa w telefonie, pinezki, karta firmy. Firmy wymyślone.
L, T, end = vo('reel-mapa', 'm', [.18, .16, .2, .2, .32, .3, .2])
DUR = round(end + 1.3, 2)
w = lambda i, s: wt(L, T, i, s)
A = dict(typ=w(1, 'otwiera'), konk=w(2, 'konkur'), zdj=w(2, 'zdj'), godz=w(2, 'godzin'), tel=w(2, 'telefon'), dwie=w(3, 'dwie'), nie=w(3, 'nie'),
         albo=w(4, 'albo'), lat=w(4, 'lat'), bez=w(4, 'bez'), prof=w(5, 'profil'), wiz=w(5, 'wizyt'), wys=w(6, 'wyślij'))
P = 'assets/img/'
PIN = lambda c, s='': f'<svg viewBox="0 0 60 80"><path d="M30 78C30 78 4 46 4 28a26 26 0 0 1 52 0c0 18-26 50-26 50z" fill="{c}"/><circle cx="30" cy="28" r="10" fill="#fff"/>{s}</svg>'
css = SUB_CSS + r'''
#hook{position:absolute;left:0;top:46px;width:1080px;text-align:center;font-weight:700;letter-spacing:-.03em;line-height:1.04}
#hook .a{font-size:80px}#hook .b{font-size:96px;color:#E8675F}
#wrap{position:absolute;inset:0;perspective:2400px}
#ph{position:absolute;left:255px;top:270px;width:570px;height:1150px;border-radius:70px;background:#0A0A0B;padding:16px;box-shadow:0 60px 140px rgba(0,0,0,.6),0 0 0 2px #2C2D2F inset}
#scr{position:absolute;left:16px;top:16px;width:538px;height:1118px;border-radius:56px;overflow:hidden;background:#ECEAE4}
#map{position:absolute;left:-400px;top:-500px;width:1400px;height:2200px}
#bar{position:absolute;left:24px;top:64px;width:490px;height:84px;border-radius:42px;background:#fff;box-shadow:0 10px 30px rgba(0,0,0,.14);font-size:30px;line-height:84px;padding-left:84px;color:#111213;z-index:6}
#bar svg{position:absolute;left:26px;top:22px;width:40px;height:40px}#bar span.ph{color:#8A8B8D}
.pin{position:absolute;width:60px;height:80px;margin:-80px 0 0 -30px;transform-origin:50% 100%;opacity:0;z-index:4}
.pin svg{width:60px;height:80px}
#pme{width:84px;height:112px;margin:-112px 0 0 -42px}#pme svg{width:84px;height:112px}
#ghost{position:absolute;width:150px;height:150px;margin:-75px 0 0 -75px;border-radius:50%;box-shadow:0 0 0 4px rgba(17,18,19,.35);opacity:0;z-index:4;font-size:84px;font-weight:700;color:rgba(17,18,19,.45);display:flex;align-items:center;justify-content:center}
.card{position:absolute;left:16px;width:506px;bottom:20px;height:430px;border-radius:30px;background:#fff;box-shadow:0 -10px 40px rgba(0,0,0,.18);padding:26px;opacity:0;z-index:7;color:#111213}
.card .ph2{position:absolute;left:26px;top:26px;width:180px;height:180px;border-radius:12px;object-fit:cover}
.card .nm{position:absolute;left:226px;top:30px;width:260px;font-size:34px;font-weight:700;line-height:1.1}
.card .ty{position:absolute;left:226px;top:118px;font-size:24px;color:#56585B}
.card .hr{position:absolute;left:26px;top:232px;font-size:28px;font-weight:600}
.card .bt{position:absolute;left:26px;top:300px;width:220px;height:96px;border-radius:14px;background:#111213;color:#fff;font-size:30px;font-weight:600;display:flex;align-items:center;justify-content:center}
.card .bt2{left:262px;background:#ECEAE4;color:#111213}
.ok{color:#1E7A44}.bad{color:#B02E28}
#c1 .hr,#c1 .ph2,#c1 .bt{opacity:0}
#c2 .ph2{background:#E2E1DC}
#c2 .noimg{position:absolute;left:76px;top:76px;width:80px;height:80px}
#c3{z-index:8}
#share{position:absolute;left:390px;top:620px;width:300px;height:300px;border-radius:50%;background:#B02E28;opacity:0;z-index:20;display:flex;align-items:center;justify-content:center}
#share svg{width:150px;height:150px}
#lg{position:absolute;left:390px;top:1050px;width:300px;height:78px;opacity:0;z-index:25}
#tag{position:absolute;left:0;width:1080px;top:1160px;text-align:center;font-size:30px;color:#A9AAAC;opacity:0;z-index:25}
'''
roads = ''.join(f'<path d="{d}" stroke="#fff" stroke-width="{s}" fill="none" stroke-linecap="round"/>' for d, s in [
    ('M0 700 L1400 640', 34), ('M0 1250 L1400 1320', 34), ('M520 0 L560 2200', 34), ('M980 0 L940 2200', 26), ('M0 1800 L1400 1720', 26),
    ('M200 0 L260 2200', 18), ('M0 980 L1400 1000', 18), ('M760 0 L740 2200', 18), ('M0 1530 L1400 1560', 18)])
MAP = f'''<svg id="map" viewBox="0 0 1400 2200"><rect width="1400" height="2200" fill="#ECEAE4"/>
<path d="M1400 300 C1100 420 1180 900 1250 1200 S1100 1900 1400 2100 L1400 300z" fill="#BFD3DC"/>
<rect x="580" y="1020" width="330" height="210" rx="20" fill="#CFDDC4"/><rect x="40" y="1330" width="180" height="190" rx="20" fill="#CFDDC4"/>{roads}</svg>'''
SRCH = '<svg viewBox="0 0 40 40"><circle cx="17" cy="17" r="11" fill="none" stroke="#111213" stroke-width="4"/><path d="M26 26l9 9" stroke="#111213" stroke-width="4" stroke-linecap="round"/></svg>'
NOIMG = '<svg class="noimg" viewBox="0 0 80 80"><rect x="6" y="14" width="68" height="52" rx="4" fill="none" stroke="#9A9B9D" stroke-width="5"/><path d="M10 74L70 6" stroke="#9A9B9D" stroke-width="5"/></svg>'
SEND = '<svg viewBox="0 0 150 150"><path d="M20 72L130 22 98 128 70 86z" fill="none" stroke="#fff" stroke-width="10" stroke-linejoin="round"/><path d="M70 86L130 22" stroke="#fff" stroke-width="10"/></svg>'
# pinezki konkurencji (współrzędne na ekranie)
PK = [(150, 470, 'k1'), (400, 360, 'k2'), (300, 640, 'k3')]
body = f'''
<div class="dark">
 <div id="hook"><div class="a">Szukają mechanika.</div><div class="b">Znajdują sąsiada.</div></div>
 <div id="wrap"><div id="ph"><div id="scr">
  {MAP}
  {''.join(f'<div class="pin" id="{i}" style="left:{x}px;top:{y}px">{PIN("#56585B")}</div>' for x, y, i in PK)}
  <div class="pin" id="pme" style="left:270px;top:600px">{PIN("#B02E28")}</div>
  <div id="ghost" style="left:270px;top:560px">?</div>
  <div id="bar">{SRCH}<span id="q" class="ph">Szukaj w mapach</span></div>
  <div class="card" id="c1"><img class="ph2" src="{P}serwis-800.webp" alt=""><div class="nm">Auto Serwis Sąsiad</div><div class="ty">Mechanik · 400 m</div><div class="hr"><span class="ok">Otwarte</span> · do 18:00</div><div class="bt">Zadzwoń</div><div class="bt bt2">Trasa</div></div>
  <div class="card" id="c2"><div class="ph2"></div>{NOIMG}<div class="nm">Twój warsztat</div><div class="ty">Mechanik</div><div class="hr"><span class="bad">Godziny z&nbsp;2017</span></div><div class="bt bt2" style="left:26px">Brak telefonu</div></div>
  <div class="card" id="c3"><img class="ph2" src="{P}hala-800.webp" alt=""><div class="nm">Twój warsztat</div><div class="ty">Mechanik · 600 m</div><div class="hr"><span class="ok">Otwarte</span> · do 17:00</div><div class="bt" style="background:#B02E28">Zadzwoń</div><div class="bt bt2">Trasa</div></div>
 </div></div></div>
 <div id="share">{SEND}</div>
 <img id="lg" src="assets/szkico-lockup-light.svg" alt=""><div id="tag">Firmy w&nbsp;rolce są wymyślone</div>
 {subs(L, {'sąsiada', 'konkurencja', 'nie', 'lat', 'google'})}
 {cursor()}
</div>
'''
js = subs_js(L, T) + f'const A={json.dumps(A)};' + r'''
/* 1: hak od pierwszej klatki, telefon z mapą wjeżdża w 3D */
tl.fromTo('#hook',{scale:1.04},{scale:1,duration:.8,ease:'expo.out'},0);
tl.fromTo('#ph',{rotationX:28,rotationY:-18,y:260,z:-300,opacity:0},{rotationX:8,rotationY:-8,y:0,z:0,opacity:1,duration:1.2,ease:'expo.out'},0);
tl.to('#ph',{rotationX:3,rotationY:6,duration:6,ease:'sine.inOut'},1.2);
tl.fromTo('#map',{scale:1.25},{scale:1,duration:2.4,ease:'power2.out'},0);
/* zapowiedź: pinezka sąsiada spada, dla Ciebie tylko pytajnik */
tl.fromTo('#k2',{opacity:0,y:-120},{opacity:1,y:0,duration:.5,ease:'bounce.out'},.9);
tl.fromTo('#ghost',{opacity:0,scale:.6},{opacity:1,scale:1,duration:.5,ease:'back.out(2)'},1.9);
tl.to(['#k2','#ghost'],{opacity:0,duration:.25},T[1]-.25);tl.set(['#k2','#ghost'],{opacity:0},T[1]);
bOut('#hook',T[1]-.15,{y:-40});
/* 2: tap w wyszukiwarkę, pisze zapytanie */
tl.set('#cur',{x:640,y:1250},T[1]-.2);tl.to('#cur',{opacity:1,duration:.2},T[1]-.2);
mv('#cur',520,390,T[1],.45);clk('#cur','#rip',A.typ+.1);
tl.set('#q',{className:''},A.typ+.2);''' + "typeIn(document.getElementById('q'),'mechanik Śrem',A.typ+.25,12);" + r'''
tl.to('#cur',{opacity:0,duration:.2},A.typ+1.6);
/* 3: pinezki konkurencji spadają, karta wysuwa się i wypełnia na słowach lektora */
['#k1','#k2','#k3'].forEach((s,k)=>tl.fromTo(s,{opacity:0,y:-140},{opacity:1,y:0,duration:.55,ease:'bounce.out',immediateRender:false},A.konk-.2+k*.14));
tl.to('#k2',{scale:1.4,duration:.3,ease:'back.out(2)'},A.konk+.5);
tl.fromTo('#c1',{opacity:0,y:460},{opacity:1,y:0,duration:.55,ease:'expo.out'},A.konk+.6);
tl.fromTo('#c1 .ph2',{opacity:0,scale:.6},{opacity:1,scale:1,duration:.45,ease:'back.out(2)'},A.zdj);
tl.fromTo('#c1 .hr',{opacity:0,x:-30},{opacity:1,x:0,duration:.4,ease:'expo.out'},A.godz);
tl.fromTo('#c1 .bt',{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:'back.out(2)',stagger:.08},A.tel);
/* 4: kamera jedzie po mapie dwie ulice dalej: pusto */
tl.to('#c1',{y:460,opacity:0,duration:.45,ease:'expo.in'},T[3]-.1);tl.set('#c1',{opacity:0},T[3]+.35);
tl.to('#map',{x:-260,y:-120,duration:1.3,ease:'power3.inOut'},A.dwie-.2);
tl.to(['#k1','#k2','#k3'],{x:-260,y:-120,duration:1.3,ease:'power3.inOut'},A.dwie-.2);
tl.set('#ghost',{x:0,y:0},A.dwie);tl.fromTo('#ghost',{opacity:0,scale:.5},{opacity:1,scale:1,duration:.5,ease:'back.out(2)',immediateRender:false},A.nie-.1);
/* 5: albo jest, ale martwy profil */
tl.to('#ghost',{opacity:0,scale:.6,duration:.25},A.albo-.1);tl.set('#ghost',{opacity:0},A.albo+.15);
tl.set('#pme',{filter:'grayscale(1)'},A.albo-.2);tl.fromTo('#pme',{opacity:0,y:-140},{opacity:1,y:0,duration:.5,ease:'bounce.out'},A.albo);
tl.fromTo('#c2',{opacity:0,y:460},{opacity:1,y:0,duration:.55,ease:'expo.out'},A.albo+.4);
tl.fromTo('#c2 .hr',{scale:1},{scale:1.08,duration:.18,yoyo:true,repeat:1,ease:'sine.inOut',immediateRender:false},A.lat);
tl.fromTo('#c2 .noimg',{scale:1},{scale:1.15,duration:.18,yoyo:true,repeat:1,ease:'sine.inOut',immediateRender:false},A.bez+.3);
/* 6: profil uzupełniony: nowa karta wjeżdża na starą, pinezka staje się czerwona i większa */
tl.to('#pme',{filter:'grayscale(0)',scale:1.25,duration:.5,ease:'back.out(2)'},A.prof);
tl.fromTo('#c3',{opacity:0,y:460},{opacity:1,y:0,duration:.6,ease:'expo.out'},A.prof+.2);
tl.to('#c2',{opacity:0,duration:.2},A.prof+.6);tl.set('#c2',{opacity:0},A.prof+.8);
tl.fromTo('#c3 .bt',{scale:1},{scale:1.08,duration:.25,yoyo:true,repeat:3,ease:'sine.inOut',immediateRender:false},A.wiz);
tl.to(['#k1','#k2','#k3'],{opacity:.35,duration:.4},A.prof+.3);
/* 7: wyślij komuś */
tl.to('#ph',{y:1200,rotationX:30,opacity:0,duration:.6,ease:'expo.in'},T[6]-.45);tl.set('#ph',{opacity:0},T[6]+.15);
tl.fromTo('#share',{opacity:0,scale:.3},{opacity:1,scale:1,duration:.55,ease:'back.out(2)'},A.wys);
tl.set('#cur',{x:760,y:1100},A.wys);tl.to('#cur',{opacity:1,duration:.2},A.wys+.1);mv('#cur',560,790,A.wys+.25,.4);clk('#cur','#rip',A.wys+.7);
tl.to('#share',{x:300,y:-500,scale:.4,opacity:0,duration:.6,ease:'expo.in'},A.wys+.8);tl.set('#share',{opacity:0},A.wys+1.4);
tl.to('#cur',{opacity:0,duration:.2},A.wys+1);tl.set('#cur',{opacity:0},A.wys+1.2);tl.set('#rip',{opacity:0},A.wys+1.2);
bIn('#lg',A.wys+1.3,{y:20});tl.fromTo('#tag',{opacity:0},{opacity:1,duration:.4},A.wys+1.5);
'''
sfx = [('whoosh', .05, .5, .22), ('pop', .9, .14, .3), ('question', 1.9, .5, .25), ('click', A['typ'] + .1, .06, .5), ('type', A['typ'] + .25, 1.1, .3),
       ('pop', A['konk'] - .2, .14, .3), ('pop', A['konk'] - .06, .14, .28), ('pop', A['konk'] + .08, .14, .3), ('whoosh', A['konk'] + .6, .5, .2),
       ('ding', A['zdj'], .4, .22), ('t_tick', A['godz'], .3, .25), ('click', A['tel'], .06, .4),
       ('whoosh', A['dwie'] - .2, .6, .22), ('boing', A['nie'] - .1, .5, .22), ('error', A['lat'], .3, .2),
       ('magic', A['prof'], .6, .25), ('ding', A['wiz'], .4, .25), ('whoosh', T[6] - .45, .5, .25), ('click', A['wys'] + .7, .06, .45), ('whoosh', A['wys'] + .8, .5, .25), ('stamp', A['wys'] + 1.3, .4, .3)]
build('reel-mapa', 'Klient szuka mechanika, a znajduje sąsiada', DUR, css, body, js, sfx, music=('lardon-its-a-trap', 10, .16),
      imgs=['sites/komis-auto/img/serwis-800.webp', 'sites/komis-auto/img/hala-800.webp'])
vo_attach('reel-mapa', 'reel-mapa', 'm', L, T)
print('DUR', DUR, A)
