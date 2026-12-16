import sys, random; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, cursor, HF
# «Na stronie: otwarte do 18:00» (ОХВАТ, 16.12.2026). Zupełnie inny świat niż poprzednie rolki: bez telefonu i czatu.
# Nocne miasto 3D z góry → kamera prowadzi klienta jak nawigacja (mapa obraca się na zakrętach) → zjazd do witryny →
# tabliczka na drzwiach obraca się na ZAMKNIĘTE, muzyka się urywa → tabliczka przelatuje w jasny świat i staje się
# tablicą godzin na stronie (split-flap) → kursor zmienia 18 → 17. Muzyka: Bartmann «Robot Gypsy Jazz», 98 BPM.
B = 60 / 98.1
M0 = 33.0                          # sekunda utworu w chwili 0 rolki
b = lambda k: round(0.04 + k * B, 2)   # doły w czasie rolki
DOOR = b(12)                        # 7.38: tabliczka → ZAMKNIĘTE, muzyka urwana
MOR = 9.17                          # powrót muzyki (utwór 42.83 → dropy 43.1)
random.seed(7)

# ---------- mapa (płaszczyzna 1600×2600) ----------
SX = [130 + 260 * k for k in range(-4, 11)]
SY = [130 + 260 * k for k in range(-4, 15)]
streets = '<i class="st" style="left:-1100px;top:-1100px;width:3800px;height:4800px;background:#17191C"></i>'
streets += ''.join(f'<i class="st" style="left:{x - 28}px;top:-1100px;width:56px;height:4800px"></i>' for x in SX)
streets += ''.join(f'<i class="st" style="left:-1100px;top:{y - 28}px;width:3800px;height:56px"></i>' for y in SY)
blocks = ''
for cx in range(-4, 10):
    for cy in range(-4, 14):
        x, y = 158 + 260 * cx, 158 + 260 * cy
        if (cx, cy) == (4, 1):   # zakład klienta
            blocks += f'<i class="bk dst" style="left:{x}px;top:{y}px;width:204px;height:204px"></i>'; continue
        n = random.choice([1, 2, 2, 3, 4])
        blocks += f'<i class="bk" style="left:{x}px;top:{y}px;width:204px;height:204px">'
        if n == 1: blocks += '<i class="rf" style="left:14px;top:14px;width:176px;height:176px"></i>'
        elif n == 2: blocks += '<i class="rf" style="left:14px;top:14px;width:176px;height:80px"></i><i class="rf" style="left:14px;top:108px;width:176px;height:82px"></i>'
        elif n == 3: blocks += '<i class="rf" style="left:14px;top:14px;width:82px;height:176px"></i><i class="rf" style="left:108px;top:14px;width:82px;height:82px"></i><i class="rf" style="left:108px;top:108px;width:82px;height:82px"></i>'
        else: blocks += ''.join(f'<i class="rf" style="left:{14 + 94 * (j % 2)}px;top:{14 + 94 * (j // 2)}px;width:82px;height:82px"></i>' for j in range(4))
        blocks += '</i>'
labels = (f'<span class="sn" style="left:{SX[1] + 34}px;top:1900px">ul. Polna</span>'
          f'<span class="sn" style="left:700px;top:{SY[5] - 66}px">ul. Krótka</span>'
          f'<span class="sn" style="left:{SX[4] + 34}px;top:980px">ul. Ogrodowa</span>')
ROUTE = [(390, 2470), (390, 1430), (1170, 1430), (1170, 520)]
path_d = 'M' + ' L'.join(f'{x} {y}' for x, y in ROUTE)
plane = f'''<div id="pl">{streets}{blocks}{labels}
 <svg id="rt" width="1600" height="2600" viewBox="0 0 1600 2600"><path id="rp" d="{path_d}" fill="none" stroke="#E8675F" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></svg>
 <div id="pin"><div id="pinc"><b>Połysk Detailing</b><span>Na stronie: otwarte do 18:00</span></div><i id="pinh"></i></div>
</div>'''

