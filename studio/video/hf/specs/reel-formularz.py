import sys, shutil; sys.path.insert(0, __file__.replace('\\', '/').rsplit('/specs/', 1)[0])
from _base import build, HF
# «12 pól w formularzu?» (ОХВАТ, 16–17.12.2026). mg-styles: 03-isometric (prawdziwa izometria CSS 3D bez perspektywy,
# napisy położone na płaszczyznach, równoległy przejazd kamery) + 08-morph (wierzch przycisku zdejmuje się i składa
# w samolot → koło → karta powiadomienia, kolorowe plamy-przejścia). Klient = czerwona kulka skacze po schodach z pól
# formularza; na 6. polu rezygnuje i spada. v2: poprawki po jury #1 (rubric.md).
B = 60 / 128; P0 = .06
b = lambda k: round(P0 + k * B, 3)
W, SD, SH = 520, 170, 66          # schodek: szerokość (x), głębokość (y), wysokość (z)
A_LBL = ['Imię', 'Nazwisko', 'E-mail', 'Telefon', 'Firma', 'NIP', 'Adres', 'Kod pocztowy', 'Miasto', 'Skąd o nas wiesz?', 'Budżet', 'Wiadomość']
B_LBL = ['Imię', 'Telefon', 'W czym pomóc?']


def blk(i, k, top, cls='', w=W, sd=SD, sh=SH):
    h = (k + 1) * sh; y = -k * sd
    return (f'<div class="b {cls}" id="{i}" style="left:0;top:{y}px;width:{w}px;height:{sd}px">'
            f'<i class="f fr" style="width:{w}px;height:{h}px;transform:translateY({sd}px) rotateX(90deg)"></i>'
            f'<i class="f rt" style="width:{sd}px;height:{h}px;transform:translateX({w}px) rotateZ(90deg) rotateX(90deg)"></i>'
            f'<div class="f tp" style="width:{w}px;height:{sd}px;transform:translateZ({h}px)">{top}</div></div>')


def field(name):
    fs = 58 if len(name) <= 10 else 46
    return f'<b class="fl" style="font-size:{fs}px">{name}</b><i class="ln"></i>'


stA = ''.join(blk(f'a{k}', k, field(n)) for k, n in enumerate(A_LBL))
stB = ''.join(blk(f'q{k}', k, field(n)) for k, n in enumerate(B_LBL)) + blk('btn', 3, '<b class="bt">Wyślij</b>', 'red')
# 9 zbędnych pól spada przez czerwone pole (sylwetki)
FALL = [(-80, 0), (880, 1), (20, 2), (800, 3), (-140, 4), (940, 5), (100, 6), (840, 7), (-40, 8)]
fall = ''.join(f'<div class="fw" id="fw{j}" style="left:{x}px"><div class="iso sm">{blk(f"s{j}", 0, "", "sil", 360, 120, 70)}</div></div>' for x, j in FALL)

