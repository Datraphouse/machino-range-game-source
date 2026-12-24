# SIDEARM.09 -- procedural build: model -> Cycles render -> texture bake -> GLB export
# Run: blender -b --python build_gun.py -- [render] [bake] [quick]
import bpy, bmesh, sys, os, time
from mathutils import Vector
from math import sin, cos, pi, radians

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
T0 = time.time()
def log(*a): print('[%6.1fs]' % (time.time() - T0), *a, flush=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
COL = scene.collection

# ------------------------------------------------------------------ mesh helpers (mm)
def mk(name, bm):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); COL.objects.link(ob)
    return ob

def prism(name, pts, axis, lo, hi):
    """pts 2D. axis 'Y': (x,z)  axis 'X': (y,z)  axis 'Z': (x,y)"""
    pts = [(p[0], p[1]) for p in pts]
    def P(p, d):
        if axis == 'Y': return (p[0], d, p[1])
        if axis == 'X': return (d, p[0], p[1])
        return (p[0], p[1], d)
    bm = bmesh.new()
    a = [bm.verts.new(P(p, lo)) for p in pts]
    b = [bm.verts.new(P(p, hi)) for p in pts]
    bm.faces.new(a); bm.faces.new(b)
    n = len(pts)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((a[i], a[j], b[j], b[i]))
    return mk(name, bm)

ROUND = False                     # (rshell, unused) rounded "real gun" shells instead of flat extrusions
_flat_prism = prism

def _offset(pts, d):
    """inset closed 2D polygon by d (positive = inward)"""
    n = len(pts); area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    s = 1.0 if area > 0 else -1.0; out = []
    for i in range(n):
        a, p, b = pts[i - 1], pts[i], pts[(i + 1) % n]
        def nrm(u, v):
            dx, dz = v[0] - u[0], v[1] - u[1]; L = max((dx * dx + dz * dz) ** 0.5, 1e-9)
            return (-dz / L * s, dx / L * s)
        n1, n2 = nrm(a, p), nrm(p, b)
        mx, mz = n1[0] + n2[0], n1[1] + n2[1]; L = max((mx * mx + mz * mz) ** 0.5, 1e-9)
        mx, mz = mx / L, mz / L
        k = min(1.0 / max(mx * n1[0] + mz * n1[1], 0.35), 2.5)
        out.append((p[0] + mx * d * k, p[1] + mz * d * k))
    return out

def rshell(name, pts, axis, lo, hi, R=None, crown=0.0, K=5):
    """extrusion with quarter-round edges (radius R) on both faces and an optional side crown (outward bulge, mm)"""
    pts = [(p[0], p[1]) for p in pts]
    # drop duplicate points
    q = [pts[0]]
    for p in pts[1:]:
        if abs(p[0] - q[-1][0]) + abs(p[1] - q[-1][1]) > 1e-4: q.append(p)
    if abs(q[0][0] - q[-1][0]) + abs(q[0][1] - q[-1][1]) < 1e-4: q.pop()
    pts = q
    half = (hi - lo) / 2
    if R is None: R = min(0.42 * half, 7.0)
    def P(p, d):
        if axis == 'Y': return (p[0], d, p[1])
        if axis == 'X': return (d, p[0], p[1])
        return (p[0], p[1], d)
    rings = []                                         # (inset, depth)
    for k in range(K, -1, -1): t = (pi / 2) * k / K; rings.append((R * (1 - cos(t)), lo + R * (1 - sin(t))))
    if crown: rings.append((-crown, (lo + hi) / 2))
    for k in range(0, K + 1): t = (pi / 2) * k / K; rings.append((R * (1 - cos(t)), hi - R * (1 - sin(t))))
    bm = bmesh.new(); vr = []
    for (ins, dep) in rings:
        vr.append([bm.verts.new(P(p, dep)) for p in (_offset(pts, ins) if abs(ins) > 1e-6 else pts)])
    n = len(pts)
    c0 = bm.faces.new(list(reversed(vr[0]))); c1 = bm.faces.new(vr[-1])
    for a, b in zip(vr, vr[1:]):
        for i in range(n):
            j = (i + 1) % n; f = bm.faces.new((a[i], a[j], b[j], b[i])); f.smooth = True
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    # hard corners stay sharp
    bm.verts.ensure_lookup_table()
    for e in bm.edges:
        if len(e.link_faces) == 2 and e.calc_face_angle(0) > radians(40): e.smooth = False
    return mk(name, bm)

PANEL_UP = True                   # reference study: side plates read as layers -> 2.6 mm proud, 45 deg chamfered corners
def chamfer_poly(pts, d):
    pts = [(p[0], p[1]) for p in pts]; n = len(pts); out = []
    for i in range(n):
        a, p, b = pts[i - 1], pts[i], pts[(i + 1) % n]
        u = (a[0] - p[0], a[1] - p[1]); v = (b[0] - p[0], b[1] - p[1])
        lu = (u[0] ** 2 + u[1] ** 2) ** 0.5; lv = (v[0] ** 2 + v[1] ** 2) ** 0.5
        if lu < 1e-6 or lv < 1e-6: continue
        cosang = (u[0] * v[0] + u[1] * v[1]) / (lu * lv)
        if cosang > -0.2 and lu > 3 * d and lv > 3 * d:          # corner sharper than ~100 deg -> cut it
            out.append((p[0] + u[0] / lu * d, p[1] + u[1] / lu * d)); out.append((p[0] + v[0] / lv * d, p[1] + v[1] / lv * d))
        else: out.append(p)
    return out

def prism(name, pts, axis, lo, hi):
    if PANEL_UP and axis == 'Y' and name not in ('c', 'cut', 'cc', 'w') and len(pts) >= 4 and (hi - lo) <= 2.6 and (lo > 2 or hi < -2):
        xs = [p[0] for p in pts]; zs = [p[1] for p in pts]
        span = min(max(xs) - min(xs), max(zs) - min(zs))
        if span > 8:
            pts = chamfer_poly(pts, min(4.0, 0.18 * span))
            if lo > 0: hi = lo + 2.6
            else: lo = hi - 2.6
        return _flat_prism(name, pts, axis, lo, hi)
    if ROUND and name not in ('c', 'cut', 'cc', 'w') and axis == 'Y' and (hi - lo) >= 10 and len(pts) >= 4 and lo < 0 < hi:
        return rshell(name, pts, axis, lo, hi)
    return _flat_prism(name, pts, axis, lo, hi)

def box(name, x0, x1, y0, y1, z0, z1):
    return prism(name, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], 'Y', y0, y1)

def circ(cx, cz, r, n=32, a0=0.0):
    return [(cx + r * cos(a0 + 2 * pi * i / n), cz + r * sin(a0 + 2 * pi * i / n)) for i in range(n)]

def cyl(name, c, r, lo, hi, axis='Y', n=32):
    return prism(name, circ(c[0], c[1], r, n), axis, lo, hi)

def stadium(cx, cz, ln, h, n=8):
    r = h / 2; pts = []
    for i in range(n + 1):
        a = -pi / 2 + pi * i / n
        pts.append((cx + ln / 2 - r + r * cos(a), cz + r * sin(a)))
    for i in range(n + 1):
        a = pi / 2 + pi * i / n
        pts.append((cx - ln / 2 + r + r * cos(a), cz + r * sin(a)))
    return pts

def lathe(name, prof, segs=48, c=(0, 0)):
    bm = bmesh.new(); rings = []
    for (x, r) in prof:
        if r <= 1e-6: rings.append([bm.verts.new((x, c[0], c[1]))])
        else: rings.append([bm.verts.new((x, c[0] + r * cos(2 * pi * i / segs), c[1] + r * sin(2 * pi * i / segs))) for i in range(segs)])
    for a, b in zip(rings, rings[1:]):
        if len(a) == 1 and len(b) == 1: continue
        for i in range(segs):
            j = (i + 1) % segs
            if len(a) == 1: bm.faces.new((a[0], b[i], b[j]))
            elif len(b) == 1: bm.faces.new((a[i], a[j], b[0]))
            else: bm.faces.new((a[i], a[j], b[j], b[i]))
    return mk(name, bm)

def smooth(pts, it=2):
    """Chaikin on closed polygon; points with 3rd element truthy stay sharp."""
    pts = [(p[0], p[1], (p[2] if len(p) > 2 else 0)) for p in pts]
    for _ in range(it):
        out = []; n = len(pts)
        for i, p in enumerate(pts):
            if p[2]: out.append(p); continue
            a = pts[i - 1]; b = pts[(i + 1) % n]
            out.append((0.75 * p[0] + 0.25 * a[0], 0.75 * p[1] + 0.25 * a[1], 0))
            out.append((0.75 * p[0] + 0.25 * b[0], 0.75 * p[1] + 0.25 * b[1], 0))
        pts = out
    return [(p[0], p[1]) for p in pts]

def bake_mods(ob):
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    old = ob.data; ob.modifiers.clear(); ob.data = me
    bpy.data.meshes.remove(old); me.name = ob.name

