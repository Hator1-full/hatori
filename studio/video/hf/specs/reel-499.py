import sys; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build, cursor
# v2 (16.12.2026, владелец: «скучно, мало анимаций, моушн-графики»): коробка → камера ныряет внутрь → телефон
# раскрывается на весь кадр → 6 пунктов оживают внутри телефона (живой интерфейс + курсор) → красная метка
# «w cenie» заливает кадр → сжимается в кнопку. Музыка 140 BPM, события на долях (B = 0.4286 с).
B = 60 / 140
NB = '&nbsp;'
CARDS = [('Mycie i&nbsp;piana', 'od 199&nbsp;zł', 'mycie-800.webp'), ('Wnętrze', 'od 349&nbsp;zł', 'wnetrze-800.webp'),
         ('Korekta lakieru', 'od 899&nbsp;zł', 'korekta-lakieru-800.webp')]
LABELS = ['Wersja na telefon', 'Podstawy SEO', 'Cookies i&nbsp;RODO', 'Ceny zmieniasz sam', 'Działający formularz', 'Domena']
RES = [('autospa-centrum.pl', 'Auto Spa Centrum'), ('myjnia-express.pl', 'Myjnia Express'),
       ('detailing-studio.pl', 'Detailing Studio'), ('polysk-detailing.pl', 'Połysk Detailing')]
PRICES = [('Mycie i&nbsp;piana', '199'), ('Wnętrze', '349'), ('Korekta lakieru', '899')]
PEN = '<svg width="34" height="34" viewBox="0 0 34 34"><path d="M6 26l2-7L22 5l7 7-14 14-7 2z" fill="none" stroke="#111213" stroke-width="2.6" stroke-linejoin="round"/><path d="M19 8l7 7" stroke="#111213" stroke-width="2.6"/></svg>'
TICK = '<svg viewBox="0 0 36 32"><path d="M4 16l9 9L32 5" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def odo(num, cls='dg'):
    col = ''.join(f'<i>{d % 10}</i>' for d in range(30))
    return ''.join(f'<span class="{cls}"><span class="col">{col}</span></span>' for _ in num)


HERO_D = 'transform:translate(0px,-60px);clip-path:inset(0px 0px 355px 0px)'
TX_D = 'transform:translate(0px,-60px) scale(.36)'


def card_d(k):
    return f'transform:translate({14 + k * 168 - 24}px,{292 - (704 + k * 122)}px) scale(.33)'


def site(pre=''):
    """Strona Połysk (projekt koncepcyjny): w CSS wersja mobilna, inline — stan «desktop na telefonie»; JS zdejmuje transformacje."""
    i = (lambda s: f' id="{s}"') if pre != 'm' else (lambda s: '')
    cards = ''.join(f'<div class="cd2"{i(f"cd{k}")} style="top:{704 + k * 122}px;transform-origin:0 0;{card_d(k)}">'
                    f'<img src="assets/img/{im}" alt=""><b>{a}</b><span>{p}</span></div>' for k, (a, p, im) in enumerate(CARDS))
    return f'''<div class="sA"{i("sA")}>
 <div class="hero"{i("hbg")} style="{HERO_D}"><img src="assets/img/polerowanie-800.webp" alt=""><u></u></div>
 <div class="htx"{i("htx")} style="transform-origin:0 0;{TX_D}"><span class="hp">Projekt koncepcyjny</span><div class="ht">Lakier jak lustro.</div><div class="hb">Zarezerwuj</div></div>
 <i class="nbg"{i("nbg")} style="transform-origin:0 0;transform:scaleY(.3333)"></i>
 <div class="nav"{i("ntx")} style="transform-origin:0 0;transform:scale(.3333)"><b>Połysk</b><i class="bg"{i("bg")}><i></i><i></i><i></i></i></div>
 <span class="lk"{i("lks")}>Usługi&nbsp;&nbsp;Cennik&nbsp;&nbsp;Kontakt</span>
 {cards}
</div>'''