css = r'''
#bg{position:absolute;inset:0;background:radial-gradient(90% 60% at 50% 46%,#FBFBF9 0%,#EFEFEC 60%,#E4E4E0 100%)}
#cam{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0}
.iso{position:absolute;left:0;top:0;width:0;height:0;transform-style:preserve-3d;transform-origin:0 0;transform:rotateX(54.7356deg) rotateZ(45deg)}
.iso.sm{transform:rotateX(54.7356deg) rotateZ(45deg) scale(.8)}
.b{position:absolute;transform-style:preserve-3d}
.f{position:absolute;left:0;top:0;transform-origin:0 0;display:block}
.fr{background:linear-gradient(#DCDCD7,#CFCFCA)}.rt{background:linear-gradient(#C9C9C3,#BBBBB5)}
.tp{background:#FFFFFF;box-shadow:inset 0 0 0 1px rgba(17,18,19,.06);padding:30px 36px;font-family:'Jost',sans-serif;color:#111213}
.red .fr{background:#A52C26}.red .rt{background:#8C241F}.red .tp{background:#C2362F;box-shadow:none}
.sil .fr{background:#8E241F}.sil .rt{background:#771D19}.sil .tp{background:#A82C26;box-shadow:none}
.ghost .fr{background:#E9E9E5}.ghost .rt{background:#E1E1DC}.ghost .tp{background:#F6F6F3;box-shadow:none}
.fl{display:block;font-weight:600;letter-spacing:-.015em;white-space:nowrap;line-height:1.1}
.ln{position:absolute;left:36px;right:36px;bottom:28px;height:4px;background:#E3E3DE}
.bt{display:block;font-size:66px;font-weight:700;color:#FFFFFF;line-height:110px;text-align:center}
.shd{position:absolute;left:0;top:0;background:rgba(17,18,19,.22);filter:blur(30px)}
#bw{position:absolute;left:0;top:0;z-index:5}
#ball{position:absolute;left:-36px;top:-36px;width:72px;height:72px;border-radius:50%;
 background:radial-gradient(circle at 34% 30%,#F08A82 0%,#D6463E 38%,#A8251F 100%);box-shadow:0 6px 14px rgba(120,20,15,.25)}
#bs{position:absolute;left:-38px;top:-13px;width:76px;height:26px;border-radius:50%;background:rgba(17,18,19,.28);filter:blur(5px);z-index:4}
.L{z-index:20}
.n12{font-size:1.6em;line-height:0;vertical-align:-.08em}
#h1{top:150px;font-size:92px;font-weight:700;letter-spacing:-.03em;color:#111213}
#h2{top:292px;font-size:44px;font-weight:500;color:#4A4C50}
#cnt{position:absolute;left:0;width:1080px;top:160px;text-align:center;font-size:60px;font-weight:600;color:#111213;z-index:20;opacity:0;font-variant-numeric:tabular-nums}
#cnt .sl{display:inline-block;width:.72em;height:1.2em;overflow:hidden;vertical-align:top;text-align:center}
#cn{display:block;color:#B02E28}
#c1{top:290px;font-size:62px;font-weight:700;letter-spacing:-.02em;color:#111213;opacity:0}
#wipe{position:absolute;left:-60px;top:-60px;width:120px;height:120px;border-radius:50%;background:#C2362F;z-index:30;transform:scale(0)}
#fall{position:absolute;inset:0;z-index:31;overflow:hidden;visibility:hidden}
.fw{position:absolute;top:0}
#w1{top:760px;font-size:128px;font-weight:700;letter-spacing:-.035em;color:#FFFFFF;z-index:32;opacity:0;line-height:1.04;white-space:normal}
#mo{position:absolute;left:0;top:0;z-index:25;overflow:visible}
#endw{position:absolute;left:0;top:0;z-index:19;opacity:0}
#card{position:absolute;left:110px;top:700px;width:860px;height:330px;border-radius:26px;background:#FFFFFF;z-index:26;visibility:hidden;
 box-shadow:0 40px 90px rgba(17,18,19,.16);padding:44px 52px;color:#111213;overflow:hidden}
#cw{position:absolute;inset:0;background:#C2362F;transform-origin:100% 50%;z-index:3}
#card .ct{display:flex;align-items:center;gap:18px;font-size:30px;font-weight:600}
#card .ct i{width:22px;height:22px;border-radius:50%;background:#C2362F;display:block}
#rg{position:absolute;left:52px;top:44px;width:22px;height:22px;border-radius:50%;box-shadow:0 0 0 3px #C2362F;opacity:0}
#card .ct span{margin-left:auto;font-size:26px;font-weight:500;color:#77776F}
#card .cn{font-size:46px;font-weight:700;letter-spacing:-.02em;margin-top:26px}
#card .cm{font-size:34px;color:#4A4C50;margin-top:10px;line-height:1.3}
#e1{top:1240px;font-size:86px;font-weight:700;letter-spacing:-.03em;color:#111213;opacity:0}
#e2{top:1350px;font-size:44px;color:#4A4C50;opacity:0}
#e3{top:1560px;font-size:44px;font-weight:600;color:#B02E28;opacity:0}
#lg{position:absolute;left:420px;top:330px;width:240px;height:62px;opacity:0;z-index:20}
'''

