"""reel-linia, środek (HyperFrames): wnętrze telefonu między ujęciami z Blendera.
Oktan (wynajem aut, projekt koncepcyjny): przewijanie do floty -> Huracán -> rezerwacja: kalendarz 20–22 -> „Wyślij”
-> potwierdzenie -> powiadomienie „Nowa rezerwacja” u właściciela. Start = góra strony (= ostatnia klatka ujęcia A),
koniec = tekstura ekranu w ujęciu B. Dźwięk całej rolki miksuje studio/tools/linia_reel.sh (tu muzyka wyciszona)."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from _base import build, cursor

S = 1080 / 390
OFFH = round(1236 * S - 960)                 # karty floty na środku
CARD = (200 * S, 1008 * S - OFFH, 174 * S, 223 * S)   # Huracán na ekranie
CX, CY = CARD[0] + CARD[2] / 2, CARD[1] + CARD[3] / 2
RO = 1200                                    # rez*.png wycięte od 1200 px
OFFR = round(1014 * S - RO - 960)            # kalendarz na środku
D20 = (337.5 * S, 1072.5 * S - RO - OFFR)
D22 = (100.5 * S, 1120.5 * S - RO - OFFR)
OFFR2 = round(2833 * S - RO - 1150)          # przycisk „Wyślij”
DUR = 8.7

css = f'''
#cam{{position:absolute;inset:0;transform-origin:540px 960px}}
#scr{{position:absolute;inset:0;overflow:hidden;background:#111213}}
#home,#rez{{position:absolute;left:0;top:0;width:1080px;will-change:transform}}
#rez img{{position:absolute;left:0;top:0;width:1080px}}
#done{{position:absolute;left:0;top:0;width:1080px;opacity:0}}
#ring{{position:absolute;left:{CARD[0] - 10}px;top:{CARD[1] - 10}px;width:{CARD[2] + 20}px;height:{CARD[3] + 20}px;border-radius:40px;box-shadow:0 0 0 6px #E8675F;opacity:0}}
#nt{{position:absolute;left:40px;right:40px;top:70px;height:240px;border-radius:44px;background:#F7F7F5;color:#111213;
 box-shadow:0 30px 70px rgba(0,0,0,.45);display:flex;align-items:center;padding:0 44px;gap:34px}}
#nt .ic{{width:124px;height:124px;border-radius:30px;background:#111213;flex:none;display:flex;align-items:center;justify-content:center}}
#nt .ic i{{width:34px;height:34px;border-radius:50%;background:#E8675F}}
#nt b{{display:block;font-size:48px;font-weight:600}}#nt span{{font-size:38px;color:#56585B}}
'''
body = f'''<div id="cam"><div id="scr">
<img id="home" src="assets/img/site-home.png">
<div id="ring"></div>
<div id="rez"><img src="assets/img/rez0.png"><img id="r1" src="assets/img/rez1.png"><img id="r2" src="assets/img/rez2.png"></div>
<img id="done" src="assets/img/done.png">
</div>
<div id="nt"><div class="ic"><i></i></div><div><b>Nowa rezerwacja</b><span>Huracán EVO · 20–22 grudnia · 6&nbsp;680&nbsp;zł</span></div></div>
{cursor(1)}
</div>'''
js = f'''
const c='#cur1';
tl.set('#home',{{y:0}},0); tl.set('#rez',{{x:1080,y:-{OFFR}}},0); tl.set(['#r1','#r2'],{{opacity:0}},0); tl.set('#nt',{{y:-380}},0);
// kursor wjeżdża, kółkiem w dół do floty
tl.fromTo(c,{{opacity:0,x:760,y:1500}},{{opacity:1,x:700,y:1260,duration:.6,ease:'power3.out'}},.35);
[[.8,{OFFH * .35}],[1.6,{OFFH * .7}],[2.4,{OFFH}]].forEach(([t,y])=>tl.to('#home',{{y:-y,duration:.62,ease:'power2.inOut'}},t));
// „wybiera auto”: najazd na Huracána, czerwona obwódka, klik
mv(c,{CX + 40},{CY + 60},2.9,.75);
tl.to('#cam',{{scale:1.1,transformOrigin:'{CX}px {CY}px',duration:.9,ease:'power3.inOut'}},3.0);
tl.fromTo('#ring',{{opacity:0,scale:1.08}},{{opacity:1,scale:1,duration:.35,ease:'back.out(2)'}},3.35);
clk(c,'#rip1',4.42);
// przejście na stronę rezerwacji (wjazd z prawej)
tl.to('#ring',{{opacity:0,duration:.15}},4.55);
tl.to('#cam',{{scale:1,duration:.55,ease:'power3.inOut'}},4.6);
tl.to('#home',{{x:-320,opacity:.4,duration:.55,ease:'expo.inOut'}},4.6);
tl.to('#rez',{{x:0,duration:.55,ease:'expo.inOut'}},4.6);
// „termin”: 20 i 22 grudnia
mv(c,{D20[0] + 20},{D20[1] + 30},4.95,.35); clk(c,'#rip1',5.3); tl.set('#r1',{{opacity:1}},5.36);
mv(c,{D22[0] + 20},{D22[1] + 30},5.42,.3);  clk(c,'#rip1',5.72); tl.set('#r2',{{opacity:1}},5.78);
// „i rezerwuje”: szybki scroll do przycisku, klik, potwierdzenie
tl.to('#rez',{{y:-{OFFR2},duration:.55,ease:'expo.inOut'}},5.88);
tl.fromTo('#rez',{{filter:'blur(0px)'}},{{filter:'blur(6px)',duration:.25,yoyo:true,repeat:1,ease:'power1.in'}},5.92);
mv(c,560,1185,5.98,.45); clk(c,'#rip1',6.42);
tl.fromTo('#done',{{opacity:0,scale:1.04}},{{opacity:1,scale:1,duration:.35,ease:'expo.out'}},6.55);
tl.to(c,{{opacity:0,duration:.2}},6.65);
// „nową rezerwację”: powiadomienie u właściciela, lekki obrót kamery w 3D
tl.to('#nt',{{y:0,duration:.6,ease:'back.out(1.4)'}},6.95);
tl.to('#cam',{{rotationX:6,rotationY:-5,scale:.97,transformOrigin:'540px 960px',duration:1.3,ease:'sine.inOut',transformPerspective:2400}},6.95);
tl.to('#cam',{{rotationX:0,rotationY:0,scale:1,duration:.45,ease:'sine.inOut'}},8.2);
'''
A = 'studio/video/hf/assets-linia/'
build('reel-linia-mid', 'reel-linia (środek)', DUR, css, body, js, sfx=(),
      music=('lardon-robotic-faith', 0, 0), imgs=tuple(A + f for f in ('site-home.png', 'rez0.png', 'rez1.png', 'rez2.png', 'done.png')))