def clean(ob, dist=0.002):
    bm = bmesh.new(); bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=dist)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=dist)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(ob.data); bm.free()

def cut(ob, *cutters, op='DIFFERENCE'):
    for c in cutters:
        bpy.context.view_layer.update()
        before = ob.data.copy(); d0 = max(ob.dimensions)
        m = ob.modifiers.new('b', 'BOOLEAN'); m.operation = op; m.object = c; m.solver = 'EXACT'
        bake_mods(ob)
        bpy.context.view_layer.update()
        if op == 'DIFFERENCE' and (len(ob.data.vertices) == 0 or max(ob.dimensions) < 0.6 * d0):
            for sv in ('MANIFOLD', 'FLOAT'):               # retry with another solver, else skip the cutter
                old = ob.data; ob.data = before.copy(); bpy.data.meshes.remove(old)
                m = ob.modifiers.new('b', 'BOOLEAN'); m.operation = op; m.object = c
                try: m.solver = sv
                except TypeError: continue
                bake_mods(ob); bpy.context.view_layer.update()
                if len(ob.data.vertices) and max(ob.dimensions) >= 0.6 * d0: break
            else:
                old = ob.data; ob.data = before.copy(); bpy.data.meshes.remove(old)
        bpy.data.meshes.remove(before)
        bpy.data.objects.remove(c)
    clean(ob)
    return ob

ROUND_BEVEL = False               # big rounded bevels on main shells so bodies read as volumes, not slabs
def bevel(ob, w, segs=2, ang=30):
    if ROUND_BEVEL:
        bpy.context.view_layer.update()
        ys = [v.co.y for v in ob.data.vertices]
        if ys:
            y0, y1 = min(ys), max(ys); th = y1 - y0
            if th >= 10 and y0 < 0 < y1 and max(ob.dimensions) > 25:
                w = max(w, min(0.33 * th / 2, 6.0)); segs = max(segs, 5)
    m = ob.modifiers.new('bv', 'BEVEL'); m.width = w; m.segments = segs
    m.limit_method = 'ANGLE'; m.angle_limit = radians(ang); m.use_clamp_overlap = True
    bake_mods(ob)
    return ob

def mat(ob, m):
    ob.data.materials.clear(); ob.data.materials.append(m); return ob

def join(name, objs):
    objs = [o for o in objs if o]
    bpy.context.view_layer.update()
    with bpy.context.temp_override(active_object=objs[0], object=objs[0], selected_objects=objs, selected_editable_objects=objs):
        bpy.ops.object.join()
    objs[0].name = name; objs[0].data.name = name
    return objs[0]

def mirror_y(ob):
    me = ob.data.copy(); o2 = bpy.data.objects.new(ob.name + '_m', me); COL.objects.link(o2)
    bm = bmesh.new(); bm.from_mesh(me)
    for v in bm.verts: v.co.y = -v.co.y
    bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    return o2

def normals(ob, ang=38):
    me = ob.data
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    me.set_sharp_from_angle(angle=radians(ang))
    m = ob.modifiers.new('wn', 'WEIGHTED_NORMAL'); m.keep_sharp = True; m.weight = 60
    bake_mods(ob)

def ribbed(name, x0, x1, z0, z1, y0, y1, n, m, vertical=True, rib=0.7):
    parts = [bevel(box(name, x0, x1, y0, y1, z0, z1), 0.35, 1)]
    for i in range(n):
        if vertical:
            cx = x0 + (i + 0.5) * (x1 - x0) / n; w = (x1 - x0) / n * 0.28
            parts.append(box(name + 'r', cx - w, cx + w, y1 - 0.05, y1 + rib, z0 + 0.5, z1 - 0.5))
        else:
            cz = z0 + (i + 0.5) * (z1 - z0) / n; w = (z1 - z0) / n * 0.28
            parts.append(box(name + 'r', x0 + 0.5, x1 - 0.5, y1 - 0.05, y1 + rib, cz - w, cz + w))
    for p in parts: mat(p, m)
    return join(name, parts)

def screw(name, c, r, y0, y1, m, slot=True, n=20):
    s = cyl(name, c, r, y0, y1, 'Y', n)
    if slot:
        yo = y1 if abs(y1) > abs(y0) else y0
        d = 0.5 if yo > 0 else -0.5
        cut(s, box('c', c[0] - r * 0.75, c[0] + r * 0.75, min(yo - d, yo + d), max(yo - d, yo + d), c[1] - 0.28, c[1] + 0.28))
    bevel(s, 0.2, 1)
    return mat(s, m)

# grip coordinate frame: t down the grip axis, s forward
GX, GZ = 30.0, -12.0
SA, CA = 0.3746, 0.9272
def gp(t, s, f=0): return (GX - SA * t + CA * s, GZ - CA * t - SA * s, f)

# ------------------------------------------------------------------ shader helpers
def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c) + (1.0,)

class NT:
    def __init__(s, m):
        s.t = m.node_tree; s.t.nodes.clear()
    def node(s, typ, **kw):
        n = s.t.nodes.new(typ)
        for k, v in kw.items(): setattr(n, k, v)
        return n
    def set(s, sock, v):
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, sock)
        elif isinstance(v, (int, float)) and hasattr(sock.default_value, '__len__'):
            sock.default_value = [v] * (len(sock.default_value) - 1) + [1.0] if len(sock.default_value) == 4 else [v] * 3
        else: sock.default_value = v
    def math(s, op, a, b=None, c=None, clamp=False):
        n = s.node('ShaderNodeMath', operation=op); n.use_clamp = clamp
        s.set(n.inputs[0], a)
        if b is not None: s.set(n.inputs[1], b)
        if c is not None: s.set(n.inputs[2], c)
        return n.outputs[0]
    def add(s, a, b): return s.math('ADD', a, b)
    def sub(s, a, b): return s.math('SUBTRACT', a, b)
    def mul(s, a, b): return s.math('MULTIPLY', a, b)
    def mx(s, a, b): return s.math('MAXIMUM', a, b)
    def sat(s, a): return s.math('ADD', a, 0.0, clamp=True)
    def mixc(s, f, a, b):
        n = s.node('ShaderNodeMix', data_type='RGBA')
        s.set(n.inputs[0], f); s.set(n.inputs[6], a); s.set(n.inputs[7], b); return n.outputs[2]
    def mixf(s, f, a, b):
        n = s.node('ShaderNodeMix', data_type='FLOAT')
        s.set(n.inputs[0], f); s.set(n.inputs[2], a); s.set(n.inputs[3], b); return n.outputs[0]
    def mr(s, v, lo, hi, a=0.0, b=1.0):
        n = s.node('ShaderNodeMapRange', interpolation_type='SMOOTHSTEP')
        s.set(n.inputs[0], v); n.inputs[1].default_value = lo; n.inputs[2].default_value = hi
        n.inputs[3].default_value = a; n.inputs[4].default_value = b; return n.outputs[0]
    def band(s, v, lo, hi):
        return s.mul(s.math('GREATER_THAN', v, lo), s.math('LESS_THAN', v, hi))
    def vmath(s, op, a, b=None, scale=None):
        n = s.node('ShaderNodeVectorMath', operation=op); s.set(n.inputs[0], a)
        if b is not None: s.set(n.inputs[1], b)
        if scale is not None: n.inputs[3].default_value = scale
        return n
    def sep(s, v):
        n = s.node('ShaderNodeSeparateXYZ'); s.set(n.inputs[0], v); return n.outputs[0], n.outputs[1], n.outputs[2]
    def comb(s, x, y, z):
        n = s.node('ShaderNodeCombineXYZ'); s.set(n.inputs[0], x); s.set(n.inputs[1], y); s.set(n.inputs[2], z); return n.outputs[0]
    def noise(s, vec, scale, detail=4.0, rough=0.6):
        n = s.node('ShaderNodeTexNoise'); s.set(n.inputs['Vector'], vec)
        n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail
        n.inputs['Roughness'].default_value = rough; return n.outputs[0]

BAKE = {}   # material name -> dict(color, metal, rough sockets, bsdf, out)