css = r'''
#hk1{top:150px;font-size:80px;font-weight:600;letter-spacing:-.02em}
#hk2{top:250px;font-size:98px;font-weight:700;letter-spacing:-.03em}
.lb{z-index:6;top:140px;font-size:84px;font-weight:700;letter-spacing:-.03em;opacity:0}
#slots{z-index:6;position:absolute;left:388px;top:278px;width:304px;height:34px;display:flex;gap:20px}
.sl{position:relative;width:34px;height:34px;border-radius:6px;background:rgba(17,18,19,.12);opacity:0}
.sl b{position:absolute;inset:0;border-radius:6px;background:#C2362F;color:#fff;padding:8px 6px;transform:scale(0)}
.sl svg,.tk svg{display:block;width:100%;height:100%}
/* pudełko */
#wrap{position:absolute;inset:0;perspective:2200px;perspective-origin:540px 970px}
#bx{position:absolute;left:540px;top:1000px;width:0;height:0;transform-style:preserve-3d}
.fc{position:absolute;background:#2A2C2F;box-shadow:inset 0 0 0 1px rgba(247,247,245,.07)}
#fr{left:-290px;top:-180px;width:580px;height:360px;color:#F7F7F5;text-align:center;transform:translateZ(220px)}
#fr b{display:block;font-size:40px;font-weight:500;margin-top:96px;opacity:.85}#fr span{display:block;font-size:110px;font-weight:700;color:#E8675F;line-height:1.05}
#bk{left:-290px;top:-180px;width:580px;height:360px;transform:rotateY(180deg) translateZ(220px);background:#1E2022}
#lf{left:-220px;top:-180px;width:440px;height:360px;transform:rotateY(-90deg) translateZ(290px);background:#222427}
#rt{left:-220px;top:-180px;width:440px;height:360px;transform:rotateY(90deg) translateZ(290px);background:#222427}
#bt{left:-290px;top:-220px;width:580px;height:440px;transform:translateY(180px) rotateX(90deg);background:#151617}
.fl{position:absolute;left:-290px;top:-400px;width:580px;height:220px;background:#34363A;transform-origin:50% 100%;box-shadow:inset 0 0 0 1px rgba(247,247,245,.06)}
.fl .tp{position:absolute;left:0;top:0;width:580px;height:34px;background:#C2362F}
.fl .mk{position:absolute;top:0;width:2px;height:2px}
#slit{position:absolute;left:0;top:-1px;width:580px;height:4px;background:#111213;transform-origin:0 50%;transform:scaleX(0)}
#mini{position:absolute;left:-93.33px;top:-190px;width:186.67px;height:380px;transform:translateY(178px) rotateX(90deg)}
#mini .phn{transform:scale(.33333);transform-origin:0 0}
#sh{position:absolute;left:220px;top:1290px;width:640px;height:70px;border-radius:50%;background:rgba(17,18,19,.2);filter:blur(22px)}
/* telefon */
#cam{position:absolute;inset:0;perspective:2400px;perspective-origin:540px 970px}
#ph{position:absolute;left:260px;top:400px;width:560px;height:1140px;opacity:0}
.phn{position:absolute;left:0;top:0;width:560px;height:1140px;border-radius:66px;background:#0E0F10;box-shadow:0 0 0 2px rgba(247,247,245,.12),0 50px 120px rgba(17,18,19,.35)}
.scr{position:absolute;left:16px;top:16px;width:528px;height:1108px;border-radius:52px;overflow:hidden;background:#E7EAEE;color:#111213}
.sb{position:absolute;left:40px;top:12px;font-size:22px;font-weight:600;z-index:20}
.sA,.sX{position:absolute;left:0;top:0;width:528px;height:1108px}
.nbg{position:absolute;left:0;top:44px;width:528px;height:90px;background:#FFFFFF;box-shadow:0 1px 0 rgba(17,18,19,.08)}
.nav{position:absolute;left:0;top:44px;width:528px;height:90px;font-size:30px}
.nav b{position:absolute;left:1.2em;top:0;line-height:3em;font-size:1.1em;font-weight:700;letter-spacing:-.02em}
.lk{position:absolute;left:330px;top:44px;line-height:30px;font-size:8px;color:#3B3F45;white-space:nowrap}
.nav .bg{position:absolute;right:1.2em;top:1em;width:1.4em;height:1em;opacity:0}
.nav .bg i{display:block;height:.14em;background:#111213;margin-bottom:.29em}
.hero{position:absolute;left:0;top:134px;width:528px;height:555px;overflow:hidden;background:#15171A}
.htx{position:absolute;left:0;top:134px;width:528px;height:555px;font-size:25px}
.hero img{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;opacity:.55}
.hero u{position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,12,14,.75),rgba(10,12,14,.1))}
.hp{position:absolute;left:1.4em;top:2em;font-size:.8em;color:rgba(247,247,245,.8)}
.ht{position:absolute;left:.64em;top:2.6em;width:7em;font-size:2.2em;font-weight:700;line-height:1.04;color:#F7F7F5;letter-spacing:-.02em}
.hb{position:absolute;left:1.4em;top:15.6em;padding:.6em 1.2em;border-radius:.3em;background:#2F5BEA;color:#fff;font-weight:600}
.cd2{position:absolute;left:24px;width:480px;font-size:24px;height:4.5em;background:#FFFFFF;border-radius:.45em;overflow:hidden;box-shadow:0 .3em .8em rgba(17,18,19,.08)}
.cd2 img{position:absolute;left:0;top:0;width:4.5em;height:4.5em;object-fit:cover}
.cd2 b{position:absolute;left:5.2em;top:.8em;font-size:1.1em;font-weight:600;white-space:nowrap}
.cd2 span{position:absolute;left:5.75em;top:2.65em;font-size:.95em;color:#4A4E55;white-space:nowrap}
/* wyszukiwarka */
#sB{background:#FFFFFF}
.fld{position:absolute;left:24px;top:68px;width:480px;height:80px;border-radius:40px;background:#EEF0F2}
.mg{position:absolute;left:28px;top:24px;width:24px;height:24px;border-radius:50%;box-shadow:inset 0 0 0 3.5px #3B3F45}
.mg:after{content:'';position:absolute;left:20px;top:21px;width:12px;height:4px;background:#3B3F45;transform:rotate(45deg);border-radius:2px}
#q,#url{position:absolute;left:72px;top:0;line-height:80px;font-size:29px;white-space:nowrap}
.rs{position:absolute;left:16px;width:496px;height:176px;border-radius:16px;padding:22px 20px}
.rs .ru{display:block;font-size:21px;color:#5B6068}.rs .rt{display:block;font-size:32px;font-weight:600;margin-top:4px}
.rs i{display:block;height:13px;border-radius:7px;background:#E4E6E9;margin-top:14px;width:92%}.rs i+i{width:64%;margin-top:10px}
#r3{background:#FBEDEC}#r3 .rt{color:#B02E28}
/* cookies */
#ckb{position:absolute;left:16px;top:752px;width:496px;height:336px;border-radius:24px;background:#FFFFFF;box-shadow:0 -10px 50px rgba(17,18,19,.22);padding:34px 32px}
#ckb b{display:block;font-size:33px;font-weight:600}#ckb p{font-size:24px;color:#4A4E55;margin-top:10px;line-height:1.3}
.kb{position:absolute;top:208px;width:208px;height:84px;border-radius:10px;background:#111213;color:#F7F7F5;font-size:27px;font-weight:500;line-height:84px;text-align:center}
/* panel */
#sD{background:#F2F3F5}
#sD h3{position:absolute;left:32px;top:78px;font-size:42px;font-weight:700;letter-spacing:-.02em}
#sD h4{position:absolute;left:32px;top:136px;font-size:26px;font-weight:400;color:#4A4E55}
.pr{position:absolute;left:24px;width:480px;height:126px;border-radius:16px;background:#FFFFFF;box-shadow:0 4px 14px rgba(17,18,19,.06)}
.pr b{position:absolute;left:28px;top:30px;font-size:28px;font-weight:600}.pr em{position:absolute;left:28px;top:72px;font-size:20px;font-style:normal;color:#5B6068}
.pr .pv{position:absolute;right:84px;top:36px;font-size:40px;font-weight:700;height:48px;line-height:48px;display:flex}
.pr .pn{position:absolute;right:26px;top:44px;width:34px;height:34px}
.dg{display:inline-block;height:48px;overflow:hidden}.dg .col{display:block}.dg i{display:block;font-style:normal;height:48px;line-height:48px}
#pr0{box-shadow:0 0 0 0 rgba(194,54,47,0)}
#tst{position:absolute;left:124px;top:980px;width:280px;height:76px;border-radius:12px;background:#111213;color:#F7F7F5;font-size:27px;line-height:76px;text-align:center;opacity:0}
/* formularz */
#sE{background:#FFFFFF}
#sE h3{position:absolute;left:32px;top:80px;font-size:42px;font-weight:700;letter-spacing:-.02em}
.fl2{position:absolute;left:32px;font-size:22px;color:#5B6068}
.in{position:absolute;left:32px;width:464px;height:84px;border-radius:12px;background:#EEF0F2;font-size:29px;line-height:84px;padding-left:24px;white-space:nowrap}
#sbm{position:absolute;left:32px;top:628px;width:464px;height:96px;border-radius:12px;background:#2F5BEA;color:#FFFFFF;font-size:30px;font-weight:600;line-height:96px;text-align:center;overflow:hidden}
#sbc{position:absolute;left:216px;top:628px;width:96px;height:96px;border-radius:50%;background:#2F5BEA;color:#fff;padding:30px 28px;opacity:0}#sbc svg{display:block;width:100%;height:100%}
#nt{position:absolute;left:16px;top:52px;width:496px;height:140px;border-radius:24px;background:#FFFFFF;box-shadow:0 14px 40px rgba(17,18,19,.2);z-index:15}
#nt i{position:absolute;left:24px;top:30px;width:80px;height:80px;border-radius:18px;background:#C2362F;color:#fff;font-style:normal;font-size:44px;font-weight:600;line-height:76px;text-align:center}
#nt b{position:absolute;left:126px;top:32px;font-size:29px;font-weight:600}#nt span{position:absolute;left:126px;top:76px;font-size:23px;color:#4A4E55;white-space:nowrap}
/* domena */
#ab{position:absolute;left:24px;top:54px;width:480px;height:80px;border-radius:40px;background:#FFFFFF;box-shadow:0 6px 20px rgba(17,18,19,.12);z-index:12}
#lck{position:absolute;left:30px;top:34px;width:22px;height:18px;border-radius:4px;background:#111213}
#lck:before{content:'';position:absolute;left:4px;top:-11px;width:14px;height:16px;border-radius:8px 8px 0 0;box-shadow:inset 0 0 0 3.5px #111213}
#tag{position:absolute;left:268px;top:162px;width:216px;height:72px;border-radius:8px;background:#C2362F;color:#FFFFFF;font-size:31px;font-weight:600;line-height:72px;text-align:center;z-index:13}
/* finał */
#red{position:absolute;left:0;top:0;width:1080px;height:1920px;background:#C2362F;z-index:30;opacity:0;transform-origin:0 0}
.W{position:absolute;left:0;width:1080px;text-align:center;white-space:nowrap;color:#FFFFFF;z-index:31}
#w1{top:470px;font-size:96px;font-weight:700;letter-spacing:-.03em}
#big{top:600px;font-size:250px;font-weight:700;letter-spacing:-.04em;line-height:300px;height:300px;display:flex;justify-content:center}
#big .dg,#big .dg i{height:300px;line-height:300px}
#big .zl{margin-left:.18em}
#tks{position:absolute;left:330px;top:960px;width:420px;height:50px;display:flex;gap:24px;z-index:31}
.tk{width:50px;height:50px;border-radius:8px;background:#FFFFFF;color:#C2362F;padding:12px 9px;opacity:0}
#w4{top:1080px;font-size:54px;font-weight:500}
#btx{top:908px;font-size:46px;font-weight:600;line-height:74px;opacity:0}
#e1{top:560px;font-size:86px;font-weight:700;letter-spacing:-.03em;opacity:0}
#e2{top:680px;font-size:46px;color:#4A4E55;opacity:0}
#e3{top:1060px;font-size:44px;color:#4A4E55;opacity:0}
#lg{position:absolute;left:380px;top:330px;width:320px;height:83px;opacity:0}
'''