body = f'''
<div id="bg"></div>
<div id="cam">
 <div class="iso" id="isoA"><div class="shd" id="shA"></div>{stA}</div>
 <div class="iso" id="isoB" style="visibility:hidden"><div class="shd" id="shB"></div>{stB}</div>
 <i id="bs"></i><div id="bw"><i id="ball"></i></div>
</div>
<div class="L" id="h1"><span class="r n12">12</span> pól w&nbsp;formularzu?</div>
<div class="L" id="h2">Sprawdźmy, czy klient dojdzie do końca.</div>
<div id="cnt">Pole <span class="sl"><b id="cn">1</b></span> z <span id="ct">12</span></div>
<div class="L" id="c1">Za długo. <span class="rd">Zamyka kartę.</span></div>
<div id="wipe"></div>
<div id="fall">{fall}</div>
<div class="L" id="w1">A&nbsp;gdyby<br>tylko 3&nbsp;pola?</div>
<svg id="mo" width="1080" height="1920" viewBox="0 0 1080 1920"><ellipse id="psh" cx="0" cy="0" rx="120" ry="26" fill="rgba(17,18,19,.3)" opacity="0" style="filter:blur(10px)"/><g id="mg"><path id="mp" fill="#C2362F" d=""/><path id="mp2" fill="#8E241F" d="M22,48 L150,-110 L70,110 Z" opacity="0"/></g></svg>
<div id="card"><i id="cw"></i><div class="ct"><i id="dot"></i><b id="rg"></b>Nowe zapytanie<span>teraz</span></div>
 <div class="cn">Marta, salon fryzjerski</div><div class="cm">„Dzień dobry, ile kosztuje strona<br>z&nbsp;cennikiem i&nbsp;rezerwacją?”</div></div>
<img id="lg" src="assets/szkico-lockup-dark.svg" alt="">
<div class="L" id="e1">Wystarczą 3&nbsp;pola.</div>
<div class="L" id="e2">Resztę dopytasz w&nbsp;rozmowie.</div>
<div class="L" id="e3">Wyślij komuś, kto ma 12 pól.</div>
'''

