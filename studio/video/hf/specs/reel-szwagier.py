import sys; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from pathlib import Path
from _base import build
chat = (Path(__file__).parent / 'chat.css').read_text()
css = chat + r'''
#hk1{top:120px;font-size:76px;font-weight:600;letter-spacing:-.02em}
#hk2{top:222px;font-size:104px;font-weight:700;letter-spacing:-.03em;color:#E8675F}
#ch{position:absolute;left:0;top:0;width:608px;height:2000px}
.pl{position:absolute;left:0;width:608px;text-align:center}
.pl span{display:inline-block;background:rgba(17,18,19,.08);color:#45474A;font-size:24px;font-weight:600;padding:8px 20px;border-radius:20px}
.ow{background:#C2362F;color:#F7F7F5}
.bb span{display:none}
#lk{position:absolute;left:30px;width:450px;border-radius:30px;border-bottom-left-radius:8px;overflow:hidden;background:#FFFFFF;transform-origin:0 100%;box-shadow:0 2px 6px rgba(17,18,19,.06)}
#lk .pv{height:150px;background:#D9D9D5;display:flex;align-items:center;justify-content:center;font-size:28px;color:#56585B}
#lk b{display:block;font-size:32px;padding:18px 26px 4px}#lk span{display:block;font-size:24px;padding:0 26px 20px;color:#56585B}
#pg{position:absolute;left:0;top:0;width:608px;height:1218px;background:#FFFF66;z-index:5;color:#1A1AFF;text-align:center;overflow:hidden}
#pg .t{font-size:74px;font-weight:700;margin-top:200px;color:#FF1493;font-family:'Jost';font-style:italic}
#pg .u{font-size:36px;margin-top:40px;text-decoration:underline}
#pg .im{width:300px;height:220px;margin:50px auto 0;background:#FFFFFF;box-shadow:inset 0 0 0 4px #888;display:flex;align-items:center;justify-content:center;font-size:30px;color:#888}
#pg .lo{font-size:28px;margin:44px 50px 0;color:#333;line-height:1.4}
#pg .cn{position:absolute;left:0;bottom:90px;width:608px;font-size:30px;color:#000}
#f1{top:720px;font-size:96px;font-weight:700;letter-spacing:-.03em}
#f2{top:830px;font-size:96px;font-weight:700;letter-spacing:-.03em;color:#E8675F}
#f3{top:1010px;font-size:54px;color:#C9CACB}
#f4{top:1440px;font-size:48px;font-weight:600}
'''
def bub(i, side, y, txt):
    return f'<div class="bb {side}" id="m{i}" style="top:{y}px;opacity:0"><div class="dt" id="d{i}"><i></i><i></i><i></i></div><span id="t{i}">{txt}</span></div>'
