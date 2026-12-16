# reel-linia: ujęcia 3D z Blendera (CPU, Cycles).
#   blender -b -P studio/tools/blender_linia.py -- A|B <out_dir> [klatka]
# A (100 kl.): czerwony grafit rysuje kontur telefonu, telefon wyrasta z papieru, ekran się zapala, kamera nurkuje w ekran
#    (ostatnia klatka = pełny kadr ekranu = pierwsza klatka środka z HyperFrames).
# B (60 kl.): odwrotnie — z pełnego ekranu (ostatnia klatka środka) kamera odlatuje i pokazuje telefon na papierze.
import bpy, sys, math, os
from mathutils import Vector
from bpy_extras import anim_utils


def fcs(ob):  # Blender 5 убрал Action.fcurves — кривые лежат в channelbag слота
    ad = ob.animation_data; act = ad.action
    return act.fcurves if hasattr(act, 'fcurves') else anim_utils.action_get_channelbag_for_slot(act, ad.action_slot).fcurves

a = sys.argv[sys.argv.index('--') + 1:]
SHOT, OUT, ONE = a[0], a[1], (int(a[2]) if len(a) > 2 else None)
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
TEX = ROOT + '/studio/video/hf/assets-linia/' + ('screen-start.png' if SHOT == 'A' else 'screen-end.png')
W, H, RAD, TH = 9.0, 16.0, 1.25, .9            # ekran 9x16 (= kadr 1080x1920), grubość telefonu
BW, BH = W + .7, H + .7                         # obudowa z ramką

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = 30; sc.frame_start = 1; sc.frame_end = 100 if SHOT == 'A' else 60
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
if os.environ.get('GPU'):  # GPU=OPTIX|CUDA — рендер на видеокарте (ПК владельца)
    pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = os.environ['GPU']; pr.get_devices()
    for d in pr.devices: d.use = d.type != 'CPU'
    sc.cycles.device = 'GPU'
sc.cycles.samples = int(os.environ.get('SAMPLES', '48'))
sc.cycles.use_denoising = bool(os.environ.get('GPU')); sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .03; sc.cycles.max_bounces = 5
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.view_settings.view_transform = 'Standard'   # kolory ekranu 1:1 z HyperFrames


def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c)


def mat(name, hexc, rough, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*lin(hexc), 1); b.inputs['Roughness'].default_value = rough
    if 'Coat Weight' in b.inputs: b.inputs['Coat Weight'].default_value = coat
    return m


def rrect(w, h, r, n=10):  # zaokrąglony prostokąt, start u dołu na środku, zgodnie z ruchem wskazówek
    pts, cs = [], [(w / 2 - r, -h / 2 + r, -90), (w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180)]
    pts.append((0, -h / 2))
    for cx, cy, a0 in cs:
        for i in range(n + 1):
            t = math.radians(a0 + 90 * i / n); pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    pts.append((0, -h / 2))
    return pts