def worn(name, base, base2=None, metal=0.0, rough=0.55, wear='#a09f98', wear_metal=1.0, wear_rough=0.34,
         edge=1.0, patch=0.0, scratch=0.4, dirt=0.5, rust=0.0, grain=0.025, custom=None, seed=0.0,
         rust_lo=0.60, rust_scale=0.14, pits=0.0, gouge=0.0):
    m = bpy.data.materials.new(name)
    try: m.use_nodes = True
    except Exception: pass
    nt = NT(m)
    geo = nt.node('ShaderNodeNewGeometry')
    P = nt.vmath('SCALE', geo.outputs['Position'], scale=1000.0).outputs[0]
    Ps = nt.vmath('ADD', P, (seed * 37.1, seed * 11.3, seed * 71.7)).outputs[0]
    x, y, z = nt.sep(P)
    bev = nt.node('ShaderNodeBevel', samples=6); bev.inputs['Radius'].default_value = 0.0016
    d = nt.vmath('DOT_PRODUCT', bev.outputs[0], geo.outputs['True Normal']).outputs[1]
    edge_m = nt.mr(nt.sub(1.0, d), 0.004, 0.04)
    bev2 = nt.node('ShaderNodeBevel', samples=6); bev2.inputs['Radius'].default_value = 0.005
    d2 = nt.vmath('DOT_PRODUCT', bev2.outputs[0], geo.outputs['True Normal']).outputs[1]
    edge_w = nt.mr(nt.sub(1.0, d2), 0.004, 0.05)
    ao = nt.node('ShaderNodeAmbientOcclusion', samples=8, only_local=True); ao.inputs['Distance'].default_value = 0.006
    aof = ao.outputs['AO']
    n_big = nt.noise(Ps, 0.06, 5, 0.6)
    n_med = nt.noise(Ps, 0.35, 5, 0.65)
    n_fine = nt.noise(Ps, 2.5, 3, 0.5)
    c = custom(nt, dict(P=P, Ps=Ps, x=x, y=y, z=z, n_big=n_big, n_med=n_med, n_fine=n_fine)) if custom else {}
    # wear masks
    n_chip = nt.noise(Ps, 0.9, 4, 0.7)
    aom = nt.mr(aof, 0.55, 0.9)
    ew = nt.mul(nt.mul(edge_m, aom), nt.mr(n_med, 0.12, 0.4))
    ew2 = nt.mul(nt.mul(edge_w, aom), nt.mr(nt.add(nt.mul(n_chip, 0.6), nt.mul(n_med, 0.4)), 0.50, 0.56))
    ew = nt.mul(nt.mx(ew, ew2), edge)
    pw = nt.mul(nt.mr(nt.add(nt.mul(n_big, 0.7), nt.mul(n_med, 0.3)), 0.585, 0.64), patch)
    xs, ys, zs = nt.sep(Ps)
    s1 = nt.mr(nt.noise(nt.comb(nt.mul(xs, 0.02), ys, zs), 3.0, 2, 0.5), 0.70, 0.725)
    xr = nt.add(nt.mul(xs, 0.8), nt.mul(zs, 0.6)); zr = nt.sub(nt.mul(zs, 0.8), nt.mul(xs, 0.6))
    s2 = nt.mr(nt.noise(nt.comb(nt.mul(xr, 0.025), nt.add(ys, 31.0), zr), 2.2, 2, 0.5), 0.71, 0.735)
    def dirscr(cx, cz, off, scale, lo):
        u = nt.add(nt.mul(xs, cx), nt.mul(zs, cz)); v = nt.sub(nt.mul(zs, cx), nt.mul(xs, cz))
        return nt.mr(nt.noise(nt.comb(nt.mul(u, 0.007), nt.add(ys, off), v), scale, 2, 0.5), lo, lo + 0.02)
    s3 = dirscr(0.5, -0.866, 57.0, 1.6, 0.715); s4 = dirscr(0.94, 0.34, 83.0, 1.3, 0.715)
    cl = nt.mr(n_big, 0.38, 0.55)
    scr = nt.mul(nt.mx(nt.mx(s1, s2), nt.mul(s3, cl)), scratch)
    wm = nt.sat(nt.add(nt.mx(ew, pw), nt.mul(scr, 0.85)))
    if 'wearmul' in c: wm = nt.mul(wm, c['wearmul'])
    if 'wearadd' in c: wm = nt.sat(nt.add(wm, c['wearadd']))
    # colour
    bc = c.get('base') or nt.mixc(nt.mr(n_med, 0.3, 0.7), lin(base), lin(base2) if base2 else tuple(v * 0.72 for v in lin(base)[:3]) + (1,))
    dm = nt.sat(nt.add(nt.mul(nt.sub(1.0, nt.mr(aof, 0.25, 0.95)), dirt), nt.mul(nt.mr(nt.noise(Ps, 0.11, 5, 0.7), 0.55, 0.8), dirt * 0.35)))
    col = nt.mixc(nt.mul(dm, 0.75), bc, lin('#231d15'))
    wcol = nt.mixc(n_fine, lin(wear), tuple(v * 0.7 for v in lin(wear)[:3]) + (1,))
    col = nt.mixc(wm, col, wcol)
    met = nt.mixf(wm, metal, wear_metal)
    ro = nt.mixf(wm, nt.add(nt.add(rough, nt.mul(nt.sub(n_med, 0.5), 0.25)), nt.mul(dm, 0.2)),
                 nt.add(wear_rough, nt.mul(nt.sub(n_fine, 0.5), 0.2)))
    h = nt.sub(nt.mul(nt.sub(n_fine, 0.5), grain), nt.add(nt.mul(scr, 0.06), nt.mul(wm, 0.03)))
    if gouge > 0:
        gm = nt.mul(nt.mul(s4, cl), gouge)
        col = nt.mixc(gm, col, lin('#17171a')); ro = nt.mixf(gm, ro, 0.7); h = nt.sub(h, nt.mul(gm, 0.12))
    if pits > 0:
        pm = nt.mul(nt.mul(nt.mr(nt.noise(Ps, 1.6, 2, 0.5), 0.69, 0.73), nt.mr(n_med, 0.42, 0.6)), pits)
        col = nt.mixc(pm, col, lin('#15120f')); met = nt.mul(met, nt.sub(1.0, nt.mul(pm, 0.7))); ro = nt.mixf(pm, ro, 0.85)
        h = nt.sub(h, nt.mul(pm, 0.2))
    if rust > 0:
        rm = nt.mul(nt.mr(nt.add(nt.mul(nt.noise(Ps, rust_scale, 6, 0.72), 0.78), nt.mul(n_fine, 0.22)), rust_lo, rust_lo + 0.05), rust)
        rm = nt.sat(nt.add(rm, nt.mul(nt.mul(scr, rust), nt.mr(n_big, 0.45, 0.6))))
        col = nt.mixc(rm, col, nt.mixc(n_fine, lin('#4a2410'), lin('#8a4a1c')))
        met = nt.mul(met, nt.sub(1.0, rm)); ro = nt.mixf(rm, ro, 0.88)
        h = nt.add(h, nt.mul(rm, nt.mul(nt.sub(n_fine, 0.5), 0.12)))
    if 'bump' in c: h = nt.add(h, c['bump'])
    ro = nt.math('ADD', ro, 0.0, clamp=True)
    bump = nt.node('ShaderNodeBump'); nt.set(bump.inputs['Height'], nt.mul(h, 0.001))
    bump.inputs['Strength'].default_value = 1.0; bump.inputs['Distance'].default_value = 1.0
    bsdf = nt.node('ShaderNodeBsdfPrincipled')
    nt.set(bsdf.inputs['Base Color'], col); nt.set(bsdf.inputs['Metallic'], met)
    nt.set(bsdf.inputs['Roughness'], ro); nt.set(bsdf.inputs['Normal'], bump.outputs[0])
    out = nt.node('ShaderNodeOutputMaterial'); nt.t.links.new(bsdf.outputs[0], out.inputs[0])
    BAKE[m.name] = dict(color=col, metal=met, rough=ro, bsdf=bsdf, out=out)
    return m

def simple(name, color, metal=0.0, rough=0.5, emit=None, transmission=0.0, alpha=1.0):
    m = bpy.data.materials.new(name)
    try: m.use_nodes = True
    except Exception: pass
    nt = NT(m); b = nt.node('ShaderNodeBsdfPrincipled')
    b.inputs['Base Color'].default_value = lin(color); b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = rough
    if transmission: b.inputs['Transmission Weight'].default_value = transmission
    if emit:
        b.inputs['Emission Color'].default_value = lin(emit); b.inputs['Emission Strength'].default_value = 12.0
    out = nt.node('ShaderNodeOutputMaterial'); nt.t.links.new(b.outputs[0], out.inputs[0])
    return m

