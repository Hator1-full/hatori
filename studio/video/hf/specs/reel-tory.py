import sys, json; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, cursor, vo, wt, subs, subs_js, vo_attach, SUB_CSS
# ПРОЦЕСС: «Nowa strona, a Google dalej wozi ludzi do starej». Kolejka-klient, zerwany tor (404) → przekierowania 301 jako nowe tory.
L, T, end = vo('reel-tory', 't', [.18, .2, .24, .2, .2, .22, 0])
DUR = round(end + 1.8, 2)
A = dict(nowa=wt(L, T, 0, 'nową'), goo=wt(L, T, 0, 'google'), klika=wt(L, T, 1, 'klika'), sciana=wt(L, T, 1, 'ścianę'), nie=wt(L, T, 2, 'nie'), jedzie=wt(L, T, 2, 'jedzie'), konk=wt(L, T, 2, 'konkurencji'),
         spis=wt(L, T, 3, 'spisujemy'), wsz=wt(L, T, 3, 'wszystkie'), adr=wt(L, T, 3, 'adresy'), kaz=wt(L, T, 4, 'każdego'), klad=wt(L, T, 4, 'kładziemy'), tor=wt(L, T, 4, 'tor'),
         nz=wt(L, T, 5, 'nawet'), prz=wt(L, T, 5, 'przeprowadziłeś'), nap=wt(L, T, 6, 'napisz'), zan=wt(L, T, 6, 'zanim'), wyl=wt(L, T, 6, 'wyłączysz'))
