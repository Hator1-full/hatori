# Kierunek „Przedmiot”: fotorealistyczne ujęcia na betonie w świetle okna (Cycles, CPU).
#   python3 -m venv V && V/bin/pip install bpy==5.3.1        (systemowy Blender nie ma odszumiania)
#   MODE=btn|sq|hero|phone|paper|paper9 LABEL=napis.png V/bin/python blender_przedmiot.py <out> <klatka_od> <klatka_do> [skala %] [próbki]
# btn: najazd na przycisk 48 klatek 9:16 · sq: przycisk 4:5 · hero: poziomo na stronę · phone: telefon z czarnym ekranem 9:16 · paper, paper9: kartka i ołówek 4:5 i 9:16
# LABEL: PNG 2048×2048, biały napis na czarnym (studio/brand/plates/label-*.png). Najpierw próba 30 % i 24 próbki, potem 100 % i 64.
import bpy, sys, math, os
from mathutils import Vector
a = sys.argv[1:]
OUT, F0, F1 = a[0], int(a[1]), int(a[2]); SC = int(a[3]) if len(a) > 3 else 100; SM = int(a[4]) if len(a) > 4 else 96
HERE = os.path.dirname(os.path.abspath(__file__)); N = 48; MODE = os.environ.get('MODE', 'btn')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; r = sc.render
r.engine = 'CYCLES'; c = sc.cycles; c.samples = SM; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.max_bounces = 6; c.caustics_reflective = False; c.caustics_refractive = False
r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, SC; r.use_persistent_data = True
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .25
def mat(name, col, rough=.5, metal=0, coat=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .06
    return m, m.node_tree, b
def noise(nt, scale, detail=6, rough=.6, coord='Object'):
    t = nt.nodes.new('ShaderNodeTexCoord'); n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail; n.inputs['Roughness'].default_value = rough
    nt.links.new(t.outputs[coord], n.inputs['Vector']); return n
def bump(nt, b, src, strength, dist=.01, prev=None):
    q = nt.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value = strength; q.inputs['Distance'].default_value = dist; nt.links.new(src, q.inputs['Height'])
    if prev: nt.links.new(prev, q.inputs['Normal'])
    nt.links.new(q.outputs[0], b.inputs['Normal']); return q.outputs[0]
def ramp(nt, src, lo, hi, a_, b_):
    m = nt.nodes.new('ShaderNodeMapRange'); m.inputs[1].default_value = lo; m.inputs[2].default_value = hi; m.inputs[3].default_value = a_; m.inputs[4].default_value = b_; nt.links.new(src, m.inputs[0]); return m.outputs[0]
# ściana: malowany tynk
mw, nt, b = mat('wall', (.50, .515, .50), .82)
n1 = noise(nt, 1.1, 8); n2 = noise(nt, 26, 8, .7); n3 = noise(nt, 110, 4, .6)
mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (.40, .42, .41, 1); mx.inputs[7].default_value = (.60, .61, .585, 1); nt.links.new(ramp(nt, n1.outputs[0], .35, .65, 0, 1), mx.inputs[0]); nt.links.new(mx.outputs[2], b.inputs['Base Color'])
p = bump(nt, b, n2.outputs[0], .55, .035); bump(nt, b, n3.outputs[0], .35, .012, p)
# obudowa: odlew lakierowany proszkowo
mh, nt, b = mat('house', (.025, .027, .03), .42)
h1 = noise(nt, 90, 5); h2 = noise(nt, 3, 8); bump(nt, b, h1.outputs[0], .22, .008); nt.links.new(ramp(nt, h2.outputs[0], .3, .7, .32, .55), b.inputs['Roughness'])
# stal szczotkowana
ms, nt, b = mat('steel', (.62, .62, .61), .28, 1); s1 = noise(nt, 40, 6); nt.links.new(ramp(nt, s1.outputs[0], .3, .7, .2, .42), b.inputs['Roughness'])
# czerwone tworzywo z nadrukiem
mr, nt, b = mat('red', (.43, .008, .009), .24, 0, .55); b.inputs['Subsurface Weight'].default_value = .06; b.inputs['Subsurface Radius'].default_value = (.12, .02, .02)
r1 = noise(nt, 6, 10, .7); nt.links.new(ramp(nt, r1.outputs[0], .3, .75, .16, .38), b.inputs['Roughness']); r2 = noise(nt, 220, 3); bump(nt, b, r2.outputs[0], .05, .004)
tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.5, .5, 1); mp.inputs['Location'].default_value = (.5, .5, 0)
im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.environ.get('LABEL', HERE + '/../brand/plates/label-zadzwon.png')); im.image.colorspace_settings.name = 'Non-Color'; im.extension = 'EXTEND'
nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], im.inputs[0])
wear = noise(nt, 34, 8, .75); mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; nt.links.new(im.outputs[0], mul.inputs[0]); nt.links.new(ramp(nt, wear.outputs[0], .30, .36, .55, .97), mul.inputs[1])
mc = nt.nodes.new('ShaderNodeMix'); mc.data_type = 'RGBA'; mc.inputs[6].default_value = (.43, .008, .009, 1); mc.inputs[7].default_value = (.80, .79, .76, 1); nt.links.new(mul.outputs[0], mc.inputs[0]); nt.links.new(mc.outputs[2], b.inputs['Base Color'])
def add(ob, m, bev=0, seg=5, smooth=True, auto=True):
    ob.data.materials.append(m)
    if bev: q = ob.modifiers.new('b', 'BEVEL'); q.width = bev; q.segments = seg; q.limit_method = 'ANGLE'
    if smooth:
        for f in ob.data.polygons: f.use_smooth = True
        if auto: bpy.context.view_layer.objects.active = ob; ob.select_set(True); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(35)); ob.select_set(False)
    return ob
