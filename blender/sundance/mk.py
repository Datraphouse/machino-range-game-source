# Machino v2 sculpt kit. Metres, Z up, face toward -Y, +X = character's left. Bind pose = T-pose of the game rig.
# Everything is laid on measured base surfaces: outlines are traced in a view (front/back/side/round a limb), projected onto the surface,
# then raised along its normal. A layer therefore always sits above what it covers.
import bpy, bmesh, math, random
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
from mathutils.geometry import delaunay_2d_cdt
PARTS = []          # dict(ob, region, mat, w, mir, hp)
V = Vector; pi = math.pi; rad = math.radians

# ------------------------------------------------------------------ curves
def sp(xs, ys):
    """smooth monotone-ish cubic through points -> vectorised function"""
    xs = np.asarray(xs, float); ys = np.asarray(ys, float); o = np.argsort(xs); xs = xs[o]; ys = ys[o]; d = np.diff(ys) / np.diff(xs); m = np.empty_like(ys); m[0] = d[0]; m[-1] = d[-1]
    for i in range(1, len(xs) - 1): m[i] = 0 if d[i - 1] * d[i] <= 0 else 2 * d[i - 1] * d[i] / (d[i - 1] + d[i])
    def f(x):
        x = np.clip(np.asarray(x, float), xs[0], xs[-1]); i = np.clip(np.searchsorted(xs, x) - 1, 0, len(xs) - 2); h = xs[i + 1] - xs[i]; t = (x - xs[i]) / h
        return (2 * t**3 - 3 * t**2 + 1) * ys[i] + (t**3 - 2 * t**2 + t) * h * m[i] + (-2 * t**3 + 3 * t**2) * ys[i + 1] + (t**3 - t**2) * h * m[i + 1]
    return f
def ss(x, a, b): t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def gs(x, c, s): return np.exp(-((np.asarray(x, float) - c) / s)**2)
def catmull(P, n=6, closed=False):
    P = [V(p) for p in P]; out = []; N = len(P)
    for i in range(N if closed else N - 1):
        a, b, c, d = (P[(i + k) % N] if closed else P[max(0, min(N - 1, i + k))] for k in (-1, 0, 1, 2))
        for j in range(n): t = j / n; out.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t**3))
    if not closed: out.append(P[-1])
    return out
def resample(P, step, closed=False):
    P = [V(p) for p in P]; Q = P + ([P[0]] if closed else []); out = []
    for a, b in zip(Q, Q[1:]):
        n = max(1, round((b - a).length / step)); out += [a.lerp(b, k / n) for k in range(n)]
    return out if closed else out + [Q[-1]]

# ------------------------------------------------------------------ objects
def obj(name, verts, faces, mat, region, w='auto', mir=False, hp=False, smooth=True, sharp=34, keep=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts], [], [tuple(f) for f in faces]); me.validate(); me.update()
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    return reg(ob, mat, region, w, mir, hp, smooth, sharp)
def reg(ob, mat, region, w='auto', mir=False, hp=False, smooth=True, sharp=34):
    me = ob.data; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6); bmesh.ops.dissolve_degenerate(bm, dist=1e-7, edges=bm.edges); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces: f.smooth = smooth
    for e in bm.edges: e.smooth = not (len(e.link_faces) == 2 and e.calc_face_angle(0) > rad(sharp))
    bm.to_mesh(me); bm.free(); ob.data.materials.clear(); ob.data.materials.append(bpy.data.materials.get(mat) or bpy.data.materials.new(mat))
    PARTS.append(dict(ob=ob, region=region, mat=mat, w=w, mir=mir, hp=hp)); return ob
def bevelmod(ob, w, seg=1, ang=28):
    bm = bmesh.new(); bm.from_mesh(ob.data); es = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > rad(ang)]
    bmesh.ops.bevel(bm, geom=es, offset=w, segments=seg, profile=.6, affect='EDGES', clamp_overlap=True); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    for f in bm.faces: f.smooth = True
    for e in bm.edges: e.smooth = not (len(e.link_faces) == 2 and e.calc_face_angle(0) > rad(34))
    bm.to_mesh(ob.data); bm.free(); return ob