slots = ''.join(f'<i class="sl" id="sl{k}"><b>{TICK}</b></i>' for k in range(6))
labels = ''.join(f'<div class="L lb" id="lb{k}">{t}</div>' for k, t in enumerate(LABELS))
res = ''.join(f'<div class="rs" id="r{k}" style="top:{184 + k * 196}px"><span class="ru">{u}</span><span class="rt">{t}</span><i></i><i></i></div>' for k, (u, t) in enumerate(RES))
prs = ''.join(f'<div class="pr" id="pr{k}" style="top:{200 + k * 146}px"><b>{a}</b><em>Cena od</em><span class="pv" id="pv{k}" data-v="{p}">{odo(p)}<span>&nbsp;zł</span></span><span class="pn">{PEN}</span></div>' for k, (a, p) in enumerate(PRICES))
ticks = ''.join(f'<i class="tk" id="tk{k}">{TICK}</i>' for k in range(6))
phone_main = f'''<div class="phn"><div class="scr" id="scr">
 <span class="sb">12:13</span>
 {site('')}
 <div class="sX" id="sB"><div class="fld"><i class="mg"></i><span id="q"></span></div>{res}</div>
 <div id="ckb"><b>Używamy plików cookies</b><p>Analityka włącza się dopiero po Twojej zgodzie.</p><div class="kb" style="left:32px">Akceptuję</div><div class="kb" style="left:256px">Odrzucam</div></div>
 <div class="sX" id="sD"><h3>Twój panel</h3><h4>Cennik usług</h4>{prs}<div id="tst">Zapisano</div></div>
 <div class="sX" id="sE"><h3>Zapytaj o&nbsp;termin</h3>
  <span class="fl2" style="top:170px">Imię</span><div class="in" id="in1" style="top:204px"></div>
  <span class="fl2" style="top:312px">Telefon</span><div class="in" id="in2" style="top:346px"></div>
  <span class="fl2" style="top:454px">Usługa</span><div class="in" style="top:488px">Mycie i&nbsp;piana</div>
  <div id="sbm">Wyślij zapytanie</div><div id="sbc">{TICK}</div></div>
 <div id="nt"><i>@</i><b>Nowe zapytanie</b><span>Anna · 600 100 200 · Mycie</span></div>
 <div id="ab"><i id="lck"></i><span id="url"></span></div>
 <div id="tag"><span id="tgt">w&nbsp;cenie</span></div>
</div></div>'''
phone_mini = f'<div class="phn"><div class="scr"><span class="sb">12:13</span>{site("m")}</div></div>'

