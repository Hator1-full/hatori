import sys, json, shutil, re; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from pathlib import Path
from _base import build, cursor, HF, VID
VO = VID / 'vo/reel-konsult'
L = [json.loads((VO / f'k{i}.json').read_text()) for i in range(1, 8)]
T = []; t = .15
for d in L: T.append(round(t, 2)); t += d['dur'] + .18
DUR = round(t + .6, 2)
def wt(i, word):  # start of a word in line i (0-based), absolute
    for w in L[i]['words']:
        if w['w'].lower().strip('.,?:').startswith(word): return round(T[i] + w['s'], 2)
    raise SystemExit(f'brak słowa {word}')
css = r'''
#hk1{top:120px;font-size:76px;font-weight:600;letter-spacing:-.02em}
#hk2{top:214px;font-size:92px;font-weight:700;letter-spacing:-.03em;color:#B02E28}
#wrap{position:absolute;inset:0;perspective:2200px;perspective-origin:50% 50%}
#np{position:absolute;left:140px;top:430px;width:800px;height:900px;background:#FFFFFF;border-radius:4px;box-shadow:0 40px 100px rgba(17,18,19,.14),0 0 0 1px rgba(17,18,19,.06);padding:50px 56px}
#np .hd{font-size:34px;font-weight:600}#np .hd span{color:#56585B;font-weight:400}
#tm{position:absolute;right:56px;top:42px;height:56px;padding:0 22px;border-radius:28px;background:#111213;color:#F7F7F5;font-size:30px;line-height:56px;font-weight:600}
.q{position:absolute;left:56px;width:690px;height:70px;font-size:40px;line-height:70px;font-weight:500;opacity:0}
.q i{position:absolute;left:0;top:13px;width:44px;height:44px;border-radius:4px;box-shadow:inset 0 0 0 2px rgba(17,18,19,.35)}
.q i:after{content:"";position:absolute;left:12px;top:7px;width:20px;height:11px;border-left:5px solid #FFF;border-bottom:5px solid #FFF;transform:rotate(-45deg);opacity:0}
.q.on i{background:#B02E28;box-shadow:none}.q.on i:after{opacity:1}
.q span{position:absolute;left:72px}
#q1{top:170px}#q2{top:320px}#q3{top:650px}
.ch{position:absolute;top:420px;height:76px;padding:0 30px;border-radius:38px;background:#F1F1EE;font-size:32px;line-height:76px;opacity:0}
#c1{left:128px}#c2{left:360px}#c3{left:128px;top:510px}
#rc{position:absolute;left:190px;top:620px;width:700px;height:640px;background:#111213;color:#F7F7F5;border-radius:4px;padding:56px;opacity:0;box-shadow:0 50px 120px rgba(17,18,19,.3)}
#rc .a{font-size:30px;color:#C9CACB}#rc .b{font-size:56px;font-weight:600;margin-top:16px;line-height:1.1}
#rc .c{font-size:30px;color:#C9CACB;margin-top:18px;line-height:1.4}#rc .p{font-size:120px;font-weight:700;color:#E8675F;margin-top:30px;letter-spacing:-.03em}
#rc .d{font-size:30px;margin-top:6px}
#sub{position:absolute;left:80px;width:920px;top:1450px;text-align:center;font-size:52px;font-weight:600;line-height:1.25;color:#111213}
#sub .ln{position:absolute;left:0;top:0;width:920px;opacity:0}#sub b{font-weight:600;opacity:.25}
#e1{top:700px;font-size:96px;font-weight:700;letter-spacing:-.03em;opacity:0}
#lg{position:absolute;left:420px;top:880px;width:240px;height:62px;opacity:0}
'''
def sub(i):
    ws = ''.join(f'<b class="w{i}">{w["w"]}</b> ' for w in L[i]['words'])
    return f'<div class="ln" id="l{i}">{ws}</div>'
