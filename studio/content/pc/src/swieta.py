"""reel-swieta: świąteczny stół. SCR=<katalog ekranu> blender -b -P swieta.py -- <out> [klatki]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b3d import *
C = CUES['swieta']; SCR = os.environ['SCR']; sc = setup(C['dur']); rnd = random.Random(25)
EXP = {int(k): v for k, v in json.load(open(SCR + '/export.json')).items()}
bg = world('#0B0D14', .22, os.path.expanduser('~/.claude/references/mg-styles-15/assets/hdri/studio_small_09_2k.hdr'), 40)
wood = mat('drewno', '#3A2418', .42, coat=.25, ramp=[(.3, '#1F120B'), (.5, '#3B2417'), (.72, '#54351F')], noise=(.55, 9), stretch=(.16, 2.2, 2.2), bump=(2.2, .16), rough_var=.1)
walnut = mat('orzech', '#2B1A10', .3, coat=.6, ramp=[(.35, '#1B0F08'), (.65, '#4A2C18')], noise=(1.4, 6), stretch=(.3, .3, 3))
brass = mat('mosiadz', '#C79A4B', .22, 1.); steel = mat('stal', '#D9DBDE', .17, 1.)
snow = mat('snieg', '#F2F6FB', .75, sss=.25, bump=(5, .35)); white = mat('porcelana', '#F3F1EB', .16, coat=.7)
wall = mat('tynk', '#C9B08F', .8, bump=(7, .25)); plank = mat('deski', '#7A3A2C', .7, bump=(3, .3), ramp=[(.3, '#5B271E'), (.7, '#8A4433')], noise=(1.2, 5), stretch=(1, 1, 6))
dark = mat('grafit', '#1B1D21', .45, .4); graph = mat('rama', '#2A2C30', .28, .9); glassb = mat('szklo_cz', '#050608', .06, coat=1.)
pine = mat('swierk', '#1F4A33', .7, bump=(6, .4)); red = mat('czerwien', '#B02E28', .4, coat=.5)

# --- stół
for i in range(-6, 9): cube(f'deska{i}', (170, 13.9, 3), wood, .22, loc=(rnd.uniform(-30, 30), i * 14 - 4, -1.5))
# --- tło: ściana, okno z zimnym światłem, girlanda i choinka w rozmyciu
cube('sciana', (260, 2, 160), mat('sciana', '#2B211D', .9), 0, loc=(0, 118, 50))
win, _ = emis('niebo', '#7FA6DE', 1.5); cube('okno', (34, .5, 52), win, 0, loc=(-34, 116, 48))
for x, z, w, h in ((-34, 48, 2, 52), (-34, 50, 34, 2), (-52, 48, 2.6, 56), (-16, 48, 2.6, 56), (-34, 21.5, 40, 3), (-34, 75, 40, 3)): cube('szpros', (w, 1.5, h), dark, 0, loc=(x, 114.8, z))
bulb, bs1 = emis('zarowka', '#FFB257', 9.); bulb2, bs2 = emis('zarowka2', '#FF7A4A', 6.)
for q, v in ((bs1, 9.), (bs2, 6.)): anim(q, 'default_value', lambda t, v=v: v * (1 - .86 * p(t, C['logo'] - .9, 1.1)))   # girlanda przygasa pod logo
for k, (y, z0, sag, n, x0, x1) in enumerate(((100, 62, 13, 17, -70, 70), (92, 45, 10, 15, -62, 66), (84, 27, 8, 14, -50, 60))):
    for i in range(n):
        u = i / (n - 1); ball('z', .62, bulb if (i + k) % 4 else bulb2, 12, loc=(mix(x0, x1, u) + rnd.uniform(-1.5, 1.5), y, z0 - sag * math.sin(math.pi * ((u * 2.5) % 1)) + rnd.uniform(-1, 1)))
for i in range(6): cyl('choinka', 17 - i * 2.6, 13, pine, 0, r2=(17 - i * 2.6) * .35, seg=40, loc=(38, 92, 8 + i * 8.6))
for i in range(46):
    h = rnd.random(); a = rnd.uniform(-2.6, -.4); r = 17 * (1 - h) * .92 + 1; ball('zc', .5, bulb if i % 3 else bulb2, 12, loc=(38 + r * math.cos(a), 92 + r * math.sin(a), 4 + h * 50))

# --- kula śnieżna
G = Vector((0, 16, 0)); globe = link(bpy.data.objects.new('kula', None), loc=G); Zc, R, Zg = 8.4, 6.2, 4.6
lathe('podstawa', [(0, 0), (5.9, 0), (6.1, .25), (6.0, .9), (5.3, 1.5), (5.05, 2.4), (4.7, 3.0), (4.3, 3.4), (0, 3.4)], walnut, parent=globe)
lathe('obrecz', [(4.35, 3.1), (4.75, 3.15), (4.8, 3.5), (4.62, 3.85), (4.3, 3.9)], brass, parent=globe)
gl = bpy.data.materials.new('szklo'); gl.use_nodes = True; nt = gl.node_tree; nt.nodes.clear(); N = nt.nodes.new
o_, mx, tr, gs, lw = N('ShaderNodeOutputMaterial'), N('ShaderNodeMixShader'), N('ShaderNodeBsdfTransparent'), N('ShaderNodeBsdfGlossy'), N('ShaderNodeFresnel')
gs.inputs['Roughness'].default_value = .02; lw.inputs[0].default_value = 1.33; tr.inputs[0].default_value = (.97, .985, 1, 1)
for a, b in ((lw.outputs[0], mx.inputs[0]), (tr.outputs[0], mx.inputs[1]), (gs.outputs[0], mx.inputs[2]), (mx.outputs[0], o_.inputs[0])): nt.links.new(a, b)
dome = lathe('szklo', [(R * math.sin(a), Zc - R * math.cos(a)) for a in (math.radians(q) for q in range(44, 181, 4))], gl, parent=globe); dome.visible_shadow = False
g0 = lathe('zaspa', [(0, Zg + .1), (1.5, Zg + .08), (3, Zg), (4, Zg - .1), (4.75, Zg - .3), (4.4, 3.8)], snow, parent=globe)
W = link(bpy.data.objects.new('warsztat', None), parent=globe, loc=(0, .5, Zg)); fy = -2.0
cube('mury', (6.4, 4, 3.0), wall, .05, parent=W, loc=(0, 0, 1.5)); cube('cokol', (6.5, 4.1, .4), dark, .04, parent=W, loc=(0, 0, .2))
bm = bmesh.new(); v = [bm.verts.new(q) for q in ((-3.2, -2, 3), (3.2, -2, 3), (0, -2, 4.55), (-3.2, 2, 3), (3.2, 2, 3), (0, 2, 4.55))]
for f in ((0, 1, 2), (4, 3, 5), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)): bm.faces.new([v[i] for i in f])
obj('szczyt', bm, plank, parent=W)
ang = math.degrees(math.atan2(1.55, 3.2))
for s in (-1, 1):
    cube('dach', (4.05, 4.7, .16), dark, .03, parent=W, loc=(s * 1.78, 0, 3.78), rot=(0, s * ang, 0))
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=24, y_segments=26, size=.5); bmesh.ops.scale(bm, vec=(4.0, 4.75, 1), verts=bm.verts)
    for q in bm.verts:
        e = min(1, (2.0 - abs(q.co.x)) / .3, (2.375 - abs(q.co.y)) / .3); q.co.z = .42 * math.sqrt(max(e, 0)) + .07 * math.sin(q.co.x * 3.1 + s) * math.cos(q.co.y * 2.7) * max(e, 0) - .02
    obj('czapa', bm, snow, smooth=True, parent=W, loc=(s * 1.74, 0, 3.92), rot=(0, s * ang, 0))
cyl('komin', .34, 1.5, plank, .04, seg=4, parent=W, loc=(-1.75, .7, 4.7), rot=(0, 0, 45)); ball('kominsnieg', .36, snow, 24, parent=W, loc=(-1.75, .7, 5.45)).scale.z = .5
for i in range(7): cube('brama', (3.0, .1, .31), mat('brama', '#59616B', .5, .3) if i == 0 else bpy.data.materials['brama'], .04, parent=W, loc=(-1.15, fy - .03, .22 + i * .33))
for x, z, w_, h_ in ((-2.72, 1.2, .16, 2.5), (.42, 1.2, .16, 2.5), (-1.15, 2.47, 3.3, .18)): cube('osc', (w_, .22, h_), white, .03, parent=W, loc=(x, fy - .05, z))
cube('szyld', (3.0, .12, .56), dark, .03, parent=W, loc=(0, fy - .1, 3.28)); text('POŁYSK', .44, emis('szyldt', '#F2F1EC', .75)[0], parent=W, loc=(0, fy - .18, 3.27), rot=(90, 0, 0))
cube('tab', (2.36, .07, .62), white, .03, parent=W, loc=(-1.15, fy - .2, 1.38)); text('ZAMKNIĘTE', .37, mat('tabt', '#B02E28', .5), parent=W, loc=(-1.15, fy - .26, 1.37), rot=(90, 0, 0))
tube('sznurek', [(-2.0, fy - .2, 1.66), (-1.15, fy - .16, 2.2), (-.3, fy - .2, 1.66)], .018, dark, smooth=False, parent=W)
# okno-ekran: proporcje telefonu, kolor = tło wyszukiwarki
wx, wz, ww = 1.95, 1.72, .92; wh = ww * 936 / 432
pane, ps = emis('szyba', '#0B0F16', 1., fixcol('#0B0F16')); obj_p = cube('szyba', (ww, .02, wh), pane, 0, parent=W, loc=(wx, fy - .02, wz))
warm, wsoc = emis('swiatlo', '#FF9A35', 0.); lit = cube('szyba2', (ww, .02, wh), warm, 0, parent=W, loc=(wx, fy - .035, wz))
hide(lit, lambda t: t > C['lamp']); fl = lambda t: p(t, C['lamp'], .5, 'out'); anim(wsoc, 'default_value', lambda t: 2.8 * fl(t))
for x, z, w_, h_ in ((wx - ww / 2 - .06, wz, .12, wh + .24), (wx + ww / 2 + .06, wz, .12, wh + .24), (wx, wz + wh / 2 + .06, ww, .12), (wx, wz - wh / 2 - .08, ww + .36, .16)): cube('rama', (w_, .2, h_), white, .025, parent=W, loc=(x, fy - .06, z))
ball('parapet', .5, snow, 24, parent=W, loc=(wx, fy - .12, wz - wh / 2 + .0)).scale = (1.15, .28, .17)
pl = bpy.data.lights.new('blask', 'AREA'); pl.shape = 'RECTANGLE'; pl.size, pl.size_y = ww, wh; pl.color = (1, .62, .26); po = link(bpy.data.objects.new('blask', pl), parent=W, loc=(wx, fy - .1, wz), rot=(68, 0, 0)); po.visible_camera = False; anim(pl, 'energy', lambda t: 900 * fl(t))
def tree(x, y, h, parent):
    for i in range(4):
        k = 1 - i * .21; cyl('sw', h * .3 * k, h * .4, pine, 0, r2=h * .06 * k, seg=22, parent=parent, loc=(x, y, h * (.24 + i * .2)))
        cyl('swsn', h * .24 * k, h * .2, snow, .03, r2=h * .05 * k, seg=22, parent=parent, loc=(x, y, h * (.36 + i * .2)))
for x, y, h in ((-4.15, -.6, 2.7), (3.95, -.9, 2.2), (-3.9, 1.3, 3.4)): tree(x, y, h, W)
bal = link(bpy.data.objects.new('balwan', None), parent=W, loc=(-3.1, -2.75, .0))
for r, z in ((.42, .34), (.31, .92), (.22, 1.36)): ball('b', r, snow, 28, parent=bal, loc=(0, 0, z))
cyl('n', .05, .3, mat('marchew', '#E07A2C', .6), 0, r2=.005, seg=12, parent=bal, loc=(.02, -.33, 1.36), rot=(90, 0, 0)); cyl('kap', .17, .24, dark, .02, parent=bal, loc=(0, 0, 1.62)); cyl('kap2', .28, .04, dark, .01, parent=bal, loc=(0, 0, 1.52))
for x in (-.07, .07): ball('o', .03, dark, 10, parent=bal, loc=(x, -.2, 1.43))
tube('szal', [(.27 * math.cos(a), .25 * math.sin(a), 1.17) for a in (i * math.pi / 4 for i in range(8))], .075, red, cyc=True, parent=bal)
# śnieg: jedna siatka, pozycje policzone z czasu
NF = 330; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1); T0 = [v.co.copy() for v in bm.verts]; fa = [[v.index for v in f.verts] for f in bm.faces]; bm.free(); nv = len(T0)
FL = []
for i in range(NF):
    a, r = rnd.uniform(0, 2 * math.pi), 5.7 * math.sqrt(rnd.random()); FL.append((r * math.cos(a), r * math.sin(a), rnd.random(), rnd.uniform(.028, .062), rnd.uniform(.75, 1.35), rnd.uniform(0, 6.28)))
def flakes(t):
    out = []
    for x, y, u, s, vel, ph in FL:
        top = Zc + math.sqrt(max(R * R * .93 - x * x - y * y, .1)); H = top - Zg; z = top - ((u * H + vel * t) % H)
        px, py = x + .22 * math.sin(t * 1.3 + ph), y + .16 * math.cos(t * 1.1 + ph); k = math.sqrt(px * px + py * py); lim = math.sqrt(max(R * R * .93 - (z - Zc) ** 2, .1))
        if k > lim: px, py = px * lim / k, py * lim / k
        out += [(px + q.x * s, py + q.y * s, z + q.z * s) for q in T0]
    return out
me = bpy.data.meshes.new('snieg'); me.from_pydata(flakes(0), [], [[i * nv + j for j in f] for i in range(NF) for f in fa]); link(bpy.data.objects.new('snieg', me), mat('platek', '#FFFFFF', .6, emit=.35), parent=globe)
def hook(t):
    me.vertices.foreach_set('co', [c for q in flakes(t) for c in q]); me.update()

# --- telefony (ten sam ekran): na kanapie i na stole
smA, _, _ = screen_mat('ekranA', SCR, 91, 438, W0, H0); smB, _, _ = screen_mat('ekranB', SCR, 91, 438, W0, H0, .95)
K = Vector((300, 0, 9.2)); ph1, *_ = phone('telA', smA, graph, glassb); ph1.location = K; ph1.rotation_euler = (math.radians(75), 0, 0)
P2 = Vector((-3.75, -6.6, .85)); PZ = 7; ph2, *_ = phone('telB', smB, graph, glassb); hide(bpy.data.objects['telB_s'], lambda t: t >= C['cut'] - .05); ph2.location = P2; ph2.rotation_euler = (0, 0, math.radians(PZ))
# kanapa: koc na kolanach, skarpety, choinka w tle
wool = mat('welna', '#D8CCB8', .95, bump=(1.6, .5), sss=.1); nt = wool.node_tree; wv = nt.nodes.new('ShaderNodeTexWave'); wv.bands_direction = 'X'; wv.inputs['Scale'].default_value = .55; wv.inputs['Distortion'].default_value = 2.2; wv.inputs['Detail'].default_value = 3
b2 = nt.nodes.new('ShaderNodeBump'); b2.inputs['Distance'].default_value = .55; tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], wv.inputs[0]); nt.links.new(wv.outputs[1], b2.inputs['Height']); nt.links.new(next(n for n in nt.nodes if n.type == 'BUMP' and n != b2).outputs[0], b2.inputs['Normal']); nt.links.new(b2.outputs[0], nt.nodes['Principled BSDF'].inputs['Normal'])
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=120, y_segments=120, size=.5); bmesh.ops.scale(bm, vec=(90, 90, 1), verts=bm.verts)
for q in bm.verts:
    x, y = q.co.x, q.co.y + 30; q.co.y = y
    leg = max(math.exp(-((x - 8) / 6.2) ** 2), math.exp(-((x + 8) / 6.2) ** 2)) * .75 + .25 * math.exp(-(x / 16) ** 2)
    q.co.z = leg * (13 * ss((y + 3.5) / 9) * (1 - .62 * ss((y - 14) / 44))) + .5 * math.sin(x * .55 + y * .2) * math.sin(y * .33) + (0 if y > -2 else 0)
obj('koc', bm, wool, smooth=True, loc=(300, 0, 1.35))
cube('kanapa', (120, 100, 10), mat('kanapa', '#3B4A48', .95, bump=(4, .4)), 2, loc=(300, 30, -5)); cube('oparcie', (120, 14, 44), bpy.data.materials['kanapa'], 5, loc=(300, 92, 10))
sock = mat('skarpeta', '#B02E28', .95, bump=(3, .4)); nt = sock.node_tree; w2 = nt.nodes.new('ShaderNodeTexWave'); w2.bands_direction = 'Z'; w2.inputs['Scale'].default_value = .16; cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'CONSTANT'; cr.color_ramp.elements[1].position = .62; cr.color_ramp.elements[0].color = (*lin('#A92B25'), 1); cr.color_ramp.elements[1].color = (*lin('#EFE9DD'), 1)
tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], w2.inputs[0]); nt.links.new(w2.outputs[1], cr.inputs[0]); nt.links.new(cr.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color'])
for s in (-1, 1):
    f = ball('stopa', 4.6, sock, 40, loc=(300 + s * 8.5, 60, 17), rot=(-12, s * 14, 0)); f.scale = (.86, .62, 2.0)
    anim(f, 'rotation_euler', lambda t, s=s: math.radians(s * (14 + 7 * math.sin(t * 2.1 + s))), 1)
for i in range(6): cyl('ch2', 26 - i * 4, 20, pine, 0, r2=(26 - i * 4) * .35, seg=40, loc=(322, 190, 6 + i * 14))
for i in range(80):
    h = rnd.random(); a = rnd.uniform(-2.8, -.3); r = 26 * (1 - h) * .92 + 1; ball('zk', .75, bulb if i % 3 else bulb2, 12, loc=(322 + r * math.cos(a), 190 + r * math.sin(a), 2 + h * 84))
for i in range(22): ball('zl', .7, bulb, 12, loc=(252 + i * 4.2, 205, 66 - 10 * abs(math.sin(i * .42))))
cube('sciana2', (400, 2, 260), mat('sciana2', '#33261F', .9), 0, loc=(300, 215, 60))

# --- talerz, sernik, widelec
PL = Vector((6.9, -3.4, 0)); PS = .76
lathe('talerz', [(0, .35), (5.4, .38), (6.2, .6), (8.3, 1.25), (8.5, 1.32), (8.45, 1.15), (6.3, .3), (5.2, .05), (0, .05)], white, loc=PL).scale = (PS, PS, PS)
cr_ = mat('spod', '#A8703A', .9, bump=(6, .8), ramp=[(.3, '#7E4D22'), (.7, '#BF8A4C')], noise=(4, 6)); ser = mat('ser', '#F6E6BC', .62, sss=.35, bump=(5, .3)); top = mat('wierzch', '#C98A3D', .4, coat=.3, bump=(3, .25), ramp=[(.3, '#A8652A'), (.55, '#D79A4B'), (.8, '#EBC27A')], noise=(.9, 6))
S0 = Vector((4.7, -7.9, .34)); L1, L, HW = 3.3, 9.0, 3.4; hw = lambda l: HW * l / L
edge = [(-hw(L1) * u, L1 + .16 * math.sin(u * 5 + 1)) for u in (-1, -.6, -.2, .2, .6, 1)]
back = [(HW * math.sin(a) / math.sin(.6), L - .9 + .9 * math.cos(a * 1.3)) for a in (.6 - i * .15 for i in range(9))]
def layer(name, poly, z0, z1, mt, parent, bev):
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, y, z0)) for x, y in poly]); g = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, 0, z1 - z0), verts=[v for v in g['geom'] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = bevel(obj(name, bm, mt, parent=parent), bev); o.modifiers['bv'].harden_normals = False; o.data.shade_flat(); return o
cale = link(bpy.data.objects.new('cale', None), loc=S0, rot=(0, 0, 6)); rest = link(bpy.data.objects.new('kawalek', None), loc=S0, rot=(0, 0, 6)); bite = link(bpy.data.objects.new('kes', None), loc=S0, rot=(0, 0, 6))
for par, poly in ((bite, [(0, 0), *edge]), (rest, [*edge, *reversed(back)]), (cale, [(0, 0), *reversed(back)])):
    layer('spod', poly, 0, .55, cr_, par, .06); layer('ser', poly, .55, 2.75, ser, par, .05); layer('wierzch', poly, 2.75, 2.95, top, par, .08)
for i in range(16): ball('okr', rnd.uniform(.05, .14), cr_, 8, loc=S0 + Vector((rnd.uniform(-1.8, 2.2), rnd.uniform(-1.2, 2.2), .05)))
fork = link(bpy.data.objects.new('widelec', None)); fork.rotation_mode = 'XYZ'                      # czubki w (0,0,0), trzonek w stronę +x
for i in range(4):
    y = (i - 1.5) * .42; tube('zab', [(0, y, 0), (1.6, y, .1), (3.2, y * .98, .5), (4.2, y * .8, .85)], .085, steel, parent=fork)
sh = [(3.7, .82), (4.4, .86), (5.2, .62), (6.0, .3), (7.5, .24), (12, .34), (17, .52), (19, .55), (19.6, .3)]; zf = lambda x: .7 + .55 * ss((x - 3.7) / 4) - .5 * ss((x - 9) / 10)
bm = bmesh.new(); A_ = [bm.verts.new((x, w_, zf(x))) for x, w_ in sh]; B_ = [bm.verts.new((x, -w_, zf(x))) for x, w_ in sh]
for i in range(len(sh) - 1): bm.faces.new((A_[i], A_[i + 1], B_[i + 1], B_[i]))
tr_ = obj('trzonek', bm, steel, parent=fork); sd = tr_.modifiers.new('s', 'SOLIDIFY'); sd.thickness = .16; ssf = tr_.modifiers.new('ss', 'SUBSURF'); ssf.levels = ssf.render_levels = 3; tr_.data.shade_smooth()
hit = S0 + Vector((-.55, 2.1, 1.0)); OFF = Vector((9, 1, 13))
def fpos(t):
    a = p(t, C['stab'] - .75, .75, 'io'); b = p(t, C['lift'], .7, 'io'); return hit + OFF * (1 - a) + Vector((0, 0, 1.6)) * (p(t, C['stab'] - .75, .6, 'io') - p(t, C['stab'] - .16, .16, 'in')) + Vector((-1.6, -1.6, 5.0)) * b + Vector((4, -5, 17)) * p(t, C['lift'] + .62, .75, 'in') - Vector((0, 0, .15)) * math.sin(math.pi * p(t, C['lift'] - .14, .2))
frot = lambda t: (0, -50 + 22 * p(t, C['lift'], .9), 52 - 18 * p(t, C['lift'], .9))
for i in range(3):
    anim(fork, 'location', lambda t, i=i: fpos(t)[i], i); anim(fork, 'rotation_euler', lambda t, i=i: math.radians(frot(t)[i]), i)
hide(fork, lambda t: 12.0 < t < 14.6); hide(cale, lambda t: t < C['stab'] + .02); hide(rest, lambda t: t >= C['stab'] + .02); hide(bite, lambda t: C['stab'] + .02 <= t < 14.6)
# kęs jedzie razem z widelcem (sztywno od chwili podniesienia)
from mathutils import Euler
M = lambda t: Matrix.Translation(fpos(t)) @ Euler([math.radians(v) for v in frot(t)]).to_matrix().to_4x4()
Mb = Matrix.Translation(S0) @ Matrix.Rotation(math.radians(6), 4, 'Z'); rel = M(C['lift']).inverted() @ Mb; bite.rotation_mode = 'QUATERNION'
bm_ = lambda t: M(max(t, C['lift'])) @ rel
for i in range(3): anim(bite, 'location', lambda t, i=i: bm_(t).translation[i], i)
for i in range(4): anim(bite, 'rotation_quaternion', lambda t, i=i: bm_(t).to_quaternion()[i], i)
# mandarynki i gałązka
mand = mat('mandarynka', '#E8791E', .38, coat=.25, sss=.2, bump=(9, .5))
for x, y, r in ((-9.6, 7.0, 2.9), (-12.3, 2.6, 2.7)): ball('m', r, mand, 48, loc=(x, y, r * .86)).scale.z = .86; cyl('sz', .16, .2, pine, .03, loc=(x + .1, y - .1, r * 1.72))
bm = bmesh.new(); ax = [Vector((10.5 + 9 * u, 8.5 - 5 * u + 2 * math.sin(u * 3), .7 + .5 * math.sin(u * 3.1))) for u in (i / 60 for i in range(61))]
for i in range(1500):
    k = rnd.randrange(60); q = ax[k]; d = (ax[k + 1] - ax[k]).normalized(); a = rnd.uniform(0, 6.28); n = (Vector((0, 0, 1)).cross(d).normalized() * math.cos(a) + Vector((0, 0, 1)) * math.sin(a) * .8 + d * .75).normalized() * rnd.uniform(1.3, 2.1); s_ = n.cross(Vector((.3, .2, 1))).normalized() * .05
    bm.faces.new([bm.verts.new(c) for c in (q - s_, q + s_, q + n)])
nd = obj('igly', bm, pine); tube('galaz', [tuple(q) for q in ax[::10]], .16, walnut); ball('bombka', 1.7, mat('bombka', '#A3231E', .1, .6, coat=1), 48, loc=(11.2, 5.6, 1.7))

# --- światło: ciepłe kluczowe, zimny kontr z okna
kl = area('klucz', (26, -14, 44), (2, 3, 2), 16, 1.5, (1, .76, .52)); area('kontr', (-40, 74, 46), (0, 6, 4), 26, 2.0, (.55, .74, 1.)); area('fill', (-26, -30, 26), (0, 6, 5), 24, .28, (.8, .86, 1))
kk = area('kulaK', (9, 1, 17), (0, 14.5, 7), 5, 1.0, (1, .86, .7), 90)
area('kanK', (330, 8, 46), (300, 6, 8), 20, 1.1, (1, .74, .48)); area('kanR', (262, 60, 40), (300, 20, 10), 26, 1.0, (.5, .68, 1)); area('ekr', (300, -4.5, 12), (300, 6, 7), 6, .1, (.8, .88, 1))

for q in (kl, kk): anim(q.data, 'energy', lambda t, e=q.data.energy: e * (1 - .62 * p(t, C['pull'], 1.3)))   # wieczór zapada, okno ma świecić

# --- kamera
Wn = G + Vector((wx, .5 + fy - .035, Zg + wz))
A0 = [(0, 14.5, 7.4, -15, 5, 38, .5), (-.6, 2.4, (.35, 14.5, 7.6, -5, 4, 29, .45)), (1.35, C['dive'] + .06, (Wn.x, Wn.y, Wn.z, 0, 0, 1.75, .04))]
def sm(i):                                                                    # palec wygładzony oknem 0,45 s
    def f(t):
        s = w_ = 0
        for k in range(-12, 13):
            g = math.exp(-(k / 6) ** 2); s += EXP[max(91, min(438, round(t * FPS) + 1 + k))][i] * g; w_ += g
        return s / w_
    return f
fu, fv = sm(0), sm(1); up = Vector((0, math.sin(math.radians(15)), math.cos(math.radians(15))))
def pose(t):
    if t < C['dive'] - 1e-6:
        tg, az, el, d, ap = track(A0, t); return tg, az, el, d, ap, max(d, .3)
    if t < C['cut'] - 1e-6:
        out = p(t, C['dive'] - .15, 1.35); fo = p(t, 5.2, .7) * (1 - p(t, C['fill'] - .1, .45)); k = p(t, C['fill'] - .15, .5)
        d = math.exp(mix(mix(math.log(14.6), math.log(31), out), math.log(21.5), p(t, 4.6, 1.3))); d = math.exp(mix(math.log(d), math.log(14.2), k))
        x = (fu(t) - .5) * W0 * .3 * fo; y = -(fv(t) - .5) * H0 * .52 * fo - .9 * fo + (1 - k) * .3 * out
        tg = K + Vector((x, 0, 0)) + up * (y - .8 * out * (1 - k)); w_ = out * (1 - k)
        return tg, w_ * (7 * math.cos((t - 3.4) * .55)), 15 + w_ * (4 * math.sin((t - 3) * .5) - 2), d, .32, d
    s = [(P2.x, P2.y, .9, PZ, 89.5, 14.2, .3), (C['cut'] - .12, C['cut'] + 1.15, (-.55, -5.6, .9, -3, 50, 39.5, .5)), (12.45, 13.5, (.95, -4.5, 1.9, -7, 45, 43.5, .5)), (C['pull'] - .1, C['pull'] + 2.5, (.4, 9, 7.6, -3, 13, 50, .7)), (C['pull'] + 1.9, C['dur'] + 1, (.2, 12, 9.3, -8, 8, 36.5, .6))]
    tg, az, el, d, ap = track(s, t); fk = p(t, C['pull'] + .1, 1.6); fd = mix(d - .8, (G + Vector((0, -2, 6)) - (tg + Vector((0, -math.cos(math.radians(el)), math.sin(math.radians(el)))) * d)).length, fk)
    return tg, az, el, d, ap, fd
cam = camera(pose); cut_keys(cam, [round(C['dive'] * FPS) + 1, round(C['cut'] * FPS) + 1])
import b3d; b3d.HOOK = hook; run('swieta')