body = f'''
<div class="light">
 <div class="L" id="hk1">Strona za <span class="rd">499&nbsp;zł</span>.</div>
 <div class="L" id="hk2"><span class="w">Co</span><span class="w">jest</span><span class="w">w&nbsp;środku?</span></div>
 {labels}
 <div id="slots">{slots}</div>
 <i id="sh"></i>
 <div id="wrap"><div id="bx">
  <div class="fc" id="bt"></div><div class="fc" id="bk"></div><div class="fc" id="lf"></div><div class="fc" id="rt"></div>
  <div id="mini">{phone_mini}</div>
  <div class="fc" id="fr"><b>Strona</b><span>499 zł</span></div>
  <div class="fl" id="fl1"><i class="tp"></i><i class="mk" id="mkL" style="left:0"></i><i class="mk" id="mkR" style="left:578px"></i></div>
  <div class="fl" id="fl2"><i class="tp"></i></div>
   </div></div>
 <div id="cam"><div id="ph">{phone_main}{cursor('1')}</div></div>
 <div id="red"></div>
 <div class="W" id="w1"><span class="w">Wszystko</span><span class="w">w&nbsp;cenie.</span></div>
 <div class="W" id="big">{odo('499')}<span class="zl">zł</span></div>
 <div id="tks">{ticks}</div>
 <div class="W" id="w4">Strona gotowa do tygodnia.</div>
 <img id="lg" src="assets/szkico-lockup-dark.svg" alt="">
 <div class="L" id="e1">Strona od <span class="rd">499&nbsp;zł</span>.</div>
 <div class="L" id="e2">Cenę znasz przed startem.</div>
 <div class="W" id="btx">Bezpłatna konsultacja</div>
 <div class="L" id="e3">link w&nbsp;bio</div>
 {cursor('0')}{cursor('2')}
</div>
'''