js = r'''
const B=60/128,P0=.06,b=k=>+(P0+k*B).toFixed(3);
const W=%W%,SD=%SD%,SH=%SH%,CA=Math.cos(54.7356*Math.PI/180),SA=Math.sin(54.7356*Math.PI/180),C45=Math.SQRT1_2;
const P=(x,y,z)=>[(x-y)*C45,(x+y)*C45*CA-z*SA];               // izometria: świat → ekran
const OA=[250,1500],OB=[200,1330], S=.74;                       // początki schodów (w #cam), skala kamery
gsap.set('#isoA',{left:OA[0],top:OA[1]});gsap.set('#isoB',{left:OB[0],top:OB[1]});
const stp=(o,k)=>{const p=P(W/2,-k*SD+SD/2,(k+1)*SH);return [o[0]+p[0],o[1]+p[1]]};
gsap.set('#shA',{x:-40,y:-12*SD+40,width:W+80,height:12*SD+60});gsap.set('#shB',{x:-40,y:-4*SD+40,width:W+80,height:4*SD+60});
const R=36;
const putBall=(pt,t)=>{tl.set('#bw',{x:pt[0],y:pt[1]-R},t);tl.set('#bs',{x:pt[0],y:pt[1],opacity:1,scale:1},t)};
const hop=(a,c,t,d=.34,hgt=160,sq=.8)=>{          // skok z a do c, lądowanie dokładnie w t
 const s=t-d,o={v:0};
 tl.to(o,{v:1,duration:d,ease:'none',onUpdate:()=>{const v=o.v,x=a[0]+(c[0]-a[0])*v,yb=a[1]+(c[1]-a[1])*v,arc=hgt*4*v*(1-v);
  gsap.set('#bw',{x,y:yb-R-arc});gsap.set('#bs',{x,y:yb,scale:1-.5*arc/Math.max(hgt,1),opacity:1-.6*arc/Math.max(hgt,1)})}},s);
 tl.fromTo('#ball',{scaleX:1.12,scaleY:.86},{scaleX:.9,scaleY:1.12,duration:Math.min(.12,d/2),ease:'power2.out',immediateRender:false},s);
 tl.to('#ball',{scaleX:1,scaleY:1,duration:Math.max(.04,d-.18),ease:'sine.inOut'},s+Math.min(.12,d/2));
 tl.to('#ball',{scaleX:2-sq,scaleY:sq,duration:.06,ease:'power2.in',transformOrigin:'50% 100%'},t-.02);
 tl.to('#ball',{scaleX:1,scaleY:1,duration:.3,ease:'elastic.out(1,.45)'},t+.04);
};
const roll=(v,t)=>{tl.set('#cn',{textContent:v},t);tl.fromTo('#cn',{yPercent:100},{yPercent:0,duration:.2,ease:'power3.out',immediateRender:false},t)};
gsap.set('#cam',{scale:S});
/* ---------- 0: hook, schody już stoją ---------- */
const TA=[...Array(12)].map((_,k)=>stp(OA,k));
const camAt=(pt,sy=1180)=>[540-S*pt[0],sy-S*pt[1]];
putBall(TA[0],0); gsap.set('#bw',{x:TA[0][0],y:TA[0][1]-R});gsap.set('#bs',{x:TA[0][0],y:TA[0][1]});
for(let k=0;k<12;k++)tl.fromTo('#a'+k,{z:-70},{z:0,duration:.5,ease:'power3.out'},k*.066);
tl.fromTo('#bw',{y:TA[0][1]-R-260},{y:TA[0][1]-R,duration:.2,ease:'power2.in'},0);
tl.fromTo('#bs',{scale:.4,opacity:.2},{scale:1,opacity:1,duration:.2,ease:'power2.in'},0);
tl.to('#ball',{scaleX:1.4,scaleY:.6,duration:.05,transformOrigin:'50% 100%'},.2);tl.to('#ball',{scaleX:1,scaleY:1,duration:.35,ease:'elastic.out(1,.4)'},.25);
tl.fromTo('#h1',{y:40,opacity:0},{y:0,opacity:1,duration:.4,ease:'expo.out'},0);tl.fromTo('#h2',{y:30,opacity:0},{y:0,opacity:1,duration:.4,ease:'expo.out'},.1);
const c0=camAt(TA[1],1300); gsap.set('#cam',{x:c0[0],y:c0[1]});
bOut('#h1',b(3)-.42,{y:-40,d:.36});bOut('#h2',b(3)-.38,{y:-30,d:.36});
tl.fromTo('#cnt',{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:'expo.out'},b(3)-.1);
/* ---------- wspinaczka 1 → 6; kamera jedzie równolegle, ciągle, bez obrotu ---------- */
for(let k=1;k<=5;k++){const t=b(2+k);hop(TA[k-1],TA[k],t);roll(String(k+1),t);}
const cA=camAt(TA[5],1000),c1=camAt(TA[7],1040);
tl.fromTo('#cam',{x:c0[0],y:c0[1]},{x:cA[0],y:cA[1],duration:b(7.2)-.6,ease:'sine.inOut',immediateRender:false},.6);
tl.to('#cam',{x:c1[0],y:c1[1],duration:.7,ease:'power2.inOut'},b(7.4));
// waha się na NIP, stopień NIP drży, kulka spada z odbiciami (każde 55% poprzedniego)
tl.to('#bw',{x:'+=7',duration:.07,ease:'sine.inOut',yoyo:true,repeat:5},b(8.3));
tl.to('#a5',{x:4,duration:.06,ease:'sine.inOut',yoyo:true,repeat:5},b(8.3));
tl.fromTo('#c1',{opacity:0,y:30,filter:'blur(12px)'},{opacity:1,y:0,filter:'blur(0px)',duration:.5,ease:'expo.out'},b(9));
const F0=b(9.3);
hop(TA[5],TA[3],F0+.36,.36,130,.7);hop(TA[3],TA[1],F0+.36+.28,.28,72,.66);hop(TA[1],TA[0],F0+.36+.28+.22,.22,40,.6);
const c2=camAt(TA[1],1180);
tl.to('#cam',{x:c2[0],y:c2[1],duration:.95,ease:'power2.inOut'},F0);
roll('1',F0+.86);
/* ---------- plama: czerwone koło z kulki zalewa kadr, przez nie spada 9 zbędnych pól ---------- */
const WT=b(12);
const wpA=[c2[0]+S*TA[0][0],c2[1]+S*(TA[0][1]-R)];
tl.set('#wipe',{x:wpA[0],y:wpA[1],scale:0},WT-.42);
tl.to('#wipe',{scale:40,duration:.42,ease:'expo.in'},WT-.42);
bOut('#c1',WT-.4,{y:-30,d:.3});tl.to('#cnt',{opacity:0,duration:.2},WT-.4);
tl.fromTo('#w1',{opacity:0,scale:.92},{opacity:1,scale:1,duration:.2,ease:'back.out(1.6)'},WT);
tl.to('#w1',{scale:1.05,duration:.9,ease:'none'},WT+.4);
tl.set('#fall',{visibility:'visible'},WT-.02);tl.set('#fall',{visibility:'hidden'},b(14));
document.querySelectorAll('.fw').forEach((el,j)=>{const rz=(j%2?1:-1)*(8+j*3);gsap.set(el,{y:-420});
 tl.fromTo(el,{y:-420,rotation:0},{y:2150,rotation:rz,duration:.82,ease:'power2.in',immediateRender:false},WT-.02+j*.066);});
/* za plamą: podmiana świata na 3 pola + przycisk */
const TB=[...Array(4)].map((_,k)=>stp(OB,k));
tl.set('#isoA',{visibility:'hidden'},WT+.1);tl.set('#isoB',{visibility:'visible'},WT+.1);
const camB=[540-S*(TB[1][0]+TB[2][0])/2,1200-S*(TB[1][1]+TB[2][1])/2];
tl.set('#cam',{x:camB[0],y:camB[1]},WT+.1);putBall(TB[0],WT+.1);
tl.set('#ct',{textContent:'3'},WT+.1);
const WE=b(14), PR=b(17);
bOut('#w1',WE-.38,{y:-40,d:.3});
tl.to('#wipe',{x:camB[0]+S*TB[0][0],y:camB[1]+S*(TB[0][1]-R),scale:.6,duration:.5,ease:'expo.inOut'},WE-.28);
tl.set('#wipe',{scale:0},WE+.22);
const camD=[camB[0]-20,camB[1]+10];
tl.to('#cam',{x:camD[0],y:camD[1],duration:PR-WE,ease:'sine.inOut'},WE);
tl.fromTo('#cnt',{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:'expo.out'},WE);
/* ---------- 3 pola: hop, hop, hop → przycisk ---------- */
for(let k=1;k<=3;k++){const t=b(14+k);hop(TB[k-1],TB[k],t);if(k<3)roll(String(k+1),t);}
tl.to('#btn',{z:-20,duration:.07,ease:'power2.in'},PR);tl.to('#btn',{z:0,duration:.3,ease:'elastic.out(1,.4)'},PR+.08);
tl.to('#cnt',{opacity:0,y:-20,duration:.25},PR+.05);
/* ---------- morf: wierzch przycisku zdejmuje się i składa w samolot → koło → karta ---------- */
const scrB=(x,y,z)=>{const p=P(x,y,z);return [camD[0]+S*(OB[0]+p[0]),camD[1]+S*(OB[1]+p[1])]};
const HB=4*SH, cen=scrB(W/2,-3*SD+SD/2,HB);
const rh=[[0,-3*SD],[W,-3*SD],[W,-2*SD],[0,-2*SD]].map(([x,y])=>{const q=scrB(x,y,HB);return [q[0]-cen[0],q[1]-cen[1]]});
const toPath=pts=>'M'+pts.map(p=>p[0].toFixed(1)+','+p[1].toFixed(1)).join(' L')+' Z';
const rr=(w,h,r)=>`M${-w/2+r},${-h/2} L${w/2-r},${-h/2} Q${w/2},${-h/2} ${w/2},${-h/2+r} L${w/2},${h/2-r} Q${w/2},${h/2} ${w/2-r},${h/2} L${-w/2+r},${h/2} Q${-w/2},${h/2} ${-w/2},${h/2-r} L${-w/2},${-h/2+r} Q${-w/2},${-h/2} ${-w/2+r},${-h/2} Z`;
const KITE='M-150,-10 L120,-120 L150,20 L-40,110 Z';
const PLANE='M-150,20 L150,-110 L70,110 L22,48 L-18,96 L-26,40 Z';
const CIRC='M0,-70 C39,-70 70,-39 70,0 C70,39 39,70 0,70 C-39,70 -70,39 -70,0 C-70,-39 -39,-70 0,-70 Z';
const M0=PR+.12;
gsap.set('#mp',{attr:{d:toPath(rh)}});gsap.set('#mg',{x:cen[0],y:cen[1],opacity:0});
tl.set('#mg',{opacity:1},M0);tl.set('#btn .tp',{opacity:0},M0);
// przycisk spłaszcza się do podłogi, wierzch (już SVG) unosi się i składa: romb → latawiec → samolot
tl.to(['#btn .fr','#btn .rt'],{height:8,duration:.22,ease:'power3.in'},M0);
tl.to('#btn .tp',{z:8,duration:.22,ease:'power3.in'},M0);tl.set('#btn',{visibility:'hidden'},M0+.22);
tl.to('#mp',{morphSVG:{shape:KITE},duration:.2,ease:'power2.in'},M0);
tl.to('#mp',{morphSVG:{shape:PLANE},duration:.2,ease:'power2.out'},M0+.2);tl.to('#mp2',{opacity:1,duration:.1},M0+.36);
tl.to('#mg',{scaleX:1.3,scaleY:.78,duration:.2,ease:'power2.in'},M0);
tl.to('#mg',{scaleX:1,scaleY:1,duration:.3,ease:'back.out(2)'},M0+.2);
tl.to('#ball',{opacity:0,scale:.3,duration:.18},M0);tl.to('#bs',{opacity:0,duration:.18},M0);
// lot wzdłuż osi izometrii (w górę-w prawo), potem łuk do środka; przechył ±15°
const FL=b(18),A0=cen,A1=[cen[0]+430,cen[1]-330],A2=[540,760],o2={v:0};
tl.to(o2,{v:1,duration:.62,ease:'power2.inOut',onUpdate:()=>{const v=o2.v,u=1-v;
 const x=u*u*A0[0]+2*u*v*A1[0]+v*v*A2[0], y=u*u*A0[1]+2*u*v*A1[1]+v*v*A2[1];
 gsap.set('#mg',{x,y,rotation:-15+30*v});gsap.set('#psh',{attr:{cx:x+40*v,cy:y+230-120*v},opacity:.9*(1-v*.6)})}},FL);tl.to('#psh',{opacity:0,duration:.2},FL+.62);
tl.to(['#q2','#q1','#q0'],{z:-90,duration:.2,stagger:.05,ease:'power2.in'},FL);tl.to('#cam',{y:'+=900',duration:.55,ease:'power3.in'},FL+.12);tl.set('#cam',{visibility:'hidden'},FL+.68);
// samolot zwija się w koło (obrót 360°, back.out)
const CT=b(19.3);
tl.to('#mp2',{opacity:0,duration:.08},CT);tl.to('#mp',{morphSVG:{shape:KITE},duration:.13,ease:'power2.in'},CT);tl.to('#mp',{morphSVG:{shape:CIRC},duration:.2,ease:'power2.out'},CT+.13);
tl.fromTo('#mg',{rotation:15},{rotation:360,duration:.42,ease:'back.out(2)',immediateRender:false},CT);
// koło spada, spłaszcza się w elipsę i rozciąga w kartę
const DT=b(20.15);
tl.to('#mg',{y:865,duration:.2,ease:'power2.in'},DT);
tl.to('#mg',{scaleX:1.6,scaleY:.5,duration:.08,ease:'power2.out'},DT+.2);
tl.to('#mp',{morphSVG:{shape:rr(860,330,26)},duration:.27,ease:'power3.inOut'},DT+.26);
tl.to('#mg',{scaleX:1,scaleY:1,duration:.27,ease:'power3.inOut'},DT+.26);
const CR=DT+.53;   // karta stoi (≈ b(21.5))
tl.set('#card',{visibility:'visible'},CR);tl.set('#mg',{opacity:0},CR+.02);
tl.to('#cw',{scaleX:0,duration:.2,ease:'power3.inOut'},CR+.03);
tl.fromTo('#card .ct,#card .cn,#card .cm',{opacity:0,y:18},{opacity:1,y:0,duration:.38,stagger:.06,ease:'expo.out'},CR+.08);
tl.fromTo('#card .ct i',{scale:0},{scale:1,duration:.36,ease:'back.out(3)'},CR+.1);
/* ---------- wniosek: żywy kadr do końca ---------- */
const EN=b(22.6);
tl.to('#card',{y:-70,duration:.7,ease:'power3.inOut'},EN-.2);
bIn('#e1',EN);bIn('#e2',b(23.3));bIn('#lg',b(23.8),{y:16});bIn('#e3',b(24.1),{y:30});
for(let k=22;k<=27;k++){tl.fromTo('#dot',{scale:1.3},{scale:1,duration:.3,ease:'power2.out',immediateRender:false},b(k));
 tl.fromTo('#rg',{scale:1,opacity:.6},{scale:2.4,opacity:0,duration:.45,ease:'power2.out',immediateRender:false},b(k));}
tl.to('#card',{y:-92,duration:%DUR%-EN-.5,ease:'sine.inOut'},EN+.5);
'''
DUR = round(b(24.1) + 1.35, 2)
js = js.replace('%W%', str(W)).replace('%SD%', str(SD)).replace('%SH%', str(SH)).replace('%DUR%', str(DUR))