# biurko (ciemny grafit z delikatną fakturą) + kartka ze szkicem (paper.png, 30x40 j.)
bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, -.06)); desk = bpy.context.object
dm = mat('biurko', '#17181A', .42, .15); dn = dm.node_tree.nodes; bsdf = dn['Principled BSDF']
nz = dn.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.6; nz.inputs['Detail'].default_value = 12
bump = dn.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = .08
dm.node_tree.links.new(nz.outputs['Fac'], bump.inputs['Height']); dm.node_tree.links.new(bump.outputs['Normal'], bsdf.inputs['Normal'])
desk.data.materials.append(dm)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, -.03)); paper = bpy.context.object
paper.scale = (30, 40, .06); paper.rotation_euler.z = math.radians(-4)
pm = mat('kartka', '#E4E1DA', .85); pn = pm.node_tree.nodes; ptx = pn.new('ShaderNodeTexImage')
ptx.image = bpy.data.images.load(ROOT + '/studio/video/hf/assets-linia/paper.png'); ptx.interpolation = 'Cubic'
pm.node_tree.links.new(ptx.outputs['Color'], pn['Principled BSDF'].inputs['Base Color'])
paper.data.materials.append(pm)
bpy.context.view_layer.objects.active = paper; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.cube_project(cube_size=1, scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')
# UV: tylko górna ścianka liczy się — rzut z góry na cały zakres 0..1
for poly in paper.data.polygons:
    for li in poly.loop_indices:
        v = paper.data.vertices[paper.data.loops[li].vertex_index].co
        paper.data.uv_layers.active.data[li].uv = (v.x + .5, v.y + .5)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (*lin('#101113'), 1)
w.node_tree.nodes['Background'].inputs[1].default_value = .35
for name, loc, en, size, col, spread in (('key', (-12, -14, 24), 1900, 12, (1, .93, .84), 75),
                                         ('rim', (18, 16, 9), 1400, 6, (.82, .9, 1), 120),
                                         ('fill', (16, -18, 14), 500, 10, (1, 1, 1), 120)):
    L = bpy.data.lights.new(name, 'AREA'); L.energy, L.size, L.color, L.spread = en, size, col, math.radians(spread)
    o = bpy.data.objects.new(name, L); o.location = loc; sc.collection.objects.link(o)
    o.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()

graf = mat('grafit', '#1A1B1D', .22, 1.0)
linia = mat('linia', '#2A2B2E', .6)
pts = rrect(BW + .5, BH + .5, RAD + .3)

# linia ołówka rysująca kontur (tylko A)
if SHOT == 'A':
    cu = bpy.data.curves.new('kontur', 'CURVE'); cu.dimensions = '3D'
    sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for i, (x, y) in enumerate(pts): sp.points[i].co = (x, y, .12, 1)
    cu.bevel_depth, cu.bevel_resolution = .12, 4; cu.bevel_factor_mapping_end = 'SPLINE'
    K = bpy.data.objects.new('kontur', cu); sc.collection.objects.link(K); K.data.materials.append(linia)
    D0, D1 = 1, 34
    for f, v in ((D0, 0.0), (D1, 1.0)):
        cu.bevel_factor_end = v; cu.keyframe_insert('bevel_factor_end', frame=f)
    for fc in fcs(cu):
        for k in fc.keyframe_points: k.interpolation = 'LINEAR'
    # czerwony grafit na czubku linii (pozycja wg długości łuku)
    seg = [(Vector(p) - Vector(q)).length for p, q in zip(pts[1:], pts)]; tot = sum(seg)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.32, segments=48, ring_count=24); tip = bpy.context.object
    bpy.ops.object.shade_smooth(); tip.data.materials.append(mat('czerwony', '#C2362F', .25, .4))
    for f in range(D0, D1 + 1):
        d, acc = tot * (f - D0) / (D1 - D0), 0
        for i, s in enumerate(seg):
            if acc + s >= d or i == len(seg) - 1:
                p = Vector(pts[i]).lerp(Vector(pts[i + 1]), min(1, (d - acc) / s if s else 0)); break
            acc += s
        tip.location = (p.x, p.y, .12); tip.keyframe_insert('location', frame=f)
    tip.hide_render = True

# ołówek Szkico: czarny sześciokątny korpus, drewniany stożek, czerwony grafit (czubek w punkcie 0)
red = mat('czerwony', '#C2362F', .3, .4)
pen = bpy.data.objects.new('pen', None); sc.collection.objects.link(pen)
def part(op, mt, **kw):
    op(**kw); o = bpy.context.object; o.data.materials.append(mt); o.parent = pen; bpy.ops.object.shade_smooth(); return o
part(bpy.ops.mesh.primitive_cone_add, mat('olow', '#2A2B2E', .5), vertices=32, radius1=.1, radius2=0, depth=.4, location=(0, 0, .2), rotation=(math.pi, 0, 0))
part(bpy.ops.mesh.primitive_cone_add, mat('drewno', '#D9B98C', .7), vertices=32, radius1=.36, radius2=.1, depth=1.3, location=(0, 0, 1.05), rotation=(math.pi, 0, 0))
hb = part(bpy.ops.mesh.primitive_cylinder_add, mat('korpus', '#C2362F', .32, .7), vertices=6, radius=.38, depth=12, location=(0, 0, 7.7))
bpy.ops.object.shade_flat()
part(bpy.ops.mesh.primitive_cylinder_add, mat('kapsel', '#141517', .3, .6), vertices=32, radius=.37, depth=.5, location=(0, 0, 13.9))
if SHOT == 'A':
    pen.rotation_euler = (math.radians(-34), math.radians(22), 0)
    for f in range(D0, D1 + 1):
        sc.frame_set(f); pen.location = tip.matrix_world.translation.copy(); pen.location.z = .02; pen.keyframe_insert('location', frame=f)
    pen.location = (14, -10, 14); pen.keyframe_insert('location', frame=D1 + 10)
    pen.rotation_euler = (math.radians(-20), math.radians(40), 0); pen.keyframe_insert('rotation_euler', frame=D1 + 10)
    pen.rotation_euler = (math.radians(-34), math.radians(22), 0); pen.keyframe_insert('rotation_euler', frame=D1)
    for fc in fcs(pen):
        for k in fc.keyframe_points:
            if k.co.x <= D1: k.interpolation = 'LINEAR'
