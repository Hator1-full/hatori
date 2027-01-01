# Umowa na kuchennym stole pod lampką (Cycles, CPU), slajdy karuzeli „car-zaliczka”. Tekstury robi ig_umowa.js tex. Jednostka = 10 cm.
#   V/bin/python studio/tools/blender_umowa.py <folder> 0,1,2,3,4,5,6 [skala %] [próbki]
import bpy, sys, math, json, os
from mathutils import Vector, Matrix, noise as mn
D, SL = sys.argv[1], [int(x) for x in sys.argv[2].split(',')]; SC = int(sys.argv[3]) if len(sys.argv) > 3 else 100; SM = int(sys.argv[4]) if len(sys.argv) > 4 else 96
POS = json.load(open(D + '/pos.json')); rad = math.radians
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; r = sc.render; r.engine = 'CYCLES'; c = sc.cycles; c.samples = SM; c.use_adaptive_sampling = True; c.adaptive_threshold = .015; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.max_bounces = 6; c.caustics_reflective = c.caustics_refractive = False
r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1350, SC; r.use_persistent_data = True; r.image_settings.file_format = 'PNG'
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
L = lambda nt, a, b: nt.links.new(a, b)
def mat(name, col=(.5, .5, .5), rough=.5, metal=0, coat=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    for k, v in (('Base Color', (*col, 1)), ('Roughness', rough), ('Metallic', metal), ('Coat Weight', coat), ('Coat Roughness', .08)): b.inputs[k].default_value = v
    return m, m.node_tree, b
def noise(nt, scale, detail=6, rough=.6, vec=None, map_=(1, 1, 1)):
    t = nt.nodes.new('ShaderNodeTexCoord'); q = nt.nodes.new('ShaderNodeMapping'); q.inputs['Scale'].default_value = map_; n = nt.nodes.new('ShaderNodeTexNoise')
    n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail; n.inputs['Roughness'].default_value = rough; L(nt, vec or t.outputs['Object'], q.inputs[0]); L(nt, q.outputs[0], n.inputs['Vector']); return n.outputs[0]
def rng(nt, src, lo, hi, a, b):
    m = nt.nodes.new('ShaderNodeMapRange'); [setattr(m.inputs[i + 1], 'default_value', v) for i, v in enumerate((lo, hi, a, b))]; L(nt, src, m.inputs[0]); return m.outputs[0]
def mix(nt, fac, a, b, mode='MIX'):
    m = nt.nodes.new('ShaderNodeMix'); m.data_type = 'RGBA'; m.blend_type = mode
    for i, v in ((0, fac), (6, a), (7, b)): (L(nt, v, m.inputs[i]) if hasattr(v, 'links') else setattr(m.inputs[i], 'default_value', v))
    return m.outputs[2]
def bump(nt, b, src, st, dist, prev=None):
    q = nt.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value = st; q.inputs['Distance'].default_value = dist; L(nt, src, q.inputs['Height'])
    if prev: L(nt, prev, q.inputs['Normal'])
    L(nt, q.outputs[0], b.inputs['Normal']); return q.outputs[0]
def img(nt, p, data=True):
    i = nt.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(p); i.interpolation = 'Cubic'; i.extension = 'EXTEND'
    if data: i.image.colorspace_settings.name = 'Non-Color'
    t = nt.nodes.new('ShaderNodeTexCoord'); L(nt, t.outputs['UV'], i.inputs[0]); return i
def add(ob, m, bev=0, seg=4, ang=35):
    ob.data.materials.append(m)
    if bev: q = ob.modifiers.new('b', 'BEVEL'); q.width = bev; q.segments = seg; q.limit_method = 'ANGLE'
    bpy.context.view_layer.objects.active = ob; ob.select_set(True); bpy.ops.object.shade_smooth_by_angle(angle=rad(ang)); ob.select_set(False); return ob
# stół: olejowany dąb, słoje wzdłuż x, deski
mw, nt, b = mat('dab', rough=.45)
g1 = noise(nt, 2.2, 10, .66, map_=(.16, 2.2, 1)); g2 = noise(nt, 14, 9, .74, map_=(.07, 3.2, 1)); g3 = noise(nt, .5, 3)
col = mix(nt, rng(nt, g1, .34, .66, 0, 1), (.13, .060, .026, 1), (.30, .155, .070, 1)); col = mix(nt, rng(nt, g2, .40, .62, .38, 0), col, (.045, .019, .008, 1)); col = mix(nt, rng(nt, g3, .35, .65, 0, .35), col, (.06, .028, .013, 1)); L(nt, col, b.inputs['Base Color'])
L(nt, rng(nt, g2, .3, .7, .34, .58), b.inputs['Roughness']); bump(nt, b, g2, .35, .006)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0)); q = bpy.context.object; q.scale = (40, 40, 1); bpy.ops.object.transform_apply(scale=True); add(q, mw)
# kartka: siatka z lekkim falowaniem, zagięciem na trzy i odwiniętym rogiem
def sheet(w, h, print_, pen, z0, folds=(), curl=.05, grid=0):
    import bmesh
    m, nt, b = mat('papier' + pen, rough=.72); pr = img(nt, f'{D}/{print_}.png', False); pe = img(nt, f'{D}/{pen}.png')
    fib = noise(nt, 26, 8, .7); gr = noise(nt, 210, 4, .7)
    base = mix(nt, 1., pr.outputs[0], (.80, .775, .725, 1), 'MULTIPLY'); base = mix(nt, rng(nt, fib, .35, .7, 0, .10), base, (.55, .50, .42, 1), 'MULTIPLY')
    k = nt.nodes.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; L(nt, pe.outputs[0], k.inputs[0]); L(nt, rng(nt, gr, .36, .50, .74, 1), k.inputs[1])  # grafit łapie tylko wierzch włókien
    L(nt, mix(nt, k.outputs[0], base, (.40, .006, .006, 1)), b.inputs['Base Color']); L(nt, rng(nt, pe.outputs[0], 0, 1, .74, .42), b.inputs['Roughness'])
    q = bump(nt, b, gr, .07, .002); bump(nt, b, fib, .10, .010, q); b.inputs['Subsurface Weight'].default_value = .04
    nx, ny = 90, 128; bm = bmesh.new(); uv = bm.loops.layers.uv.new(); V = {}
    for i in range(nx + 1):
        for j in range(ny + 1):
            u, v = i / nx, j / ny; x, y = (u - .5) * w, (v - .5) * h
            z = z0 + .010 * (1 + mn.noise(Vector((x * 1.1, y * .9, z0 * 9)))) + curl * max(0, u + (1 - v) - 1.5) ** 1.6 * 4 + curl * .6 * max(0, (1 - u) + v - 1.62) ** 1.6 * 4
            for fy, s in folds: z += s * .045 * math.exp(-abs(y - fy) / .16)
            V[i, j] = bm.verts.new((x, y, z))
    for i in range(nx):
        for j in range(ny):
            f = bm.faces.new((V[i, j], V[i + 1, j], V[i + 1, j + 1], V[i, j + 1]))
            for l, (a, d) in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = ((i + a) / nx, (j + d) / ny)
    me = bpy.data.meshes.new('k'); bm.to_mesh(me); o = bpy.data.objects.new('k', me); sc.collection.objects.link(o); add(o, m, ang=60); s = o.modifiers.new('t', 'SOLIDIFY'); s.thickness = .002; return o