def cyl(rad, z0, z1, m, bev, v=160, x=0, y=0):
    bpy.ops.mesh.primitive_cylinder_add(radius=rad, depth=z1 - z0, vertices=v, location=(x, y, (z0 + z1) / 2)); return add(bpy.context.object, m, bev)
# ściana leży w XY, kamera patrzy w -Z
bpy.ops.mesh.primitive_plane_add(size=40); add(bpy.context.object, mw, smooth=False)
def PAPER():
    import bmesh
    mp_, nt, b = mat('paper', (.80, .79, .75), .78); f1 = noise(nt, 60, 8, .7); f2 = noise(nt, 1.3, 4); q = bump(nt, b, f1.outputs[0], .10, .004); bump(nt, b, f2.outputs[0], .25, .03, q); b.inputs['Subsurface Weight'].default_value = .05
    W, H, n = 3.62, 4.62, 60; bm = bmesh.new(); g = [[None] * (n + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        for j in range(n + 1):
            u, v = i / n, j / n; x, y = (u - .5) * W, (v - .5) * H
            z = .012 + .05 * max(0, u + (1 - v) - 1.45) ** 1.5 * 6 + .035 * max(0, (1 - u) + v - 1.6) ** 1.6 * 5 + .010 * math.sin(3.1 * u + 1.7 * v) ** 2
            g[i][j] = bm.verts.new((x, y, z))
    for i in range(n):
        for j in range(n): bm.faces.new((g[i][j], g[i + 1][j], g[i + 1][j + 1], g[i][j + 1]))
    me = bpy.data.meshes.new('p'); bm.to_mesh(me); o = bpy.data.objects.new('p', me); sc.collection.objects.link(o); add(o, mp_, auto=False); o.rotation_euler[2] = math.radians(1.2); o.location = (-.08, .06, 0); k = o.modifiers.new('t', 'SOLIDIFY'); k.thickness = .008
    # czerwony ołówek
    mw2, nt, b = mat('wood', (.62, .42, .24), .6); w1 = noise(nt, 14, 8); bump(nt, b, w1.outputs[0], .2, .01); mgr, _, _ = mat('lead', (.36, .015, .012), .45)
    root = bpy.data.objects.new('r', None); sc.collection.objects.link(root)
    def part(r1, r2, L, x0, m, v):
        bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r1, radius2=r2, depth=L, location=(0, 0, 0)); p = bpy.context.object; p.rotation_euler = (0, math.radians(90), 0); p.location = (x0 + L / 2, 0, 0); add(p, m, .006 if v == 6 else 0, 3); p.parent = root
    part(.078, .078, 3.0, -3.0, mr2, 6); part(.074, .022, .30, 0, mw2, 48); part(.024, .003, .075, .295, mgr, 32); part(.0785, .0785, .10, -3.1, ms, 40)
    root.location = (1.72, -1.62, .085); root.rotation_euler = (math.radians(20), 0, math.radians(112))
mr2, nt, b = mat('lak', (.40, .010, .010), .22, 0, .6)
if MODE[:5] == 'paper':
    PAPER()
elif MODE != 'phone':
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, .17)); o = bpy.context.object; o.scale = (3.0, 3.0, .34); bpy.ops.object.transform_apply(scale=True)
    q = o.modifiers.new('v', 'BEVEL'); q.width = .34; q.segments = 14; q.limit_method = 'WEIGHT'
    at = o.data.attributes.new('bevel_weight_edge', 'FLOAT', 'EDGE')
    for i, e in enumerate(o.data.edges):
        v0, v1 = (o.data.vertices[k].co for k in e.vertices); at.data[i].value = 1. if abs(v0.z - v1.z) > .1 else 0.
    add(o, mh, .05, 5)
    for sx in (-1, 1):
        for sy in (-1, 1):
            s = cyl(.115, .33, .385, ms, .018, 64, sx * 1.2, sy * 1.2)
            bpy.ops.mesh.primitive_cube_add(size=1, location=(sx * 1.2, sy * 1.2, .39)); k = bpy.context.object; k.scale = (.18, .026, .05); k.rotation_euler[2] = .5 + sx * 1.1 + sy * .6; add(k, mh, smooth=False)
    cyl(1.16, .3, .44, ms, .035); cyl(1.05, .3, .455, mh, .012)
    # grzybek: profil obrotowy, lekko wklęsły środek
    prof = [(0, .92), (.35, .923), (.62, .935), (.80, .945), (.90, .935), (.965, .885), (.99, .80), (.985, .70), (.96, .62), (.93, .58), (.93, .40)]
    import bmesh
    bm = bmesh.new(); vs = [bm.verts.new((x, 0, z)) for x, z in prof]; ed = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
    bmesh.ops.spin(bm, geom=vs + ed, cent=(0, 0, 0), axis=(0, 0, 1), angle=math.tau, steps=96, use_merge=True); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0005); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('cap'); bm.to_mesh(me); o = bpy.data.objects.new('cap', me); sc.collection.objects.link(o); add(o, mr, auto=False); q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = 2