def xform(ob, M): ob.data.transform(M); ob.data.update(); return ob

# ------------------------------------------------------------------ surfaces
class Surf:
    def __init__(s, verts, faces):
        s.v = [V(v) for v in verts]; s.f = [tuple(f) for f in faces]; s.bvh = BVHTree.FromPolygons(s.v, s.f); N = [V((0, 0, 0)) for _ in s.v]
        for f in s.f:
            p = [s.v[i] for i in f]; n = (p[2] - p[0]).cross(p[-1] - p[1]) if len(f) > 3 else (p[1] - p[0]).cross(p[2] - p[0])
            for i in f: N[i] += n
        s.n = [n.normalized() if n.length else V((0, 0, 1)) for n in N]
    def nrm(s, p, fi):
        t = V((0, 0, 0))
        for i in s.f[fi]: t += s.n[i] / ((s.v[i] - p).length + 1e-5)
        return t.normalized()
    def ray(s, o, d):
        h = s.bvh.ray_cast(V(o), V(d))
        if h[0] is None: h = s.bvh.find_nearest(V(o) + V(d) * V(o).length * .9)
        n = s.nrm(h[0], h[2]); return h[0], (n if n.dot(V(d)) < .25 else -n)
    def near(s, p): h = s.bvh.find_nearest(V(p)); return h[0], s.nrm(h[0], h[2])
def grid(nu, nv, closed=True, cap0=False, cap1=False):
    F = []
    for j in range(nv - 1):
        for i in range(nu if closed else nu - 1): k = (i + 1) % nu; F.append((j * nu + i, j * nu + k, (j + 1) * nu + k, (j + 1) * nu + i))
    if cap0: F.append(tuple(range(nu))[::-1])
    if cap1: F.append(tuple(range((nv - 1) * nu, nv * nu)))
    return F
def loftz(zs, a, f, b, n=2.2, cx=0., nu=96, disp=None):
    """rings at heights zs: half width a(z), front y f(z), back y b(z); th=0 front, +90deg = +X"""
    zs = np.asarray(zs, float); th = np.arange(nu) / nu * 2 * pi; P = []
    for z in zs:
        A, Fv, Bv = float(a(z)), float(f(z)), float(b(z)); c = (Fv + Bv) / 2; h = (Bv - Fv) / 2; e = 2 / (n(z) if callable(n) else n); X = cx(z) if callable(cx) else cx
        sn, cs = np.sin(th), np.cos(th); x = X + A * np.sign(sn) * np.abs(sn)**e; y = c - h * np.sign(cs) * np.abs(cs)**e; q = np.stack([x, y, np.full_like(x, z)], 1)
        if disp is not None: r = np.stack([sn, -cs, 0 * sn], 1); q = q + r * disp(th, z, x - X, y)[:, None]
        P.append(q)
    return np.concatenate(P), grid(nu, len(zs))
def loftaxis(p0, p1, up, ts, R, nu=40, off=None):
    """limb along p0->p1: R(t, phi) radius, phi=0 at `up`, phi=90deg toward up x axis. ts in 0..1 of the axis (may overshoot)"""
    p0, p1 = V(p0), V(p1); ax = (p1 - p0).normalized(); up = (V(up) - ax * ax.dot(V(up))).normalized(); sd = up.cross(ax); P = []; L = (p1 - p0).length
    for t in ts:
        c = p0 + ax * (L * t) + (off(t) if off else V((0, 0, 0)))
        for i in range(nu): ph = 2 * pi * i / nu; P.append(c + (up * math.cos(ph) + sd * math.sin(ph)) * R(t, ph))
    return P, grid(nu, len(ts))