else:
    pen.location = (7.4, -9.5, .38); pen.rotation_euler = (0, math.radians(90), math.radians(-28))

# obudowa telefonu: wypełniona krzywa z grubością i fazką
bc = bpy.data.curves.new('body', 'CURVE'); bc.dimensions = '2D'; bc.fill_mode = 'BOTH'
bs = bc.splines.new('POLY'); bp = rrect(BW, BH, RAD, 12)[:-1]; bs.points.add(len(bp) - 1); bs.use_cyclic_u = True
for i, (x, y) in enumerate(bp): bs.points[i].co = (x, y, 0, 1)
bc.extrude, bc.bevel_depth, bc.bevel_resolution = TH / 2 - .1, .1, 3
body = bpy.data.objects.new('body', bc); sc.collection.objects.link(body); body.data.materials.append(graf)
body.location.z = TH / 2

# ekran: płaszczyzna z teksturą (emisja), zaokrąglone rogi przez maskę alfa nie są potrzebne w pełnym kadrze
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, TH + .002)); scr = bpy.context.object
scr.scale = (W, H, 1)
m = bpy.data.materials.new('ekran'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission'); tx = nt.nodes.new('ShaderNodeTexImage')
tx.image = bpy.data.images.load(TEX); tx.interpolation = 'Cubic'
nt.links.new(tx.outputs['Color'], em.inputs['Color']); nt.links.new(em.outputs[0], out.inputs[0])
scr.data.materials.append(m)

if SHOT == 'A':
    # telefon wyrasta z papieru (skala Z od podstawy), ekran się zapala
    for o in (body,):
        for f, s in ((40, .002), (56, 1)):
            o.scale = (1, 1, s); o.location.z = TH / 2 * s; o.keyframe_insert('scale', frame=f); o.keyframe_insert('location', frame=f)
    for f, s in ((40, .002), (56, 1)):
        scr.location.z = TH * s + .002; scr.keyframe_insert('location', frame=f)
    for f, v in ((50, 0.0), (64, 1.0)):
        em.inputs['Strength'].default_value = v; em.inputs['Strength'].keyframe_insert('default_value', frame=f)
    for o in (body, scr):
        for f, h in ((1, True), (39, True), (40, False)):
            o.hide_render = h; o.keyframe_insert('hide_render', frame=f)
    K.hide_render = False
    for f, h in ((55, False), (56, True)):
        K.hide_render = h; K.keyframe_insert('hide_render', frame=f)

# kamera na statywie: obrót „rig” wokół środka ekranu + odległość; (0,0,0) i dystans DFULL = ekran w pełnym kadrze
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.sensor_fit, cam.data.sensor_height, cam.data.lens = 'VERTICAL', 36, 50
DFULL = (H / 2) * cam.data.lens / (cam.data.sensor_height / 2)
rig = bpy.data.objects.new('rig', None); rig.location = (0, 0, TH + .002); sc.collection.objects.link(rig)
cam.parent = rig; cam.rotation_euler = (0, 0, 0)
cam.data.dof.use_dof = True; cam.data.dof.focus_object = rig; cam.data.dof.aperture_fstop = float(os.environ.get('FSTOP', '1.2'))
keys = ([(1, 56, -38, 62), (52, 34, -14, 54), (100, 0, 0, DFULL)] if SHOT == 'A'
        else [(1, 0, 0, DFULL), (60, 46, 24, 58)])
for f, tilt, yaw, dist in keys:
    rig.rotation_euler = (math.radians(tilt), 0, math.radians(yaw)); cam.location = (0, 0, dist)
    rig.keyframe_insert('rotation_euler', frame=f); cam.keyframe_insert('location', frame=f)
for ob in (rig, cam):
    for fc in fcs(ob):
        ks = fc.keyframe_points
        for i, k in enumerate(ks):
            k.interpolation = 'SINE'
            k.easing = ('EASE_IN' if (SHOT == 'A' and i == 1) else 'EASE_OUT' if SHOT == 'B' else 'EASE_IN_OUT')

sc.render.image_settings.file_format = 'PNG'; sc.render.use_overwrite = False; sc.render.use_placeholder = True  # wznowienie przerwanego renderu
if ONE:
    sc.frame_set(ONE); sc.render.filepath = os.path.join(OUT, f'{SHOT}_test_{ONE:04d}.png'); bpy.ops.render.render(write_still=True)
else:
    sc.render.filepath = os.path.join(OUT, SHOT + '_####'); bpy.ops.render.render(animation=True)