pills = [(1, 180, 'Tydzień 1'), (2, 390, 'Tydzień 3'), (3, 760, 'Tydzień 7'), (4, 1180, 'Tydzień 12')]
ch = ''.join(f'<div class="pl" id="w{i}" style="top:{y}px;opacity:0"><span>{t}</span></div>' for i, y, t in pills)
ch += bub(1, 'cl', 240, 'Jutro siadam do tego, spokojnie.')
ch += bub(2, 'ow', 450, 'No i&nbsp;jak tam strona?')
ch += bub(3, 'cl', 580, 'Kupiłem nowy laptop, teraz pójdzie.')
ch += '<div id="lk" style="top:820px;opacity:0"><div class="pv">podgląd niedostępny</div><b>Gotowe, zobacz!</b><span>mojafirma.darmowy-hosting.pl</span></div>'
ch += bub(5, 'cl', 1240, 'Słuchaj, a&nbsp;za hosting płacisz Ty, nie?')
body = f'''
<div class="dark">
 <div class="L" id="hk1">„Szwagier zrobi taniej.”</div>
 <div class="L" id="hk2">3 miesiące później:</div>
 <div id="wrap"><div id="ph"><div id="scr">
  <div id="hd"><div class="av">S</div><b>Szwagier</b><span id="on">online</span></div>
  <div id="ch">{ch}</div>
  <div id="pg"><div class="t">Witamy!!!</div><div class="u">Strona w&nbsp;budowie</div><div class="im">obrazek.jpg</div>
   <div class="lo">Lorem ipsum dolor sit amet, tu będzie cennik. Zapraszamy wkrótce!</div><div class="cn">Odwiedziny: 3</div></div>
  <i id="tp"></i>
 </div></div></div>
 <div class="L" id="f1" style="opacity:0">Strona za darmo</div>
 <div class="L" id="f2" style="opacity:0">kosztuje najwięcej.</div>
 <div class="L" id="f3" style="opacity:0">U&nbsp;nas: do tygodnia, od 499&nbsp;zł.</div>
 <div class="L" id="f4" style="opacity:0">Wyślij to komuś, kto czeka na szwagra.</div>
 <img id="lg" src="assets/szkico-lockup-light.svg" alt="">
</div>
'''
js = r'''
const dots=(s,t,d)=>tl.fromTo(s+' i',{y:0},{y:-10,duration:.18,yoyo:true,repeat:Math.max(1,Math.round(d/.36)*2-1),stagger:.08,ease:'sine.inOut'},t);
const tap=(x,y,t)=>{tl.set('#tp',{x,y},t);tl.fromTo('#tp',{opacity:.95,scale:.6},{opacity:0,scale:1.15,duration:.4,ease:'expo.out',immediateRender:false},t)};
const pill=(i,t)=>tl.fromTo('#w'+i,{opacity:0,y:16},{opacity:1,y:0,duration:.35,ease:'expo.out'},t);
const msg=(i,t,d)=>{tl.fromTo('#m'+i,{opacity:0,scale:0},{opacity:1,scale:1,duration:.28,ease:'back.out(2)'},t);
 if(d){dots('#d'+i,t+.05,d);tl.set('#d'+i,{display:'none'},t+d);tl.set('#t'+i,{display:'inline'},t+d);
 tl.fromTo('#m'+i,{scale:.94},{scale:1,duration:.25,ease:'back.out(2)',immediateRender:false},t+d)}
 else{tl.set('#d'+i,{display:'none'},t);tl.set('#t'+i,{display:'inline'},t)}};
tl.fromTo('#ph',{rotationY:22,rotationX:10},{rotationY:6,rotationX:4,duration:4,ease:'sine.inOut'},0);
pill(1,.3);msg(1,.5,.7);
pill(2,1.7);msg(2,1.95,0);msg(3,2.55,.6);
tl.to('#ch',{y:-380,duration:.6,ease:'power3.inOut'},3.55);
pill(3,4.0);
tl.fromTo('#lk',{opacity:0,scale:.5},{opacity:1,scale:1,duration:.4,ease:'back.out(1.8)'},4.3);
tl.to('#ph',{scale:1.15,y:-30,rotationY:-4,duration:.8,ease:'power3.inOut'},4.6);
tap(250,560,5.35);
tl.fromTo('#pg',{x:620},{x:0,duration:.5,ease:'expo.inOut'},5.45);
tl.fromTo('#pg .t',{rotation:-8},{rotation:8,duration:.4,yoyo:true,repeat:5,ease:'sine.inOut'},5.9);
tl.to('#pg',{x:620,duration:.5,ease:'expo.inOut'},7.85);
tl.to('#ph',{scale:1,y:0,rotationY:4,duration:.7,ease:'power3.inOut'},7.9);
tl.to('#ch',{y:-820,duration:.6,ease:'power3.inOut'},8.3);
pill(4,8.7);msg(5,8.95,.6);
tl.to('#ph',{rotationZ:-4,scale:1.06,duration:.3,ease:'back.out(3)'},9.55);
['#hk1','#hk2'].forEach((s,i)=>bOut(s,10.3+i*.05,{y:-60}));
tl.to('#ph',{rotationY:-40,x:-420,scale:.7,opacity:0,filter:'blur(8px)',duration:.7,ease:'expo.in'},10.3);
fIn('#f1',10.9);fIn('#f2',11.15);
tl.fromTo('#f3',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},12.0);
bIn('#f4',12.9);bIn('#lg',13.2,{y:20});
'''
sfx = [('pop', .5, .14, .4), ('pop', 1.2, .14, .45), ('pop', 1.95, .14, .45), ('pop', 3.15, .14, .45), ('whoosh', 3.55, .5, .2),
       ('pop', 4.3, .14, .5), ('click', 5.35, .06, .6), ('boing', 5.6, .6, .4), ('whoosh', 7.85, .5, .2), ('pop', 9.55, .14, .5),
       ('t_rewind', 9.55, .8, .5), ('whoosh', 10.3, .6, .3), ('t_impact', 11.15, .8, .35)]
build('reel-szwagier', 'Szwagier zrobi taniej', 15, css, body, js, sfx, music=('komiku-car-chasing', 5, .28))