def remesh(name, objs, vox, smooth=4, tris=None):
    """organic union of overlapping closed meshes"""
    vs, fs = [], []
    for P, F in objs: o = len(vs); vs += [tuple(p) for p in P]; fs += [tuple(i + o for i in f) for f in F]
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.objects.active = ob
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    m = ob.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = vox; m = ob.modifiers.new('s', 'CORRECTIVE_SMOOTH' if False else 'SMOOTH'); m.factor = .5; m.iterations = smooth
    if tris: m = ob.modifiers.new('d', 'DECIMATE'); m.ratio = 1.0; ob['t'] = tris
    dg = bpy.context.evaluated_depsgraph_get(); n = sum(len(p.vertices) - 2 for p in ob.evaluated_get(dg).data.polygons)
    if tris: ob.modifiers['d'].ratio = min(1, tris / max(n, 1))
    dg = bpy.context.evaluated_depsgraph_get(); me2 = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); ob.modifiers.clear(); ob.data = me2; return ob
def surf_of(ob): return Surf([v.co.copy() for v in ob.data.vertices], [tuple(p.vertices) for p in ob.data.polygons])

# ------------------------------------------------------------------ views: 2D (metres) -> ray
def vfront(p): return (p[0], -1, p[1]), (0, 1, 0)
def vback(p): return (p[0], 1, p[1]), (0, -1, 0)
def vleft(p): return (1, p[0], p[1]), (-1, 0, 0)
def vtop(p): return (p[0], p[1], 3), (0, 0, -1)
def vcyl(p0, p1, up, R0):
    """2D = (arc metres at radius R0, metres along the axis). arc 0 = `up`; positive arc toward up x axis"""
    p0, p1 = V(p0), V(p1); ax = (p1 - p0).normalized(); up = (V(up) - ax * ax.dot(V(up))).normalized(); sd = up.cross(ax)
    def f(p): a = p[0] / R0; r = up * math.cos(a) + sd * math.sin(a); return p0 + ax * p[1] + r * .4, -r
    f.R0 = R0; return f
def on(S, view, p, h=0.): o, d = view(p); q, n = S.ray(o, d); return q + n * h, n

# ------------------------------------------------------------------ 2D outline tools
def area2(P): return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])) / 2
def ccw(P): P = [V((p[0], p[1])) for p in P]; return P if area2(P) > 0 else P[::-1]
def inset(P, d):
    N = len(P); out = []
    for i in range(N):
        a, b, c = P[i - 1], P[i], P[(i + 1) % N]; u = (b - a); w = (c - b); u = u.normalized() if u.length > 1e-9 else w.normalized(); w = w.normalized() if w.length > 1e-9 else u; n1 = V((-u.y, u.x)); n2 = V((-w.y, w.x)); m = n1 + n2
        m = m.normalized() if m.length > 1e-6 else n1; out.append(b + m * (d / max(.45, m.dot(n1))))
    return out
def rnd(P, r, n=3):
    """round the corners of a polygon"""
    P = ccw(P); out = []; N = len(P)
    for i in range(N):
        a, b, c = P[i - 1], P[i], P[(i + 1) % N]; q = min(r, (a - b).length * .45, (c - b).length * .45); s = b + (a - b).normalized() * q; e = b + (c - b).normalized() * q
        out += [s.lerp(b, t).lerp(b.lerp(e, t), t) for t in (k / n for k in range(n + 1))]
    return out
def mirh(H):
    """half outline (x>=0 side, starts and ends on the centre line) -> full symmetric outline"""
    return list(H) + [(-x, y) for x, y in reversed(H) if abs(x) > 1e-6]
def strip2(P, w, w1=None):
    P = [V(p) for p in P]; L, R = [], []; n = len(P)
    for i, p in enumerate(P):
        t = (P[min(n - 1, i + 1)] - P[max(0, i - 1)]).normalized(); q = V((-t.y, t.x)) * ((w if w1 is None else w + (w1 - w) * i / (n - 1)) / 2); L.append(p + q); R.append(p - q)
    return L + R[::-1]