# ---------- tablica godzin ----------
def tiles(s, row):
    out = ''
    for k, ch in enumerate(s):
        out += f'<i class="sep">{ch}</i>' if ch in ':–' else f'<i class="tl" id="t{row}{k}">{ch}</i>'
    return out
board = f'''<div id="bd"><div class="bt">Godziny otwarcia</div><div class="bs">Twoja strona · panel</div>
 <div class="row" id="row0"><b>Pn–Pt</b><span class="tw">{tiles("08:00–18:00", 0)}</span></div>
 <div class="row" id="row1"><b>Sobota</b><span class="tw">{tiles("09:00–13:00", 1)}</span></div>
 <div class="row" id="row2"><b>Niedziela</b><span class="cl">zamknięte</span></div>
 <div id="sv">Zapisano · strona już pokazuje 17:00</div>
</div>'''

css = r'''
.night{position:absolute;inset:0;background:#121315;color:#F7F7F5}
#hk{top:150px;font-size:76px;font-weight:700;letter-spacing:-.025em;z-index:8}
#clk{position:absolute;left:0;width:1080px;top:262px;text-align:center;font-size:40px;font-weight:500;color:rgba(247,247,245,.78);z-index:8}
#clk b{color:#F7F7F5;font-weight:600}
#mapw{position:absolute;inset:0;perspective:1500px;perspective-origin:540px 1080px;overflow:hidden}
#map{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 1100px;transform-style:preserve-3d}
#piv{position:absolute;left:540px;top:1100px;width:0;height:0;transform-style:preserve-3d}
#pl{position:absolute;left:0;top:0;width:1600px;height:2600px;background:#17191C;transform-style:preserve-3d}
.st{position:absolute;background:#24272B}
.bk{position:absolute;background:#1C1E21;border-radius:6px;box-shadow:0 10px 0 #0E0F10}
.rf{position:absolute;background:#2A2D31;border-radius:3px;box-shadow:inset 0 0 0 1px rgba(247,247,245,.04)}
.dst{background:#2E2224;box-shadow:0 10px 0 #0E0F10,inset 0 0 0 3px #C2362F}
.sn{position:absolute;font-size:26px;color:rgba(247,247,245,.32);white-space:nowrap}
#rt{position:absolute;left:0;top:0}
#pin{position:absolute;left:1170px;top:520px;width:0;height:0;transform-style:preserve-3d}
#pinh{position:absolute;left:-22px;top:-22px;width:44px;height:44px;border-radius:50% 50% 50% 0;background:#C2362F;transform:rotate(-45deg);box-shadow:0 0 0 6px rgba(194,54,47,.25)}
#pinc{position:absolute;left:40px;top:-150px;width:440px;padding:22px 26px;background:#F7F7F5;color:#111213;border-radius:4px;transform-origin:0 100%}
#pinc b{display:block;font-size:34px;font-weight:600}#pinc span{display:block;font-size:27px;color:#B02E28;margin-top:4px}
#dot{position:absolute;left:516px;top:1076px;width:48px;height:48px;border-radius:50%;background:#F7F7F5;box-shadow:0 0 0 8px rgba(247,247,245,.18),0 6px 18px rgba(0,0,0,.5);z-index:6}
#dot:after{content:'';position:absolute;left:14px;top:14px;width:20px;height:20px;border-radius:50%;background:#111213}
#dl{position:absolute;left:0;width:1080px;top:1150px;text-align:center;font-size:30px;font-weight:500;color:#F7F7F5;z-index:6}
/* witryna */
#fac{position:absolute;inset:0;opacity:0;background:#1E2023}
#fac .wall{position:absolute;left:0;top:0;width:1080px;height:1560px;background:linear-gradient(#25272A,#1E2023)}
#fn{position:absolute;left:0;width:1080px;top:420px;text-align:center;font-size:62px;font-weight:600;letter-spacing:.06em;color:#F7F7F5}
#fk{position:absolute;left:0;width:1080px;top:500px;text-align:center;font-size:24px;color:rgba(247,247,245,.55)}
.gl{position:absolute;top:580px;height:940px;background:linear-gradient(160deg,#2B2F34 0%,#1A1C1F 45%,#202327 100%);box-shadow:inset 0 0 0 8px #34373B}
#dr{left:330px;width:420px}#gl1{left:40px;width:270px}#gl2{left:770px;width:270px}
.gl:after{content:'';position:absolute;left:-40%;top:0;width:30%;height:100%;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.05),rgba(255,255,255,0));transform:skewX(-18deg);left:20%}
#hd{position:absolute;left:690px;top:1020px;width:14px;height:160px;border-radius:7px;background:#8B8F95}
#lit{position:absolute;inset:0;background:radial-gradient(60% 40% at 50% 60%,rgba(242,217,160,.16),rgba(0,0,0,0));}
#sk{position:absolute;left:380px;top:1080px;width:320px;text-align:center;font-size:27px;line-height:1.4;color:rgba(247,247,245,.86)}
#sk b{display:block;font-weight:600;color:#F7F7F5}
#walk{position:absolute;left:0;top:1560px;width:1080px;height:360px;background:#17181A}
#sgw{position:absolute;left:390px;top:700px;width:300px;height:150px;perspective:900px}
#strL,#strR{position:absolute;top:-80px;width:3px;height:96px;background:#8B8F95}
#strL{left:60px;transform:rotate(20deg);transform-origin:50% 0}#strR{left:236px;transform:rotate(-20deg);transform-origin:50% 0}
#sg{position:absolute;inset:0;transform-style:preserve-3d;transform-origin:50% 0}
.sf{position:absolute;inset:0;border-radius:4px;backface-visibility:hidden;font-size:44px;font-weight:700;letter-spacing:.04em;line-height:150px;text-align:center}
#sfa{background:#F7F7F5;color:#111213}#sfb{background:#C2362F;color:#FFFFFF;transform:rotateY(180deg)}
.cap{position:absolute;left:0;width:1080px;text-align:center;white-space:nowrap;font-weight:700;letter-spacing:-.025em;color:#F7F7F5;z-index:9}
#c1{top:150px;font-size:76px;opacity:0}#c2{top:250px;font-size:56px;font-weight:500;line-height:1.25;opacity:0}
/* jasny świat */
#lw{position:absolute;inset:0;opacity:0}
#mor{position:absolute;left:390px;top:700px;width:300px;height:150px;border-radius:4px;background:#C2362F;opacity:0;z-index:20;transform-origin:0 0}
#bdw{position:absolute;inset:0;perspective:1800px;perspective-origin:540px 900px}
#bd{position:absolute;left:100px;top:660px;width:880px;height:640px;background:#FFFFFF;border-radius:6px;box-shadow:0 40px 90px rgba(17,18,19,.16);padding:52px 56px;opacity:0;color:#111213}
.bt{font-size:46px;font-weight:700;letter-spacing:-.02em}.bs{font-size:26px;color:#56585B;margin-top:6px}
.row{position:absolute;left:28px;width:824px;height:120px;border-radius:6px;padding:0 28px}
#row0{top:190px}#row1{top:320px}#row2{top:450px}
.row b{position:absolute;left:28px;top:0;line-height:120px;font-size:34px;font-weight:600}
.tw{position:absolute;right:24px;top:20px;display:flex;gap:6px;perspective:400px}
.tl{display:block;width:44px;height:80px;border-radius:5px;background:#1E2023;color:#F7F7F5;font-style:normal;font-size:46px;font-weight:600;line-height:80px;text-align:center;position:relative}
.tl:after{content:'';position:absolute;left:0;top:39px;width:100%;height:2px;background:#0B0C0D}
.sep{display:block;font-style:normal;width:16px;font-size:40px;line-height:80px;text-align:center;color:#56585B}
.cl{position:absolute;right:32px;top:0;line-height:120px;font-size:34px;color:#56585B}
#sv{position:absolute;left:56px;top:690px;width:768px;height:76px;border-radius:6px;background:#111213;color:#F7F7F5;font-size:29px;line-height:76px;text-align:center;opacity:0}
#e1{top:1330px;font-size:78px;font-weight:700;letter-spacing:-.03em;opacity:0}
#e2{top:1430px;font-size:46px;color:#4A4E55;opacity:0}
#e3{top:1620px;font-size:40px;font-weight:600;opacity:0}
#lg{position:absolute;left:420px;top:300px;width:240px;height:62px;opacity:0}
'''

