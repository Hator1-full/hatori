import sys, json, shutil; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, vo, wt, subs, subs_js, vo_attach, SUB_CSS, HF
# PRÓBA, kierunek A „Przedmiot”: «Kliknij ten przycisk.» Fotorealistyczny przycisk (studio/tools/blender_przedmiot.py) okazuje się obrazkiem na stronie hydraulika.
# assets-przycisk/: btn.mp4 (najazd kamery), phone.jpg (telefon na betonie, ekran czarny), odcisk1–3.png (studio/tools/make_odcisk.py).
L, T, end = vo('reel-przycisk', 'p', [.16, .16, .22, .2, .22, 0])
DUR = round(end + 1.7, 2)
A = dict(klik=wt(L, T, 0, 'kliknij'), prz=wt(L, T, 0, 'przycisk'), no=wt(L, T, 1, 'no'), smi=wt(L, T, 1, 'śmiało'), moc=wt(L, T, 1, 'mocniej'), nic=wt(L, T, 2, 'nic'), obr=wt(L, T, 2, 'obrazek'),
         kl4=wt(L, T, 3, 'klient'), klk=wt(L, T, 3, 'klika'), num=wt(L, T, 3, 'numer'), wkl=wt(L, T, 3, 'wkleił'), zdj=wt(L, T, 3, 'zdjęcie'),
         on=wt(L, T, 4, 'on'), pow=wt(L, T, 4, 'powie'), zad=wt(L, T, 4, 'zadzwoni'), nas=wt(L, T, 4, 'następnego'),
         otw=wt(L, T, 5, 'otwórz'), tel=wt(L, T, 5, 'telefonie'), kl6=wt(L, T, 5, 'kliknij'), nu6=wt(L, T, 5, 'numer'), dzw=wt(L, T, 5, 'dzwoni'))
