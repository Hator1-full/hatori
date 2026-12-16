"""reel-linia, środek (HyperFrames): wnętrze telefonu między ujęciami z Blendera.
Start = pełny ekran z górą strony Połysk (taki sam jak ostatnia klatka ujęcia A), koniec = połączenie + powiadomienie
(tekstura ekranu w ujęciu B). Dźwięk całej rolki miksuje studio/tools/linia_reel.sh (tu muzyka wyciszona)."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from _base import build, cursor

S = 1080 / 390                     # px strony (szer. 390) -> px kadru
PRICE_Y, CALL = 1514 * S, (16 * S, 6275 * S, 201 * S, 48 * S)
CARD = (1272 * S, 1548 * S)        # karta „Mycie detailingowe · 199 zł”
OFF1 = (CARD[0] + CARD[1]) / 2 - 960  # karta na środku kadru
OFF2 = CALL[1] - 1150              # przewinięcie do przycisku telefonu
DUR = 8.7

css = f'''
#cam{{position:absolute;inset:0;transform-origin:540px 960px}}
#scr{{position:absolute;inset:0;overflow:hidden;background:#0F1217}}
#pg{{position:absolute;left:0;top:0;width:1080px;will-change:transform}}
#ring{{position:absolute;left:34px;top:{CARD[0] - OFF1}px;width:1012px;height:{CARD[1] - CARD[0]}px;border-radius:44px;box-shadow:0 0 0 6px #E8675F;opacity:0}}
#sheet{{position:absolute;left:0;right:0;bottom:0;height:820px;background:#111213;border-radius:56px 56px 0 0;color:#F7F7F5;text-align:center}}
#sheet .av{{width:220px;height:220px;border-radius:50%;margin:110px auto 40px;background:#1E2024;position:relative}}
#sheet .av i{{position:absolute;inset:0;border-radius:50%;box-shadow:0 0 0 6px #E8675F;opacity:0}}
#sheet .av b{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:96px;font-weight:600}}
#sheet h3{{font-size:66px;font-weight:600}}#sheet p{{font-size:42px;color:#A7A9AC;margin-top:18px}}
#nt{{position:absolute;left:40px;right:40px;top:70px;height:230px;border-radius:44px;background:#F7F7F5;color:#111213;
 box-shadow:0 30px 70px rgba(0,0,0,.35);display:flex;align-items:center;padding:0 44px;gap:34px}}
#nt .ic{{width:120px;height:120px;border-radius:30px;background:#111213;flex:none;display:flex;align-items:center;justify-content:center}}
#nt .ic i{{width:34px;height:34px;border-radius:50%;background:#E8675F}}
#nt b{{display:block;font-size:46px;font-weight:600}}#nt span{{font-size:38px;color:#56585B}}
'''
body = f'''<div id="cam"><div id="scr">
<img id="pg" src="assets/img/site-full.png">
<div id="ring"></div>
</div>
<div id="sheet"><div class="av"><i id="pulse"></i><b>P</b></div><h3>Połysk Detailing</h3><p>Łączenie…</p></div>
<div id="nt"><div class="ic"><i></i></div><div><b>Nowe zapytanie</b><span>Klient dzwoni ze strony · SUV</span></div></div>
{cursor(1)}
</div>'''
js = f'''
const pg='#pg', c='#cur1';
tl.set(pg,{{y:0}},0); tl.set('#sheet',{{y:900}},0); tl.set('#nt',{{y:-360}},0);
// kursor wjeżdża od dołu, scroll kółkiem w trzech skokach do cennika
tl.fromTo(c,{{opacity:0,x:760,y:1500}},{{opacity:1,x:690,y:1180,duration:.6,ease:'power3.out'}},.35);
[[.9,{OFF1 * .3}],[1.7,{OFF1 * .65}],[2.5,{OFF1}]].forEach(([t,y])=>tl.to(pg,{{y:-y,duration:.62,ease:'power2.inOut'}},t));
// "widzi cenę": najazd na cenę, czerwona obwódka, kursor na cenie
tl.to('#cam',{{scale:1.12,y:-20,duration:.8,ease:'power3.inOut'}},4.15);
tl.fromTo('#ring',{{opacity:0,scale:1.08}},{{opacity:1,scale:1,duration:.35,ease:'back.out(2)'}},4.4);
mv(c,215,1235,4.15,.7);
// "klika": odjazd i szybki scroll do telefonu
tl.to('#ring',{{opacity:0,duration:.2}},4.95);
tl.to('#cam',{{scale:1,y:0,duration:.55,ease:'power3.inOut'}},4.95);
tl.to(pg,{{y:-{OFF2},duration:.7,ease:'expo.inOut'}},5.0);
tl.fromTo(pg,{{filter:'blur(0px)'}},{{filter:'blur(6px)',duration:.3,yoyo:true,repeat:1,ease:'power1.in'}},5.05);
mv(c,{CALL[0] + 260},{1150 + CALL[3] / 2},5.15,.55);
clk(c,'#rip1',5.75);
// połączenie: arkusz wyjeżdża z dołu, pulsowanie
tl.to('#sheet',{{y:0,duration:.6,ease:'expo.out'}},5.85);
tl.to(c,{{opacity:0,duration:.2}},5.9);
[6.4,7.2,8.0].forEach(t=>tl.fromTo('#pulse',{{opacity:.9,scale:1}},{{opacity:0,scale:1.6,duration:.75,ease:'expo.out',immediateRender:false}},t));
// "nowe zapytanie": powiadomienie z góry, lekki obrót kamery w 3D
tl.to('#nt',{{y:0,duration:.6,ease:'back.out(1.4)'}},6.9);
tl.to('#cam',{{rotationX:6,rotationY:-5,scale:.97,duration:1.4,ease:'sine.inOut',transformPerspective:2400}},6.9);
tl.to('#cam',{{rotationX:0,rotationY:0,scale:1,duration:.5,ease:'sine.inOut'}},8.15);
'''
build('reel-linia-mid', 'reel-linia (środek)', DUR, css, body, js, sfx=(),
      music=('lardon-robotic-faith', 0, 0), imgs=('studio/video/hf/assets-linia/site-full.png',))
