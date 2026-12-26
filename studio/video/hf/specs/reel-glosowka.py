import sys, json; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, cursor, vo, wt, subs, subs_js, vo_attach, SUB_CSS
# ПРОЦЕСС: «Nie umiesz pisać tekstów? Nagraj głosówkę.» Пустой документ → голосовое в телефоне → слова сыплются в сито → остаются факты → страница. Фирма вымышлена.
L, T, end = vo('reel-glosowka', 'g', [.2, .22, .2, .22, .2, .24, 0])
DUR = round(end + 1.8, 2)
A = dict(pis=wt(L, T, 0, 'pisać'), dob=wt(L, T, 0, 'dobrze'), nag=wt(L, T, 1, 'nagraj'), glo=wt(L, T, 1, 'głosówkę'), kol=wt(L, T, 1, 'koledze'), wyr=wt(L, T, 2, 'wyrzucamy'), dyg=wt(L, T, 2, 'dygresje'), pus=wt(L, T, 2, 'puste'),
         rob=wt(L, T, 3, 'robisz'), gdz=wt(L, T, 3, 'gdzie'), ile=wt(L, T, 3, 'ile'), kie=wt(L, T, 3, 'kiedy'), skl=wt(L, T, 4, 'składamy'), nal=wt(L, T, 4, 'nagłówek'), cen=wt(L, T, 4, 'cennik'), prz=wt(L, T, 4, 'przycisk'),
         czy=wt(L, T, 5, 'czytasz'), mow=wt(L, T, 5, 'mówisz'), brz=wt(L, T, 5, 'brzmi'), min=wt(L, T, 6, 'minutę'), pie=wt(L, T, 6, 'pierwszą'))
