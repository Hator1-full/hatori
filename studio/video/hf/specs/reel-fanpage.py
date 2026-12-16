import sys; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build
css = r'''
#hk1{top:120px;font-size:78px;font-weight:600;letter-spacing:-.02em}
#hk2{top:212px;font-size:78px;font-weight:600;letter-spacing:-.02em}
#hk3{top:300px;font-size:96px;font-weight:700;letter-spacing:-.03em;color:#E8675F}
#wrap{position:absolute;inset:0;perspective:2000px;perspective-origin:50% 55%}
#ph{position:absolute;left:220px;top:470px;width:640px;height:1250px;border-radius:72px;background:#0E0F10;box-shadow:0 0 0 2px rgba(247,247,245,.14),0 60px 140px rgba(0,0,0,.55)}
#scr{position:absolute;left:16px;top:16px;width:608px;height:1218px;border-radius:58px;overflow:hidden;background:#EFEFEC;color:#111213}
#hd{position:absolute;left:0;top:0;width:608px;height:150px;background:#FFFFFF;box-shadow:0 1px 0 rgba(17,18,19,.08);padding:62px 0 0 40px;z-index:3}
#hd .av{position:absolute;left:36px;top:58px;width:68px;height:68px;border-radius:50%;background:#2A2C2F;color:#F7F7F5;font-size:32px;font-weight:600;line-height:68px;text-align:center}
#hd b{position:absolute;left:124px;top:60px;font-size:34px;font-weight:600}#hd span{position:absolute;left:124px;top:100px;font-size:24px;color:#56585B}
.bb{position:absolute;font-size:34px;line-height:1.3;padding:24px 28px;border-radius:30px;max-width:470px;transform-origin:0 100%}
.cl{left:30px;background:#FFFFFF;border-bottom-left-radius:8px;box-shadow:0 2px 6px rgba(17,18,19,.06)}
.ow{right:30px;border-bottom-right-radius:8px;transform-origin:100% 100%}
.dt{display:flex;gap:10px;padding:8px 4px}.dt i{width:16px;height:16px;border-radius:50%;background:#A4A7AA;display:block}
#b1{top:190px}#b3{top:800px}
#d2{right:30px;top:440px;background:#C2362F}#d2 i{background:rgba(247,247,245,.8)}
#lk{position:absolute;right:30px;top:440px;width:440px;border-radius:30px;border-bottom-right-radius:8px;overflow:hidden;background:#C2362F;color:#F7F7F5;transform-origin:100% 100%;opacity:0}
#lk .pv{height:170px;background:#A92F29;display:flex;align-items:center;justify-content:center;font-size:30px;color:rgba(247,247,245,.75)}
#lk b{display:block;font-size:32px;padding:20px 26px 4px}#lk span{display:block;font-size:26px;padding:0 26px 22px;color:rgba(247,247,245,.8)}
#pg{position:absolute;left:0;top:0;width:608px;height:1218px;background:#FFFFFF;z-index:5}
#pgc{position:absolute;inset:0;filter:blur(7px)}
#pgc i{position:absolute;display:block;background:#D5D5D1;border-radius:6px}
#md{position:absolute;left:0;top:640px;width:608px;height:578px;background:#FFFFFF;border-radius:36px 36px 0 0;box-shadow:0 -20px 60px rgba(17,18,19,.25);padding:70px 44px 0;z-index:6}
#md .x{position:absolute;right:34px;top:30px;width:60px;height:60px;border-radius:50%;background:#E6E6E3}
#md .x:before,#md .x:after{content:"";position:absolute;left:28px;top:15px;width:4px;height:30px;background:#56585B;border-radius:2px;transform:rotate(45deg)}#md .x:after{transform:rotate(-45deg)}
#md h4{font-size:42px;font-weight:600;line-height:1.15}#md p{font-size:28px;color:#56585B;margin-top:14px}
#md .b{height:96px;border-radius:14px;margin-top:30px;font-size:32px;font-weight:600;line-height:96px;text-align:center}
#md .b1{background:#111213;color:#F7F7F5}#md .b2{background:#E6E6E3;color:#111213;margin-top:18px}
#tp{position:absolute;left:0;top:0;width:90px;height:90px;margin:-45px 0 0 -45px;border-radius:50%;background:rgba(17,18,19,.22);box-shadow:0 0 0 3px rgba(255,255,255,.9);opacity:0;z-index:9}
#f1{top:760px;font-size:92px;font-weight:600;letter-spacing:-.02em}
#f2{top:880px;font-size:66px;font-weight:600;color:#E8675F}
#f3{top:1060px;font-size:50px;color:#C9CACB}
#f4{top:1460px;font-size:50px;font-weight:600}
#lg{position:absolute;left:420px;top:1600px;width:240px;height:62px;opacity:0}
'''
blocks = ''.join(f'<i style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></i>' for x, y, w, h in [(0,0,608,300),(40,330,140,140),(200,350,300,40),(200,410,200,30),(40,520,528,30),(40,570,460,30),(40,640,528,260),(40,930,400,30)])
body = f'''
<div class="dark">
 <div class="L" id="hk1">Klient pyta o&nbsp;stronę,</div>
 <div class="L" id="hk2">a&nbsp;Ty wysyłasz link</div>
 <div class="L" id="hk3">do Facebooka.</div>
 <div id="wrap"><div id="ph"><div id="scr">
  <div id="hd"><div class="av">K</div><b>Klient</b><span>online</span></div>
  <div class="bb cl" id="b1"><div class="dt" id="d1"><i></i><i></i><i></i></div><span id="t1"></span></div>
  <div class="bb ow" id="d2" style="opacity:0"><div class="dt"><i></i><i></i><i></i></div></div>
  <div id="lk"><div class="pv">Profil firmy</div><b>Zobacz nasz profil</b><span>fb.com/twojafirma</span></div>
  <div class="bb cl" id="b3" style="opacity:0"><div class="dt" id="d3"><i></i><i></i><i></i></div><span id="t3"></span></div>
  <div id="pg"><div id="pgc">{blocks}</div>
   <div id="md"><i class="x"></i><h4>Zobacz więcej po zalogowaniu</h4><p>Zaloguj się albo załóż konto.</p><div class="b b1">Zaloguj się</div><div class="b b2">Utwórz nowe konto</div></div>
  </div>
  <i id="tp"></i>
 </div></div></div>
 <div class="L" id="f1"><span class="w" id="f1a" style="opacity:0">Klient</span><span class="w" id="f1b" style="opacity:0">nie</span><span class="w" id="f1c" style="opacity:0">ma</span><span class="w" id="f1d" style="opacity:0">konta.</span></div>
 <div class="L" id="f2" style="opacity:0">I&nbsp;nie założy go dla Ciebie.</div>
 <div class="L" id="f3" style="opacity:0">Strona z&nbsp;cenami otwiera się każdemu.</div>
 <div class="L" id="f4" style="opacity:0">Wyślij to komuś, kto ma tylko fanpage.</div>
 <img id="lg" src="assets/szkico-lockup-light.svg" alt="">
</div>
'''
js = r'''
const dots=(s,t,d)=>tl.fromTo(s+' i',{y:0},{y:-10,duration:.18,yoyo:true,repeat:Math.max(1,Math.round(d/.36)*2-1),stagger:.08,ease:'sine.inOut'},t);
const tap=(x,y,t)=>{tl.set('#tp',{x,y},t);tl.fromTo('#tp',{opacity:.95,scale:.6},{opacity:0,scale:1.15,duration:.4,ease:'expo.out',immediateRender:false},t)};
/* telefon w 3D, kamera powoli obiega */
tl.fromTo('#ph',{rotationY:-24,rotationX:10},{rotationY:-8,rotationX:4,duration:3.4,ease:'sine.inOut'},0);
/* klient pisze */
tl.fromTo('#b1',{scale:0},{scale:1,duration:.3,ease:'back.out(2)'},.35);dots('#d1',.45,.7);
tl.set('#d1',{display:'none'},1.15);typeIn(document.getElementById('t1'),'Dzień dobry, macie stronę? Chcę zobaczyć ceny.',1.15,38);
/* odpowiedź: link do profilu */
tl.fromTo('#d2',{opacity:0,scale:0},{opacity:1,scale:1,duration:.25,ease:'back.out(2)'},2.55);dots('#d2',2.6,.5);
tl.to('#d2',{opacity:0,duration:.1},3.1);
tl.fromTo('#lk',{opacity:0,scale:.5},{opacity:1,scale:1,duration:.4,ease:'back.out(1.8)'},3.12);
/* kamera najeżdża, klient klika */
tl.to('#ph',{scale:1.18,y:-40,rotationY:-3,duration:.8,ease:'power3.inOut'},3.5);
tap(370,560,4.05);
tl.fromTo('#pg',{x:620},{x:0,duration:.5,ease:'expo.inOut'},4.2);
tl.fromTo('#md',{y:600},{y:0,duration:.55,ease:'expo.out'},4.6);
/* zamyka okno, okno wraca */
tap(540,700,5.25);
tl.to('#md',{y:600,duration:.35,ease:'power3.in'},5.3);
tl.fromTo('#pgc',{y:0},{y:-160,duration:.4,ease:'power2.out'},5.7);
tl.to('#md',{y:0,duration:.5,ease:'back.out(1.6)'},6.1);
tap(540,700,6.6);
tl.to('#md',{y:600,duration:.25,ease:'power3.in'},6.62);
tl.to('#md',{y:0,duration:.4,ease:'back.out(2)'},6.92);
/* wraca do czatu i rezygnuje */
tl.to('#pg',{x:620,duration:.5,ease:'expo.inOut'},7.4);
tl.fromTo('#b3',{opacity:0,scale:0},{opacity:1,scale:1,duration:.3,ease:'back.out(2)'},7.75);dots('#d3',7.8,.4);
tl.set('#d3',{display:'none'},8.2);typeIn(document.getElementById('t3'),'Dobra, poszukam gdzie indziej.',8.2,34);
/* stop: puenta */
['#hk1','#hk2','#hk3'].forEach((s,i)=>bOut(s,9.25+i*.04,{y:-60}));
tl.to('#ph',{rotationY:38,x:420,scale:.7,opacity:0,filter:'blur(8px)',duration:.7,ease:'expo.in'},9.2);
['#f1a','#f1b','#f1c','#f1d'].forEach((s,i)=>fIn(s,9.75+i*.1));
tl.fromTo('#f2',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},10.4);
tl.fromTo('#f3',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},11.3);
bIn('#f4',12.3);bIn('#lg',12.6,{y:20});
'''
sfx = [('pop', .35, .14, .35), ('type', 1.15, 1.25, .45), ('pop', 2.4, .14, .5), ('pop', 3.12, .14, .5), ('click', 4.05, .06, .6), ('whoosh', 4.2, .5, .25),
       ('click', 5.25, .06, .6), ('boing', 6.1, .6, .35), ('click', 6.6, .06, .6), ('boing', 6.92, .6, .35), ('whoosh', 7.4, .5, .25),
       ('type', 8.2, .9, .45), ('pop', 9.1, .14, .5), ('t_rewind', 9.2, .8, .45)]
build('reel-fanpage', 'Link do Facebooka zamiast strony', 14.5, css, body, js, sfx, music=('komiku', 30, .28))