# --- custom shader zones
def frame_custom(nt, c):
    x, y, z = c['x'], c['y'], c['z']
    t = nt.mul(nt.add(nt.mul(nt.sub(x, GX), SA), nt.mul(nt.sub(z, GZ), CA)), -1.0)
    s = nt.sub(nt.mul(nt.sub(x, GX), CA), nt.mul(nt.sub(z, GZ), SA))
    jit = nt.mul(nt.sub(c['n_med'], 0.5), 12.0)
    om = nt.mul(nt.mr(nt.add(t, jit), 9.0, 17.0), nt.sub(1.0, nt.mr(nt.add(s, jit), 23.0, 30.0)))
    olive = nt.mixc(nt.mr(c['n_med'], 0.3, 0.7), lin('#484c36'), lin('#3a3e2b'))
    tan = nt.mixc(nt.mr(c['n_med'], 0.3, 0.7), lin('#8e7c57'), lin('#756546'))
    blot = nt.mul(nt.mr(nt.add(nt.mul(c['n_big'], 0.6), nt.mul(c['n_med'], 0.4)), 0.60, 0.66), 0.7)
    base = nt.mixc(nt.mul(om, nt.sub(1.0, blot)), tan, olive)
    zt = nt.mul(nt.mr(t, 38.0, 40.0), nt.sub(1.0, nt.mr(t, 100.0, 102.0)))
    side = nt.mul(nt.mul(nt.mr(s, -21.0, -19.0), nt.sub(1.0, nt.mr(s, 13.0, 15.0))), zt)     # side stipple panel
    groove = nt.mul(nt.mul(side, nt.sub(1.0, side)), 4.0)
    k = 2 * pi / 1.9
    h = nt.mul(nt.math('SINE', nt.mul(t, k)), nt.math('SINE', nt.mul(nt.add(s, y), k)))
    strap = nt.mul(nt.mx(nt.mr(s, 18.5, 20.5), nt.sub(1.0, nt.mr(s, -24.5, -22.5))), zt)       # front / back strap ribs
    ribs = nt.mul(nt.math('SINE', nt.mul(t, 2 * pi / 2.6)), strap)
    bump = nt.add(nt.sub(nt.add(nt.mul(nt.mul(h, side), 0.26), nt.mul(side, 0.25)), nt.mul(groove, 0.45)), nt.mul(ribs, 0.22))
    return dict(base=base, bump=bump)

def supp_custom(nt, c):
    x, y, z = c['x'], c['y'], c['z']
    a = nt.math('ARCTAN2', z, y)
    N = 46.0; k = N / 24.0
    kn = nt.mul(nt.math('SINE', nt.add(nt.mul(a, N), nt.mul(x, k))), nt.math('SINE', nt.sub(nt.mul(a, N), nt.mul(x, k))))
    z1 = nt.band(x, 205.2, 230.8)
    rim = nt.mul(nt.math('SINE', nt.mul(a, 90.0)), nt.band(x, 314.8, 320.2))
    # circumferential machining streaks on the tube
    streak = nt.noise(nt.comb(nt.mul(x, 6.0), nt.mul(a, 0.6), 0.0), 1.0, 2, 0.5)
    dent = nt.mul(nt.mr(nt.noise(c['Ps'], 0.09, 3, 0.5), 0.66, 0.78), -0.35)
    return dict(bump=nt.add(nt.add(nt.add(nt.mul(nt.mul(kn, z1), 0.3), nt.mul(rim, 0.22)), nt.mul(nt.sub(streak, 0.5), 0.03)), dent))

def barrel_custom(nt, c):
    x, y, z = c['x'], c['y'], c['z']
    a = nt.math('ARCTAN2', z, y)
    th = nt.mul(nt.math('SINE', nt.add(nt.mul(x, 2 * pi / 1.1), a)), nt.band(x, 187.6, 201.8))
    return dict(bump=nt.mul(th, 0.18))

M = {}
def build_materials():
    M['slide'] = worn('slide', '#4c503a', '#3f4330', rough=0.5, edge=1.0, patch=0.7, scratch=0.7, dirt=0.6, seed=1)
    M['module'] = worn('module', '#484c38', '#3b3f2e', rough=0.54, edge=1.0, patch=0.6, scratch=0.6, dirt=0.65, seed=2)
    M['optic'] = worn('optic', '#484b3f', '#3b3e34', rough=0.5, edge=1.0, patch=0.4, scratch=0.4, dirt=0.55, seed=3)
    M['frame'] = worn('frame', '#8e7c57', rough=0.66, wear='#9c9a90', wear_metal=0.6, wear_rough=0.45,
                      edge=1.0, patch=0.3, scratch=0.35, dirt=0.7, grain=0.05, custom=frame_custom, seed=4)
    M['dark'] = worn('darksteel', '#2a2b2b', '#202121', metal=0.85, rough=0.5, wear='#96968f', edge=1.0, patch=0.35, scratch=0.5, dirt=0.4, seed=5)
    M['barrel'] = worn('barrel', '#343536', '#2a2b2c', metal=1.0, rough=0.32, wear='#a5a5a2', wear_rough=0.25, edge=0.8, patch=0.4, scratch=0.6, dirt=0.3, custom=barrel_custom, seed=6)
    M['steel'] = worn('baresteel', '#7b7d80', '#505255', metal=1.0, rough=0.42, wear='#b4b5b7', wear_rough=0.26,
                      edge=0.9, patch=0.7, scratch=1.0, dirt=0.6, rust=0.9, rust_lo=0.585, rust_scale=0.1, pits=1.0, gouge=0.85, custom=supp_custom, seed=7)
    M['blade'] = worn('blade', '#6e7174', '#484a4d', metal=1.0, rough=0.4, wear='#b8b9bb', wear_rough=0.22,
                      edge=1.0, patch=0.7, scratch=1.0, dirt=0.5, rust=0.4, pits=0.7, gouge=0.6, seed=8)
    M['copper'] = worn('copper', '#b9683a', '#7d4a2c', metal=1.0, rough=0.38, wear='#e09a6a', wear_rough=0.25, edge=0.5, patch=0.4, scratch=0.2, dirt=0.7, seed=9)
    M['clip'] = worn('clip', '#6a5847', '#463c33', metal=0.9, rough=0.5, wear='#a9a59c', edge=1.0, patch=0.5, scratch=0.4, dirt=0.7, rust=0.5, seed=12)
    M['brass'] = worn('brass', '#b8964a', '#96783a', metal=1.0, rough=0.3, wear='#d8bf7a', wear_rough=0.22, edge=0.3, patch=0.2, scratch=0.3, dirt=0.3, seed=10)
    M['pad'] = worn('magpad', '#30322e', '#262824', rough=0.6, wear='#8a8a84', wear_metal=0.8, wear_rough=0.42, edge=1.0, patch=0.4, scratch=0.5, dirt=0.6, seed=11)
    M['decal'] = simple('DECAL', '#d8d6ca', rough=0.62)
    M['glass'] = simple('GLASS', '#9fd0a0', rough=0.02, transmission=1.0)
    M['dot'] = simple('DOT', '#ff2010', rough=0.4, emit='#ff1808')

# ------------------------------------------------------------------ parts
FW = 14.0     # frame half width
SW = 12.75    # slide half width

def build_slide():
    prof = [(-SW, -10), (SW, -10), (SW, 10.5), (9.5, 16), (-9.5, 16), (-SW, 10.5)]
    s = prism('Slide', prof, 'X', 0, 186)
    # nose relief
    cut(s, prism('c', [(186.5, -10.5), (186.5, -6), (181, -10.5)], 'Y', -15, 15))
    cutters = []
    for i in range(6):
        x0 = 8 + i * 5.2
        pp = [(x0, -9), (x0 + 2.5, -9), (x0 + 6.5, 10.6), (x0 + 4, 10.6)]
        cutters += [prism('c', pp, 'Y', SW - 0.9, 15), prism('c', pp, 'Y', -15, -SW + 0.9)]
    for cx in (129.5, 148.5):
        cutters += [prism('c', stadium(cx, 13.0, 16, 3.4), 'Y', 6.5, 15), prism('c', stadium(cx, 13.0, 16, 3.4), 'Y', -15, -6.5)]
    cutters.append(box('c', 76, 106, -15, 3.5, 5.5, 18))                       # ejection port
    cutters.append(cyl('c', (0, 0), 8.3, 76, 187, 'X', 40))                    # barrel channel
    cutters.append(box('c', 14, 110, -6.5, 6.5, -11, -2))                      # feed channel
    cut(s, *cutters)
    bevel(s, 0.55, 2); mat(s, M['slide'])
    parts = [s]
    rs = prism('rs', [(1, 15.8), (12, 15.8), (11, 22.5), (2.2, 23.2)], 'Y', -9.5, 9.5)
    cut(rs, box('c', 0, 13, -2.1, 2.1, 19.6, 24)); parts.append(mat(bevel(rs, 0.4, 2), M['dark']))
    fs = prism('fs', [(167, 15.8), (181, 15.8), (179.2, 24.5), (172, 24.5)], 'Y', -2.2, 2.2)
    parts.append(mat(bevel(fs, 0.35, 2), M['dark']))
    parts.append(mat(bevel(box('cp', -0.35, 0.3, -6, 6, -8.2, 8), 0.2, 1), M['dark']))       # striker cover plate
    parts.append(mat(bevel(box('ex', 60, 78, -SW - 0.35, -SW + 0.3, 1.2, 4.2), 0.2, 1), M['dark']))  # extractor
    # ---- optic
    parts.append(mat(bevel(box('op', 13, 75.5, -12.9, 12.9, 15.8, 18.2), 0.4, 2), M['dark']))
    parts.append(mat(bevel(box('ob', 14, 75, -13.6, 13.6, 18, 27.4), 1.1, 2), M['optic']))
    parts.append(mat(bevel(prism('oe', [(14.5, 27), (33, 27), (29.5, 33), (18, 33), (14.5, 30)], 'Y', -11, 11), 0.8, 2), M['optic']))
    outer = [(-14.2, 26.5), (14.2, 26.5), (14.2, 38.5), (10.2, 45), (-10.2, 45), (-14.2, 38.5)]
    inner = [(-11.3, 29.2), (11.3, 29.2), (11.3, 37.6), (8.5, 42.2), (-8.5, 42.2), (-11.3, 37.6)]
    hood = prism('oh', outer, 'X', 55, 75.5)
    cut(hood, prism('c', inner, 'X', 54, 77), prism('c', [(54, 46), (54, 36), (62, 46)], 'Y', -15, 15))
    parts.append(mat(bevel(hood, 0.7, 2), M['optic']))
    for sgn in (1, -1):
        y0, y1 = (13.5, 15.3) if sgn > 0 else (-15.3, -13.5)
        parts.append(screw('ok', (41, 22.6), 4.3, y0, y1, M['dark'], n=28))
        ya, yb = (13.5, 14.5) if sgn > 0 else (-14.5, -13.5)
        parts.append(screw('os', (21, 22.4), 1.9, ya, yb, M['dark']))
        parts.append(screw('os', (51, 22.4), 1.9, ya, yb, M['dark']))
        parts.append(screw('os', (68, 21.5), 1.9, ya, yb, M['dark']))
    top = cyl('ot', (44, 0), 4.6, 27.2, 28.8, 'Z', 28)
    cut(top, box('c', 40, 48, -0.35, 0.35, 28.3, 29.5)); parts.append(mat(bevel(top, 0.25, 1), M['dark']))
    # ---- copper cable + clips
    path = [(177, -8.5), (165, -7.2), (150, -6.4), (125, -6.0), (104, -5.6), (96, -3.5), (88, 3.5), (80, 7.8), (70, 8.6), (50, 8.8), (32, 9.0), (22, 10.5), (17, 14.5), (15.5, 19.5), (15.5, 23)]
    parts.append(mat(cable('wire', path, SW + 1.55), M['copper']))
    for (cx, cz) in ((150, -6.4), (113, -5.8), (64, 8.7), (30, 9.0)):
        cl = [bevel(box('cl', cx - 1.9, cx + 1.9, SW - 0.1, SW + 3.5, cz - 3.4, cz + 3.4), 0.5, 2),
              bevel(box('cl', cx - 1.9, cx + 1.9, SW - 0.1, SW + 0.9, cz + 3.0, cz + 6.0), 0.3, 1),
              cyl('cl', (cx, cz + 4.6), 0.8, SW + 0.5, SW + 1.4, 'Y', 10)]
        parts += [mat(p, M['clip']) for p in cl]
    return join('Slide', parts)

