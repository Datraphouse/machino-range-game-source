# R.D.U DRONE -- first enemy. Original procedural build from the user's concept sheets (refs/rdu/turnaround.jpg, hero.jpg).
# Body = rigid hard-surface plates on bone 'Body'; 6 segmented tentacles, each a 14-18 bone chain driven by runtime physics in three.js.
# Run: blender -b --python build_rdu.py -- [render] [export]
import os, math
_dir = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(_dir, 'build_gun.py'), encoding='utf8').read()
exec(compile(_src[:_src.index('# --- custom shader zones')], 'gun_head', 'exec'))
import bpy, bmesh
from mathutils import Vector, Matrix
from math import sin, cos, pi, radians

# front-view tracing: px (turnaround.jpg FRONT panel) -> mm. X right, Z up, -Y = towards the viewer (front)
CX, CY, S = 288.0, 360.0, 2.4
def F(px, py): return ((px - CX) * S, (CY - py) * S)
def FF(pts): return [F(*p) for p in pts]
def mirx(pts): return [(-x, z) for x, z in pts]
def fprism(name, pts, y0, y1): return _flat_prism(name, pts, 'Y', y0, y1)

M = {}
def materials():
    M['olive'] = worn('rdu_olive', '#7b6f46', '#655b38', metal=0.35, rough=0.52, wear='#a7a49c', edge=1.5, patch=0.5, scratch=1.0, dirt=0.8, pits=0.35, gouge=0.35, seed=3)
    M['olive2'] = worn('rdu_olive_dark', '#5a5134', '#4a4229', metal=0.3, rough=0.6, wear='#8f8c85', edge=1.0, patch=0.4, scratch=0.6, dirt=1.0, seed=7)
    M['grey'] = worn('rdu_grey', '#6c6f72', '#55585b', metal=0.9, rough=0.36, wear='#b9bbbd', edge=1.4, scratch=1.0, dirt=0.6, pits=0.2, seed=11)
    M['dark'] = worn('rdu_dark', '#26282b', '#1c1e20', metal=0.75, rough=0.45, wear='#7d8084', edge=1.0, scratch=0.6, dirt=0.5, seed=13)
    M['cable'] = worn('rdu_cable', '#2e3033', '#232528', metal=0.6, rough=0.42, wear='#8a8d90', edge=1.6, scratch=0.8, dirt=0.7, seed=17)
    M['wire'] = worn('rdu_wire', '#8a1a14', '#6d140f', metal=0.1, rough=0.32, wear='#b0423a', edge=0.6, scratch=0.3, dirt=0.4, seed=19)
    M['copper'] = worn('rdu_copper', '#9a5a32', '#7d4628', metal=1.0, rough=0.35, wear='#d39a6c', edge=1.0, scratch=0.5, dirt=0.5, seed=23)
    M['red'] = simple('rdu_red_glow', '#ff2a12', emit='#ff2a12')

