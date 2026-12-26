import sys, json; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, cursor, vo, wt, subs, subs_js, vo_attach, SUB_CSS
# ОХВАТ: «Ekspres za 3 000 zł? Biorę. Strona za 1 299 zł? Przemyślę.» 3D-кухня: экспресс и телефон с ценниками, ночью отвечает только сайт. Фирма вымышлена.
L, T, end = vo('reel-ekspres', 'e', [.2, .24, .2, .22, .24, 0])
DUR = round(end + 1.8, 2)
A = dict(kup=wt(L, T, 0, 'kupiony'), min=wt(L, T, 0, 'minut'), osi=wt(L, T, 1, 'trzysta'), mus=wt(L, T, 1, 'muszę'), prz=wt(L, T, 1, 'przemyśleć'), kaw=wt(L, T, 2, 'kawę'), tob=wt(L, T, 2, 'tobie'), kas=wt(L, T, 2, 'kasi'),
         cen=wt(L, T, 3, 'cennik'), nie=wt(L, T, 3, 'niedzielę'), pol=wt(L, T, 3, 'północy'), waz=wt(L, T, 4, 'ważna'), odp=wt(L, T, 4, 'odpisze'), zap=wt(L, T, 4, 'zapytanie'), eks=wt(L, T, 5, 'ekspres'), zad=wt(L, T, 5, 'żadnej'), str=wt(L, T, 5, 'strony'))