SX, SY, SW, SH = 223, 115, 636, 1324   # ekran telefonu w kadrze (pomiar z phone.jpg: szkło 212–868 × 104–1449)
css = SUB_CSS + '#sub{color:#F7F7F5;text-shadow:0 2px 18px rgba(0,0,0,.45)}#sub b.k{color:#FF8D83}' + r'''
#pl{position:absolute;inset:0;background:#8d8c84}#pl img{position:absolute;inset:0;width:1080px;height:1920px}
#scr{position:absolute;left:SXpx;top:SYpx;width:SWpx;height:SHpx;border-radius:88px;overflow:hidden;background:#fff;transform:translateZ(0)}
#gl{position:absolute;inset:0;border-radius:88px;background:linear-gradient(115deg,rgba(255,248,232,.13) 0,rgba(255,248,232,.05) 30%,rgba(255,255,255,0) 46%);box-shadow:inset 0 0 0 2px rgba(0,0,0,.5)}
.pg{position:absolute;inset:0;background:#F6F7F8;color:#13202B}
.sb{position:absolute;left:0;right:0;top:0;height:84px;font-size:27px;font-weight:600;line-height:92px;padding:0 54px;display:flex;justify-content:space-between}
.url{position:absolute;left:34px;right:34px;top:92px;height:70px;border-radius:35px;background:#E6E9EC;color:#3B4853;font-size:30px;font-weight:500;line-height:68px;text-align:center}
#p1 .hd{position:absolute;left:0;right:0;top:182px;height:104px;background:#1D4E79;color:#fff;font-size:40px;font-weight:700;line-height:104px;padding-left:36px}#p1 .hd i{position:absolute;right:36px;top:34px;width:46px;height:36px;border-top:6px solid #fff;border-bottom:6px solid #fff}#p1 .hd i:after{content:'';position:absolute;left:0;right:0;top:9px;height:6px;background:#fff}
#p1 h2{position:absolute;left:36px;top:326px;font-size:68px;line-height:1.02;font-weight:700;letter-spacing:-.03em}
#p1 p{position:absolute;left:36px;right:36px;top:1122px;font-size:33px;line-height:1.35;color:#465561}
#vid{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0;z-index:5;overflow:hidden}#vid video{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
#tab{position:absolute;left:0;right:0;top:1556px;height:114px;background:#F4F1EA;color:#14181C;font-size:92px;font-weight:700;line-height:110px;text-align:center;letter-spacing:.01em;opacity:0}
#menu{position:absolute;left:336px;top:940px;width:410px;border-radius:26px;background:rgba(250,250,250,.97);box-shadow:0 30px 70px rgba(10,20,30,.42);font-size:35px;font-weight:500;color:#13202B;z-index:8;opacity:0;transform-origin:50% 0}#menu div{height:88px;line-height:88px;padding:0 34px}#menu div+div{box-shadow:0 -1px 0 rgba(20,30,40,.12)}
#p2 .q{position:absolute;left:36px;right:36px;top:196px;height:92px;border-radius:46px;box-shadow:0 0 0 2px rgba(20,30,40,.14),0 8px 24px rgba(20,30,40,.08);background:#fff;font-size:36px;line-height:90px;padding-left:40px;color:#13202B}
.rs{position:absolute;left:36px;right:36px;height:238px;border-radius:22px;background:#fff;box-shadow:0 10px 30px rgba(20,30,40,.09);padding:28px 30px}.rs b{display:block;font-size:42px;font-weight:700;letter-spacing:-.02em}.rs span{display:block;font-size:29px;color:#566570;margin-top:2px}.rs u{position:absolute;left:30px;bottom:28px;height:68px;border-radius:34px;background:#157347;color:#fff;text-decoration:none;font-size:31px;font-weight:600;line-height:67px;padding:0 34px}
#p3{background:linear-gradient(#14352A,#0B1F18);color:#fff;text-align:center}#p3 .n{position:absolute;left:0;right:0;top:300px;font-size:62px;font-weight:700;letter-spacing:-.02em}#p3 .s{position:absolute;left:0;right:0;top:384px;font-size:36px;color:#B9D3C7}
#p3 .av{position:absolute;left:225px;top:520px;width:200px;height:200px;border-radius:50%;background:#2E7D5B;font-size:84px;font-weight:700;line-height:196px}.wv{position:absolute;left:225px;top:520px;width:200px;height:200px;border-radius:50%;box-shadow:0 0 0 5px rgba(126,214,172,.8);opacity:0}
#p3 .end{position:absolute;left:265px;top:1080px;width:120px;height:120px;border-radius:50%;background:#D23B33}#p3 .end svg{position:absolute;left:28px;top:28px}
#p4{background:#fff}#p4 .big{position:absolute;left:0;right:0;top:470px;text-align:center;font-size:52px;font-weight:700;letter-spacing:-.02em}#p4 .no{position:absolute;left:50px;right:50px;top:590px;height:150px;border-radius:16px;background:#EEF1F3;font-size:66px;font-weight:700;line-height:148px;text-align:center;letter-spacing:.01em;color:#13202B}#p4 .ln2{position:absolute;left:50px;height:22px;border-radius:11px;background:#E7EBEE}
.tap{position:absolute;left:0;top:0;width:130px;height:130px;margin:-65px 0 0 -65px;border-radius:50%;background:rgba(255,255,255,.42);box-shadow:0 0 0 4px rgba(255,255,255,.75),0 8px 30px rgba(0,0,0,.35);opacity:0;z-index:30}
.fp{position:absolute;width:190px;height:236px;margin:-118px 0 0 -95px;opacity:0;z-index:24}.fp img{width:100%;height:100%;display:block}
#hook{position:absolute;left:0;width:1080px;top:196px;text-align:center;z-index:20;font-weight:700;letter-spacing:-.035em;line-height:1;color:#111213;font-size:128px}
#shade{position:absolute;left:0;right:0;bottom:0;height:640px;background:linear-gradient(rgba(16,16,14,0),rgba(16,16,14,.62) 52%);z-index:22}
#lg{position:absolute;left:300px;top:560px;width:480px;z-index:41;opacity:0}#cta{position:absolute;left:0;width:1080px;top:740px;text-align:center;z-index:41;font-size:56px;font-weight:600;letter-spacing:-.02em;color:#F7F7F5;opacity:0}#ov{position:absolute;inset:0;background:#111213;opacity:0;z-index:40}
'''.replace('SXpx', f'{SX}px').replace('SYpx', f'{SY}px').replace('SWpx', f'{SW}px').replace('SHpx', f'{SH}px')
FPS = [(560, 900, -12), (470, 1010, 9), (640, 985, 24), (545, 1070, -4), (600, 850, 14), (430, 905, -26)]
SB = '<div class="sb"><span>18:07</span><span>82%</span></div>'
body = f'''
<div id="pl"><img src="assets/img/phone.jpg" alt=""></div>
<div id="scr">
 <div class="pg" id="p4">{SB}<div class="url" id="u4"></div><div class="ln2" style="top:196px;width:536px;height:220px;border-radius:16px"></div><div class="big">Twoja firma</div><div class="no">600 000 000</div><div class="ln2" style="top:800px;width:550px"></div><div class="ln2" style="top:846px;width:470px"></div><div class="ln2" style="top:892px;width:510px"></div></div>
 <div class="pg" id="p2">{SB}<div class="q">hydraulik Śrem</div>
  <div class="rs" style="top:336px"><b>Hydro Serwis</b><span id="was">Śrem i okolice</span><u style="background:#8A969E">Strona</u></div>
  <div class="rs" style="top:602px" id="r2"><b>Rura i Syn</b><span>Śrem, otwarte do 20:00</span><u>Zadzwoń</u></div>
  <div class="rs" style="top:868px"><b>Woda bez Przygód</b><span>Śrem, otwarte do 18:00</span><u>Zadzwoń</u></div></div>
 <div class="pg" id="p1">{SB}<div class="url">hydroserwis.example</div><div class="hd">Hydro Serwis<i></i></div><h2>Rura pękła?<br>Dzwoń!</h2><p>Awarie, montaż, wymiana pieców. Śrem i&nbsp;okolice.</p></div>
 <div class="pg" id="p3"><div class="sb"><span>18:08</span><span>82%</span></div><div class="n">Rura i Syn</div><div class="s">dzwonię…</div><i class="wv"></i><i class="wv"></i><i class="wv"></i><div class="av">R</div><div class="end"><svg width="64" height="64" viewBox="0 0 24 24"><path d="M3 14c5-4 13-4 18 0l-2 3-4-1v-3c-2-.6-4-.6-6 0v3l-4 1z" fill="#fff"/></svg></div></div>
 <div id="gl"></div>
</div>
<div id="vid"><video id="bv" class="clip" data-start="0" data-duration="VDUR" data-track-index="2" muted playsinline src="assets/btn.mp4"></video><div id="tab">600 000 000</div></div>
<div id="menu"><div>Zapisz obraz</div><div>Udostępnij obraz</div></div>
<div id="shade"></div>
{''.join(f'<div class="fp" id="f{i}" style="left:{x}px;top:{y}px;transform:rotate({r}deg)"><img src="assets/img/odcisk{i%3+1}.png" alt=""></div>' for i, (x, y, r) in enumerate(FPS))}
<i class="tap" id="tp"></i>
<div id="hook">Kliknij<br>ten przycisk.</div>
<div id="ov"></div><img id="lg" src="assets/szkico-lockup-light.svg" alt=""><div id="cta">Darmowy test: szkico.pl/test</div>
{subs(L, {'kliknij', 'mocniej', 'obrazek', 'zdjęcie', 'następnego', 'dzwoni'})}
'''.replace('VDUR', str(DUR))
js = subs_js(L, T) + f'const A={json.dumps(A)},DUR={DUR},SX={SX},SY={SY},SW={SW};' + r'''
gsap.set('#p2,#p3,#p4',{opacity:0});
const tap=(x,y,t)=>{tl.set('#tp',{x,y},t-.14);tl.fromTo('#tp',{opacity:0,scale:1.5},{opacity:1,scale:.82,duration:.13,ease:'power3.in',immediateRender:false},t-.13);tl.to('#tp',{opacity:0,scale:1.25,duration:.3,ease:'power2.out'},t+.05)};
const pr=(i,x,y,t)=>{tap(x,y,t);tl.to('#f'+i,{opacity:.85,duration:.05},t+.04);tl.to('#f'+i,{opacity:.5,duration:.8},t+.1)};
const FP=FPSJ;
/* 1: widz klika w szybę, zostają odciski */
[A.no+.1,A.smi+.12,A.moc+.02,A.moc+.24,A.moc+.44,A.moc+.62].forEach((t,i)=>pr(i,FP[i][0],FP[i][1],t));
tl.to('#hook',{opacity:0,y:-40,duration:.25,ease:'power2.in'},A.nic-.1);
/* 2: cały kadr to obrazek na stronie */
const S=.538,VX=SX+34,VY=SY+478-520*S;
tl.fromTo('#vid',{x:0,y:0,scale:1,clipPath:'inset(0px 0px 0px 0px round 0px)'},{x:VX,y:VY,scale:S,clipPath:'inset(520px 0px 250px 0px round 26px)',duration:.95,ease:'expo.inOut',immediateRender:false},A.obr-.42);
FP.forEach((f,i)=>tl.to('#f'+i,{x:VX+f[0]*S-f[0],y:VY+f[1]*S-f[1],scale:S,opacity:0,duration:.8,ease:'expo.inOut'},A.obr-.42));
tl.to('#tab',{opacity:1,duration:.25},A.obr-.12);
/* 3: klient klika w zdjęcie: zamiast telefonu menu „Zapisz obraz” */
const cx=VX+540*S,cy=VY+1000*S;
[[cx-26,cy,A.klk],[cx+20,cy+22,A.klk+.3],[cx+40,VY+1613*S,A.num+.05]].forEach(q=>tap(...q));
tl.set('#tp',{x:cx+30,y:VY+1613*S},A.wkl-.12);tl.fromTo('#tp',{opacity:0,scale:1.5},{opacity:1,scale:.8,duration:.16,ease:'power3.in',immediateRender:false},A.wkl-.1);tl.to('#tp',{opacity:0,duration:.25},A.zdj+.35);
tl.fromTo('#menu',{opacity:0,scale:.7,y:-20},{opacity:1,scale:1,y:0,duration:.32,ease:'back.out(1.5)',immediateRender:false},A.zdj-.05);
/* 4: wraca do wyników i dzwoni do następnego */
const out=A.on+.05;tl.to('#menu',{opacity:0,scale:.9,duration:.15},out-.05);
tl.set('#p2',{opacity:1},out);tl.fromTo('#p2',{x:-190},{x:0,duration:.5,ease:'power3.out',immediateRender:false},out);
tl.to('#p1',{x:650,duration:.5,ease:'power3.inOut'},out);tl.to('#vid',{x:VX+650,duration:.5,ease:'power3.inOut'},out);
tl.fromTo('#vid',{clipPath:`inset(520px ${1080-(SX+SW-VX)/S}px 250px 0px round 26px)`},{clipPath:`inset(520px ${1080-(SX+SW-VX-650)/S}px 250px 0px round 26px)`,duration:.5,ease:'power3.inOut',immediateRender:false},out);tl.set('#vid',{opacity:0},out+.5);
tap(SX+150,SY+602+176,A.zad+.12);tl.fromTo('#r2',{scale:1},{scale:.97,duration:.09,yoyo:true,repeat:1,immediateRender:false},A.zad+.1);
tl.set('#p3',{opacity:1},A.zad+.22);tl.fromTo('#p3',{clipPath:'circle(0px at 150px 778px)'},{clipPath:'circle(1500px at 150px 778px)',duration:.55,ease:'power2.inOut',immediateRender:false},A.zad+.22);
document.querySelectorAll('.wv').forEach((w,i)=>[0,1].forEach(k=>tl.fromTo(w,{opacity:.9,scale:1},{opacity:0,scale:2.3,duration:1,ease:'power1.out',immediateRender:false},A.nas-.1+i*.33+k*1)));
/* 5: teraz Ty */
const n=T[5]-.12;tl.fromTo('#p4',{opacity:1,y:1330},{opacity:1,y:0,duration:.55,ease:'expo.out',immediateRender:false},n);tl.set('#p4',{zIndex:6},n-.01);
typeIn(document.querySelector('#u4'),'twojafirma.pl',A.otw+.1,14);
tap(SX+325,SY+665,A.nu6+.05);tl.to('#p4 .no',{backgroundColor:'#D9E0E5',duration:.08},A.nu6+.06);tl.to('#p4 .no',{backgroundColor:'#EEF1F3',duration:.5},A.nu6+.2);
/* 6: logo */
const e=T[5]+LD[5]+.12;tl.to('#ov',{opacity:1,duration:.35},e);tl.fromTo('#lg',{opacity:0,y:36},{opacity:1,y:0,duration:.6,ease:'expo.out'},e+.05);tl.fromTo('#cta',{opacity:0,y:36},{opacity:1,y:0,duration:.6,ease:'expo.out'},e+.17);
'''.replace('FPSJ', json.dumps(FPS))
taps = [A['no'] + .1, A['smi'] + .12, A['moc'] + .02, A['moc'] + .24, A['moc'] + .44, A['moc'] + .62]
sfx = [('t_tick', 0, .2, .7)] + [('t_tick', round(t, 2), .2, .9) for t in taps] + [('whoosh', round(A['obr'] - .2, 2), .6, .4), ('paper', round(A['obr'] + .3, 2), .22, .5)] + [
      ('t_tick', round(t, 2), .2, .7) for t in (A['klk'], A['klk'] + .3, A['num'] + .05)] + [('pop', round(A['zdj'] - .02, 2), .14, .5), ('whoosh', round(A['on'] + .1, 2), .5, .26), ('click', round(A['zad'] + .12, 2), .06, .8),
      ('es_ring', round(A['nas'] - .1, 2), 1.0, .42), ('whoosh', round(T[5] - .1, 2), .5, .26), ('click', round(A['nu6'] + .05, 2), .06, .8), ('t_bell', round(T[5] + L[5]['dur'] + .15, 2), .5, .25)]
for i in range(6): sfx.append(('type', round(A['otw'] + .12 + i * .15, 2), .1, .3))
build('reel-przycisk', 'Kliknij ten przycisk', DUR, css, body, js, sfx, music=('loyalty-walking-shoes', 5.0, .34), imgs=[f'studio/video/hf/assets-przycisk/{n}' for n in ('phone.jpg', 'odcisk1.png', 'odcisk2.png', 'odcisk3.png')])
shutil.copy(HF / 'assets-przycisk/btn.mp4', HF / 'reel-przycisk/assets/')
h = HF / 'reel-przycisk/index.html'; s = h.read_text(); st = round(A['obr'] - .1, 2)  # muzyka wchodzi dopiero z odkryciem
s = s.replace(f'id="mu" class="clip" data-start="0" data-duration="{DUR}"', f'id="mu" class="clip" data-start="{st}" data-duration="{round(DUR - st, 2)}"'); assert f'data-start="{st}"' in s; h.write_text(s)
vo_attach('reel-przycisk', 'reel-przycisk', 'p', L, T)
print('DUR', DUR, 'wideo do', A['obr'] + .55, A)
