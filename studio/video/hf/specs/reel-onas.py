import sys; sys.path.insert(0, __file__.rsplit('/specs/', 1)[0])
from _base import build
# Styl: eksperymentalny brutalizm / anty-design (PROMPT-marketing.md, p. 2) + kawałek Szkico: czerwony marker #C2362F i logo.
# Muzyka 140 BPM, ujęcia i uderzenia na bitach (B = 0.4286 s).
B = 60 / 140
css = r'''
@font-face{font-family:'Arc';font-weight:100 900;src:url(assets/img/archivo-latin-ext-wght-normal.woff2) format('woff2');unicode-range:U+0100-02BA,U+1E00-1E9F,U+20A0-20C0}
@font-face{font-family:'Arc';font-weight:100 900;src:url(assets/img/archivo-latin-wght-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:'Cor';font-style:italic;font-weight:300 700;src:url(assets/img/cormorant-latin-ext-wght-italic.woff2) format('woff2');unicode-range:U+0100-02BA,U+1E00-1E9F}
@font-face{font-family:'Cor';font-style:italic;font-weight:300 700;src:url(assets/img/cormorant-latin-wght-italic.woff2) format('woff2');unicode-range:U+0000-00FF,U+2000-206F}
#pap{position:absolute;inset:0;background:#E7E6DF;color:#0B0B0C;overflow:hidden}
#pap .g{position:absolute;top:0;bottom:0;width:1px;background:rgba(11,11,12,.12)}
.H{position:absolute;left:56px;font-family:'Arc';font-weight:900;letter-spacing:-.045em;line-height:1.04;white-space:nowrap;text-transform:uppercase}
#hook{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:56px 120px}
#h1{top:150px;font-size:200px}#h2{top:370px;font-size:178px}#h3{top:590px;font-size:166px}#h4{top:770px;font-size:190px;color:#C2362F}
#nb{position:absolute;left:58px;top:1010px;font-family:'Jost';font-size:34px;font-weight:500}
#doc{position:absolute;left:56px;top:560px;width:968px;font-family:'Cor';font-style:italic;font-size:58px;line-height:1.18;color:#2B2B2D;opacity:0}
#doc .t{position:relative;display:inline}
#doc .t i{position:absolute;left:-4px;right:-4px;top:52%;height:12px;background:#C2362F;transform:scaleX(0);transform-origin:0 50%}
#rt{position:absolute;left:56px;top:480px;font-family:'Jost';font-size:30px;font-weight:600;letter-spacing:.02em;opacity:0}
#rt b{color:#C2362F}
.tg{position:absolute;font-family:'Jost';font-size:36px;font-weight:600;color:#E7E6DF;background:#0B0B0C;padding:4px 14px;opacity:0;white-space:nowrap}
#slab{position:absolute;left:56px;top:560px;width:968px;height:900px;background:#0B0B0C;transform-origin:50% 0}
.q{position:absolute;left:56px;width:968px;height:200px;background:#0B0B0C;color:#E7E6DF;font-family:'Arc';font-weight:800;font-size:76px;letter-spacing:-.03em;line-height:200px;padding-left:44px;opacity:0;white-space:nowrap}
#ql{top:400px;left:56px;font-family:'Jost';font-size:40px;font-weight:600;position:absolute;opacity:0}
#nw{position:absolute;left:56px;top:520px;width:968px;opacity:0}
#nw .k{font-family:'Jost';font-size:34px;font-weight:600;color:#C2362F;margin-bottom:24px}
#nw p{font-family:'Arc';font-weight:700;font-size:74px;letter-spacing:-.03em;line-height:1.1}
#nw .tl{display:inline-block;margin-top:40px;background:#0B0B0C;color:#E7E6DF;font-family:'Arc';font-weight:800;font-size:64px;padding:16px 30px}
#c1{top:560px;font-size:150px}#c2{top:740px;font-size:150px;color:#C2362F}
#c3{position:absolute;left:58px;top:1000px;font-family:'Jost';font-size:46px;font-weight:500;line-height:1.35;opacity:0}
#c4{position:absolute;left:56px;top:1250px;font-family:'Arc';font-weight:800;font-size:54px;letter-spacing:-.03em;background:#C2362F;color:#FFFFFF;padding:18px 30px;opacity:0;white-space:nowrap}
#lg{position:absolute;left:58px;top:1720px;width:220px;height:57px;opacity:0}
'''
words = [('Jesteśmy ', ''), ('dynamicznie rozwijającą się firmą', 'a'), (' z\u00a0', ''), ('wieloletnim doświadczeniem', 'b'),
         (', która z\u00a0', ''), ('pasją', 'c'), (' i\u00a0zaangażowaniem oferuje ', ''), ('kompleksowe usługi', 'd'),
         (' na\u00a0', ''), ('najwyższym poziomie', 'e'), ('. Naszą misją jest ', ''), ('zadowolenie klienta', 'f'), ('.', '')]
