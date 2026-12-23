import sys, json, math; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, vo, wt, subs, subs_js, vo_attach, SUB_CSS
# ОХВАТ: «Kto ma hasło do Twojej strony?» Tablica śledcza, czerwona nić prowadzi kamerę od osoby do osoby. Postacie wymyślone.
L, T, end = vo('reel-haslo', 'h', [.16, .16, .16, .3, .2, .2, 0])
DUR = round(end + 1.9, 2)
A = dict(sled=wt(L, T, 0, 'zaczynamy'), kasia=wt(L, T, 1, 'kasia'), marek=wt(L, T, 2, 'marek'), alp=wt(L, T, 3, 'alpaki'), biesz=wt(L, T, 3, 'bieszczadach'),
         kart=wt(L, T, 4, 'karteczce'), pod=wt(L, T, 4, 'starą'), dom=wt(L, T, 5, 'domena'), hos=wt(L, T, 5, 'hosting'), pan=wt(L, T, 5, 'panel'), cie=wt(L, T, 5, 'ciebie'), wys=T[6], szu=wt(L, T, 6, 'szuka'))
CORK = "url(assets/img/cork.jpg)"
css = SUB_CSS + '#sub{text-shadow:0 3px 18px rgba(0,0,0,.9),0 0 3px rgba(0,0,0,.8)}#sub b.k{color:#FF8A80}' + r'''
#room{position:absolute;inset:0;background:#1A110B;overflow:hidden;perspective:1700px;perspective-origin:50% 45%}
#tilt{position:absolute;inset:0}
#world{position:absolute;left:0;top:0;width:2400px;height:4700px}
#cork{position:absolute;left:-1400px;top:-1200px;width:5200px;height:7000px;background:#7A5334 CORKIMG}
#vig{position:absolute;inset:0;background:radial-gradient(70% 46% at 50% 44%,rgba(255,226,180,.05) 0%,rgba(20,11,6,.08) 55%,rgba(10,6,3,.74) 100%)}
#bot{position:absolute;left:0;right:0;bottom:0;height:640px;background:linear-gradient(transparent,rgba(10,6,3,.82) 45%)}
#top{position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(rgba(10,6,3,.9) 55%,transparent)}
.pol{position:absolute;width:640px;height:740px;background:#F5F2EA;border-radius:4px;box-shadow:0 30px 50px rgba(0,0,0,.5)}
.pol .im{position:absolute;left:34px;top:34px;width:572px;height:560px;overflow:hidden;background:#C9C3B5}
.pol .im svg{display:block;width:572px;height:560px}
.pol .cp{position:absolute;left:0;right:0;top:612px;text-align:center;font-size:62px;font-weight:600;color:#1B1A18;letter-spacing:-.01em}
.pin{position:absolute;width:44px;height:44px;border-radius:50%;background:radial-gradient(circle at 34% 30%,#FF8D84,#C2362F 50%,#7D1C17);box-shadow:0 14px 14px rgba(0,0,0,.45);z-index:9}
.th{position:absolute;height:9px;border-radius:5px;background:linear-gradient(#EC5A50,#B3251E);box-shadow:0 14px 10px rgba(0,0,0,.35);transform-origin:0 50%;z-index:8}
.say{position:absolute;background:#fff;color:#111213;font-size:54px;font-weight:600;padding:20px 38px;border-radius:40px 40px 40px 6px;box-shadow:0 20px 40px rgba(0,0,0,.4);white-space:nowrap;z-index:10}
.say.r2{border-radius:40px 40px 6px 40px}
#hook{position:absolute;left:0;width:1080px;top:236px;text-align:center;color:#fff;z-index:20;font-weight:700;letter-spacing:-.025em;line-height:1.06}
#hook .a{font-size:112px}#hook .b{font-size:86px;color:#FF8A80}
#login{position:absolute;left:810px;top:420px;width:780px;height:560px;background:#F7F7F5;border-radius:12px;box-shadow:0 30px 60px rgba(0,0,0,.5);overflow:hidden}
#login .hd{height:84px;background:#DEDDD8}#login .hd i{position:absolute;left:36px;top:28px;width:420px;height:28px;border-radius:14px;background:#fff}
#login .lb{position:absolute;left:70px;font-size:36px;color:#56585B;font-weight:500}
#login .in{position:absolute;left:70px;width:640px;height:104px;border-radius:8px;background:#fff;box-shadow:inset 0 0 0 3px #C9C8C3;font-size:50px;line-height:104px;padding-left:30px;color:#111213;font-weight:600}
#login u{text-decoration:none;display:inline-block;margin-right:22px;opacity:0}#bad{opacity:0}
#login .in.e{box-shadow:inset 0 0 0 5px #C2362F}
#kb{position:absolute;left:760px;top:2830px;width:880px;height:330px;background:#CFCABD;border-radius:22px;box-shadow:0 26px 40px rgba(0,0,0,.5),inset 0 -12px 0 #A9A395;transform-origin:0 0;z-index:7;padding:26px}
#kb i{display:inline-block;width:62px;height:58px;margin:5px;border-radius:9px;background:#EFEBE0;box-shadow:0 5px 0 #A9A395;vertical-align:top}
#note{position:absolute;left:880px;top:2790px;width:600px;height:400px;background:#F6DE73;box-shadow:0 18px 30px rgba(0,0,0,.4);z-index:6;color:#2A2410;text-align:center}
#note small{display:block;margin-top:84px;font-size:58px;font-weight:500}#note b{display:block;font-size:92px;font-weight:700;letter-spacing:-.02em;line-height:1.1}
#note i{position:absolute;right:26px;bottom:20px;width:150px;height:150px;border-radius:50%;box-shadow:inset 0 0 0 9px rgba(120,72,30,.3)}
#file{position:absolute;left:720px;top:3850px;width:960px;height:800px;background:#FBFAF6;border-radius:6px;box-shadow:0 34px 60px rgba(0,0,0,.5);color:#111213}
#file h3{position:absolute;left:70px;top:60px;font-size:74px;font-weight:700;letter-spacing:-.02em}#file h4{position:absolute;right:70px;top:86px;font-size:40px;font-weight:500;color:#56585B}
.fr{position:absolute;left:70px;right:70px;height:180px;box-shadow:0 -2px 0 rgba(17,18,19,.14);font-size:66px;font-weight:600;line-height:180px}
.fr span{position:absolute;right:0;top:0;text-align:right;width:400px}.fr .o{color:#77797C;font-weight:500}.fr .n{color:#B02E28;font-weight:700}
.fr .o:after{content:'';position:absolute;right:-8px;top:92px;width:196px;height:7px;background:#B02E28;transform:rotate(-5deg)}
#th5{z-index:5}
#st2{position:absolute;left:1070px;top:4612px;width:560px;height:180px;border-radius:14px;background:#B02E28;color:#fff;font-size:104px;font-weight:700;letter-spacing:.02em;line-height:180px;text-align:center;box-shadow:inset 0 0 0 10px #B02E28,inset 0 0 0 17px #fff,0 24px 40px rgba(0,0,0,.45);z-index:11}
#lg{position:absolute;left:330px;top:236px;width:420px;z-index:25;opacity:0}#tag{position:absolute;left:0;width:1080px;top:376px;text-align:center;font-size:34px;color:#E9E2D6;z-index:25;opacity:0}
'''.replace('CORKIMG', CORK)
BG = lambda a, b: f'<rect width="572" height="560" fill="{a}"/><rect y="400" width="572" height="160" fill="{b}"/>'
TY = '<svg viewBox="0 0 572 560">' + BG('#B9C0C2', '#A2AAAC') + '<path d="M76 560c0-150 90-205 210-205s210 55 210 205z" fill="#2E3A44"/><path d="M246 330h80v60q-40 34-80 0z" fill="#D8A988"/><ellipse cx="286" cy="232" rx="104" ry="122" fill="#E6BA9A"/><path d="M178 226c-10-130 70-150 116-146 70 0 112 56 98 146-10-40-34-62-58-70-50 22-110 18-134 14-14 14-20 34-22 56z" fill="#4A3527"/><path d="M222 212q22-16 42 0M308 212q22-16 42 0" stroke="#3A2A20" stroke-width="9" fill="none" stroke-linecap="round"/><circle cx="244" cy="240" r="9" fill="#2A2320"/><circle cx="328" cy="240" r="9" fill="#2A2320"/><path d="M262 300q24 10 50-6" stroke="#8A4E3A" stroke-width="8" fill="none" stroke-linecap="round"/></svg>'
KA = '<svg viewBox="0 0 572 560">' + BG('#D9CDB6', '#C6B899') + '<path d="M150 210c0-120 70-154 136-154s136 34 136 154v150H150z" fill="#8C3B22"/><path d="M86 560c0-140 84-194 200-194s200 54 200 194z" fill="#5C7A6B"/><path d="M250 326h72v62q-36 30-72 0z" fill="#E0B090"/><ellipse cx="286" cy="236" rx="96" ry="114" fill="#F0C6A6"/><path d="M186 214c0-80 50-112 100-112s100 32 100 112c-60-6-110-24-136-58-10 30-30 48-64 58z" fill="#A3482B"/><g fill="none" stroke="#1F1F1F" stroke-width="8"><circle cx="244" cy="238" r="32"/><circle cx="328" cy="238" r="32"/><path d="M276 236h20"/></g><circle cx="246" cy="240" r="8" fill="#222"/><circle cx="326" cy="240" r="8" fill="#222"/><path d="M250 296q36 30 72 0" stroke="#A8402F" stroke-width="9" fill="none" stroke-linecap="round"/><rect x="390" y="430" width="120" height="100" rx="8" fill="#F5F2EA"/><path d="M510 455q44 0 40 34-4 26-40 24" stroke="#F5F2EA" stroke-width="14" fill="none"/></svg>'
MA = '<svg viewBox="0 0 572 560">' + BG('#8E9AA6', '#76828E') + '<path d="M70 560c0-150 92-200 216-200s216 50 216 200z" fill="#23262A"/><path d="M286 372v188" stroke="#4A4E54" stroke-width="8"/><ellipse cx="286" cy="236" rx="104" ry="120" fill="#DDAF8D"/><path d="M182 246c4 130 54 160 104 160s100-30 104-160c-20 40-40 52-60 50-30-10-58-10-88 0-20 2-40-10-60-50z" fill="#3B2A1E"/><path d="M172 196c0-86 54-122 114-122s114 36 114 122z" fill="#C2362F"/><path d="M160 190h252q14 0 14 16t-14 16H160q-14 0-14-16t14-16z" fill="#97251F"/><circle cx="246" cy="250" r="9" fill="#222"/><circle cx="326" cy="250" r="9" fill="#222"/><path d="M258 326q28 14 56 0" stroke="#D88A72" stroke-width="9" fill="none" stroke-linecap="round"/><rect x="60" y="440" width="200" height="120" rx="10" fill="#C9CED3"/><circle cx="160" cy="500" r="14" fill="#8E9AA6"/></svg>'
fl = lambda pts, f: ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>' for x, y, r in pts)
AL = '<svg viewBox="0 0 572 560"><rect width="572" height="560" fill="#A9CBD9"/><path d="M0 300l110-120 96 96 120-150 130 150 116-90v374H0z" fill="#6F9A86"/><path d="M0 400q150-70 300-30t272-20v210H0z" fill="#5D8248"/>' \
  '<g stroke="#D9C6A5" stroke-width="30" stroke-linecap="round"><path d="M176 430v84M236 440v76M330 440v76M384 430v84"/></g>' \
  + fl([(170, 390, 62), (230, 360, 70), (300, 356, 72), (364, 370, 66), (400, 400, 54), (200, 420, 56), (280, 420, 62), (350, 420, 56), (426, 372, 26)], '#F3E7CF') \
  + fl([(168, 330, 44), (160, 280, 42), (156, 236, 42)], '#F3E7CF') + '<ellipse cx="146" cy="184" rx="58" ry="50" fill="#F3E7CF"/>' + fl([(120, 142, 26), (150, 130, 30), (180, 144, 26)], '#FFF6E2') \
  + '<path d="M188 146l12-50 20 56zM104 146l-10-48-18 52z" fill="#E4D2AE"/><g id="mouth"><ellipse cx="120" cy="206" rx="40" ry="26" fill="#E0CCA6"/><path d="M100 212q20 12 42 0" stroke="#6B4F35" stroke-width="6" fill="none" stroke-linecap="round"/></g><circle cx="108" cy="196" r="4" fill="#4A3527"/><circle cx="132" cy="172" r="10" fill="#241B14"/><circle cx="168" cy="172" r="10" fill="#241B14"/>' \
  '<path d="M430 560c0-110 22-150 62-150s66 40 66 150z" fill="#23262A"/><circle cx="492" cy="366" r="40" fill="#DDAF8D"/><path d="M453 374c2 48 20 62 39 62s38-14 39-62c-20 20-58 20-78 0z" fill="#3B2A1E"/><path d="M448 352q44-66 88 0z" fill="#C2362F"/></svg>'
