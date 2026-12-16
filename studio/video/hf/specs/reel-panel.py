import sys; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, cursor
css = r'''
#hk1{top:130px;font-size:80px;font-weight:600;letter-spacing:-.02em}
#hk2{top:232px;font-size:104px;font-weight:700;letter-spacing:-.03em;color:#B02E28}
#wrap{position:absolute;inset:0;perspective:2200px;perspective-origin:50% 55%}
#c3d{position:absolute;left:0;top:0;width:1300px;height:1920px;transform-style:preserve-3d}
#pn{position:absolute;left:70px;top:520px;width:700px;height:820px;background:#FFFFFF;border-radius:6px;box-shadow:0 40px 100px rgba(17,18,19,.16),0 0 0 1px rgba(17,18,19,.08)}
#pn .top{height:96px;border-bottom:1px solid rgba(17,18,19,.1);padding:0 36px;display:flex;align-items:center;justify-content:space-between;font-size:30px;font-weight:600}
#pn .top span{font-weight:400;color:#56585B;font-size:26px}
.rw{position:absolute;left:36px;width:628px;height:96px;display:flex;align-items:center;justify-content:space-between;font-size:30px}
.rw .nm{width:380px;height:72px;line-height:72px;padding:0 18px;background:#F4F4F1;border-radius:4px;overflow:hidden;white-space:nowrap}
.rw .pr{width:200px;height:72px;line-height:72px;padding:0 18px;background:#F4F4F1;border-radius:4px;text-align:right;font-weight:600;position:relative}
#p1{box-shadow:inset 0 0 0 0 #C2362F}
#sel{position:absolute;right:14px;top:14px;width:104px;height:44px;background:rgba(194,54,47,.22);opacity:0}
#add{position:absolute;left:36px;top:560px;font-size:28px;font-weight:600;color:#B02E28;height:60px;line-height:60px}
#sv{position:absolute;right:36px;top:700px;width:220px;height:84px;border-radius:4px;background:#111213;color:#F7F7F5;font-size:30px;font-weight:600;line-height:84px;text-align:center}
#ts{position:absolute;left:250px;top:-70px;height:64px;padding:0 28px;border-radius:4px;background:#111213;color:#F7F7F5;font-size:28px;line-height:64px;opacity:0;white-space:nowrap}
#ts b{display:inline-block;width:22px;height:12px;border-left:4px solid #9BD3A6;border-bottom:4px solid #9BD3A6;transform:translateY(-6px) rotate(-45deg);margin-right:18px}
#ph{position:absolute;left:860px;top:560px;width:390px;height:780px;border-radius:52px;background:#0E0F10;box-shadow:0 50px 110px rgba(17,18,19,.3)}
#scr{position:absolute;left:12px;top:12px;width:366px;height:756px;border-radius:42px;overflow:hidden;background:#F7F7F5;color:#111213}
#scr .hd{height:200px;background:#2A2C2F;color:#F7F7F5;padding:96px 28px 0;font-size:34px;font-weight:600}
#scr .hd span{display:block;font-size:20px;font-weight:400;color:#C9CACB;margin-top:6px}
#scr h5{font-size:30px;font-weight:600;padding:30px 28px 10px}
.sr{position:absolute;left:28px;width:310px;height:70px;border-bottom:1px solid rgba(17,18,19,.1);display:flex;justify-content:space-between;align-items:center;font-size:22px}
.sr b{font-weight:600;font-size:24px;display:inline-block}
#f1{top:740px;font-size:104px;font-weight:700;letter-spacing:-.03em}
#f2{top:880px;font-size:62px;font-weight:600;color:#B02E28}
#f3{top:990px;font-size:46px;color:#56585B}
#f4{top:1420px;font-size:48px;font-weight:600}
#lg{position:absolute;left:420px;top:1540px;width:240px;height:62px;opacity:0}
'''
rows = [('Strzyżenie męskie', '60 zł'), ('Strzyżenie + broda', '90 zł'), ('Broda', '40 zł')]
prow = ''.join(f'<div class="rw" id="r{i+1}" style="top:{130+i*110}px"><div class="nm" id="n{i+1}">{n}</div><div class="pr" id="p{i+1}">{"<i id=sel></i>" if i==0 else ""}<span id="v{i+1}">{p}</span></div></div>' for i, (n, p) in enumerate(rows))
prow += '<div class="rw" id="r4" style="top:460px;opacity:0"><div class="nm"><span id="n4"></span></div><div class="pr"><span id="v4"></span></div></div>'
srow = ''.join(f'<div class="sr" id="s{i+1}" style="top:{290+i*70}px"><span>{n}</span><b id="sv{i+1}">{p}</b></div>' for i, (n, p) in enumerate(rows))
srow += '<div class="sr" id="s4" style="top:500px;opacity:0"><span>Golenie brzytwą</span><b>50 zł</b></div>'
body = f'''
<div class="light">
 <div class="L" id="hk1">Zmiana ceny na stronie</div>
 <div class="L" id="hk2">trwa tydzień?</div>
 <div id="wrap"><div id="c3d">
  <div id="pn"><div class="top">Cennik<span>panel strony</span></div>{prow}
   <div id="add">+ Dodaj usługę</div><div id="sv">Zapisz</div>
   <div id="ts"><b></b>Zapisano. Strona zaktualizowana.</div>
  </div>
  <div id="ph"><div id="scr"><div class="hd">Twoja firma<span>Projekt koncepcyjny</span></div><h5>Cennik</h5>{srow}</div></div>
  {cursor()}
 </div></div>
 <div class="L" id="f1"><span class="w" id="fa" style="opacity:0">Zmieniasz</span><span class="w" id="fb" style="opacity:0">sam.</span></div>
 <div class="L" id="f2" style="opacity:0">Ceny, godziny, zdjęcia.</div>
 <div class="L" id="f3" style="opacity:0">Bez informatyka i&nbsp;bez czekania.</div>
 <div class="L" id="f4" style="opacity:0">Panel w&nbsp;każdej stronie Szkico</div>
 <img id="lg" src="assets/szkico-lockup-dark.svg" alt="">
</div>
'''
js = r'''
const C='#cur',R='#rip';
const flipTo=(s,txt,t)=>{tl.to(s,{rotationX:90,duration:.16,ease:'power2.in'},t);
 tl.call(()=>{document.querySelector(s).textContent=txt},null,t+.16); tl.to(s,{rotationX:0,duration:.35,ease:'back.out(2)'},t+.16)};
/* scena 3D: lekki obrót całości */
tl.fromTo('#c3d',{rotationY:16,rotationX:10,x:40,z:-60},{rotationY:7,rotationX:5,x:20,z:0,duration:3,ease:'sine.inOut'},0);
/* kursor: klik w cenę, zaznacza, wpisuje */
tl.fromTo(C,{opacity:0,x:520,y:1450},{opacity:1,duration:.25},.35);
mv(C,600,690,.5,.75);clk(C,R,1.3);
tl.to('#sel',{opacity:1,duration:.1},1.42);
tl.set('#sel',{opacity:0},1.75);tl.set('#v1',{textContent:''},1.75);
typeIn(document.getElementById('v1'),'75 zł',1.8,10);
tl.fromTo('#p1',{boxShadow:'inset 0 0 0 0px #C2362F'},{boxShadow:'inset 0 0 0 3px #C2362F',duration:.2},1.35);
/* zapis */
mv(C,640,1260,2.4,.6);clk(C,R,3.05);
tl.to('#p1',{boxShadow:'inset 0 0 0 0px #C2362F',duration:.2},3.1);
tl.fromTo('#ts',{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:'expo.out'},3.15);
tl.to('#ts',{opacity:0,y:-10,duration:.3},4.1);
/* kamera jedzie do telefonu */
tl.to('#c3d',{x:-250,rotationY:-12,rotationX:4,duration:.9,ease:'power3.inOut'},3.4);
tl.to(C,{opacity:0,duration:.2},3.4);
tl.set('#sv1',{color:'#B02E28'},4.3);flipTo('#sv1','75 zł',4.3);
tl.to('#sv1',{color:'#111213',duration:.6},5.2);
/* wraca do panelu: nowa usługa */
tl.to('#c3d',{x:20,rotationY:8,rotationX:6,duration:.8,ease:'power3.inOut'},5.0);
tl.to(C,{opacity:1,x:300,y:1120,duration:.4},5.5);
mv(C,200,1110,5.6,.4);clk(C,R,6.05);
tl.fromTo('#r4',{opacity:0,y:-30},{opacity:1,y:0,duration:.45,ease:'expo.out'},6.12);
typeIn(document.getElementById('n4'),'Golenie brzytwą',6.45,16);
mv(C,640,1030,7.25,.45);clk(C,R,7.75);
typeIn(document.getElementById('v4'),'50 zł',7.85,10);
mv(C,640,1260,8.3,.45);clk(C,R,8.8);
tl.fromTo('#ts',{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:'expo.out'},8.85);
tl.to('#c3d',{x:-250,rotationY:-12,rotationX:4,duration:.85,ease:'power3.inOut'},9.1);
tl.to(C,{opacity:0,duration:.2},9.1);
tl.fromTo('#s4',{opacity:0,scaleY:0,transformOrigin:'50% 0%'},{opacity:1,scaleY:1,duration:.4,ease:'back.out(2)'},9.9);
/* puenta */
['#hk1','#hk2'].forEach((s,i)=>bOut(s,10.6+i*.05,{y:-60}));
tl.to('#c3d',{z:-900,rotationY:-30,opacity:0,filter:'blur(10px)',duration:.7,ease:'expo.in'},10.6);
fIn('#fa',11.2);fIn('#fb',11.35);
tl.fromTo('#f2',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},11.9);
tl.fromTo('#f3',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},12.6);
bIn('#f4',13.4);bIn('#lg',13.7,{y:20});
'''
sfx = [('click', 1.3, .06, .6), ('type', 1.8, .5, .45), ('click', 3.05, .06, .6), ('ding', 3.15, .6, .4), ('whoosh', 3.4, .6, .25),
       ('paper', 4.3, .4, .5), ('whoosh', 5.0, .5, .2), ('click', 6.05, .06, .6), ('pop', 6.12, .14, .45), ('type', 6.45, .9, .45),
       ('click', 7.75, .06, .6), ('type', 7.85, .5, .45), ('click', 8.8, .06, .6), ('ding', 8.85, .6, .4), ('pop', 9.9, .14, .5),
       ('whoosh', 10.6, .6, .3), ('t_chapter', 11.2, .6, .35)]
build('reel-panel', 'Zmieniasz ceny sam', 15.5, css, body, js, sfx, music=('bartmann-gameshow-brazz', 5, .26))