js = r'''
const B=60/140, T0=7*B, IT=4*B;             // początek pierwszego punktu i długość punktu (4 doły)
/* ---------- geometria: kursor na taśmie i skala «nurkowania», mierzone raz przy ładowaniu ---------- */
const IDLE={rotationX:-28,rotationY:20,scale:1.08,x:60,y:0};
gsap.set('#fl1',{z:220,rotationX:90});gsap.set('#fl2',{z:-220,rotationX:-90});
gsap.set('#bx',IDLE);
const c=e=>{const r=document.querySelector(e).getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]};
const pL=c('#mkL'),pR=c('#mkR');
let S=3.9,DY=-30;
for(let k=0;k<5;k++){gsap.set('#bx',{rotationX:-90,rotationY:0,scale:S,x:0,y:DY});
 const r=document.querySelector('#mini').getBoundingClientRect();S*=560/r.width;DY+=970-(r.top+r.height/2);}
gsap.set('#bx',{rotationX:-24,rotationY:34,scale:1.08,x:60,y:0});
gsap.set('#ph',{rotationX:0,rotationY:0});
/* ---------- 0–2.6 s: hak + pudełko + cięcie taśmy + nurkowanie ---------- */
tl.fromTo('#hk2 .w',{opacity:0,y:50,filter:'blur(14px)'},{opacity:1,y:0,filter:'blur(0px)',duration:.4,stagger:.08,ease:'expo.out'},.02);
tl.fromTo('#bx',{rotationX:-24,rotationY:34},{...IDLE,duration:1.0,ease:'sine.inOut'},0);
tl.fromTo('#cur0',{opacity:0,x:820,y:1560},{opacity:1,duration:.2},.45);
mv('#cur0',pL[0]-8,pL[1]-6,.5,.62);clk('#cur0','#rip0',1.16);
tl.to('#cur0',{x:pR[0]-8,y:pR[1]-6,duration:.5,ease:'power2.inOut'},1.22);
tl.to('#cur0',{opacity:0,x:pR[0]+120,y:pR[1]+260,duration:.3,ease:'power2.in'},1.74);
tl.set('#cur0',{opacity:0},2.1);
tl.to('#fl1',{rotationX:-118,duration:.7,ease:'back.out(1.5)'},4*B);
tl.to('#fl2',{rotationX:118,duration:.7,ease:'back.out(1.5)'},4*B+.05);
tl.to('#fl1 .tp',{y:-4,duration:.01},4*B);
['#hk1','#hk2'].forEach((s,i)=>bOut(s,5*B+i*.06,{y:-70,d:.4}));
tl.to('#sh',{opacity:0,duration:.4},4*B+.1);
tl.to('#bx',{rotationX:-90,rotationY:0,scale:S,x:0,y:DY,duration:1.05,ease:'power3.inOut'},4*B+.2);
tl.set('#ph',{opacity:1},6*B+.24);tl.set('#bx',{opacity:0},6*B+.26);
/* HUD: etykiety i 6 pól */
tl.fromTo('.sl',{opacity:0,scale:.2},{opacity:1,scale:1,duration:.35,stagger:.04,ease:'back.out(2.4)'},6*B+.3);
const lab=(k,t)=>{fIn('#lb'+k,t,.45);if(k<5)fOut('#lb'+k,t+IT-.17);};
const done=(k,t)=>tl.to('#sl'+k+' b',{scale:1,duration:.32,ease:'back.out(2.6)'},t);
/* kamera telefonu: inny ruch w każdym punkcie */
// [obrót X, obrót Y, zbliżenie, punkt w telefonie, na którym trzyma się kamera]
const cam=[[0,-9,1.04,280,570],[6,9,1.22,280,150],[-4,-7,1.12,170,950],[5,8,1.28,470,280],[-5,-8,1.1,280,640],[4,6,1.2,280,170]];
const cx=k=>({x:-(cam[k][3]-280)*(cam[k][2]-1),y:-(cam[k][4]-570)*(cam[k][2]-1)});
/* ---------- 1. Wersja na telefon ---------- */
let t=T0;lab(0,t);
tl.to('#ph',{rotationX:cam[0][0],rotationY:cam[0][1],scale:cam[0][2],...cx(0),duration:IT,ease:'sine.inOut'},t);
tl.to('#lks',{opacity:0,duration:.2},t+B);tl.to('#bg',{opacity:1,duration:.3},t+B+.25);
const RF={duration:.75,ease:'expo.inOut'};
tl.fromTo('#nbg',{scaleY:.3333},{scaleY:1,...RF},t+B);tl.fromTo('#ntx',{scale:.3333},{scale:1,...RF},t+B);
tl.fromTo('#hbg',{y:-60,clipPath:'inset(0px 0px 355px 0px)'},{y:0,clipPath:'inset(0px 0px 0px 0px)',...RF},t+B);
tl.fromTo('#htx',{x:0,y:-60,scale:.36},{y:0,scale:1,...RF},t+B);
for(let k=0;k<3;k++)tl.fromTo('#cd'+k,{x:14+k*168-24,y:292-(704+k*122),scale:.33},{x:0,y:0,scale:1,...RF},t+B+.06*k);
done(0,t+3*B);
/* ---------- 2. Podstawy SEO ---------- */
t+=IT;lab(1,t);
tl.to('#ph',{rotationX:cam[1][0],rotationY:cam[1][1],scale:cam[1][2],...cx(1),duration:IT,ease:'sine.inOut'},t);
tl.fromTo('#sB',{x:528},{x:0,duration:.5,ease:'expo.inOut'},t-.06);tl.to('#sA',{x:-170,duration:.5,ease:'expo.inOut'},t-.06);
typeIn(document.querySelector('#q'),'detailing poznań',t+.4,30);
tl.to('#r3',{y:-3*196,duration:.6,ease:'expo.inOut'},t+2*B+.2);
for(let k=0;k<3;k++)tl.to('#r'+k,{y:196,duration:.6,ease:'expo.inOut'},t+2*B+.22+k*.03);
done(1,t+3*B+.1);
/* ---------- 3. Cookies i RODO ---------- */
t+=IT;lab(2,t);
tl.to('#ph',{rotationX:cam[2][0],rotationY:cam[2][1],scale:cam[2][2],...cx(2),duration:IT,ease:'sine.inOut'},t);
tl.fromTo('#cur1',{opacity:0,x:420,y:560},{opacity:1,duration:.15},t-.25);
mv('#cur1',300,300,t-.25,.32);clk('#cur1','#rip1',t+.08);
tl.to('#sB',{x:528,duration:.45,ease:'expo.inOut'},t+.16);tl.to('#sA',{x:0,duration:.45,ease:'expo.inOut'},t+.16);
tl.fromTo('#ckb',{y:400},{y:0,duration:.5,ease:'expo.out'},t+B+.12);
mv('#cur1',150,990,t+B+.2,.45);clk('#cur1','#rip1',t+2*B+.25);
tl.to('#ckb',{y:400,duration:.4,ease:'expo.in'},t+2*B+.36);
tl.set('#ckb',{opacity:0},t+2*B+.78);
done(2,t+3*B+.1);
/* ---------- 4. Ceny zmieniasz sam ---------- */
t+=IT;lab(3,t);
tl.to('#ph',{rotationX:cam[3][0],rotationY:cam[3][1],scale:cam[3][2],...cx(3),duration:IT,ease:'sine.inOut'},t);
tl.fromTo('#sD',{y:1108},{y:0,duration:.5,ease:'expo.inOut'},t-.06);
mv('#cur1',456,268,t+.2,.45);clk('#cur1','#rip1',t+B+.25);
tl.to('#pr0',{boxShadow:'0 0 0 4px rgba(194,54,47,.9)',duration:.2},t+B+.3);
document.querySelectorAll('.pv').forEach(p=>p.querySelectorAll('.col').forEach((c,i)=>gsap.set(c,{yPercent:-(+p.dataset.v[i])*100/30})));
const roll=(sel,a,b,t,d)=>{const col=document.querySelectorAll(sel+' .col');a.forEach((v,i)=>{
 if(b[i]!==v)tl.to(col[i],{yPercent:-b[i]*100/30,duration:d+i*.12,ease:'power3.inOut'},t);});};
roll('#pv0',[1,9,9],[2,14,19],t+B+.38,.5);
tl.fromTo('#tst',{opacity:0,y:60},{opacity:1,y:0,duration:.35,ease:'back.out(2)'},t+2*B+.45);
tl.to('#pr0',{boxShadow:'0 0 0 0px rgba(194,54,47,0)',duration:.3},t+3*B);
done(3,t+3*B+.1);
/* ---------- 5. Działający formularz ---------- */
t+=IT;lab(4,t);
tl.to('#ph',{rotationX:cam[4][0],rotationY:cam[4][1],scale:cam[4][2],...cx(4),duration:IT,ease:'sine.inOut'},t);
tl.fromTo('#sE',{x:528},{x:0,duration:.5,ease:'expo.inOut'},t-.06);tl.to('#sD',{x:-170,duration:.5,ease:'expo.inOut'},t-.06);
mv('#cur1',300,330,t-.06,.5);
typeIn(document.querySelector('#in1'),'Anna',t+.25,16);
typeIn(document.querySelector('#in2'),'600 100 200',t+.55,26);
mv('#cur1',290,690,t+.62,.4);clk('#cur1','#rip1',t+2*B+.2);
tl.to('#sbm',{scaleX:.2,opacity:0,duration:.3,ease:'expo.in'},t+2*B+.24);
tl.fromTo('#sbc',{opacity:0,scale:.4},{opacity:1,scale:1,duration:.35,ease:'back.out(2.4)'},t+2*B+.45);
tl.fromTo('#nt',{y:-240},{y:0,duration:.45,ease:'back.out(1.6)'},t+3*B+.05);
done(4,t+3*B+.3);
/* ---------- 6. Domena ---------- */
t+=IT;lab(5,t);
tl.to('#ph',{rotationX:cam[5][0],rotationY:cam[5][1],scale:cam[5][2],...cx(5),duration:IT-.4,ease:'sine.inOut'},t);
tl.to('#nt',{y:-240,duration:.35,ease:'expo.in'},t-.1);
tl.to('#sE',{y:1108,duration:.5,ease:'expo.inOut'},t-.06);tl.set('#sD',{opacity:0},t-.06);
tl.to('#sA',{y:150,duration:.5,ease:'expo.inOut'},t-.06);
tl.fromTo('#ab',{y:-200},{y:0,duration:.5,ease:'expo.out'},t+.05);
typeIn(document.querySelector('#url'),'twojafirma.pl',t+.35,28);
tl.fromTo('#lck',{scale:0},{scale:1,duration:.3,ease:'back.out(3)'},t+2*B+.05);
tl.fromTo('#tag',{opacity:0,scale:2.2,rotation:-14},{opacity:1,scale:1,rotation:-4,duration:.35,ease:'expo.out'},t+2*B+.4);
tl.to('#cur1',{opacity:0,duration:.2},t);tl.set('#cur1',{opacity:0},t+.3);
done(5,t+3*B);
/* ---------- finał: metka zalewa kadr ---------- */
t+=IT;   // = 13.29
tl.to('#ph',{rotationX:0,rotationY:0,scale:1,x:0,y:0,duration:.4,ease:'power2.inOut'},t-.45);
tl.to('#tgt',{opacity:0,duration:.12},t);
tl.to('#tag',{x:264-376,y:554-198,scaleX:2.5,scaleY:15.6,rotation:0,borderRadius:0,duration:.42,ease:'expo.inOut'},t);
tl.set('#red',{opacity:1,x:276,y:416,scaleX:528/1080,scaleY:1108/1920,borderRadius:'106px / 90px'},t+.42);tl.set('#ph',{opacity:0},t+.44);
tl.set(['.lb','#slots'],{opacity:0},t+.5);
tl.to('#red',{x:0,y:0,scaleX:1,scaleY:1,borderRadius:'0px / 0px',duration:.5,ease:'expo.inOut'},t+.42);
const F=t+2*B;    // 14.14
tl.fromTo('#w1 .w',{opacity:0,y:60,filter:'blur(14px)'},{opacity:1,y:0,filter:'blur(0px)',duration:.45,stagger:B/2,ease:'expo.out'},F);
tl.fromTo('#big',{opacity:0,scale:.7},{opacity:1,scale:1,duration:.4,ease:'expo.out'},F+B);
{const col=document.querySelectorAll('#big .col');[4,9,9].forEach((v,i)=>tl.fromTo(col[i],{yPercent:0},{yPercent:-(v+20)*100/30,duration:.9+i*.15,ease:'expo.out'},F+B));}
tl.fromTo('.tk',{opacity:0,scale:.2},{opacity:1,scale:1,duration:.3,stagger:.05,ease:'back.out(2.6)'},F+4*B);
tl.fromTo('#w4',{opacity:0,y:40},{opacity:1,y:0,duration:.45,ease:'expo.out'},F+6*B);
/* czerwień kurczy się w przycisk */
const G=F+8*B;   // 17.57 — za późno? ok: łącznie ~20 s
['#w1','#big','#tks','#w4'].forEach((s,i)=>bOut(s,G-.4+i*.04,{y:-50,d:.35}));
tl.to('#red',{x:190,y:880,scaleX:700/1080,scaleY:130/1920,duration:.55,ease:'expo.inOut'},G-.1);
tl.fromTo('#btx',{opacity:0,scale:.9},{opacity:1,scale:1,duration:.3,ease:'expo.out'},G+.4);
bIn('#lg',G+.3,{y:20});bIn('#e1',G+.4);bIn('#e2',G+.55);
tl.fromTo('#cur2',{opacity:0,x:880,y:1400},{opacity:1,duration:.2},G+.5);
mv('#cur2',610,950,G+.55,.5);clk('#cur2','#rip2',G+1.12);

bIn('#e3',G+1.3,{y:30});tl.set('#rip2',{opacity:0},G+1.12+.45);
'''
# dźwięk: atak na każdym widocznym zdarzeniu (SFX.md); te same czynności = te same dźwięki
b = lambda n: round(n * B, 2)
T0, IT = 7 * B, 4 * B
sfx = [('pop', .05, .14, .3), ('click', 1.16, .08, .55), ('snip', 1.24, .45, .5), ('t_impact', b(4), .7, .5), ('paper', b(4) + .05, .35, .45),
       ('whoosh', b(4) + .2, .9, .3), ('click', b(6) + .3, .1, .35)]