def bake_rdu(groups, res):
    import numpy as np
    scene.render.engine = 'CYCLES'
    try:
        prefs = bpy.context.preferences.addons['cycles'].preferences; prefs.compute_device_type = 'OPTIX'; prefs.get_devices()
        for d in prefs.devices: d.use = d.type in ('OPTIX', 'CUDA')
        scene.cycles.device = 'GPU'
    except Exception as e: log('gpu', e)
    scene.cycles.use_denoising = False; scene.render.bake.margin = 8; scene.render.bake.use_clear = False
    if scene.world is None: scene.world = bpy.data.worlds.new('w')
    scene.world.light_settings.distance = 40.0
    tex = os.path.join(ROOT, 'game', 'assets_enemy'); os.makedirs(tex, exist_ok=True)
    emis = {}
    for name, b in BAKE.items():
        emis[name] = bpy.data.materials[name].node_tree.nodes.new('ShaderNodeEmission')
    def wire(mode):
        for name, b in BAKE.items():
            t = bpy.data.materials[name].node_tree
            if mode in ('color', 'metal', 'rough'):
                t.links.new(b[mode], emis[name].inputs[0]); t.links.new(emis[name].outputs[0], b['out'].inputs[0])
            else: t.links.new(b['bsdf'].outputs[0], b['out'].inputs[0])
    for g, objs in groups.items():
        r = res[g]
        for o in objs:
            if not o.data.uv_layers: o.data.uv_layers.new(name='UVMap')
        bpy.ops.object.select_all(action='DESELECT')
        for o in objs: o.select_set(True)
        bpy.context.view_layer.objects.active = objs[0]
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
        bpy.ops.uv.smart_project(angle_limit=radians(62), island_margin=0.002, area_weight=0.0)
        try: bpy.ops.uv.pack_islands(margin=0.003, rotate=True)
        except Exception as e: log('pack', e)
        bpy.ops.object.mode_set(mode='OBJECT')
        imgs = {}
        for k in ('color', 'rough', 'metal', 'normal', 'ao'):
            im = bpy.data.images.new(g + '_' + k, r, r, alpha=False)
            im.colorspace_settings.name = 'sRGB' if k == 'color' else 'Non-Color'
            im.generated_color = {'normal': (0.5, 0.5, 1, 1), 'ao': (1, 1, 1, 1)}.get(k, (0.3, 0.3, 0.3, 1)); imgs[k] = im
        mats = {s.material for o in objs for s in o.material_slots if s.material}
        tn = {}
        for m in mats:
            n = m.node_tree.nodes.new('ShaderNodeTexImage'); tn[m] = n; m.node_tree.nodes.active = n
        def target(k):
            for m in mats: tn[m].image = imgs[k]; m.node_tree.nodes.active = tn[m]
        for k in ('color', 'rough', 'metal'):
            wire(k); target(k); scene.cycles.samples = 6; bpy.ops.object.bake(type='EMIT'); log('baked', g, k)
        wire('bsdf'); target('normal'); bpy.ops.object.bake(type='NORMAL'); log('baked', g, 'normal')
        target('ao'); scene.cycles.samples = 32; bpy.ops.object.bake(type='AO'); log('baked', g, 'ao')
        for m in mats: m.node_tree.nodes.remove(tn[m])
        def px(k):
            a = np.empty(r * r * 4, dtype=np.float32); imgs[k].pixels.foreach_get(a); return a.reshape(r, r, 4)
        col = px('color'); orm = px('ao').copy(); orm[..., 1] = px('rough')[..., 0]; orm[..., 2] = px('metal')[..., 0]; orm[..., 3] = 1
        glow = np.zeros_like(col); mask = (col[..., 0] > 0.85) & (col[..., 1] < 0.45) & (col[..., 2] < 0.4)
        glow[mask, 0] = 1.0; glow[mask, 1] = 0.03; glow[mask, 2] = 0.01; glow[..., 3] = 1
        for k, arr in (('orm', orm), ('emit', glow)):
            im = bpy.data.images.new(g + '_' + k, r, r, alpha=False); im.colorspace_settings.name = 'Non-Color' if k == 'orm' else 'sRGB'
            im.pixels.foreach_set(arr.ravel()); imgs[k] = im
        for k in ('color', 'normal', 'orm', 'emit'):
            imgs[k].filepath_raw = os.path.join(tex, 'rdu_%s_%s.png' % (g, k)); imgs[k].file_format = 'PNG'; imgs[k].save()
        am = atlas_mat(g, imgs)
        for o in objs:
            o.data.materials.clear(); o.data.materials.append(am)
            o.data.polygons.foreach_set('material_index', [0] * len(o.data.polygons))