CARDS = dict(ty=(560, 1300, -5, TY, 'Ty'), ka=(1800, 1460, 4, KA, 'Kasia, biuro'), ma=(620, 2140, -3, MA, 'Marek, 2019'), al=(1840, 2300, 5, AL, 'Bieszczady'))
def pin(x, y): return f'<div class="pin" style="left:{x-22}px;top:{y-22}px"></div>'
PINS = [(1200, 440)] + [(CARDS[k][0], CARDS[k][1] - 340) for k in CARDS] + [(1200, 2800), (1200, 3870)]
ths = ''
for i, ((x1, y1), (x2, y2)) in enumerate(zip(PINS, PINS[1:])):
    ths += f'<div class="th" id="th{i}" style="left:{x1}px;top:{y1-4}px;width:{math.hypot(x2-x1, y2-y1):.0f}px" data-r="{math.degrees(math.atan2(y2-y1, x2-x1)):.2f}"></div>'
pol = ''.join(f'<div class="pol" id="{k}" data-r="{r}" style="left:{x-320}px;top:{y-370}px"><div class="im">{s}</div><div class="cp">{c}</div></div>' for k, (x, y, r, s, c) in CARDS.items())
keys = '<i></i>' * 33
body = f'''
<div id="room"><div id="tilt"><div id="world"><div id="cork"></div>
 <div id="login"><div class="hd"><i></i></div><div class="lb" style="top:118px">Panel strony</div><div class="in" style="top:172px">twojafirma</div><div class="lb" style="top:310px">Hasło</div><div class="in e" style="top:364px;color:#B02E28">'''+''.join('<u>?</u>' for _ in range(7))+f'''</div><div class="lb" id="bad" style="top:486px;color:#B02E28;font-weight:600">Błędne hasło</div></div>
 {pol}<div id="note"><small>hasło:</small><b>to co zwykle</b><i></i></div><div id="kb">{keys}</div>
 <div id="file"><h3>Strona firmy</h3><h4>zapisane na:</h4>{''.join(f'<div class="fr" style="top:{210+i*182}px">{n}<span class="o" id="o{i}">Marek</span><span class="n" id="n{i}">Ty</span></div>' for i, n in enumerate(['Domena', 'Hosting', 'Panel']))}</div>
 <div id="st2">TWOJE</div>
 {ths}{''.join(pin(*p) for p in PINS)}
 <div class="say" id="s1" style="left:760px;top:880px">Kasia ma!</div>
 <div class="say r2" id="s2" style="left:1320px;top:1040px">Marek robił.</div>
 <div class="say" id="s3" style="left:690px;top:1690px">Marek? Halo?</div>
 <div class="say r2" id="s4" style="left:1420px;top:1880px">Hmm?</div>
</div></div>
<div id="vig"></div><div id="top"></div><div id="bot"></div></div>
<div id="hook"><div class="a">Kto ma hasło</div><div class="b">do Twojej strony?</div></div>
<img id="lg" src="assets/szkico-lockup-light.svg" alt=""><div id="tag">Postacie w&nbsp;rolce są wymyślone</div>
{subs(L, {'hasło', 'kasia', 'marek', 'alpaki', 'karteczce', 'domena', 'hosting', 'panel', 'ciebie', 'marka'})}
'''
js = subs_js(L, T) + f'const A={json.dumps(A)},P={json.dumps(PINS)};' + r'''
document.querySelectorAll('.th,.pol').forEach(e=>gsap.set(e,{rotation:+e.dataset.r}));
gsap.set('.th',{scaleX:0});gsap.set('#kb',{rotation:0});
const cam=(cx,cy,s,t,d,rx,ry,e='power3.inOut')=>{tl.to('#world',{x:540-s*cx,y:850-s*cy,scale:s,duration:d,ease:e},t);tl.to('#tilt',{rotationX:rx,rotationY:ry,duration:d,ease:e},t)};
gsap.set('#world',{transformOrigin:'0 0',x:540-.98*1200,y:850-.98*730,scale:.98});gsap.set('#tilt',{rotationX:14,rotationY:-10});
const thr=(i,t,d)=>tl.to('#th'+i,{scaleX:1,duration:d,ease:'power2.inOut'},t);
const say=(id,t,o='0% 100%')=>tl.fromTo(id,{opacity:0,scale:.3,transformOrigin:o},{opacity:1,scale:1,duration:.4,ease:'back.out(1.9)'},t);
/* 0: hak i zamknięty panel; lekki najazd */
cam(1200,730,1.1,0,A.sled-.05,8,6,'sine.inOut');
tl.to('#hook',{opacity:0,y:-60,duration:.35,ease:'power2.in'},T[1]-.35);tl.set('#hook',{opacity:0},T[1]);tl.to('#top',{opacity:0,duration:.4},T[1]-.3);
document.querySelectorAll('#login u').forEach((e,i)=>tl.to(e,{opacity:1,duration:.05},.25+i*.13));
tl.fromTo('#bad',{opacity:0,y:-16},{opacity:1,y:0,duration:.3,ease:'back.out(2)'},1.35);
/* 1: nić prowadzi do właściciela, potem do Kasi */
thr(0,A.sled,.75);cam(560,1300,1.12,A.sled+.12,.9,7,9);
say('#s1',T[1]+.55);
thr(1,A.kasia-.35,.6);cam(1800,1460,1.12,A.kasia-.25,.75,8,-9);
/* 2: Kasia odsyła do Marka */
say('#s2',T[2]+.2,'100% 100%');
thr(2,A.marek-.4,.6);cam(620,2140,1.12,A.marek-.3,.8,9,9);
/* 3: Marek nie odbiera; alpaka */
say('#s3',T[3]+.3);
thr(3,A.alp-.55,.6);cam(1840,2300,1.12,A.alp-.45,.8,8,-9);
[0,1,2,3].forEach(k=>tl.to('#mouth',{x:k%2?0:-9,y:k%2?0:4,duration:.16,ease:'sine.inOut'},A.alp+.4+k*.17));
say('#s4',A.biesz+.35,'100% 100%');
/* 4: klawiatura podnosi się, karteczka */
thr(4,T[4]-.35,.6);cam(1200,2990,1.0,T[4]-.28,.8,6,5);
tl.to('#kb',{rotation:-3,duration:.12,ease:'power2.out'},A.kart-.1);
tl.to('#kb',{rotation:24,x:-40,y:300,duration:.65,ease:'power3.inOut'},A.kart+.05);
tl.to('#note',{scale:1.12,duration:.5,ease:'back.out(1.6)'},A.pod);
/* 5: porządek w papierach */
thr(5,T[5]-.35,.5);cam(1200,4270,1.02,T[5]-.25,.75,7,-6);
[['0',A.dom],['1',A.hos],['2',A.pan]].forEach(([i,t])=>{tl.to('#o'+i,{opacity:0,rotationX:80,duration:.16,ease:'power2.in'},t);tl.set('#o'+i,{opacity:0},t+.18);
 tl.fromTo('#n'+i,{opacity:0,rotationX:-80,scale:1.3},{opacity:1,rotationX:0,scale:1,duration:.32,ease:'back.out(2)'},t+.14)});
tl.fromTo('#st2',{opacity:0,scale:2.4,rotation:-16},{opacity:1,scale:1,rotation:-7,duration:.24,ease:'power4.in'},A.cie-.14);
/* 6: odjazd na całą tablicę */
cam(1200,1330,.33,A.wys-.2,1.5,16,-7);tl.to('#top',{opacity:1,duration:.6},A.wys+.5);
tl.to('#tilt',{rotationY:7,duration:DURX-A.wys-1.4,ease:'sine.inOut'},A.wys+1.32);
tl.fromTo('#lg',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},A.szu);tl.fromTo('#tag',{opacity:0},{opacity:1,duration:.5},A.szu+.35);
'''.replace('DURX', str(DUR))
# pinezka: stuk w chwili, gdy kamera dolatuje do kolejnej karty
sfx = [('t_tick', t, .2, .75) for t in (A['sled'] + .57, A['kasia'] + .14, A['marek'] + .11, A['alp'] - .06, T[4] + .1, T[5] + .1)] + [('type', .25, .95, .34), ('error', 1.35, .4, .3), ('whoosh', A['sled'] + .1, .5, .3), ('pop', T[1] + .55, .14, .4), ('whoosh', A['kasia'] - .3, .5, .28), ('pop', T[2] + .2, .14, .4),
       ('whoosh', A['marek'] - .35, .5, .28), ('pop', T[3] + .3, .14, .4), ('whoosh', A['alp'] - .5, .5, .28), ('boing', A['biesz'] + .35, .5, .3),
       ('whoosh', T[4] - .3, .5, .26), ('paper', A['kart'] + .37, .5, .55), ('error', A['pod'], .35, .22), ('whoosh', T[5] - .3, .5, .26),
       ('click', A['dom'] + .1, .06, .55), ('click', A['hos'] + .1, .06, .55), ('click', A['pan'] + .1, .06, .55), ('stamp', A['cie'] + .06, .4, .55),
       ('whoosh', A['wys'], .6, .3), ('ding', A['szu'], .5, .25)]
build('reel-haslo', 'Kto ma hasło do Twojej strony', DUR, css, body, js, sfx, music=('malaventura-breeze-funk', 78.9, .3), imgs=['studio/video/textures/cork.jpg'])
vo_attach('reel-haslo', 'reel-haslo', 'h', L, T)
print('DUR', DUR, A)
