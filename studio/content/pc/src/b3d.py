"""Wspólne klocki Blendera dla obu rolek. 1 jednostka = 1 cm. Kamera: poza = (cel xyz, azymut, elewacja, log odległości)."""
import bpy, bmesh, math, os, sys, json, random
from mathutils import Vector, Matrix
SRC = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(SRC + '/../../../..')
FPS = 30
CUES = json.loads(open(SRC + '/cues.js', encoding='utf8').read().split('=', 1)[1])
F700, F500 = ROOT + '/studio/video/blender/jost-700.ttf', ROOT + '/studio/video/blender/jost-500.ttf'
cl = lambda x, a=0., b=1.: min(b, max(a, x))
ss = lambda x: (lambda k: k * k * k * (k * (k * 6 - 15) + 10))(cl(x))         # smootherstep
def p(t, a, d, e='io'):
    x = cl((t - a) / d)
    return {'io': ss(x), 'out': 1 - (1 - x) ** 4, 'in': x ** 3, 'lin': x, 'back': 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2}[e]
mix = lambda a, b, k: a + (b - a) * k
def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c)

def setup(dur):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = round(dur * FPS)
    sc.render.engine = 'CYCLES'; pr = bpy.context.preferences.addons['cycles'].preferences
    pr.compute_device_type = 'OPTIX'; pr.get_devices()
    for d in pr.devices: d.use = d.type == 'OPTIX'
    c = sc.cycles; c.device = 'GPU'; c.samples = int(os.environ.get('SAMPLES', '64')); c.use_adaptive_sampling = True; c.adaptive_threshold = .02
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_use_gpu = True; c.max_bounces = 6; c.transparent_max_bounces = 16; c.sample_clamp_indirect = 4; c.caustics_reflective = c.caustics_refractive = False; c.blur_glossy = 1
    r = sc.render; r.resolution_x, r.resolution_y = 1080, 1920; r.resolution_percentage = int(os.environ.get('PCT', '100')); r.use_persistent_data = True
    r.use_motion_blur = os.environ.get('MB', '1') == '1'; r.motion_blur_shutter = .5; r.motion_blur_position = 'START'; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGB'
    sc.view_settings.view_transform = 'Khronos PBR Neutral'
    return sc