def offs(P, d):
    P = [V(p) for p in P]; n = len(P); out = []
    for i, p in enumerate(P): t = (P[min(n - 1, i + 1)] - P[max(0, i - 1)]).normalized(); out.append(p + V((-t.y, t.x)) * d)
    return out
def fill2(B, res):
    """triangulate outline B with interior points every res -> pts, tris"""
    n = len(B); xs = [p.x for p in B]; ys = [p.y for p in B]; I = []; j = 0; y = min(ys) + res * .5
    def inside(q):
        c = False
        for a, b in zip(B, B[1:] + B[:1]):
            if (a.y > q.y) != (b.y > q.y) and q.x < (b.x - a.x) * (q.y - a.y) / (b.y - a.y) + a.x: c = not c
        return c
    def far(q): return all((q - a - (b - a) * max(0, min(1, (q - a).dot(b - a) / max((b - a).length_squared, 1e-12)))).length > res * .5 for a, b in zip(B, B[1:] + B[:1]))
    while y < max(ys):
        x = min(xs) + (res * .5 if j % 2 else 0)
        while x < max(xs):
            q = V((x, y))
            if inside(q) and far(q): I.append(q)
            x += res
        y += res * .87; j += 1
    r = delaunay_2d_cdt(B + I, [(i, (i + 1) % n) for i in range(n)], [], 1, 1e-7); return r[0], [tuple(f) for f in r[2]]

# ------------------------------------------------------------------ builders
def plate(name, S, view, P, h, mat, region, bev=.0012, lift=0., res=.012, edge=None, crown=0., sink=.002, w='auto', mir=False, hp=False, seg=1, hf=None, sharp=34):
    """raised panel with a chamfered (seg=1) or rolled (seg>1) rim. hf(u,v) adds extra height"""
    B = ccw(P); B = ccw(resample([(p.x, p.y, 0) for p in B], edge or res, True)); B = [p for i, p in enumerate(B) if (p - B[i - 1]).length > 1e-6]; rings = [(B, -sink), (B, h - bev)]
    for k in range(1, seg + 1): a = k / seg * pi / 2; rings.append((inset(B, bev * (1 - math.cos(a)) if seg > 1 else bev), h - bev + bev * (math.sin(a) if seg > 1 else 1)))
    vs, fs = [], []; n = len(B); ext = hf or (lambda u, v: 0)
    for R, hh in rings:
        for p in R: q, nn = on(S, view, p); vs.append(q + nn * (lift + hh + (ext(p.x, p.y) if hh > 0 else 0)))
    for r in range(len(rings) - 1): fs += [(r * n + i, r * n + (i + 1) % n, (r + 1) * n + (i + 1) % n, (r + 1) * n + i) for i in range(n)]
    T = rings[-1][0]; pts, tr = fill2(T, res); o = len(vs)
    for p in pts:
        q, nn = on(S, view, p); e = 0
        if crown: d = min((V(p) - a - (b - a) * max(0, min(1, (V(p) - a).dot(b - a) / max((b - a).length_squared, 1e-12)))).length for a, b in zip(T, T[1:] + T[:1])); e = crown * (1 - math.exp(-d / .012))
        vs.append(q + nn * (lift + h + e + ext(p[0], p[1])))
    fs += [tuple(i + o for i in f) for f in tr]; ob = obj(name, vs, fs, mat, region, w, mir, hp, sharp=sharp)
    return ob
def strap(name, S, view, P, wd, h, mat, region, smooth=4, w1=None, **k):
    Q = [V((q.x, q.y)) for q in catmull([(p[0], p[1], 0) for p in P], smooth)] if smooth and len(P) > 2 else [V(p) for p in P]; k.setdefault('bev', min(.0012, h * .5)); k.setdefault('res', max(.006, wd * .6)); k.setdefault('edge', .009)
    return plate(name, S, view, strip2(Q, wd, w1), h, mat, region, **k)