css = SUB_CSS + '#sub{text-shadow:0 3px 18px rgba(4,20,16,.95)}#sub b.k{color:#FFA79F}' + r'''
#room{position:absolute;inset:0;background:#0F2A24;overflow:hidden;perspective:2000px;perspective-origin:50% 42%}
#tilt,#world{position:absolute;left:0;top:0;width:0;height:0;transform-style:preserve-3d}#tilt{left:540px;top:900px}
#wall{position:absolute;left:-1600px;top:-1500px;width:5400px;height:2820px;transform:translateZ(-260px);background:linear-gradient(rgba(255,255,255,.05),rgba(0,0,0,.18)),repeating-linear-gradient(90deg,transparent 0 172px,#17382F 172px 180px),repeating-linear-gradient(0deg,#17382F 0 8px,#2A5A4C 8px 94px)}
#top3{position:absolute;left:-1600px;top:1300px;width:5400px;height:760px;transform-origin:50% 0;transform:translateZ(-260px) rotateX(90deg);background:linear-gradient(#5B6063,#7E8487)}
#front{position:absolute;left:-1600px;top:1300px;width:5400px;height:1400px;transform:translateZ(500px);background:linear-gradient(#A7ADAF 0 26px,#132620 26px)}
.sd{position:absolute;background:rgba(10,16,16,.5);filter:blur(26px);transform-origin:50% 0;border-radius:40px}
#m{position:absolute;left:500px;top:520px;width:620px;height:780px;transform-style:preserve-3d}
#m .fr{position:absolute;inset:0;transform:translateZ(150px);border-radius:22px 22px 10px 10px;background:linear-gradient(100deg,#E3E7E8 0%,#B4BABC 22%,#D3D8D9 48%,#9CA3A6 78%,#C4C9CB 100%)}
#m .rs{position:absolute;left:470px;top:0;width:300px;height:780px;transform:translateX(0px) rotateY(90deg) translateZ(300px);background:linear-gradient(90deg,#8E9699,#5D6467);left:160px}
#m .ls{position:absolute;left:160px;top:0;width:300px;height:780px;transform:rotateY(-90deg) translateZ(310px);background:linear-gradient(90deg,#6C7477,#9AA1A4)}
#m .rs{transform:rotateY(90deg) translateZ(310px)}
#m .tp{position:absolute;left:0;top:-150px;width:620px;height:300px;transform:rotateX(90deg);background:linear-gradient(#8A9295,#DDE2E3)}
#m .cav{position:absolute;left:66px;top:318px;width:488px;height:380px;border-radius:14px;background:linear-gradient(#0E1112,#2B3033);overflow:hidden}
#m .sp{position:absolute;left:230px;top:300px;width:160px;height:92px;border-radius:0 0 18px 18px;background:linear-gradient(90deg,#7F878A,#EDF0F1 40%,#8B9396)}#m .sp i{position:absolute;top:88px;width:26px;height:26px;background:#6A7275;border-radius:0 0 8px 8px}
#m .gr{position:absolute;left:46px;top:700px;width:528px;height:44px;border-radius:8px;background:repeating-linear-gradient(90deg,#50585B 0 14px,#20262 14px 24px),#3A4144}
#scr{position:absolute;left:110px;top:44px;width:400px;height:220px;border-radius:12px;background:#0E1112;box-shadow:0 0 0 8px #6A7275;color:#fff;overflow:hidden}
#scr .v{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:44px;font-weight:600;text-align:center;line-height:1.15}
#menu{position:absolute;left:0;top:0;width:400px}#menu div{height:76px;line-height:76px;padding:0 26px;font-size:38px;font-weight:500;box-shadow:0 2px 0 rgba(255,255,255,.12)}#menu div b{position:absolute;right:26px}
#hl{position:absolute;left:0;top:72px;width:400px;height:76px;background:#B02E28}
.st{position:absolute;width:11px;top:114px;height:236px;background:linear-gradient(90deg,#4A2A18,#7A4A2B,#4A2A18);transform-origin:50% 0;border-radius:6px}
.cup{position:absolute;width:150px;height:118px;top:578px;border-radius:10px 10px 46px 46px;background:linear-gradient(90deg,#D9DEDF,#fff 40%,#C6CCCE);text-align:center;font-size:34px;font-weight:700;color:#1B1E1F;line-height:104px}
.cup:before{content:'';position:absolute;left:6px;right:6px;top:-9px;height:20px;border-radius:50%;background:#4A2A18;box-shadow:0 0 0 5px #EEF1F2}
.cup:after{content:'';position:absolute;right:-32px;top:20px;width:34px;height:48px;border:10px solid #D5DADB;border-left:0;border-radius:0 28px 28px 0}
.sm{position:absolute;width:26px;height:130px;border-radius:20px;background:linear-gradient(transparent,rgba(255,255,255,.55),transparent);filter:blur(8px);opacity:0}
#p{position:absolute;left:1410px;top:600px;width:372px;height:696px;transform-style:preserve-3d}
#p .bd{position:absolute;inset:0;transform:translateZ(120px);border-radius:52px;background:#0D0F10;box-shadow:0 0 0 3px #596063}
#p .bk{position:absolute;inset:4px;transform:translateZ(92px);border-radius:52px;background:#50575A}
#ps{position:absolute;left:14px;top:14px;width:344px;height:668px;border-radius:40px;overflow:hidden;background:#F6F7F6;color:#15181A}
#pc{position:absolute;left:0;top:0;width:344px}
#ps .sb{position:absolute;left:0;right:0;top:0;height:56px;line-height:58px;background:#23362F;color:#fff;font-size:24px;font-weight:600;text-align:center;z-index:3}
#ps .im{height:250px;margin-top:56px;background:#5E7466;position:relative;overflow:hidden}#ps .im b{position:absolute;left:20px;bottom:14px;font-size:40px;line-height:1;color:#fff}#ps .im:after{content:'';position:absolute;inset:0;background:linear-gradient(transparent 30%,rgba(10,20,16,.8));}#ps .im b{z-index:2}
#ps .rw{height:74px;line-height:74px;margin:0 20px;font-size:26px;font-weight:500;box-shadow:0 2px 0 rgba(17,18,19,.1);position:relative}#ps .rw b{position:absolute;right:0}
#ps .cta{margin:26px 20px;height:80px;line-height:80px;border-radius:8px;background:#B02E28;color:#fff;font-size:30px;font-weight:600;text-align:center}
#nt{position:absolute;left:1362px;top:690px;width:470px;height:120px;border-radius:22px;background:#fff;color:#15181A;transform:translateZ(150px);box-shadow:0 20px 50px rgba(0,0,0,.5);opacity:0}#nt b{position:absolute;left:28px;top:16px;font-size:32px}#nt span{position:absolute;left:28px;top:62px;font-size:28px;color:#4C5356}
.tg{position:absolute;padding:0 34px;height:112px;line-height:112px;border-radius:10px;background:#fff;color:#15181A;font-size:66px;font-weight:700;white-space:nowrap;letter-spacing:-.02em;box-shadow:0 16px 40px rgba(0,0,0,.4)}
#t1{left:590px;top:352px}#t2{left:1440px;top:432px}
#ok{position:absolute;left:560px;top:560px;width:500px;height:150px;border-radius:14px;background:#B02E28;color:#fff;font-size:94px;font-weight:700;line-height:150px;text-align:center;box-shadow:inset 0 0 0 7px #B02E28,inset 0 0 0 13px #fff,0 24px 40px rgba(0,0,0,.45)}
#cal{position:absolute;left:1115px;top:560px;width:330px;height:330px;transform:translateZ(-250px);transform-style:preserve-3d}
#cal .pg{position:absolute;inset:0;border-radius:8px;background:#F6F6F3;color:#15181A;text-align:center;box-shadow:0 12px 26px rgba(0,0,0,.35);transform-origin:50% 0;backface-visibility:hidden}#cal .pg i{display:block;height:70px;background:#B02E28;border-radius:8px 8px 0 0}#cal .pg b{display:block;margin-top:62px;font-size:68px;font-weight:700;letter-spacing:-.02em}
.say{position:absolute;background:#fff;color:#15181A;font-size:50px;font-weight:600;padding:20px 36px;border-radius:36px 36px 36px 6px;box-shadow:0 18px 40px rgba(0,0,0,.45);white-space:nowrap;line-height:1.15}.say.l{border-radius:36px 36px 6px 36px}
#ng{position:absolute;inset:0;background:radial-gradient(62% 42% at 50% 48%,rgba(5,12,22,0) 0%,rgba(5,12,22,.05) 52%,rgba(5,12,22,.62) 74%,rgba(4,9,18,.86) 100%);opacity:0;z-index:4}
#top{position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(rgba(9,30,25,.95) 62%,transparent);z-index:9}#bot{position:absolute;left:0;right:0;bottom:0;height:580px;background:linear-gradient(transparent,rgba(9,30,25,.97) 27%);z-index:9}
#hook{position:absolute;left:0;width:1080px;top:218px;text-align:center;z-index:20;font-weight:700;letter-spacing:-.025em;line-height:1.12;color:#fff}#hook .a{font-size:72px}#hook .b{font-size:70px;color:#FFA79F}
#lg{position:absolute;left:330px;top:228px;width:420px;z-index:25;opacity:0}#tag{position:absolute;left:0;width:1080px;top:366px;text-align:center;font-size:36px;color:#D6E4DE;z-index:25;opacity:0}
'''.replace('#20262 14px', '#202628 14px')
TABLE = '<svg viewBox="0 0 344 250" style="position:absolute;inset:0;width:344px;height:250px"><rect width="344" height="250" fill="#6F8778"/><rect y="176" width="344" height="74" fill="#4E5F54"/><path d="M60 110l-20 106h16l24-100zM284 110l20 106h-16l-24-100z" fill="#6B4322"/><path d="M50 82h244l26 34H24z" fill="#C08A50"/><path d="M24 116h296v14H24z" fill="#8F5E30"/><path d="M80 92h170M60 104h220" stroke="#A9743E" stroke-width="3"/><path d="M150 84c-4-30 6-44 22-44s26 14 22 44z" fill="#E9EDEB"/></svg>'
MON = ['Styczeń', 'Luty', 'Marzec', 'Kwiecień']
body = f'''
<div id="room"><div id="tilt"><div id="world"><div id="wall"></div><div id="top3"></div><div id="front"></div>
 <div id="cal">{''.join(f'<div class="pg" id="c{i}"><i></i><b>{m}</b></div>' for i, m in reversed(list(enumerate(MON))))}</div>
 <div class="sd" style="left:460px;top:1298px;width:760px;height:420px;transform:translateZ(-160px) rotateX(90deg)"></div><div class="sd" style="left:1380px;top:1298px;width:440px;height:170px;transform:translateZ(60px) rotateX(90deg)"></div>
 <div id="m"><div class="tp"></div><div class="ls"></div><div class="rs"></div><div class="fr"><div id="scr"><div class="v" id="v0">Dziękujemy<br>za zakup</div><div class="v" id="v1">2 kawy</div><div class="v" id="v2">Hmm…</div>
   <div id="hl"></div><div id="menu"><div>Espresso</div><div>Cappuccino</div><div>Latte</div><div>Strona firmy</div><div>Płukanie</div></div></div>
   <div class="cav"></div><div class="gr"></div><div class="sp"><i style="left:20px"></i><i style="right:20px"></i></div>
   <div class="st" id="j1" style="left:258px;top:412px;height:172px"></div><div class="st" id="j2" style="left:352px;top:412px;height:172px"></div>
   <div class="sm" style="left:176px;top:440px"></div><div class="sm" style="left:416px;top:440px"></div>
   <div class="cup" id="u1" style="left:134px">Ty</div><div class="cup" id="u2" style="left:336px">Kasia</div></div></div>
 <div id="p"><div class="bk"></div><div class="bd"><div id="ps"><div class="sb"><span id="h1">wtorek 10:12</span><span id="h2" style="position:absolute;left:0;right:0;opacity:0">niedziela 0:00</span></div><div id="pc"><div class="im">{TABLE}<b>Stolarnia<br>Dąb</b></div>
   {''.join(f'<div class="rw">{n}<b>{c}</b></div>' for n, c in [('Stół dębowy', 'od&nbsp;2400&nbsp;zł'), ('Blat na wymiar', 'od&nbsp;650&nbsp;zł'), ('Ława', 'od&nbsp;900&nbsp;zł'), ('Krzesło', 'od&nbsp;380&nbsp;zł'), ('Regał', 'od&nbsp;1100&nbsp;zł')])}<div class="cta">Zapytaj o&nbsp;termin</div></div></div></div></div>
 <div class="tg" id="t1" style="transform:translateZ(160px)">3&nbsp;000&nbsp;zł</div><div class="tg" id="t2" style="transform:translateZ(130px)">1&nbsp;299&nbsp;zł</div>
 <div id="ok" style="transform:translateZ(190px)">KUPIONY</div>
 <div id="nt"><b>Nowe zapytanie</b><span>Stół dębowy, na kiedy?</span></div>
 <div class="say" id="s1" style="left:1730px;top:540px;transform:translateZ(170px)">Przemyślę.</div>
 <div class="say" id="s2" style="left:590px;top:770px;transform:translateZ(300px)">Ile za stół dębowy?</div>
</div></div></div>
<div id="ng"></div><div id="top"></div><div id="bot"></div>
<div id="hook"><div class="a">Ekspres za 3&nbsp;000&nbsp;zł? Biorę.</div><div class="b">Strona za 1&nbsp;299&nbsp;zł? Przemyślę.</div></div>
<img id="lg" src="assets/szkico-lockup-light.svg" alt=""><div id="tag">Stolarnia w&nbsp;rolce jest wymyślona</div>
{subs(L, {'tysiące', 'minut', 'trzysta', 'przemyśleć', 'kasi', 'cennik', 'północy', 'zapytanie', 'strony'})}
{cursor()}
'''
js = subs_js(L, T) + f'const A={json.dumps(A)},DUR={DUR};' + r'''
const cam=(cx,cy,s,rx,ry,t,d,e='power3.inOut')=>{tl.to('#world',{x:-cx,y:-cy,duration:d,ease:e},t);tl.to('#tilt',{scale:s,rotationX:rx,rotationY:ry,duration:d,ease:e},t)};
gsap.set('#world',{x:-1150,y:-900});gsap.set('#tilt',{scale:.6,rotationX:-7,rotationY:-13});
gsap.set(['#v1','#v2','#menu','#hl','.say','.sm'],{opacity:0});gsap.set('.st',{scaleY:0});gsap.set('#ok',{opacity:0});gsap.set('.tg',{transformOrigin:'50% -40%'});
/* 0: dwa przedmioty, dwie ceny */
cam(1150,900,.62,-6,8,0,A.kup-.1,'sine.inOut');
tl.fromTo('#t1',{rotation:-9},{rotation:0,duration:1.3,ease:'elastic.out(1,.35)'},0);tl.fromTo('#t2',{rotation:9},{rotation:0,duration:1.5,ease:'elastic.out(1,.35)'},.12);
cam(810,900,.92,-5,-9,A.kup-.35,.8);
tl.to('#hook',{opacity:0,y:-60,duration:.3,ease:'power2.in'},A.kup-.38);tl.set('#hook',{opacity:0},A.kup);tl.to('#top',{opacity:0,duration:.35},A.kup-.3);
tl.fromTo('#ok',{opacity:0,scale:2.3,rotation:-18},{opacity:1,scale:1,rotation:-8,duration:.22,ease:'power4.in',immediateRender:false},A.min-.2);
/* 1: strona wisi, kalendarz leci */
cam(1570,880,.95,-4,9,T[1]-.25,.85);
tl.to('#cur',{opacity:1,duration:.15},T[1]+.5);tl.set('#cur',{x:900,y:1500},T[1]+.45);mv('#cur',470,1190,T[1]+.5,.6);mv('#cur',860,1430,A.mus-.1,.7);tl.to('#cur',{opacity:0,duration:.15},A.mus+.6);
tl.fromTo('#s1',{opacity:0,scale:.3,transformOrigin:'0% 100%'},{opacity:1,scale:1,duration:.4,ease:'back.out(1.8)'},A.mus+.02);
[0,1,2].forEach(i=>{const t=A.mus+.3+i*.27;tl.to('#c'+i,{rotationX:100,y:-16,duration:.26,ease:'power2.in'},t);tl.set('#c'+i,{opacity:0},t+.26)});
/* 2: dwie kawy */
tl.to('#s1',{opacity:0,duration:.15},T[2]-.2);tl.to('#ok',{opacity:0,duration:.1},T[2]-.2);tl.set('#ok',{visibility:'hidden'},T[2]);tl.to(['#t1','#t2'],{opacity:0,duration:.15},T[2]-.2);
cam(810,1010,1.12,-5,-8,T[2]-.25,.8);
tl.to('#v0',{opacity:0,duration:.1},T[2]-.1);tl.to('#v1',{opacity:1,duration:.15},T[2]+.05);
tl.to('.st',{scaleY:1,duration:.22,ease:'power2.in'},A.kaw-.2);tl.set('.st',{transformOrigin:'50% 100%'},A.kas+.15);tl.to('.st',{scaleY:0,duration:.2,ease:'power2.in'},A.kas+.18);
[['#u1',A.tob],['#u2',A.kas]].forEach(([u,t])=>tl.to(u,{scale:1.16,transformOrigin:'50% 100%',duration:.13,yoyo:true,repeat:1,ease:'power2.out'},t));
tl.fromTo('.sm',{opacity:0,y:30},{opacity:1,y:-20,duration:.6,ease:'sine.out',immediateRender:false},A.kas);tl.to('.sm',{y:-70,opacity:0,duration:.9,ease:'sine.in'},A.kas+.6);
/* 3: noc; cennik działa */
cam(1596,950,1.3,-3,10,T[3]-.25,.9);tl.to('#ng',{opacity:1,duration:.7},T[3]-.1);
tl.to('#h1',{opacity:0,duration:.1},A.nie);tl.to('#h2',{opacity:1,duration:.12},A.nie+.06);
tl.to('#pc',{y:-165,duration:.8,ease:'power2.inOut'},A.cen-.2);
tl.fromTo('#nt',{opacity:0,y:-90,scale:.8},{opacity:1,y:0,scale:1,duration:.4,ease:'back.out(1.7)',immediateRender:false},A.pol+.1);
/* 4: to samo pytanie do kawy */
tl.to('#ng',{opacity:0,duration:.5},T[4]-.2);tl.to('#nt',{opacity:0,duration:.2},T[4]-.1);
cam(790,980,1.18,-4,-6,T[4]-.25,.85);tl.to('#v1',{opacity:0,duration:.1},T[4]);
tl.fromTo('#s2',{opacity:0,scale:.3,transformOrigin:'20% 100%'},{opacity:1,scale:1,duration:.4,ease:'back.out(1.8)'},A.waz-.05);
tl.to('#v2',{opacity:1,duration:.12},A.odp);
tl.fromTo('.sm',{opacity:0,y:30},{opacity:1,y:-20,duration:.5,ease:'sine.out',immediateRender:false},A.odp+.1);tl.to('.sm',{y:-70,opacity:0,duration:.6,ease:'sine.in'},A.odp+.65);
/* 5: w menu ekspresu jest też strona */
tl.to('#s2',{opacity:0,duration:.15},T[5]-.2);tl.to('#v2',{opacity:0,duration:.1},T[5]-.1);tl.to(['#menu','#hl'],{opacity:1,duration:.2},T[5]);
cam(810,690,1.72,-3,5,T[5]-.25,.9);
tl.set('#cur',{x:980,y:1420},T[5]+.5);tl.to('#cur',{opacity:1,duration:.15},T[5]+.55);mv('#cur',620,900,T[5]+.55,.6);
tl.to('#menu',{y:-76,duration:.22,ease:'power2.out'},A.eks-.45);tl.to('#menu',{y:-152,duration:.22,ease:'power2.out'},A.eks);clk('#cur','#rip',A.zad-.05);
tl.to('#hl',{scaleY:1.12,duration:.08,yoyo:true,repeat:1},A.zad-.05);tl.to('#cur',{opacity:0,duration:.2},A.zad+.3);
cam(1150,900,.62,-6,8,A.str-.15,1);tl.to('#tilt',{rotationY:3,duration:DUR-A.str-.85,ease:'sine.inOut'},A.str+.85);tl.to('#top',{opacity:1,duration:.4},A.str+.2);
tl.to('#t2',{opacity:1,duration:.1},A.str+.3);tl.fromTo('#t2',{rotation:12},{rotation:0,duration:1.2,ease:'elastic.out(1,.35)',immediateRender:false},A.str+.4);
tl.fromTo('#lg',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},A.str+.35);tl.fromTo('#tag',{opacity:0},{opacity:1,duration:.5},A.str+.6);
'''
sfx = [('pop', .04, .14, .4), ('whoosh', A['kup'] - .3, .5, .28), ('stamp', A['min'] + .01, .4, .6), ('whoosh', T[1] - .2, .5, .28), ('question', A['mus'] + .02, .4, .3)] + [('paper', A['mus'] + .42 + i * .27, .22, .55) for i in range(3)] + [
       ('whoosh', T[2] - .2, .5, .26), ('click', T[2] + .05, .06, .55), ('t_clink', A['tob'], .2, .6), ('t_clink', A['kas'], .2, .6), ('whoosh', T[3] - .2, .6, .28), ('t_tick', A['nie'], .2, .8), ('ding', A['pol'] + .1, .5, .42),
       ('whoosh', T[4] - .2, .5, .26), ('pop', A['waz'] - .03, .14, .45), ('error', A['odp'], .4, .28), ('whoosh', T[5] - .2, .5, .26), ('t_tick', A['eks'] - .45, .2, .7), ('t_tick', A['eks'], .2, .7), ('click', A['zad'] - .05, .06, .6), ('whoosh', A['str'] - .1, .6, .26), ('t_bell', A['str'] + .4, .5, .25)]
build('reel-ekspres', 'Ekspres za 3000 zł, strona do przemyślenia', DUR, css, body, js, sfx, music=('bartmann-allez-allez', 6.0, .28))
vo_attach('reel-ekspres', 'reel-ekspres', 'e', L, T)
print('DUR', DUR, A)
