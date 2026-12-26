import sys, json; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, cursor, vo, wt, subs, subs_js, vo_attach, SUB_CSS
# ОХВАТ: «Postanowienie: strona firmy. Trzeci rok z rzędu.» Камера летит назад по календарям 2027 → 2026 → 2025, в каждом одна и та же строка; потом назад к маленькому делу на вторник.
L, T, end = vo('reel-postanowienie', 'p', [.2, .2, .2, .24, .22, 0])
DUR = round(end + 1.7, 2)
A = dict(zro=wt(L, T, 0, 'zrobić'), rok=wt(L, T, 1, 'rok'), dwa=wt(L, T, 1, 'dwa'), sez=wt(L, T, 2, 'sezonie'), rem=wt(L, T, 2, 'remoncie'), swi=wt(L, T, 2, 'świętach'), sil=wt(L, T, 3, 'siłownia'), dot=wt(L, T, 3, 'dotrwała'), dzi=wt(L, T, 3, 'dziewiątego'),
         zam=wt(L, T, 4, 'zamiast'), wpi=wt(L, T, 4, 'wpisz'), wto=wt(L, T, 4, 'wtorek'), wyb=wt(L, T, 4, 'wybrać'), zdj=wt(L, T, 4, 'zdjęć'), prz=wt(L, T, 5, 'przepisuje'), rku=wt(L, T, 5, 'roku'))
