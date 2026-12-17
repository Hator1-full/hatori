# reel-dom: „Domena, hosting, strona — co to jest?” w całości z Blendera (Cycles).
#   blender -b -P studio/tools/blender_dom.py -- <out_dir> [klatki: 1,60,120]
# Metafora: hosting = działka, strona = dom, domena = tabliczka z adresem.
# Napisy wiszą przy kamerze dokładnie w płaszczyźnie ostrości (D), więc są ostre przy płytkiej GO.
import bpy, sys, math, os
from mathutils import Vector
from bpy_extras import anim_utils

a = sys.argv[sys.argv.index('--') + 1:]
OUT = os.path.abspath(a[0]); ONLY = [int(x) for x in a[1].split(',')] if len(a) > 1 else None
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
F700 = ROOT + '/studio/video/blender/jost-700.ttf'; F500 = ROOT + '/studio/video/blender/jost-500.ttf'
D = 30.0                                    # stała odległość kamery od celu = odległość ostrości

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = 30; sc.frame_start = 1; sc.frame_end = 300
sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = .5
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
if os.environ.get('GPU'):
    pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = os.environ['GPU']; pr.get_devices()
    for d in pr.devices: d.use = d.type != 'CPU'
    sc.cycles.device = 'GPU'
sc.cycles.samples = int(os.environ.get('SAMPLES', '64'))
sc.cycles.use_denoising = True; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .03; sc.cycles.max_bounces = 5; sc.cycles.transparent_max_bounces = 16
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = int(os.environ.get('PCT', '100'))
sc.view_settings.view_transform = 'Standard'
LENS = 60; SHIFT = .04


def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c)


def fcs(idb):  # Blender 5: krzywe są w channelbagu slotu
    ad = idb.animation_data; act = ad.action
    return act.fcurves if hasattr(act, 'fcurves') else anim_utils.action_get_channelbag_for_slot(act, ad.action_slot).fcurves


def ease(idb, path, interp, easing='AUTO'):
    for fc in fcs(idb):
        if fc.data_path == path:
            for k in fc.keyframe_points: k.interpolation = interp; k.easing = easing


def ki(idb, path, frame, interp, easing='AUTO'):  # interpolacja jednego klucza (odcinek od tej klatki)
    for fc in fcs(idb):
        if fc.data_path == path:
            for k in fc.keyframe_points:
                if abs(k.co[0] - frame) < .5: k.interpolation = interp; k.easing = easing


def mat(name, hexc, rough, coat=0.0, metal=0.0, sss=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*lin(hexc), 1); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if 'Coat Weight' in b.inputs: b.inputs['Coat Weight'].default_value = coat
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (1, .5, .3); b.inputs['Subsurface Scale'].default_value = .04
    return m


def emis(name, hexc, strength=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission')
    e.inputs['Color'].default_value = (*lin(hexc), 1); e.inputs['Strength'].default_value = strength
    nt.links.new(e.outputs[0], o.inputs[0]); return m, e


def box(name, size, loc, mt, bevel=.04, parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        bv = o.modifiers.new('bv', 'BEVEL'); bv.width = bevel; bv.segments = 3
    o.data.materials.append(mt)
    if parent: o.parent = parent
    return o


# --- świat: ciemny blat, ciepłe światło główne, chłodny kontr
bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, 0)); desk = bpy.context.object
dm = mat('blat', '#1C1D1F', .35, 0.0); dn = dm.node_tree.nodes
nz = dn.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.6; nz.inputs['Detail'].default_value = 12
bump = dn.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = .08
dm.node_tree.links.new(nz.outputs['Fac'], bump.inputs['Height']); dm.node_tree.links.new(bump.outputs['Normal'], dn['Principled BSDF'].inputs['Normal'])
desk.data.materials.append(dm)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (*lin('#101113'), 1)
w.node_tree.nodes['Background'].inputs[1].default_value = .6
for name, loc, en, size, col, spread in (('key', (-6, -8, 22), 700, 7, (1, .92, .82), 45),
                                         ('rim', (12, 11, 7), 900, 5, (.8, .88, 1), 120),
                                         ('fill', (12, -12, 10), 300, 8, (1, 1, 1), 120)):
    L = bpy.data.lights.new(name, 'AREA'); L.energy, L.size, L.color, L.spread = en, size, col, math.radians(spread)
    o = bpy.data.objects.new(name, L); o.location = loc; sc.collection.objects.link(o); o.visible_camera = False
    o.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()