css = SUB_CSS + '#sub{color:#111213}#sub b.k{color:#B02E28}' + r'''
#sky{position:absolute;inset:0;background:linear-gradient(#DDE6EA 0%,#EEF0EE 34%,#E7E5DE 60%,#DEDBD2 100%)}
#view{position:absolute;inset:0;perspective:1500px;perspective-origin:50% 26%;overflow:hidden}
#rot{position:absolute;left:540px;top:1240px;width:0;height:0;transform-style:preserve-3d}
#pl{position:absolute;left:0;top:0;width:2400px;height:3600px;transform-style:preserve-3d}
#gr{position:absolute;left:-2600px;top:-2400px;width:7600px;height:8400px;background:#E4E1D8}
.bk{position:absolute;background:#D9D5C9;border-radius:30px}
.tr{position:absolute;width:104px;transform-origin:50% 100%;background:linear-gradient(90deg,transparent 14px,#5A5D61 14px,#5A5D61 26px,transparent 26px,transparent 78px,#5A5D61 78px,#5A5D61 90px,transparent 90px),repeating-linear-gradient(0deg,#A98A66 0 18px,transparent 18px 46px)}
.tr.nw{background:linear-gradient(90deg,transparent 14px,#C2362F 14px,#C2362F 28px,transparent 28px,transparent 76px,#C2362F 76px,#C2362F 90px,transparent 90px),repeating-linear-gradient(0deg,#3A3C3F 0 18px,transparent 18px 46px)}
.bb{position:absolute;width:0;height:0;transform-style:preserve-3d}
.bb .p{position:absolute;bottom:0;transform-origin:50% 100%;white-space:nowrap}
.sg{left:0;text-align:center}
.sg b{display:block;background:#6A6D71;color:#fff;font-size:62px;font-weight:600;padding:20px 36px;border-radius:10px;box-shadow:0 10px 24px rgba(17,18,19,.2)}
.sg.bl b{background:#1B1C1E}.sg.nw b{background:#B02E28}.sg i{display:block;width:14px;height:120px;margin:0 auto;background:#55585C}
.dot{position:absolute;right:-34px;top:-34px;width:84px;height:84px;border-radius:50%;background:#B02E28;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 7px #fff}
.dot svg{width:50px;height:44px}
#tn{position:absolute;width:0;height:0;transform-style:preserve-3d}
#tn div{position:absolute}
#tn .s1{left:-68px;top:-250px;width:136px;height:250px;background:#D2443B;border-radius:18px;transform:translateZ(110px)}
#tn .s1 i{position:absolute;left:22px;right:22px;top:26px;height:60px;border-radius:12px;background:#B02E28}
#tn .s2{left:-68px;top:-110px;width:136px;height:110px;background:#A32A24;transform-origin:50% 100%;transform:rotateX(-90deg);border-radius:14px 14px 4px 4px}
#tn .s2 i{position:absolute;left:18px;right:18px;top:16px;height:44px;border-radius:8px;background:#F4E3B4}
#tn .s3{left:-68px;top:-250px;width:110px;height:250px;background:#8E241F;transform-origin:0 50%;transform:rotateY(-90deg)}
#tn .s4{left:-42px;top:-250px;width:110px;height:250px;background:#8E241F;transform-origin:100% 50%;transform:rotateY(90deg)}
#tn .sh{left:-90px;top:-258px;width:190px;height:290px;background:rgba(40,34,24,.28);border-radius:30px;filter:blur(12px)}
#wall .p{left:-270px;width:540px;height:300px;border-radius:8px;background:#8D9195 repeating-linear-gradient(0deg,transparent 0 66px,#7A7E82 66px 72px);color:#fff;text-align:center;box-shadow:0 -14px 0 #A6AAAD}
#wall b{display:block;font-size:180px;font-weight:700;line-height:300px;letter-spacing:-.02em}
#web .p{left:-520px;width:1040px;height:1180px;background:#fff;border-radius:22px;overflow:hidden;box-shadow:0 0 0 10px #1B1C1E,0 0 90px rgba(17,18,19,.18)}
#web .h{height:104px;background:#1B1C1E;color:#fff;font-size:46px;line-height:104px;padding:0 44px;font-weight:500}
#web .h span{position:absolute;left:180px;right:44px;top:20px;height:64px;line-height:62px;border-radius:32px;background:#35373A;padding:0 32px;font-size:40px}
#web .im{position:absolute;left:0;right:0;top:104px;height:460px;background:url(assets/img/polerowanie.webp) 50% 40%/cover}
#web .im:after{content:'';position:absolute;inset:0;background:linear-gradient(rgba(10,14,20,.25),rgba(10,14,20,.75))}
#web .tt{position:absolute;left:52px;top:390px;color:#fff;font-size:92px;font-weight:700;letter-spacing:-.02em;z-index:2}
#web .rw{position:absolute;left:52px;right:52px;height:128px;line-height:128px;font-size:54px;font-weight:500;color:#111213;box-shadow:0 2px 0 rgba(17,18,19,.12)}#web .rw b{position:absolute;right:0;font-weight:700}
#res{position:absolute;left:90px;top:1000px;width:900px;height:330px;background:#fff;border-radius:16px;box-shadow:0 34px 80px rgba(17,18,19,.24);z-index:12;padding:38px 46px;color:#111213}
#res .u{font-size:36px;color:#56585B}#res .u em{font-style:normal;color:#B02E28;font-weight:600}
#res .n{font-size:58px;font-weight:700;color:#26399B;margin-top:12px;letter-spacing:-.015em}#res .d{font-size:36px;color:#3E4043;margin-top:12px}
#hook{position:absolute;left:0;width:1080px;top:216px;text-align:center;z-index:20;font-weight:700;letter-spacing:-.025em;line-height:1.06;color:#111213}
#hook .a{font-size:104px}#hook .b{font-size:74px;color:#B02E28;margin-top:6px}
#sheet{position:absolute;left:0;right:0;bottom:0;height:560px;background:linear-gradient(transparent,rgba(238,236,230,.94) 34%);z-index:10}
#tg{position:absolute;left:110px;top:760px;width:860px;height:250px;border-radius:18px;background:#fff;box-shadow:0 34px 90px rgba(17,18,19,.25);z-index:14;opacity:0;color:#111213}
#tg b{position:absolute;left:56px;top:54px;font-size:68px;font-weight:700;letter-spacing:-.02em}#tg small{position:absolute;left:56px;top:148px;font-size:40px;color:#56585B}
#sw{position:absolute;right:54px;top:70px;width:200px;height:110px;border-radius:55px;background:#2F7D4F}#kn{position:absolute;left:98px;top:8px;width:94px;height:94px;border-radius:50%;background:#fff;box-shadow:0 6px 14px rgba(0,0,0,.25)}
#msg{position:absolute;left:250px;top:1070px;width:720px;height:140px;border-radius:70px 70px 12px 70px;background:#B02E28;color:#fff;font-size:46px;font-weight:600;line-height:140px;text-align:center;z-index:15;opacity:0;box-shadow:0 26px 60px rgba(176,46,40,.35)}
#fog{position:absolute;inset:0;background:#EEECE6;z-index:11;opacity:0}
#lg{position:absolute;left:330px;top:330px;width:420px;z-index:25;opacity:0}#tag{position:absolute;left:0;width:1080px;top:470px;text-align:center;font-size:34px;color:#56585B;z-index:25;opacity:0}
'''
CKW = '<svg viewBox="0 0 36 32"><path d="M4 16l9 9L32 5" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def track(i, x, y1, y0, cls='', dx=0):
    """tor od (x,y0) w górę do (x+dx,y1)"""
    import math
    h = math.hypot(dx, y0 - y1); a = math.degrees(math.atan2(dx, y0 - y1))
    return f'<div class="tr {cls}" id="{i}" data-r="{a:.2f}" style="left:{x-52}px;top:{y0-h:.0f}px;height:{h:.0f}px"></div>'
