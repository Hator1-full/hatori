import sys, json, shutil; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, cursor, HF, VID
# Rolka z lektorem: «Nikt nie czyta Twojego „O nas”». Pokazujemy obrazem (telefon, wzrok klienta, ikony), tekst tylko w napisach.
VO = VID / 'vo/reel-onas'; N = 8
L = [json.loads((VO / f'o{i}.json').read_text()) for i in range(1, N + 1)]
GAP = [.16, .16, .2, .2, .38, 1.0, .16, .2]
T = []; t = .25
for i, d in enumerate(L): T.append(round(t, 2)); t += d['dur'] + GAP[i]
DUR = round(t + 1.4, 2)
def wt(i, word):
    for w in L[i]['words']:
        if w['w'].lower().strip('.,?:„”').startswith(word): return round(T[i] + w['s'], 2)
    raise SystemExit(f'brak słowa {word} w o{i+1}')
P = 'assets/img/'
css = r'''
#hook{position:absolute;left:0;top:46px;width:1080px;text-align:center;font-weight:700;letter-spacing:-.03em;line-height:1.04}
#hook .a{font-size:78px}#hook .b{font-size:92px;color:#E8675F}
#wrap{position:absolute;inset:0;perspective:2400px}
#ph{position:absolute;left:255px;top:270px;width:570px;height:1150px;border-radius:70px;background:#0A0A0B;padding:16px;box-shadow:0 60px 140px rgba(0,0,0,.6),0 0 0 2px #2C2D2F inset}
#scr,#call{position:absolute;left:16px;top:16px;width:538px;height:1118px;border-radius:56px;overflow:hidden;background:#F7F7F5;color:#111213}
#call{background:#1B1C1E;color:#F7F7F5;opacity:0}
.nav{position:absolute;left:0;top:0;width:538px;height:110px;padding:58px 34px 0;font-size:26px;font-weight:700}
.nav i{position:absolute;right:34px;top:62px;width:34px;height:4px;background:#111213;box-shadow:0 10px 0 #111213}
.pg{position:absolute;left:0;top:110px;width:538px}
#pgA .hero{width:538px;height:300px;object-fit:cover;display:block}
#pgA h3{font-size:58px;font-weight:700;padding:30px 34px 18px;letter-spacing:-.02em}
#bw{position:absolute;left:0;top:420px;width:538px;height:600px;overflow:hidden}#bars{position:absolute;left:34px;top:0;width:470px}
#bars p{height:15px;border-radius:2px;background:#C9C9C4;margin:0 0 15px}
#bars p.s{width:62%;margin-bottom:38px}
#pgB{opacity:0}
#pgB .px{margin:26px 34px 0;height:130px;border-radius:4px;background:#111213;color:#F7F7F5;padding:22px 28px}
#pgB .px small{display:block;font-size:24px;color:#C9CACB}#pgB .px b{font-size:58px;font-weight:700;letter-spacing:-.02em}#pgB .px b span{color:#E8675F}
#gal{margin:22px 34px 0;height:300px;position:relative}
#gal img{position:absolute;top:0;width:150px;height:300px;object-fit:cover;border-radius:4px}
#cta{margin:26px 34px 0;height:130px;border-radius:6px;background:#B02E28;color:#fff;font-size:46px;font-weight:700;display:flex;align-items:center;justify-content:center;gap:22px}
#pgB .h{font-size:44px;font-weight:700;padding:24px 34px 0;letter-spacing:-.02em;line-height:1.08}
#gaze{position:absolute;left:0;top:0;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:#E8675F;box-shadow:0 0 0 10px rgba(232,103,95,.28),0 0 0 22px rgba(232,103,95,.12);opacity:0;z-index:5}
.heat{position:absolute;width:300px;height:300px;margin:-150px 0 0 -150px;border-radius:50%;background:radial-gradient(circle,rgba(232,60,50,.55) 0%,rgba(232,140,60,.25) 45%,rgba(232,140,60,0) 70%);opacity:0;z-index:4}
.ic{position:absolute;width:150px;height:150px;border-radius:6px;background:#F7F7F5;box-shadow:0 30px 70px rgba(0,0,0,.45);opacity:0;z-index:20;display:flex;align-items:center;justify-content:center}
.ic svg{width:84px;height:84px}
.ic .x,.ic .ok{position:absolute;right:-18px;top:-18px;width:56px;height:56px;border-radius:50%;opacity:0;display:flex;align-items:center;justify-content:center}
.ic .x{background:#56585B}.ic .ok{background:#B02E28}
.ic .x svg,.ic .ok svg{width:28px;height:28px}
#i1{left:60px;top:430px}#i2{left:870px;top:640px}#i3{left:60px;top:900px}
#call .nm{position:absolute;left:0;width:538px;top:250px;text-align:center;font-size:52px;font-weight:600}
#call .st{position:absolute;left:0;width:538px;top:330px;text-align:center;font-size:30px;color:#A9AAAC}
#call .av{position:absolute;left:169px;top:460px;width:200px;height:200px;border-radius:50%;background:#3A3B3E;display:flex;align-items:center;justify-content:center;font-size:90px;font-weight:600}
#call .rg{position:absolute;left:169px;top:460px;width:200px;height:200px;border-radius:50%;box-shadow:0 0 0 4px rgba(247,247,245,.5);opacity:0}
#call .bt{position:absolute;left:219px;top:900px;width:100px;height:100px;border-radius:50%;background:#2E9E58;display:flex;align-items:center;justify-content:center}
#card2{position:absolute;left:255px;top:270px;width:570px;height:1150px;border-radius:70px;opacity:0}
#sub{position:absolute;left:60px;width:960px;top:1500px;text-align:center;font-size:60px;font-weight:700;line-height:1.18;color:#F7F7F5;z-index:30}
#sub .ln{position:absolute;left:0;top:0;width:960px;opacity:0}#sub b{font-weight:700;opacity:.28}#sub b.k{color:#E8675F}
#vote{position:absolute;left:0;top:520px;width:1080px;height:300px;z-index:25}
.vb{position:absolute;top:0;width:400px;height:260px;border-radius:6px;font-size:130px;font-weight:700;display:flex;align-items:center;justify-content:center;opacity:0;letter-spacing:-.02em}
#vt{left:100px;background:#F7F7F5;color:#111213}#vn{left:580px;background:#B02E28;color:#fff}
#cm{position:absolute;left:100px;top:880px;width:880px;height:150px;border-radius:6px;background:#F7F7F5;color:#111213;opacity:0;z-index:25}
#cm .av{position:absolute;left:30px;top:35px;width:80px;height:80px;border-radius:50%;background:#C9C9C4}
#cm .u{position:absolute;left:140px;top:30px;font-size:28px;font-weight:600;color:#56585B}
#cm .tx{position:absolute;left:140px;top:68px;font-size:46px;font-weight:600}
#cm .ca{position:absolute;left:276px;top:72px;width:4px;height:48px;background:#111213}
#lg{position:absolute;left:390px;top:1150px;width:300px;height:78px;opacity:0;z-index:25}
#tag{position:absolute;left:0;width:1080px;top:1250px;text-align:center;font-size:30px;color:#A9AAAC;opacity:0;z-index:25}
'''
X = '<svg viewBox="0 0 28 28"><path d="M7 7l14 14M21 7L7 21" stroke="#fff" stroke-width="4" stroke-linecap="round"/></svg>'
OK = '<svg viewBox="0 0 28 28"><path d="M5 15l6 6L23 8" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
IC = {
 'i1': '<svg viewBox="0 0 84 84"><path d="M44 8h28v28L38 70a6 6 0 0 1-8 0L14 54a6 6 0 0 1 0-8z" fill="none" stroke="#111213" stroke-width="6" stroke-linejoin="round"/><circle cx="60" cy="22" r="6" fill="#B02E28"/></svg>',
 'i2': '<svg viewBox="0 0 84 84"><rect x="8" y="14" width="68" height="56" rx="4" fill="none" stroke="#111213" stroke-width="6"/><path d="M14 62l20-22 14 14 8-8 14 16" fill="none" stroke="#111213" stroke-width="6" stroke-linejoin="round"/><circle cx="58" cy="30" r="6" fill="#B02E28"/></svg>',
 'i3': '<svg viewBox="0 0 84 84"><path d="M22 10l12 2 6 16-8 6c4 9 9 14 18 18l6-8 16 6 2 12c-1 6-6 10-12 10C38 70 14 46 12 22c0-6 4-11 10-12z" fill="none" stroke="#111213" stroke-width="6" stroke-linejoin="round"/></svg>'}