body = f'''
<div class="night">
 <div id="mapw"><div id="map"><div id="piv">{plane}</div></div></div>
 <i id="dot"></i><div id="dl">Klient</div>
 <div class="L" id="hk">Na stronie: otwarte <span class="r">do 18:00</span>.</div>
 <div id="clk">Klient jedzie · <b id="clkt">17:21</b></div>
 <div id="fac"><div class="wall"></div><div id="fn">POŁYSK DETAILING</div><div id="fk">Projekt koncepcyjny</div>
  <div class="gl" id="gl1"></div><div class="gl" id="gl2"></div><div class="gl" id="dr"></div><i id="hd"></i>
  <div id="sk"><b>Godziny otwarcia</b>Pn–Pt 8:00–17:00<br>Sob 9:00–13:00</div>
  <i id="lit"></i><div id="walk"></div>
  <div id="sgw"><i id="strL"></i><i id="strR"></i><div id="sg"><div class="sf" id="sfa">OTWARTE</div><div class="sf" id="sfb">ZAMKNIĘTE</div></div></div>
 </div>
 <div class="cap" id="c1">17:40. Zamknięte.</div>
 <div class="cap" id="c2">Na drzwiach: do 17:00.<br>Na stronie: <span class="r">do 18:00</span>.</div>
 <div id="lw" class="light">
  <img id="lg" src="assets/szkico-lockup-dark.svg" alt="">
  <div id="bdw">{board}</div>
  <div class="L" id="e1">Godziny zmieniasz sam.</div>
  <div class="L" id="e2">W&nbsp;minutę, bez programisty.</div>
  <div class="L" id="e3">Wyślij komuś, kto zmienił godziny tylko na drzwiach.</div>
  {cursor()}
 </div>
 <div id="mor"></div>
</div>
'''

