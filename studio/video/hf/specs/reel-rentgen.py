import sys, json; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, cursor, vo, wt, subs, subs_js, vo_attach, SUB_CSS
# ПРОЦЕСС: «Tak Twoją stronę widzi klient, a tak Google». Рентген сайта: сканер едет по странице и видно скелет (tytuł, opis zdjęcia, miasto). Фирма вымышлена.
L, T, end = vo('reel-rentgen', 'r', [.2, .2, .2, .24, .2, .24, 0])
DUR = round(end + 1.9, 2)
A = dict(tak=wt(L, T, 0, 'a'), goo=wt(L, T, 0, 'google'), gl=wt(L, T, 1, 'główna'), czy=wt(L, T, 1, 'czyja'), opi=wt(L, T, 2, 'opisu'), pus=wt(L, T, 2, 'pusta'), mia=wt(L, T, 3, 'nigdzie'), ska=wt(L, T, 3, 'skąd'), dzi=wt(L, T, 3, 'działasz'),
         prz=wt(L, T, 4, 'prześwietlamy'), odd=wt(L, T, 4, 'oddamy'), t1=wt(L, T, 5, 'tytuł'), t2=wt(L, T, 5, 'opis'), t3=wt(L, T, 5, 'miasto'), t4=wt(L, T, 5, 'telefon'), msc=wt(L, T, 5, 'miejscu'), swo=wt(L, T, 6, 'swojej'), nap=wt(L, T, 6, 'napisz'))
