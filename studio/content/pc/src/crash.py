"""reel-crash: laboratorium testów zderzeniowych strony. SCR=<katalog ekranu> blender -b -P crash.py -- <out> [klatki]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b3d; from b3d import *
b3d.H0 = H0 = W0 * 932 / 430
C = CUES['crash']; SCR = os.environ['SCR']; sc = setup(C['dur']); rnd = random.Random(7); NFR = sc.frame_end
EXP = {int(k): v for k, v in json.load(open(SCR + '/export.json')).items()}
ex = lambda t: EXP[max(1, min(NFR, round(t * FPS) + 1))]
sun = lambda t: p(t, C['sun'], .55) * (1 - p(t, C['off'], .6))
ws = world('#FFFFFF', 1.0, os.path.expanduser('~/.claude/references/mg-styles-15/assets/hdri/studio_small_09_2k.hdr'), 120)
floor = mat('posadzka', '#DADBD9', .28, coat=.15, bump=(.6, .03), ramp=[(.35, '#D2D3D1'), (.65, '#E2E3E1')], noise=(.05, 8), rough_var=.06); wallm = mat('sciana', '#E4E5E3', .8)
wht = mat('bialy', '#F2F2EF', .35, coat=.3); blk = mat('czarny', '#17181A', .4, coat=.3); steel = mat('stal', '#C9CCD0', .22, 1.); alu = mat('alu', '#B9BDC2', .38, .9); graph = mat('rama', '#26282C', .28, .9); glassb = mat('szklo_cz', '#050608', .06, coat=1.); rub = mat('guma', '#222326', .75)
red = mat('czerwien', '#C2362F', .28, coat=.8); redm = mat('czerwien_p', '#C2362F', .4, coat=.4); off = mat('nieakt', '#C4C6C4', .5)

def target(r, **k):                                                          # tarcza crash-testu: czarno-białe ćwiartki
    e = link(bpy.data.objects.new('tarcza', None), **k)
    for i in range(4):
        bm = bmesh.new(); vs = [bm.verts.new((0, 0, 0))] + [bm.verts.new((r * math.cos(a), 0, r * math.sin(a))) for a in (math.radians(i * 90 + j * 90 / 24) for j in range(25))]; bm.faces.new(vs[::-1]); obj('cw', bm, blk if i % 2 else wht, parent=e)
    bm = bmesh.new(); vs = [[bm.verts.new((q * math.cos(a), -.01, q * math.sin(a))) for q in (r, r * 1.07)] for a in (2 * math.pi * j / 96 for j in range(96))]
    for j in range(96): bm.faces.new((vs[j][0], vs[j][1], vs[(j + 1) % 96][1], vs[(j + 1) % 96][0]))
    obj('obw', bm, blk, parent=e); return e

# --- hala
cube('podloga', (600, 700, 2), floor, 0, loc=(0, 150, -1)); cube('sciana', (600, 4, 300), wallm, 0, loc=(0, 262, 140))
for x in range(-7, 8): cube('panel', (.5, .5, 260), alu, 0, loc=(x * 40 + 20, 259.6, 130))
target(17, loc=(-38, 259, 19)); target(9, loc=(-74, 259, 24))
for i in range(5): cube('miara', (6, .6, 10), blk if i % 2 else wht, 0, loc=(84, 259, 5 + i * 10))
for x in (-4.2, 4.2): cube('szyna', (.9, 330, .5), steel, .08, loc=(x, 150, .25)); cube('szynap', (2.4, 330, .16), graph, .03, loc=(x, 150, .08))
for i in range(26): cube('podklad', (13, 1.6, .12), alu, .03, loc=(0, 2 + i * 12, .06))
for i in range(12):
    for s in (-1, 1): 
        for j in range(4): cyl('slupek', .9, 2.6, blk if j % 2 else wht, .03, seg=32, loc=(s * (15 + i * .8), 14 + i * 20, 1.3 + j * 2.6))
for i in range(5): pn, _ = emis('panelsw', '#FFFFFF', 3.2); cube('lampasuf', (60, 7, 1), pn, .2, loc=(0, 40 + i * 48, 112))

# --- stanowisko: brama z wyświetlaczem, kolumna z 4 kontrolkami
for s in (-1, 1): cube('slup', (1.1, 1.1, 25.2), wht, .1, loc=(s * 9.4, 3.2, 12.6)); cube('stopa', (4, 5, .9), blk, .12, loc=(s * 9.4, 3.2, .45)); target(1.25, loc=(s * 9.4, 2.55, 20.6))
cube('belka', (20.4, 1.3, 1.5), wht, .12, loc=(0, 3.2, 25.0))
cube('wysw', (8.6, 1.4, 2.9), rub, .22, loc=(-.4, 1.9, 23.2)); dig, _ = emis('cyfry', '#F7F7F5', 1.0)
def disp(items):                                                             # [(od, do, tekst)]
    for a, b, tx in items: hide(text(tx, 1.95, dig, loc=(-.4, 1.17, 23.18), rot=(90, 0, 0)), lambda t, a=a, b=b: a <= t < b)
P = C['press']; TP = C['taps']
disp([(0, P[0], '430 px'), *[(P[i], P[i + 1] if i < 3 else TP[0] - .3, f'{w} px') for i, w in enumerate((390, 375, 360, 320))], (TP[0] - .3, TP[0], '× 0'), *[(TP[i], TP[i + 1] if i < 9 else C['num'], f'× {i + 1}') for i in range(10)],
      (C['num'], C['fix'], '8 z 9 cyfr'), (C['fix'], C['sun'], '9 z 9 cyfr'), (C['sun'], C['off'] + .2, '100 000 lx'), (C['off'] + .2, 99, '4 z 4')])
CX, CY = 6.55, 2.6; LZ = [19.0, 15.7, 12.4, 9.1]; CK = [C['ck1'], C['ck2'], C['ck3'], C['ck4']]
cube('kolumna', (3.3, .9, 14.6), wht, .3, loc=(CX, CY + .5, 14.05)); cube('kolnoga', (1.0, .7, 8), alu, .1, loc=(CX, CY + .6, 3.6))
def check(name, s, th, mt, **k):
    pts = [(-.95, .12), (-.28, -.62), (1.02, .78)]; w = .2; o = tube(name, [(x * s, y * s, 0) for x, y in pts], w * s, mt, smooth=False, **k); o.data.bevel_resolution = 8; o.scale.z = th; return o
ghost, hot = [], []
for i, z in enumerate(LZ):
    cyl('gniazdo', 1.34, .3, blk, .08, loc=(CX, CY - .02, z), rot=(90, 0, 0)); cyl('tarczka', 1.14, .2, wht, .05, loc=(CX, CY - .12, z), rot=(90, 0, 0))
    ghost.append(check(f'szary{i}', .72, .6, off, loc=(CX, CY - .26, z), rot=(90, 0, 0)))
    m = mat(f'zar{i}', '#D2382F', .25, coat=.8); e = m.node_tree.nodes['Principled BSDF'].inputs; e['Emission Color'].default_value = (*lin('#E8453C'), 1)
    anim(e['Emission Strength'], 'default_value', lambda t, i=i: .25 + 2.6 * (1 - p(t, CK[i], .5)) if t >= CK[i] else 0.)
    hot.append(check(f'czerw{i}', .8, .8, m, rot=(90, 0, 0)))

# --- wózek i telefon
SL = link(bpy.data.objects.new('wozek', None)); PZ = 13.6
def ypos(t):
    if t < C['dock']: return 62 * (1 - (t / C['dock']) ** 1.35)
    x = t - C['dock']; return 1.5 * math.exp(-6.5 * x) * abs(math.sin(11 * x))
anim(SL, 'location', lambda t: ypos(t), 1)
cube('plyta', (11.6, 9, 1.5), wht, .2, parent=SL, loc=(0, 1, 2.0)); cube('plyta2', (12.2, 9.6, .5), graph, .12, parent=SL, loc=(0, 1, 1.2)); cube('zderzak', (9, .8, 1.3), rub, .2, parent=SL, loc=(0, -3.8, 2.0))
for x in (-4.2, 4.2):
    for y in (-2.4, 4.4): w_ = cyl('kolo', .85, .8, rub, .1, parent=SL, loc=(x, y, .95), rot=(0, 90, 0))
for s in (-1, 1): target(.62, parent=SL, loc=(s * 4.7, -3.52, 2.02))
cube('grzbiet', (3.4, .9, 9), alu, .15, parent=SL, loc=(0, 1.5, 7.0)); cube('oparcie', (2.6, .6, 6), blk, .15, parent=SL, loc=(0, .8, 12))
cube('kolyska', (5.2, 1.9, .8), blk, .15, parent=SL, loc=(0, -.15, PZ - H0 / 2 - .72))
for s in (-1, 1): cube('zatrzask', (9, 1.2, .9), wht, .15, parent=None, loc=(0, 0, -50))
scr, sw, sstr = screen_mat('ekran', SCR, 1, NFR, W0, H0); dxm = W0 * (1 - 320 / 430) / 2
dx = lambda t: W0 * (1 - ex(t)['w'] / 430) / 2
ph, bd, gls, scn, keys = phone('tel', scr, graph, glassb, parent=SL); ph.location = (0, 0, PZ); ph.rotation_euler = (math.radians(90), 0, 0)
anim(ph, 'rotation_euler', lambda t: math.radians(90 + (5 * (t / C['dock']) ** 2 if t < C['dock'] else 5 * math.exp(-7 * (t - C['dock'])) * math.cos(17 * (t - C['dock']))) * (1 if t < 3 else 0) + (3.2 * math.exp(-8 * (t - C['stamp'])) * math.cos(19 * (t - C['stamp'])) if t >= C['stamp'] else 0)), 0)
for o in (bd, gls, scn):
    kb = squeeze_key(o, dxm); kb.slider_min = -1; anim(kb, 'value', lambda t: dx(t) / dxm)
for k in keys: anim(k, 'location', lambda t: W0 / 2 + .3 - dx(t), 0)
anim(sw, 'default_value', lambda t: W0 * ex(t)['w'] / 430); anim(sstr, 'default_value', lambda t: 1 + .3 * sun(t))
# nadpalone brzegi: maska z odległości od krawędzi i szumu
nt = scr.node_tree; N, Lk = nt.nodes.new, nt.links.new; em = next(n for n in nt.nodes if n.type == 'EMISSION'); src = em.inputs[0].links[0].from_socket
tc = N('ShaderNodeTexCoord'); sp = N('ShaderNodeSeparateXYZ'); Lk(tc.outputs['Object'], sp.inputs[0]); nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.1; nz.inputs['Detail'].default_value = 7; Lk(tc.outputs['Object'], nz.inputs['Vector'])
def M(op, *a):
    n = N('ShaderNodeMath'); n.operation = op
    for i, v in enumerate(a): (Lk(v, n.inputs[i]) if hasattr(v, 'node') else setattr(n.inputs[i], 'default_value', v))
    return n.outputs[0]
ed = M('MINIMUM', M('SUBTRACT', W0 / 2, M('ABSOLUTE', sp.outputs[0])), M('SUBTRACT', H0 / 2, M('ABSOLUTE', sp.outputs[1]))); mr = N('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; Lk(M('SUBTRACT', ed, M('MULTIPLY', M('SUBTRACT', nz.outputs[0], .42), 2.6)), mr.inputs[0]); mr.inputs[1].default_value = .32; mr.inputs[2].default_value = -.25
burn = M('MULTIPLY', mr.outputs[0], 0.); mm = N('ShaderNodeMix'); mm.data_type = 'RGBA'; Lk(burn, mm.inputs[0]); Lk(src, mm.inputs[6]); mm.inputs[7].default_value = (.02, .012, .008, 1); Lk(mm.outputs[2], em.inputs[0])
anim(burn.node.inputs[1], 'default_value', lambda t: .93 * p(t, C['sun'] + .5, 1.2, 'lin'))
# zaciski na dolnych rogach
def jaw(t): return W0 / 2 + .28 + .55 - dx(t) + 2.3 * (1 - p(t, C['clamp'] - .16, .16, 'in') + p(t, C['open'], .3, 'out'))
for s in (-1, 1):
    j = link(bpy.data.objects.new('zacisk', None), parent=SL, loc=(0, 0, PZ - 5.4)); cube('szczeka', (1.0, 2.1, 2.2), wht, .16, parent=j); cube('guma', (.14, 1.5, 1.7), rub, .05, parent=j, loc=(-s * .54, 0, 0)); cube('palec', (.95, .35, 1.3), blk, .1, parent=j, loc=(-s * .42, -1.0, 0)); cyl('trzpien', .32, 5, steel, .03, parent=j, loc=(s * 2.8, 0, 0), rot=(0, 90, 0)); cube('silownik', (2.6, 1.6, 1.7), blk, .15, parent=SL, loc=(s * 7.4, 0, PZ - 5.4)); cube('wspornik', (1.2, 1.2, 6), wht, .12, parent=SL, loc=(s * 7.4, 1, PZ - 8.5)); cube('ramie', (4.6, 1.2, .8), wht, .12, parent=SL, loc=(s * 5.6, 1, 2.9))
    anim(j, 'location', lambda t, s=s: s * jaw(t), 0)
# prasa
def plate(t):
    a = p(t, P[0] - .62, .4, 'out') * (1 - p(t, C['rel'], .45, 'io')); return W0 / 2 + .28 + .42 - (dx(t) if t < C['rel'] else dx(C['rel'] - .02)) + 9.5 * (1 - a) + .25 * (1 - p(t, P[0] - .2, .1))
for s in (-1, 1):
    q = link(bpy.data.objects.new('prasa', None), loc=(0, 0, PZ + 1.2)); cube('docisk', (.8, 3.4, 7.6), wht, .12, parent=q)
    for i in range(4): cube('pas', (.84, 3.44, .95), blk, .04, parent=q, loc=(0, 0, -2.85 + i * 1.9))
    for z in (-2.2, 2.2): cyl('tlok', .55, 26, steel, .04, parent=q, loc=(s * 13.4, 0, z), rot=(0, 90, 0)); cyl('kolnierz', .95, .7, blk, .1, parent=q, loc=(s * .75, 0, z), rot=(0, 90, 0))
    anim(q, 'location', lambda t, s=s: s * plate(t), 0)

# --- mechaniczny palec: czubek w (0,0,0), trzpień wzdłuż +z lokalnego
FD = Vector((.42, -.70, -.58)).normalized(); F = link(bpy.data.objects.new('palec', None)); F.rotation_mode = 'QUATERNION'; F.rotation_quaternion = FD.to_track_quat('Z', 'Y')
lathe('czub', [(0, 0), (.22, .03), (.38, .14), (.46, .34), (.46, .9), (.3, 1.0), (0, 1.0)], red, 48, parent=F); cyl('tl', .24, 3.6, steel, .03, parent=F, loc=(0, 0, 2.6))
FB = link(bpy.data.objects.new('korpus', None)); FB.rotation_mode = 'QUATERNION'; FB.rotation_quaternion = F.rotation_quaternion
cyl('cewka', .95, 4.4, blk, .14, parent=FB, loc=(0, 0, 5.6)); cyl('pierscien', 1.0, .5, wht, .08, parent=FB, loc=(0, 0, 4.2)); cyl('pierscien2', 1.0, .5, wht, .08, parent=FB, loc=(0, 0, 6.8)); cyl('ramie2', .6, 30, wht, .06, parent=FB, loc=(0, 0, 22))
def at(uv, t=None): return Vector(((uv[0] - .5) * W0, 0, PZ + (.5 - uv[1]) * H0))
e0 = ex(TP[0]); hs = at(e0['snd']) + Vector((W0 * .27, -.06, .5)); hk = at(ex(C['fix'])['k6']) + Vector((.22, -.06, .45)); FAR = Vector((9, -9, -13))
SEND = Vector((4.66, -9.0, 13.45))                                           # przycisk wysyłki na pasku wiadomości
def hits(t, c): x = t - c; return max(0, 1 - abs(x) / .075) if x < 0 else math.exp(-x * 16)
def fbase(t):
    v = hs + FAR * (1 - p(t, TP[0] - .75, .62)); v = v.lerp(hk, p(t, C['fix'] - .75, .6)); v = v.lerp(hk + FAR, p(t, C['fix'] + .22, .6)); return v.lerp(SEND, p(t, C['send'] - .75, .62)).lerp(SEND + FAR * .9, p(t, C['send'] + .2, .6))
def fstroke(t): return .95 * (1 - max(max(hits(t, c) for c in TP), hits(t, C['fix']), hits(t, C['send'])))
for i in range(3): anim(FB, 'location', lambda t, i=i: fbase(t)[i], i); anim(F, 'location', lambda t, i=i: (fbase(t) + FD * fstroke(t))[i], i)

# --- jedna karteczka „1 zapytanie” z boku telefonu
KA = slab('kartka', 5.6, 2.7, .3, .1, wht, .03, rot=(90, 0, 0)); cu = text('1 zapytanie', .86, mat('druk', '#111213', .6), parent=KA, loc=(-.35, 0, .02)); check('kck', .34, .5, red, parent=KA, loc=(2.15, .05, .03))
kx = lambda t: -W0 / 2 + 2.6 - 5.55 * (1 - math.exp(-9 * max(0, t - C['card'])) * math.cos(9 * max(0, t - C['card']))) + 0
anim(KA, 'location', lambda t: kx(t) - 12 * p(t, C['num'] - .1, .5, 'in'), 0); KA.location.y = .42; KA.location.z = at(e0['snd']).z - 1.4; hide(KA, lambda t: C['card'] - .03 <= t < C['num'] + .6)

# --- słońce: reflektor zjeżdża z góry
SU = link(bpy.data.objects.new('slonce', None)); cyl('klosz', 3.7, 4.6, blk, .3, r2=2.2, parent=SU, loc=(0, 0, 2.2)); cyl('obr', 3.7, .7, blk, .12, parent=SU); dm, ds = emis('zar', '#FFC22E', 0.); cyl('tarcza_s', 3.2, .1, dm, 0, parent=SU, loc=(0, 0, -.36)); cyl('wys', .3, 3, alu, .05, parent=SU, loc=(0, 0, 5.8)); anim(ds, 'default_value', lambda t: .25 + 2.6 * sun(t))
sp0 = Vector((-2.6, 9, 30.2)); SU.rotation_mode = 'QUATERNION'; SU.rotation_quaternion = (sp0 - Vector((-3, -40, 15))).to_track_quat('Z', 'Y'); lin_ = cyl('linka', .16, 60, blk, 0, loc=(0, 0, 0))
su = lambda t: sp0 + Vector((0, 0, 22)) * (1 - p(t, C['sun'] - .5, .7, 'out') + p(t, C['off'] + .1, .7, 'in'))
for i in range(3): anim(SU, 'location', lambda t, i=i: su(t)[i], i); anim(lin_, 'location', lambda t, i=i: (su(t) + Vector((0, 3.4, 32)))[i], i)
hm = bpy.data.materials.new('poswiata'); hm.use_nodes = True; hn = hm.node_tree; hn.nodes.clear(); hN = hn.nodes.new; hL = hn.links.new     # miękka poświata: emisja gasnąca z promieniem
hc, hl, hr, hp, he, ht, ha, ho = (hN(k) for k in ('ShaderNodeTexCoord', 'ShaderNodeVectorMath', 'ShaderNodeMapRange', 'ShaderNodeMath', 'ShaderNodeEmission', 'ShaderNodeBsdfTransparent', 'ShaderNodeMixShader', 'ShaderNodeOutputMaterial'))
hl.operation = 'LENGTH'; hr.inputs[1].default_value = 12.; hr.inputs[2].default_value = 3.; hp.operation = 'POWER'; hp.inputs[1].default_value = 2.2; he.inputs[0].default_value = (*lin('#FFD45A'), 1); he.inputs[1].default_value = 1.1
hg = hN('ShaderNodeMath'); hg.operation = 'MULTIPLY'
for a, b in ((hc.outputs['Object'], hl.inputs[0]), (hl.outputs['Value'], hr.inputs[0]), (hr.outputs[0], hp.inputs[0]), (hp.outputs[0], hg.inputs[0]), (hg.outputs[0], ha.inputs[0]), (ht.outputs[0], ha.inputs[1]), (he.outputs[0], ha.inputs[2]), (ha.outputs[0], ho.inputs[0])): hL(a, b)
anim(hg.inputs[1], 'default_value', lambda t: .85 * sun(t)); hal = cyl('poswiata', 12, .01, hm, 0, parent=SU, loc=(0, 0, -.5)); hal.visible_shadow = hal.visible_diffuse = hal.visible_glossy = False
sl = area('slonceL', (6.4, -7.5, 24), (0, 0, PZ), 5, 1., (1, .93, .78)); E1 = sl.data.energy; anim(sl.data, 'energy', lambda t: E1 * 10 * sun(t)); anim(ws, 'default_value', lambda t: 1.0 + 1.5 * sun(t))

# --- ✓ → pieczęć → wiadomość
MP = Vector((.2, -8.5, 14.2))
def ckpos(i, t):
    a = Vector((CX, CY - .3, LZ[i])); k = p(t, C['merge'] + i * .05, .46, 'io'); return a.lerp(MP, k) + Vector((-1.2 * (1 if i % 2 else -1), -4.0, 1.4)) * math.sin(math.pi * k)
for i, o in enumerate(hot):
    for a in range(3): anim(o, 'location', lambda t, i=i, a=a: ckpos(i, t)[a], a)
    for a in range(3): anim(o, 'scale', lambda t, i=i, a=a: (max(.001, p(t, CK[i] - .04, .28, 'back')) * (1 + .5 * p(t, C['merge'], .4)) * (1 - .9 * p(t, C['merge'] + .42 + i * .03, .12))) * (.8 if a == 2 else 1), a)
    hide(o, lambda t, i=i: CK[i] - .04 <= t < C['merge'] + .56 + i * .03)
    st = check(f'stale{i}', .8, .64, bpy.data.materials[f'zar{i}'], loc=(CX, CY - .28, LZ[i]), rot=(90, 0, 0)); hide(st, lambda t: t >= C['merge'] - .02)
BW, BH = 12.4, 3.3; ST = link(bpy.data.objects.new('pieczec', None)); ST.rotation_mode = 'XYZ'; dsq = (BW - 9.2) / 2
sb = slab('stempel', BW, BH, .55, .5, redm, .1, parent=ST, loc=(0, 0, .5)); wb = slab('wiad', BW - .24, BH - .24, .46, .06, wht, .02, parent=ST, loc=(0, 0, -.02), rot=(180, 0, 0)); rim = slab('ramka', BW - .5, BH - .5, .42, .05, wht, .02, parent=ST, loc=(0, 0, .53)); rin = slab('ramka2', BW - .8, BH - .8, .34, .06, redm, .02, parent=ST, loc=(0, 0, .55))
wide = lambda t: p(t, C['pill'] + .1, .5)
for o in (sb, wb, rim, rin): kb = squeeze_key(o, dsq); anim(kb, 'value', lambda t: 1 - wide(t))
gt = text('GOTOWA', 2.0, wht, parent=ST, loc=(0, -.03, .57))
ink = mat('atrament', '#111213', .6); msg = 'twojafirma.pl'
for n in range(1, len(msg) + 1):
    t0 = C['typ'] + (n - 1) * .1; t1 = C['typ'] + n * .1 if n < len(msg) else C['send'] + 1; hide(text(msg[:n], 1.45, ink, font=F500, align='LEFT', parent=ST, loc=(-5.5, 0, -.05), rot=(180, 0, 0)), lambda t, a=t0, b=t1: a <= t < b)
def wcar(t): return min(len(msg), max(0, int((t - C['typ']) / .1) + 1)) if t >= C['typ'] else 0
adv = []; probe = bpy.data.objects.new('pr', bpy.data.curves.new('pr', 'FONT')); probe.data.font = bpy.data.fonts.load(F500, check_existing=True); probe.data.size = 1.45; link(probe)
for n in range(len(msg) + 1): probe.data.body = msg[:n] or ' '; bpy.context.view_layer.update(); adv.append(probe.dimensions.x if n else 0)
bpy.data.objects.remove(probe)
car = cube('kursor', (.09, 1.5, .02), red, 0, parent=ST, loc=(0, 0, -.06)); anim(car, 'location', lambda t: -5.4 + adv[wcar(t)] + .1, 0); hide(car, lambda t: C['pill'] + .3 < t < C['send'])
snb = cyl('wyslij', 1.12, .3, red, .08, parent=ST, loc=(4.66, 0, -.1)); arw = link(bpy.data.objects.new('strz', None), parent=ST, loc=(4.66, 0, -.28), rot=(180, 0, 0))
tube('a1', [(-.45, 0, 0), (.45, 0, 0)], .1, wht, smooth=False, parent=arw); tube('a2', [(.08, .38, 0), (.46, 0, 0), (.08, -.38, 0)], .1, wht, smooth=False, parent=arw)
for o in (snb, arw):
    for a in range(3): anim(o, 'scale', lambda t: max(.001, p(t, C['pill'] + .42, .35, 'back')), a)
    hide(o, lambda t: C['pill'] + .42 < t < C['send'] + 1)
SF = Vector((0, -.62, PZ + .3)); MF = Vector((0, -9.0, 13.45))
def spos(t):
    a = p(t, C['stamp'] - .2, .2, 'in'); v = (MP + Vector((0, -1.6, .4)) * p(t, C['merge'] + .5, .2)).lerp(SF, a); v = v.lerp(MF, p(t, C['pill'], .62)); return v + Vector((2, 60, 46)) * p(t, C['send'] + .16, .8, 'in') + Vector((0, .5, 0)) * hits(t, C['send'])
srot = lambda t: (90 + 180 * p(t, C['pill'] + .04, .58) - 24 * p(t, C['send'] + .16, .5, 'in'), 9 * p(t, C['merge'] + .5, .2) * (1 - p(t, C['pill'], .45)), 0)
for i in range(3): anim(ST, 'location', lambda t, i=i: spos(t)[i], i); anim(ST, 'rotation_euler', lambda t, i=i: math.radians(srot(t)[i]), i); anim(ST, 'scale', lambda t: max(.001, p(t, C['merge'] + .46, .22, 'back')), i)
for o in (sb, wb): hide(o, lambda t: C['merge'] + .46 <= t < C['send'] + 1.0)
for o in (gt, rim, rin): hide(o, lambda t: C['merge'] + .46 <= t < C['pill'] + .5)

# --- światło
area('gora', (-10, -16, 58), (0, 0, 10), 40, .82, (1, .99, .97)); area('bok', (34, -26, 30), (0, 0, 12), 18, .42, (.9, .95, 1)); area('tyl', (-30, 50, 50), (0, 20, 8), 30, .35)

# --- kamera: jeden ciągły przejazd
bz = at(e0['snd']).z
TR = [(1.2, 0, 15.6, -13, 7.5, 61, .3), (.2, 2.6, (1.3, 0, 17.4, 8, 4, 54, .42)), (2.45, 3.75, (.9, 0, 14.6, 5, 3, 40, .42)), (3.9, 5.5, (1.35, 0, 15.0, -5, 2, 38, .42)), (5.55, 6.55, (.75, 0, bz - 1.3, -13, 4, 24.5, .3)), (7.35, 8.35, (-1.5, 0, bz - 1.0, 5, 3, 43.5, .42)),
      (8.75, 9.75, (.35, 0, 12.4, 10, 3, 28.5, .32)), (10.75, 11.75, (1.2, 0, 16.6, -7, 2, 45, .42)), (12.9, 14.6, (.9, 0, 14.3, 3, 3, 44, .5)), (16.0, 17.1, (.35, -2, 12.6, -6, 3, 42, .5)), (18.5, 20.6, (.3, 0, 17.6, 5, 4, 62, .45)), (19.5, 25, (.3, 0, 17.6, 9, 4, 59, .45))]
def pose(t):
    tg, az, el, d, ap = track(TR, t); y = ypos(max(0, t)) if t < C['dock'] else 0; m = p(t, C['merge'], .5) * (1 - p(t, C['stamp'] - .3, .3)) + p(t, C['pill'], .6) * (1 - p(t, C['send'] + .2, .7))
    return tg, az, el, d, ap, d + y * .98 - 8.6 * m
camera(pose); run('crash')