def band(name, S, view, t, prof, mat, region, arc=None, n=48, **k):
    """closed band round a limb: t(a) axis position at angle a, prof = [(dt, height)...] cross-section"""
    vs = []; full = arc is None; a0, a1 = (0, 2 * pi) if full else arc; m = len(prof); N = n if full else n + 1
    for i in range(N):
        a = a0 + (a1 - a0) * i / n; c = t(a) if callable(t) else t
        for dt, hh in prof: q, nn = on(S, view, (a * view.R0, c + dt)); vs.append(q + nn * hh)
    fs = [((i % N) * m + j, (i % N) * m + (j + 1), ((i + 1) % N) * m + (j + 1), ((i + 1) % N) * m + j) for i in range(N if full else n) for j in range(m - 1)]
    if not full: fs += [tuple(range(m)), tuple(range(n * m, n * m + m))[::-1]]
    return obj(name, vs, fs, mat, region, **k)
def rollprof(w, h, n=6, base=-.001): return [(-w / 2, base)] + [(-w / 2 * math.cos(pi * i / n), h * math.sin(pi * i / n)**.7 if 0 < i < n else 0.0) for i in range(n + 1)] + [(w / 2, base)]
def flatprof(w, h, b=.001, base=-.001): return [(-w / 2, base), (-w / 2, h - b), (-w / 2 + b, h), (w / 2 - b, h), (w / 2, h - b), (w / 2, base)]
def tube3(name, P, r, mat, region, seg=6, closed=False, caps=True, rf=None, **k):
    P = [V(p) for p in P]; n = len(P); vs, fs = [], []; pn = None
    for i, p in enumerate(P):
        t = ((P[(i + 1) % n] if closed or i < n - 1 else p) - (P[i - 1] if closed or i else p)).normalized()
        if pn is None: pn = t.cross(V((0, 0, 1)) if abs(t.z) < .9 else V((1, 0, 0))).normalized()
        pn = (pn - t * pn.dot(t)).normalized(); b = t.cross(pn); R = r * (rf(i / (n - 1)) if rf else 1)
        vs += [p + (pn * math.cos(2 * pi * j / seg) + b * math.sin(2 * pi * j / seg)) * R for j in range(seg)]
    for i in range(n if closed else n - 1):
        for j in range(seg): a = i * seg; c = ((i + 1) % n) * seg; fs.append((a + j, a + (j + 1) % seg, c + (j + 1) % seg, c + j))
    if caps and not closed: fs += [tuple(range(seg))[::-1], tuple(range((n - 1) * seg, n * seg))]
    k.setdefault('sharp', 80); return obj(name, vs, fs, mat, region, **k)
def line(S, view, P, h=0., step=.006, smooth=0, closed=False):
    Q = catmull([(p[0], p[1], 0) for p in P], smooth, closed) if smooth else [V((p[0], p[1], 0)) for p in P]; return [on(S, view, p, h)[0] for p in resample(Q, step, closed)]
def merge(name, obs, **kw):
    """join several parts that share material/region into one part"""
    d = next(p for p in PARTS if p['ob'] is obs[0]); vs, fs = [], []; sh = set()
    for o in obs:
        n = len(vs); vs += [v.co.copy() for v in o.data.vertices]; fs += [tuple(i + n for i in p.vertices) for p in o.data.polygons]
    for o in obs:
        i = next(i for i, p in enumerate(PARTS) if p['ob'] is o); PARTS.pop(i); bpy.data.objects.remove(o)
    a = dict(w=d['w'], mir=d['mir'], hp=d['hp']); a.update(kw); return obj(name, vs, fs, d['mat'], d['region'], **a)