# --- działka (hosting): betonowa płyta spada na blat, potem paliki i taśma geodety
beton = mat('beton', '#D6D6D2', .8, .4, 0, .12)
slab = box('dzialka', (7, 7, .4), (0, 0, .2), beton, .06)
for f, z, sxy, sz in ((1, 2.2, 1, 1), (12, .2, .97, 1.08), (14, .14, 1.08, .7), (19, .21, .97, 1.06), (26, .2, 1, 1)):
    slab.location.z = z; slab.scale = (sxy, sxy, sz); slab.keyframe_insert('location', index=2, frame=f); slab.keyframe_insert('scale', frame=f)
ki(slab, 'location', 1, 'QUAD', 'EASE_IN'); ki(slab, 'scale', 1, 'QUAD', 'EASE_IN')


def pokaz(o, f):  # niewidoczny do klatki f
    for k, h in ((1, True), (f - 1, True), (f, False)):
        o.hide_render = h; o.keyframe_insert('hide_render', frame=k)


red = mat('czerwony', '#C2362F', .18, 1.0)
graf = mat('grafit', '#141517', .45, .3)
ST = [(-3.2, -3.2), (3.2, -3.2), (3.2, 3.2), (-3.2, 3.2)]
for i, (x, y) in enumerate(ST):
    p = box(f'palik{i}', (.14, .14, .9), (x, y, .85), graf, .02)
    t = box(f'grot{i}', (.2, .2, .16), (x, y, 1.33), red, .03)
    t.parent = p; t.matrix_parent_inverse = p.matrix_world.inverted()
    f0 = 28 + i * 3
    for f, s in ((f0, .001), (f0 + 10, 1)):
        p.scale = (1, 1, s); p.location.z = .4 + .45 * s; p.keyframe_insert('scale', frame=f); p.keyframe_insert('location', frame=f)
    ease(p, 'scale', 'BACK', 'EASE_OUT'); ease(p, 'location', 'BACK', 'EASE_OUT'); pokaz(p, f0); pokaz(t, f0)
cu = bpy.data.curves.new('tasma', 'CURVE'); cu.dimensions = '3D'; sp = cu.splines.new('POLY')
pts = ST + [ST[0]]; sp.points.add(len(pts) - 1)
for i, (x, y) in enumerate(pts): sp.points[i].co = (x, y, 1.12, 1)
cu.bevel_depth, cu.bevel_resolution = .035, 3; cu.bevel_factor_mapping_end = 'SPLINE'
tape = bpy.data.objects.new('tasma', cu); sc.collection.objects.link(tape); cu.materials.append(red)
for f, v in ((40, 0.0), (60, 1.0)):
    cu.bevel_factor_end = v; cu.keyframe_insert('bevel_factor_end', frame=f)
ease(cu, 'bevel_factor_end', 'SINE', 'EASE_IN_OUT')
for f, h in ((1, True), (39, True), (40, False)):
    tape.hide_render = h; tape.keyframe_insert('hide_render', frame=f)