FOLD = ((.495, 1), (-.495, .7))
DOC = {n: sheet(2.1, 2.97, 'druk', f'olowek{n}', .004, FOLD) for n in sorted({0 if s == 0 else min(s, 5) for s in SL})}
LST = sheet(1.48, 2.1, 'kratka', 'lista', .03, curl=.07) if 6 in SL else None
if LST: LST.location = (.12, -.1, .03); LST.rotation_euler[2] = rad(-3)
# czerwony ołówek
mr, nt, b = mat('lakier', (.42, .010, .010), .22, 0, .6); md, nt, b = mat('drewno', (.60, .40, .23), .6); bump(nt, b, noise(nt, 30, 8), .2, .004); mg, *_ = mat('grafit', (.36, .012, .010), .45); ms, *_ = mat('skuwka', (.75, .6, .35), .3, 1)
PEN = bpy.data.objects.new('pen', None); sc.collection.objects.link(PEN)
for r1, r2, ln, x0, m, v in ((.036, .036, 1.45, .17, mr, 6), (.008, .034, .15, .02, md, 48), (.0015, .008, .034, -.014, mg, 32), (.0365, .0365, .05, 1.6, ms, 40)):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r1, radius2=r2, depth=ln); q = bpy.context.object; q.rotation_euler = (0, rad(90), 0); q.location = (x0 + ln / 2, 0, 0); add(q, m, .003 if v == 6 else 0, 3); q.parent = PEN
def pen(x, y, ang, z=.02): PEN.location = (x, y, z + .008); PEN.rotation_euler = (rad(18), rad(-1.1), rad(ang))
# telefon z przelewem
mb, *_ = mat('ramka', (.06, .06, .065), .3, 1); ml, nt, b = mat('szklo', (.01, .01, .012), .06, 0, 1)
e = img(nt, D + '/telefon.png', False); L(nt, e.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.15; L(nt, rng(nt, noise(nt, 7, 8, .7), .4, .7, .03, .2), b.inputs['Coat Roughness'])
PH = bpy.data.objects.new('ph', None); sc.collection.objects.link(PH)
def slab(w, h, z0, z1, rd, m, bev):
    import bmesh
    bm = bmesh.new(); pts = []
    for cx, cy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for k in range(17): t = rad(a0 + 90 * k / 16); pts.append((cx * (w / 2 - rd) + rd * math.cos(t), cy * (h / 2 - rd) + rd * math.sin(t)))
    f = bm.faces.new([bm.verts.new((x, y, z0)) for x, y in pts]); g = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, 0, z1 - z0), verts=[v for v in g['geom'] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    uv = bm.loops.layers.uv.new()
    for f in bm.faces:
        for l in f.loops: l[uv].uv = (l.vert.co.x / w + .5, l.vert.co.y / h + .5)
    me = bpy.data.meshes.new('s'); bm.to_mesh(me); o = bpy.data.objects.new('s', me); sc.collection.objects.link(o); add(o, m, bev); o.parent = PH
slab(.72, 1.50, 0, .078, .11, mb, .014); slab(.685, 1.465, .07, .081, .095, ml, .003)
# światło: lampka nad stołem (ciepła plama), chłodne okno w tle, słabe HDRI do odbić
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; wn = w.node_tree; ev = wn.nodes.new('ShaderNodeTexEnvironment'); ev.image = bpy.data.images.load('/usr/share/blender/datafiles/studiolights/world/interior.exr'); L(wn, ev.outputs[0], wn.nodes['Background'].inputs[0]); wn.nodes['Background'].inputs[1].default_value = .035
def light(kind, name, loc, tgt, pw, col, **kw):
    l = bpy.data.lights.new(name, kind); l.energy = pw; l.color = col; [setattr(l, k, v) for k, v in kw.items()]
    o = bpy.data.objects.new(name, l); sc.collection.objects.link(o); aim(o, loc, tgt); return o
def aim(o, loc, tgt): o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
LAMP = light('SPOT', 'lampka', (0, 0, 5), (0, 0, 0), 560, (1, .80, .58), spot_size=rad(34), spot_blend=.85, shadow_soft_size=.28)
light('AREA', 'okno', (5, 4.5, 4), (0, 0, 0), 26, (.55, .70, 1), size=3)
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); sc.collection.objects.link(co); sc.camera = co; cam.sensor_fit = 'HORIZONTAL'; cam.sensor_width = 36; cam.dof.use_dof = True
def look(loc, tg, foc, fst, lens, roll=0):
    loc, tg = Vector(loc), Vector(tg); z = (loc - tg).normalized(); x = Vector((0, 1, 0)).cross(z).normalized(); co.rotation_euler = (Matrix((x, z.cross(x), z)).transposed() @ Matrix.Rotation(rad(roll), 3, 'Z')).to_euler(); co.location = loc; cam.lens = lens
    cam.dof.focus_distance = abs((Vector(foc) - loc).dot(z)); cam.dof.aperture_fstop = fst