def cable(name, path2d, y):
    # catmull-rom densify
    pts = [Vector((p[0], y, p[1])) for p in path2d]
    pts[0].y -= 1.2; pts[-1].y -= 2.5; pts[-2].y -= 1.0
    ext = [pts[0]] + pts + [pts[-1]]; dense = []
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        for k in range(12):
            t = k / 12
            dense.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    dense.append(pts[-1])
    # resample by arc length
    step = 0.85; samples = [dense[0]]; acc = 0.0
    for a, b in zip(dense, dense[1:]):
        seg = (b - a).length; d = step - acc
        while d <= seg:
            samples.append(a + (b - a) * (d / seg)); d += step
        acc = (acc + seg) % step
    bm = bmesh.new(); R, HR, SIDES, PITCH = 0.78, 0.82, 6, 7.0
    for k in range(3):
        prev = None
        for i, p in enumerate(samples):
            T = (samples[min(i + 1, len(samples) - 1)] - samples[max(i - 1, 0)]).normalized()
            N1 = Vector((0, 1, 0)); N1 = (N1 - T * N1.dot(T)).normalized(); N2 = T.cross(N1)
            ph = 2 * pi * (i * step) / PITCH + 2 * pi * k / 3
            cc = p + HR * (cos(ph) * N1 + sin(ph) * N2)
            ring = [bm.verts.new(cc + R * (cos(2 * pi * j / SIDES) * N1 + sin(2 * pi * j / SIDES) * N2)) for j in range(SIDES)]
            if prev:
                for j in range(SIDES):
                    bm.faces.new((prev[j], prev[(j + 1) % SIDES], ring[(j + 1) % SIDES], ring[j]))
            else: bm.faces.new(ring)
            prev = ring
        bm.faces.new(prev)
    return mk(name, bm)

def build_barrel():
    prof = [(76, 0), (76, 7.3), (185, 7.3), (186, 6.9), (187.6, 6.9), (187.6, 6.4), (201.6, 6.4), (202.2, 5.9), (202.2, 4.7), (201.4, 4.5), (176, 4.5), (176, 0)]
    b = lathe('Barrel', prof, 40)
    hood = bevel(box('hood', 76.4, 105.6, -8.1, 8.1, -3, 15.75), 0.5, 2)
    return join('Barrel', [mat(b, M['barrel']), mat(hood, M['barrel'])])

def build_suppressor():
    prof = [(206, 0), (206, 6.8), (188, 6.8), (188, 10), (190.5, 10), (190.5, 20.6), (191.4, 21.6), (203, 21.6), (203.6, 21.0), (204.4, 21.0),
            (205, 22.2), (231, 22.2), (231.8, 21.2), (233, 21.2), (233.6, 20.6), (314, 20.6), (314.7, 21.4), (320.3, 21.4), (321, 20.6),
            (321, 17.6), (318.4, 17.0), (318.4, 6.6), (317.4, 6.0), (296, 6.0), (296, 0)]
    prof = [(x, r + 1.8 if r >= 17 else r) for x, r in prof]
    return mat(lathe('Suppressor', prof, 72), M['steel'])

def build_frame():
    F = [(170, -10.2, 1), (-2, -10.2, 1), (-8, -12.5), (-9, -17), (-4.5, -23), gp(30, -25.5), gp(55, -27), gp(80, -28.5), gp(100, -27.5),
         gp(110, -26.5), gp(112.5, -22), gp(112.5, 20), gp(110, 23.5), gp(100, 24), gp(88, 21.8), gp(76, 24), gp(63, 21.8), gp(50, 24),
         gp(38, 22), gp(29, 22.5), (47, -56), (56, -61), (88, -61), (97, -58.5), (100.5, -52), (100.5, -31, 1), (103, -27, 1), (170, -27, 1)]
    f = prism('Frame', smooth(F, 3), 'Y', -FW, FW)
    hole = smooth([(50, -31.5), (94, -31.5), (95.5, -36), (95.5, -50), (91, -55.5), (60, -55.5), (52.5, -51), (49, -43)], 3)
    well = [gp(-6, -17.2), gp(-6, 15.2), gp(126, 15.2), gp(126, -17.2)]
    cut(f, prism('c', hole, 'Y', -16, 16), prism('c', well, 'Y', -11, 11),
        box('c', 105, 171, FW - 1.0, 16, -24.6, -22.4), box('c', 105, 171, -16, -FW + 1.0, -24.6, -22.4),
        box('c', 148, 152, -16, 16, -28, -25.4))
    bevel(f, 2.2, 3, 32); mat(f, M['frame'])
    parts = [f]
    for (c, r) in (((70, -20.5), 2.1), ((84, -15.5), 1.6), ((6, -26), 1.6)):
        parts.append(mat(bevel(cyl('pin', c, r, -FW - 0.15, FW + 0.15, 'Y', 16), 0.15, 1), M['dark']))
    tp = ribbed('tp', 96, 114, -18.5, -12, FW - 0.2, FW + 0.9, 8, M['dark'])
    parts += [tp, mirror_y(tp)]
    td = mat(bevel(box('td', 85.5, 89.5, -FW - 1.3, FW + 1.3, -24.5, -20), 0.4, 2), M['dark'])
    parts.append(td)
    return join('Frame', parts)

def build_trigger():
    T = [(79.5, -27), (77.6, -35), (77.0, -41.5), (78.6, -49), (76.2, -51), (73.6, -44.5), (72.6, -36), (73, -27)]
    t = bevel(prism('Trigger', smooth(T, 2), 'Y', -3.4, 3.4), 0.7, 2)
    S = [(79.2, -33), (79.1, -40), (80.4, -47.5), (79.4, -48.6), (77.6, -41), (77.8, -33)]
    s = bevel(prism('tsafe', smooth(S, 1), 'Y', -0.9, 0.9), 0.25, 1)
    return join('Trigger', [mat(t, M['dark']), mat(s, M['dark'])])

def build_controls():
    ss = prism('SlideStop', [(85, -12.0), (62, -11.2), (53, -10.6), (53, -14.4), (62, -13.8), (85, -14.6)], 'Y', FW - 0.1, FW + 1.0)
    ss = mat(bevel(ss, 0.3, 1), M['dark'])
    pad = ribbed('sp', 44, 53.5, -15.2, -10.4, FW - 0.1, FW + 2.2, 5, M['dark'])
    slidestop = join('SlideStop', [ss, pad])
    mr = ribbed('MagRelease', 36.5, 45.5, -38, -31, FW - 0.3, FW + 2.4, 5, M['dark'], vertical=False)
    mr2 = mat(bevel(box('mr2', 37.5, 44.5, -FW - 0.9, -FW + 0.3, -37.4, -31.6), 0.4, 1), M['dark'])
    return slidestop, join('MagRelease', [mr, mr2])