PHONE = '<svg width="52" height="52" viewBox="0 0 84 84"><path d="M22 10l12 2 6 16-8 6c4 9 9 14 18 18l6-8 16 6 2 12c-1 6-6 10-12 10C38 70 14 46 12 22c0-6 4-11 10-12z" fill="#fff"/></svg>'
KEY = {'nikt', 'kosztuje', 'wygląda', 'zadzwonić', 'pięć', 'akapitów', 'konkurencji', 'cenę', 'zdjęcia', 'zadzwoń', 'tak', 'nie'}
def sub(i):
    ws = ''.join(f'<b class="w{i}{" k" if w["w"].lower().strip(".,?:„”") in KEY else ""}">{w["w"]}</b> ' for w in L[i]['words'])
    return f'<div class="ln" id="l{i}">{ws}</div>'
bars = ''.join('<p class="s"></p>' if k % 6 == 5 else f'<p style="width:{[100,96,99,93,97][k % 5]}%"></p>' for k in range(78))
body = f'''
<div class="dark">
 <div id="hook"><div class="a">Nikt nie czyta</div><div class="b">Twojego „O&nbsp;nas”.</div></div>
 <div id="wrap">
  <div id="card2"></div>
  <div id="ph">
   <div id="scr">
    <div class="nav">Połysk Detailing<i></i></div>
    <div class="pg" id="pgA"><img class="hero" src="{P}polerowanie-800.webp" alt=""><h3>O&nbsp;nas</h3><div id="bw"><div id="bars">{bars}</div></div></div>
    <div class="pg" id="pgB">
     <div class="h">Detailing w&nbsp;Śremie</div>
     <div class="px" id="px"><small>Mycie + wosk</small><b>od <span>249 zł</span></b></div>
     <div id="gal"><img id="g1" style="left:0" src="{P}piana-800.webp" alt=""><img id="g2" style="left:160px" src="{P}wnetrze-800.webp" alt=""><img id="g3" style="left:320px" src="{P}korekta-lakieru-800.webp" alt=""></div>
     <div id="cta">{PHONE}Zadzwoń</div>
    </div>
    <i class="heat" id="h1"></i><i class="heat" id="h2"></i><i class="heat" id="h3"></i>
    <div id="gaze"></div>
   </div>
   <div id="call"><div class="nm">Konkurencja</div><div class="st">dzwonię…</div><i class="rg" id="rg1"></i><i class="rg" id="rg2"></i><div class="av">K</div><div class="bt">{PHONE}</div></div>
  </div>
 </div>
 {''.join(f'<div class="ic" id="{k}">{v}<i class="x">{X}</i><i class="ok">{OK}</i></div>' for k, v in IC.items())}
 <div id="vote"><div class="vb" id="vt">TAK</div><div class="vb" id="vn">NIE</div></div>
 <div id="cm"><i class="av"></i><div class="u">Ty</div><div class="tx" id="cmt"></div></div>
 <img id="lg" src="assets/szkico-lockup-light.svg" alt=""><div id="tag">Firma w&nbsp;rolce jest wymyślona</div>
 <div id="sub">{"".join(sub(i) for i in range(N))}</div>
 {cursor()}
</div>
'''
W = {i: [round(T[i] + w['s'], 2) for w in L[i]['words']] for i in range(N)}
A = dict(cena=wt(2, 'koszt'), wyg=wt(2, 'wygl'), dzw=wt(2, 'zadzw'), piec=wt(3, 'pięć'), zam=wt(4, 'zamyka'), dzw2=wt(4, 'dzwoni'),
         c6=wt(5, 'cenę'), z6=wt(5, 'zdjęcia'), d6=wt(5, 'zadzwoń'))
