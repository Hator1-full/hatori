# reel-linia: ujęcia 3D z Blendera (CPU, Cycles).
#   blender -b -P studio/tools/blender_linia.py -- A|B <out_dir> [klatka]
# A (100 kl.): czerwony grafit rysuje kontur telefonu, telefon wyrasta z papieru, ekran się zapala, kamera nurkuje w ekran
#    (ostatnia klatka = pełny kadr ekranu = pierwsza klatka środka z HyperFrames).
# B (60 kl.): odwrotnie — z pełnego ekranu (ostatnia klatka środka) kamera odlatuje i pokazuje telefon na papierze.
import bpy, sys, math, os
from mathutils import Vector

a = sys.argv[sys.argv.index('--') + 1:]
SHOT, OUT, ONE = a[0], a[1], (int(a[2]) if len(a) > 2 else None)
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
TEX = ROOT + '/studio/video/hf/assets-linia/' + ('screen-start.png' if SHOT == 'A' else 'screen-end.png')
W, H, RAD, TH = 9.0, 16.0, 1.25, .9            # ekran 9x16 (= kadr 1080x1920), grubość telefonu
BW, BH = W + .7, H + .7                         # obudowa z ramką

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = 30; sc.frame_start = 1; sc.frame_end = 100 if SHOT == 'A' else 60
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 40
sc.cycles.use_denoising = False; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .03; sc.cycles.max_bounces = 5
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


# papier
bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, 0))
bpy.context.object.data.materials.append(mat('papier', '#F2F2EF', .9))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (*lin('#F2F2EF'), 1)
w.node_tree.nodes['Background'].inputs[1].default_value = .6
for name, loc, en, size in (('key', (-14, -16, 26), 2600, 14), ('rim', (16, 12, 10), 700, 8)):
    L = bpy.data.lights.new(name, 'AREA'); L.energy, L.size = en, size
    o = bpy.data.objects.new(name, L); o.location = loc; sc.collection.objects.link(o)
    o.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()

graf = mat('grafit', '#1A1B1D', .3, .6)
pts = rrect(BW + .5, BH + .5, RAD + .3)

# linia ołówka rysująca kontur (tylko A)
if SHOT == 'A':
    cu = bpy.data.curves.new('kontur', 'CURVE'); cu.dimensions = '3D'
    sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for i, (x, y) in enumerate(pts): sp.points[i].co = (x, y, .12, 1)
    cu.bevel_depth, cu.bevel_resolution = .12, 4; cu.bevel_factor_mapping_end = 'SPLINE'
    K = bpy.data.objects.new('kontur', cu); sc.collection.objects.link(K); K.data.materials.append(graf)
    D0, D1 = 1, 34
    for f, v in ((D0, 0.0), (D1, 1.0)):
        cu.bevel_factor_end = v; cu.keyframe_insert('bevel_factor_end', frame=f)
    for fc in cu.animation_data.action.fcurves:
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
    for f, s in ((D1, 1), (D1 + 8, 0)):
        tip.scale = (s, s, s); tip.keyframe_insert('scale', frame=f)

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
        for f, s in ((32, .002), (50, 1)):
            o.scale = (1, 1, s); o.location.z = TH / 2 * s; o.keyframe_insert('scale', frame=f); o.keyframe_insert('location', frame=f)
    for f, s in ((32, .002), (50, 1)):
        scr.location.z = TH * s + .002; scr.keyframe_insert('location', frame=f)
    for f, v in ((44, 0.0), (60, 1.0)):
        em.inputs['Strength'].default_value = v; em.inputs['Strength'].keyframe_insert('default_value', frame=f)
    for o in (body, scr):
        for f, h in ((1, True), (31, True), (32, False)):
            o.hide_render = h; o.keyframe_insert('hide_render', frame=f)
    K.hide_render = False
    for f, h in ((49, False), (50, True)):
        K.hide_render = h; K.keyframe_insert('hide_render', frame=f)

# kamera na statywie: obrót „rig” wokół środka ekranu + odległość; (0,0,0) i dystans DFULL = ekran w pełnym kadrze
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.sensor_fit, cam.data.sensor_height, cam.data.lens = 'VERTICAL', 36, 50
DFULL = (H / 2) * cam.data.lens / (cam.data.sensor_height / 2)
rig = bpy.data.objects.new('rig', None); rig.location = (0, 0, TH + .002); sc.collection.objects.link(rig)
cam.parent = rig; cam.rotation_euler = (0, 0, 0)
keys = ([(1, 56, -38, 62), (52, 34, -14, 54), (100, 0, 0, DFULL)] if SHOT == 'A'
        else [(1, 0, 0, DFULL), (60, 46, 24, 58)])
for f, tilt, yaw, dist in keys:
    rig.rotation_euler = (math.radians(tilt), 0, math.radians(yaw)); cam.location = (0, 0, dist)
    rig.keyframe_insert('rotation_euler', frame=f); cam.keyframe_insert('location', frame=f)
for ob in (rig, cam):
    for fc in ob.animation_data.action.fcurves:
        ks = fc.keyframe_points
        for i, k in enumerate(ks):
            k.interpolation = 'SINE'
            k.easing = ('EASE_IN' if (SHOT == 'A' and i == 1) else 'EASE_OUT' if SHOT == 'B' else 'EASE_IN_OUT')

sc.render.image_settings.file_format = 'PNG'
if ONE:
    sc.frame_set(ONE); sc.render.filepath = os.path.join(OUT, f'{SHOT}_test_{ONE:04d}.png'); bpy.ops.render.render(write_still=True)
else:
    sc.render.filepath = os.path.join(OUT, SHOT + '_####'); bpy.ops.render.render(animation=True)
