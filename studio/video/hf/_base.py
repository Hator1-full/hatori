"""Wspólny szablon rolek HyperFrames Szkico. Użycie w pliku spec.py rolki:
    from _base import build; build('reel-x', title, dur, css, body, js, sfx=[(nazwa,t,dł,głośność)], music=('szegvari',20,.3))
Kopiuje assets (gsap, Jost, sfx, muzyka, obrazy), pisze index.html. Pomocniki JS: bIn/bOut/fIn/fOut/typeIn/mv/clk, tl."""
import shutil
from pathlib import Path
HF = Path(__file__).resolve().parent
VID = HF.parent
ROOT = VID.parents[1]
MUSIC = {'szegvari': 'szegvari-synthwave-electropop.mp3', 'komiku': 'komiku-action-techno.mp3'}
CUR = '<svg width="70" height="70" viewBox="0 0 70 70"><path d="M8 6l0 48 13-12 9 21 9-4-9-20 18-1z" fill="#111213" stroke="#F7F7F5" stroke-width="3.5" stroke-linejoin="round"/></svg>'
CK = '<svg width="36" height="32" viewBox="0 0 36 32"><path d="M4 16l9 9L32 5" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BASE_CSS = r'''@font-face{font-family:'Jost';font-weight:100 900;font-display:block;src:url(assets/fonts/jost-latin-ext-wght-normal.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F,U+20A0-20C0,U+A720-A7FF}
@font-face{font-family:'Jost';font-weight:100 900;font-display:block;src:url(assets/fonts/jost-latin-wght-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+2000-206F,U+2212}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden;background:#111213;font-family:'Jost',sans-serif}
#reel{position:relative;width:1080px;height:1920px;overflow:hidden}
#st{position:absolute;left:0;top:0;width:1080px;height:1920px}
.L{position:absolute;left:0;width:1080px;text-align:center;white-space:nowrap;perspective:900px}
.w{display:inline-block;margin:0 .12em}
.dark{position:absolute;inset:0;background:radial-gradient(80% 55% at 50% 48%,#26201F 0%,#151617 55%,#0B0C0C 100%);color:#F7F7F5}
.light{position:absolute;inset:0;background:radial-gradient(90% 60% at 50% 45%,#FFFFFF 0%,#F4F4F1 55%,#E9E9E5 100%);color:#111213}
.cur{position:absolute;left:0;top:0;width:70px;height:70px;z-index:50;transform-origin:8px 6px;opacity:0}
.rip{position:absolute;left:-40px;top:-40px;width:96px;height:96px;border-radius:50%;box-shadow:0 0 0 3px rgba(232,103,95,.9);opacity:0}
.r{color:#E8675F}.rd{color:#B02E28}
'''
BASE_JS = r'''const tl=gsap.timeline({paused:true});
const IN={opacity:1,y:0,scale:1,filter:'blur(0px)',duration:.7,ease:'expo.out'};
const bIn=(s,t,o={})=>tl.fromTo(s,{opacity:0,y:o.y??46,scale:o.s??.92,filter:'blur(16px)'},{...IN,...o.to},t);
const bOut=(s,t,o={})=>tl.to(s,{opacity:0,y:o.y??-46,scale:o.s??1,filter:'blur(14px)',duration:o.d??.45,ease:'expo.in'},t);
const fIn=(s,t,d=.6)=>tl.fromTo(s,{opacity:0,rotationX:-90,y:30,transformOrigin:'50% 100%'},{opacity:1,rotationX:0,y:0,duration:d,ease:'expo.out'},t);
const fOut=(s,t)=>tl.to(s,{opacity:0,rotationX:90,y:-24,transformOrigin:'50% 0%',duration:.16,ease:'power2.in'},t);
const typeIn=(el,txt,t,cps)=>{const o={n:0};tl.to(o,{n:txt.length,duration:txt.length/cps,ease:'none',onUpdate:()=>{el.textContent=txt.slice(0,Math.round(o.n))}},t)};
const mv=(c,x,y,t,d=.7)=>tl.to(c,{x,y,duration:d,ease:'power3.inOut'},t);
const clk=(c,r,t)=>{tl.to(c,{scale:.82,duration:.08,ease:'power2.out'},t).to(c,{scale:1,duration:.16,ease:'back.out(3)'},t+.08);
 tl.fromTo(r,{opacity:.9,scale:.3},{opacity:0,scale:1.4,duration:.45,ease:'expo.out',immediateRender:false},t)};
'''


def cursor(i=''):
    return f'<div class="cur" id="cur{i}"><i class="rip" id="rip{i}"></i>{CUR}</div>'


def build(name, title, dur, css, body, js, sfx=(), music=('szegvari', 20, .3), imgs=()):
    used = [f.stem for f in (HF / 'specs').glob('*.py') if f.stem != name and f"music=('{music[0]}'" in f.read_text()]
    used += [r for m, r in {'dancefloor-ok-all-right': 'reel-priv', 'szegvari': 'reel-zamow', 'komiku': 'reel-fanpage'}.items() if m == music[0] and r != name]
    if used: raise SystemExit(f'Muzyka {music[0]} jest już w {used}: każda rolka ma własny utwór (studio/video/music)')
    d = HF / name; a = d / 'assets'
    (a / 'sfx').mkdir(parents=True, exist_ok=True); (a / 'img').mkdir(exist_ok=True)
    src = HF / 'reel-zamow/assets'
    if not (a / 'gsap.min.js').exists(): shutil.copy(src / 'gsap.min.js', a)
    if not (a / 'fonts').exists(): shutil.copytree(src / 'fonts', a / 'fonts')
    shutil.copy(ROOT / 'studio/brand/logo/szkico-lockup-dark.svg', a)
    shutil.copy(ROOT / 'studio/brand/logo/szkico-lockup-light.svg', a)
    shutil.copy(VID / 'music' / MUSIC.get(music[0], music[0] + '.mp3'), a / 'music.mp3')
    for n, *_ in sfx:
        f = VID / 'sfx/wx' / f'{n}.wav'
        shutil.copy(f if f.exists() else src / 'sfx' / f'{n}.wav', a / 'sfx')
    for im in imgs: shutil.copy(ROOT / im, a / 'img')
    aud = [f'<audio id="mu" class="clip" data-start="0" data-duration="{dur}" data-media-start="{music[1]}" data-track-index="10" data-volume="{music[2]}" src="assets/music.mp3"></audio>']
    aud += [f'<audio id="x{i}" class="clip" data-start="{t}" data-duration="{l}" data-track-index="{30+i}" data-volume="{v}" src="assets/sfx/{n}.wav"></audio>' for i, (n, t, l, v) in enumerate(sfx)]
    html = f'''<!doctype html>
<html lang="pl"><head><meta charset="utf-8"><title>{title}</title>
<script src="assets/gsap.min.js"></script>
<style>
{BASE_CSS}{css}
</style></head><body>
<div id="reel" data-composition-id="{name}" data-start="0" data-duration="{dur}" data-width="1080" data-height="1920">
<div id="st" class="clip" data-start="0" data-duration="{dur}" data-track-index="1">
{body}
</div>
{chr(10).join(aud)}
</div>
<script>
{BASE_JS}{js}
tl.to({{}},{{duration:.01}},{dur - .01});
window.__timelines=window.__timelines||{{}};window.__timelines['{name}']=tl;
</script>
</body></html>
'''
    (d / 'index.html').write_text(html)
    print('ok', d / 'index.html')
