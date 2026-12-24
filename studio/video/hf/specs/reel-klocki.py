import sys, json; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, cursor, vo, wt, subs, subs_js, vo_attach, SUB_CSS, CUR
# ПРОЦЕСС: «Pierwsza wersja Twojej strony będzie brzydka». Strona z szarych klocków 3D: łatwo przestawić; gotowa się sypie; potem klocki obracają się na kolorową stronę.
L, T, end = vo('reel-klocki', 'k', [.2, .18, .2, .3, .2, .24, 0])
DUR = round(end + 1.8, 2)
A = dict(brz=wt(L, T, 0, 'brzydka'), tak=wt(L, T, 0, 'tak'), kl=wt(L, T, 1, 'klocki'), prz=wt(L, T, 2, 'przesunięcie'), gora=wt(L, T, 2, 'górę'), got=wt(L, T, 3, 'gotowej'), rus=wt(L, T, 3, 'ruszasz'), syp=wt(L, T, 3, 'sypie'),
         ust=wt(L, T, 4, 'ustalamy'), pie=wt(L, T, 4, 'pierwsze'), kol=wt(L, T, 5, 'kolory'), zdj=wt(L, T, 5, 'zdjęcia'), cen=wt(L, T, 5, 'ceny'), nap=wt(L, T, 6, 'napisz'), zac=wt(L, T, 6, 'zaczniemy'), klo=wt(L, T, 6, 'klocków'))
W, D = 800, 84
# id, wysokość, napis szary, kolorowa ściana, kolor boków
RD = 'color:#fff;'
B = [('a', 110, 'LOGO, MENU', '<div style="background:#14181F;color:#fff"><b style="left:36px;font-size:56px">Połysk</b><b style="right:36px;font-size:40px;font-weight:500">Menu</b></div>', '#0D1015'),
     ('b', 380, 'ZDJĘCIE', '<div style="background:url(assets/img/mycie-800.webp) 50% 55%/cover"></div>', '#28323D'),
     ('c', 170, 'CO ROBISZ', '<div style="background:#F4F6F8;color:#14181F"><b style="left:36px;font-size:74px;letter-spacing:-.02em">Auto jak z&nbsp;salonu</b></div>', '#C6CDD4'),
     ('d', 330, 'CENY', '<div style="background:#fff;color:#14181F">' + ''.join(f'<i style="top:{8+k*104}px">{n}<u>{p}</u></i>' for k, (n, p) in enumerate([('Mycie', '199&nbsp;zł'), ('Wnętrze', '349&nbsp;zł'), ('Korekta lakieru', '899&nbsp;zł')])) + '</div>', '#C6CDD4'),
     ('e', 140, 'GODZINY', '<div style="background:#DCE4EC;color:#14181F"><b style="left:36px;font-size:52px;font-weight:600">Dziś otwarte do 18:00</b></div>', '#AEB9C4'),
     ('f', 140, 'TELEFON', '<div style="background:#1F55C4;color:#fff;justify-content:center"><b style="position:static;font-size:64px">Zadzwoń</b></div>', '#173F92')]
H = {b[0]: b[1] for b in B}
def lay(order, gap=36):
    y, o = 0, {}
    for k in order: o[k] = y; y += H[k] + gap
    return o