def build_magazine():
    body = prism('Magazine', [gp(3, -16), gp(1.5, 14), gp(117, 14), gp(117, -16)], 'Y', -10.2, 10.2)
    body = mat(bevel(body, 1.2, 2), M['dark'])
    collar = mat(bevel(prism('mc', [gp(113, -28.5), gp(113, 25.5), gp(120, 26.5), gp(120, -29)], 'Y', -15.2, 15.2), 1.0, 2), M['pad'])
    P = [gp(119, -30), gp(119, 27.5), gp(124, 30.5), gp(133, 30), gp(136, 25), gp(136, -26), gp(131, -31.5)]
    pad = mat(bevel(prism('mp', P, 'Y', -15.8, 15.8), 1.4, 2), M['pad'])
    parts = [body, collar, pad]
    for sgn in (1, -1):
        for (s0, s1) in ((-22, -6), (2, 18)):
            tri = prism('mt', [gp(123, s0), gp(123, s1), gp(132, (s0 + s1) / 2)], 'Y', min(sgn * 15.6, sgn * 16.5), max(sgn * 15.6, sgn * 16.5))
            parts.append(mat(bevel(tri, 0.3, 1), M['pad']))
    case = lathe('case', [(18, 0), (18, 4.6), (18.9, 4.6), (19.2, 4.1), (19.9, 4.1), (20.3, 4.95), (37, 4.9), (37, 4.5)], 20, (0, -7.5))
    bullet = lathe('bullet', [(37, 4.5), (39.5, 4.4), (42, 3.7), (44, 2.5), (45, 1.2), (45.3, 0)], 20, (0, -7.5))
    parts += [mat(case, M['brass']), mat(bullet, M['copper'])]
    return join('Magazine', parts)

def build_bayonet():
    B = [(102, -26.8), (178, -26.8), (180, -30), (180, -46), (174, -52), (152, -53.5), (118, -53.5), (108, -50), (103, -44), (102, -36)]
    body = prism('BayoModule', B, 'Y', -15.2, 15.2)
    cut(body, box('c', 98, 182, -2.5, 2.5, -62, -36.6))
    body = mat(bevel(body, 0.8, 2), M['module'])
    parts = [body]
    sp = bevel(prism('sp', [(107, -30.5), (140, -30.5), (143.5, -34), (143.5, -47.5), (138, -51.5), (114, -51.5), (107, -45.5)], 'Y', 15.0, 16.5), 0.5, 2)
    fp = bevel(prism('fp', [(147, -32.5), (176.5, -32.5), (178.6, -35.5), (178.6, -46), (173, -51), (151, -52), (147, -48)], 'Y', 15.0, 16.3), 0.5, 2)
    ck = bevel(box('ck', 112, 174, FW - 0.2, 15.7, -27.2, -22.2), 0.5, 2)
    for p in (sp, fp, ck):
        mat(p, M['module']); parts += [p, mirror_y(p)]
    for sgn in (1, -1):
        def yy(a, b): return (min(sgn * a, sgn * b), max(sgn * a, sgn * b))
        parts.append(screw('bs', (128, -24.7), 1.9, *yy(15.5, 16.4), M['dark']))
        parts.append(screw('bs', (160, -24.7), 1.9, *yy(15.5, 16.4), M['dark']))
        parts.append(mat(bevel(cyl('hb', (164, -43.25), 5.6, *yy(16.0, 17.3), 'Y', 32), 0.35, 2), M['dark']))
        parts.append(screw('hb2', (164, -43.25), 3.1, *yy(17.2, 18.1), M['dark']))
        parts.append(mat(bevel(cyl('hb3', (152.5, -47.3), 3.2, *yy(16.0, 17.0), 'Y', 24), 0.3, 1), M['dark']))
        parts.append(mat(bevel(cyl('hb4', (171.5, -37.0), 2.2, *yy(16.0, 16.9), 'Y', 20), 0.25, 1), M['dark']))
    parts.append(mat(cyl('shaft', (164, -43.25), 1.55, -15.5, 15.5, 'Y', 16), M['dark']))
    parts.append(ribbed('sw', 103.2, 108.2, -41, -31.5, 15.0, 16.8, 6, M['dark'], vertical=False))
    hb = prism('hinge', [(176, -32.5), (188, -32.5), (192, -36.5), (192, -50), (188, -55.5), (176, -55.5)], 'Y', -6.2, 6.2)
    cut(hb, box('c', 170, 195, -2.6, 2.6, -62, -35.5))
    parts.append(mat(bevel(hb, 0.6, 2), M['dark']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('hp', (184, -43.25), 4.2, min(sgn * 6.0, sgn * 7.4), max(sgn * 6.0, sgn * 7.4), 'Y', 28), 0.3, 2), M['dark']))
        parts.append(screw('hp2', (184, -43.25), 2.3, min(sgn * 7.3, sgn * 8.1), max(sgn * 7.3, sgn * 8.1), M['dark']))
    module = join('BayoModule', parts)
    # ---- blade (lofted)
    bm = bmesh.new(); rings = []
    X0, X1, N = 148.0, 262.0, 60
    for i in range(N + 1):
        x = X0 + (X1 - X0) * i / N
        u = min(max((x - 224) / 38, 0), 1); v = min(max((x - 236) / 26, 0), 1); w = min(max((x - 240) / 22, 0), 1)
        zs = -37 - 14.0 * u                                 # spine drops straight to the tip
        ze = -61 + 10.0 * v ** 1.7                          # belly sweeps up
        g = min(max((x - 166) / 6, 0), 1)                  # ricasso -> grind
        ze0 = -58.5 * (1 - g) + ze * g
        zg = min(ze0 + 10.0 * g, zs - 0.8) if g > 0 else ze0
        th = 2.2 * (1 - 0.86 * w ** 2); eth = th * (1 - g) + 0.07 * g
        zs2 = zs - 0.9 * u                                  # swedge
        ring = [(th * 0.55 if u > 0 else th, zs), (th, zs - 1.2), (th, zg), (eth, ze0), (-eth, ze0), (-th, zg), (-th, zs - 1.2), (-(th * 0.55 if u > 0 else th), zs)]
        if i == N: ring = [(0.03 * (1 if k < 4 else -1), zs - 0.5) for k in range(8)]
        rings.append([bm.verts.new((x, p[0], p[1])) for p in ring])
    for a, b in zip(rings, rings[1:]):
        for j in range(8):
            k = (j + 1) % 8
            bm.faces.new((a[j], a[k], b[k], b[j]))
    bm.faces.new(rings[0])
    blade = mk('Blade', bm)
    clean(blade, 0.01)
    cut(blade, prism('c', stadium(190, -43.25, 64, 3.7), 'Y', -4, 4),
        prism('c', [(150.5, -61), (153.5, -61), (152, -57)], 'Y', -4, 4))
    bevel(blade, 0.18, 1, 40)
    return module, mat(blade, M['blade'])

# ------------------------------------------------------------------ decals
def text_mesh(s, width):
    cu = bpy.data.curves.new('txt', 'FONT'); cu.body = s; cu.size = 10
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    try: cu.font = bpy.data.fonts.load('C:/Windows/Fonts/arialbd.ttf', check_existing=True)
    except Exception as e: log('font fallback', e)
    ob = bpy.data.objects.new('txt', cu); COL.objects.link(ob)
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(ob)
    xs = [v.co.x for v in me.vertices]; ys = [v.co.y for v in me.vertices]
    cx = (min(xs) + max(xs)) / 2; cy = (min(ys) + max(ys)) / 2; k = width / (max(xs) - min(xs))
    for v in me.vertices: v.co = Vector(((v.co.x - cx) * k, (v.co.y - cy) * k, 0))
    o2 = bpy.data.objects.new('decal', me); COL.objects.link(o2)
    return o2

def strip_mesh(loops):
    """loops: list of (outer_pts, inner_pts) of equal length -> quad strips"""
    bm = bmesh.new()
    for outer, inner in loops:
        a = [bm.verts.new((p[0], p[1], 0)) for p in outer]; b = [bm.verts.new((p[0], p[1], 0)) for p in inner]
        n = len(a)
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((a[i], a[j], b[j], b[i]))
    ob = mk('decal', bm)
    for p in ob.data.polygons:      # make sure all face +Z
        pass
    bm = bmesh.new(); bm.from_mesh(ob.data)
    for f in bm.faces:
        if f.normal.z < 0: f.normal_flip()
    bm.to_mesh(ob.data); bm.free()
    return ob