for k in range(6):
    t = T0 + k * IT
    sfx.append(('t_tick', round(t, 2), .12, .4))                       # etykieta
    sfx.append(('ding', round(t + 3 * B + (.1 if k in (1, 2, 3) else .3 if k == 4 else 0), 2), .5, .28))   # pole ✓
t = T0
sfx += [('whoosh', round(t + B - .05, 2), .6, .25), ('pop', round(t + B + .6, 2), .14, .35)]                          # 1 przebudowa
t += IT
sfx += [('whoosh', round(t - .08, 2), .5, .22), ('type', round(t + .4, 2), .55, .3), ('pop', round(t + 2 * B + .25, 2), .14, .35)]   # 2
t += IT
sfx += [('click', round(t + .08, 2), .08, .5), ('whoosh', round(t + B + .1, 2), .5, .2), ('click', round(t + 2 * B + .25, 2), .08, .5)]  # 3
t += IT
sfx += [('click', round(t + B + .25, 2), .08, .5), ('t_tick', round(t + B + .4, 2), .12, .3), ('pop', round(t + 2 * B + .45, 2), .14, .35)]  # 4
t += IT
sfx += [('type', round(t + .25, 2), .75, .3), ('click', round(t + 2 * B + .2, 2), .08, .5), ('pop', round(t + 3 * B + .05, 2), .14, .4)]  # 5
t += IT
sfx += [('type', round(t + .35, 2), .5, .3), ('click', round(t + 2 * B + .05, 2), .08, .4), ('stamp', round(t + 2 * B + .4, 2), .4, .45)]  # 6
t += IT
F = t + 2 * B; G = F + 8 * B
sfx += [('whoosh', round(t - .02, 2), .7, .3), ('t_impact', round(F, 2), .7, .45), ('pop', round(F + B / 2, 2), .14, .35),
        ('t_tick', round(F + B, 2), .12, .35), ('stamp', round(F + B + .9, 2), .4, .4), ('pop', round(F + 4 * B, 2), .14, .35),
        ('pop', round(F + 6 * B, 2), .14, .3), ('whoosh', round(G - .12, 2), .6, .25), ('pop', round(G + .3, 2), .14, .3),
        ('click', round(G + 1.12, 2), .08, .55), ('ding', round(G + 1.3, 2), .6, .3)]
DUR = round(G + 2.6, 2)
imgs = ['sites/polysk-detailing/img/' + f for f in ('polerowanie-800.webp', 'mycie-800.webp', 'wnetrze-800.webp', 'korekta-lakieru-800.webp')]
build('reel-499', 'Co dostajesz za 499 zł', DUR, css, body, js, sfx, music=('loyalty-high-technologic', 5, .26), imgs=imgs)
