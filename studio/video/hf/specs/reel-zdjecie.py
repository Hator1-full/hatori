import sys; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, cursor
css = r'''
#hk1{top:120px;font-size:72px;font-weight:600;letter-spacing:-.02em}
#hk2{top:214px;font-size:100px;font-weight:700;letter-spacing:-.03em;color:#B02E28}
#wrap{position:absolute;inset:0;perspective:2200px;perspective-origin:50% 55%}
#c3d{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-style:preserve-3d}
#card{position:absolute;left:110px;top:470px;width:860px;height:900px;background:#FFFFFF;border-radius:6px;box-shadow:0 40px 100px rgba(17,18,19,.16),0 0 0 1px rgba(17,18,19,.08)}
#card .top{height:90px;border-bottom:1px solid rgba(17,18,19,.1);padding:0 34px;display:flex;align-items:center;justify-content:space-between;font-size:30px;font-weight:600}
#card .top span{font-weight:400;color:#56585B;font-size:26px}
#pv{position:absolute;left:34px;top:124px;width:792px;height:594px;overflow:hidden;background:#222}
#pv img{width:100%;height:100%;object-fit:cover;display:block}
#crop{position:absolute;left:0;top:0;width:792px;height:594px;box-shadow:0 0 0 3px #F7F7F5,0 0 0 2000px rgba(17,18,19,.0);opacity:0}
.mt{position:absolute;top:748px;height:120px;width:250px;text-align:left}
.mt span{display:block;font-size:22px;color:#56585B}
.mt b{display:block;font-size:46px;font-weight:700;margin-top:4px;white-space:nowrap}
#m1{left:34px}#m2{left:310px}#m3{left:586px}
#tag{position:absolute;left:34px;top:-74px;height:58px;padding:0 24px;background:#111213;color:#F7F7F5;font-size:28px;font-weight:600;line-height:58px;border-radius:4px;opacity:0;white-space:nowrap}
#alt{position:absolute;left:0;top:500px;width:792px;height:64px;background:rgba(17,18,19,.78);color:#F7F7F5;font-size:28px;line-height:64px;padding:0 22px;opacity:0;white-space:nowrap;overflow:hidden}
#alt em{font-style:normal;color:#E8675F;margin-right:12px}
#ph{position:absolute;left:300px;top:1400px;width:480px;height:420px;border-radius:44px 44px 0 0;background:#0E0F10;box-shadow:0 40px 100px rgba(17,18,19,.3);opacity:0}
#ps{position:absolute;left:12px;top:12px;width:456px;height:420px;border-radius:34px 34px 0 0;overflow:hidden;background:#F7F7F5}
#ps .bar{position:absolute;left:0;top:0;height:8px;width:0;background:#C2362F}
#ps .ph{position:absolute;left:24px;top:60px;width:408px;height:300px;background:#E3E3DF;overflow:hidden}
#ps .ph img{width:100%;height:100%;object-fit:cover;opacity:0}
#ps .t{position:absolute;right:24px;top:24px;font-size:22px;font-weight:600;color:#56585B}
#f1{top:700px;font-size:96px;font-weight:700;letter-spacing:-.03em}
#f2{top:810px;font-size:96px;font-weight:700;letter-spacing:-.03em;color:#B02E28}
#f3{top:990px;font-size:44px;color:#56585B}
#f4{top:1420px;font-size:48px;font-weight:600}
#lg{position:absolute;left:420px;top:1540px;width:240px;height:62px;opacity:0}
'''
body = f'''
<div class="light">
 <div class="L" id="hk1">Zdjęcie z&nbsp;telefonu waży 8&nbsp;MB.</div>
 <div class="L" id="hk2">Co z&nbsp;nim robimy?</div>
 <div id="wrap"><div id="c3d">
  <div id="card"><div class="top"><span id="fn">IMG_4821.HEIC</span>Projekt koncepcyjny</div>
   <div id="tag">Kadr</div>
   <div id="pv"><img src="assets/img/piana.webp" alt=""><div id="crop"></div><div id="alt"><em>alt:</em><span id="at"></span></div></div>
   <div class="mt" id="m1"><span>Waga</span><b id="wg">8,4 MB</b></div>
   <div class="mt" id="m2"><span>Format</span><b id="fm">HEIC</b></div>
   <div class="mt" id="m3"><span>Szerokość</span><b id="sz">4032 px</b></div>
  </div>
  <div id="ph"><div id="ps"><i class="bar" id="bar"></i><div class="t" id="tm">Ładowanie…</div><div class="ph"><img id="pimg" src="assets/img/piana.webp" alt=""></div></div></div>
  {cursor()}
 </div></div>
 <div class="L" id="f1" style="opacity:0">Zdjęcia robisz Ty.</div>
 <div class="L" id="f2" style="opacity:0">Resztę robimy my.</div>
 <div class="L" id="f3" style="opacity:0">Kadr, waga i&nbsp;opis dla Google w&nbsp;cenie strony.</div>
 <div class="L" id="f4" style="opacity:0">Bezpłatna konsultacja, link w&nbsp;bio</div>
 <img id="lg" src="assets/szkico-lockup-dark.svg" alt="">
</div>
'''
js = r'''
const C='#cur',R='#rip';
const roll=(sel,a,b,t,d,fmt)=>{const o={v:a};tl.to(o,{v:b,duration:d,ease:'power3.out',onUpdate:()=>{document.querySelector(sel).textContent=fmt(o.v)}},t)};
const tagSet=(txt,t)=>{tl.to('#tag',{opacity:0,y:-10,duration:.12},t);tl.call(()=>{document.getElementById('tag').textContent=txt},null,t+.12);
 tl.fromTo('#tag',{opacity:0,y:20},{opacity:1,y:0,duration:.35,ease:'expo.out',immediateRender:false},t+.14)};
tl.fromTo('#c3d',{rotationY:-14,rotationX:12,z:-80},{rotationY:-5,rotationX:6,z:0,duration:3.5,ease:'sine.inOut'},0);
/* problem: telefon ładuje 8 MB */
tl.fromTo('#ph',{opacity:0,y:200},{opacity:1,y:0,duration:.6,ease:'expo.out'},.3);
tl.to('#bar',{width:'18%',duration:2.2,ease:'power1.out'},.6);
tl.fromTo('#ps .ph',{opacity:1},{opacity:.55,duration:.5,yoyo:true,repeat:3,ease:'sine.inOut'},.6);
tl.to('#ph',{opacity:0,y:240,duration:.45,ease:'expo.in'},2.9);
/* 1. kadr */
tl.fromTo(C,{opacity:0,x:900,y:1500},{opacity:1,duration:.25},3.0);
tagSet('1. Kadr',3.1);
mv(C,820,1160,3.2,.6);clk(C,R,3.85);
tl.to('#crop',{opacity:1,duration:.15},3.9);
tl.to('#crop',{boxShadow:'0 0 0 3px #F7F7F5,0 0 0 2000px rgba(17,18,19,.72)',duration:.3},3.9);
tl.to(C,{x:700,y:1030,duration:.7,ease:'power3.inOut'},4.0);
tl.fromTo('#crop',{scaleX:1},{scaleX:.6,duration:.7,ease:'power3.inOut'},4.0);
tl.to('#pv img',{scale:1.25,duration:.6,ease:'power3.inOut'},4.85);
tl.to('#crop',{opacity:0,duration:.3},4.85);
roll('#sz',4032,1600,4.9,.8,v=>Math.round(v)+' px');
/* 2. waga i format */
tagSet('2. Waga',5.9);
tl.to(C,{x:520,y:1300,duration:.5,ease:'power3.inOut'},5.9);clk(C,R,6.45);
tl.to('#fm',{rotationX:90,duration:.15,ease:'power2.in'},6.5);tl.set('#fm',{textContent:'WebP'},6.65);
tl.to('#fm',{rotationX:0,duration:.35,ease:'back.out(2)'},6.65);
tl.set('#fn',{textContent:'myjnia-reczna-srem.webp'},6.65);
roll('#wg',8.4,.19,6.7,1.2,v=>v.toFixed(v<1?2:1).replace('.',',')+' MB');
tl.to('#wg',{color:'#B02E28',duration:.2},7.6);
/* 3. opis dla Google */
tagSet('3. Opis dla Google',8.2);
tl.to('#alt',{opacity:1,duration:.3},8.3);
typeIn(document.getElementById('at'),'Ręczne mycie auta pianą, Śrem',8.45,22);
/* efekt: telefon ładuje od razu */
tl.to(C,{opacity:0,duration:.2},9.9);
tl.to('#c3d',{z:-200,y:-120,rotationX:14,duration:.8,ease:'power3.inOut'},9.9);
tl.fromTo('#ph',{opacity:0,y:200},{opacity:1,y:-80,duration:.5,ease:'expo.out'},10.2);
tl.set('#bar',{width:0},10.2);tl.set('#tm',{textContent:''},10.2);tl.set('#ps .ph',{opacity:1},10.2);
tl.to('#bar',{width:'100%',duration:.35,ease:'power2.out'},10.6);
tl.to('#pimg',{opacity:1,duration:.2},10.9);
tl.set('#tm',{textContent:'0,4 s'},10.95);
tl.fromTo('#tm',{scale:1.5,color:'#B02E28'},{scale:1,duration:.35,ease:'back.out(3)'},10.95);
/* puenta */
['#hk1','#hk2'].forEach((s,i)=>bOut(s,11.9+i*.05,{y:-60}));
tl.to('#c3d',{z:-900,rotationY:-30,opacity:0,filter:'blur(10px)',duration:.7,ease:'expo.in'},11.9);
fIn('#f1',12.5);fIn('#f2',12.75);
tl.fromTo('#f3',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},13.4);
bIn('#f4',14.2);bIn('#lg',14.5,{y:20});
'''
sfx = [('whoosh', .3, .5, .22), ('t_tick', 1.2, .3, .35), ('t_tick', 2.0, .3, .35), ('whoosh', 2.9, .5, .2),
       ('click', 3.85, .06, .6), ('snip', 4.85, .3, .5), ('click', 6.45, .06, .6), ('paper', 6.5, .4, .45), ('magic', 6.7, .9, .35),
       ('type', 8.45, 1.3, .4), ('whoosh', 9.9, .6, .25), ('ding', 10.95, .6, .45), ('whoosh', 11.9, .6, .3), ('t_impact', 12.75, .8, .35)]
build('reel-zdjecie', 'Zdjecie z telefonu', 16.5, css, body, js, sfx, music=('loyalty-im-on-fire', 4, .26),
      imgs=['sites/polysk-detailing/img/piana.webp'])
