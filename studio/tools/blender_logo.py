# 3D-logo Szkico w Blenderze (CPU, Cycles): linia ołówka rysuje S, czerwony grafit ląduje na końcu, kamera obiega znak.
#   blender -b -P studio/tools/blender_logo.py -- <out_dir> [klatka]   (bez klatki = cała animacja 80 kl. / 30 fps)
import bpy, re, sys, math, os
from mathutils import Vector

args = sys.argv[sys.argv.index('--') + 1:]
OUT, ONE = args[0], (int(args[1]) if len(args) > 1 else None)
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
svg = open(ROOT + '/studio/brand/logo/szkico-sign-dark.svg').read()
pts = [(float(x), float(y)) for x, y in re.findall(r'([\d.]+) ([\d.]+)', re.search(r'd="([^"]+)"', svg).group(1))]
cx, cy = (min(p[0] for p in pts) + max(p[0] for p in pts)) / 2, (min(p[1] for p in pts) + max(p[1] for p in pts)) / 2
P = [Vector(((x - cx) / 10, -(y - cy) / 10, 0)) for x, y in pts]  # 1 j. = 10 px SVG

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.frame_start, sc.frame_end, sc.render.fps = 1, 80, 30
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 56
sc.cycles.use_denoising = False; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .02; sc.cycles.max_bounces = 6; sc.render.film_transparent = False
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.view_settings.view_transform = 'AgX' if 'AgX' in [i.identifier for i in sc.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Filmic'
sc.view_settings.look = 'None'


def mat(name, rgb, rough, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    for k in ('Coat Weight', 'Clearcoat'):
        if k in b.inputs: b.inputs[k].default_value = coat
    return m


def lin(h):  # hex sRGB -> linear
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c)


# linia S: krzywa z grubością, rysowana przez bevel_factor_end
cu = bpy.data.curves.new('S', 'CURVE'); cu.dimensions = '3D'
sp = cu.splines.new('POLY'); sp.points.add(len(P) - 1)
for i, v in enumerate(P): sp.points[i].co = (*v, 1)
cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = .475, 8, True
cu.bevel_factor_mapping_end = 'SPLINE'
S = bpy.data.objects.new('S', cu); sc.collection.objects.link(S)
S.data.materials.append(mat('grafit', lin('#1A1B1D'), .32, .6))
for f, v in ((1, 0.18), (42, 1.0)):
    cu.bevel_factor_end = v; cu.keyframe_insert('bevel_factor_end', frame=f)

# okrągły początek linii (zamiast płaskiego cięcia)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.475, location=P[0], segments=48, ring_count=24)
bpy.ops.object.shade_smooth(); bpy.context.object.data.materials.append(S.data.materials[0])

# czerwony grafit na końcu linii
bpy.ops.mesh.primitive_uv_sphere_add(radius=.589, location=P[-1], segments=64, ring_count=32)
dot = bpy.context.object; bpy.ops.object.shade_smooth()
dot.data.materials.append(mat('grafit-czerwony', lin('#C2362F'), .25, .4))
for f, s in ((42, 0.0), (49, 1.18), (54, 1.0)):
    dot.scale = (s, s, s); dot.keyframe_insert('scale', frame=f)

# papier: podłoga i tło jednego koloru, miękki cień
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -.5))
DARK = os.environ.get('DARK') == '1'   # reel-linia: kartka w plamie światła na ciemnym biurku
bpy.context.object.data.materials.append(mat('papier', lin('#E4E1DA' if DARK else '#F2F2EF'), .9))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (*lin('#101113' if DARK else '#F2F2EF'), 1)
w.node_tree.nodes['Background'].inputs[1].default_value = .35 if DARK else .6

for name, loc, en, size in (('key', (-6, -7, 11), 900, 7), ('rim', (7, 6, 5), 350, 4)):
    L = bpy.data.lights.new(name, 'AREA'); L.energy, L.size = en, size
    if DARK: L.spread = math.radians(55 if name == 'key' else 100); L.color = (1, .93, .84) if name == 'key' else (.82, .9, 1)
    o = bpy.data.objects.new(name, L); o.location = loc; sc.collection.objects.link(o)
    o.rotation_euler = (Vector((0, 0, 0)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()

# kamera: obiega znak po łuku i staje na wprost (ease in-out), potem trzyma kadr
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = 70
tgt = bpy.data.objects.new('tgt', None); sc.collection.objects.link(tgt)
tc = cam.constraints.new('TRACK_TO'); tc.target, tc.track_axis, tc.up_axis = tgt, 'TRACK_NEGATIVE_Z', 'UP_Y'
R = 31
for f, az, el in ((1, -50, 52), (66, -4, 78)):
    a, e = math.radians(az), math.radians(el)
    cam.location = (R * math.cos(e) * math.sin(a), -R * math.cos(e) * math.cos(a), R * math.sin(e))
    cam.keyframe_insert('location', frame=f)
for fc in (cam.animation_data.action.fcurves):
    for k in fc.keyframe_points: k.interpolation, k.easing = 'SINE', 'EASE_IN_OUT'

sc.render.image_settings.file_format = 'PNG'
sc.render.filepath = os.path.join(OUT, 'f_####'); sc.render.use_overwrite = False; sc.render.use_placeholder = True
if ONE:
    sc.frame_set(ONE); sc.render.filepath = os.path.join(OUT, f'test_{ONE:04d}.png')
    bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