css = SUB_CSS + '#sub{text-shadow:0 3px 18px rgba(2,8,12,.95)}#sub b.k{color:#FF9A91}' + r'''
#room{position:absolute;inset:0;background:radial-gradient(80% 50% at 50% 44%,#3A515B 0%,#1E2F37 55%,#0D161B 100%);overflow:hidden;perspective:2000px;perspective-origin:50% 45%}
#tilt,#world{position:absolute;left:0;top:0;width:0;height:0;transform-style:preserve-3d}#tilt{left:540px;top:860px}
#stand{position:absolute;left:-60px;top:-110px;width:900px;height:1400px;border-radius:26px;background:linear-gradient(120deg,#8D999E,#C9D1D4 30%,#778388);transform:translateZ(-46px);box-shadow:0 70px 120px rgba(0,0,0,.6)}
#stand:after{content:'';position:absolute;inset:34px;border-radius:12px;background:#0A1216}
#leg{position:absolute;left:340px;top:1280px;width:100px;height:1400px;background:linear-gradient(90deg,#5F6B70,#B9C2C5,#5F6B70);transform:translateZ(-70px)}
#flip{position:absolute;left:0;top:0;width:780px;height:1180px;transform-style:preserve-3d}
.pg{position:absolute;inset:0;backface-visibility:hidden}.pg.bb{transform:rotateY(180deg)}
.ly{position:absolute;inset:0;border-radius:12px;overflow:hidden}
.cl{background:#fff;color:#15181A}.xr{background:radial-gradient(80% 60% at 50% 45%,#16394A 0%,#0A1D27 60%,#050E14 100%);color:#DDF1F8}
.ly>*{position:absolute}
.tb{left:0;top:0;width:780px;height:100px;background:#D7DCDE}.tb b{position:absolute;left:28px;top:20px;height:80px;line-height:80px;padding:0 34px;border-radius:14px 14px 0 0;background:#fff;font-size:36px;font-weight:600;white-space:nowrap}
.nv{left:0;top:100px;width:780px;height:92px;line-height:92px;background:#1D2A33;color:#fff;font-size:44px;font-weight:700;padding-left:40px}
.im{left:0;top:192px;width:780px;height:420px;background:url(assets/img/opony-800.webp) 50% 50%/cover}
.hh{left:40px;top:650px;width:700px;font-size:76px;font-weight:700;letter-spacing:-.025em;line-height:1.08}
.pp{left:40px;top:836px;width:700px;font-size:42px;line-height:1.3;color:#3E464A}
.bt{left:40px;top:980px;height:110px;line-height:110px;padding:0 46px;border-radius:8px;background:#B02E28;color:#fff;font-size:46px;font-weight:600;white-space:nowrap}
.xr .tb{background:rgba(190,226,240,.1)}.xr .tb b,.xr .bt{background:none;box-shadow:inset 0 0 0 4px rgba(200,232,244,.7);color:#EAF8FD}
.xr .nv{background:rgba(190,226,240,.16);color:#EAF8FD}
.xr .im{background:rgba(190,226,240,.05);box-shadow:inset 0 0 0 5px rgba(200,232,244,.75);display:flex;align-items:center;justify-content:center;font-size:47px;font-weight:600;text-align:center;line-height:1.25}
.xr .hh{color:#fff}.xr .pp{color:#BFDDE8}
.rib{left:0;top:0;width:780px;height:1180px;opacity:.16}
#arm{position:absolute;left:-90px;top:-30px;width:960px;height:60px;border-radius:14px;background:linear-gradient(#E8EDEF,#98A4A9);transform:translateZ(40px);box-shadow:0 26px 50px rgba(0,0,0,.55)}
#arm:after{content:'';position:absolute;left:90px;right:90px;top:56px;height:16px;border-radius:8px;background:#F3FBFF;box-shadow:0 0 40px rgba(205,240,255,.75)}
.q{position:absolute;font-weight:700;color:#FF9A91;opacity:0;line-height:1}
#lens{position:absolute;left:0;top:0;width:260px;height:260px;margin:-130px 0 0 -130px;border-radius:50%;box-shadow:inset 0 0 0 16px #E8EDEF,0 24px 50px rgba(0,0,0,.6);background:rgba(220,242,250,.12);opacity:0;transform:translateZ(80px)}
#lens i{position:absolute;left:216px;top:206px;width:150px;height:34px;border-radius:17px;background:#B02E28;transform:rotate(43deg);transform-origin:0 50%}
.ring{position:absolute;border-radius:14px;box-shadow:0 0 0 7px #FF7B70;opacity:0}
.lb{position:absolute;height:74px;line-height:74px;padding:0 28px;border-radius:8px;background:#B02E28;color:#fff;font-size:40px;font-weight:600;white-space:nowrap;opacity:0;transform:translateZ(50px)}
#top{position:absolute;left:0;right:0;top:0;height:560px;background:linear-gradient(rgba(13,22,27,.96) 66%,transparent);z-index:9}#bot{position:absolute;left:0;right:0;bottom:0;height:580px;background:linear-gradient(transparent,rgba(13,22,27,.97) 27%);z-index:9}
#hook{position:absolute;left:0;width:1080px;top:216px;text-align:center;z-index:20;font-weight:700;letter-spacing:-.025em;line-height:1.1;color:#fff;font-size:88px}#hook .b{color:#FF9A91}
#msg{position:absolute;left:230px;top:1290px;width:740px;height:136px;border-radius:68px 68px 12px 68px;background:#B02E28;color:#fff;font-size:46px;font-weight:600;line-height:136px;text-align:center;z-index:15;opacity:0;box-shadow:0 26px 60px rgba(0,0,0,.5)}
#lg{position:absolute;left:330px;top:216px;width:420px;z-index:25;opacity:0}#tag{position:absolute;left:0;width:1080px;top:350px;text-align:center;font-size:34px;color:#C9D8DE;z-index:25;opacity:0}
'''
RIB = '<svg class="rib" viewBox="0 0 780 1180"><path d="M390 40v1100" stroke="#CFEAF4" stroke-width="34" stroke-dasharray="46 16"/><g fill="none" stroke="#CFEAF4" stroke-width="22" stroke-linecap="round">' + ''.join(f'<path d="M372 {y}C{250-k*6} {y-60} {90-k*4} {y-10} {80-k*2} {y+130}M408 {y}C{530+k*6} {y-60} {690+k*4} {y-10} {700+k*2} {y+130}"/>' for k, y in enumerate(range(260, 960, 100))) + '</g></svg>'
def page(tab, hh, pp, bt, alt):
    c = lambda im: f'<div class="tb"><b>{tab}</b></div><div class="nv">Moto Serwis</div><div class="im">{im}</div><div class="hh">{hh}</div><div class="pp">{pp}</div><div class="bt">{bt}</div>'
    return f'<div class="ly cl">{c("")}</div><div class="ly xr">{RIB}{c(alt)}</div>'