def mat(name, col, rough=.5, metal=0., coat=0., sss=0., bump=None, noise=None, ramp=None, rough_var=0., stretch=(1, 1, 1), emit=0.):
    """bump=(skala, siła), ramp=[(pos,hex)...] barwi szumem noise=(skala, detal)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; L = nt.links.new
    b.inputs['Base Color'].default_value = (*lin(col), 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .06
    if emit: b.inputs['Emission Color'].default_value = (*lin(col), 1); b.inputs['Emission Strength'].default_value = emit
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (1, .55, .3); b.inputs['Subsurface Scale'].default_value = .35
    if bump or ramp:
        tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch; L(tc.outputs['Object'], mp.inputs[0])
    if ramp:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value, n.inputs['Detail'].default_value = noise; L(mp.outputs[0], n.inputs['Vector'])
        cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements
        while len(e) < len(ramp): e.new(.5)
        for i, (q, h) in enumerate(ramp): e[i].position = q; e[i].color = (*lin(h), 1)
        L(n.outputs['Fac'], cr.inputs[0]); L(cr.outputs[0], b.inputs['Base Color'])
        if rough_var:
            mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value = rough - rough_var; mr.inputs[4].default_value = rough + rough_var; L(n.outputs['Fac'], mr.inputs[0]); L(mr.outputs[0], b.inputs['Roughness'])
    if bump:
        n2 = nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = bump[0]; n2.inputs['Detail'].default_value = 8; L(mp.outputs[0], n2.inputs['Vector'])
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump[1]; bp.inputs['Distance'].default_value = .1; L(n2.outputs['Fac'], bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal'])
    return m

def emis(name, col, strength=1., raw=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*(raw or lin(col)), 1); e.inputs[1].default_value = strength; nt.links.new(e.outputs[0], o.inputs[0])
    return m, e.inputs[1]

def link(o, mt=None, parent=None, loc=None, rot=None):
    if o.name not in bpy.context.scene.collection.all_objects: bpy.context.scene.collection.objects.link(o)
    if mt: o.data.materials.append(mt)
    if parent: o.parent = parent
    if loc: o.location = loc
    if rot: o.rotation_euler = [math.radians(v) for v in rot]
    return o

def obj(name, bm, mt=None, smooth=False, **k):
    me = bpy.data.meshes.new(name); bm.normal_update(); bm.to_mesh(me); bm.free()
    if smooth: me.shade_smooth()
    return link(bpy.data.objects.new(name, me), mt, **k)

def bevel(o, w, seg=3):
    m = o.modifiers.new('bv', 'BEVEL'); m.width = w; m.segments = seg; m.limit_method = 'ANGLE'; m.harden_normals = True; o.data.shade_smooth(); return o

def cube(name, size, mt, bev=.04, **k):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=size, verts=bm.verts); o = obj(name, bm, mt, **k)
    return bevel(o, bev) if bev else o

def cyl(name, r, h, mt, bev=.04, r2=None, seg=64, **k):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h); o = obj(name, bm, mt, **k)
    return bevel(o, bev) if bev else o

def ball(name, r, mt, seg=48, **k):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r); return obj(name, bm, mt, smooth=True, **k)

def lathe(name, prof, mt, seg=96, **k):
    """Obrót profilu [(r,z)...] wokół z."""
    bm = bmesh.new(); vs = [[bm.verts.new((r * math.cos(a), r * math.sin(a), z)) for r, z in prof] for a in (2 * math.pi * i / seg for i in range(seg))]
    for i in range(seg):
        for j in range(len(prof) - 1): bm.faces.new((vs[i][j], vs[(i + 1) % seg][j], vs[(i + 1) % seg][j + 1], vs[i][j + 1]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return obj(name, bm, mt, smooth=True, **k)

def rrect(w, h, r, n=10):
    return [(sx * (w / 2 - r) + r * math.cos(a), sy * (h / 2 - r) + r * math.sin(a)) for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for a in (math.radians(a0 + 90 * i / n) for i in range(n + 1))]

def slab(name, w, h, r, d, mt, bev=.1, **k):
    """Zaokrąglona płytka w płaszczyźnie xy, od z=0 do z=-d (przód w stronę +z)."""
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, y, 0)) for x, y in rrect(w, h, r)])
    g = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, 0, -d), verts=[v for v in g['geom'] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = obj(name, bm, mt, **k); return bevel(o, bev) if bev else o

def squeeze_key(o, dx):
    """Klucz kształtu zwężający płytkę o dx z każdej strony bez deformacji narożników."""
    o.shape_key_add(name='b'); kb = o.shape_key_add(name='sq')
    for v, q in zip(o.data.vertices, kb.data): q.co = (v.co.x - math.copysign(dx, v.co.x), v.co.y, v.co.z)
    return kb

def neutral_fix(nt, col):
    """Odwrotność przyciemnienia cieni w Khronos PBR Neutral: dodaje (x-m), gdzie m = min(rgb)."""
    N = nt.nodes.new; L = nt.links.new
    def M(op, a, b=None):
        n = N('ShaderNodeMath'); n.operation = op
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L(v, n.inputs[i])
        return n.outputs[0]
    sp = N('ShaderNodeSeparateColor'); L(col, sp.inputs[0]); m = M('MINIMUM', M('MINIMUM', sp.outputs[0], sp.outputs[1]), sp.outputs[2])
    low = M('SUBTRACT', M('SQRT', M('DIVIDE', m, 6.25)), m); add = M('MINIMUM', low, .04); add = M('ADD', M('MULTIPLY', add, M('LESS_THAN', m, .04)), M('MULTIPLY', .04, M('GREATER_THAN', m, .04)))
    v = N('ShaderNodeVectorMath'); L(col, v.inputs[0]); L(add, v.inputs[1]); return v.outputs[0]
def fixcol(h):
    c = lin(h); m = min(c); x = math.sqrt(m / 6.25) if m < .04 else m + .04; return tuple(v + x - m for v in c)

def screen_mat(name, folder, f0, f1, wcm, hcm, strength=1., gloss=True):
    """Ekran: sekwencja PNG f0..f1 na współrzędnych obiektu; zwraca (mat, gniazdo szerokości, gniazdo siły)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new
    im = bpy.data.images.load(f'{folder}/{f0:04d}.png'); im.source = 'SEQUENCE'; im.colorspace_settings.name = 'sRGB'
    tx = N('ShaderNodeTexImage'); tx.image = im; tx.extension = 'EXTEND'; u = tx.image_user; u.frame_start = f0; u.frame_duration = f1 - f0 + 1; u.frame_offset = f0 - 1; u.use_auto_refresh = True
    tc = N('ShaderNodeTexCoord'); sx = N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'], sx.inputs[0])
    dv = N('ShaderNodeMath'); dv.operation = 'DIVIDE'; dv.inputs[1].default_value = wcm; L(sx.outputs[0], dv.inputs[0])
    dh = N('ShaderNodeMath'); dh.operation = 'DIVIDE'; dh.inputs[1].default_value = hcm; L(sx.outputs[1], dh.inputs[0])
    cb = N('ShaderNodeCombineXYZ'); L(dv.outputs[0], cb.inputs[0]); L(dh.outputs[0], cb.inputs[1])
    ad = N('ShaderNodeVectorMath'); ad.inputs[1].default_value = (.5, .5, 0); L(cb.outputs[0], ad.inputs[0]); L(ad.outputs[0], tx.inputs[0])
    em = N('ShaderNodeEmission'); em.inputs[1].default_value = strength; L(neutral_fix(nt, tx.outputs[0]), em.inputs[0]); out = N('ShaderNodeOutputMaterial'); last = em
    if gloss:
        gl = N('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .08; fr = N('ShaderNodeFresnel'); fr.inputs[0].default_value = 1.3
        ms = N('ShaderNodeMixShader'); L(fr.outputs[0], ms.inputs[0]); L(em.outputs[0], ms.inputs[1]); L(gl.outputs[0], ms.inputs[2]); last = ms
    L(last.outputs[0], out.inputs[0]); return m, dv.inputs[1], em.inputs[1]

W0, H0 = 6.75, 6.75 * 936 / 432                                            # ekran telefonu w cm
def phone(name, smat, body, glass, parent=None):
    root = bpy.data.objects.new(name, None); link(root, parent=parent)
    b = slab(name + '_b', W0 + .56, H0 + .56, 1.0, .82, body, .14, parent=root)
    g = slab(name + '_g', W0 + .3, H0 + .3, .88, .05, glass, .02, parent=root, loc=(0, 0, .02))
    s = slab(name + '_s', W0, H0, .74, .005, smat, 0, parent=root, loc=(0, 0, .03))
    k = [slab(name + f'_k{i}', .16, l, .07, .34, body, .03, parent=root, loc=(W0 / 2 + .3, y, -.24)) for i, (y, l) in enumerate(((3.4, 1.7), (1.2, 1.1)))]
    return root, b, g, s, k

def text(body, size, mt, font=F700, ext=.01, bev=0., align='CENTER', **k):
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = body; cu.size = size; cu.font = bpy.data.fonts.load(font, check_existing=True); cu.align_x = align; cu.align_y = 'CENTER'; cu.extrude = ext; cu.bevel_depth = bev
    return link(bpy.data.objects.new('t_' + body, cu), mt, **k)

def tube(name, pts, r, mt, cyc=False, smooth=True, **k):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 6; cu.resolution_u = 16
    sp = cu.splines.new('BEZIER' if smooth else 'POLY')
    if smooth:
        sp.bezier_points.add(len(pts) - 1)
        for q, c in zip(sp.bezier_points, pts): q.co = c; q.handle_left_type = q.handle_right_type = 'AUTO'
    else:
        sp.points.add(len(pts) - 1)
        for q, c in zip(sp.points, pts): q.co = (*c, 1)
    sp.use_cyclic_u = cyc; cu.use_fill_caps = True; return link(bpy.data.objects.new(name, cu), mt, **k)

def area(name, loc, tgt, size, power, col=(1, 1, 1), spread=180, sy=None, cam=False):
    """power = pożądane natężenie przy celu (≈1 daje jasną biel), niezależnie od odległości."""
    L = bpy.data.lights.new(name, 'AREA'); d = (Vector(tgt) - Vector(loc)).length; L.energy = power * math.pi * d * d * 1.0; L.size = size; L.color = col; L.spread = math.radians(spread)
    if sy: L.shape = 'RECTANGLE'; L.size_y = sy
    o = link(bpy.data.objects.new(name, L), loc=loc); o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = cam; return o

def world(col, k, hdri=None, rot=0.):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes['Background']; bg.inputs[0].default_value = (*lin(col), 1); bg.inputs[1].default_value = k
    if hdri:
        e = nt.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(hdri); m = nt.nodes.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value[2] = math.radians(rot); c = nt.nodes.new('ShaderNodeTexCoord')
        nt.links.new(c.outputs['Generated'], m.inputs[0]); nt.links.new(m.outputs[0], e.inputs[0]); nt.links.new(e.outputs[0], bg.inputs[0])
    return bg.inputs[1]

def anim(target, attr, fn, idx=-1, t0=0., t1=None):
    """Klucz w każdej klatce: wartość to funkcja czasu t."""
    sc = bpy.context.scene; a = round(t0 * FPS) + 1; b = sc.frame_end + 1 if t1 is None else round(t1 * FPS) + 1; last = None
    for f in range(a, b + 1):
        v = fn((f - 1) / FPS); 
        if v == last and f != b: continue
        if last is not None and f > a + 1: setkey(target, attr, last, idx, f - 1)
        setkey(target, attr, v, idx, f); last = v
def setkey(o, attr, v, idx, f):
    if idx >= 0: getattr(o, attr)[idx] = v
    else: setattr(o, attr, v)
    o.keyframe_insert(attr, index=idx, frame=f)

def hide(o, fn):
    """Widoczność obiektu wraz z dziećmi: fn(t)->bool widoczny."""
    for q in [o, *o.children_recursive]:
        for a in ('hide_render', 'hide_viewport'): anim(q, a, lambda t: not fn(t))

def camera(pose, lens=50, blades=0):
    """pose(t) → (cel, az°, el°, odległość, promień przysłony cm, odległość ostrości lub None)."""
    cd = bpy.data.cameras.new('cam'); cd.lens = lens; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36; cd.clip_start = .05; cd.clip_end = 2000; cd.dof.use_dof = True; cd.dof.aperture_blades = blades
    o = link(bpy.data.objects.new('cam', cd)); sc = bpy.context.scene; sc.camera = o; o.rotation_mode = 'QUATERNION'; prev = None
    for f in range(0, sc.frame_end + 2):
        tg, az, el, d, ap, fd = pose((f - 1) / FPS); a, e = math.radians(az), math.radians(el)
        back = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))); o.location = Vector(tg) + back * d
        q = (-back).to_track_quat('-Z', 'Y'); q = -q if prev and q.dot(prev) < 0 else q; prev = q.copy(); o.rotation_quaternion = q
        cd.dof.focus_distance = fd or d; cd.dof.aperture_fstop = lens / 1000 / (2 * max(ap, 1e-4))
        for x, y in ((o, 'location'), (o, 'rotation_quaternion'), (cd.dof, 'focus_distance'), (cd.dof, 'aperture_fstop')): x.keyframe_insert(y, frame=f)
    return o