def gear(c, r_out, r_root, r_in, teeth):
    outer, inner = [], []
    for i in range(teeth):
        for k, (fa, rr) in enumerate(((0.0, r_root), (0.18, r_out), (0.5, r_out), (0.68, r_root))):
            a = 2 * pi * (i + fa) / teeth
            outer.append((c[0] + rr * cos(a), c[1] + rr * sin(a)))
            inner.append((c[0] + r_in * cos(a), c[1] + r_in * sin(a)))
    return outer, inner

def place(ob, fn):
    for v in ob.data.vertices: v.co = Vector(fn(v.co.x, v.co.y))
    mat(ob, M['decal']); return ob

def build_decals():
    yS = SW + 0.1
    d1 = place(text_mesh('AETHELRED FOUNDRY // SITE-07', 64), lambda u, v: (123 - u, yS, 3.0 + v))
    d2 = place(text_mesh('SIDEARM.09', 40), lambda u, v: (58 - u, yS, -2.2 + v))
    tri = strip_mesh([([(3.4 * cos(a), 3.4 * sin(a)) for a in (pi / 2, pi * 7 / 6, pi * 11 / 6)], [(2.3 * cos(a), 2.3 * sin(a)) for a in (pi / 2, pi * 7 / 6, pi * 11 / 6)])])
    d3 = place(tri, lambda u, v: (65.5 - u, 14.3, 34.6 + v))
    dslide = join('Decal_Slide', [d1, d2, d3])
    dframe = place(text_mesh('SR-V114389', 25), lambda u, v: (143 - u, FW + 0.1, -17.6 + v)); dframe.name = 'Decal_Frame'
    R = 23.52
    dsupp = place(text_mesh('SR-V114389', 27), lambda u, v: (197.2 + v, R * cos(u / R), R * sin(u / R))); dsupp.name = 'Decal_Supp'
    arc = ([(5.0 * cos(a), 5.0 * sin(a)) for a in [radians(200 + 14 * i) for i in range(11)]] ,
           [(3.7 * cos(a) - 0.9, 3.7 * sin(a) + 0.5) for a in [radians(200 + 14 * i) for i in range(11)]])
    # open arc strip (not closed): build manually
    bm = bmesh.new()
    a = [bm.verts.new((p[0], p[1], 0)) for p in arc[0]]; b = [bm.verts.new((p[0], p[1], 0)) for p in arc[1]]
    for i in range(len(a) - 1): bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
    cres = mk('decal', bm)
    bm = bmesh.new(); bm.from_mesh(cres.data)
    for f in bm.faces:
        if f.normal.z < 0: f.normal_flip()
    bm.to_mesh(cres.data); bm.free()
    logo = strip_mesh([gear((0, 0), 9.6, 7.4, 6.0, 12), gear((0.6, -0.4), 3.8, 2.9, 1.4, 8)])
    fn = lambda u, v: (125 - u, 16.6, -41 + v)
    dmod = join('Decal_Module', [place(logo, fn), place(cres, fn)])
    return dslide, dframe, dsupp, dmod

def build_optic_glass():
    inner = [(-11.4, 29.1), (11.4, 29.1), (11.4, 37.7), (8.6, 42.3), (-8.6, 42.3), (-11.4, 37.7)]
    lens = mat(prism('OpticLens', inner, 'X', 66.0, 66.9), M['glass'])
    dot = mat(cyl('OpticDot', (0, 35.4), 0.55, 66.95, 67.0, 'X', 16), M['dot'])
    return lens, dot

# ------------------------------------------------------------------ assemble
def set_origin(ob, p):
    p = Vector(p)
    for v in ob.data.vertices: v.co -= p
    ob.location = p

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pistol_detail.py'), encoding='utf8').read())

def build_all():
    build_materials()
    O = {}
    O['Slide'] = build_slide(); log('slide')
    O['Barrel'] = build_barrel()
    O['Suppressor'] = build_suppressor()
    O['Frame'] = build_frame(); log('frame')
    O['Trigger'] = build_trigger()
    O['SlideStop'], O['MagRelease'] = build_controls()
    O['Magazine'] = build_magazine(); log('mag')
    O['BayoModule'], O['Blade'] = build_bayonet(); log('bayonet')
    for o in O.values(): normals(o)
    O['OpticLens'], O['OpticDot'] = build_optic_glass()
    O['Decal_Slide'], O['Decal_Frame'], O['Decal_Supp'], O['Decal_Module'] = build_decals(); log('decals')
    for n, o in O.items(): o.name = n; o.data.name = n
    # pivots
    set_origin(O['Trigger'], (76.5, 0, -25.5)); set_origin(O['SlideStop'], (84, 0, -13.3))
    set_origin(O['Suppressor'], (188, 0, 0)); set_origin(O['Decal_Supp'], (188, 0, 0))
    set_origin(O['Magazine'], (GX, 0, GZ)); set_origin(O['MagRelease'], (41, 0, -34.5))
    # mm -> m
    for o in O.values():
        for v in o.data.vertices: v.co *= 0.001
        o.location *= 0.001
    root = bpy.data.objects.new('Sidearm09', None); COL.objects.link(root)
    par = dict(OpticLens='Slide', OpticDot='Slide', Decal_Slide='Slide', Decal_Frame='Frame', Decal_Supp='Suppressor', Decal_Module='BayoModule')
    bpy.context.view_layer.update()
    for n, o in O.items():
        p = O[par[n]] if n in par else root
        o.parent = p
        if p is not root: o.location = o.location - p.location
    bpy.context.view_layer.update()
    tris = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in O.values())
    log('TRIANGLES', tris, {n: sum(len(p.vertices) - 2 for p in o.data.polygons) for n, o in O.items()})
    return O

# ------------------------------------------------------------------ cycles
def setup_cycles(samples):
    scene.render.engine = 'CYCLES'
    try:
        prefs = bpy.context.preferences.addons['cycles'].preferences
        prefs.compute_device_type = 'OPTIX'; prefs.get_devices()
        for d in prefs.devices: d.use = d.type in ('OPTIX', 'CUDA')
        scene.cycles.device = 'GPU'
        log('GPU devices', [(d.name, d.use) for d in prefs.devices])
    except Exception as e:
        log('GPU unavailable', e)
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True

def render_shots(quick):
    setup_cycles(48 if quick else 220)
    w = bpy.data.worlds.new('w'); scene.world = w
    try: w.use_nodes = True
    except Exception: pass
    bg = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    bg.inputs[0].default_value = (1, 1, 1, 1)
    lp = w.node_tree.nodes.new('ShaderNodeLightPath'); mxn = w.node_tree.nodes.new('ShaderNodeMix')
    mxn.inputs[2].default_value = 0.22; mxn.inputs[3].default_value = 1.0
    w.node_tree.links.new(lp.outputs['Is Camera Ray'], mxn.inputs[0]); w.node_tree.links.new(mxn.outputs[0], bg.inputs[1])
    out = w.node_tree.nodes.get('World Output') or w.node_tree.nodes.new('ShaderNodeOutputWorld')
    w.node_tree.links.new(bg.outputs[0], out.inputs[0])
    def light(name, loc, size, power, target=(0.13, 0, -0.03)):
        l = bpy.data.lights.new(name, 'AREA'); l.size = size; l.energy = power
        o = bpy.data.objects.new(name, l); COL.objects.link(o); o.location = loc
        o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    light('key', (0.45, 0.55, 0.55), 0.6, 14)
    light('fill', (-0.4, 0.6, 0.05), 0.8, 4)
    light('rim', (0.1, -0.5, 0.4), 0.5, 8)
    cam = bpy.data.cameras.new('cam'); cam.lens = 70; cam.clip_start = 0.01
    co = bpy.data.objects.new('cam', cam); COL.objects.link(co); scene.camera = co
    scene.render.resolution_x, scene.render.resolution_y = (960, 540) if quick else (1920, 1080)
    scene.view_settings.view_transform = 'Standard'
    scene.render.image_settings.file_format = 'PNG'
    os.makedirs(os.path.join(ROOT, 'renders'), exist_ok=True)
    shots = {'hero': ((0.66, 0.74, 0.07), (0.118, 0, -0.045)),
             'side': ((0.12, 1.05, 0.0), (0.12, 0, -0.045)),
             'rear': ((-0.42, 0.55, 0.22), (0.10, 0, -0.03)),
             'right': ((0.50, -0.80, 0.18), (0.12, 0, -0.04)),
             'detail': ((0.20, 0.30, 0.10), (0.10, 0, 0.0))}
    names = ARGS[ARGS.index('shots') + 1].split(',') if 'shots' in ARGS else list(shots)
    for n in names:
        loc, tgt = shots[n]
        co.location = loc; co.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        scene.render.filepath = os.path.join(ROOT, 'renders', n + '.png')
        bpy.ops.render.render(write_still=True); log('rendered', n)

# ------------------------------------------------------------------ bake
GROUPS = {'upper': ['Slide', 'Barrel'], 'lower': ['Frame', 'Trigger', 'SlideStop', 'MagRelease', 'Magazine'],
          'attach': ['Suppressor', 'BayoModule', 'Blade']}