for s in SL:
    for n, o in DOC.items(): o.hide_render = n != (0 if s == 0 else min(s, 5)); o.rotation_euler[2] = rad(2.2)
    if LST: LST.hide_render = s != 6
    for o in PH.children: o.hide_render = s != 0
    sc.view_settings.exposure = .5; LAMP.data.spot_size = rad(34)
    if s == 0:
        PH.location = (.62, -.86, .045); PH.rotation_euler[2] = rad(-8); pen(-.44, -.60, 72, .03); LAMP.data.spot_size = rad(46)
        aim(LAMP, (-1.5, 1.3, 4.6), (.1, -.55, 0)); look((.12, -3.25, 3.45), (.04, .22, 0), (.4, -1.16, .05), .62, 54)
    elif s == 6:
        pen(.50, -1.03, 24, .07)
        aim(LAMP, (-1.6, 1.4, 4.6), (.1, -.2, 0)); LAMP.data.spot_size = rad(40); look((.1, -2.0, 4.1), (.12, .33, 0), (.1, -.1, .05), .45, 56)
    else:
        o = POS[s - 1]; cx = .02; cy = 1.485 - (o['y0'] + o['y1']) / 200; m = Matrix.Rotation(rad(2.2), 4, 'Z'); t = m @ Vector((cx, cy + .10, .02)); e = m @ Vector((o['x1'] / 100 - 1.05 + .035, 1.485 - (o['y0'] + 9) / 100, 0))
        pen(e.x, e.y, -38 + [0, 6, 3, 4, -3][s - 1], .03)
        LAMP.data.spot_size = rad(30); aim(LAMP, (t.x - 1.2, t.y + .7, 4.3), (t.x - .05, t.y - .26, 0)); dx = [.28, -.30, .22, -.24, .30][s - 1]
        look((t.x + dx - .08, t.y - 2.0, 2.32), (t.x - .075, t.y + .30, 0), (t.x, t.y - .07, .02), .66, 64, [-1.5, 1.2, -1, 1.5, -1.2][s - 1])
    r.filepath = f'{D}/u_{s}.png'; bpy.ops.render.render(write_still=True)