def seam(name, S, view, P, mat, region, r=.0012, smooth=0, closed=False, **k): return tube3(name, line(S, view, P, r * .15, .005, smooth, closed), r, mat, region, seg=5, closed=closed, hp=True, **k)
def stitch(name, S, view, P, mat, region, ln=.0042, gap=.0026, r=.0007, smooth=0, closed=False, lift=.0003, **k):
    """row of thread stitches (bake-only)"""
    L = line(S, view, P, lift, .0012, smooth, closed); L = L + ([L[0]] if closed else []); vs, fs = [], []; acc = 0.; cur = []
    def flush():
        if len(cur) < 2: return
        a, b = cur[0], cur[-1]; t = (b - a).normalized(); _, n = S.near((a + b) / 2); s = t.cross(n).normalized(); o = len(vs)
        for p, q in ((a, .35), (a.lerp(b, .25), 1), (a.lerp(b, .75), 1), (b, .35)): vs.extend([p + s * r * q - n * r, p + s * r * .6 * q + n * r * q, p - s * r * .6 * q + n * r * q, p - s * r * q - n * r])
        for j in range(3): fs.extend([(o + j * 4 + i, o + j * 4 + (i + 1) % 4, o + j * 4 + 4 + (i + 1) % 4, o + j * 4 + 4 + i) for i in range(4)])
        fs.extend([(o, o + 1, o + 2, o + 3), (o + 12, o + 13, o + 14, o + 15)])
    on_ = True
    for a, b in zip(L, L[1:]):
        if on_: cur.append(a)
        acc += (b - a).length
        if acc >= (ln if on_ else gap): flush() if on_ else None; cur = []; on_ = not on_; acc = 0.
    k.setdefault('w', 'auto'); return obj(name, vs, fs, mat, region, hp=True, **k) if vs else None
def dbl(name, S, view, P, region, mat='thread', piping='leather_dk', d=.0038, smooth=0, closed=False, both=True, r=.0013, **k):
    """double-stitched seam: raised piping with a stitch row on each side"""
    if piping: seam(name + '_p', S, view, P, piping, region, r, smooth, closed, **k)
    Q = [V((q.x, q.y)) for q in catmull([(p[0], p[1], 0) for p in P], smooth, closed)] if smooth else [V((p[0], p[1])) for p in P]
    for i, s in enumerate((1, -1) if both else (1,)):
        R = offs(Q, d * s) if not closed else inset(ccw(Q), d * s); stitch(f'{name}_s{i}', S, view, R, mat, region, closed=closed, **k)
def frame(S, view, p, ang=0., lift=0.):
    """matrix at a surface point: X along the 2D direction `ang`, Z = outward normal"""
    q, n = on(S, view, p, lift); e = 1e-3; q2, _ = on(S, view, (p[0] + math.cos(ang) * e, p[1] + math.sin(ang) * e), lift); x = (q2 - q); x = (x - n * x.dot(n)).normalized(); y = n.cross(x); return Matrix(((x.x, y.x, n.x, q.x), (x.y, y.y, n.y, q.y), (x.z, y.z, n.z, q.z), (0, 0, 0, 1)))
def lathe(name, M, prof, mat, region, seg=16, **k):
    """(r, h) profile turned about the frame's Z"""
    vs, fs = [], []; m = len(prof)
    for r, h in prof: vs += [M @ V((r * math.cos(2 * pi * i / seg), r * math.sin(2 * pi * i / seg), h)) for i in range(seg)]
    for j in range(m - 1): fs += [(j * seg + i, j * seg + (i + 1) % seg, (j + 1) * seg + (i + 1) % seg, (j + 1) * seg + i) for i in range(seg)]
    if prof[-1][0] > 1e-6: fs.append(tuple(range((m - 1) * seg, m * seg)))
    return obj(name, vs, fs, mat, region, **k)
def rivet(name, S, view, p, r, mat, region, lift=0., seg=8, hp=False, **k): return lathe(name, frame(S, view, p, 0, lift), [(r, -.0006), (r, r * .25), (r * .78, r * .6), (r * .4, r * .82), (0, r * .9)], mat, region, seg, hp=hp, **k)
def screw(name, M, r, mat, region, hp=True, **k):
    a = lathe(name, M, [(r, -.0005), (r, r * .3), (r * .85, r * .45), (0, r * .45)], mat, region, 14, hp=hp, **k); s = r * .75; t = r * .13; z = r * .5
    obj(name + '_x', [M @ V(p) for p in ((-s, -t, z), (s, -t, z), (s, t, z), (-s, t, z))], [(0, 1, 2, 3)], 'cavity', region, hp=hp, **k); return a
