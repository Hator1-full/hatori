import sys, json; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, cursor, vo, wt, subs, subs_js, vo_attach, SUB_CSS
# ОХВАТ: «Ta pani pracuje w sześciu firmach naraz». Одно стоковое фото на шести сайтах → фото вылетает → своё фото у своей машины. Всё вымышлено, люди нарисованы.
L, T, end = vo('reel-pani', 'p', [.2, .16, .16, .34, .24, .2, .24, 0])
DUR = round(end + 1.8, 2)
A = dict(tel=wt(L, T, 1, 'telefony'), fot=wt(L, T, 2, 'fotel'), pog=wt(L, T, 3, 'pogrzebowym'), usm=wt(L, T, 3, 'uśmiecha'), got=wt(L, T, 4, 'gotowe'), net=wt(L, T, 4, 'internetu'), kaz=wt(L, T, 4, 'każdy'),
         kto=wt(L, T, 5, 'kto'), jed=wt(L, T, 6, 'jedno'), zdj=wt(L, T, 6, 'zdjęcie'), auc=wt(L, T, 6, 'przy'), kom=wt(L, T, 7, 'komuś'), zat=wt(L, T, 7, 'zatrudnia'))
css = SUB_CSS + '#sub{text-shadow:0 3px 18px rgba(8,24,27,.9)}#sub b.k{color:#FFA79F}' + r'''
#room{position:absolute;inset:0;background:radial-gradient(90% 60% at 50% 42%,#2C5A60 0%,#1B4046 52%,#10292E 100%);overflow:hidden;perspective:1800px;perspective-origin:50% 45%}
#tilt{position:absolute;inset:0;transform-style:preserve-3d}#world{position:absolute;left:0;top:0;width:2820px;height:2340px}
.win{position:absolute;width:860px;height:1120px;background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 40px 80px rgba(4,18,20,.5);color:#15181A}
.win .bar{height:76px;background:#DDE1E2}.win .bar i{position:absolute;left:30px;top:20px;width:520px;height:36px;border-radius:18px;background:#fff;font-style:normal;font-size:26px;line-height:35px;padding-left:22px;color:#51585B}
.win .nm{height:104px;line-height:104px;padding:0 40px;font-size:46px;font-weight:700;color:#fff}
.ph{position:absolute;width:860px;height:560px;overflow:hidden}.win .ph{left:0;top:180px}.ph svg{display:block;width:100%;height:100%}
.win .h{position:absolute;left:40px;right:40px;top:776px;font-size:74px;font-weight:700;letter-spacing:-.025em;line-height:1.08}
.win .b{position:absolute;left:40px;top:978px;height:98px;line-height:98px;padding:0 42px;border-radius:8px;color:#fff;font-size:44px;font-weight:600}
.say{position:absolute;background:#fff;color:#15181A;font-size:46px;font-weight:600;padding:18px 32px;border-radius:6px 32px 32px 32px;box-shadow:0 18px 40px rgba(4,18,20,.45);white-space:nowrap;z-index:6;line-height:1.12}
#hole{position:absolute;left:0;top:180px;width:860px;height:560px;background:#C5CCCE}
#hole b{position:absolute;left:0;right:0;top:120px;text-align:center;font-size:300px;line-height:320px;font-weight:700;color:#F4F6F6;opacity:0}
#hy2,#hb2{opacity:0}
#own{position:absolute;left:0;top:180px;opacity:0;z-index:7;box-shadow:0 30px 60px rgba(4,18,20,.45)}
#top{position:absolute;left:0;right:0;top:0;height:600px;background:linear-gradient(rgba(11,32,36,.94) 60%,transparent);z-index:9}
#hook{position:absolute;left:0;width:1080px;top:222px;text-align:center;color:#fff;z-index:20;font-weight:700;letter-spacing:-.025em;line-height:1.07}
#hook .a{font-size:92px}#hook .b{font-size:92px;color:#FFA79F}
#bot{position:absolute;left:0;right:0;bottom:0;height:580px;background:linear-gradient(transparent,rgba(11,32,36,.97) 26%);z-index:9}
.win .pp{z-index:3}
#shade{position:absolute;inset:0;background:#0C2125;opacity:0;z-index:10}
.cp{position:absolute;left:150px;top:600px;width:780px;height:640px;background:#fff;border-radius:10px;overflow:hidden;box-shadow:0 26px 60px rgba(0,0,0,.45);z-index:11;opacity:0}
.cp .ph{left:20px;top:20px;width:740px;height:482px}
.cp .fn{position:absolute;left:28px;top:534px;font-size:36px;font-weight:500;line-height:70px;color:#3C4346}.cp .dl{position:absolute;right:24px;top:526px;width:220px;height:86px;border-radius:8px;background:#15181A;color:#fff;font-size:38px;font-weight:600;line-height:86px;text-align:center}
#stock{z-index:14}
#fon{position:absolute;left:230px;top:470px;width:620px;height:1010px;border-radius:64px;background:#101314;z-index:16;box-shadow:0 50px 100px rgba(0,0,0,.6);opacity:0}
#fon .vf{position:absolute;left:18px;top:18px;width:584px;height:820px;border-radius:48px 48px 0 0;overflow:hidden}#fon .vf svg{width:100%;height:100%;display:block}
#sh{position:absolute;left:250px;top:862px;width:120px;height:120px;border-radius:50%;background:#fff;box-shadow:inset 0 0 0 8px #101314,0 0 0 6px #fff}
#fl{position:absolute;inset:0;background:#fff;opacity:0}
#lg{position:absolute;left:330px;top:236px;width:420px;z-index:25;opacity:0}#tag{position:absolute;left:0;width:1080px;top:380px;text-align:center;font-size:36px;color:#D7E3E4;z-index:25;opacity:0}
'''
# «Стоковое» фото: нарисованная пани с гарнитурой
PANI = '''<svg viewBox="0 0 860 560" preserveAspectRatio="xMidYMid slice"><rect width="860" height="560" fill="#DCE8EC"/>
<g opacity=".9"><rect x="30" y="0" width="190" height="400" fill="#F4FAFB"/><rect x="240" y="0" width="150" height="400" fill="#F4FAFB"/><rect x="660" y="0" width="200" height="400" fill="#EDF5F7"/><rect y="400" width="860" height="160" fill="#B9C9CE"/><ellipse cx="110" cy="330" rx="70" ry="100" fill="#9DBFA8"/><ellipse cx="60" cy="380" rx="60" ry="70" fill="#8BB198"/><rect x="690" y="250" width="140" height="150" rx="8" fill="#A9BBC1"/></g>
<path d="M300 250c-14-150 50-222 134-222s150 70 134 222c-6 70 22 110 34 170H262c14-60 44-100 38-170z" fill="#5B3420"/>
<path d="M180 560c4-130 100-156 180-172h148c84 16 178 42 182 172z" fill="#27436B"/><path d="M360 386l74 120 74-120-30-20h-88z" fill="#fff"/><path d="M360 386l-46 20 70 154h50zM508 386l46 20-70 154h-50z" fill="#1D3557"/>
<path d="M392 320h84v70q-42 46-84 0z" fill="#E3AF8E"/><ellipse cx="434" cy="226" rx="102" ry="124" fill="#F2C7A7"/>
<path d="M330 214c-4-92 44-134 108-134 66 0 106 46 100 134-24-20-40-46-50-82-34 40-104 62-158 82z" fill="#6E4128"/>
<g class="eyes"><path d="M372 214q22-24 44 0M452 214q22-24 44 0" stroke="#3A2318" stroke-width="9" fill="none" stroke-linecap="round"/></g><path d="M368 180q24-14 48-2M452 178q24-12 48 2" stroke="#6E4128" stroke-width="8" fill="none" stroke-linecap="round"/>
<path d="M430 232q-10 24 6 28" stroke="#D59A78" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="364" cy="256" r="20" fill="#EFA98E" opacity=".6"/><circle cx="504" cy="256" r="20" fill="#EFA98E" opacity=".6"/>
<path d="M378 276q56 14 112 0-8 58-56 58t-56-58z" fill="#A23B3B"/><path d="M386 280q48 11 96 0-4 24-48 24t-48-24z" fill="#fff"/><path class="gl" d="M470 258l7 20 20 7-20 7-7 20-7-20-20-7 20-7z" fill="#fff" opacity="0"/>
<path d="M326 222C322 100 380 54 434 54s112 46 108 168" stroke="#23282B" stroke-width="14" fill="none"/><rect x="306" y="200" width="42" height="80" rx="20" fill="#23282B"/><rect x="520" y="200" width="42" height="80" rx="20" fill="#23282B"/><path d="M326 278q6 66 62 60" stroke="#23282B" stroke-width="9" fill="none"/><ellipse cx="394" cy="338" rx="16" ry="11" fill="#23282B"/></svg>'''
TOMEK = '''<svg viewBox="0 0 860 560" preserveAspectRatio="xMidYMid slice"><rect width="860" height="560" fill="#A8CDE0"/><path d="M0 250l120-90 130 90v220H0z" fill="#D9B48A"/><path d="M-20 262l140-108 150 108" stroke="#8C4A37" stroke-width="26" fill="none"/><rect x="70" y="290" width="70" height="80" fill="#F5F1E4"/><rect y="440" width="860" height="120" fill="#8E9693"/><path d="M0 440h860v-26H0z" fill="#7FA36B"/>
<g><rect x="230" y="120" width="560" height="310" rx="26" fill="#F3F5F5"/><path d="M690 120h70q30 0 44 40l36 110v140q0 20-20 20H690z" fill="#F3F5F5"/><path d="M706 156h50q14 0 20 18l28 86h-98z" fill="#5D7C8B"/><rect x="230" y="330" width="610" height="44" fill="#C2362F"/><circle cx="330" cy="436" r="52" fill="#23282B"/><circle cx="330" cy="436" r="22" fill="#B8C0C2"/><circle cx="720" cy="436" r="52" fill="#23282B"/><circle cx="720" cy="436" r="22" fill="#B8C0C2"/></g>
<path d="M232 560c0-126 80-160 198-160s198 34 198 160z" fill="#D8DEE0"/><path d="M320 412v148h220V412l-40-6v74H360v-74z" fill="#1C4A78"/><circle cx="352" cy="480" r="9" fill="#E5C04B"/><circle cx="508" cy="480" r="9" fill="#E5C04B"/>
<path d="M388 330h84v66q-42 40-84 0z" fill="#CF9C78"/><ellipse cx="430" cy="256" rx="96" ry="112" fill="#E2B08C"/><path d="M334 262c4 120 48 146 96 146s92-26 96-146c-16 36-38 48-60 46-24-8-48-8-72 0-22 2-44-10-60-46z" fill="#7A4A2B"/><path d="M398 322q32 26 66 0" stroke="#fff" stroke-width="11" fill="none" stroke-linecap="round"/>
<text x="430" y="536" text-anchor="middle" font-family="Jost" font-size="42" font-weight="700" fill="#fff">HYDRO</text><circle cx="394" cy="254" r="9" fill="#2B1E16"/><circle cx="466" cy="254" r="9" fill="#2B1E16"/><path d="M372 230q22-12 42 0M446 230q22-12 42 0" stroke="#7A4A2B" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M430 262q-12 26 4 30" stroke="#BF8763" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M328 214c0-82 46-116 102-116s102 34 102 116z" fill="#C2362F"/><path d="M316 206h228q14 0 14 14t-14 14H316q-14 0-14-14t14-14z" fill="#97251F"/>
<path d="M596 556l-10-150 34-6 22 156z" fill="#D8DEE0"/><circle cx="602" cy="386" r="30" fill="#E2B08C"/><path d="M590 400l-14-150q-34-18-22-60l26 20 22-8 4-32q38 20 22 62l12 164z" fill="#8B9599"/></svg>'''
F = [('hy', 0, 0, 'hydro-serwis.pl', 'Hydro Serwis', '#1C4A78', 'Rura pękła?<br>Pomożemy.', 'Zadzwoń'), ('de', 1, 0, 'dentysta-usmiech.pl', 'Gabinet Dentysta', '#1F7A74', 'Leczymy zęby<br>bez bólu.', 'Umów wizytę'),
     ('ka', 2, 0, 'kancelaria-paragraf.pl', 'Kancelaria Paragraf', '#4A2B33', 'Rozwody<br>i&nbsp;spadki.', 'Umów poradę'), ('po', 0, 1, 'pogrzeby-spokoj.pl', 'Zakład Pogrzebowy Spokój', '#26282A', 'Jesteśmy przy Tobie<br>w&nbsp;żałobie.', 'Kontakt'),
     ('ta', 1, 1, 'tartak-sosna.pl', 'Tartak Sosna', '#6B4A24', 'Deski i&nbsp;więźby<br>na wymiar.', 'Zapytaj o&nbsp;cenę'), ('sz', 2, 1, 'szambo-24h.pl', 'Szambo 24h', '#4E5B2A', 'Wywóz tego<br>samego dnia.', 'Zamów wywóz')]