F0 = b(9.3)
sfx = [('pop', .2, .14, .35), ('whoosh', 0, .5, .2), ('pop', b(3), .14, .3), ('pop', b(4), .14, .3), ('pop', b(5), .14, .3), ('pop', b(6), .14, .3), ('pop', b(7), .14, .3),
       ('question', b(8.3), .5, .3), ('stamp', b(9), .4, .3),
       ('boing', F0 + .36, .5, .38), ('t_tick', F0 + .64, .12, .35), ('t_tick', F0 + .86, .12, .3),
       ('whoosh', b(12) - .42, .6, .4), ('t_impact', b(12), .6, .45), ('whoosh', b(14) - .28, .6, .35),
       ('pop', b(15), .14, .32), ('pop', b(16), .14, .32), ('click', b(17), .08, .55),
       ('paper', b(17) + .12, .4, .3), ('whoosh', b(18), .6, .38), ('whoosh', b(18) + .12, .5, .25), ('pop', b(19.3) + .33, .14, .3), ('paper', b(20.15) + .26, .3, .3),
       ('t_bell', b(20.15) + .53, .8, .35), ('click', b(20.15) + .56, .08, .3), ('ding', b(22.6), .6, .3), ('pop', b(24.1), .14, .3)]
build('reel-formularz', '12 pól w formularzu?', DUR, css, body, js, sfx, music=('bauchamp-128-housecopter', 0, .32))
d = HF / 'reel-formularz'
shutil.copy(HF.parents[4] / 'herk-edit-kit/node_modules/gsap/dist/MorphSVGPlugin.min.js', d / 'assets')
h = (d / 'index.html').read_text(encoding='utf-8')
h = h.replace('<script src="assets/gsap.min.js"></script>', '<script src="assets/gsap.min.js"></script>\n<script src="assets/MorphSVGPlugin.min.js"></script>\n<script>gsap.registerPlugin(MorphSVGPlugin)</script>', 1)
(d / 'index.html').write_text(h, encoding='utf-8')