# --- dom (strona): ściany rosną z płyty, dach opada, okna się zapalają
papier = mat('papier', '#F2F1EC', .6, 0, 0, .12)
hb = bpy.data.objects.new('dom', None); hb.location = (-.4, .4, .4); sc.collection.objects.link(hb)
box('sciany', (4, 3, 2.4), (0, 0, 1.2), papier, .03, hb)
door = box('drzwi', (.8, .06, 1.5), (-.9, -1.52, .75), graf, .02, hb)
okno = mat('szyba', '#141517', .08, 1.0)   # ciemne szkło: białe światło znikało na białych ścianach
for i, (loc, sz) in enumerate((((.7, -1.52, 1.35), (1.3, .05, .8)), ((2.02, .2, 1.35), (.05, 1.4, .8)))):
    box(f'okno{i}', sz, loc, okno, 0, hb)
rv = [(-2.25, -1.75, 2.4), (2.25, -1.75, 2.4), (2.25, 1.75, 2.4), (-2.25, 1.75, 2.4), (-2.25, 0, 4.4), (2.25, 0, 4.4)]
rf = [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)]
me = bpy.data.meshes.new('dach'); me.from_pydata(rv, [], rf); me.update()
roof = bpy.data.objects.new('dach', me); sc.collection.objects.link(roof); roof.parent = hb; me.materials.append(graf)
sv = roof.modifiers.new('sv', 'SOLIDIFY'); sv.thickness = .12
for f, sxy, sz in ((96, 1, .001), (114, 1, 1), (122, 1, 1), (124, 1.04, .92), (128, .99, 1.03), (134, 1, 1)):
    hb.scale = (sxy, sxy, sz); hb.keyframe_insert('scale', frame=f)
ki(hb, 'scale', 96, 'EXPO', 'EASE_OUT')
for o in hb.children:
    if o is not roof: pokaz(o, 96)
for f, z in ((112, 4.5), (122, 0)):
    roof.location.z = z; roof.keyframe_insert('location', index=2, frame=f)
ease(roof, 'location', 'QUAD', 'EASE_IN')
for o in (roof,):
    for f, h in ((1, True), (111, True), (112, False)):
        o.hide_render = h; o.keyframe_insert('hide_render', frame=f)

# --- domena: słupek wyrasta, tabliczka z adresem przylatuje i siada na słupku
PX, PY = 1.9, -3.05
for j, dx in enumerate((-1.4, 1.4)):
    post = box(f'slupek{j}', (.12, .12, 1.8), (PX + dx, PY + .15, 1.3), red, .02)
    for f, s in ((160 + 3 * j, .001), (172 + 3 * j, 1)):
        post.scale = (1, 1, s); post.location.z = .4 + .9 * s; post.keyframe_insert('scale', frame=f); post.keyframe_insert('location', frame=f)
    ease(post, 'scale', 'EXPO', 'EASE_OUT'); ease(post, 'location', 'EXPO', 'EASE_OUT'); pokaz(post, 160 + 3 * j)
plate = box('tabliczka', (3.8, .1, 1.0), (0, 0, 0), red, .03)
tc = bpy.data.curves.new('adres', 'FONT'); tc.body = 'twojafirma.pl'; tc.font = bpy.data.fonts.load(F500)
tc.align_x, tc.align_y, tc.size, tc.extrude = 'CENTER', 'CENTER', .66, .01
adres = bpy.data.objects.new('adres', tc); sc.collection.objects.link(adres); tc.materials.append(mat('napis', '#F7F7F5', .5))
adres.parent = plate; adres.location = (0, -.07, 0); adres.rotation_euler = (math.radians(90), 0, 0)
bpy.context.view_layer.update()
bw = max(v[0] for v in adres.bound_box) - min(v[0] for v in adres.bound_box)
if bw > 3.4: adres.scale = (3.4 / bw,) * 3
for f, loc, rx, rz in ((168, (10, -7, 7), 0, 220), (190, (PX, PY, 2.45), 0, 0), (196, (PX, PY, 2.45), 10, 0), (201, (PX, PY, 2.45), -5, 0),
                       (206, (PX, PY, 2.45), 2, 0), (212, (PX, PY, 2.45), 0, 0)):
    plate.location = loc; plate.rotation_euler = (math.radians(rx), 0, math.radians(rz))
    plate.keyframe_insert('location', frame=f); plate.keyframe_insert('rotation_euler', frame=f)