else:
    mg, nt, b = mat('glass', (.004, .004, .005), .05, 0, 1); g1 = noise(nt, 5, 8, .7); nt.links.new(ramp(nt, g1.outputs[0], .35, .7, .03, .16), b.inputs['Roughness'])
    mb, nt, b = mat('band', (.10, .10, .105), .3, 1)
    def slab(w, h, rad, z0, z1, m, bev, y=.54):
        import bmesh
        bm = bmesh.new(); pts = []
        for cx, cy, a0 in ((w / 2 - rad, h / 2 - rad, 0), (-w / 2 + rad, h / 2 - rad, 90), (-w / 2 + rad, -h / 2 + rad, 180), (w / 2 - rad, -h / 2 + rad, 270)):
            for k in range(17): t = math.radians(a0 + 90 * k / 16); pts.append((cx + rad * math.cos(t), cy + rad * math.sin(t)))
        f = bm.faces.new([bm.verts.new((x, y + yy, z0)) for x, yy in pts]); e = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, 0, z1 - z0), verts=[v for v in e['geom'] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        me = bpy.data.meshes.new('s'); bm.to_mesh(me); o = bpy.data.objects.new('s', me); sc.collection.objects.link(o); return add(o, m, bev)
    slab(1.98, 4.02, .30, .012, .175, mb, .035); slab(1.95, 3.99, .285, .12, .185, mg, .012)
    slab(.03, .34, .012, .06, .13, mb, .01, .54 + .9).location.x = 1.0
# światło: okno z lewej u góry + szprosy, HDRI do odbić
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; wn = w.node_tree; e = wn.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load('/usr/share/blender/datafiles/studiolights/world/interior.exr'); wm = wn.nodes.new('ShaderNodeMapping'); wt = wn.nodes.new('ShaderNodeTexCoord'); wm.inputs['Rotation'].default_value = (math.radians(-90), 0, math.radians(40))
wn.links.new(wt.outputs['Generated'], wm.inputs[0]); wn.links.new(wm.outputs[0], e.inputs[0]); wn.links.new(e.outputs[0], wn.nodes['Background'].inputs[0]); wn.nodes['Background'].inputs[1].default_value = .55
def area(loc, tgt, size, pw, col, sy=None):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = pw; l.size = size; l.color = col
    if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    ob = bpy.data.objects.new('a', l); ob.location = loc; ob.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(ob); return ob
sun = bpy.data.lights.new('s', 'SUN'); sun.energy = 3.6; sun.angle = math.radians(1.6); sun.color = (1, .93, .82); so = bpy.data.objects.new('s', sun); d = Vector((1.0, -1.25, -1.25)); so.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(so)
# rama okna rzuca cień: pasy światła na ścianie
def bar(x, y, sx, sy, z=7):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z)); k = bpy.context.object; k.scale = (sx, sy, .1); k.data.materials.append(mh); k.visible_camera = False; k.visible_glossy = False
off = d * (7 / 1.25)
ox, oy = -off.x, -off.y
bar(ox - 2.9, oy, 1.6, 30); bar(ox + 5.2, oy, 5.6, 30); bar(ox, oy + 6.6, 30, 5); bar(ox, oy - 7.4, 30, 5); bar(ox, oy + 2.35, 30, .20); bar(ox + 1.75, oy, .16, 30)
area((-4, 5, 6), (0, 0, .5), 3, 90, (.85, .92, 1))
# kamera: 85 mm, wolny najazd z lekkim łukiem
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); sc.collection.objects.link(co); sc.camera = co; cam.lens = 85; cam.sensor_fit = 'VERTICAL'; cam.sensor_width = 36; cam.sensor_height = 36; cam.dof.use_dof = True; cam.dof.aperture_fstop = .22
def look(loc, tg):
    from mathutils import Matrix
    z = (loc - tg).normalized(); x = Vector((0, 1, 0)).cross(z).normalized(); y = z.cross(x); co.rotation_euler = Matrix((x, y, z)).transposed().to_euler()