body = f'''
<div class="light">
 <div class="L" id="hk1">Co się dzieje na</div>
 <div class="L" id="hk2">bezpłatnej konsultacji?</div>
 <div id="wrap"><div id="np">
  <div class="hd">Konsultacja <span>· Twoja firma</span></div><div id="tm">00:00</div>
  <div class="q" id="q1"><i></i><span id="t1"></span></div>
  <div class="q" id="q2"><i></i><span id="t2"></span></div>
  <div class="ch" id="c1">Zadzwonić</div><div class="ch" id="c2">Zapisać się</div><div class="ch" id="c3">Zapytać o&nbsp;cenę</div>
  <div class="q" id="q3"><i></i><span id="t3"></span></div>
 </div>
 <div id="rc"><div class="a">Twój plan po 20 minutach</div><div class="b">Wizytówka</div><div class="c">Oferta, cennik, godziny i&nbsp;kontakt z&nbsp;przyciskiem „Zadzwoń”.</div><div class="p">799 zł</div><div class="d">Gotowa do tygodnia, domena w&nbsp;cenie.</div><div class="c">Przykładowa wycena.</div></div>
 </div>
 <div id="sub">{"".join(sub(i) for i in range(7))}</div>
 <div class="L" id="e1">Bezpłatna konsultacja</div>
 <img id="lg" src="assets/szkico-lockup-dark.svg" alt="">
 {cursor()}
</div>
'''
words = {i: [[round(T[i] + w['s'], 2)] for w in L[i]['words']] for i in range(7)}
js = f'''
const T={json.dumps(T)},W={json.dumps(words)},LD={json.dumps([round(d['dur'], 2) for d in L])};
''' + r'''
/* napisy: linia pojawia się z głosem, słowa zapalają się w chwili wypowiedzenia */
for(let i=0;i<7;i++){tl.fromTo('#l'+i,{opacity:0,y:20},{opacity:1,y:0,duration:.2,ease:'expo.out'},T[i]-.05);
 document.querySelectorAll('.w'+i).forEach((el,k)=>tl.to(el,{opacity:1,duration:.08},W[i][k][0]));
 tl.to('#l'+i,{opacity:0,duration:.15},T[i]+LD[i]+.02);tl.set('#l'+i,{opacity:0},T[i]+LD[i]+.18);}
tl.fromTo('#np',{rotationX:24,rotationY:-18,y:80,opacity:0},{rotationX:8,rotationY:-5,y:0,opacity:1,duration:1.1,ease:'expo.out'},.1);
const C='#cur',R='#rip',tick=(s,t)=>{tl.call(()=>{},null,t);tl.set(s,{className:'q on'},t);tl.fromTo(s+' i',{scale:.7},{scale:1,duration:.3,ease:'back.out(3)',immediateRender:false},t)};
/* trzy pola na pytania */
['#q1','#q2','#q3'].forEach((s,i)=>tl.fromTo(s,{opacity:0,x:-30},{opacity:1,x:0,duration:.4,ease:'expo.out'},T[1]+.2+i*.3));
tl.fromTo(C,{opacity:0,x:700,y:1300},{opacity:1,duration:.2},T[1]+.6);
/* pytanie 1 */
mv(C,330,640,T[2]-.5,.5);typeIn(document.getElementById('t1'),'Kim są Twoi klienci?',T[2],16);
mv(C,220,640,T[2]+1.25,.3);clk(C,R,T[2]+1.55);tick('#q1',T[2]+1.6);
/* pytanie 2 + odpowiedzi na słowach lektora */
typeIn(document.getElementById('t2'),'Co mają zrobić na stronie?',T[3],18);
mv(C,330,790,T[3],.4);
''' + f"const A=[{wt(3,'zadzwo')},{wt(3,'zapisa')},{wt(3,'zapyta')}];" + r'''
['#c1','#c2','#c3'].forEach((s,i)=>tl.fromTo(s,{opacity:0,y:20,scale:.8},{opacity:1,y:0,scale:1,duration:.35,ease:'back.out(2)'},A[i]));
mv(C,560,1000,A[2]+.1,.35);clk(C,R,A[2]+.5);tl.to('#c3',{backgroundColor:'#111213',color:'#F7F7F5',duration:.2},A[2]+.55);
mv(C,220,790,A[2]+.7,.3);clk(C,R,A[2]+1.05);tick('#q2',A[2]+1.1);
/* pytanie 3 */
typeIn(document.getElementById('t3'),'Co robią dziś bez strony?',T[4],16);
mv(C,220,1120,T[4]+1.2,.4);clk(C,R,T[4]+1.7);tick('#q3',T[4]+1.75);
tl.to(C,{opacity:0,duration:.2},T[4]+2.1);
/* 20 minut: licznik, notes odjeżdża, z niego wyjeżdża plan */
''' + f"const M={wt(5,'dwudz')};" + r'''
const o={v:0};tl.to(o,{v:20,duration:.9,ease:'power2.out',onUpdate:()=>{document.getElementById('tm').textContent=String(Math.round(o.v)).padStart(2,'0')+':00'}},M);
tl.to('#np',{rotationX:20,rotationY:14,z:-500,y:-160,opacity:.35,duration:1.0,ease:'power3.inOut'},M+.9);
tl.fromTo('#rc',{opacity:0,y:200,rotationX:-40,scale:.8},{opacity:1,y:0,rotationX:0,scale:1,duration:.9,ease:'expo.out'},M+1.1);
/* finał */
['#hk1','#hk2'].forEach((s,i)=>bOut(s,T[6]-.3+i*.05,{y:-60}));
tl.to(['#rc','#np'],{opacity:0,y:300,duration:.6,ease:'expo.in'},T[6]-.3);
fIn('#e1',T[6]+.2);bIn('#lg',T[6]+.7,{y:20});
'''
sfx = [('paper', .1, .35, .4), ('pop', T[1] + .2, .14, .3), ('type', T[2], 1.2, .3), ('click', T[2] + 1.55, .06, .5), ('type', T[3], 1.4, .3),
       ('click', T[3] + 3.8 + .5, .06, .5), ('click', T[3] + 3.8 + 1.05, .06, .5), ('click', T[4] + 1.7, .06, .5), ('t_tick', T[5] + 0.2, .3, .3), ('whoosh', T[5] + 0.9, .5, .2), ('pop', T[5] + 1.1, .14, .35), ('whoosh', T[6] - .35, .5, .25), ('stamp', T[6] + .2, .4, .3), ('type', T[4], 1.5, .3), ('t_tick', 0, 0, 0)]
sfx = [s for s in sfx if s[2]]
build('reel-konsult', 'Bezpłatna konsultacja: 3 pytania', DUR, css, body, js, sfx, music=('bartmann-happy-clappy', 5, .2))
# lektor: osobne klipy, głośność 1
d = HF / 'reel-konsult'; (d / 'assets/vo').mkdir(exist_ok=True)
aud = ''
for i in range(7):
    shutil.copy(VO / f'k{i+1}.mp3', d / f'assets/vo/k{i+1}.mp3')
    aud += f'<audio id="v{i}" class="clip" data-start="{T[i]}" data-duration="{round(L[i]["dur"], 2)}" data-track-index="{80+i}" data-volume="1" src="assets/vo/k{i+1}.mp3"></audio>\n'
h = (d / 'index.html').read_text().replace('<script>\n', aud + '<script>\n', 1); (d / 'index.html').write_text(h)
print('DUR', DUR, 'chips', [wt(3, 'zadzwo'), wt(3, 'zapisa'), wt(3, 'zapyta')], 'M', wt(5, 'dwudz'))