def fbox(name, M, sx, sy, sz, mat, region, z0=0., bev=.0008, taper=1., **k):
    vs = [M @ V((x * sx / 2 * t, y * sy / 2 * t, z)) for z, t in ((z0, 1), (z0 + sz, taper)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    ob = obj(name, vs, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat, region, **k)
    return bevelmod(ob, bev) if bev else ob
def ringrect(name, M, sx, sy, r, mat, region, seg=6, cr=.2, **k):
    """rounded-rectangle wire frame (buckle / D ring) in the frame's XY plane"""
    c = min(sx, sy) * cr; P = []
    for cx, cy, a0 in ((sx / 2 - c, sy / 2 - c, 0), (-sx / 2 + c, sy / 2 - c, 90), (-sx / 2 + c, -sy / 2 + c, 180), (sx / 2 - c, -sy / 2 + c, 270)): P += [M @ V((cx + c * math.cos(rad(a0 + a)), cy + c * math.sin(rad(a0 + a)), r * .6)) for a in (0, 30, 60, 90)]
    return tube3(name, P, r, mat, region, seg, closed=True, **k)
def eyelet(name, M, r, mat, region, hp=False, seg=10, **k): return lathe(name, M, [(r * 1.0, -.0008), (r * 1.0, r * .25), (r * .82, r * .5), (r * .55, r * .35), (r * .5, -.0004)], mat, region, seg, hp=hp, **k)
def lace(name, S, view, L, Rr, r, region, cord='cord', eye='steel', lift=.002, er=.0034, bars=True, w='auto', mir=False, hp=False, elift=.0002):
    """criss-cross lacing between two rows of 2D points"""
    out = []
    for i, p in enumerate(list(L) + list(Rr)): out.append(eyelet(f'{name}_e{i}', frame(S, view, p, 0, elift), er, eye, region, w=w, mir=mir, hp=False, seg=8))
    def seg_(a, b, k, hi):
        A, B = V(a), V(b); P = []
        for j in range(7): t = j / 6; P.append(on(S, view, A.lerp(B, t), lift * (.3 if j in (0, 6) else 1) + hi * math.sin(pi * t) * r * 1.9)[0])
        return tube3(f'{name}_c{k}', P, r, cord, region, 5, w=w, mir=mir, hp=hp)
    c = []; n = min(len(L), len(Rr))
    for i in range(n - 1): c += [seg_(L[i], Rr[i + 1], f'{i}a', 0), seg_(Rr[i], L[i + 1], f'{i}b', 1)]
    if bars: c += [seg_(L[0], Rr[0], 'b0', .4), seg_(L[-1], Rr[-1], 'b1', .4)]
    merge(name + '_eyes', out); return merge(name + '_cord', c)
def faceloft(name, secs, mat, region, bev=.002, seg=1, cap=True, **k):
    """hard-surface loft through polygon sections (same point count)"""
    m = len(secs[0]); vs = [p for s in secs for p in s]; fs = grid(m, len(secs), True, cap, cap); ob = obj(name, vs, fs, mat, region, **k); return bevelmod(ob, bev, seg) if bev else ob
def buckle(name, S, view, p, ang, wd, lift, region, mat='steel', sz=1., **k):
    """frame + prong + keeper on a strap of width wd running along ang"""
    M = frame(S, view, p, ang, lift); a = ringrect(name + '_f', M, wd * .95 * sz, wd * 1.35, .0013 * sz, mat, region, **k); b = tube3(name + '_g', [M @ V((-wd * .48 * sz, 0, .0012)), M @ V((0, 0, .0026)), M @ V((wd * .55 * sz, 0, .0016))], .001 * sz, mat, region, 5, **k); return merge(name, [a, b])