def key(f):
    u = f / (N - 1); u = u * u * (3 - 2 * u) * .6 + u * .4
    loc = Vector((2.6 - 2.5 * u, -5.2 + 4.4 * u, 15.8 - 2.2 * u)); tg = Vector((.0, .28 - .06 * u, .55)); co.location = loc
    look(loc, tg); cam.dof.focus_distance = (Vector((0, -.35, .93)) - loc).length
if MODE == 'phone':
    def key(f): co.location = (0, 0, 13.6); co.rotation_euler = (0, 0, 0); cam.dof.focus_distance = 13.42; cam.dof.aperture_fstop = 1.2
if MODE in ('paper', 'sq'):
    r.resolution_x, r.resolution_y = 1080, 1350
if MODE == 'paper':
    def key(f): co.location = (0, 0, 13.6); co.rotation_euler = (0, 0, 0); cam.dof.focus_distance = 13.57; cam.dof.aperture_fstop = 1.0
if MODE == 'paper9':
    def key(f): co.location = (0, .1, 19.3); co.rotation_euler = (0, 0, 0); cam.dof.focus_distance = 19.27; cam.dof.aperture_fstop = 1.0
if MODE == 'sq':
    def key(f): loc = Vector((.9, -2.6, 14.6)); tg = Vector((0, .62, .5)); co.location = loc; look(loc, tg); cam.dof.focus_distance = (Vector((0, -.35, .93)) - loc).length
if MODE == 'hero':
    r.resolution_x, r.resolution_y = 1920, 1280; cam.sensor_fit = 'HORIZONTAL'; cam.lens = 62; sc.view_settings.exposure = -.75
    def key(f): loc = Vector((-3.6, -5.2, 11.2)); tg = Vector((-1.75, .35, .4)); co.location = loc; look(loc, tg); cam.dof.focus_distance = (Vector((0, -.3, .9)) - loc).length
if MODE[:5] == 'paper': sc.view_settings.exposure = .5
r.image_settings.file_format = 'PNG'
for f in range(F0, F1 + 1):
    p = f'{OUT}/b_{f:03d}.png'
    if os.path.exists(p) and SC == 100: continue
    key(f); r.filepath = p; bpy.ops.render.render(write_still=True)