def atlas_mat(g, imgs):
    m = bpy.data.materials.new('RDU_' + g); m.use_nodes = True; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    def tx(k):
        n = nt.nodes.new('ShaderNodeTexImage'); n.image = imgs[k]; return n
    c = tx('color'); nt.links.new(c.outputs[0], b.inputs['Base Color'])
    o = tx('orm'); sp = nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(o.outputs[0], sp.inputs[0])
    nt.links.new(sp.outputs[1], b.inputs['Roughness']); nt.links.new(sp.outputs[2], b.inputs['Metallic'])
    nm = tx('normal'); nmap = nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(nm.outputs[0], nmap.inputs['Color']); nt.links.new(nmap.outputs[0], b.inputs['Normal'])
    e = tx('emit'); nt.links.new(e.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 4.0
    return m

def tilt_x(ob, deg, pivot):
    """rotate an object's verts about the X axis through pivot (y, z)"""
    a = radians(deg); c, s = cos(a), sin(a)
    for v in ob.data.vertices:
        y, z = v.co.y - pivot[0], v.co.z - pivot[1]
        v.co.y, v.co.z = pivot[0] + y * c - z * s, pivot[1] + y * s + z * c
    return ob

def plate(name, pts, y0, y1, m, ch=8, bev=2.0):
    return mat(bevel(fprism(name, chamfer_poly(pts, ch) if ch else pts, y0, y1), bev, 2), m)

def accents(pts_pairs, y0, y1):
    """red emissive slivers along plate edges"""
    out = []
    for (a, b) in pts_pairs:
        ax, az = a; bx, bz = b; dx, dz = bx - ax, bz - az; L = math.hypot(dx, dz); nx, nz = -dz / L * 4, dx / L * 4
        q = [(ax, az), (bx, bz), (bx + nx, bz + nz), (ax + nx, az + nz)]
        out.append(mat(fprism('acc', q, y0, y1), M['red']))
    return out

def circuit(pts, y, m, w=3.0):
    """raised circuit-trace strips (the engraved pattern on the plates)"""
    out = []
    for a, b in zip(pts, pts[1:]):
        ax, az = a; bx, bz = b; dx, dz = bx - ax, bz - az; L = max(math.hypot(dx, dz), 1e-6); nx, nz = -dz / L * w / 2, dx / L * w / 2
        q = [(ax + nx, az + nz), (bx + nx, bz + nz), (bx - nx, bz - nz), (ax - nx, az - nz)]
        out.append(mat(fprism('tr', q, y - 1.2, y), m))
    return out

def build_crest():
    O = FF([(288, 42), (372, 155), (388, 190), (372, 272), (330, 298), (246, 298), (204, 272), (188, 190), (204, 155)])
    I = FF([(288, 70), (352, 160), (362, 196), (346, 258), (288, 280), (230, 258), (214, 196), (224, 160)])
    parts = [plate('crest', O, -10, 28, M['olive'], ch=10)]
    # central ridge: two sloped faces meeting on the centre line (raised pyramid like the ref)
    for sgn in (1, -1):
        rid = [F(288, 70), F(288, 282), (sgn * 70 * S / 2.4 * 0 + sgn * F(340, 0)[0] * 0.55, F(0, 240)[1]), (sgn * F(330, 0)[0] * 0.5, F(0, 170)[1])]
        parts.append(plate('ridge', rid, -30, -10, M['olive'], ch=0, bev=1.5))
    parts.append(plate('inner', I, -16, -9, M['olive2'], ch=6, bev=1.0))
    parts += accents([(F(205, 160), F(222, 196)), (F(371, 160), F(354, 196))], -14, 6)
    for sgn in (1, -1):
        tr = [F(250 if sgn < 0 else 326, 180), F(250 if sgn < 0 else 326, 220), F(232 if sgn < 0 else 344, 236), F(232 if sgn < 0 else 344, 258)]
        parts += circuit(tr, -16.5, M['dark'])
        parts.append(plate('slot', [F(232 if sgn < 0 else 318, 206), F(258 if sgn < 0 else 344, 206), F(258 if sgn < 0 else 344, 214), F(232 if sgn < 0 else 318, 214)], -18, -14, M['dark'], ch=0, bev=0.5))
    c = join('Crest', parts)
    return tilt_x(c, -30, (0, F(0, 298)[1]))          # crest leans forward over the eye (side view)

def build_mask():
    O = FF([(206, 272), (370, 272), (352, 318), (336, 398), (288, 428), (240, 398), (224, 318)])
    parts = [plate('mask', O, -55, 40, M['grey'], ch=10, bev=3.0)]
    parts.append(plate('chin', FF([(272, 410), (304, 410), (296, 446), (280, 446)]), -60, -20, M['grey'], ch=3))
    # back drum + turbine ring (BACK view)
    cz = F(0, 352)[1]
    parts.append(mat(bevel(cyl('drum', (0, cz), 95, 30, 85, 'Y', 40), 4, 2), M['grey']))
    parts.append(mat(cyl('ring', (0, cz), 70, 84, 92, 'Y', 40), M['dark']))
    for i in range(16):
        a = 2 * pi * i / 16
        parts.append(mat(bevel(box('fin', -3, 3, 88, 94, 0, 0), 0, 1) if False else
                     mat(fprism('fin', [(30 * cos(a) - 3 * sin(a), cz + 30 * sin(a) + 3 * cos(a)), (66 * cos(a) - 3 * sin(a), cz + 66 * sin(a) + 3 * cos(a)),
                                        (66 * cos(a) + 3 * sin(a), cz + 66 * sin(a) - 3 * cos(a)), (30 * cos(a) + 3 * sin(a), cz + 30 * sin(a) - 3 * cos(a))], 86, 94), M['grey']), M['grey']))
    parts.append(mat(cyl('hub', (0, cz), 26, 86, 98, 'Y', 24), M['dark']))
    return join('Mask', parts)

def build_eye():
    cz = F(0, 352)[1]
    parts = [mat(bevel(cyl('eyeh', (0, cz), 62, -80, -40, 'Y', 40), 3, 2), M['dark']),
             mat(cyl('eyer', (0, cz), 48, -84, -78, 'Y', 40), M['grey']),
             mat(cyl('Eye', (0, cz), 40, -86, -82, 'Y', 40), M['red']),
             mat(cyl('eyec', (0, cz), 14, -89, -85, 'Y', 24), M['red'])]
    for (px, py, r) in ((288, 306, 11), (252, 336, 9), (324, 336, 9), (258, 386, 8), (318, 386, 8)):
        x, z = F(px, py)
        parts.append(mat(cyl('pe', (x, z), r + 6, -64, -46, 'Y', 24), M['dark']))
        parts.append(mat(cyl('pl', (x, z), r, -67, -62, 'Y', 24), M['red']))
    parts.append(plate('beak', FF([(282, 398), (294, 398), (292, 440), (284, 440)]), -78, -50, M['grey'], ch=2, bev=1.0))
    return join('Eye', parts)

WING = [(258, 330), (150, 342), (110, 352), (98, 392), (42, 502), (150, 470), (204, 452), (234, 520), (268, 430)]
WIN = [(246, 344), (160, 352), (122, 362), (114, 394), (78, 470), (156, 448), (210, 438), (234, 486), (256, 424)]
def build_wing(sgn):
    o = FF(WING); i = FF(WIN)
    if sgn > 0: o, i = mirx(o), mirx(i)
    parts = [plate('wing', o, -12, 22, M['olive'], ch=9, bev=2.5), plate('win', i, -18, -11, M['olive2'], ch=6, bev=1.0)]
    q = FF([(150, 380), (210, 372), (238, 400), (232, 420), (160, 430)])
    if sgn > 0: q = mirx(q)
    parts.append(plate('wp', q, -22, -17, M['olive'], ch=5, bev=0.8))
    tr = FF([(130, 410), (170, 402), (196, 418), (236, 412)]); tr2 = FF([(110, 452), (150, 440), (190, 446)])
    if sgn > 0: tr, tr2 = mirx(tr), mirx(tr2)
    parts += circuit(tr, -18.5, M['dark']) + circuit(tr2, -11.5, M['dark'])
    ed = [(F(100, 395), F(108, 360)), (F(168, 470), F(204, 455)), (F(226, 500), F(234, 520))]
    if sgn > 0: ed = [((-a[0], a[1]), (-b[0], b[1])) for a, b in ed]
    parts += accents(ed, -16, 24)
    # back: pistons and frame (BACK view)
    for (a, b) in (((250, 360), (120, 380)), ((256, 400), (150, 450)), ((262, 420), (226, 500))):
        A = Vector((F(*a)[0] * (-1 if sgn > 0 else 1), 24, F(*a)[1])); B = Vector((F(*b)[0] * (-1 if sgn > 0 else 1), 24, F(*b)[1]))
        d = B - A; L = d.length; ang = math.atan2(d.z, d.x)
        for (r0, t0, t1, m) in ((9, 0.0, 0.55, M['grey']), (6, 0.5, 1.0, M['dark'])):
            pc = cyl('pis', (0, 0), r0, 0, 0, 'X', 16) if False else lathe('pis', [(L * t0, 0), (L * t0, r0), (L * t1, r0), (L * t1, 0)], 16)
            for v in pc.data.vertices:
                x, y, z = v.co.x, v.co.y, v.co.z
                v.co.x = A.x + x * cos(ang) - z * sin(ang); v.co.z = A.z + x * sin(ang) + z * cos(ang); v.co.y = A.y + 10 + y
            parts.append(mat(pc, m))
    w = join('Wing_' + ('R' if sgn > 0 else 'L'), parts)
    return tilt_x(w, 32, (0, F(0, 340)[1]))          # wings sweep back and down (side view)

POD = [(222, 300), (354, 300)]
def build_pods():
    parts = []
    for px, py in POD:
        x, z = F(px, py)
        parts.append(mat(bevel(cyl('pod', (x, z), 34, -50, 30, 'Y', 28), 3, 2), M['grey']))
        parts.append(mat(cyl('podc', (x, z), 22, -56, -48, 'Y', 24), M['dark']))
        for k in range(3):
            a = 2 * pi * k / 3 + pi / 2
            bx, bz = x + 13 * cos(a), z + 13 * sin(a)
            parts.append(mat(cyl('bar', (bx, bz), 4.5, -86, -50, 'Y', 12), M['dark']))
            parts.append(mat(cyl('bm', (bx, bz), 6, -90, -84, 'Y', 12), M['copper']))
    # yoke bar joining the pods behind the mask
    parts.append(mat(bevel(box('yoke', F(222, 0)[0], F(354, 0)[0], -10, 20, F(0, 312)[1], F(0, 290)[1]), 3, 2), M['dark']))
    return join('Pods', parts)

# ---------------------------------------------------------------- tentacles (skinned bone chains)
TENT = [  # name, anchor px, direction (x, z), y-lean, segments
    ('TUL', (214, 292), (-0.55, 0.83), 0.25, 14), ('TML', (208, 312), (-0.97, 0.22), 0.3, 14),
    ('TUR', (362, 292), (0.55, 0.83), 0.25, 14), ('TMR', (368, 312), (0.97, 0.22), 0.3, 14),
    ('TBL', (276, 424), (-0.12, -1.0), 0.15, 18), ('TBR', (300, 424), (0.12, -1.0), 0.15, 18)]
SEG = 40.0

def chain_points(t):
    """rest pose: a gentle S-wave in the tentacle's plane (the concept's wavy cables)"""
    name, a, d, lean, n = t
    A = Vector((F(*a)[0], 30.0, F(*a)[1])); D = Vector((d[0], lean, d[1])).normalized()
    side = D.cross(Vector((0, 1, 0))).normalized()
    pts = [A.copy()]; dirv = D.copy()
    for i in range(n):
        ang = 0.38 * sin(i * 0.7 + (0.0 if d[0] < 0 else 1.6))
        dv = (D * cos(ang) + side * sin(ang)).normalized()
        pts.append(pts[-1] + dv * SEG)
    return pts

def tentacle_mesh(t, arm_name):
    name, a, d, lean, n = t
    pts = chain_points(t)
    def pos(u):
        i = max(0, min(n - 1, int(math.floor(u)))); f = u - i; return pts[i].lerp(pts[i + 1], f)
    def tan(u):
        i = max(0, min(n - 1, int(math.floor(u)))); return (pts[i + 1] - pts[i]).normalized()
    def frame(u):
        T = tan(u); up = Vector((0, 1, 0)) if abs(T.y) < 0.9 else Vector((1, 0, 0))
        a1 = (up - T * up.dot(T)).normalized(); return T, a1, T.cross(a1)
    bm = bmesh.new(); W = []        # per-vertex [(bone index, weight)]
    def ring(c, r, k=8, rot=0.0, u=0.0):
        T, N1, N2 = frame(u)
        return [c + r * (cos(2 * pi * j / k + rot) * N1 + sin(2 * pi * j / k + rot) * N2) for j in range(k)]
    def addtube(rings, wfun):
        vs = []
        for ri, rg in enumerate(rings):
            row = [bm.verts.new(p) for p in rg]; vs.append(row); W.extend([wfun(ri)] * len(row))
        for r0, r1 in zip(vs, vs[1:]):
            k = len(r0)
            for j in range(k): bm.faces.new((r0[j], r0[(j + 1) % k], r1[(j + 1) % k], r1[j]))
        for row, flip in ((vs[0], True), (vs[-1], False)):
            f = bm.faces.new(row[::-1] if flip else row)
    taper = lambda i: 1.0 - 0.45 * i / n
    # vertebrae: rigid octagonal rings, one per bone
    for i in range(n):
        D = tan(i + 0.5); c0 = pts[i] + D * 3; c1 = pts[i] + D * (SEG - 5); r = 26 * taper(i); u = i + 0.5
        rings = [ring(c0, r * 0.8, 8, pi / 8, u), ring(c0 + D * 5, r, 8, pi / 8, u), ring(c1 - D * 5, r, 8, pi / 8, u), ring(c1, r * 0.8, 8, pi / 8, u)]
        addtube(rings, lambda ri, i=i: [(i, 1.0)])
    # inner core tube: blended along the chain
    K = n * 4; core = []
    for s in range(K + 1):
        u = s / K * n; c = pos(min(u, n - 1e-4))
        core.append(ring(c, 13 * taper(min(u, n - 1e-3)), 10, 0.0, min(u, n - 1e-4)))
    def wcore(ri):
        u = ri / K * n - 0.5; i0 = max(0, min(n - 1, int(math.floor(u)))); f = min(max(u - i0, 0), 1)
        i1 = min(n - 1, i0 + 1); return [(i0, 1 - f), (i1, f)] if i1 != i0 else [(i0, 1.0)]
    addtube(core, wcore)
    # two red wires spiralling round the cable
    for ph in (0.0, pi):
        rings = []; K2 = n * 6
        for s in range(K2 + 1):
            u = min(s / K2 * n, n - 1e-4); c = pos(u); ang = ph + u * 1.1; T, N1, N2 = frame(u)
            rr = 30 * taper(min(u, n - 1e-3)); cc = c + rr * (cos(ang) * N1 + sin(ang) * N2)
            rings.append([cc + 3.4 * (cos(2 * pi * j / 6) * N1 + sin(2 * pi * j / 6) * N2) for j in range(6)])
        def ww(ri, K2=K2):
            u = ri / K2 * n - 0.5; i0 = max(0, min(n - 1, int(math.floor(u)))); f = min(max(u - i0, 0), 1); i1 = min(n - 1, i0 + 1)
            return [(i0, 1 - f), (i1, f)] if i1 != i0 else [(i0, 1.0)]
        nv0 = len(W); addtube(rings, ww)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); COL.objects.link(ob)
    # materials: vertebrae cable, core dark, wires red (by vertex ranges -> polygon material index)
    ob.data.materials.append(M['cable']); ob.data.materials.append(M['dark']); ob.data.materials.append(M['wire'])
    nvert = n * 4 * 8; ncore = (K + 1) * 10
    for p in ob.data.polygons:
        v = p.vertices[0]; p.material_index = 0 if v < nvert else (1 if v < nvert + ncore else 2)
    groups = [ob.vertex_groups.new(name='%s_%02d' % (name, i)) for i in range(n)]
    for vi, ws in enumerate(W):
        for bi, w in ws:
            if w > 0: groups[bi].add([vi], w, 'REPLACE')
    for p in ob.data.polygons: p.use_smooth = True
    return ob