doc = ''.join(f'<span class="t" id="w{k}">{t}<i></i></span>' if k else t for t, k in words)
tags = [('a', '„dynamicznie”: frazes', 56, 1040), ('b', '„wieloletnim”: czyli ile lat?', 56, 1110), ('c', '„z pasją”: każdy tak pisze', 56, 1180),
        ('d', '„kompleksowe”: czyli co?', 56, 1250), ('e', '„najwyższym”: kto to sprawdził?', 56, 1320), ('f', '„zadowolenie”: no oczywiście', 56, 1390)]
tg = ''.join(f'<div class="tg" id="g{k}" style="left:{x}px;top:{y}px">{t}</div>' for k, t, x, y in tags)
qs = ['Ile to kosztuje?', 'Kiedy macie termin?', 'Gdzie jesteście?', 'Jak zadzwonić?']
qq = ''.join(f'<div class="q" id="q{i}" style="top:{560+i*220}px">{t}</div>' for i, t in enumerate(qs))
body = f'''
<div id="pap">
 {''.join(f'<i class="g" style="left:{x}px"></i>' for x in (56, 540, 1024))}
 <div id="hook">
  <div class="H" id="h1">Nikt</div><div class="H" id="h2">nie czyta</div><div class="H" id="h3">Twojego</div><div class="H" id="h4">„O nas”.</div>
  <div id="nb">(No dobra. Prawie nikt.)</div>
 </div>
 <div id="rt">Czas czytania: <b>4 minuty</b>. Klient daje Ci <b>kilka sekund</b>.</div>
 <div id="doc">{doc}</div>
 {tg}
 <div id="slab"></div>
 <div id="ql">Klient szuka tylko tego:</div>
 {qq}
 <div id="nw"><div class="k">„O nas”, które ktoś przeczyta:</div>
  <p>Kasia i&nbsp;Marek. Kryjemy dachy w&nbsp;Śremie od 2009 roku. Wycena w&nbsp;24&nbsp;godziny.</p>
  <div class="tl">600 000 000</div></div>
 <div class="H" id="c1" style="opacity:0">Zgadzasz</div><div class="H" id="c2" style="opacity:0">się?</div>
 <div id="c3">A może Twoje „O nas” ma 4 akapity<br>i&nbsp;ktoś je naprawdę czyta?</div>
 <div id="c4">Napisz w&nbsp;komentarzu: TAK czy NIE</div>
 <img id="lg" src="assets/szkico-lockup-dark.svg" alt="">
</div>
'''
js = f'const B={B};' + r'''
tl.set('#slab',{scaleY:0},0);const slam=(s,t)=>tl.fromTo(s,{opacity:0,scale:1.35},{opacity:1,scale:1,duration:.18,ease:'power4.out'},t);
/* hak widoczny od klatki 0, na bitach dociska się kolejno */
tl.fromTo('#h1',{scale:1.08},{scale:1,duration:B,ease:'power4.out'},0);
tl.fromTo('#h4',{x:0},{x:0,duration:.01},0);
tl.fromTo('#nb',{opacity:0},{opacity:1,duration:.12},B*3);
/* hak kurczy się do nagłówka, wjeżdża tekst „O nas” */
tl.to('#hook',{scale:.34,duration:.35,ease:'expo.inOut'},B*5);
tl.to('#nb',{opacity:0,duration:.1},B*5);
tl.fromTo('#doc',{opacity:0,y:60},{opacity:1,y:0,duration:.35,ease:'expo.out'},B*5.5);
tl.fromTo('#rt',{opacity:0},{opacity:1,duration:.15},B*6.5);
/* czerwony marker skreśla frazesy na bitach */
['a','b','c','d','e','f'].forEach((k,i)=>{const t=B*(8+i*1.5);
 tl.to('#w'+k+' i',{scaleX:1,duration:.16,ease:'power3.out'},t);
 tl.fromTo('#g'+k,{opacity:0,y:14},{opacity:1,y:0,duration:.14,ease:'back.out(3)'},t+.08)});
/* tekst zgniata się w czarną płytę */
const T1=B*18;
['a','b','c','d','e','f'].forEach(k=>tl.to('#g'+k,{opacity:0,duration:.1},T1));
tl.to('#rt',{opacity:0,duration:.1},T1);
tl.to('#doc',{scaleY:0,opacity:0,transformOrigin:'50% 0',duration:.22,ease:'expo.in'},T1);tl.set('#doc',{opacity:0},T1+.22);
tl.fromTo('#slab',{scaleY:0},{scaleY:1,duration:.22,ease:'expo.out'},T1+.18);
tl.set('#slab',{opacity:0},T1+B*2);
/* płyta pęka na 4 pytania klienta */
tl.fromTo('#ql',{opacity:0},{opacity:1,duration:.12},T1+B*2);
[0,1,2,3].forEach(i=>tl.fromTo('#q'+i,{opacity:0,x:i%2?80:-80},{opacity:1,x:0,duration:.2,ease:'expo.out'},T1+B*(2+i)));
/* nowe „O nas” w 2 zdaniach */
const T2=T1+B*9;
[0,1,2,3].forEach(i=>tl.to('#q'+i,{opacity:0,x:i%2?-60:60,duration:.15,ease:'expo.in'},T2));
tl.to('#ql',{opacity:0,duration:.1},T2);
tl.fromTo('#nw',{opacity:0,y:40},{opacity:1,y:0,duration:.3,ease:'expo.out'},T2+B);
tl.fromTo('#nw .tl',{scale:1.4,opacity:0},{scale:1,opacity:1,duration:.2,ease:'power4.out'},T2+B*4);
/* puenta: prowokacja do komentarzy */
const T3=T2+B*9;
tl.to('#nw',{opacity:0,y:-40,duration:.18,ease:'expo.in'},T3);
tl.to('#hook',{opacity:0,duration:.12},T3);
slam('#c1',T3+B);slam('#c2',T3+B*2);
tl.fromTo('#c3',{opacity:0,y:30},{opacity:1,y:0,duration:.3,ease:'expo.out'},T3+B*4);
slam('#c4',T3+B*7);
tl.fromTo('#lg',{opacity:0},{opacity:1,duration:.3},T3+B*9);
'''
T1 = B * 18; T2 = T1 + B * 9; T3 = T2 + B * 9
sfx = [('t_impact', 0, .8, .35), ('pop', B * 3, .14, .4), ('click', B * 6.5, .06, .5), ('click', T1 + B * 2, .06, .45), ('paper', T3 + B * 4, .4, .4), ('t_chapter', T3 + B * 9, .6, .35), ('whoosh', B * 5, .5, .22), ('paper', B * 5.5, .4, .4)]
sfx += [('snip', B * (8 + i * 1.5), .3, .5) for i in range(6)]
sfx += [('t_crack', T1, .6, .45), ('stamp', T1 + .18, .4, .45)]
sfx += [('pop', T1 + B * (2 + i), .14, .45) for i in range(4)]
sfx += [('whoosh', T2, .5, .22), ('paper', T2 + B, .4, .4), ('stamp', T2 + B * 4, .4, .5),
        ('whoosh', T3, .5, .25), ('t_impact', T3 + B, .8, .4), ('stamp', T3 + B * 2, .4, .45), ('stamp', T3 + B * 7, .4, .55)]
DUR = round(T3 + B * 13, 2)
build('reel-onas', 'Nikt nie czyta Twojego O nas', DUR, css, body, js, sfx, music=('monplaisir-be-a-good-punk', 45.85, .32),
      imgs=['sites/komis-auto/fonts/archivo/archivo-latin-ext-wght-normal.woff2', 'sites/komis-auto/fonts/archivo/archivo-latin-wght-normal.woff2',
            'sites/zlota-godzina/fonts/cormorant/cormorant-latin-ext-wght-italic.woff2', 'sites/zlota-godzina/fonts/cormorant/cormorant-latin-wght-italic.woff2'])