def tiny_faces(objs):
    """{object name: set(face index)} of small shells made of small faces; leaves every other face selected for the unwrap"""
    out = {}; n = 0; tot = 0
    for o in objs:
        b = bmesh.new(); b.from_mesh(o.data); b.faces.ensure_lookup_table(); seen = set(); S = set()
        for f in b.faces:
            if f.index in seen: continue
            st = [f]; seen.add(f.index); L = []
            while st:
                q = st.pop(); L.append(q)
                for e in q.edges:
                    for k in e.link_faces:
                        if k.index not in seen: seen.add(k.index); st.append(k)
            ar = sum(q.calc_area() for q in L)
            tm = globals().get('TINY_MATS')                                          # opt-in per gun: small line pieces of these materials always share the swatch
            if ar < 4e-4 and ar / len(L) < 1e-6 or (tm and ar < 2.2e-5 and o.data.materials and o.data.materials[L[0].material_index].name.endswith(tm)): S |= {q.index for q in L}
        for f in b.faces: f.select_set(f.index not in S)
        b.select_flush_mode(); b.to_mesh(o.data); b.free(); out[o.name] = S; n += len(S); tot += len(o.data.polygons)
    log('tiny faces', n, 'of', tot)
    return out if n and n < tot else {}
def tiny_uv(objs, tiny):
    if not tiny: return
    mats = []
    for o in objs:
        uv = o.data.uv_layers.active.data; S = tiny.get(o.name, set())
        for p in o.data.polygons:
            if p.index not in S:
                for l in p.loop_indices: uv[l].uv = (uv[l].uv[0] * .978, uv[l].uv[1] * .978)
                continue
            m = o.data.materials[p.material_index].name if o.data.materials else ''
            if m not in mats: mats.append(m)
            i = mats.index(m); u0, v0 = .012 + (i % 45) * .0215, .989; k = len(p.loop_indices)
            for j, l in enumerate(p.loop_indices): a = 2 * pi * j / k; uv[l].uv = (u0 + .0045 * cos(a), v0 + .0045 * sin(a))
def bake_all(O, res):
    import numpy as np
    setup_cycles(6)
    scene.cycles.use_denoising = False
    scene.render.bake.margin = 6; scene.render.bake.use_clear = False
    tex = os.path.join(ROOT, 'game', 'assets'); os.makedirs(tex, exist_ok=True)
    emis = {}
    for name, b in BAKE.items():
        m = bpy.data.materials[name]; e = m.node_tree.nodes.new('ShaderNodeEmission'); emis[name] = e
    def wire(mode):
        for name, b in BAKE.items():
            t = bpy.data.materials[name].node_tree
            if mode in ('color', 'metal', 'rough'):
                t.links.new(b[mode], emis[name].inputs[0]); t.links.new(emis[name].outputs[0], b['out'].inputs[0])
            else: t.links.new(b['bsdf'].outputs[0], b['out'].inputs[0])
    bpy.context.view_layer.update()
    for n, o in O.items():
        if max(o.dimensions) > 2.0: raise RuntimeError('PART TOO WIDE (stray geometry): %s %.1f m' % (n, max(o.dimensions)))   # the export below drops anything over 2 m without a word
    skip = [o for n, o in O.items() if n.startswith('Decal') or (n.startswith('Optic') and n != 'Optic')]
    for o in skip: o.hide_render = True
    for g, names in GROUPS.items():
        objs = [O[n] for n in names if n in O and O[n] not in skip]
        for o in objs:
            if not o.data.uv_layers: o.data.uv_layers.new(name='UVMap')
        bpy.ops.object.select_all(action='DESELECT')
        for o in objs: o.select_set(True)
        bpy.context.view_layer.objects.active = objs[0]
        tiny = tiny_faces(objs)                                                    # wires, dots and lettering share one swatch per material, so the big panels get the texture
        bpy.ops.object.mode_set(mode='EDIT'); bpy.context.tool_settings.mesh_select_mode = (False, False, True)
        if not tiny: bpy.ops.mesh.select_all(action='SELECT')
        bpy.ops.uv.smart_project(angle_limit=radians(62), island_margin=0.0015, area_weight=0.0)
        try: bpy.ops.uv.pack_islands(margin=0.0025, rotate=True)
        except Exception as e: log('pack', e)
        bpy.ops.object.mode_set(mode='OBJECT'); tiny_uv(objs, tiny); log('uv', g)
        if os.environ.get('BAKE_ONLY') and g not in os.environ['BAKE_ONLY'].split(','):
            for o in objs:
                am = bpy.data.materials.get('ATLAS_' + g) or simple('ATLAS_' + g, '#808080', 0.5, 0.5)
                o.data.materials.clear(); o.data.materials.append(am); o.data.polygons.foreach_set('material_index', [0] * len(o.data.polygons))
            continue
        imgs = {}
        for k in ('color', 'rough', 'metal', 'normal', 'ao'):
            im = bpy.data.images.new(g + '_' + k, res, res, alpha=False, float_buffer=False)
            im.colorspace_settings.name = 'sRGB' if k == 'color' else 'Non-Color'
            fill = {'normal': (0.5, 0.5, 1, 1), 'ao': (1, 1, 1, 1)}.get(k, (0.3, 0.3, 0.3, 1))
            im.generated_color = fill; imgs[k] = im
        mats = {s.material for o in objs for s in o.material_slots if s.material}
        tn = {}
        for m in mats:
            n = m.node_tree.nodes.new('ShaderNodeTexImage'); tn[m] = n; m.node_tree.nodes.active = n
        def target(k):
            for m in mats: tn[m].image = imgs[k]; m.node_tree.nodes.active = tn[m]
        for k in ('color', 'rough', 'metal'):
            wire(k); target(k); scene.cycles.samples = 6
            bpy.ops.object.bake(type='EMIT'); log('baked', g, k)
        wire('bsdf'); target('normal'); scene.cycles.samples = 6
        bpy.ops.object.bake(type='NORMAL'); log('baked', g, 'normal')
        target('ao'); scene.cycles.samples = 48
        allobjs = [o for o in O.values()]
        for o in objs:          # per-object AO so moving parts never carry each other's shadow
            for q in allobjs: q.hide_render = (q is not o)
            bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
            bpy.ops.object.bake(type='AO')
        for q in allobjs: q.hide_render = q in skip
        log('baked', g, 'ao')
        for m in mats: m.node_tree.nodes.remove(tn[m])
        def px(k):
            a = np.empty(res * res * 4, dtype=np.float32); imgs[k].pixels.foreach_get(a); return a.reshape(res, res, 4)
        orm = px('ao').copy(); orm[..., 1] = px('rough')[..., 0]; orm[..., 2] = px('metal')[..., 0]; orm[..., 3] = 1
        im = bpy.data.images.new(g + '_orm', res, res, alpha=False); im.colorspace_settings.name = 'Non-Color'
        im.pixels.foreach_set(orm.ravel()); imgs['orm'] = im
        for k in ('color', 'normal', 'orm'):
            imgs[k].filepath_raw = os.path.join(tex, '%s_%s.png' % (g, k)); imgs[k].file_format = 'PNG'; imgs[k].save()
        for o in objs:
            am = bpy.data.materials.get('ATLAS_' + g) or simple('ATLAS_' + g, '#808080', 0.5, 0.5)
            o.data.materials.clear(); o.data.materials.append(am)
            o.data.polygons.foreach_set('material_index', [0] * len(o.data.polygons))
    for o in skip: o.hide_render = False
    for o in [o for o in bpy.data.objects if o.type == 'MESH' and (o.name.startswith(('led',)) or o.name in ('fs', 'gb') or max(o.dimensions) > 2.0)]: bpy.data.objects.remove(o)   # photo projection carries markings
    bpy.ops.object.select_all(action='DESELECT')
    bpy.ops.export_scene.gltf(filepath=os.path.join(tex, 'sidearm09.glb'), export_format='GLB', export_apply=True,
                              export_yup=True, export_image_format='NONE', export_animations=False, export_tangents=False)
    log('exported glb')

O = build_all()
if __file__.endswith('build_gun.py'):
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'conform.py'), encoding='utf8').read())
    (lambda *a, **k: None)(O, 'pistol', [('slide', (-35, 200, -15, 52), ['Slide', 'Barrel', 'Decal_Slide', 'SlideStop']),
                          ('supp', (195, 338, -28, 30), ['Suppressor', 'Decal_Supp']),
                          ('frame', (-62, 175, -152, -12), ['Frame', 'Magazine', 'Decal_Frame']),
                          ('module', (100, 300, -72, -20), ['BayoModule', 'Blade', 'Decal_Module'])], log=log)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'sidearm09.blend'))
if 'render' in ARGS: render_shots('quick' in ARGS)
if 'bake' in ARGS:
    bake_all(O, 1024 if 'quick' in ARGS else 2048)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'sidearm09_baked.blend'))
log('DONE')
