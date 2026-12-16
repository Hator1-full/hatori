import sys; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, cursor
items = [('Wersja na telefon', 'Najpierw projekt na ekran telefonu.'), ('Podstawy SEO', 'Tytuły, opisy, mapa strony dla Google.'),
         ('Cookies i&nbsp;RODO', 'Baner zgód i&nbsp;polityka prywatności.'), ('Samodzielne zmiany', 'Ceny i&nbsp;godziny zmieniasz sam.'),
         ('Działający formularz', 'Zapytania trafiają na Twój e-mail.'), ('Domena', 'Rejestracja domeny w&nbsp;cenie.')]
css = r'''
#hk1{top:120px;font-size:84px;font-weight:600;letter-spacing:-.02em}
#hk2{top:222px;font-size:96px;font-weight:700;letter-spacing:-.03em;color:#B02E28}
#wrap{position:absolute;inset:0;perspective:2200px;perspective-origin:50% 60%}
#bx{position:absolute;left:330px;top:1160px;width:420px;height:300px;transform-style:preserve-3d}
.fc{position:absolute;background:#2A2C2F;box-shadow:inset 0 0 0 1px rgba(247,247,245,.08)}
#fr{left:0;top:0;width:420px;height:300px;color:#F7F7F5;text-align:center}
#fr b{display:block;font-size:34px;font-weight:600;margin-top:110px}#fr span{display:block;font-size:52px;font-weight:700;color:#E8675F;margin-top:6px}
#bk{left:0;top:0;width:420px;height:300px}
#lf,#rt{left:60px;top:0;width:300px;height:300px;background:#202224}
#bt{left:0;top:0;width:420px;height:300px;background:#18191A}
.fl{position:absolute;left:0;top:-150px;width:420px;height:150px;background:#34363A;transform-origin:50% 100%}
#tp1{position:absolute;left:190px;top:-150px;width:40px;height:300px;background:#C2362F;transform-origin:50% 100%}
.cd{position:absolute;left:190px;top:880px;width:700px;height:220px;background:#FFFFFF;border-radius:4px;box-shadow:0 30px 70px rgba(17,18,19,.18);padding:44px 48px;opacity:0}
.cd b{display:block;font-size:46px;font-weight:600}.cd span{display:block;font-size:30px;color:#56585B;margin-top:12px}
.ck{display:inline-block;width:26px;height:14px;border-left:5px solid #B02E28;border-bottom:5px solid #B02E28;transform:translateY(-8px) rotate(-45deg);margin-right:24px}
#sh{position:absolute;left:240px;top:1640px;width:600px;height:60px;border-radius:50%;background:rgba(17,18,19,.16);filter:blur(18px)}
#f1{top:300px;font-size:92px;font-weight:700;letter-spacing:-.03em;opacity:0}
#f3{top:1390px;font-size:52px;color:#56585B;opacity:0}
#f4{top:1470px;font-size:52px;color:#56585B;opacity:0}
#f5{top:1620px;font-size:50px;font-weight:600;opacity:0}
#lg{position:absolute;left:420px;top:1730px;width:240px;height:62px;opacity:0}
'''
cards = ''.join(f'<div class="cd" id="c{i}"><b><i class="ck"></i>{a}</b><span>{b}</span></div>' for i, (a, b) in enumerate(items))
body = f'''
<div class="light">
 <div class="L" id="hk1">Strona za 499&nbsp;zł.</div>
 <div class="L" id="hk2">Co dokładnie dostajesz?</div>
 <div class="L" id="f1">Wszystko w&nbsp;cenie.</div>
 <i id="sh"></i>
 <div id="wrap"><div id="bx">
  <div class="fc" id="bt"></div><div class="fc" id="bk"></div><div class="fc" id="lf"></div><div class="fc" id="rt"></div>
  <div class="fc" id="fr"><b>Landing page</b><span>499 zł</span></div>
  <div class="fl" id="fl1"></div><div class="fl" id="fl2"></div><i id="tp1"></i>
 </div></div>
 {cards}
 <div class="L" id="f3">Cenę znasz przed startem.</div>
 <div class="L" id="f4">Strona gotowa do tygodnia.</div>
 <div class="L" id="f5">Bezpłatna konsultacja: link w&nbsp;bio</div>
 <img id="lg" src="assets/szkico-lockup-dark.svg" alt="">
 {cursor()}
</div>
'''
js = r'''
gsap.set('#fr',{z:150});gsap.set('#bk',{rotationY:180,z:-150});gsap.set('#lf',{rotationY:-90,x:-210});gsap.set('#rt',{rotationY:90,x:210});
gsap.set('#bt',{rotationX:90,y:150});
tl.fromTo('#fl1',{z:150,rotationX:90},{z:150,rotationX:90,duration:.01},0);
tl.fromTo('#fl2',{z:-150,rotationX:-90},{z:-150,rotationX:-90,duration:.01},0);
tl.fromTo('#tp1',{rotationX:90,z:0,y:0},{rotationX:90,z:0,y:0,duration:.01},0);
tl.fromTo('#bx',{rotationX:-24,rotationY:34,scale:1.4},{rotationX:-30,rotationY:14,scale:1.4,duration:2,ease:'sine.inOut'},0);
/* kursor przecina taśmę, klapy się otwierają */
tl.fromTo('#cur',{opacity:0,x:760,y:1640},{opacity:1,duration:.25},.3);
mv('#cur',545,1010,.4,.7);clk('#cur','#rip',1.15);
tl.to('#tp1',{scaleY:0,duration:.25,ease:'power2.in'},1.2);
tl.to('#cur',{opacity:0,x:700,y:1500,duration:.4},1.3);
tl.to('#fl1',{rotationX:-40,duration:.6,ease:'back.out(1.6)'},1.35);
tl.to('#fl2',{rotationX:40,duration:.6,ease:'back.out(1.6)'},1.45);
tl.to('#bx',{rotationX:-38,rotationY:6,duration:.8,ease:'power3.inOut'},1.4);
/* sześć rzeczy wylatuje z pudełka i układa się w listę */
const N=6;for(let i=0;i<N;i++){const t=2.1+i*1.05;
 tl.fromTo('#c'+i,{opacity:0,y:360,scale:.3,rotationX:70},{opacity:1,y:0,scale:1,rotationX:0,duration:.5,ease:'expo.out'},t);
 tl.to('#c'+i,{y:-470+i*96,scale:.5,boxShadow:'0 6px 16px rgba(17,18,19,.08)',duration:.5,ease:'power3.inOut'},t+.7);
 tl.to('#c'+i+' span',{opacity:0,duration:.2},t+.7);}
/* zamknięcie: lista na środek, pudełko znika */
['#hk1','#hk2'].forEach((s,i)=>bOut(s,8.6+i*.05,{y:-60}));
tl.to(['#bx','#sh'],{y:500,opacity:0,duration:.7,ease:'expo.in'},8.6);
for(let i=0;i<N;i++)tl.to('#c'+i,{y:-430+i*130,scale:.8,duration:.7,ease:'power3.inOut'},8.75+i*.03);
tl.fromTo('#f1',{opacity:0,y:40,filter:'blur(12px)'},{opacity:1,y:0,filter:'blur(0px)',duration:.7,ease:'expo.out'},9.1);
tl.fromTo('#f3',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},10.2);
tl.fromTo('#f4',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'expo.out'},11.0);
bIn('#f5',12.0);bIn('#lg',12.3,{y:20});
'''
sfx = [('click', 1.15, .06, .6), ('snip', 1.2, .3, .5), ('paper', 1.35, .35, .5)] + [('pop', round(2.1 + i * 1.05, 2), .14, .45) for i in range(6)] + \
      [('ding', 8.4, .6, .35), ('whoosh', 8.55, .6, .25), ('stamp', 9.1, .4, .35)]
build('reel-499', 'Co dostajesz za 499 zł', 14.5, css, body, js, sfx, music=('lardon-robotic-faith', 5, .26))