sign = lambda i, x, y, t, cls='', ck='': f'<div class="bb" id="{i}" style="left:{x}px;top:{y}px"><div class="p sg {cls}"><b>{t}</b><i></i>{ck}</div></div>'
OLD = [(420, 'o0', '/oferta-2019'), (1200, 'o1', '/cennik-2019'), (1980, 'o2', '/kontakt.php')]
NEW = [(620, 'n0', '/oferta'), (1200, 'n1', '/cennik'), (1780, 'n2', '/kontakt')]
blocks = [(-500, 2350, 760, 420), (500, 2700, 460, 700), (1500, 3000, 700, 500), (-600, 1800, 600, 340), (2300, 1500, 700, 500), (-500, 500, 700, 900), (2150, 300, 800, 800), (760, 1700, 260, 300), (1420, 1650, 300, 240)]
body = f'''
<div id="sky"></div>
<div id="view"><div id="rot"><div id="pl"><div id="gr"></div>
 {''.join(f'<div class="bk" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div>' for x, y, w, h in blocks)}
 {track('a1', 1200, 1420, 3900)}{track('a0', 420, 1500, 2300)}{track('a2', 1980, 1500, 2300)}{track('side', 1200, 1860, 2300, '', 560)}
 {track('z0', 420, 860, 1500, 'nw', 200)}{track('z1', 1200, 600, 1420, 'nw')}{track('z2', 1980, 860, 1500, 'nw', -200)}
 <div class="bb" id="web" style="left:1200px;top:360px"><div class="p"><div class="h">Połysk<span>polysk.pl/cennik</span></div><div class="im"></div><div class="tt">Cennik</div>
  {''.join(f'<div class="rw" style="top:{590+k*140}px">{n}<b>{c}</b></div>' for k, (n, c) in enumerate([('Mycie detailingowe', '199&nbsp;zł'), ('Czyszczenie wnętrza', '349&nbsp;zł'), ('Korekta lakieru', 'od&nbsp;899&nbsp;zł')]))}</div></div>
 {''.join(sign(i, x + (330 if i != 'n0' else -330), 880, t, 'nw') for x, i, t in NEW)}
 <div class="bb" id="wall" style="left:1200px;top:1400px"><div class="p"><b>404</b></div></div>
 {''.join(sign(i, x + dict(o0=-150, o1=470, o2=150)[i], 1700 if i == 'o1' else 1480, t, '', f'<span class="dot">{CKW}</span>') for x, i, t in OLD)}
 {sign('kk', 1810, 1830, 'Konkurencja', 'bl')}
 <div id="tn"><div class="sh"></div><div class="s3"></div><div class="s4"></div><div class="s2"><i></i></div><div class="s1"><i></i></div></div>
</div></div></div>
<div id="sheet"></div><div id="fog"></div>
<div id="hook"><div class="a">Nowa strona działa.</div><div class="b">Klienci jadą na starą.</div></div>
<div id="res"><div class="u">polysk.pl<em>/cennik-2019</em></div><div class="n">Cennik detailingu | Połysk</div><div class="d">Mycie, wnętrze, korekta lakieru.</div></div>
<div id="tg"><b>Stara strona</b><small>polysk.pl/cennik-2019</small><div id="sw"><div id="kn"></div></div></div>
<div id="msg">Zmieniam stronę. Pomożecie?</div>
<img id="lg" src="assets/szkico-lockup-dark.svg" alt=""><div id="tag">Projekt koncepcyjny</div>
{subs(L, {'nową', 'starą', 'ścianę', 'konkurencji', 'wszystkie', 'tor', 'napisz'})}
{cursor()}
'''
js = subs_js(L, T) + f'const A={json.dumps(A)},DUR={DUR};' + r'''
document.querySelectorAll('.tr').forEach(e=>gsap.set(e,{rotation:+e.dataset.r}));
/* kamera: punkt planszy (cx,cy) ląduje w (540,1240); szyldy zawsze stoją pionowo do widza */
const BB=gsap.utils.toArray('.bb');
const camSet=(cx,cy,s,rx,rz)=>{gsap.set('#rot',{scale:s,rotationX:rx,rotationZ:rz});gsap.set('#pl',{x:-cx,y:-cy});gsap.set(BB,{rotationZ:-rz});gsap.set('.bb .p',{rotationX:-rx+6})};
const cam=(cx,cy,s,rx,rz,t,d,e='power3.inOut')=>{tl.to('#rot',{scale:s,rotationX:rx,rotationZ:rz,duration:d,ease:e},t);tl.to('#pl',{x:-cx,y:-cy,duration:d,ease:e},t);
 tl.to(BB,{rotationZ:-rz,duration:d,ease:e},t);tl.to('.bb .p',{rotationX:-rx+6,duration:d,ease:e},t)};
gsap.set('.sg',{xPercent:-50,x:0});gsap.set(['.dot'],{scale:0});gsap.set('.tr.nw',{clipPath:'inset(100% 0% 0% 0%)'});gsap.set(['#n0','#n1','#n2'],{scale:0});gsap.set('#kk',{scale:0});gsap.set('#tn',{x:1200,y:2440});
camSet(1200,2240,.45,54,0);gsap.set('#web .p',{scale:.31});
/* 1: nowa strona za zerwanym torem; wynik wyszukiwania prowadzi do starego adresu */
gsap.set('#res',{y:900,opacity:1});
cam(1200,2170,.49,54,3,0,A.goo-.1,'sine.inOut');
tl.to('#web .p',{scale:.56,duration:.8,ease:'power3.inOut'},A.goo-.1);
tl.to('#hook',{opacity:0,y:-50,duration:.35,ease:'power2.in'},A.goo-.25);tl.set('#hook',{opacity:0},A.goo+.12);
tl.to('#res',{y:0,duration:.6,ease:'expo.out'},A.goo-.1);
tl.set('#cur',{x:960,y:1370},A.goo+.3);tl.to('#cur',{opacity:1,duration:.15},A.goo+.35);mv('#cur',470,1120,A.klika-.6,.55);clk('#cur','#rip',A.klika+.02);
tl.to('#res',{scale:.96,duration:.08,yoyo:true,repeat:1},A.klika+.02);
/* 2: karta zjeżdża, kolejka rusza i staje na 404 */
tl.to('#cur',{opacity:0,duration:.15},A.klika+.25);tl.to('#res',{y:950,duration:.45,ease:'expo.in'},A.klika+.22);tl.set('#res',{opacity:0},A.klika+.7);
cam(1200,1780,1.02,62,-5,A.klika+.25,A.sciana-A.klika+.1,'power2.inOut');
tl.to('#tn',{y:1715,duration:A.sciana+.08-A.klika-.3,ease:'power2.in'},A.klika+.3);
tl.to('#tn',{y:1775,duration:.35,ease:'back.out(2)'},A.sciana+.08);
tl.to('#wall b',{scale:1.14,duration:.1,yoyo:true,repeat:1,ease:'power2.out'},A.sciana+.08);
/* 3: cofa i skręca do konkurencji */
tl.to('#tn',{y:2290,duration:A.jedzie-T[2]+.1,ease:'power2.inOut'},T[2]-.05);
cam(1480,1980,.86,57,8,T[2]-.05,1.5);
tl.fromTo('#kk',{scale:0},{scale:1,duration:.45,ease:'back.out(1.7)',immediateRender:false},A.jedzie-.25);
tl.to('#tn',{rotation:51.7,duration:.3,ease:'sine.inOut'},A.jedzie+.1);tl.to('#tn',{x:1700,y:1905,duration:A.konk-A.jedzie+.35,ease:'power2.in'},A.jedzie+.2);
/* 4: lot nad mapę, odhaczamy stare adresy */
cam(1200,1600,.43,46,0,T[3]-.15,1);
tl.to('#kk',{scale:0,duration:.25,ease:'power2.in'},T[3]);tl.to('#side',{opacity:0,duration:.3},T[3]);tl.to('#tn',{scale:0,duration:.25,ease:'power2.in'},T[3]-.02);
[['#o0',A.spis],['#o1',A.wsz],['#o2',A.adr]].forEach(([s,t])=>{tl.to(s+' .dot',{scale:1,duration:.35,ease:'back.out(2.2)'},t);tl.to(s,{scale:1.14,duration:.12,yoyo:true,repeat:1},t)});
/* 5: ściana znika, tory rosną, nowe stacje wstają */
cam(1200,1290,.47,52,-4,T[4]-.15,1.1);tl.to('#web .p',{scale:1,duration:.7,ease:'back.out(1.3)'},A.tor+.2);
tl.to('#wall .p',{scaleY:0,duration:.35,ease:'power3.in'},A.kaz-.1);tl.set('#wall',{opacity:0},A.kaz+.27);
[['#z0','#n0',A.klad],['#z1','#n1',A.klad+.32],['#z2','#n2',A.klad+.64]].forEach(([z,n,t])=>{tl.to(z,{clipPath:'inset(0% 0% 0% 0%)',duration:.55,ease:'power2.inOut'},t);tl.fromTo(n,{scale:0},{scale:1,duration:.4,ease:'back.out(1.8)',immediateRender:false},t+.42)});
/* 6: przejazd bez przystanku prosto do cennika */
tl.set('#tn',{x:1200,y:2700,rotation:0},T[5]-.4);tl.set('#tn',{scale:1},T[5]-.38);
cam(1200,1900,.9,64,0,T[5]-.35,.7);
tl.to('#tn',{y:560,duration:2.1,ease:'power2.inOut'},T[5]+.05);
cam(1200,560,1.06,68,0,T[5]+.4,1.9,'power2.inOut');
tl.to('#tn',{scale:0,duration:.25,ease:'power2.in'},T[5]+2.12);
/* 7: nie wyłączaj starej, dopóki nie ma torów */
tl.to('#fog',{opacity:.95,duration:.35},T[6]-.1);
tl.fromTo('#tg',{opacity:0,y:80},{opacity:1,y:0,duration:.5,ease:'expo.out'},T[6]);
tl.set('#cur',{x:520,y:1330},T[6]+.1);tl.to('#cur',{opacity:1,duration:.15},T[6]+.15);mv('#cur',830,900,T[6]+.2,.75);
tl.to('#kn',{x:-26,duration:.2,ease:'power2.out'},A.nap-.25);tl.to('#kn',{x:0,duration:.3,ease:'back.out(2)'},A.nap+.05);
mv('#cur',620,1140,A.nap+.1,.45);
tl.fromTo('#msg',{opacity:0,scale:.5,transformOrigin:'100% 100%'},{opacity:1,scale:1,duration:.45,ease:'back.out(1.7)'},A.nap+.35);
clk('#cur','#rip',A.nap+.8);tl.to('#cur',{opacity:0,duration:.2},A.nap+1.15);
tl.fromTo('#lg',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},A.wyl);tl.fromTo('#tag',{opacity:0},{opacity:1,duration:.5},A.wyl+.3);
'''
sfx = [('paper', .03, .4, .3), ('whoosh', A['goo'] - .1, .5, .28), ('click', A['klika'] + .02, .06, .6), ('whoosh', A['klika'] + .3, .6, .28), ('t_impact', A['sciana'] + .08, .8, .85), ('error', A['sciana'] + .2, .4, .22),
       ('t_rewind', T[2] - .05, .5, .28), ('pop', A['jedzie'] - .2, .14, .4), ('ding', A['konk'] + .5, .4, .2), ('whoosh', T[3] - .1, .5, .26),
       ('click', A['spis'], .06, .6), ('click', A['wsz'], .06, .6), ('click', A['adr'], .06, .6), ('paper', A['kaz'] - .05, .4, .35), ('snip', A['klad'] + .05, .3, .35),
       ('pop', A['klad'] + .44, .14, .42), ('pop', A['klad'] + .76, .14, .42), ('pop', A['klad'] + 1.08, .14, .42), ('whoosh', T[5] + .3, .8, .3), ('ding', T[5] + 2.14, .5, .45), ('pop', T[6] + .06, .14, .4),
       ('whoosh', T[6], .4, .24), ('question', A['nap'] - .25, .4, .24), ('pop', A['nap'] + .37, .14, .42), ('click', A['nap'] + .8, .06, .55), ('stamp', A['wyl'], .4, .3)]
build('reel-tory', 'Nowa strona, a klienci jadą na starą', DUR, css, body, js, sfx, music=('loyalty-love-train', 31.6, .24), imgs=['sites/polysk-detailing/img/polerowanie.webp'])
vo_attach('reel-tory', 'reel-tory', 't', L, T)
print('DUR', DUR, A)