ki(plate, 'location', 168, 'EXPO', 'EASE_OUT'); ki(plate, 'rotation_euler', 168, 'EXPO', 'EASE_OUT')
pokaz(plate, 168); pokaz(adres, 168)

# --- klonowane otoczenie: siatka płyt sąsiednich działek, fala od każdego uderzenia (z góry policzona, deterministyczna)
pads = [mat(f'plyta{k}', c, .55, 0, 0, .1) for k, c in enumerate(('#868682', '#8A8A86', '#8F8F8B'))]
bpy.ops.mesh.primitive_cube_add(size=1); pm = bpy.context.object; pm.scale = (.9, .9, .2); bpy.ops.object.transform_apply(scale=True)
bv = pm.modifiers.new('bv', 'BEVEL'); bv.width = .08; bv.segments = 3; bpy.ops.object.modifier_apply(modifier='bv'); pmesh = pm.data
bpy.data.objects.remove(pm)
HITS = ((13, .45), (123, .2), (191, .45))     # klatka uderzenia, amplituda
for i in range(-7, 8):
    for j in range(-7, 8):
        if abs(i) <= 3 and abs(j) <= 3: continue
        x, y = i * 1.15, j * 1.15; d = math.hypot(x, y)
        o = bpy.data.objects.new(f'pad{i}_{j}', pmesh); sc.collection.objects.link(o); o.location = (x, y, .1)
        if not o.data.materials: o.data.materials.append(pads[0])
        o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = pads[(i * 7 + j * 3) % 3]
        fr = set()
        for f0, A in HITS: fr |= set(range(f0, f0 + 84, 2))
        for f in sorted(fr) + [1]:
            z = 0.0
            for f0, A in HITS:
                t = f - f0
                if t < 0: continue
                front = min(max((4 + .28 * t - d) / 1.5, 0), 1)
                z += A * front * math.sin(1.4 * d - .35 * t) * math.exp(-.04 * t)
            o.location.z = .1 + max(z, -.09); o.keyframe_insert('location', index=2, frame=f)

# --- kamera na statywie: obrót wokół celu, stała odległość D (ostrość zawsze na celu)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cd = cam.data; cd.sensor_fit, cd.sensor_height, cd.lens, cd.shift_y = 'VERTICAL', 36, LENS, SHIFT
cd.dof.use_dof = True; cd.dof.focus_distance = D; cd.dof.aperture_fstop = float(os.environ.get('FSTOP', '1.4'))
rig = bpy.data.objects.new('rig', None); sc.collection.objects.link(rig)
cam.parent = rig; cam.location = (0, 0, D)
for f, tilt, yaw, tgt in ((1, 64, -30, (0, 0, .6)), (40, 62, 8, (0, 0, 1.1)), (270, 60, 26, (.3, -.3, 1.7)), (300, 60, 28, (.3, -.3, 1.7))):
    rig.rotation_euler = (math.radians(tilt), 0, math.radians(yaw)); rig.location = tgt
    rig.keyframe_insert('rotation_euler', frame=f); rig.keyframe_insert('location', frame=f)
for pth in ('rotation_euler', 'location'): ki(rig, pth, 1, 'EXPO', 'EASE_OUT'); ki(rig, pth, 40, 'SINE', 'EASE_IN_OUT'); ki(rig, pth, 270, 'LINEAR')

# --- napisy: przypięte do kamery w płaszczyźnie ostrości; wjazd z maski = przesunięcie + przezroczystość
HW = D * 36 / LENS * 1080 / 1920 / 2 * .86
K = 50 / LENS; Y0 = SHIFT * 36 * D / LENS    # pół szerokości kadru w płaszczyźnie D z marginesem