body = f'''
<div id="room"><div id="tilt"><div id="world"><div id="leg"></div><div id="stand"></div>
 <div id="flip"><div class="pg aa">{page('Strona główna', 'Witamy na naszej stronie', 'Zapraszamy do zapoznania się z&nbsp;ofertą.', 'Kontakt', '<span>IMG_2043.jpg<br><span id="noa" style="color:#FF9A91">brak opisu</span></span>')}
   <div class="q" id="q1" style="left:420px;top:4px;font-size:110px">?</div></div>
  <div class="pg bb">{page('Detailing Poznań | Moto Serwis', 'Detailing aut w&nbsp;Poznaniu', 'ul. Przykładowa 1, Poznań', 'Zadzwoń: 600 000 000', 'Czyszczenie opony pędzlem,<br>detailing Poznań')}
   <div class="ring" id="g1" style="left:22px;top:14px;width:700px;height:84px"></div><div class="ring" id="g2" style="left:40px;top:290px;width:700px;height:210px"></div><div class="ring" id="g3" style="left:22px;top:640px;width:720px;height:190px"></div><div class="ring" id="g4" style="left:32px;top:972px;width:600px;height:126px"></div></div></div>
 <div id="arm"></div><div id="lens"><i></i></div>
 <div class="q" id="q2" style="left:280px;top:560px;font-size:420px;transform:translateZ(90px)">?</div>
 <div class="lb" id="e1" style="left:560px;top:-50px">tytuł</div><div class="lb" id="e2" style="left:500px;top:500px">opis zdjęcia</div><div class="lb" id="e3" style="left:590px;top:600px">miasto</div><div class="lb" id="e4" style="left:590px;top:1070px">telefon</div>
</div></div></div>
<div id="top"></div><div id="bot"></div>
<div id="hook"><div>Tak widzi Cię klient.</div><div class="b">A&nbsp;tak widzi Cię Google.</div></div>
<div id="msg">Prześwietlicie moją stronę?</div>
<img id="lg" src="assets/szkico-lockup-light.svg" alt=""><div id="tag">Firma w&nbsp;rolce jest wymyślona</div>
{subs(L, {'google', 'czyja', 'pusta', 'nigdzie', 'prześwietlamy', 'miejscu', 'prześwietlenie'})}
'''
js = subs_js(L, T) + f'const A={json.dumps(A)},DUR={DUR};' + r'''
const cam=(cx,cy,s,rx,ry,t,d,e='power3.inOut')=>{tl.to('#world',{x:-cx,y:-cy,duration:d,ease:e},t);tl.to('#tilt',{scale:s,rotationX:rx,rotationY:ry,duration:d,ease:e},t)};
/* ramię skanera i odsłonięcie kliszy jadą zawsze razem: p = 0…1 wysokości strony */
const scan=(sel,p0,p1,t,d,e='power1.inOut')=>{tl.fromTo(sel,{clipPath:`inset(0% 0% ${100-p0*100}% 0%)`},{clipPath:`inset(0% 0% ${100-p1*100}% 0%)`,duration:d,ease:e,immediateRender:false},t);tl.fromTo('#arm',{y:1180*p0-36},{y:1180*p1-36,duration:d,ease:e,immediateRender:false},t)};
gsap.set('#world',{x:-390,y:-540});gsap.set('#tilt',{scale:.64,rotationX:4,rotationY:-16});
gsap.set('.aa .xr',{clipPath:'inset(0% 0% 48% 0%)'});gsap.set('.bb .xr',{clipPath:'inset(0% 0% 100% 0%)'});gsap.set('#arm',{y:1180*.52-36});
/* 0: skaner stoi w połowie: góra to klisza, dół to zwykła strona; na „klient” wraca do góry, na „Google” zjeżdża do końca */
scan('.aa .xr',.52,0,.35,A.tak-.55,'power2.inOut');scan('.aa .xr',0,1,A.tak-.05,1.35,'power1.inOut');
tl.to('#tilt',{rotationY:10,duration:T[1]-.35,ease:'sine.inOut'},0);
tl.to('#hook',{opacity:0,y:-60,duration:.3,ease:'power2.in'},T[1]-.34);tl.set('#hook',{opacity:0},T[1]);tl.to('#top',{opacity:0,duration:.35},T[1]-.3);
tl.to('#arm',{y:1240,opacity:0,duration:.35,ease:'power2.in'},T[1]-.3);
/* 1: tytuł */
cam(330,190,1.32,5,-12,T[1]-.3,.9);
tl.to('.aa .xr .tb b',{scale:1.12,transformOrigin:'0% 100%',duration:.16,yoyo:true,repeat:1,ease:'power2.out'},A.gl);
tl.fromTo('#q1',{opacity:0,scale:.2,rotation:-30},{opacity:1,scale:1,rotation:0,duration:.45,ease:'back.out(2.2)'},A.czy);
/* 2: zdjęcie bez opisu */
cam(390,440,1.18,3,12,T[2]-.25,.8);
tl.to('#noa',{opacity:.15,duration:.12,yoyo:true,repeat:3},A.opi);
tl.to('.aa .xr .im',{scale:.93,duration:.18,yoyo:true,repeat:1,ease:'power2.out'},A.pus);
/* 3: lupa szuka miasta */
cam(390,640,.94,4,-9,T[3]-.25,.85);
gsap.set('#lens',{x:1000,y:1200});tl.to('#lens',{opacity:1,duration:.15},T[3]);
tl.to('#lens',{x:300,y:710,duration:.5,ease:'power3.inOut'},T[3]);tl.to('#lens',{x:560,y:890,duration:.45,ease:'power3.inOut'},A.mia-.1);tl.to('#lens',{x:180,y:1040,duration:.45,ease:'power3.inOut'},A.ska-.2);tl.to('#lens',{x:640,y:300,duration:.55,ease:'power3.inOut'},A.ska+.35);
tl.to('#lens',{opacity:0,duration:.2},A.dzi+.05);
tl.fromTo('#q2',{opacity:0,scale:.2},{opacity:1,scale:1,duration:.45,ease:'back.out(2)'},A.dzi);
/* 4: strona obraca się na poprawioną, skaner jedzie po niej */
tl.to('#q2',{opacity:0,scale:.4,duration:.2,ease:'power2.in'},T[4]-.2);tl.to('#q1',{opacity:0,duration:.1},T[4]-.1);
cam(390,600,.8,5,0,T[4]-.25,.8);
tl.to('#flip',{rotationY:180,duration:.9,ease:'power3.inOut'},T[4]-.1);
tl.set('#arm',{y:-36},A.prz-.3);tl.to('#arm',{opacity:1,duration:.2},A.prz-.25);
scan('.bb .xr',0,1,A.prz,1.35);tl.to('#tilt',{rotationY:9,duration:1.5,ease:'sine.inOut'},A.prz);
tl.to('#arm',{y:1260,opacity:0,duration:.25,ease:'power2.in'},A.prz+1.37);
/* 5: wszystko na miejscu, po kolei na słowach */
cam(430,250,1.12,4,-9,T[5]-.25,.65);cam(430,560,1.0,2,8,A.t2+.45,.75);cam(430,740,.94,0,-5,A.t4-.1,.8);
[['1',A.t1],['2',A.t2],['3',A.t3],['4',A.t4]].forEach(([i,t])=>{tl.fromTo('#g'+i,{opacity:0,scale:1.12},{opacity:1,scale:1,duration:.3,ease:'back.out(2)'},t+.02);tl.fromTo('#e'+i,{opacity:0,scale:.4,transformOrigin:'0% 100%'},{opacity:1,scale:1,duration:.32,ease:'back.out(1.9)'},t+.08)});
/* 6: odjazd, wiadomość */
cam(390,555,.62,4,-14,T[6]-.2,1);tl.to('#tilt',{rotationY:8,duration:DUR-T[6]-.85,ease:'sine.inOut'},T[6]+.82);tl.to('#top',{opacity:1,duration:.4},T[6]+.2);
tl.to(['.lb','.ring'],{opacity:0,duration:.25},T[6]-.1);
tl.fromTo('#msg',{opacity:0,scale:.4,transformOrigin:'100% 100%'},{opacity:1,scale:1,duration:.45,ease:'back.out(1.7)'},A.nap-.05);
tl.fromTo('#lg',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},A.swo+.1);tl.fromTo('#tag',{opacity:0},{opacity:1,duration:.5},A.swo+.45);
'''
sfx = [('t_tick', .35, .2, .7), ('whoosh', .5, .6, .24), ('click', A['tak'] - .05, .06, .55), ('whoosh', A['tak'] + .2, .8, .28), ('stamp', A['tak'] + 1.28, .3, .35), ('whoosh', T[1] - .25, .5, .24), ('pop', A['gl'], .14, .42), ('question', A['czy'] + .02, .4, .34), ('whoosh', T[2] - .2, .5, .26),
       ('error', A['opi'], .4, .3), ('t_clink', A['pus'], .2, .5), ('whoosh', T[3] - .2, .5, .24), ('t_tick', T[3] + .48, .2, .75), ('t_tick', A['mia'] + .33, .2, .75), ('t_tick', A['ska'] + .23, .2, .75), ('boing', A['dzi'] + .02, .5, .3),
       ('whoosh', T[4] - .05, .7, .3), ('click', A['prz'], .06, .55), ('stamp', A['prz'] + 1.33, .3, .35), ('whoosh', T[5] - .2, .4, .22)] + [('pop', A[k] + .06, .14, .45) for k in ('t1', 't2', 't3', 't4')] + [('ding', A['msc'], .5, .35), ('whoosh', T[6] - .15, .6, .26), ('pop', A['nap'], .14, .45), ('t_bell', A['swo'] + .15, .5, .2)]
build('reel-rentgen', 'Tak Twoją stronę widzi Google', DUR, css, body, js, sfx, music=('komiku-first-infiltration', 8.0, .28), imgs=['sites/polysk-detailing/img/opony-800.webp'])
vo_attach('reel-rentgen', 'reel-rentgen', 'r', L, T)
print('DUR', DUR, A)
