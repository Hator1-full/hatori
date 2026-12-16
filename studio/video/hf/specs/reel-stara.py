import sys; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from pathlib import Path
from _base import build
chat = (Path(__file__).parent / 'chat.css').read_text()
css = chat + r'''
#hk1{top:120px;font-size:84px;font-weight:600;letter-spacing:-.02em}
#hk2{top:222px;font-size:96px;font-weight:700;letter-spacing:-.03em;color:#E8675F}
#scr{background:#FFFFFF}
.app{position:absolute;inset:0;overflow:hidden;border-radius:58px}
#ub{position:absolute;left:0;top:0;width:608px;height:120px;background:#F1F1EE;z-index:4;padding:66px 30px 0}
#ub span{display:block;height:42px;border-radius:21px;background:#E2E2DE;font-size:22px;line-height:42px;padding-left:24px;color:#56585B}
#old{position:absolute;left:0;top:120px;width:1216px;height:2400px;transform-origin:0 0;background:#E9EEF5;color:#1A2B4A}
#old .hb{height:150px;background:#1F4E9A;color:#FFF;font-size:54px;font-weight:700;padding:44px 40px;font-style:italic}
#old .nv{height:70px;background:#D8E1EE;display:flex;gap:44px;padding:0 40px;align-items:center;font-size:26px;color:#1A3E8C;text-decoration:underline}
#old .c{display:flex;gap:40px;padding:40px}
#old .ol{width:300px;background:#FFF;height:700px;padding:24px;font-size:22px;line-height:1.6}
#old .or{flex:1;background:#FFF;padding:30px;font-size:24px;line-height:1.6}
#old .or h3{font-size:36px;margin-bottom:16px}
#old .im{height:300px;background:#C4CCD8;margin:20px 0;display:flex;align-items:center;justify-content:center;color:#6A7488}
#old .ft{padding:20px 40px;font-size:20px;color:#55627A}
#cp{color:#1A3E8C}
#pdf{position:absolute;left:24px;right:24px;bottom:40px;height:150px;background:#2A2C2F;color:#F7F7F5;border-radius:18px;padding:28px 30px;font-size:26px;z-index:6;opacity:0}
#pdf .bar{margin-top:22px;height:10px;border-radius:5px;background:rgba(247,247,245,.2);overflow:hidden}#pdf .bar i{display:block;height:10px;width:0;background:#F7F7F5}
#pdf .er{position:absolute;left:30px;top:28px;color:#E8675F;font-weight:600;opacity:0}
#gal{position:absolute;inset:0;background:#E9EEF5;z-index:5;padding:170px 30px 0;color:#1A2B4A;font-size:40px;font-weight:700;opacity:0}
#gal i{display:inline-block;width:170px;height:130px;background:#C4CCD8;margin:24px 14px 0 0}
.tch{position:absolute;left:0;top:0;width:70px;height:70px;margin:-35px 0 0 -35px;border-radius:50%;background:rgba(17,18,19,.25);box-shadow:0 0 0 3px rgba(255,255,255,.9);opacity:0;z-index:9}
#app2{background:#111213;color:#F7F7F5}
#app2 .h{padding:120px 40px 0;font-size:52px;font-weight:700;line-height:1.1}
#app2 .s{padding:20px 40px 0;font-size:28px;color:#C9CACB;line-height:1.35}
#app2 .k{position:absolute;left:40px;right:40px;top:560px;height:120px;border-radius:4px;background:#C2362F;font-size:40px;font-weight:600;text-align:center;line-height:120px}
#app2 .k2{position:absolute;left:40px;right:40px;top:710px;height:110px;border-radius:4px;box-shadow:inset 0 0 0 1px rgba(247,247,245,.3);font-size:32px;text-align:center;line-height:110px}
#app2 .pk{position:absolute;left:40px;bottom:60px;font-size:22px;color:#9A9C9F}
#call{position:absolute;inset:0;background:#1C1D1F;color:#F7F7F5;text-align:center;z-index:7;opacity:0}
#call .av{width:180px;height:180px;border-radius:50%;background:#C2362F;margin:260px auto 0;font-size:80px;font-weight:600;line-height:180px}
#call b{display:block;font-size:46px;margin-top:40px}#call span{display:block;font-size:30px;color:#C9CACB;margin-top:14px}
#f1{top:740px;font-size:100px;font-weight:700;letter-spacing:-.03em}
#f2{top:860px;font-size:100px;font-weight:700;letter-spacing:-.03em;color:#E8675F}
#f3{top:1040px;font-size:50px;color:#C9CACB}
#f4{top:1440px;font-size:48px;font-weight:600}
'''
lo = 'Firma Usługowa działa na rynku od wielu lat. Zapraszamy do zapoznania się z&nbsp;naszą ofertą. Szczegółowe informacje znajdą Państwo w&nbsp;zakładce cennik. ' * 2
body = f'''
<div class="dark">
 <div class="L" id="hk1">Twoja strona z&nbsp;2012</div>
 <div class="L" id="hk2">na telefonie klienta:</div>
 <div id="wrap"><div id="ph"><div id="scr">
  <div class="app" id="app1">
   <div id="old"><div class="hb">FIRMA USŁUGOWA — Witamy na naszej stronie!</div>
    <div class="nv"><span>Strona główna</span><span>O&nbsp;nas</span><span id="gl">Galeria</span><span id="cp">Cennik (PDF)</span><span>Kontakt</span></div>
    <div class="c"><div class="ol">Aktualności<br><br>01.03.2013 Nowa galeria zdjęć!<br><br>12.11.2012 Zapraszamy</div>
     <div class="or"><h3>O&nbsp;firmie</h3>{lo}<div class="im">zdjecie1.jpg</div>{lo}</div></div>
    <div class="ft">Tel. 61 000 00 00 · Odwiedzin: 1043 · Strona zoptymalizowana dla rozdzielczości 1024×768</div></div>
   <div id="ub"><span>www.twojafirma.pl</span></div>
   <div id="pdf"><span id="pt">cennik_2014.pdf · Pobieranie…</span><span class="er" id="pe">Nie można otworzyć pliku</span><div class="bar"><i id="pb"></i></div></div>
   <div id="gal">Galeria (2011)<br><i></i><i></i><i></i><i></i><i></i><i></i></div>
  </div>
  <div class="app" id="app2" style="opacity:0"><div class="h">Połysk Detailing</div><div class="s">Mycie, korekta lakieru, powłoki. Ceny na stronie, termin od ręki.</div>
   <div class="k" id="zd">Zadzwoń</div><div class="k2">Zobacz cennik</div><div class="pk">Projekt koncepcyjny Szkico</div>
   <div id="call"><div class="av">P</div><b>Połysk Detailing</b><span>Łączenie…</span></div></div>
  <i class="tch" id="ta"></i><i class="tch" id="tb"></i>
 </div></div></div>
 <div class="L" id="f1" style="opacity:0">Klient zadzwonił.</div>
 <div class="L" id="f2" style="opacity:0">Do konkurencji.</div>
 <div class="L" id="f3" style="opacity:0">Strona, która działa na telefonie: od 499&nbsp;zł.</div>
 <div class="L" id="f4" style="opacity:0">Wyślij komuś, kto ma stronę z&nbsp;2012.</div>
 <img id="lg" src="assets/szkico-lockup-light.svg" alt="">
</div>
'''
js = r'''
const tap=(s,x,y,t)=>{tl.set(s,{x,y},t);tl.fromTo(s,{opacity:.95,scale:.6},{opacity:0,scale:1.2,duration:.4,ease:'expo.out',immediateRender:false},t)};
const z=(sc,x,y,t,d)=>tl.to('#old',{scale:sc,x,y,duration:d,ease:'power3.inOut'},t);
tl.set('#old',{scale:.5,x:0,y:0},0);
tl.fromTo('#ph',{rotationY:22,rotationX:10},{rotationY:6,rotationX:4,duration:4,ease:'sine.inOut'},0);
/* pinch: dwa palce rozjeżdżają się, strona rośnie */
tl.set('#ta',{x:250,y:520,opacity:.9},1.0);tl.set('#tb',{x:350,y:600,opacity:.9},1.0);
tl.to('#ta',{x:170,y:450,duration:.8,ease:'power2.inOut'},1.1);tl.to('#tb',{x:450,y:690,duration:.8,ease:'power2.inOut'},1.1);
z(1.3,-560,-40,1.1,.8);
tl.to(['#ta','#tb'],{opacity:0,duration:.15},1.95);tl.set(['#ta','#tb'],{opacity:0},2.12);
/* przesuwa palcem, szuka cennika */
tl.set('#ta',{x:420,y:700,opacity:.9},2.2);tl.to('#ta',{x:300,y:760,duration:.6,ease:'power2.inOut'},2.25);
z(1.3,-420,-60,2.25,.6);tl.to('#ta',{opacity:0,duration:.15},2.85);
/* tap w Cennik (PDF): pobieranie stoi i błąd */
tap('#ta',330,240,3.15);
tl.fromTo('#pdf',{opacity:0,y:60},{opacity:1,y:0,duration:.4,ease:'expo.out'},3.25);
tl.to('#pb',{width:'31%',duration:.8,ease:'power2.out'},3.4);
tl.to('#pt',{opacity:0,duration:.15},4.85);tl.to('#pe',{opacity:1,duration:.15},4.9);
tl.to('#pdf',{opacity:0,y:60,duration:.25,ease:'power2.in'},5.6);tl.set('#pdf',{opacity:0},5.86);
/* oddala, celuje w malutki numer telefonu, trafia w Galerię */
z(.5,0,-200,5.6,.6);
tap('#ta',150,560,6.35);
tl.fromTo('#gal',{opacity:0,x:200},{opacity:1,x:0,duration:.4,ease:'expo.out'},6.45);
/* zmiana aplikacji: konkurencja */
tl.to('#app1',{scale:.82,x:-700,duration:.7,ease:'power3.inOut'},7.4);
tl.fromTo('#app2',{opacity:1,scale:.82,x:700},{opacity:1,scale:1,x:0,duration:.7,ease:'power3.inOut'},7.4);
tap('#tb',304,680,8.55);
tl.to('#zd',{scale:.95,duration:.08,yoyo:true,repeat:1},8.55);
tl.fromTo('#call',{opacity:0,scale:1.06},{opacity:1,scale:1,duration:.35,ease:'expo.out'},8.75);
tl.to('#call span',{opacity:.35,duration:.4,yoyo:true,repeat:3},9.1);
/* puenta */
['#hk1','#hk2'].forEach((s,i)=>bOut(s,10.0+i*.05,{y:-60}));
tl.to('#ph',{rotationY:-40,x:420,scale:.7,opacity:0,filter:'blur(8px)',duration:.7,ease:'expo.in'},10.0);
fIn('#f1',10.6);fIn('#f2',11.1);
tl.fromTo('#f3',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},11.9);
bIn('#f4',12.8);bIn('#lg',13.1,{y:20});
'''
sfx = [('whoosh', 1.0, .5, .2), ('whoosh', 2.15, .5, .15), ('click', 3.15, .06, .6), ('t_tick', 3.4, .3, .3), ('error', 4.9, .5, .4),
       ('click', 6.35, .06, .6), ('boing', 6.45, .6, .35), ('whoosh', 7.49, .5, .25), ('pop', 7.72, .14, .5), ('pop', 1.49, .14, .45), ('pop', 5.88, .14, .3), ('click', 8.55, .06, .6), ('es_ring', 8.75, 1.4, .4),
       ('whoosh', 9.95, .6, .3), ('t_impact', 11.1, .8, .35)]
build('reel-stara', 'Strona z 2012 na telefonie', 15, css, body, js, sfx, music=('bartmann-secret-agent-rock', 5, .24))