def napis(body, y, size, col, f_in, f_out, font=F700, x=0.0):
    y = Y0 + (y - 2.592) * K; size *= K          # pozycje z kadru 50 mm przeliczone na LENS
    c = bpy.data.curves.new('t', 'FONT'); c.body = body; c.font = bpy.data.fonts.load(font) if isinstance(font, str) else font
    c.align_x, c.align_y, c.size = 'CENTER', 'CENTER', size
    o = bpy.data.objects.new('t_' + body[:12], c); sc.collection.objects.link(o); o.parent = cam
    o.visible_glossy = o.visible_diffuse = o.visible_shadow = o.visible_transmission = False  # napis nie świeci na scenę i nie odbija się
    m = bpy.data.materials.new('t'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); mix = nt.nodes.new('ShaderNodeMixShader')
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); e = nt.nodes.new('ShaderNodeEmission')
    e.inputs['Color'].default_value = (*lin(col), 1)
    nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(e.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], out.inputs[0])
    c.materials.append(m)
    bpy.context.view_layer.update()
    bw = max(v[0] for v in o.bound_box) - min(v[0] for v in o.bound_box)
    if bw > 2 * HW: o.scale = (2 * HW / bw,) * 3       # nic nie wychodzi poza kadr
    fac = mix.inputs['Fac']
    keys = [(f_in, 0, -.5), (f_in + 9, 1, 0)] + ([(f_out - 7, 1, 0), (f_out, 0, .4)] if f_out else [])
    if f_in <= 1: keys = [(1, 1, 0)] + keys[2:]
    for f, v, dy in keys:
        fac.default_value = v; fac.keyframe_insert('default_value', frame=f)
        o.location = (x, y + dy, -D); o.keyframe_insert('location', frame=f)
    ease(o, 'location', 'EXPO', 'EASE_OUT')
    vis = [(1, f_in > 1)] + ([(f_in - 1, True), (f_in, False)] if f_in > 1 else []) + ([(f_out + 1, True)] if f_out else [])
    for f, h in vis:  # prezroczyste napisy w tej samej płaszczyźnie dają czarne plamki — chowamy je poza ich czasem
        o.hide_render = h; o.keyframe_insert('hide_render', frame=f)
    return o


INK, ACC, SOFT = '#F7F7F5', '#E8675F', '#B9B9B3'
napis('Domena,', 11.6, 1.55, INK, 1, 36); napis('hosting,', 9.9, 1.55, INK, 1, 37); napis('strona?', 8.2, 1.55, ACC, 1, 38)
napis('Co to jest? W 10 sekund.', 6.7, .62, INK, 1, 39, F500)
napis('Hosting', 12.2, 1.5, ACC, 40, 92); napis('= działka', 10.6, 1.25, INK, 43, 93)
napis('Miejsce, na którym stoi strona.', 9.2, .72, SOFT, 47, 94, F500)
napis('Strona', 12.2, 1.5, ACC, 98, 156); napis('= dom', 10.6, 1.25, INK, 101, 157)
napis('To, co ogląda klient.', 9.2, .72, SOFT, 105, 158, F500)
napis('Domena', 12.2, 1.5, ACC, 162, 220); napis('= adres', 10.6, 1.25, INK, 165, 221)
napis('Po nim klient trafia do domu.', 9.2, .72, SOFT, 169, 222, F500)
napis('Działka, dom i adres.', 10.9, .95, INK, 226, None); napis('Zapisz, żeby nie zapomnieć.', 9.6, .62, ACC, 232, None, F500)
napis('szkico.pl', 8.55, .45, SOFT, 238, None, F500)

sc.render.image_settings.file_format = 'PNG'
if ONLY:
    for f in ONLY:
        sc.frame_set(f); sc.render.filepath = os.path.join(OUT, f'dom_test_{f:04d}.png'); bpy.ops.render.render(write_still=True)
else:
    sc.render.use_overwrite = False; sc.render.use_placeholder = True
    sc.render.filepath = os.path.join(OUT, 'dom_####'); bpy.ops.render.render(animation=True)