js = r'''
const B=60/98.1, b=k=>+(0.04+k*B).toFixed(2), DOOR=b(12), MOR=9.17;
/* ---------- trasa: punkt, kamera-nawigacja, zakręty ---------- */
const rp=document.querySelector('#rp'), L=rp.getTotalLength();
gsap.set(rp,{strokeDasharray:L,strokeDashoffset:L});
const T1=1.55, T2=6.0, E=gsap.parseEase('sine.inOut');
const at=d=>{let lo=0,hi=1;for(let i=0;i<40;i++){const m=(lo+hi)/2;E(m)*L<d?lo=m:hi=m;}return T1+lo*(T2-T1)};
const c1=at(1040),c2=at(1040+780);   // czasy zakrętów
const p0=rp.getPointAtLength(0);
gsap.set('#pl',{x:-p0.x,y:-p0.y});
gsap.set('#map',{rotationX:50,scale:.8});
const pr={v:0};
tl.to(pr,{v:1,duration:T2-T1,ease:'sine.inOut',onUpdate:()=>{const d=pr.v*L,p=rp.getPointAtLength(d);
 gsap.set('#pl',{x:-p.x,y:-p.y});gsap.set(rp,{strokeDashoffset:L-d});
 document.querySelector('#clkt').textContent='17:'+String(21+Math.round(19*pr.v)).padStart(2,'0');}},T1);
// podgląd: z lotu ptaka nad trasą → zbliżenie do klienta
tl.fromTo('#map',{scale:.8,rotationX:50},{scale:1.05,rotationX:54,duration:1.2,ease:'power3.inOut'},.5);
tl.fromTo('#pinh',{y:-260,opacity:0},{y:0,opacity:1,duration:.5,ease:'bounce.out'},.15);
tl.fromTo('#pinc',{opacity:0,scale:.6},{opacity:1,scale:1,duration:.4,ease:'back.out(2)'},.6);
gsap.set('#pinc',{rotationX:-54,transformOrigin:'0 100%'});gsap.set('#pinh',{rotationX:-54});
// nawigacja: kierunek jazdy zawsze w górę ekranu
tl.to('#map',{rotationZ:90,duration:.7,ease:'power2.inOut'},c1-.35);
tl.to('#map',{rotationZ:0,duration:.7,ease:'power2.inOut'},c2-.35);
tl.fromTo('#dot',{scale:0},{scale:1,duration:.35,ease:'back.out(3)'},1.2);
tl.fromTo('#dl',{opacity:0,y:20},{opacity:1,y:0,duration:.3},1.3);
bOut('#hk',T1-.05,{y:-50,d:.4});
tl.fromTo('#clk',{opacity:0,y:20},{opacity:1,y:0,duration:.4,ease:'expo.out'},T1+.1);
/* ---------- przyjazd i zjazd kamery do witryny ---------- */
tl.to(['#dot','#dl','#clk'],{opacity:0,duration:.3},T2);
tl.set(['#dot','#dl','#clk'],{opacity:0},T2+.32);
tl.to('#map',{rotationX:12,scale:3.4,y:-140,duration:.95,ease:'power3.in'},T2-.05);
tl.to('#mapw',{opacity:0,duration:.25},T2+.7);
tl.fromTo('#fac',{opacity:0,scale:1.6,filter:'blur(18px)'},{opacity:1,scale:1,filter:'blur(0px)',duration:.6,ease:'expo.out'},T2+.72);
tl.fromTo('#sg',{rotationX:0},{rotationX:6,duration:.5,ease:'sine.inOut',yoyo:true,repeat:1},T2+.9);
/* tabliczka obraca się, światło gaśnie, muzyka urwana (audio) */
tl.to('#sg',{rotationY:180,duration:.45,ease:'back.out(1.6)'},DOOR);
tl.to('#lit',{opacity:0,duration:.25},DOOR+.15);
tl.fromTo('#c1',{opacity:0,y:40,filter:'blur(12px)'},{opacity:1,y:0,filter:'blur(0px)',duration:.45,ease:'expo.out'},DOOR+.3);
tl.fromTo('#c2',{opacity:0,y:30},{opacity:1,y:0,duration:.45,ease:'expo.out'},b(13)+.3);
tl.fromTo('#sk',{opacity:.86},{opacity:1,scale:1.06,duration:.4,ease:'sine.inOut',yoyo:true,repeat:1},b(13)+.3);
/* ---------- tabliczka leci w jasny świat i staje się tablicą ---------- */
tl.set('#mor',{opacity:1,x:0,y:0,scaleX:1,scaleY:1},MOR-.02);tl.set('#sgw',{opacity:0},MOR);
tl.to("#mor",{x:100-390,y:660-700,scaleX:880/300,scaleY:640/150,backgroundColor:'#FFFFFF',duration:.6,ease:'expo.inOut'},MOR);
['#c1','#c2'].forEach((s,i)=>bOut(s,MOR-.05+i*.04,{y:-40,d:.3}));
tl.to('#lw',{opacity:1,duration:.35},MOR+.15);tl.set('#fac',{opacity:0},MOR+.55);
tl.set('#bd',{opacity:1},MOR+.58);tl.set('#mor',{opacity:0},MOR+.62);
tl.fromTo('#bd',{rotationX:14,rotationY:-16,z:-120},{rotationX:4,rotationY:-6,z:0,duration:1.6,ease:'sine.inOut'},MOR+.58);
/* split-flap: płytki dojeżdżają do swoich cyfr, każda po swojemu */
const flip=(id,seq,t,d)=>{const el=document.querySelector(id),o={n:0};
 tl.to(o,{n:seq.length-1,duration:d,ease:'power2.out',onUpdate:()=>{const i=Math.floor(o.n),f=o.n-i;el.textContent=seq[Math.min(i,seq.length-1)];
  gsap.set(el,{rotationX:o.n>=seq.length-1?0:-80*(1-f)})}},t)};
const D='0123456789';
document.querySelectorAll('.tl').forEach((el,k)=>{const fin=el.textContent,st=(k*3)%10,seq=[];for(let j=0;j<6+(k%4);j++)seq.push(D[(st+j)%10]);seq.push(fin);
 flip('#'+el.id,seq,MOR+.7+k*.035,.55+(k%3)*.08);});
/* kursor zmienia 18 → 17 */
const t18=document.querySelector('#t07');   // druga cyfra «18»
tl.fromTo('#cur',{opacity:0,x:900,y:1500},{opacity:1,duration:.2},b(18));
tl.to('#bd',{rotationX:0,rotationY:0,duration:.6,ease:'power2.inOut'},b(18));
mv('#cur',808,770,b(18)+.05,.55);clk('#cur','#rip',b(19)+.02);
tl.to('#row0',{backgroundColor:'rgba(194,54,47,.08)',duration:.2},b(19)+.05);
flip('#t07',['8','9','0','1','2','3','4','5','6','7'],b(19)+.08,.7);
tl.fromTo('#sv',{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:'back.out(2)'},b(20)+.2);
tl.to('#cur',{opacity:0,x:980,y:1600,duration:.4,ease:'power2.in'},b(20)+.4);tl.set('#cur',{opacity:0},b(20)+.85);
tl.to('#bd',{y:-160,scale:.86,duration:.7,ease:'power3.inOut'},b(21));
tl.to('#sv',{y:-40,duration:.7,ease:'power3.inOut'},b(21));
bIn('#e1',b(21)+.35);bIn('#e2',b(22)+.2);bIn('#lg',b(23),{y:20});bIn('#e3',b(23)+.3,{y:30});
tl.set('#rip',{opacity:0},b(19)+.02+.45);
'''
DUR = round(b(23) + 2.9, 2)
sfx = [('pop', .15, .14, .35), ('pop', .6, .14, .3), ('click', 1.2, .08, .4), ('whoosh', 2.9, .6, .18), ('whoosh', 4.3, .6, .18),
       ('ding', 6.0, .5, .3), ('whoosh', 6.05, .7, .3), ('t_impact', 6.75, .6, .4),
       ('click', DOOR, .08, .6), ('t_rewind', DOOR + .02, .8, .5), ('stamp', DOOR + .3, .4, .35), ('pop', b(13) + .3, .14, .3),
       ('whoosh', MOR - .03, .6, .35), ('t_tick', MOR + .7, .12, .35), ('t_tick', MOR + .95, .12, .3), ('t_tick', MOR + 1.2, .12, .3),
       ('click', b(19) + .02, .08, .55), ('t_tick', b(19) + .1, .12, .35), ('t_tick', b(19) + .35, .12, .3), ('ding', b(20) + .2, .6, .35),
       ('whoosh', b(21), .6, .2), ('pop', b(21) + .35, .14, .3), ('pop', b(23) + .3, .14, .3)]
build('reel-godziny', 'Na stronie: otwarte do 18:00', DUR, css, body, js, sfx, music=('bartmann-robot-gypsy-jazz', M0, .3))
# muzyka: urwana na tabliczce, wraca z dropem na tablicy
d = HF / 'reel-godziny'; h = (d / 'index.html').read_text()
h = h.replace(f'data-duration="{DUR}" data-media-start="{M0}"', f'data-duration="{DOOR}" data-media-start="{M0}"', 1)
h = h.replace('<script>\n', f'<audio id="mu2" class="clip" data-start="{MOR}" data-duration="{round(DUR - MOR, 2)}" data-media-start="42.83" data-track-index="11" data-volume=".3" src="assets/music.mp3"></audio>\n<script>\n', 1)
(d / 'index.html').write_text(h)