js = f'const T={json.dumps(T)},W={json.dumps(W)},LD={json.dumps([round(d["dur"], 2) for d in L])},A={json.dumps(A)};' + r'''
/* napisy słowo po słowie */
for(let i=0;i<T.length;i++){tl.fromTo('#l'+i,{opacity:0,y:24},{opacity:1,y:0,duration:.2,ease:'expo.out'},T[i]-.06);
 document.querySelectorAll('.w'+i).forEach((el,k)=>tl.to(el,{opacity:1,duration:.07},W[i][k]));
 tl.to('#l'+i,{opacity:0,duration:.12},T[i]+LD[i]+.03);tl.set('#l'+i,{opacity:0},T[i]+LD[i]+.16);}
/* 1: hak widoczny od pierwszej klatki, telefon wjeżdża w 3D, kciuk przewija „O nas” jednym ruchem */
tl.fromTo('#hook',{scale:1.04},{scale:1,duration:.8,ease:'expo.out'},0);
tl.fromTo('#ph',{rotationX:26,rotationY:-20,y:260,z:-300,opacity:0},{rotationX:6,rotationY:-8,y:0,z:0,opacity:1,duration:1.2,ease:'expo.out'},0);
tl.to('#ph',{rotationX:2,rotationY:6,duration:5,ease:'sine.inOut'},1.2);
tl.fromTo('#cur',{opacity:0,x:640,y:1180},{opacity:1,duration:.2},.7);
tl.to('#cur',{y:760,duration:.35,ease:'power3.in'},1.1);tl.to('#bars',{y:-1500,duration:1.1,ease:'expo.out'},1.3);
tl.to('#cur',{opacity:0,duration:.2},1.5);
bOut('#hook',T[1]-.1,{y:-40});
/* 2: wzrok klienta szuka po stronie */
tl.to('#bars',{y:0,duration:.6,ease:'power3.inOut'},T[1]-.1);
tl.set('#gaze',{x:120,y:250},T[1]);tl.to('#gaze',{opacity:1,duration:.2},T[1]);
tl.to('#gaze',{keyframes:[{x:420,y:330,duration:.5},{x:160,y:560,duration:.5},{x:400,y:720,duration:.5},{x:250,y:900,duration:.5}],ease:'power2.inOut'},T[1]+.1);
tl.to('#ph',{x:0,scale:.94,duration:.6,ease:'power3.inOut'},T[1]+.6);
/* 3: trzy rzeczy, których szuka — ikony wyskakują z miejsca wzroku */
const pop=(s,t,x,y)=>tl.fromTo(s,{opacity:0,scale:.2,x:x,y:y},{opacity:1,scale:1,x:0,y:0,duration:.6,ease:'back.out(1.8)'},t);
pop('#i1',A.cena,250,180);pop('#i2',A.wyg,-300,-60);pop('#i3',A.dzw,250,-200);
tl.to('#gaze',{x:130,y:320,duration:.3,ease:'power2.out'},A.cena-.25);tl.to('#gaze',{x:430,y:560,duration:.3,ease:'power2.out'},A.wyg-.25);tl.to('#gaze',{x:140,y:800,duration:.3,ease:'power2.out'},A.dzw-.25);
/* 4: dostaje ścianę tekstu — przewija i przewija, ikony gasną z krzyżykiem */
tl.to('#bars',{y:-700,duration:4,ease:'none'},T[3]);
tl.to('#gaze',{keyframes:[{x:120,y:500,duration:.6},{x:440,y:520,duration:.6},{x:120,y:600,duration:.6},{x:440,y:620,duration:.6},{x:120,y:700,duration:.6},{x:440,y:720,duration:.6}],ease:'sine.inOut'},T[3]+.1);
['#i1','#i2','#i3'].forEach((s,k)=>{const t=A.piec+.5+k*.55;tl.to(s,{opacity:.45,scale:.9,duration:.3},t);tl.fromTo(s+' .x',{opacity:0,scale:.3},{opacity:1,scale:1,duration:.35,ease:'back.out(3)'},t)});
tl.to('#gaze',{opacity:0,duration:.3},T[4]-.2);
/* 5: zamyka kartę (karta odlatuje w górę) i dzwoni do konkurencji */
tl.to('#scr',{scale:.82,borderRadius:'60px',duration:.45,ease:'power3.inOut'},A.zam-.1);
tl.to('#scr',{y:-1300,opacity:0,duration:.55,ease:'expo.in'},A.zam+.4);tl.set('#scr',{opacity:0},A.zam+.95);
tl.fromTo('#call',{opacity:0,scale:.9},{opacity:1,scale:1,duration:.5,ease:'expo.out'},A.dzw2-.15);
[['#rg1',0],['#rg2',.5]].forEach(([s,o])=>tl.fromTo(s,{opacity:.8,scale:1},{opacity:0,scale:1.8,duration:1.1,ease:'expo.out',repeat:1},A.dzw2+o));
tl.to(['#i1','#i2','#i3'],{opacity:.25,duration:.3},A.zam);
/* 6: lepsza strona składa się na słowach lektora; ikony wracają i odhaczają się */
tl.to('#call',{opacity:0,scale:.9,duration:.35,ease:'expo.in'},T[5]-.3);tl.set('#call',{opacity:0},T[5]+.05);
tl.set('#pgA',{opacity:0},T[5]-.3);tl.set('#pgB',{opacity:1},T[5]-.3);tl.set(['#px','#g1','#g2','#g3','#cta'],{opacity:0},T[5]-.3);
tl.fromTo('#scr',{opacity:0,y:0,scale:.9},{opacity:1,scale:1,y:0,duration:.5,ease:'expo.out',immediateRender:false},T[5]-.1);
const fly=(ic,el,t,dx,dy)=>{tl.to(ic,{opacity:1,scale:1,duration:.15},t-.3);tl.to(ic,{x:dx,y:dy,scale:.4,opacity:0,duration:.45,ease:'power3.in'},t-.15);
 tl.fromTo(el,{opacity:0,scale:.6},{opacity:1,scale:1,duration:.55,ease:'back.out(2)',immediateRender:false},t+.25)};
fly('#i1','#px',A.c6,330,-60);
['#g1','#g2','#g3'].forEach((g,k)=>tl.fromTo(g,{opacity:0,y:60,rotation:-6+k*6},{opacity:1,y:0,rotation:0,duration:.5,ease:'back.out(1.6)',immediateRender:false},A.z6+.25+k*.12));
tl.to('#i2',{x:-380,y:0,scale:.4,opacity:0,duration:.45,ease:'power3.in'},A.z6-.15);tl.set('#i2 .x',{opacity:0},A.z6-.3);tl.to('#i2',{opacity:1,duration:.15},A.z6-.3);
fly('#i3','#cta',A.d6,330,420);
['#h1','#h2','#h3'].forEach((h,k)=>{tl.set(h,{x:[200,270,270][k],y:[340,600,880][k]},T[5]);tl.fromTo(h,{opacity:0,scale:.4},{opacity:1,scale:1,duration:.6,ease:'expo.out',immediateRender:false},[A.c6,A.z6,A.d6][k]+.5)});
tl.fromTo('#cta',{scale:1},{scale:1.06,duration:.3,yoyo:true,repeat:3,ease:'sine.inOut',immediateRender:false},A.d6+.8);
/* 7: TAK czy NIE */
tl.to('#ph',{y:1200,rotationX:30,opacity:0,duration:.6,ease:'expo.in'},T[6]-.45);tl.set('#ph',{opacity:0},T[6]+.15);
tl.fromTo('#vt',{opacity:0,y:80,rotation:-4},{opacity:1,y:0,rotation:-3,duration:.55,ease:'back.out(2)'},T[6]-.05);
tl.fromTo('#vn',{opacity:0,y:80,rotation:4},{opacity:1,y:0,rotation:3,duration:.55,ease:'back.out(2)'},T[6]+.15);
tl.set('#cur',{x:540,y:1250},T[6]);tl.to('#cur',{opacity:1,duration:.2},T[6]+.2);
mv('#cur',300,700,T[6]+.35,.45);mv('#cur',780,700,T[6]+.95,.5);
/* 8: komentarz pisany na żywo */
tl.fromTo('#cm',{opacity:0,y:60},{opacity:1,y:0,duration:.5,ease:'expo.out'},T[7]+.1);
mv('#cur',540,960,T[7]+.1,.45);clk('#cur','#rip',T[7]+.6);tl.to('#cur',{opacity:0,duration:.2},T[7]+.9);tl.set('#cur',{opacity:0},T[7]+1.1);tl.set('#rip',{opacity:0},T[7]+1.1);
''' + f"typeIn(document.getElementById('cmt'),'TAK, przewijam od razu',{wt(7,'tak')},14);" + r'''
bIn('#lg',T[7]+LD[7]+.15,{y:20});tl.fromTo('#tag',{opacity:0},{opacity:1,duration:.4},T[7]+LD[7]+.4);
'''
tk = wt(7, 'tak')
sfx = [('whoosh', .05, .5, .22), ('scroll', 1.25, .6, .4), ('t_tick', T[1] + .1, .3, .25),
       ('pop', A['cena'], .14, .35), ('pop', A['wyg'], .14, .32), ('pop', A['dzw'], .14, .35),
       ('error', A['piec'] + .5, .3, .18), ('boing', A['piec'] + 1.6, .5, .22),
       ('whoosh', A['zam'] + .4, .5, .3), ('es_ring', A['dzw2'], 1.4, .25),
       ('ding', A['c6'] + .25, .4, .3), ('paper', A['z6'] + .25, .4, .35), ('click', A['d6'] + .25, .06, .5),
       ('whoosh', T[6] - .45, .5, .25), ('t_impact', T[6] - .05, .5, .3), ('click', T[7] + .6, .06, .45), ('type', tk, 1.6, .3), ('stamp', T[7] + L[7]['dur'] + .15, .4, .3)]
build('reel-onas', 'Nikt nie czyta Twojego „O nas”', DUR, css, body, js, sfx, music=('monplaisir-be-a-good-punk', 45.85, .16),
      imgs=[f'sites/polysk-detailing/img/{n}-800.webp' for n in ('polerowanie', 'piana', 'wnetrze', 'korekta-lakieru')])
d = HF / 'reel-onas'; (d / 'assets/vo').mkdir(exist_ok=True); aud = ''
for i in range(N):
    shutil.copy(VO / f'o{i+1}.mp3', d / f'assets/vo/o{i+1}.mp3')
    aud += f'<audio id="v{i}" class="clip" data-start="{T[i]}" data-duration="{round(L[i]["end"], 2)}" data-track-index="{80+i}" data-volume="1" src="assets/vo/o{i+1}.mp3"></audio>\n'
h = (d / 'index.html').read_text().replace('<script>\n', aud + '<script>\n', 1); (d / 'index.html').write_text(h)
print('DUR', DUR, 'T', T, A)