def build_rig(body_objs):
    arm = bpy.data.armatures.new('RDU_Rig'); ao = bpy.data.objects.new('RDU', arm); COL.objects.link(ao)
    bpy.context.view_layer.objects.active = ao; bpy.ops.object.mode_set(mode='EDIT')
    root = arm.edit_bones.new('Body'); root.head = (0, 0, F(0, 352)[1]); root.tail = (0, 0, F(0, 352)[1] + 120)
    for t in TENT:
        pts = chain_points(t); prev = root
        for i in range(t[4]):
            b = arm.edit_bones.new('%s_%02d' % (t[0], i)); b.head = pts[i]; b.tail = pts[i + 1]; b.parent = prev
            b.use_connect = i > 0; prev = b
    bpy.ops.object.mode_set(mode='OBJECT')
    for ob in body_objs:
        g = ob.vertex_groups.new(name='Body'); g.add(list(range(len(ob.data.vertices))), 1.0, 'REPLACE')
    return ao

def build_all():
    materials()
    body = [build_crest(), build_mask(), build_eye(), build_wing(-1), build_wing(1), build_pods()]
    for o in body: normals(o)
    tents = [tentacle_mesh(t, 'RDU') for t in TENT]
    ao = build_rig(body)
    allm = body + tents
    for ob in allm:
        ob.parent = ao; md = ob.modifiers.new('Armature', 'ARMATURE'); md.object = ao
    if 'bake' in ARGS: bake_rdu({'body': body, 'tent': tents}, {'body': 2048, 'tent': 1024})
    # mm -> m
    ao.scale = (0.001, 0.001, 0.001)
    bpy.context.view_layer.objects.active = ao
    for o in bpy.context.selected_objects: o.select_set(False)
    ao.select_set(True)
    for o in allm: o.select_set(True)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    log('built', len(allm), 'meshes', sum(len(o.data.polygons) for o in allm), 'faces')
    return ao, allm

