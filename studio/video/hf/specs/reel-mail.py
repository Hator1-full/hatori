import sys; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from pathlib import Path
from _base import build
chat = (Path(__file__).parent / 'chat.css').read_text()
css = chat + r'''
#hk1{top:120px;font-size:76px;font-weight:600;letter-spacing:-.02em}
#hk2{top:222px;font-size:78px;font-weight:700;letter-spacing:-.03em;color:#E8675F}
.mh{position:absolute;left:0;top:0;width:608px;height:150px;background:#FFFFFF;box-shadow:0 1px 0 rgba(17,18,19,.08);z-index:3}
.mh b{position:absolute;left:40px;top:84px;font-size:32px;font-weight:600}
.mh i{position:absolute;right:34px;top:72px;width:150px;height:60px;border-radius:30px;background:#C2362F;color:#F7F7F5;font-style:normal;font-size:28px;font-weight:600;line-height:60px;text-align:center}
.fl{position:absolute;left:0;width:608px;height:96px;border-bottom:1px solid rgba(17,18,19,.1);background:#FFFFFF;padding:0 34px;font-size:30px;line-height:96px;white-space:nowrap;overflow:hidden}
.fl em{font-style:normal;color:#56585B;margin-right:14px}
.fl s{text-decoration:none;color:#111213}
.bd{position:absolute;left:34px;top:420px;width:540px;font-size:30px;line-height:1.45;color:#2A2C2F}
.cv{position:absolute;left:0;top:0;width:608px;height:1218px;background:#EFEFEC}

#err{position:absolute;left:24px;top:24px;width:560px;padding:26px 30px;border-radius:26px;background:#111213;color:#F7F7F5;z-index:6;font-size:28px;line-height:1.35;opacity:0}
#err b{display:block;color:#E8675F;font-size:30px;margin-bottom:6px}
#ok{position:absolute;left:24px;top:24px;width:560px;padding:26px 30px;border-radius:26px;background:#FFFFFF;color:#111213;z-index:6;font-size:28px;line-height:1.35;opacity:0;box-shadow:0 20px 50px rgba(17,18,19,.18)}
#ok b{display:block;font-size:30px;margin-bottom:6px}
#ty{background:rgba(194,54,47,.25);border-radius:4px;padding:0 2px}
#big{top:830px;font-size:44px;font-weight:600;opacity:0}
#big2{top:820px;font-size:76px;font-weight:700;color:#E8675F;opacity:0}
#f1{top:640px;font-size:96px;font-weight:700;letter-spacing:-.03em}
#f2{top:750px;font-size:96px;font-weight:700;letter-spacing:-.03em;color:#E8675F}
#f3{top:1030px;font-size:46px;color:#C9CACB}
#f3b{top:1100px;font-size:46px;color:#C9CACB}
#f4{top:1440px;font-size:46px;font-weight:600}
'''
A1 = 'jan.kowalski.budowlnka1987@gmail.com'
body = f'''
<div class="dark">
 <div class="L" id="hk1">Twój mail firmowy to</div>
 <div class="L" id="hk2">kowalski1987@gmail.com?</div>
 <div id="wrap"><div id="ph"><div id="scr">
  <div class="cv" id="cv1">
   <div class="mh"><b>Nowa wiadomość</b><i>Wyślij</i></div>
   <div class="fl" style="top:150px"><em>Do:</em><s id="to1"></s></div>
   <div class="fl" style="top:246px"><em>Temat:</em>Wycena dachu</div>
   <div class="bd">Dzień dobry, proszę o&nbsp;wycenę dachu 120&nbsp;m². Mogę zacząć od zaraz.</div>
  </div>
  <div class="cv" id="cv2">
   <div class="mh"><b>Nowa wiadomość</b><i>Wyślij</i></div>
   <div class="fl" style="top:150px"><em>Do:</em><s id="to2"></s></div>
   <div class="fl" style="top:246px"><em>Temat:</em>Wycena dachu</div>
   <div class="bd">Dzień dobry, proszę o&nbsp;wycenę dachu 120&nbsp;m². Mogę zacząć od zaraz.</div>
  </div>
  <div id="err"><b>Nie dostarczono</b>Adres jan.kowalski.budowl<span id="ty">n</span>ka1987@… nie istnieje.</div>
  <div id="ok"><b>Dachy Nowak</b>Dzień dobry, wycena w&nbsp;załączniku. Możemy zacząć w&nbsp;poniedziałek.</div>
  <i id="tp"></i>
 </div></div></div>
 <div class="L" id="big">{A1}</div>
 <div class="L" id="big2">kontakt@twojafirma.pl</div>
 <div class="L" id="f1" style="opacity:0">Długi mail</div>
 <div class="L" id="f2" style="opacity:0">gubi zapytania.</div>
 <div class="L" id="f3" style="opacity:0">Krótki adres na własnej domenie.</div>
 <div class="L" id="f3b" style="opacity:0">Domena w&nbsp;cenie strony Szkico.</div>
 <div class="L" id="f4" style="opacity:0">Wyślij komuś, kto ma maila z&nbsp;2009 roku.</div>
 <img id="lg" src="assets/szkico-lockup-light.svg" alt="">
</div>
'''
js = r'''
const tap=(x,y,t)=>{tl.set('#tp',{x,y},t);tl.fromTo('#tp',{opacity:.95,scale:.6},{opacity:0,scale:1.15,duration:.4,ease:'expo.out',immediateRender:false},t)};
tl.set('#cv2',{x:620},0);tl.fromTo('#ph',{rotationY:22,rotationX:10,z:-80},{rotationY:6,rotationX:4,z:0,duration:3.6,ease:'sine.inOut'},0);
/* klient wpisuje długi adres (z literówką), pole przewija się w lewo */
tap(200,198,.35);
typeIn(document.getElementById('to1'),'jan.kowalski.budowlnka1987@gmail.com',.5,15);
tl.to('#to1',{x:-160,duration:1.2,ease:'none'},1.7);
tap(505,102,3.15);
tl.to('#cv1 .mh i',{scale:.9,duration:.08,yoyo:true,repeat:1},3.15);
/* odbicie: nie dostarczono */
tl.fromTo('#err',{opacity:0,y:-120},{opacity:1,y:0,duration:.5,ease:'back.out(1.6)'},3.75);
tl.to('#ph',{scale:1.16,y:120,rotationY:-3,duration:.8,ease:'power3.inOut'},3.85);
tl.fromTo('#ty',{backgroundColor:'rgba(194,54,47,0)'},{backgroundColor:'rgba(194,54,47,.55)',duration:.25,yoyo:true,repeat:3},4.7);
tl.to('#ph',{scale:1,y:0,rotationY:5,duration:.7,ease:'power3.inOut'},5.9);
tl.to('#err',{opacity:0,y:-80,duration:.35,ease:'expo.in'},5.9);
/* druga firma: krótki adres */
tl.to('#cv1',{x:-620,duration:.55,ease:'expo.inOut'},6.4);
tl.to('#cv2',{x:0,duration:.55,ease:'expo.inOut'},6.4);
tap(200,198,7.05);
typeIn(document.getElementById('to2'),'biuro@dachynowak.pl',7.2,17);
tap(505,102,8.5);
tl.to('#cv2 .mh i',{scale:.9,duration:.08,yoyo:true,repeat:1},8.5);
tl.fromTo('#ok',{opacity:0,y:-120},{opacity:1,y:0,duration:.5,ease:'back.out(1.6)'},9.2);
tl.to('#ph',{scale:1.1,y:90,duration:.7,ease:'power3.inOut'},9.2);
/* adres wylatuje z telefonu, zmienia się na krótki */
['#hk1','#hk2'].forEach((s,i)=>bOut(s,10.4+i*.05,{y:-60}));
tl.to('#ph',{rotationY:-40,x:-420,scale:.7,opacity:0,filter:'blur(8px)',duration:.7,ease:'expo.in'},10.4);
tl.fromTo('#big',{opacity:0,scale:.6,y:-300},{opacity:1,scale:1,y:0,duration:.6,ease:'expo.out'},10.7);
tl.to('#big',{opacity:0,scaleX:.4,filter:'blur(10px)',duration:.35,ease:'expo.in'},11.6);
tl.set('#big',{opacity:0},11.95);tl.fromTo('#big2',{opacity:0,scaleX:1.6,filter:'blur(10px)'},{opacity:1,scaleX:1,filter:'blur(0px)',duration:.5,ease:'expo.out'},11.9);
tl.to('#big2',{y:-460,scale:.7,duration:.7,ease:'power3.inOut'},12.7);
fIn('#f1',12.9);fIn('#f2',13.1);
tl.fromTo('#f3',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},13.7);
tl.fromTo('#f3b',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},14.0);
bIn('#f4',14.6);bIn('#lg',14.9,{y:20});
'''
sfx = [('click', .35, .06, .55), ('type', .5, 2.4, .4), ('click', 3.15, .06, .6), ('whoosh', 3.25, .5, .2), ('error', 3.75, .5, .5),
       ('whoosh', 6.4, .5, .22), ('click', 7.05, .06, .55), ('type', 7.2, 1.1, .4), ('click', 8.5, .06, .6), ('ding', 9.2, .6, .45),
       ('whoosh', 10.4, .6, .3), ('pop', 10.7, .14, .45), ('paper', 11.9, .4, .5), ('t_impact', 13.1, .8, .35)]
build('reel-mail', 'Długi mail gubi zapytania', 17, css, body, js, sfx, music=('monplaisir-red-hair-blue-sky', 2, .3))