P0, P1, P2 = lay('abcdef'), lay('afbcde'), lay('afcbde')
PH = sum(H.values()) + 36 * 5
css = SUB_CSS + '#sub{color:#14181F}#sub b.k{color:#B02E28}' + r'''
#room{position:absolute;inset:0;background:radial-gradient(90% 62% at 46% 40%,#DFE7EA 0%,#C6D2D7 55%,#A9B8BF 100%);overflow:hidden;perspective:2600px;perspective-origin:50% 40%}
#rx,#rz,#pl{position:absolute;left:0;top:0;width:0;height:0;transform-style:preserve-3d}#rx{left:540px;top:930px}
#base{position:absolute;left:-60px;top:-60px;width:920px;height:BHpx;background:#F3F5F5;border-radius:56px;box-shadow:0 0 0 12px #14181F}
#bsh{position:absolute;left:-60px;top:-40px;width:1010px;height:BHpx;background:rgba(40,56,64,.34);filter:blur(40px);border-radius:80px;transform:translateZ(-70px)}
.k3{position:absolute;left:0;top:0;width:800px;transform-style:preserve-3d}.k3>.f{position:absolute;backface-visibility:hidden}
.sh3{position:absolute;left:0;top:0;width:800px;background:rgba(38,50,58,.38);filter:blur(14px);border-radius:14px}
.g{left:0;top:0;width:800px;background:#D8DDDF;color:#454D52;font-size:70px;font-weight:700;letter-spacing:.02em;display:flex;align-items:center;justify-content:center;border-radius:6px}
#kb .g:before{content:'';position:absolute;inset:0;background:linear-gradient(to top right,transparent 49.6%,#A6AFB3 49.6% 50.4%,transparent 50.4%),linear-gradient(to bottom right,transparent 49.6%,#A6AFB3 49.6% 50.4%,transparent 50.4%)}
#kb .g span{background:#D8DDDF;padding:0 30px;z-index:1}
.c{left:0;top:0;width:800px;border-radius:6px;overflow:hidden}.c>div{position:absolute;inset:0;display:flex;align-items:center}.c b{position:absolute;white-space:nowrap}
.c i{position:absolute;left:36px;right:36px;height:104px;line-height:104px;font-style:normal;font-size:52px;font-weight:500;box-shadow:0 2px 0 rgba(20,24,31,.14)}.c i:last-child{box-shadow:none}.c u{position:absolute;right:0;text-decoration:none;font-weight:700}
.s{background:#7E898F}
#cw{position:absolute;left:0;top:0;width:0;height:0;transform-style:preserve-3d}#cw svg{position:absolute;left:-14px;top:-10px;width:130px;height:130px;transform:translateZ(260px)}
#flag{position:absolute;left:0;top:0;width:0;height:0;transform-style:preserve-3d}#flag{z-index:2}#flag div{position:absolute;left:-250px;top:-176px;width:500px;height:130px;border-radius:12px;background:#B02E28;color:#fff;font-size:62px;font-weight:700;line-height:130px;text-align:center;opacity:0}
#flag div:after{content:'';position:absolute;left:238px;top:128px;width:24px;height:50px;background:#B02E28}
#top{position:absolute;left:0;right:0;top:0;height:540px;background:linear-gradient(rgba(224,232,235,.96) 60%,transparent);z-index:9}#bot{position:absolute;left:0;right:0;bottom:0;height:600px;background:linear-gradient(transparent,rgba(214,223,227,.98) 24%);z-index:9}
#hook{position:absolute;left:0;width:1080px;top:216px;text-align:center;z-index:20;font-weight:700;letter-spacing:-.025em;line-height:1.07;color:#14181F}
#hook .a{font-size:88px}#hook .b{font-size:120px;color:#B02E28}
#msg{position:absolute;left:180px;top:1300px;width:800px;height:140px;border-radius:70px 70px 12px 70px;background:#B02E28;color:#fff;font-size:44px;font-weight:600;line-height:140px;text-align:center;z-index:15;opacity:0;box-shadow:0 26px 60px rgba(90,20,16,.35)}
#lg{position:absolute;left:330px;top:216px;width:420px;z-index:25;opacity:0}#tag{position:absolute;left:0;width:1080px;top:350px;text-align:center;font-size:34px;color:#48545A;z-index:25;opacity:0}
'''.replace('BHpx', f'{PH+120}px')
def block(k, h, t, c, side):
    z = D // 2
    return f'''<div class="sh3" id="s{k}" style="height:{h}px"></div><div class="k3" id="k{k}" style="height:{h}px" data-s="{side}">
<div class="f g" style="height:{h}px;transform:translateZ({z}px)"><span>{t}</span></div><div class="f c" style="height:{h}px;transform:rotateX(180deg) translateZ({z}px)">{c}</div>
<div class="f s" style="left:0;top:{h/2-z}px;width:800px;height:{D}px;transform:rotateX(-90deg) translateZ({h/2}px)"></div><div class="f s" style="left:0;top:{h/2-z}px;width:800px;height:{D}px;transform:rotateX(90deg) translateZ({h/2}px)"></div>
<div class="f s" style="left:{400-z}px;top:0;width:{D}px;height:{h}px;transform:rotateY(90deg) translateZ(400px)"></div><div class="f s" style="left:{400-z}px;top:0;width:{D}px;height:{h}px;transform:rotateY(-90deg) translateZ(400px)"></div></div>'''
body = f'''
<div id="room"><div id="rx"><div id="rz"><div id="pl"><div id="bsh"></div><div id="base"></div>{''.join(block(*b) for b in B)}
<div id="flag"><div style="transform:translateZ(200px)">najpierw to</div></div><div id="cw">{CUR}</div></div></div></div></div>
<div id="top"></div><div id="bot"></div>
<div id="hook"><div class="a">Pierwsza wersja strony</div><div class="b">będzie brzydka.</div></div>
<div id="msg">Dzień dobry, mam pomysł na stronę</div>
<img id="lg" src="assets/szkico-lockup-dark.svg" alt=""><div id="tag">Strona w&nbsp;rolce to projekt koncepcyjny</div>
{subs(L, {'brzydka', 'klocki', 'telefonu', 'sypie', 'pierwsze', 'kolory', 'zdjęcia', 'ceny', 'klocków'})}
'''
js = subs_js(L, T) + f'const A={json.dumps(A)},DUR={DUR},P0={json.dumps(P0)},P1={json.dumps(P1)},P2={json.dumps(P2)},H={json.dumps(H)},Z={D//2};' + r'''
const K=['a','b','c','d','e','f'];
/* rx: pochylenie, rz: obrót stołu, (cx,cy): punkt planszy w środku kadru; kursor i chorągiewka stoją przodem do widza */
const BB=['#cw','#flag'];
const cam=(cx,cy,s,rx,rz,t,d,e='power3.inOut')=>{tl.to('#rx',{rotationX:rx,scale:s,duration:d,ease:e},t);tl.to('#rz',{rotationZ:rz,duration:d,ease:e},t);tl.to('#pl',{x:-cx,y:-cy,duration:d,ease:e},t);tl.to(BB,{rotationZ:-rz,rotationX:-rx,duration:d,ease:e},t)};
gsap.set('#rx',{rotationX:52,scale:.56});gsap.set('#rz',{rotationZ:-34});gsap.set('#pl',{x:-400,y:-680});gsap.set(BB,{rotationZ:34,rotationX:-52});
K.forEach(k=>{gsap.set('#k'+k,{y:P0[k],z:Z});gsap.set('#s'+k,{y:P0[k]+10,x:16,z:2})});
const go=(k,y,t,d=.45,e='power3.inOut')=>{tl.to('#k'+k,{y,duration:d,ease:e},t);tl.to('#s'+k,{y:y+10,duration:d,ease:e},t)};
/* przeniesienie klocka: w górę, nad innymi, w dół */
const hop=(k,y,t,d=.8,zz=300)=>{tl.to('#k'+k,{z:Z+zz,duration:d*.3,ease:'power2.out'},t);go(k,y,t+d*.2,d*.55);tl.to('#k'+k,{z:Z,duration:d*.28,ease:'power2.in'},t+d*.72)};
const flip=(k,t,deg,d=.6)=>{tl.to('#k'+k,{rotationX:deg,duration:d,ease:'power2.inOut'},t);tl.to('#k'+k,{z:Z+H[k]/2+40,duration:d*.5,ease:'power2.out'},t);tl.to('#k'+k,{z:Z,duration:d*.5,ease:'power2.in'},t+d*.5);
 const e=document.querySelector('#k'+k);tl.to('#k'+k+' .s',{backgroundColor:deg%360?e.dataset.s:'#7E898F',duration:.1},t+d*.45)};
/* 0: ostatni klocek właśnie spada */
tl.fromTo('#kf',{z:Z+420,rotationZ:9},{z:Z,rotationZ:0,duration:.5,ease:'power2.in'},0);
cam(400,690,.6,48,-26,.1,T[1]-.3,'sine.inOut');
tl.to('#hook',{opacity:0,y:-60,duration:.3,ease:'power2.in'},T[1]-.34);tl.set('#hook',{opacity:0},T[1]);tl.to('#top',{opacity:0,duration:.35},T[1]-.3);
/* 1: przelot nad szarymi klockami, każdy podskakuje */
cam(400,340,.92,46,-18,T[1]-.3,1.1);cam(400,900,.92,46,18,T[1]+1.1,1.9,'sine.inOut');
K.forEach((k,i)=>{const t=T[1]+.3+i*.42;tl.to('#k'+k,{z:Z+70,duration:.16,ease:'power2.out'},t);tl.to('#k'+k,{z:Z,duration:.18,ease:'power2.in'},t+.16)});
/* 2: telefon z dołu na górę */
gsap.set('#cw',{x:720,y:P0.f+90,z:2*Z,opacity:0});
cam(400,690,.62,50,-24,T[2]-.2,.9);
tl.to('#cw',{opacity:1,duration:.15},A.prz-.45);
tl.to('#cw',{x:560,z:2*Z+4,duration:.35,ease:'power3.out'},A.prz-.4);
tl.to('#cw',{z:2*Z+300,duration:.24,ease:'power2.out'},A.prz);tl.to('#cw',{y:P1.f+90,duration:.55,ease:'power3.inOut'},A.prz+.2);tl.to('#cw',{z:2*Z+4,duration:.25,ease:'power2.in'},A.prz+.72);
hop('f',P1.f,A.prz,1);['e','d','c','b'].forEach((k,i)=>go(k,P1[k],A.prz+.22+i*.07,.42));
tl.to('#cw',{opacity:0,duration:.2},A.gora+.45);
/* 3: gotowa strona, jeden ruch i sypie się reszta */
cam(400,690,.6,50,24,T[3]-.35,.9);
['a','f','b','c','d','e'].forEach((k,i)=>flip(k,T[3]-.32+i*.07,180,.5));
tl.set('#cw',{x:640,y:P1.b+220},A.rus-.5);tl.to('#cw',{opacity:1,duration:.15},A.rus-.42);tl.to('#cw',{x:560,duration:.3,ease:'power3.out'},A.rus-.4);
tl.to('#cw',{x:900,duration:.75,ease:'power2.inOut'},A.rus+.02);tl.to(['#kb','#sb'],{x:340,duration:.75,ease:'power2.inOut'},A.rus+.02);tl.to('#kb',{rotationZ:7,duration:.75,ease:'power2.inOut'},A.rus+.02);
const F={c:[-120,60,300,24,-30,-16],d:[90,120,360,206,24,20],e:[-260,220,260,150,-20,-34],f:[-220,-160,320,214,26,24],a:[200,-240,380,140,-24,-20]};
Object.keys(F).forEach((k,i)=>{const [x,y,z,rx,ry,rzz]=F[k],t=A.syp-.1+i*.09;tl.to('#k'+k,{x,y:P1[k]+y,rotationX:rx,rotationY:ry,rotationZ:rzz,duration:.5,ease:'power2.out'},t);tl.to('#k'+k,{z:Z+z,duration:.22,ease:'power2.out'},t);tl.to('#k'+k,{z:Z+40+i*30,duration:.34,ease:'bounce.out'},t+.22);tl.to('#s'+k,{x,y:P1[k]+y+20,rotation:rzz,duration:.5},t)});
tl.to('#cw',{opacity:0,duration:.2},A.syp+.5);
/* 4: przewijamy do szarych; ustalamy kolejność */
const t4=T[4]-.22;cam(400,690,.62,48,-22,t4,.8);
K.forEach((k,i)=>{tl.to('#k'+k,{x:0,y:P1[k],z:Z,rotationX:0,rotationY:0,rotationZ:0,duration:.5,ease:'power3.inOut'},t4+i*.03);tl.to('#s'+k,{x:16,y:P1[k]+10,rotation:0,duration:.5,ease:'power3.inOut'},t4+i*.03);tl.to('#k'+k+' .s',{backgroundColor:'#7E898F',duration:.1},t4+.2)});
hop('c',P2.c,A.ust,.95);go('b',P2.b,A.ust+.25,.45);
cam(400,480,.82,46,-14,A.ust+.5,1.2,'sine.inOut');
gsap.set('#flag',{x:400,y:P2.c+60,z:2*Z});
tl.fromTo('#flag div',{opacity:0,scale:.2,transformOrigin:'50% 130%'},{opacity:1,scale:1,duration:.45,ease:'back.out(1.8)'},A.pie-.05);
tl.to('#flag div',{opacity:0,scale:.5,duration:.2,ease:'power2.in'},T[5]);tl.set('#flag div',{opacity:0},T[5]+.22);
/* 5: klocki odwracają się na gotową stronę dokładnie na słowach */
cam(400,690,.63,42,18,T[5]-.15,1);
flip('a',A.kol-.2,180);flip('f',A.kol-.06,180);flip('c',A.kol+.08,180);flip('b',A.zdj-.15,180,.7);flip('d',A.cen-.25,180,.65);flip('e',A.cen-.1,180);
/* 6: kamera staje na wprost, klocki to już strona w telefonie */
cam(400,690,.6,14,-7,T[6]-.1,1.3);tl.to('#bot',{opacity:1,duration:.3},T[6]);
tl.to('#top',{opacity:1,duration:.4},T[6]+.6);
tl.fromTo('#msg',{opacity:0,scale:.4,transformOrigin:'100% 100%'},{opacity:1,scale:1,duration:.45,ease:'back.out(1.7)'},A.nap);
tl.to('#rz',{rotationZ:5,duration:DUR-T[6]-1.3,ease:'sine.inOut'},T[6]+1.22);
tl.to('#kf',{z:Z+90,duration:.18,ease:'power2.out'},A.klo);tl.to('#kf',{z:Z,duration:.2,ease:'power2.in'},A.klo+.18);
tl.fromTo('#lg',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},A.zac);tl.fromTo('#tag',{opacity:0},{opacity:1,duration:.5},A.zac+.35);
'''
kn = lambda t, v=.6: ('t_clink', round(t, 2), .16, v)   # klocek dotyka planszy
sfx = [('stamp', .5, .3, .5), ('whoosh', T[1] - .3, .5, .26)] + [kn(T[1] + .64 + i * .42, .4) for i in range(6)] + [('whoosh', T[2] - .2, .5, .24), ('click', A['prz'], .06, .6), ('whoosh', A['prz'] + .2, .4, .24), ('stamp', A['prz'] + 1, .3, .5)] \
    + [('whoosh', T[3] - .32, .5, .3), ('ding', T[3] + .35, .4, .28), ('click', A['rus'], .06, .6), ('t_crack', A['rus'] + .25, .3, .4), ('t_impact', A['syp'] + .1, .8, .7)] + [kn(A['syp'] + .3 + i * .11, .5) for i in range(5)] \
    + [('t_rewind', T[4] - .22, .5, .3), ('click', A['ust'], .06, .6), ('stamp', A['ust'] + .95, .3, .5), ('pop', A['pie'] - .02, .14, .45), ('whoosh', T[5] - .1, .5, .24), kn(A['kol'] + .4), kn(A['kol'] + .54), kn(A['kol'] + .68), ('stamp', A['zdj'] + .55, .3, .5), ('stamp', A['cen'] + .4, .3, .45), ('ding', A['cen'] + .5, .5, .35),
       ('whoosh', T[6] - .05, .6, .26), ('pop', A['nap'] + .02, .14, .45), kn(A['klo'] + .38, .5), ('t_bell', A['zac'], .5, .2)]
build('reel-klocki', 'Pierwsza wersja Twojej strony będzie brzydka', DUR, css, body, js, sfx, music=('loyalty-take-a-break', 6.0, .28), imgs=['sites/polysk-detailing/img/mycie-800.webp'])
vo_attach('reel-klocki', 'reel-klocki', 'k', L, T)
print('DUR', DUR, A)