AO, ALLM = build_all()
REN = os.path.join(ROOT, 'renders', 'rdu'); os.makedirs(REN, exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'rdu.blend'))

def clay(tag, d, ortho=True, scale=1.9):
    sc = bpy.context.scene; sc.render.engine = 'BLENDER_WORKBENCH'
    sh = sc.display.shading; sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'; sh.show_cavity = True; sh.cavity_type = 'BOTH'
    sc.render.resolution_x, sc.render.resolution_y = 1100, 1000
    cd = bpy.data.cameras.new(tag); cam = bpy.data.objects.new(tag, cd); COL.objects.link(cam); sc.camera = cam
    tgt = Vector((0, 0, -0.05)); dv = Vector(d).normalized(); cam.location = tgt + dv * 4
    cam.rotation_euler = (-dv).to_track_quat('-Z', 'Y').to_euler()
    cd.type = 'ORTHO' if ortho else 'PERSP'; cd.ortho_scale = scale; cd.lens = 70
    sc.render.filepath = os.path.join(REN, f'clay_{tag}.png'); bpy.ops.render.render(write_still=True)

if 'render' in ARGS:
    clay('front', (0, -1, 0)); clay('side', (1, 0, 0)); clay('back', (0, 1, 0)); clay('hero', (-0.6, -1, 0.25), False)
if 'export' in ARGS:
    out = os.path.join(ROOT, 'game', 'assets_enemy'); os.makedirs(out, exist_ok=True)
    bpy.ops.object.select_all(action='DESELECT')
    for o in [AO] + ALLM: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=os.path.join(out, 'rdu_drone.glb'), use_selection=True, export_skins=True, export_animations=False, export_apply=False, export_image_format='WEBP', export_image_quality=88)
    log('exported')