css = SUB_CSS + '#sub{text-shadow:0 3px 16px rgba(50,8,10,.9)}#sub b.k{color:#FFD07A}' + r'''
#room{position:absolute;inset:0;background:radial-gradient(75% 50% at 50% 44%,#8E2A2B 0%,#641A1D 58%,#430F13 100%);overflow:hidden;perspective:2000px;perspective-origin:50% 42%}
#tilt,#world{position:absolute;left:0;top:0;width:0;height:0;transform-style:preserve-3d}#tilt{left:540px;top:900px}
#doc{position:absolute;left:-390px;top:-470px;width:780px;height:940px;background:#FBF8F4;border-radius:6px;color:#1B1213;box-shadow:0 50px 90px rgba(30,4,6,.5)}
#doc h3{position:absolute;left:64px;top:60px;font-size:88px;font-weight:700;letter-spacing:-.03em}#dt{position:absolute;left:64px;top:210px;width:660px;font-size:56px;font-weight:500;line-height:1.25}#dt i{display:inline-block;width:6px;height:58px;background:#B02E28;vertical-align:-10px;margin-left:4px}
#doc u{position:absolute;left:64px;height:14px;border-radius:7px;background:#E7DFD8;text-decoration:none}
#p{position:absolute;left:-250px;top:830px;width:500px;height:940px;transform-style:preserve-3d}
#p .bk{position:absolute;inset:4px;transform:translateZ(-34px);border-radius:66px;background:#2A2122}#p .bd{position:absolute;inset:0;border-radius:66px;background:#0E0B0B;box-shadow:0 0 0 3px #77605F}
#ps{position:absolute;left:18px;top:18px;width:464px;height:904px;border-radius:50px;overflow:hidden;background:#F3ECE6;color:#1B1213}
#ps .hd{height:130px;background:#fff;font-size:42px;font-weight:700;line-height:150px;text-align:center;box-shadow:0 2px 0 rgba(27,18,19,.08)}
#ps .q{position:absolute;left:28px;top:166px;width:360px;padding:22px 28px;background:#fff;border-radius:30px 30px 30px 6px;font-size:38px;line-height:1.2;font-weight:500}
#vb{position:absolute;right:24px;top:400px;width:416px;height:150px;background:#B02E28;border-radius:34px 34px 6px 34px}#vb i{position:absolute;width:9px;border-radius:5px;background:#fff;transform:scaleY(.08)}#vt{position:absolute;right:28px;bottom:10px;color:#fff;font-size:28px;font-weight:600}
#mic{position:absolute;left:167px;bottom:44px;width:130px;height:130px;border-radius:50%;background:#B02E28}#mic svg{position:absolute;left:37px;top:29px}#ring{position:absolute;left:167px;bottom:44px;width:130px;height:130px;border-radius:50%;background:#B02E28;opacity:0}
.ch{position:absolute;left:0;top:0;white-space:nowrap;border-radius:10px;font-weight:700;letter-spacing:-.02em;opacity:0}
.ch.g{height:112px;line-height:108px;padding:0 34px;font-size:64px;background:#fff;color:#1B1213;box-shadow:0 18px 34px rgba(30,4,6,.45)}.ch.b{height:64px;line-height:62px;padding:0 20px;font-size:38px;background:#D9B9AE;color:#4A1F1E}
#sv{position:absolute;left:-440px;top:1960px;width:880px;height:880px;transform-style:preserve-3d;transform:rotateX(68deg)}
#sv .ms{position:absolute;inset:0;border-radius:50%;background:repeating-linear-gradient(90deg,#C9BDB6 0 5px,transparent 5px 34px),repeating-linear-gradient(0deg,#C9BDB6 0 5px,transparent 5px 34px);box-shadow:inset 0 0 90px rgba(40,6,8,.55)}
#sv .rm{position:absolute;inset:-22px;border-radius:50%;border:26px solid #D8CEC8}#sv .hn{position:absolute;left:880px;top:400px;width:460px;height:80px;border-radius:0 40px 40px 0;background:linear-gradient(#B77B45,#8A5527)}
#pg{position:absolute;left:-400px;top:3080px;width:800px;height:850px;border-radius:18px;background:#FBF8F4;color:#1B1213;overflow:hidden;box-shadow:0 60px 110px rgba(30,4,6,.55)}
#pg .br{height:74px;background:#E9DFD8;font-size:30px;font-weight:600;line-height:74px;padding-left:40px}
.sl{position:absolute;border-radius:12px;box-shadow:inset 0 0 0 4px #D9CBC2}
#hh{position:absolute;left:50px;top:122px;width:720px;font-size:84px;font-weight:700;line-height:1.04;letter-spacing:-.03em}#hh span{display:inline-block}
#pr{position:absolute;left:50px;top:440px;width:700px;height:150px;border-radius:12px;background:#F0E6DE}#pr b{position:absolute;right:34px;top:36px;font-size:60px;letter-spacing:-.02em}#pr span{position:absolute;left:34px;top:48px;font-size:44px;font-weight:500}
#bt{position:absolute;left:50px;top:650px;width:700px;height:150px;border-radius:12px;background:#B02E28;color:#fff;font-size:54px;font-weight:700;line-height:146px;text-align:center}
#say{position:absolute;left:-330px;top:2890px;background:#FFD07A;color:#1B1213;font-size:56px;font-weight:700;line-height:1.15;padding:26px 40px;border-radius:36px 36px 36px 6px;box-shadow:0 24px 44px rgba(30,4,6,.5);white-space:nowrap;opacity:0;letter-spacing:-.02em}
#top{position:absolute;left:0;right:0;top:0;height:560px;background:linear-gradient(rgba(74,18,21,.96) 68%,transparent);z-index:9}#bot{position:absolute;left:0;right:0;bottom:0;height:580px;background:linear-gradient(transparent,#430F13 28%);z-index:9}
#hook{position:absolute;left:0;width:1080px;top:212px;text-align:center;z-index:20;font-weight:700;letter-spacing:-.025em;line-height:1.12;color:#fff;font-size:84px}#hook div+div{color:#FFD07A}
#lg{position:absolute;left:330px;top:228px;width:420px;z-index:25;opacity:0}#tag{position:absolute;left:0;width:1080px;top:366px;text-align:center;font-size:36px;color:#F3DCD6;z-index:25;opacity:0}
'''
G = ['układam płytki', 'Śrem i&nbsp;okolice', 'od 120&nbsp;zł za m²', 'wolny marzec']
B = ['no wiesz', 'generalnie', 'jakby', 'tak że tego', 'w&nbsp;sumie', 'a&nbsp;szwagier…', 'eee', 'i&nbsp;ten', 'co ja miałem', 'kompleksowo']
import random; random.seed(4)
bars = ''.join(f'<i style="left:{34 + i * 17}px;top:{62 - h // 2}px;height:{h}px"></i>' for i in range(21) for h in [random.randint(24, 88)])
body = f'''
<div id="room"><div id="tilt"><div id="world">
 <div id="doc"><h3>O&nbsp;nas</h3><div id="dt"><span id="dx"></span><i></i></div><u style="top:560px;width:640px"></u><u style="top:620px;width:560px"></u><u style="top:680px;width:610px"></u><u style="top:740px;width:320px"></u></div>
 <div id="p"><div class="bk"></div><div class="bd"><div id="ps"><div class="hd">Szkico</div><div class="q">Opowiedz, czym się zajmujesz. Tak po prostu.</div><div id="vb">{bars}<div id="vt">0:00</div></div><div id="ring"></div><div id="mic"><svg width="56" height="72" viewBox="0 0 56 72"><rect x="16" y="2" width="24" height="42" rx="12" fill="#fff"/><path d="M5 32c0 30 46 30 46 0M28 55v14" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg></div></div></div></div>
 <div id="sv"><div class="ms"></div>{"".join(f'<div class="rm" style="transform:translateZ({z}px);border-color:{"#E0B178" if z == 112 else "#A8713F" if z % 28 else "#94602F"}"></div>' for z in range(0, 113, 7))}</div>
 <div id="pg"><div class="br">Płytki Marek</div><div class="sl" style="left:42px;top:108px;width:716px;height:290px"></div><div class="sl" style="left:42px;top:432px;width:716px;height:166px"></div><div class="sl" style="left:42px;top:642px;width:716px;height:166px"></div>
  <div id="hh"><span id="w1">Układam</span><span id="w2" style="position:absolute;left:0;top:0;opacity:0;color:#B02E28">Kładę</span><span id="w3">&nbsp;płytki</span><br><span>w&nbsp;Śremie i&nbsp;okolicy</span></div><div id="pr"><span>Układanie</span><b>od 120&nbsp;zł za m²</b></div><div id="bt">Zapytaj o&nbsp;marzec</div></div>
 {''.join(f'<div class="ch b" id="b{i}">{w}</div>' for i, w in enumerate(B))}{''.join(f'<div class="ch g" id="g{i}">{w}</div>' for i, w in enumerate(G))}
 <div id="say">U&nbsp;nas mówi się „kładę”.</div>
</div></div></div><div id="top"></div><div id="bot"></div>
<div id="hook"><div>Nie umiesz pisać tekstów?</div><div>Nagraj głosówkę.</div></div>
<img id="lg" src="assets/szkico-lockup-light.svg" alt=""><div id="tag">Firma w&nbsp;rolce jest wymyślona</div>
{subs(L, {'dobrze', 'głosówkę', 'dygresje', 'puste', 'robisz', 'gdzie', 'ile', 'kiedy', 'nagłówek', 'cennik', 'przycisk', 'brzmi', 'pierwszą'})}
{cursor()}
'''
js = subs_js(L, T) + f'const A={json.dumps(A)},DUR={DUR};' + r'''
const cam=(cx,cy,s,rx,ry,t,d,e='power3.inOut')=>{tl.to('#world',{x:-cx,y:-cy,duration:d,ease:e},t);tl.to('#tilt',{scale:s,rotationX:rx,rotationY:ry,duration:d,ease:e},t)};
gsap.set('#world',{x:0,y:80});gsap.set('#tilt',{scale:.84,rotationX:4,rotationY:-14});gsap.set('.ch',{xPercent:-50,yPercent:-50});gsap.set(['#hh','#pr','#bt'],{opacity:0});
/* 0: pusty dokument, tekst nie idzie */
cam(0,-70,.87,3,8,0,A.dob-.2,'sine.inOut');
const dx=document.getElementById('dx'),S0='Jesteśmy firmą, która';dx.textContent=S0;
const o={n:S0.length};tl.to(o,{n:0,duration:.75,ease:'none',onUpdate:()=>{dx.textContent=S0.slice(0,Math.round(o.n))}},.35);tl.to(o,{n:8,duration:.5,ease:'none',onUpdate:()=>{dx.textContent=S0.slice(0,Math.round(o.n))}},1.3);
tl.to('#hook',{opacity:0,y:-50,duration:.25,ease:'power2.in'},T[1]-.3);tl.set('#hook',{opacity:0},T[1]);tl.to('#top',{opacity:0,duration:.3},T[1]-.25);
tl.to('#doc',{rotationZ:-38,rotationX:50,y:-500,x:-900,opacity:0,duration:.6,ease:'power2.in'},A.dob+.12);
/* 1: głosówka */
cam(0,1300,.98,2,-9,T[1]-.35,.85);
tl.set('#cur',{x:930,y:1500},T[1]);tl.to('#cur',{opacity:1,duration:.12},T[1]+.05);mv('#cur',548,1236,T[1]+.05,.5);
tl.to('#mic',{scale:.86,duration:.1},A.glo-.05);tl.to('#mic',{scale:1.12,duration:.2,ease:'back.out(2)'},A.glo+.05);clk('#cur','#rip',A.glo-.05);
tl.fromTo('#ring',{opacity:.5,scale:1},{opacity:0,scale:2.1,duration:.8,repeat:2,ease:'power1.out',immediateRender:false},A.glo+.05);
document.querySelectorAll('#vb i').forEach((e,i)=>tl.to(e,{scaleY:1,duration:.16,ease:'back.out(2.5)'},A.glo+.1+i*.075));
const vt=document.getElementById('vt'),c={n:0};tl.to(c,{n:58,duration:A.kol-A.glo+.45,ease:'none',onUpdate:()=>{vt.textContent='0:'+String(Math.round(c.n)).padStart(2,'0')}},A.glo+.1);
tl.to('#cur',{opacity:0,duration:.15},A.kol-.1);
cam(0,1300,1.05,2,6,A.glo+.3,1.7,'sine.inOut');
/* 2: sito. słowa wylatują z dymka */
const SY=2400;cam(0,2290,.98,-6,-7,T[2]-.3,.9);
tl.to('#sv',{x:26,duration:.11,yoyo:true,repeat:13,ease:'sine.inOut'},A.wyr+.45);
const G=[[-160,-90,-230],[180,-90,-230],[-200,26,110],[210,26,110]];
G.forEach(([x,y,z],i)=>{const t=T[2]-.12+i*.16;tl.fromTo('#g'+i,{x:x*.4,y:1330,z:60,scale:.3,opacity:0,rotation:i%2?20:-20},{x,y:SY+y-30,z,scale:.67,opacity:1,rotation:[-4,3,3,-4][i],duration:.62,ease:'power2.in',immediateRender:false},t);tl.to('#g'+i,{y:SY+y-80,duration:.12,yoyo:true,repeat:1,ease:'power2.out'},t+.62)});
for(let i=0;i<10;i++){const x=(i*173%560)-280,z=(i*97%340)-150,t=T[2]+.12+i*.14;
 tl.fromTo('#b'+i,{x:x*.4,y:1350,z:40,scale:.4,opacity:0,rotation:i*40%60-30},{x,y:SY-20+z*.36,z,scale:1,opacity:1,rotation:0,duration:.55,ease:'power2.in',immediateRender:false},t);
 tl.to('#b'+i,{y:SY+620,rotation:i%2?50:-50,duration:.55,ease:'power2.in'},t+.72);tl.to('#b'+i,{opacity:0,duration:.2},t+1.08);}
/* 3: zostaje to, co ważne: każde wyskakuje na swoje słowo */
cam(0,2330,1.08,-5,6,T[3]-.1,1.2,'sine.inOut');
[[0,A.rob,0,2010],[1,A.gdz,0,2140],[2,A.ile,0,2270],[3,A.kie,0,2400]].forEach(([i,t,x,y])=>{tl.to('#g'+i,{x,y,z:330,scale:.98,rotation:0,duration:.38,ease:'back.out(1.5)'},t-.12);tl.to('#g'+i,{backgroundColor:'#FFD07A',duration:.15},t)});
/* 4: składamy stronę */
cam(0,3510,.96,2,-10,T[4]-.2,.95);
[[0,-120,3280],[1,60,3390],[2,130,3595],[3,0,3805]].forEach(([i,x,y])=>tl.to('#g'+i,{x:x+(i%2?60:-60),y:i<2?y-300:y-20,z:200,duration:.9,ease:'power3.inOut'},T[4]-.2));
const put=(ids,xs,y,el,t)=>{ids.forEach((i,k)=>{tl.to('#g'+i,{x:xs[k],y:y+k*100,z:20,scale:.9,duration:.3,ease:'power2.in'},t-.22);tl.to('#g'+i,{opacity:0,duration:.08},t+.08)});tl.fromTo(el,{opacity:0,scale:1.08},{opacity:1,scale:1,duration:.3,ease:'back.out(1.8)',immediateRender:false},t+.08)};
put([0,1],[-130,-90],3270,'#hh',A.nal);put([2],[130],3595,'#pr',A.cen);put([3],[0],3805,'#bt',A.prz);tl.to('.sl',{opacity:0,duration:.2},A.prz+.2);
/* 5: poprawka klienta */
cam(0,3410,.95,2,8,T[5]-.15,.9);
tl.fromTo('#say',{opacity:0,z:140,scale:.3,transformOrigin:'0% 100%'},{opacity:1,z:140,scale:1,duration:.4,ease:'back.out(1.8)',immediateRender:false},A.mow-.05);
tl.to('#w1',{opacity:0,rotationX:-90,duration:.18,ease:'power2.in'},A.brz-.1);tl.fromTo('#w2',{opacity:0,rotationX:90},{opacity:1,rotationX:0,duration:.35,ease:'back.out(1.8)',immediateRender:false},A.brz+.07);tl.to('#w3',{x:WX,duration:.35,ease:'power3.inOut'},A.brz);
/* 6: twoja kolej */
tl.to('#say',{opacity:0,duration:.15},T[6]-.2);
tl.set('#vb i',{scaleY:.08},T[6]-.1);tl.set(c,{n:0},T[6]-.1);tl.call(()=>{},null,T[6]);
tl.to(c,{n:0,duration:.02,onUpdate:()=>{vt.textContent='0:00'}},T[6]-.05);
cam(0,1330,.86,2,-8,T[6]-.25,1);
tl.to('#mic',{scale:1.25,duration:.2,yoyo:true,repeat:1,ease:'power2.out'},A.pie);tl.fromTo('#ring',{opacity:.6,scale:1},{opacity:0,scale:2.3,duration:.9,repeat:1,ease:'power1.out',immediateRender:false},A.pie);
cam(0,1330,.86,2,7,T[6]+.8,DUR-T[6]-.8,'sine.inOut');
tl.to('#top',{opacity:1,duration:.4},A.pie);tl.fromTo('#lg',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},A.pie+.2);tl.fromTo('#tag',{opacity:0},{opacity:1,duration:.5},A.pie+.45);
'''.replace('WX', '-117')
sfx = [('type', .35, .7, .4), ('type', 1.3, .45, .4), ('paper', A['dob'] + .25, .3, .5), ('whoosh', T[1] - .25, .5, .26), ('click', A['glo'] - .05, .06, .6)] + [('t_tick', round(A['glo'] + .12 + i * .3, 2), .12, .4) for i in range(5)] + [
      ('whoosh', T[2] - .2, .5, .28)] + [('pop', round(T[2] + .48 + i * .16, 2), .14, .45) for i in range(4)] + [('shake', A['dyg'], 1.1, .3), ('whoosh', T[3] - .05, .5, .18)] + [('pop', A[k] - .06, .14, .5) for k in ('rob', 'gdz', 'ile', 'kie')] + [
      ('whoosh', T[4] - .1, .5, .26)] + [('t_clink', A[k] + .06, .2, .5) for k in ('nal', 'cen', 'prz')] + [('whoosh', T[5] - .1, .5, .22), ('pop', A['mow'] - .03, .14, .45), ('type', A['brz'], .3, .45), ('ding', A['brz'] + .25, .5, .32), ('whoosh', T[6] - .15, .6, .28), ('click', A['pie'], .06, .6), ('t_bell', A['pie'] + .25, .5, .25)]
build('reel-glosowka', 'Nie umiesz pisać tekstów? Nagraj głosówkę', DUR, css, body, js, sfx, music=('bartmann-kwela-fella', 18.0, .26))
vo_attach('reel-glosowka', 'reel-glosowka', 'g', L, T)
print('DUR', DUR, A)