css = SUB_CSS + '#sub{color:#15191B}#sub b.k{color:#B02E28}' + r'''
#room{position:absolute;inset:0;background:linear-gradient(#AFC0C6 0,#D5DEE0 46%,#BCC9CD 100%);overflow:hidden;perspective:1700px;perspective-origin:50% 40%}
#tilt,#world{position:absolute;left:0;top:0;width:0;height:0;transform-style:preserve-3d}#tilt{left:540px;top:900px}
#fl{position:absolute;left:-3200px;top:520px;width:6400px;height:7200px;transform-origin:50% 0;transform:translateZ(1200px) rotateX(-90deg);background:linear-gradient(#93A4AA,#C4D0D3)}
.cal{position:absolute;left:-390px;top:-480px;width:780px;height:1000px;transform-style:preserve-3d}
.sh{position:absolute;left:-40px;top:990px;width:900px;height:420px;background:linear-gradient(rgba(38,52,58,.55),rgba(38,52,58,0));filter:blur(16px);transform-origin:50% 0;transform:rotateX(-90deg)}
.bk{position:absolute;inset:0;border-radius:10px;background:#5D6C72;transform-origin:50% 0;transform:translateZ(-14px) rotateX(-12deg)}
.pg{position:absolute;inset:0;border-radius:10px;background:#FBFBF9;color:#15191B;box-shadow:0 0 0 2px rgba(20,30,34,.08)}
.y25 .pg{background:#EFE7D2}.y26 .pg{background:#F6F2E6}
.pg .hd{position:absolute;left:0;right:0;top:0;height:216px;border-radius:10px 10px 0 0;background:#B02E28;color:#fff;font-weight:700;font-size:156px;line-height:226px;padding-left:52px;letter-spacing:-.03em}.y26 .hd{background:#96403A}.y25 .hd{background:#83514A}
.pg .hd span{position:absolute;right:52px;top:0;font-size:38px;font-weight:500;letter-spacing:0;line-height:280px}
.rg{position:absolute;top:-34px;width:20px;height:74px;border-radius:10px;background:linear-gradient(90deg,#5A6468,#E9EEEF,#6B767A)}
.rw{position:absolute;left:52px;right:40px;height:104px;font-size:74px;font-weight:600;line-height:104px;letter-spacing:-.02em}.rw .bx{position:absolute;left:0;top:22px;width:60px;height:60px;border-radius:8px;box-shadow:inset 0 0 0 6px #15191B}.rw .tx{position:absolute;left:92px;white-space:nowrap}
.rw .mk{position:absolute;left:78px;top:16px;width:470px;height:78px;background:#F4D35E;transform-origin:0 50%;transform:scaleX(0)}
.gd{position:absolute;left:52px;top:612px;width:676px}.gd i{position:absolute;width:88px;height:62px;font-style:normal;font-size:38px;font-weight:500;line-height:62px;text-align:center;color:#3C474B}
.gd i svg{position:absolute;left:18px;top:6px;overflow:visible}.gd b{position:absolute;top:-54px;left:6px;font-size:34px;font-weight:600;color:#3C474B}
.nt{position:absolute;width:252px;height:184px;background:#F4D35E;color:#15191B;font-size:52px;font-weight:700;line-height:1.02;padding:34px 22px;letter-spacing:-.02em;box-shadow:0 24px 30px rgba(40,30,0,.32)}
.ph{position:absolute;width:300px;height:300px;padding:14px;background:#fff;box-shadow:0 20px 40px rgba(20,30,34,.4);opacity:0}.ph div{width:272px;height:272px;background-size:cover;background-position:center}
#ck{position:absolute;left:4px;top:26px;width:64px;height:56px;overflow:visible}
#hop{position:absolute;left:-250px;top:20px;padding:0 34px;height:110px;line-height:108px;background:#F4D35E;font-size:74px;font-weight:700;letter-spacing:-.02em;color:#15191B;white-space:nowrap;opacity:0;box-shadow:0 20px 40px rgba(20,30,34,.35)}
#top{position:absolute;left:0;right:0;top:0;height:500px;background:linear-gradient(#B5C5CA 78%,rgba(181,197,202,0));z-index:9}#bot{position:absolute;left:0;right:0;bottom:0;height:580px;background:linear-gradient(rgba(196,208,211,0),#C4D0D3 26%);z-index:9}
#hook{position:absolute;left:0;width:1080px;top:212px;text-align:center;z-index:20;font-weight:700;letter-spacing:-.025em;line-height:1.12;color:#15191B;font-size:76px}#hook div+div{color:#A32822}
#lg{position:absolute;left:330px;top:228px;width:420px;z-index:25;opacity:0}
'''
X = '<svg width="52" height="50" viewBox="0 0 52 50"><path d="M6 8l40 36M46 6L8 45" fill="none" stroke="#C2362F" stroke-width="8" stroke-linecap="round" stroke-dasharray="120" stroke-dashoffset="120"/></svg>'
def cal(y, off, z, x):
    days = ''.join(f'<i style="left:{((d + off - 1) % 7) * 96}px;top:{((d + off - 1) // 7) * 66}px">{d}{X if y == 2025 and d < 10 else ""}</i>' for d in range(1, 32) if (d + off - 1) // 7 < 5)
    rows = ''.join(f'<div class="rw" style="top:{t}px"><div class="mk"></div><div class="bx"></div><div class="tx"{" id=t27" if y == 2027 and n[:3] == "str" else ""}>{n}</div></div>' for n, t in [('siłownia', 236), ('angielski', 336), ('strona firmy', 436)])
    ex = '<div class="rw" id="nw" style="top:436px;opacity:0"><div class="tx">wybrać 5&nbsp;zdjęć</div></div><svg id="ck" style="left:52px;top:458px" viewBox="0 0 64 56"><path d="M10 30l16 16L58 4" fill="none" stroke="#C2362F" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="90" stroke-dashoffset="90"/></svg><svg id="ci" style="position:absolute;left:144px;top:668px;overflow:visible" width="110" height="80" viewBox="0 0 110 80"><ellipse cx="55" cy="40" rx="50" ry="35" fill="none" stroke="#C2362F" stroke-width="7" stroke-linecap="round" stroke-dasharray="280" stroke-dashoffset="280" transform="rotate(-6 55 40)"/></svg>' if y == 2027 else ''
    nt = ''.join(f'<div class="nt" id="n{i}" style="left:{l}px;top:{t}px">{s}</div>' for i, (s, l, t) in enumerate([('po<br>sezonie', 24, 410), ('po<br>remoncie', 268, 424), ('po<br>świętach', 512, 406)])) if y == 2025 else ''
    return f'<div class="cal y{y % 100}" id="c{y}" style="transform:translate3d({x}px,0,{z}px)"><div class="sh"></div><div class="bk"></div><div class="pg"><div class="hd">{y}<span>postanowienia</span></div>{"".join(f"<div class=rg style=left:{60 + i * 72}px></div>" for i in range(10))}{rows}{ex}<div class="gd"><b>styczeń</b>{days}</div></div>{nt}</div>'
body = f'''
<div id="room"><div id="tilt"><div id="world"><div id="fl"></div>
{cal(2025, 2, -3400, -560)}{cal(2026, 3, -1700, 640)}{cal(2027, 4, 0, 0)}
{''.join(f'<div class="ph" id="ph{i}" style="left:{-430 + i * 140}px;top:{250 + abs(i - 2) * 26}px"><div style="background-image:url(assets/img/@{i}@)"></div></div>' for i in range(5))}
<div id="hop">strona firmy</div>
</div></div></div><div id="top"></div><div id="bot"></div>
<div id="hook"><div>Postanowienie: strona firmy.</div><div>Trzeci rok z&nbsp;rzędu.</div></div>
<img id="lg" src="assets/szkico-lockup-dark.svg" alt="">
{subs(L, {'stronę', 'dwa', 'sezonie', 'remoncie', 'świętach', 'dziewiątego', 'wtorek', 'pięć', 'zdjęć', 'przepisuje'})}
{cursor()}
'''
js = subs_js(L, T) + f'const A={json.dumps(A)},DUR={DUR};' + r'''
const cam=(cx,cy,cz,rx,ry,t,d,e='power3.inOut')=>{tl.to('#world',{x:-cx,y:-cy,z:-cz,duration:d,ease:e},t);tl.to('#tilt',{rotationX:rx,rotationY:ry,duration:d,ease:e},t)};
gsap.set('#world',{x:-60,y:100,z:-620});gsap.set('#tilt',{rotationX:-7,rotationY:-15});gsap.set('.nt',{opacity:0});
/* 0: trzy kalendarze w głąb, marker na tej samej linijce */
cam(60,-90,560,-6,9,0,A.zro-.1,'sine.inOut');
const hi=(c,t)=>tl.to(document.querySelectorAll(c+' .mk')[2],{scaleX:1,duration:.32,ease:'power2.inOut'},t);
hi('#c2027',.25);
tl.to('#hook',{opacity:0,y:-50,duration:.25,ease:'power2.in'},T[1]-.32);tl.set('#hook',{opacity:0},T[1]);tl.to('#top',{opacity:0,duration:.3},T[1]-.25);
cam(10,-30,130,-4,-5,A.zro-.1,.9);
/* 1: lot w tył */
tl.to('#c2027',{opacity:0,duration:.3,ease:'power1.in'},T[1]+.02);tl.set('#c2027',{visibility:'hidden'},T[1]+.33);
cam(640,20,-1590,-4,7,T[1]-.2,.85);hi('#c2026',A.rok);
tl.to('#c2026',{opacity:0,duration:.26,ease:'power1.in'},A.dwa+.02);tl.set('#c2026',{visibility:'hidden'},A.dwa+.3);
cam(-560,20,-3290,-4,-7,A.dwa-.15,.8);hi('#c2025',A.dwa+.55);
/* 2: wymówki */
[['#n0',A.sez,-6],['#n1',A.rem,4],['#n2',A.swi,-3]].forEach(([n,t,r],i)=>tl.fromTo(n,{opacity:0,z:420,rotation:r+16,scale:1.2},{opacity:1,z:12+i*10,rotation:r,scale:1,duration:.24,ease:'power3.in',immediateRender:false},t-.2));
cam(-560,50,-3240,-6,6,T[2]+.3,2.4,'sine.inOut');
/* 3: siłownia i krzyżyki */
cam(-545,110,-3200,-8,-9,T[3]-.1,.8);
tl.to(document.querySelectorAll('#c2025 .mk')[0],{scaleX:.72,duration:.3,ease:'power2.inOut'},A.sil);
document.querySelectorAll('#c2025 .gd path').forEach((p,i)=>tl.to(p,{strokeDashoffset:0,duration:.12,ease:'none'},A.dot-.1+i*(A.dzi-A.dot+.1)/8));
/* 4: z powrotem do przodu, jedna rzecz */
tl.set('#c2026',{visibility:'visible'},T[4]-.1);tl.to('#c2026',{opacity:1,duration:.3},T[4]+.45);tl.set('#c2027',{visibility:'visible'},T[4]+.4);tl.to('#c2027',{opacity:1,duration:.3},T[4]+.5);
cam(0,40,140,-4,6,T[4]-.2,1.25);
tl.to('#t27',{rotationX:-95,opacity:0,transformOrigin:'50% 100%',duration:.25,ease:'power2.in'},A.wpi+.02);tl.fromTo('#nw',{opacity:0,rotationX:95,transformOrigin:'50% 0%'},{opacity:1,rotationX:0,duration:.35,ease:'back.out(1.6)',immediateRender:false},A.wpi+.27);
tl.to(document.querySelectorAll('#c2027 .mk')[2],{scaleX:1.24,duration:.3,ease:'power2.inOut'},A.wpi+.3);
tl.to('#ci ellipse',{strokeDashoffset:0,duration:.35,ease:'power2.inOut'},A.wto);
[0,1,2,3,4].forEach(i=>tl.fromTo('#ph'+i,{opacity:0,y:700,z:300,rotation:(i-2)*14},{opacity:1,y:0,z:60+i*8,rotation:(i-2)*5,duration:.42,ease:'back.out(1.3)',immediateRender:false},A.wyb+i*.15));
tl.set('#cur',{x:980,y:1420},A.wyb+.3);tl.to('#cur',{opacity:1,duration:.12},A.wyb+.35);mv('#cur',CURX,CURY,A.wyb+.35,.65);clk('#cur','#rip',A.zdj+.18);
tl.to('#ck path',{strokeDashoffset:0,duration:.22,ease:'power2.out'},A.zdj+.22);tl.to('#cur',{opacity:0,duration:.15},A.zdj+.42);
/* 5: szeroko; linijka przeskakuje z roku na rok */
tl.to('.ph',{opacity:0,y:300,duration:.3,ease:'power2.in',stagger:.03},T[5]-.2);
cam(300,60,760,-7,-16,T[5]-.15,.95);
tl.fromTo('#hop',{opacity:0,x:-560,y:-20,z:-3300},{opacity:1,duration:.12,immediateRender:false},A.prz-.3);
tl.to('#hop',{x:640,z:-1600,duration:.42,ease:'power2.inOut'},A.prz-.2);tl.to('#hop',{y:-330,duration:.21,ease:'power2.out',yoyo:true,repeat:1},A.prz-.2);
tl.to('#hop',{x:20,z:90,duration:.45,ease:'power2.inOut'},A.prz+.32);tl.to('#hop',{y:-330,duration:.22,ease:'power2.out'},A.prz+.32);tl.to('#hop',{y:0,duration:.23,ease:'power2.in'},A.prz+.54);
tl.to('#hop',{rotation:24,y:760,x:260,opacity:0,duration:.5,ease:'power2.in'},A.rku+.15);
cam(110,10,600,-6,8,A.rku+.1,DUR-A.rku-.1,'sine.inOut');
tl.to('#top',{opacity:1,duration:.4},A.rku+.05);tl.fromTo('#lg',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},A.rku+.25);
'''.replace('CURX', '228').replace('CURY', '846')
sfx = [('t_tick', .27, .2, .7), ('whoosh', A['zro'] - .1, .5, .2), ('whoosh', T[1] - .12, .5, .3), ('t_tick', A['rok'], .2, .7), ('whoosh', A['dwa'] - .08, .5, .3), ('t_tick', A['dwa'] + .55, .2, .7)] + [('stamp', A[k] + .02, .3, .5) for k in ('sez', 'rem', 'swi')] + [
      ('whoosh', T[3] - .05, .5, .22)] + [('t_tick', round(A['dot'] - .1 + i * (A['dzi'] - A['dot'] + .1) / 8, 2), .12, .6) for i in range(9)] + [('error', A['dzi'] + .3, .4, .22),
      ('whoosh', T[4] - .05, .7, .3), ('paper', A['wpi'] + .2, .22, .55), ('t_tick', A['wto'] + .05, .2, .7)] + [('pop', round(A['wyb'] + .16 + i * .15, 2), .14, .38) for i in range(5)] + [('click', A['zdj'] + .18, .06, .6), ('ding', A['zdj'] + .26, .5, .35),
      ('whoosh', T[5] - .1, .5, .24), ('pop', A['prz'] + .22, .14, .45), ('pop', A['prz'] + .77, .14, .45), ('t_bell', A['rku'] + .3, .5, .25)]
PH = ['mycie-800.webp', 'piana-800.webp', 'korekta-lakieru-800.webp', 'opony-800.webp', 'wnetrze-800.webp']
imgs = [f'sites/polysk-detailing/img/{n}' for n in PH]
for i, n in enumerate(PH): body = body.replace(f'@{i}@', n)
build('reel-postanowienie', 'Postanowienie: strona firmy', DUR, css, body, js, sfx, music=('komiku-shopping-list', 4.0, .36), imgs=imgs)
vo_attach('reel-postanowienie', 'reel-postanowienie', 'p', L, T)
print('DUR', DUR, A)