def win(i, c, r, u, n, col, h, b):
    ex = '<div id="hole"><b>?</b></div>' if i == 'hy' else ''
    h2 = '<div class="h" id="hy2">Przyjadę ja.<br>Tomek.</div>' if i == 'hy' else ''
    b2 = f'<div class="b" id="hb2" style="background:#B02E28">Zadzwoń do Tomka</div>' if i == 'hy' else ''
    return f'<div class="win" id="{i}" style="left:{c*980}px;top:{r*1220}px"><div class="bar"><i>{u}</i></div><div class="nm" style="background:{col}">{n}</div>{ex}<div class="ph pp">{PANI}</div><div class="h h1">{h}</div>{h2}<div class="b b1" style="background:{col}">{b}</div>{b2}</div>'
say = lambda i, x, y, t: f'<div class="say" id="{i}" style="left:{x}px;top:{y}px">{t}</div>'
copies = ''.join(f'<div class="cp fan"><div class="ph">{PANI}</div></div>' for _ in range(6))
body = f'''
<div id="room"><div id="tilt"><div id="world">{''.join(win(*f) for f in F)}
 <div class="ph" id="own">{TOMEK}</div>
 {say('s1', 330, 640, 'Hydraulika, słucham!')}{say('s2', 1310, 640, 'Dentysta, słucham!')}{say('s3', 330, 1860, 'Pogrzeby, słucham!')}
 {say('e1', 1390, 590, 'Halo?')}{say('e2', 2370, 590, 'Halo?')}{say('e3', 410, 1810, 'Halo?')}{say('e4', 1390, 1810, 'Halo?')}{say('e5', 2370, 1810, 'Halo?')}
</div></div></div>
<div id="top"></div><div id="bot"></div><div id="shade"></div>
{copies}<div class="cp" id="stock"><div class="ph">{PANI}</div><div class="fn">biuro-usmiech-0417.jpg</div><div class="dl">Pobierz</div></div>
<div id="fon"><div class="vf">{TOMEK}<div id="fl"></div></div><div id="sh"></div></div>
<div id="hook"><div class="a">Ta pani pracuje</div><div class="b">w&nbsp;6 firmach naraz.</div></div>
<img id="lg" src="assets/szkico-lockup-light.svg" alt=""><div id="tag">Firmy i&nbsp;osoby w&nbsp;rolce są wymyślone</div>
{subs(L, {'sześciu', 'hydraulika', 'dentysty', 'pogrzebowym', 'każdy', 'kto', 'telefonem', 'zatrudnia'})}
{cursor()}
'''
js = subs_js(L, T) + f'const A={json.dumps(A)},DUR={DUR};' + r'''
const cam=(cx,cy,s,t,d,rx,ry,e='power3.inOut')=>{tl.to('#world',{x:540-s*cx,y:800-s*cy,scale:s,duration:d,ease:e},t);tl.to('#tilt',{rotationX:rx,rotationY:ry,duration:d,ease:e},t)};
gsap.set('#world',{transformOrigin:'0 0',x:540-.345*1410,y:920-.345*1170,scale:.345});gsap.set('#tilt',{rotationX:9,rotationY:-12});gsap.set('.say',{opacity:0});
const say=(id,t)=>tl.fromTo(id,{opacity:0,scale:.3,transformOrigin:'0% 0%'},{opacity:1,scale:1,duration:.4,ease:'back.out(1.8)'},t);
/* 0: wszystkie sześć naraz, plansza powoli się obraca; na „sześciu” okna podskakują po kolei */
tl.to('#tilt',{rotationY:6,rotationX:5,duration:T[1]-.45,ease:'sine.inOut'},0);
['hy','de','ka','po','ta','sz'].forEach((k,i)=>tl.to('#'+k,{scale:1.07,duration:.12,yoyo:true,repeat:1,ease:'sine.inOut'},.5+i*.2));
tl.to('#hook',{opacity:0,y:-60,duration:.3,ease:'power2.in'},T[1]-.36);tl.set('#hook',{opacity:0},T[1]);tl.to('#top',{opacity:0,duration:.35},T[1]-.3);
/* 1–3: hydraulik → dentysta → pogrzeby, ta sama twarz */
cam(430,560,1.04,T[1]-.4,.85,5,7);say('#s1',A.tel-.35);
cam(1410,560,1.04,T[2]-.3,.75,5,-7);say('#s2',T[2]+1.0);
cam(430,1780,1.04,T[3]-.3,.8,5,7);say('#s3',A.pog+.3);
tl.fromTo('#po .gl',{opacity:0,scale:0,transformOrigin:'50% 50%'},{opacity:1,scale:1.7,rotation:90,duration:.3,ease:'back.out(2)'},A.usm);tl.to('#po .gl',{opacity:0,scale:0,duration:.25},A.usm+.45);
/* 4: zdjęcie wychodzi ze strony i okazuje się plikiem do pobrania */
tl.to(['#s1','#s2','#s3'],{opacity:0,duration:.15},T[4]-.2);
tl.to('#shade',{opacity:.86,duration:.4},T[4]-.1);
tl.fromTo('#stock',{opacity:0,scale:1.16,y:-60},{opacity:1,scale:1,y:0,duration:.6,ease:'power3.out'},T[4]-.12);
tl.set('#cur',{x:900,y:1420},A.got);tl.to('#cur',{opacity:1,duration:.15},A.got);mv('#cur',790,1165,A.got+.05,.6);clk('#cur','#rip',A.net+.15);
tl.to('.dl',{scale:.92,duration:.08,yoyo:true,repeat:1},A.net+.15);
gsap.set('.fan',{transformOrigin:'50% 130%'});
document.querySelectorAll('.fan').forEach((e,i)=>{const t=A.net+.36+i*.17,r=[-11,11,-22,22,-33,33][i];tl.set(e,{opacity:1},t);tl.fromTo(e,{rotation:0,scale:.8},{rotation:r,scale:.86,duration:.4,ease:'back.out(1.5)',immediateRender:false},t)});
/* 5: u hydraulika zostaje puste miejsce po pani */
tl.to('#cur',{opacity:0,duration:.15},T[5]-.3);
tl.to('.fan',{opacity:0,rotation:0,duration:.25,ease:'power2.in'},T[5]-.28);tl.to('#stock',{opacity:0,scale:.7,duration:.28,ease:'power2.in'},T[5]-.28);tl.set(['#stock','.fan'],{opacity:0},T[5]+.05);
tl.set('#world',{x:540-.94*430,y:800-.94*560,scale:.94},T[5]-.3);tl.set('#tilt',{rotationY:-7},T[5]-.3);tl.to('#shade',{opacity:0,duration:.35},T[5]-.1);
tl.to('#tilt',{rotationY:5,duration:L6,ease:'sine.inOut'},T[5]-.1);tl.to('#world',{scale:1.04,x:540-1.04*430,y:800-1.04*560,duration:L6,ease:'sine.inOut'},T[5]-.1);
tl.to('#hy .pp',{rotation:-9,y:40,duration:.22,ease:'power2.out',transformOrigin:'0% 0%'},T[5]+.42);tl.to('#hy .pp',{rotation:14,y:1250,x:120,duration:.6,ease:'power2.in'},T[5]+.64);
tl.fromTo('#hole b',{opacity:0,scale:.4},{opacity:1,scale:1,duration:.4,ease:'back.out(2)'},A.kto);
/* 6: telefon, pstryk, własne zdjęcie wskakuje w puste miejsce */
tl.fromTo('#fon',{opacity:0,y:1100,rotation:6},{opacity:1,y:0,rotation:0,duration:.6,ease:'expo.out'},T[6]-.15);
tl.fromTo('#fon .vf svg',{scale:1.35},{scale:1,duration:.8,ease:'power2.out'},T[6]);
tl.set('#cur',{x:760,y:1560},A.jed-.4);tl.to('#cur',{opacity:1,duration:.12},A.jed-.35);mv('#cur',545,1385,A.jed-.35,.5);clk('#cur','#rip',A.zdj+.1);
tl.to('#sh',{scale:.84,duration:.08,yoyo:true,repeat:1},A.zdj+.1);tl.fromTo('#fl',{opacity:0},{opacity:1,duration:.06},A.zdj+.14);tl.to('#fl',{opacity:0,duration:.3},A.zdj+.2);
tl.to('#cur',{opacity:0,duration:.15},A.zdj+.4);tl.to('#fon',{y:1300,duration:.45,ease:'expo.in'},A.zdj+.42);tl.set('#fon',{opacity:0},A.zdj+.9);
tl.fromTo('#own',{opacity:0,scale:.62,y:300,rotation:-5},{opacity:1,scale:.7,y:220,duration:.12,immediateRender:false},A.zdj+.72);
tl.to('#own',{scale:1,y:0,rotation:0,boxShadow:'0 0 0 rgba(4,18,20,0)',duration:.5,ease:'back.out(1.3)'},A.auc-.02);
tl.to('#hy .h1',{opacity:0,duration:.15},A.auc+.4);tl.fromTo('#hy2',{opacity:0,y:40},{opacity:1,y:0,duration:.4,ease:'expo.out'},A.auc+.52);
tl.to('#hy .b1',{opacity:0,duration:.15},A.auc+.72);tl.fromTo('#hb2',{opacity:0,scale:.8,transformOrigin:'0% 50%'},{opacity:1,scale:1,duration:.4,ease:'back.out(1.8)'},A.auc+.8);
/* 7: odjazd; pani dalej odbiera w pozostałych pięciu */
cam(1410,970,.345,T[7]-.2,1.1,8,-10);tl.to('#tilt',{rotationY:7,duration:DUR-T[7]-.95,ease:'sine.inOut'},T[7]+.92);
tl.to('#top',{opacity:1,duration:.5},T[7]+.3);
['#e1','#e2','#e3','#e4','#e5'].forEach((e,i)=>tl.fromTo(e,{opacity:0,scale:.3,transformOrigin:'0% 0%'},{opacity:1,scale:2,duration:.35,ease:'back.out(1.8)'},A.kom+.1+i*.22));
tl.fromTo('#lg',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},A.zat);tl.fromTo('#tag',{opacity:0},{opacity:1,duration:.5},A.zat+.35);
'''.replace('L6', str(round(T[6] - T[5] + .4, 2)))
sfx = [('t_tick', .5 + i * .2, .2, .5) for i in range(6)] + [('whoosh', T[1] - .35, .5, .28), ('es_ring', T[1] + .3, .7, .3), ('pop', A['tel'] - .35, .14, .42), ('whoosh', T[2] - .28, .5, .28), ('pop', T[2] + 1.0, .14, .42),
       ('whoosh', T[3] - .28, .5, .28), ('pop', A['pog'] + .3, .14, .42), ('ding', A['usm'], .5, .4), ('paper', T[4] - .1, .4, .5), ('click', A['net'] + .15, .06, .6)] + [('snip', A['net'] + .36 + i * .17, .14, .3) for i in range(6)] + [
       ('whoosh', T[5] - .28, .5, .26), ('t_crack', T[5] + .42, .25, .4), ('paper', T[5] + .72, .4, .5), ('question', A['kto'], .4, .3), ('whoosh', T[6] - .15, .5, .28), ('stamp', A['zdj'] + .12, .3, .5), ('whoosh', A['zdj'] + .45, .4, .24),
       ('pop', A['auc'] + .12, .14, .45), ('click', A['auc'] + .55, .06, .55), ('click', A['auc'] + .82, .06, .55), ('whoosh', T[7] - .1, .6, .28)] + [('pop', A['kom'] + .1 + i * .22, .14, .36) for i in range(5)] + [('t_bell', A['zat'], .6, .25)]
build('reel-pani', 'Ta pani pracuje w sześciu firmach naraz', DUR, css, body, js, sfx, music=('bartmann-another-grappa', 5.0, .28))
vo_attach('reel-pani', 'reel-pani', 'p', L, T)
print('DUR', DUR, A)