def cut_keys(o, cuts):
    """Na cięciach ukrytych w jednolitym kadrze: interpolacja CONSTANT, żeby rozmycie ruchu nie przeciągało kamery."""
    from bpy_extras import anim_utils
    for idb in (o, o.data):
        ad = idb.animation_data
        for fc in anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot).fcurves:
            for k in fc.keyframe_points: k.interpolation = 'CONSTANT' if any(abs(k.co[0] - (c - 1)) < .1 for c in cuts) else 'LINEAR'

def track(segs, t):
    """segs[0] = poza startowa, dalej (t0, t1, poza). Poza: (x,y,z,az,el,d,ap). Suma smootherstepów, odległość w log → naturalny zoom."""
    q = lambda P: [*P[:5], math.log(P[5]), math.log(P[6])]
    v = q(segs[0]); prev = v[:]
    for a, b, P in segs[1:]:
        k = ss((t - a) / (b - a)); n = q(P); v = [x + (y - z) * k for x, y, z in zip(v, n, prev)]; prev = n
    return Vector(v[:3]), v[3], v[4], math.exp(v[5]), math.exp(v[6])

HOOK = None
def run(name):
    """blender -b -P x.py -- <katalog> [lista klatek | a-b]"""
    a = sys.argv[sys.argv.index('--') + 1:]; sc = bpy.context.scene; out = os.path.abspath(a[0]); os.makedirs(out, exist_ok=True)
    if os.environ.get('SAVE'): bpy.ops.wm.save_as_mainfile(filepath=os.environ['SAVE'], compress=True); print('saved'); return
    if len(a) > 1 and '-' in a[1]: x, y = a[1].split('-'); fr = range(int(x), int(y) + 1)
    elif len(a) > 1: fr = [int(round(float(x) * FPS)) + 1 for x in a[1].split(',')]
    else: fr = range(sc.frame_start, sc.frame_end + 1)
    for f in fr:
        path = f'{out}/{f:04d}.png'
        if len(a) > 1 and '-' not in a[1] or not os.path.exists(path):
            if HOOK: HOOK((f - 1) / FPS)
            sc.frame_set(f); sc.render.filepath = path; bpy.ops.render.render(write_still=True)
    print('RENDER OK', len(fr))
