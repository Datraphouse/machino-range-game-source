from mathutils import Vector
# JOHN'S IRON heavy revolver (game id jir, build id jrx). Traced through the solved photo camera (refcam/jrx_vp.py) on Rare Grade/John's Iron.jpg. Maker marks are our own.
# Moving: Cylinder, Trigger.
_h = open(os.path.join(_d, 'tmi_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]; _h = _h[_h.index('_p0 ='):]
exec(_h.replace("'tmi_vp.py'", "'jrx_vp.py'"))
R, ZT = 15.5, 0.0
import numpy as _np
YC, YS, YB, YL, YP, YV, YR_, YG, YO, YK = 20.0, 19.0, 21.0, 18.0, 24.0, 23.0, 20.0, 13.0, 16.6, 15.5
_ct1 = cut
def cut(o, *cs, op='DIFFERENCE'):                                                         # booleans copy the slot NUMBER, so line the cutter's slots up with the body's: cut floors get their own colour
    for c in cs:
        m = c.data.materials[0] if len(c.data.materials) else None
        if m is None or op != 'DIFFERENCE': continue
        L = list(o.data.materials)
        if m not in L: o.data.materials.append(m); L.append(m)
        k = L.index(m); c.data.materials.clear(); [c.data.materials.append(q) for q in L]; c.data.polygons.foreach_set('material_index', [k] * len(c.data.polygons)); c.data.update()
    return _ct1(o, *cs, op=op)
_yp0, _rc0 = yprism, rcut
def yprism(Q, y0, y1, m): return fix_(mat(_yp0(Q, y0, y1, m), m))                         # the cutter keeps its own colour on the cut floor
def rcut(L, r0, r1, m): return mat(_rc0(L, r0, r1, m), m)
def txr(st, a, b, Y, s, m, h):                                                            # text whose baseline follows the traced slope
    p, q = CAM.at_y(*a, Y), CAM.at_y(*b, Y); w = math.hypot(q[0] - p[0], q[1] - p[1]); e = CAM.proj(p[0] - w, Y, p[1]); o = tx(st, a, e, Y, s, m, h); an = math.atan2(q[1] - p[1], p[0] - q[0]); c = at3(p[0], 0, p[1]); d = at3(p[0] - 1, 0, p[1]).x - c.x
    for w_ in o.data.vertices: dx, dz = (w_.co.x - c.x) * d, w_.co.z - c.z; w_.co.x = c.x + (dx * math.cos(an) - dz * math.sin(an)) * d; w_.co.z = c.z + dx * math.sin(an) + dz * math.cos(an)
    return o
def hs(H): return H + [(-y, z) for y, z in H[::-1]]
def hull(P_, m):                                                                          # convex hull of (u, v, y) points, mirrored left/right
    b = bmesh.new()
    for u, v, y in P_:
        p = at_px(u, v, y)
        for s in (1, -1): b.verts.new(mir(p, s))
    r_ = bmesh.ops.convex_hull(b, input=b.verts); bmesh.ops.delete(b, geom=list({g for g in r_['geom_interior'] + r_['geom_unused'] if isinstance(g, bmesh.types.BMVert)}), context='VERTS'); bmesh.ops.dissolve_limit(b, angle_limit=.02, verts=b.verts, edges=b.edges); me = bpy.data.meshes.new('hull'); b.to_mesh(me); b.free(); o = bpy.data.objects.new('hull', me); bpy.context.collection.objects.link(o); return fix_(mat(o, m))
_B = _np.array([CAM.X, CAM.Y, CAM.Z]); _O = -_B @ CAM.T
def onc(u, v, r):                                                                         # photo px -> (x, angle) on a round body, angle from the near side upwards
    d = _B @ CAM.ray(u, v); a = d[1] ** 2 + d[2] ** 2; b = _O[1] * d[1] + _O[2] * d[2]; c = _O[1] ** 2 + _O[2] ** 2 - r * r; t = (-b - math.sqrt(max(0, b * b - a * c))) / a; q = _O + d * t; return float(q[0]), math.atan2(q[2], q[1])
def rs(xa, xb, a0, a1, r, k, n=5):                                                        # rounded slot in (x, angle); k = corner radius mm
    h = k / r; c = [(xa - k, a1 - h, 90, 0), (xa - k, a0 + h, 0, -90), (xb + k, a0 + h, -90, -180), (xb + k, a1 - h, 180, 90)]; return [(x + k * math.cos(math.radians(t0 + (t1 - t0) * i / n)), a + h * math.sin(math.radians(t0 + (t1 - t0) * i / n))) for x, a, t0, t1 in c for i in range(n + 1)]
def arcs(t):                                                                              # angle from the top (deg) -> both sides
    a = math.radians(90 - t); return [a, math.pi - a]
def field(T, P_, s, m, du, dv, r, h, sl, sk=.62):
    def inn(u, v):
        c = False; n = len(P_)
        for i in range(n):
            (a, b), (c_, d) = P_[i], P_[(i + 1) % n]
            if (b > v) != (d > v) and u < (c_ - a) * (v - b) / (d - b) + a: c = not c
        return c
    us = [q[0] for q in P_]; vs = [q[1] for q in P_]; out = []; j = 0; v = min(vs)
    while v < max(vs):
        u = min(us) + (du / 2 if j % 2 else 0)
        while u < max(us):
            w = v + sl * (u - min(us))
            if all(inn(u + a * r, w + b * r) for a, b in ((1.1, 0), (-1.1, 0), (0, 1.1), (0, -1.1))):
                k = [hit(T, u + a * r, w + b * r) for a, b in ((-1, 0), (0, -sk), (1, 0), (0, sk))]
                if all(e[0] is not None for e in k) and max((k[0][0] - e[0]).length for e in k) < r * 3: n = k[0][1]; k = [e[0] for e in k]; c0 = sum(k, Vector()) / 4; V = [tuple(mir(e, s)) for e in k] + [tuple(mir(c0 + (e - c0) * .5 + n * h, s)) for e in k]; out.append(fix_(_mesh('st', V, [(4, 5, 6, 7)] + [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)], m)))
            u += du
        v += dv; j += 1
    return out

def densc(L, k=9.0): return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for a, b in zip(L, L[1:] + L[:1]) for n in [max(1, int(math.dist(a, b) / k))] for i in range(n)]
def bar(L, Y, ch, m, r=1.0, y=0.0): return cq(L, Y, Y, ch, m, r=r)
def hose(L, r, m, rid=0.0, per=3.0, n=12, step=2.0):                                      # smooth tube through (u, v, y) points; rid = height of the coil ridges
    A = [at_px(*q) for q in L]; A = [A[0] * 2 - A[1]] + A + [A[-1] * 2 - A[-2]]; C = []
    for i in range(1, len(A) - 2):
        a, b, c, d = A[i - 1:i + 3]; k = max(2, int((c - b).length / step))
        for j in range(k + (i == len(A) - 3)): t = j / k; C.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    V = []; F = []; N = None; D = 0
    for i, p in enumerate(C):
        T = (C[min(i + 1, len(C) - 1)] - C[max(i - 1, 0)]).normalized(); N = (N - T * N.dot(T)).normalized() if N else T.orthogonal().normalized(); B_ = T.cross(N); D += (p - C[i - 1]).length if i else 0; q = r + (rid if int(D / (per / 2)) % 2 else 0)
        V += [tuple(p + (N * math.cos(2 * math.pi * k / n) + B_ * math.sin(2 * math.pi * k / n)) * q) for k in range(n)]
    for i in range(len(C) - 1): F += [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for k in range(n)]
    F += [tuple(range(n))[::-1], tuple(range((len(C) - 1) * n, len(C) * n))]; return fix_(_mesh('hose', V, F, m))
def twin_(o, s=-1):                                                                       # mirrored copy on the far side
    q = o.copy(); q.data = o.data.copy(); bpy.context.collection.objects.link(q)
    for v in q.data.vertices: v.co.y *= -1
    q.data.flip_normals(); return q
def rod(u0, u1, vt, vb, u, m, y=0.0, k=0.0, n=40):                                        # round bar along the bore through the silhouette (vt, vb) seen at u
    a, b = Zn(u, vt, y), Zn(u, vb, y); z, r = (a + b) / 2, abs(a - b) / 2 + k; x0, x1 = Xn(u0, (vt + vb) / 2, y), Xn(u1, (vt + vb) / 2, y); return lx(y, z, [(x0, .5), (x0, r - .8), (x0 - .8, r), (x1 + .8, r), (x1, r - .8), (x1, .5)], m, n)
def paint(T, rows, s, m, h=.12, nu=4, nv=4):                                              # painted band: rows of (u left, u right, v[, v right]) draped on the body
    R = []; V = []
    for a, b in zip(rows, rows[1:]): R += [[a[k] + (b[k] - a[k]) * j / nv if k < 3 else (a[3] if len(a) > 3 else a[2]) + ((b[3] if len(b) > 3 else b[2]) - (a[3] if len(a) > 3 else a[2])) * j / nv for k in range(4)] for j in range(nv)]
    a = rows[-1]; R.append([a[0], a[1], a[2], a[3] if len(a) > 3 else a[2]]); L = None; F = []
    for r in R:
        for i in range(nu + 1):
            e = hit(T, r[0] + (r[1] - r[0]) * i / nu, r[2] + (r[3] - r[2]) * i / nu); V.append(None if e[0] is None else tuple(mir(e[0] + e[1] * h, s)))
    n = nu + 1
    for j in range(len(R) - 1):
        for i in range(nu):
            q = [j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i]
            if all(V[k] is not None for k in q) and max((Vector(V[q[0]]) - Vector(V[k])).length for k in q[1:]) < 25: F.append(q if s > 0 else q[::-1])
    return _mesh('pt', [v or (0, 0, 0) for v in V], F, m) if F else None
def hexp(u, v, w, h): return [(u - w, v + .09 * w), (u - w / 2, v - h + .045 * w), (u + w / 2, v - h - .045 * w), (u + w, v - .09 * w), (u + w / 2, v + h - .045 * w), (u - w / 2, v + h + .045 * w)]
BZ = -40.2
XU = lambda u, v=350, y=0: Xn(u, v, y)
def cr(L, n=2, k=.25):                                                                     # corner-cut smoothing of a closed px outline (short corners only)
    for _ in range(n): L = [q for a, b in zip(L, L[1:] + L[:1]) for d in [math.dist(a, b)] for t in [min(k, 6.0 / max(d, .01))] for q in ((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), (b[0] - (b[0] - a[0]) * t, b[1] - (b[1] - a[1]) * t))]
    return L
def dome(W, zt, zb, h, n=9, p=.75): return hs([(W * math.sin(math.pi / 2 * i / n) ** p, zt - h + h * math.cos(math.pi / 2 * i / n) ** p) for i in range(1, n + 1)] + [(W, zb + 2), (W - 2, zb)])
def vloft(ST, m, n=44, e=.62):                                                               # rounded upright body: (v, u front, u back, half width) rings
    V = []; F = []; g = lambda c: math.copysign(abs(c) ** e, c)
    for v, u0, u1, W in ST:
        a, b = (Xn(u0, v, 0), Zn(u0, v, 0)), (Xn(u1, v - .06 * (u1 - u0), 0), Zn(u1, v - .06 * (u1 - u0), 0))
        for i in range(n): t = 2 * math.pi * i / n; k = (1 - g(math.cos(t))) / 2; V.append(tuple(at3(a[0] + (b[0] - a[0]) * k, W * g(math.sin(t)), a[1] + (b[1] - a[1]) * k)))
    for j in range(len(ST) - 1): F += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    F += [tuple(range(n))[::-1], tuple(range((len(ST) - 1) * n, len(ST) * n))]; return fix_(_mesh('vl', V, F, m))
def ycm(a, b, r, s, y0, y1, m, n=48): return lathe3(at3(a, s * y0, b), at3(a, s * y1, b), [(0, .3), (0, r), (.9, r), (1, r - .4), (1, .3)], m, n)
def oncz(u, v, r, zc):                                                                    # px -> (x, angle) on a round body whose axis is at height zc
    d = _B @ CAM.ray(u, v); o1, o2 = _O[1], _O[2] - zc; a = d[1] ** 2 + d[2] ** 2; b = o1 * d[1] + o2 * d[2]; c = o1 ** 2 + o2 ** 2 - r * r; t = (-b - math.sqrt(max(0, b * b - a * c))) / a; q = _O + d * t; return float(q[0]), math.atan2(q[2] - zc, q[1])
def Us(o_, i_): return o_ + [(-y, z) for y, z in o_[::-1]] + [(-y, z) for y, z in i_] + i_[::-1]
def ipl(L, x): return float(_np.interp(-x, [-q[0] for q in L], [q[1] for q in L]))
def sqr(W, zt, zb, e=.66, n=48):
    g = lambda c: math.copysign(abs(c) ** e, c); return [(W * g(math.cos(2 * math.pi * i / n)), (zt + zb) / 2 + (zt - zb) / 2 * g(math.sin(2 * math.pi * i / n))) for i in range(n)]
def addp(p, *q):
    for o in q: p += [o] if o is not None else []
def inside(P, u, v):
    c = False
    for (a, b), (d, e) in zip(P, P[1:] + P[:1]):
        if (b > v) != (e > v) and u < (d - a) * (v - b) / (e - b) + a: c = not c
    return c
def bar(a, b, r, m, n=12): return lathe3(at3(*a), at3(*b), [(0, .2), (0, r), (1, r), (1, .2)], m, n)
def sol(y, z, x0, x1, r, m, n=48): return xprism([(y + r * math.cos(2 * math.pi * i / n), z + r * math.sin(2 * math.pi * i / n)) for i in range(n)], x0, x1, m)
def hatch(P, Y, s, m, step, ang, r, h=.05):                                                 # parallel raised threads clipped to a traced outline
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang)); cu = sum(q[0] for q in P) / len(P); cv = sum(q[1] for q in P) / len(P); R_m = max(math.hypot(q[0] - cu, q[1] - cv) for q in P); out = []; k = -int(R_m / step)
    while k * step <= R_m:
        run = []
        for i in range(int(2 * R_m) + 1):
            t = i - R_m; u, v = cu + t * ca - k * step * sa, cv + t * sa + k * step * ca
            if inside(P, u, v): run.append((u, v))
            else:
                if len(run) > 3: out.append(Lz([run[0], run[-1]], Y, s, m, r))
                run = []
        if len(run) > 3: out.append(Lz([run[0], run[-1]], Y, s, m, r))
        k += 1
    return [q for q in out if q is not None]
def hexes(P, Y, s, m, R, r):
    out = []; us = [q[0] for q in P]; vs = [q[1] for q in P]; i = 0; u = min(us)
    while u < max(us):
        v = min(vs) + (R * .866 if i % 2 else 0)
        while v < max(vs):
            c = [(u + R * .9 * math.cos(math.pi / 3 * k), v + R * .9 * math.sin(math.pi / 3 * k)) for k in range(6)]
            if all(inside(P, *q) for q in c): out.append(Lz(c + [c[0]], Y, s, m, r))
            v += R * 1.732
        u += R * 1.5; i += 1
    return [q for q in out if q is not None]
def tri(P): return [(round(a, 3), round(b, 3)) for a, b in P]
np = _np
def flipy(o): b_ = bmesh.new(); b_.from_mesh(o.data); bmesh.ops.reverse_faces(b_, faces=b_.faces); b_.to_mesh(o.data); b_.free()
def _dup(q): c = q.copy(); c.data = q.data.copy(); bpy.context.collection.objects.link(c); return c
def joincopy(L): return join('tmp_tree', [_dup(q) for q in L])
def scan(T, P, s, m, pitch, ang, r, h=.05):                                               # diagonal lines clipped to an outline and laid on the surface
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang)); us = [q[0] for q in P]; vs = [q[1] for q in P]; cu, cv = (min(us) + max(us)) / 2, (min(vs) + max(vs)) / 2; R = math.hypot(max(us) - min(us), max(vs) - min(vs)) / 2 + 4; out = []; k = -int(R / pitch)
    while k * pitch < R:
        run = []; t = -R
        while t <= R:
            q = (cu + ca * t - sa * k * pitch, cv + sa * t + ca * k * pitch)
            if inside(P, *q): run.append(q)
            elif run: out.append(run); run = []
            t += 2.0
        if run: out.append(run)
        k += 1
    L = [lnC(T, [a[0]] + a[4:-4:8] + [a[-1]], s, m, r, h, 4) for a in out if len(a) > 3]; return [q for q in L if q]
def studs(T, P, s, m, du, dv, k=.44, h=.55):                                               # staggered diamond studs seated on a curved surface
    us = [q[0] for q in P]; vs = [q[1] for q in P]; b = bmesh.new(); j = 0; v = min(vs)
    while v < max(vs):
        u = min(us) + (du / 2 if j % 2 else 0)
        while u < max(us):
            if all(inside(P, u + a, v + c) for a, c in ((3, 0), (-3, 0), (0, 3), (0, -3))):
                C4 = [hit(T, u + a * du * k, v + c * dv * 1.0 * k)[0] for a, c in ((-1, 0), (0, 1), (1, 0), (0, -1))]; c0, n0 = hit(T, u, v)[:2]
                if c0 is not None and all(q is not None for q in C4):
                    f = lambda p: Vector((p[0], p[1] * s, p[2])); up = (n0 if n0[1] * c0[1] > 0 else -n0) * (at3(0, 1, 0) - at3(0, 0, 0)).length; base = [b.verts.new(f(q - up * .1)) for q in C4]; top = b.verts.new(f(c0 + up * h)); [b.faces.new((base[i], base[(i + 1) % 4], top)) for i in range(4)]
            u += du
        v += dv / 2; j += 1
    bmesh.ops.recalc_face_normals(b, faces=b.faces); d = bpy.data.meshes.new('stud'); b.to_mesh(d); b.free(); o = bpy.data.objects.new('stud', d); bpy.context.collection.objects.link(o); o.data.materials.append(m); return o
def ell(u, v, Y, r, n=20): x, z = CAM.at_y(u, v, Y); return [CAM.proj(x + r * math.cos(2 * math.pi * i / n), Y, z + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
def disc(u, v, Y, r, d, s, m, n=40): c = CAM.at_y(u, v, Y); return ycm(c[0], c[1], r, s, Y - d, Y, m, n)
def gear(u, v, Y, s, r0, r1, nt, th, m, rin=0, arc=None):                                 # toothed wheel facing sideways, r in mm
    c = CAM.at_y(u, v, Y); L = []
    for i in range(nt):
        a = 2 * math.pi * i / nt; w = math.pi / nt
        for f, r in ((-.95, r0), (-.55, r0), (-.38, r1), (.38, r1), (.55, r0)): L.append((c[0] + r * math.cos(a + w * f), c[1] + r * math.sin(a + w * f)))
    o = yprism(L, Y - th if s > 0 else -Y, Y if s > 0 else -Y + th, m); bevel(o, .25, 1)
    if rin: cut(o, ycm(c[0], c[1], rin, s, Y - th - 2, Y + 2, M['blk'], 48))
    return o
import random
import random
def dele(o): bpy.data.objects.remove(o, do_unlink=True)
def cmo(L, st=3.0):                                                                       # open smooth curve through px points
    A = [(2 * L[0][0] - L[1][0], 2 * L[0][1] - L[1][1])] + list(L) + [(2 * L[-1][0] - L[-2][0], 2 * L[-1][1] - L[-2][1])]; out = []
    for i in range(1, len(A) - 2):
        a, b, c, d = A[i - 1:i + 3]; n = max(1, int(math.dist(b, c) / st))
        for j in range(n): w = j / n; out.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * w + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * w * w + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * w ** 3) for k in (0, 1)))
    return out + [L[-1]]
def tube(T, path, s, m, r0, r1=None, sink=.35, n=8, st=3.0, lump=.12, bead=0):                     # raised vein: round tube lying on the skin, gaps bridged, ends drawn to a point
    r1 = r0 if r1 is None else r1; Q = [hit(T, *q) for q in cmo(path, st)]; k = [i for i, q in enumerate(Q) if q[0] is not None]
    if len(k) < 3: return None
    Q = Q[k[0]:k[-1] + 1]; k = [i - k[0] for i in k]; C = []; N = []
    for i in range(len(Q)):
        a = max(j for j in k if j <= i); b = min(j for j in k if j >= i); w = 0 if a == b else (i - a) / (b - a); C.append(Q[a][0].lerp(Q[b][0], w)); q = Q[a][1].lerp(Q[b][1], w); q = q if q.y > 0 or q.z > .3 else -q; N.append(q.normalized())
    for _ in range(2): C = [C[0]] + [(C[i - 1] + C[i] * 2 + C[i + 1]) / 4 for i in range(1, len(C) - 1)] + [C[-1]]; N = [N[0]] + [(N[i - 1] + N[i] * 2 + N[i + 1]).normalized() for i in range(1, len(N) - 1)] + [N[-1]]
    V = []; F = []; ph = R0.uniform(0, 6)
    for i, c in enumerate(C):
        T_ = (C[min(i + 1, len(C) - 1)] - C[max(i - 1, 0)]).normalized(); nn = (N[i] - T_ * N[i].dot(T_)).normalized(); bb = T_.cross(nn); w = i / (len(C) - 1); q = (r0 + (r1 - r0) * w) * (1 if not bead else .55 + .45 * math.sin(math.pi * w) ** .4) * (1 + lump * math.sin(i * .9 + ph) + lump * .7 * math.sin(i * .37 + ph * 2)); c = c + nn * q * sink
        V += [tuple(mir(c + (nn * math.cos(2 * math.pi * j / n) + bb * math.sin(2 * math.pi * j / n)) * q, s)) for j in range(n)]
    for i in range(len(C) - 1): F += [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for j in range(n)]
    F += [tuple(range(n))[::-1], tuple(range((len(C) - 1) * n, len(C) * n))]; return fix_(_mesh('vn', V, F, m))
def facemat(o, fn, m):                                                                    # recolour the faces whose normal/centre pass the test
    o.data.materials.append(m); k = len(o.data.materials) - 1; o.data.update()
    for f in o.data.polygons:
        if fn(f.normal, f.center): f.material_index = k
import random
R0 = random.Random(5); ZA, RC = -16.0, 29.0
def hxl(T, P, s, m, R, r):                                                                # honeycomb lines draped on the skin inside a photo outline
    out = []; us = [q[0] for q in P]; vs = [q[1] for q in P]; i = 0; u = min(us)
    while u < max(us):
        v = min(vs) + (R * .866 if i % 2 else 0)
        while v < max(vs):
            c = [(u + R * .92 * math.cos(math.pi / 3 * k), v + R * .92 * math.sin(math.pi / 3 * k)) for k in range(6)]
            if all(inside(P, *q) for q in c): addp(out, lnC(T, c + [c[0]], s, m, r, .02, 50))
            v += R * 1.732
        u += R * 1.5; i += 1
    return out
def badge(T, u, v, w, s, m):                                                              # own mark: hexagon frame with an anvil-star inside
    h = [(u + w * math.sin(math.pi / 3 * k), v - w * 1.12 * math.cos(math.pi / 3 * k) - .05 * w * math.sin(math.pi / 3 * k)) for k in range(6)]; q = [(u + .56 * w * math.sin(math.pi / 3 * k + .52), v - .6 * w * math.cos(math.pi / 3 * k + .52)) for k in range(6)]; out = []
    addp(out, lnC(T, h + [h[0]], s, m, .42, .03, 4), lnC(T, q + [q[0]], s, m, .26, .03, 4), *[lnC(T, [h[k], q[k]], s, m, .22, .03, 4) for k in range(6)], *[lnC(T, [h[k], q[k - 1]], s, m, .22, .03, 4) for k in range(6)]); return out
def sock(u, v, Y, r, s, ro=None):                                                         # socket-head bolt in its counterbore
    c = CAM.at_y(u, v, Y); p = [ycm(c[0], c[1], ro or r * 1.35, s, Y - 1, Y + .12, M['blk'], 32)]; p.append(lathe3(at3(c[0], s * (Y - .5), c[1]), at3(c[0], s * (Y + 1.2), c[1]), [(0, .3), (0, r), (.85, r), (1, r - .35), (1, r * .55), (.45, r * .5), (.45, .3)], M['bol'], 32)); return p
def bore(o, u, v, Y, r, d=3.0):
    c = CAM.at_y(u, v, Y)
    for s in (1, -1): cut(o, ycm(c[0], c[1], r, s, Y - d, Y + 3, M['blk'], 24))
def build_shroud():
    B, K, E, G, L = M['blu'], M['blk'], M['edg'], M['gry'], M['stl']; p = []; Y = 15.0
    o = cq([(32, 238), (268, 236), (290, 290), (318, 294), (298, 324), (318, 367), (332, 401), (118, 416)], Y, Y, 1.0, B, r=0); a, b = CAM.at_y(170, 267, Y)[1], CAM.at_y(170, 237, 10)[1]; c, d = CAM.at_y(200, 372, Y)[1], CAM.at_y(200, 409, 12)[1]
    for s in (1, -1): cut(o, xprism([(s * 15.6, a), (s * 15.6, b + 4), (s * 9.4, b + 4), (s * 10.2, b)][::s], 60, -110, M['blu2']), xprism([(s * 15.6, c), (s * 12.0, d), (s * 12.0, d - 5), (s * 15.6, d - 5)][::-s], 60, -110, M['blu']))
    cut(o, xprism(hs([(8, b - 2.6), (11.6, a - .5), (11.6, c + .5), (9, d + 3.4)]), 80, -72, K))
    SL = [[(95, 293), (100, 286), (118, 284), (122, 288), (151, 345), (149, 353), (140, 359), (128, 357), (122, 350)], [(146, 292), (152, 284), (167, 283), (173, 287), (204, 328), (202, 338), (186, 357), (181, 356), (175, 350)], [(214, 304), (218, 290), (229, 280), (234, 283), (263, 325), (264, 333), (252, 353), (248, 355), (244, 350)]]
    for S_ in SL: q = yprism([CAM.at_y(*e, Y) for e in S_], -24, 24, M['blu3']); cut(o, q)
    for u, v in ((78, 252), (109, 251), (138, 250), (167, 250), (195, 249), (223, 248)):
        for s in (1, -1): cut(o, yprism([CAM.at_y(u + e, v + f, 12.5) for e, f in ((-8, -7), (-5, -10), (0, -10), (4, -7), (10, 5), (9, 10), (4, 11), (0, 9))], min(s * 6, s * 18), max(s * 6, s * 18), K))
    for u, v in ((197, 288), (221, 348), (283, 345)): bore(o, u, v, Y, 2.0, 5)
    p.append(o); T = tree(o)
    p.append(lx(0, 0, [(-2, 8.2), (0, 8.6), (0, 10.0), (-.8, 10.5), (-250, 10.5), (-250, 8.2)], L, 64)); p.append(lx(0, 0, [(-60, .3), (-60, 8.4), (-61, 8.4), (-61, .3)], K, 32))
    for s in (1, -1):
        addp(p, lnC(T, [(54, 268), (170, 266), (240, 264)], s, E, .22, .05, 5), lnC(T, [(118, 377), (200, 373), (312, 367)], s, E, .22, .05, 5), lnC(T, [(36, 242), (56, 272), (104, 380), (117, 412)], s, E, .24, .05, 5), lnC(T, [(316, 296), (299, 324), (317, 366), (330, 399)], s, E, .22, .05, 4))
        for S_ in SL: addp(p, lnC(T, [(sum(q[0] for q in S_) / len(S_) + (a_ - sum(q[0] for q in S_) / len(S_)) * 1.07, sum(q[1] for q in S_) / len(S_) + (b_ - sum(q[1] for q in S_) / len(S_)) * 1.04) for a_, b_ in S_ + S_[:1]], s, E, .16, .04, 4))
    return J('Shroud', p)
def build_top():
    B, K, E, G, L = M['blu'], M['blk'], M['edg'], M['gry'], M['stl']; p = []; Y = 15.6
    o = cq([(239, 236), (262, 270), (270, 285), (330, 291), (438, 303), (455, 308), (470, 320), (480, 336), (487, 356), (492, 376), (560, 372), (640, 366), (700, 362), (795, 355), (803, 349), (806, 340), (806, 281), (811, 276), (995, 267), (996, 245), (988, 232), (700, 231), (560, 231), (300, 235)], Y, Y, .8, B, r=1); za, zb = CAM.at_y(260, 262, Y)[1], CAM.at_y(260, 236, 9.5)[1]; zc, zd = CAM.at_y(900, 248, Y)[1], CAM.at_y(900, 231, 9.5)[1]; xa, xb = CAM.at_y(260, 262, Y)[0], CAM.at_y(900, 248, Y)[0]
    print('TOPZ', round(za, 1), round(zb, 1), round(zc, 1), round(zd, 1))
    lin_ = lambda x, a, b: a + (b - a) * (x - xa) / (xb - xa)
    for s in (1, -1): cut(o, rloft([(x, [(s * 16.6, lin_(x, za, zc) - .9), (s * 16.6, lin_(x, zb, zd) + 5), (s * 9.0, lin_(x, zb, zd) + 5), (s * 9.5, lin_(x, zb, zd))][::s]) for x in (-30, -380)], M['blu2']))
    H = [(561, 315), (583, 314), (604, 313), (625, 312), (647, 311), (668, 309), (688, 308), (758, 305), (777, 303), (561, 342), (583, 341), (604, 340), (626, 338), (647, 337), (668, 336), (688, 335), (757, 330), (776, 329)]
    pl = [(444, 304), (560, 299), (806, 288), (806, 340), (803, 348), (795, 354), (700, 361), (492, 374), (487, 355), (480, 336), (470, 320), (456, 309)]
    for s in (1, -1): q = cq(pl, Y + .7, 1.2, .4, B, r=1, y=s * (Y - .5)); [cut(q, ycm(*CAM.at_y(u, v, Y + .7), 1.95, s, Y - 3, Y + 3, K, 24)) for u, v in H]; p.append(q)
    for u, v in H: bore(o, u, v, Y + .7, 1.95, 4)
    p.append(o); k_ = joincopy(p); T = tree(k_); dele(k_); p.append(cq([(300, 231), (742, 226), (742, 236), (300, 240)], 7.5, 7.5, .8, M['dk'], r=1))
    r_ = cq([(738, 234), (753, 222), (770, 213), (770, 207), (853, 206), (853, 234)], 9, 9, 1.2, G, r=1); cut(r_, yprism([CAM.at_y(*q, 9) for q in ((820, 200), (826, 200), (836, 215), (829, 215))], -14, 14, K)); p.append(r_); Tr = tree(r_); p.append(cq([(752, 223), (853, 215), (853, 219), (756, 225)], 9.2, 9.2, .2, K, r=0))
    for s in (1, -1):
        p += sock(278, 275, Y, 1.9, s); p += sock(983, 258, Y, 2.0, s)
        for u, v in H: c = CAM.at_y(u, v, Y + .7); p.append(lathe3(at3(c[0], s * (Y - .2), c[1]), at3(c[0], s * (Y + .85), c[1]), [(0, 1.9), (0, 2.25), (1, 2.15), (1, 1.9)], E, 24))
        addp(p, lnC(T, [(262, 262), (415, 259)], s, E, .24, .05, 5), lnC(T, [(738, 251), (860, 248), (993, 245)], s, E, .24, .05, 5), lnC(T, [(415, 260), (424, 275), (433, 300)], s, K, .22, .03, 4), lnC(T, [(446, 303), (560, 298), (690, 292), (804, 287)], s, E, .24, .05, 5), lnC(T, [(263, 270), (271, 285), (331, 291), (436, 302)], s, E, .18, .04, 5), lnC(T, [(812, 276.5), (900, 272), (993, 267)], s, E, .2, .04, 5), lnC(T, [(494, 374), (700, 360), (794, 353), (802, 347), (805, 338), (805, 283)], s, E, .16, .04, 5), lnC(T, [(740, 252), (722, 262), (717, 280)], s, K, .12, .02, 4))
        p += badge(T, 723, 322, 20, s, M['wht']); p.append(tx('S-HC // LOT 014', (819, 263), (884, 260), Y + .1, s, M['wht'], 11))
        for i in range(60): u, v = R0.uniform(300, 980), R0.uniform(246, 256); addp(p, lnC(T, [(u, v), (u + R0.uniform(1, 7), v + R0.uniform(-1, 1))], s, E, R0.uniform(.06, .22), .02, 4))
    return J('Top', [q for q in p if q])
def build_core():
    G, K, D, L, C = M['gry'], M['blk'], M['dk'], M['stl'], M['cop']; p = []
    p.append(cq([(290, 292), (430, 298), (806, 290), (800, 445), (745, 474), (712, 482), (700, 450), (640, 396), (610, 388), (330, 404), (290, 404)], 11.0, 11.0, .6, G, r=1))
    for s in (1, -1):
        p.append(cq([(304, 294), (440, 304), (468, 322), (479, 340), (400, 343), (343, 347), (337, 352), (335, 366), (320, 367), (301, 324)], 12.6, 1.2, .3, G, r=1, y=s * 11.6)); p.append(cq([(338, 348), (484, 341), (492, 378), (640, 369), (690, 363), (745, 362), (745, 385), (650, 392), (612, 386), (336, 402)], 11.3, .3, .05, K, r=0, y=s * 11.1))
        for u, v in ((363, 329), (434, 326)): p += [disc(u, v, 12.7, 2.3, .5, s, K, 28), disc(u, v, 12.95, 1.95, .8, s, D, 28)]
        p.append(cq([(339, 350), (360, 349), (361, 392), (340, 395)], 14.6, 2.2, .7, D, r=1, y=s * 12.6))
        for a, b in ((355, 366), (378, 390)): p.append(cq([(344, a), (354, a - .6), (354, b - .6), (344, b)], 15.2, .8, .3, L, y=s * 14.6))
        h = lambda P, r, m, y=13.2, **k: hose([(u, v, s * y) for u, v in P], r, m, **k)
        # the far side needs its own pixels: build near, mirror
        def nf(P, r, m, y=13.2, **k): o = hose([(u, v, y) for u, v in P], r, m, **k); return o if s > 0 else twin_only(o)
        for v in (356, 372, 384): p += [nf([(360, v), (366, v), (373, v - .4), (380, v - .6)], 1.35, L, rid=.55, per=1.5, step=.5)]
        W_ = [[(379, 354), (410, 353), (440, 350.5), (456, 350), (490, 350)], [(379, 357.4), (420, 357), (456, 354), (490, 354)], [(379, 370), (400, 370.5), (420, 366), (437, 359), (456, 358), (490, 358)], [(379, 373.5), (402, 374), (424, 368.5), (440, 362.5), (456, 361.5), (490, 361.5)], [(379, 381.5), (402, 380), (425, 380.5), (445, 379.5), (470, 377), (524, 377), (630, 370), (643, 374), (655, 386), (668, 394), (690, 397), (724, 393)], [(379, 384.8), (404, 383.5), (428, 384), (450, 382.8), (472, 380), (524, 380), (630, 373), (641, 378), (653, 390), (668, 399), (690, 401), (724, 396)], [(379, 383), (402, 383), (425, 387), (445, 388), (472, 384), (524, 383), (628, 376), (639, 382), (651, 394), (666, 404), (690, 406), (724, 399)], [(412, 369), (420, 378), (430, 381)], [(630, 377), (640, 387), (655, 400), (670, 414), (682, 421), (713, 418)]]
        for i, w in enumerate(W_): p.append(nf(w, .62, C, 13.2 + .35 * (i % 2), n=8, step=1.6))
        for q in ([(455, 346), (466, 345), (467, 364), (456, 365)], [(523, 374), (533, 373.5), (533, 386), (523, 386.6)]): p.append(cq(q, 14.8, 1.8, .4, D, r=1, y=s * 13.2))
        p.append(nf([(671, 360), (678, 371), (694, 378), (720, 378)], 1.5, L)); p += [nf([(719, 378), (727, 378), (745, 376.6)], 2.1, L, rid=.8, per=5, step=.8), nf([(721, 396), (730, 395.6), (746, 395)], 2.6, L, rid=.7, per=5, step=.8)]
        p += [disc(720, 421, 11.2, 3.3, .6, s, K, 28), disc(720, 421, 11.5, 2.8, .9, s, D, 28)]; p.append(cq([(711, 446), (739, 442), (739, 456), (711, 460)], 11.15, .3, .05, K, y=s * 11))
        for i in range(5): u = 714 + i * 3.4; p.append(cq([(u, 447), (u + 1.6, 446.7), (u + 1.6, 457), (u, 457.3)], 11.7, .6, .1, L, y=s * 11.1))
        for i in range(6):
            for j in range(4): p.append(disc(636 + i * 5.4 + (j % 2) * 2.7, 367 + j * 4.2, 11.6, .55, .5, s, L, 6))
    return J('Core', [q for q in p if q])
def twin_only(o):
    q = twin_(o); dele(o); return q
def build_fore():
    B, K, E, G, N = M['blu'], M['blk'], M['edg'], M['gry'], M['dkb']; p = []; Y = 14.5
    o = cq([(104, 420), (600, 383), (612, 384), (640, 396), (700, 447), (709, 464), (710, 476), (706, 486), (600, 498), (104, 551)], Y, Y, 1.9, B, r=1); p.append(o); T = tree(o); cp = cq([(91, 422), (107, 420.5), (110, 549), (93, 552), (92, 548)], Y + .3, Y + .3, 2.4, N, r=1); p.append(cp); xf = CAM.at_y(92, 480, Y - 1)[0]
    for u, v in ((60, 432), (84, 443), (65, 518), (89, 531)):
        y, z = CAM.at_x(u, v, xf); y = math.copysign(min(abs(y), 11.2), y); p += [lx(y, z, [(xf - 1, .3), (xf - 1, 2.6), (xf + .25, 2.6), (xf + .25, .3)], K, 24), lx(y, z, [(xf - 1, 1.1), (xf - 1, 2.1), (xf + .8, 2.1), (xf + .8, 1.1)], G, 24)]
    (y0, z0), (y1, z1) = CAM.at_x(67, 463, xf), CAM.at_x(81, 497, xf); p.append(xprism([(y0, z0), (y1, z0), (y1, z1), (y0, z1)], xf + .12, xf - .5, K)); p.append(xprism([(y0 + .7, z0 - .7), (y1 - .7, z0 - .7), (y1 - .7, z1 + .7), (y0 + .7, z1 + .7)], xf + .2, xf - .5, N))
    HX = [(191, 542), (194, 508), (200, 492), (212, 482), (300, 467), (440, 440), (560, 416), (600, 410), (615, 412), (628, 420), (637, 432), (641, 455), (640, 484), (636, 493), (420, 520), (260, 535)]
    for s in (1, -1):
        q = cq(HX, Y + .7, 1.2, .5, M['rub'], r=1, y=s * (Y - .5)); p.append(q); Tq = tree(q); addp(p, lnC(T, [(a, b - 1.2) for a, b in HX[1:12]], s, E, .2, .04, 5)); p += hxl(Tq, HX, s, K, 5.9, .24)
        addp(p, lnC(T, [(243, 472), (244, 456), (250, 441), (262, 432), (440, 416), (622, 399)], s, K, .24, .02, 5), lnC(T, [(112, 428), (300, 414.5), (560, 396), (616, 392)], s, E, .28, .06, 5), lnC(T, [(110, 430), (113, 545)], s, E, .26, .06, 5), lnC(T, [(618, 391), (640, 401), (700, 453)], s, E, .16, .05, 5), lnC(T, [(706, 466), (704, 484)], s, E, .16, .05, 5))
        p += badge(T, 156, 474, 27, s, M['wht']); p.append(tx('S-HC // LOT 014', (261, 447), (355, 437), Y + .1, s, M['wht'], 12.5))
        for i in range(40): u, v = R0.uniform(112, 185), R0.uniform(500, 542); addp(p, lnC(T, [(u, v), (u + R0.uniform(1, 4), v + R0.uniform(-1, 2))], s, K, R0.uniform(.1, .4), .01, 3))
    # clamp bar
    p.append(cq([(192, 540), (606, 494), (606, 510), (206, 550)], 11, 11, .4, K)); m = cq([(208, 543), (612, 502), (615, 505), (615, 536), (612, 538), (212, 585)], 13.5, 13.5, .7, G, r=1); p.append(m); Tm = tree(m)
    for s in (1, -1): p += sock(284, 559, 13.5, 2.9, s) + sock(561, 527, 13.5, 2.9, s); addp(p, lnC(Tm, [(212, 547), (612, 505)], s, E, .16, .04, 5), lnC(Tm, [(211, 549), (213, 582)], s, E, .16, .04, 5))
    return J('Fore', [q for q in p if q])
def build_rail():
    N, K, E, G = M['dkb'], M['blk'], M['edg'], M['gry']; p = []; Y = 17.0
    o = cq([(211, 590), (221, 584), (610, 538), (618, 541), (624, 554), (624, 612), (620, 652), (610, 676), (225, 743), (214, 740), (212, 700)], Y, Y, 3.2, N, r=1); a, b = CAM.at_y(222, 706, Y)[1], CAM.at_y(228, 743, 11)[1]
    for s in (1, -1): cut(o, xprism([(s * 17.6, a), (s * 11, b), (s * 11, b - 5), (s * 17.6, b - 5)][::-s], 0, -190, N))
    x0 = CAM.at_y(214, 660, Y)[0]; zt, zb = CAM.at_y(222, 600, Y)[1], CAM.at_y(222, 716, Y)[1]; cut(o, xprism(hs([(9, zt), (12.6, zt - 3.5), (12.6, zb + 9), (8, zb)]), x0 + 9, x0 - 60, K))
    for q in ([(354, 688), (384, 682), (386, 698), (372, 712), (358, 714), (355, 700)], [(506, 662), (534, 656), (535, 670), (520, 684), (508, 688), (506, 676)]):
        for s in (1, -1): cut(o, yprism([CAM.at_y(*e, Y) for e in q], min(s * 12.5, s * 24), max(s * 12.5, s * 24), K))
    p.append(o); T = tree(o); top = lambda u: 622 - .137 * (u - 307); bot = lambda u: 692 - .163 * (u - 307)
    for s in (1, -1):
        y0 = 17.4; pc = lambda P, h, ch=.7, m=N: cq(P, y0 + h, (h + 2) / 2, ch, m, r=1, y=s * (y0 + h / 2 - 1)); p.append(pc([(230, 630), (606, 577), (606, 640), (236, 700)], 1.2, .3, G))
        e1 = pc([(227, 634), (240, 624), (281, 619), (283, 690), (240, 704), (231, 697)], 4.6, 1.8); e2 = pc([(601, 571), (626, 566), (633, 572), (634, 632), (628, 639), (601, 643)], 4.6, 1.2); p += [e1, e2]
        for u0, u1 in ((307, 323), (347, 364), (387, 402), (427, 441), (463, 477), (500, 512), (532, 547), (569, 582)): t = pc([(u0, top(u0)), (u1, top(u1)), (u1, bot(u1)), (u0, bot(u0))], 4.6, .8); p.append(t); Tt = tree(t); addp(p, lnC(Tt, [(u0 + 2, top(u0) + 4), (u0 + 2, bot(u0) - 4)], s, E, .18, .04, 4), lnC(Tt, [(u0 + 2, top(u0) + 4), (u1 - 2, top(u1) + 4)], s, E, .16, .04, 4))
        for u, v in ((268, 661), (613, 609)): p += sock(u, v, y0 + 4.6, 3.0, s)
        addp(p, lnC(T, [(226, 608), (440, 578), (618, 555)], s, E, .3, .06, 5), lnC(T, [(224, 708), (400, 684), (620, 650)], s, E, .24, .06, 5), lnC(T, [(218, 600), (222, 730)], s, E, .14, .05, 5))
    p.append(cq([(222, 740), (594, 676), (593, 698), (240, 760), (228, 752)], 10, 10, .8, N, r=1))
    for u0, u1, v in ((238, 272, 769), (298, 313, 759), (336, 351, 752), (375, 390, 745), (413, 427, 738), (450, 464, 731), (486, 500, 724), (521, 536, 718), (557, 588, 710)): p.append(cq([(u0 - 7, v - 13), (u0, v), (u1, v - 2.4 - .1 * (u1 - u0)), (u1 + 4, v - 14 - .16 * (u1 - u0))], 10.2, 10.2, 1.4, N, r=1))
    return J('Rail', [q for q in p if q])
def build_cyl():
    S, K, D, E = M['cyl'], M['blk'], M['dk'], M['edg']; xa, xb = CAM.at_y(830, 366, 27)[0], CAM.at_y(964, 360, 28)[0]; xw0, xw1 = CAM.at_y(930, 361, 28)[0], CAM.at_y(953, 361, 28)[0]; xs = CAM.at_y(921, 366, 29)[0]; print('CYLX', round(xa, 1), round(xb, 1)); p = []; R = 26.4
    b = lx(0, ZA, [(xa + 1, .3), (xa + 1, R - 1.2), (xa, R), (xs + 4, R), (xs - 1, 28.4), (xw1 - .4, 28.4), (xw1 - .8, 27.6), (xw1 - 1.4, 28.4), (xb + 1.4, 28.4), (xb, 27), (xb, .3)], S, 96)
    def pad(t, P, r0, r1, m, ch=.8):                                                       # outline [(x, tangent mm)] raised radially at angle t
        A = Vector((0, math.cos(t), math.sin(t))); B_ = Vector((0, -math.sin(t), math.cos(t))); n = len(P); cx = sum(q[0] for q in P) / n; cy = sum(q[1] for q in P) / n; V = []
        for r, k in ((r0, 0), (r1 - ch, 0), (r1, ch)):
            for x, w in P: d = math.hypot(x - cx, w - cy); f = 1 - k / max(d, .1); c = A * r + B_ * (cy + (w - cy) * (1 - k / max(abs(w - cy), .1) if abs(w - cy) > k else .2)); V.append(tuple(at3(cx + (x - cx) * f, c.y, c.z + ZA)))
        return fix_(_mesh('pad', V, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(2) for i in range(n)] + [tuple(range(n))[::-1], tuple(range(2 * n, 3 * n))], m))
    for i in range(16):
        t = math.radians(-4 + 22.5 * i); big = i % 2 == 0; w = 4.3 if big else 3.5; e = xs if big else xs + 5; P = [(xa + 1.5, -w + .8), (xa + .5, 0), (xa + 1.5, w - .8), (xa - 1, w), (e + 5, w), (e, w * .35), (e, -w * .35), (e + 5, -w), (xa - 1, -w)][::-1]; q = pad(t, P, 24, 30.0, S); p.append(q)
        for k in (-1, 0, 1) if big else (-1, 1): g = 1.35 * k; p.append(pad(t, [(xa - 2.5, g - .38), (e + 6 - abs(k), g - .38), (e + 6 - abs(k), g + .38), (xa - 2.5, g + .38)], 28, 30.08, K if k else D, .02))
        if big:
            W_ = [(xw0, -4.6), (xw0, 4.6), (xw1, 4.6), (xw1, -4.6)]; p.append(pad(t, [(xw0 + .8, -5.4), (xw1 - .8, -5.4), (xw1 - .8, 5.4), (xw0 + .8, 5.4)], 26, 28.75, D, .4)); PL.append(pad(t, W_[::-1], 27, 28.95, M['cyn'], .5))
    for i in range(8):
        t = math.radians(-4 + 45 * i); y, z = 19.6 * math.cos(t), ZA + 19.6 * math.sin(t); p.append(lx(y, z, [(xa + 1.3, 3.9), (xa + 1.3, 5.2), (xa - 1, 5.2), (xa - 1, 3.9)], D, 28)); PL.append(lx(y, z, [(xa + 1.35, .3), (xa + 1.35, 3.9), (xa, 3.9), (xa, .3)], M['cyn'], 24))
        t += math.radians(22.5); y, z = 11 * math.cos(t), ZA + 11 * math.sin(t); PL.append(lx(y, z, [(xa + 1.35, .3), (xa + 1.35, 2.2), (xa, 2.2), (xa, .3)], M['cyn'], 16)) if i % 2 else None
    p.append(lx(0, ZA, [(xa + 6, .3), (xa + 6, 5), (xa, 6.5), (xa, .3)], D, 32)); p.append(b); return J('Cylinder', p)
def build_frame():
    B, K, E, G, L, D = M['blu'], M['blk'], M['edg'], M['gry'], M['stl'], M['dk']; p = []
    a = cq([(746, 363), (795, 356), (797, 445), (795, 457), (789, 472), (785, 503), (757, 510), (748, 500), (736, 478), (742, 458), (752, 432), (757, 412), (757, 374)], 15.2, 15.2, 1.6, B, r=1); lo = cq([(790, 447), (930, 428), (950, 418), (962, 440), (944, 470), (880, 463), (840, 468), (793, 478)], 13, 13, .8, G, r=1); p += [a, lo]; Ta = tree(a); Tl = tree(lo)
    g = cq([(792, 474), (850, 465), (905, 459), (940, 459), (985, 470), (985, 560), (968, 572), (950, 590), (930, 603), (905, 609), (846, 602), (768, 521), (786, 513), (790, 500)], 12.0, 12.0, 1.0, B, r=1); hole = cmo([(872, 478), (900, 472), (925, 473), (944, 482), (957, 503), (961, 528), (956, 553), (943, 577), (922, 593), (895, 598), (865, 596), (845, 588), (830, 568), (822, 540), (822, 520), (828, 502), (844, 487), (872, 478)], 6)[:-1]; both(g, hole, 12.0, B); bevel(g, .4, 1); p.append(g); Tg = tree(g)
    # recoil shield + backstrap frame
    xs_ = CAM.at_y(968, 360, 28)[0]; p.append(lx(0, ZA, [(xs_, .3), (xs_, 27), (xs_ - .6, 29.4), (xs_ - 5, 29.4), (xs_ - 7, 27), (xs_ - 7, .3)], G, 72)); p.append(lx(0, ZA, [(xs_ + 4, .3), (xs_ + 4, 9), (xs_ - 1, 9), (xs_ - 1, .3)], K, 24))
    bk = cq([(936, 262), (997, 236), (1002, 252), (1012, 285), (1024, 310), (1042, 331), (1070, 341), (1060, 366), (986, 374), (975, 436), (944, 470), (935, 440), (962, 430), (985, 380), (985, 330), (965, 285)], 12.4, 12.4, .9, M['bld'], r=1); p.append(bk); Tk = tree(bk)
    st = cq([(985, 372), (1060, 364), (1066, 339), (1080, 340), (1091, 353), (1073, 374), (1067, 386), (1060, 394), (1058, 408), (1060, 426), (1070, 446), (1080, 470), (1050, 470), (1030, 440), (1000, 428), (980, 427), (976, 420)], 13.6, 13.6, 1.6, B, r=1); p.append(st); Ts = tree(st)
    # carriers bridging the cylinder window
    p.append(cq([(806, 262), (996, 252), (996, 268), (806, 278)], 12, 12, .5, G))
    for s in (1, -1):
        p += sock(766, 382, 15.2, 1.5, s) + [disc(782, 495, 15.3, 1.1, .6, s, K, 14)]; c = CAM.at_y(806, 495, 12); p += [ycm(c[0], c[1], 3.7, s, 11, 12.3, D, 36), ycm(c[0], c[1], 2.8, s, 11.5, 12.7, K, 32), ycm(c[0], c[1], 2.4, s, 11.5, 12.9, G, 32)]
        p += [disc(925, 446, 13.2, 1.9, .8, s, K, 24), disc(925, 446, 13.4, 1.5, .8, s, D, 24), disc(1049, 349, 12.5, 1.6, .8, s, K, 20)]
        p += [tx('UNIT 8 //', (989, 341), (1023, 336), 12.5, s, M['wht'], 9.5), tx('MK-8 3S', (989, 355), (1022, 351), 12.5, s, M['wht'], 9.5), tx('LOT 014 IRONWORKS', (876, 446), (914, 441), 13.1, s, M['wht'], 5)]
        addp(p, lnC(Ta, [(759, 373), (793, 369)], s, E, .16, .04, 4), lnC(Ta, [(759, 376), (758, 412), (753, 434), (743, 459), (738, 478), (749, 499), (758, 508)], s, E, .2, .05, 4), lnC(Ta, [(742, 463), (789, 455), (796, 452)], s, K, .24, .03, 4), lnC(Ta, [(796, 460), (786, 474), (784, 502), (758, 508)], s, E, .14, .04, 4), lnC(Tl, [(796, 449), (930, 430)], s, E, .16, .04, 5), lnC(Tg, [(794, 476), (850, 467), (900, 462)], s, E, .2, .05, 4), lnC(Tg, [(771, 521), (847, 601), (906, 607), (931, 601), (952, 587)], s, E, .24, .05, 4), lnC(Tg, [((x_ - 892) * 1.03 + 892, (y_ - 535) * 1.03 + 535) for x_, y_ in hole + hole[:1]], s, E, .18, .04, 3), lnC(Tk, [(999, 246), (1012, 288), (1025, 312), (1042, 333), (1066, 341)], s, E, .18, .04, 4), lnC(Tk, [(988, 366), (1040, 360), (1056, 357), (1068, 343)], s, E, .16, .04, 4), lnC(Ts, [(986, 376), (1062, 367), (1080, 351)], s, E, .24, .05, 4), lnC(Ts, [(986, 376), (977, 419), (982, 427)], s, E, .18, .05, 4))
        # release lever ahead of the shield
        p.append(cq([(944, 292), (958, 303), (972, 305), (974, 312), (966, 316), (952, 306)], 20, 2.0, .5, L, r=1, y=s * 18))
    return J('Frame', [q for q in p if q])
def build_grip():
    N, K, E, G, B = M['gdk'], M['blk'], M['edg'], M['gry'], M['blu']; p = []; e = .7; gg = lambda c: math.copysign(abs(c) ** e, c); GT = []
    for v, uf, ub, W in ((430, 944, 1066, 13.6), (460, 938, 1078, 14.2), (490, 950, 1094, 14.6), (530, 962, 1110, 14.8), (560, 967, 1118, 15), (590, 969, 1123, 15), (604, 973, 1125, 15), (612, 980, 1125.5, 14.8), (640, 986, 1126, 14.8), (670, 991, 1126, 14.8), (695, 988, 1126, 15.2), (718, 982, 1126, 15.8), (760, 983, 1126, 16)):
        z = CAM.at_y((uf + ub) / 2, v, 8)[1]; xf, xb = CAM.at_y(uf, v, 0)[0], CAM.at_y(ub, v, 0)[0]
        for _ in range(16): us = [CAM.proj((xf + xb) / 2 + (xf - xb) / 2 * gg(math.cos(q)), W * gg(math.sin(q)), z)[0] for q in [2 * math.pi * k / 60 for k in range(60)]]; xf -= (uf - min(us)) / 2.8; xb -= (ub - max(us)) / 2.8
        GT.append((z, xf, xb, W))
    n = 64; V = [tuple(at3((a + b) / 2 + (a - b) / 2 * gg(math.cos(2 * math.pi * i / n)), W * gg(math.sin(2 * math.pi * i / n)), z)) for z, a, b, W in GT for i in range(n)]; F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(GT) - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(range((len(GT) - 1) * n, len(GT) * n))]; o = fix_(_mesh('gp', V, F, N))
    cut(o, yprism([CAM.at_y(*q, 12) for q in ((1160, 660), (1127, 688), (1112, 698), (1060, 734), (1038, 744), (1012, 748), (994, 744), (940, 722), (940, 860), (1160, 860))], -34, 34, N)); bevel(o, 1.2, 2, 40)
    xb_ = lambda z: float(np.interp(z, [q[0] for q in GT][::-1], [q[2] for q in GT][::-1])); zs = [q[0] for q in GT]; facemat(o, lambda nn, c: False, B)
    k = len(o.data.materials) - 1
    for f in o.data.polygons:                                                             # blue back strap = the rear 14 mm of the shell
        c = f.center; x_ = P3inv(c); 
        if x_[0] < xb_(x_[1]) + 5.6: f.material_index = k
    p.append(o); T = tree(o); PN = [(1019, 441), (1026, 488), (1023, 497), (1064, 700), (1068, 707), (1110, 681), (1112, 640), (1101, 578), (1080, 508), (1052, 464)]
    for s in (1, -1):
        addp(p, lnC(T, cmo(PN[:5], 5), s, K, .5, .0, 4), lnC(T, [(1068, 707), (1110, 681)], s, K, .5, .0, 4), lnC(T, cmo(PN[5:] + PN[:1], 5), s, K, .5, .0, 4)); p += hxl(T, PN, s, M['rub2'], 5.2, .42)
        addp(p, lnC(T, cmo([(1062, 440), (1086, 480), (1106, 530), (1117, 580), (1121, 640), (1119, 688)], 5), s, E, .12, .03, 4), lnC(T, cmo([(975, 700), (1000, 706), (1040, 690), (1052, 680)], 5), s, K, .2, .0, 4), lnC(T, cmo([(962, 455), (975, 480), (985, 510), (990, 545), (978, 560)], 5), s, K, .3, .0, 4), lnC(T, cmo([(975, 603), (1000, 609), (1025, 604)], 5), s, K, .25, .0, 4))
        p.append(cq([(1074, 713), (1078, 708), (1099, 696), (1105, 704), (1081, 723), (1076, 721)], 12.5, 2.6, .7, M['dk'], r=1, y=s * 11))
    return J('Grip', [q for q in p if q])
def P3inv(c): a = at3(0, 0, 0); b = at3(1, 0, 0); return ((c.x - a.x) / (b.x - a.x), c.z / at3(0, 0, 1).z)
def build_optic():
    B, K, E, G, D = M['blu'], M['blk'], M['edg'], M['gry'], M['dk']; p = []; Y = 15.4
    o = cq([(863, 206), (873, 122), (880, 114), (897, 114), (908, 121), (916, 140), (925, 157), (946, 168), (945, 206)], Y, Y, 1.4, B, r=1); zt, zb = CAM.at_y(872, 124, Y)[1], CAM.at_y(866, 179, Y)[1]; xf = CAM.at_y(863, 206, Y)[0]; h = hs([(8.6, zt + .6), (12.0, zt - 2.6), (12.4, zb + 2.6), (10.6, zb)]); cut(o, xprism(h, xf + 20, xf - 60, M['dk'])); p.append(bevel(o, .3, 1)); T = tree(o)
    GL.append(xprism([(a * .985, zb + (z - zb) * .985 + .1) for a, z in h], xf - 6.0, xf - 6.8, M['gls'])); fr = cq([(861, 184), (862, 206), (866, 206), (865, 184)], 13.2, 13.2, .3, D); p.append(xprism(hs([(9.5, zb - 3.0), (9.5, zb - 9.2)]), xf + .6, xf - 2, D))
    p.append(cq([(944, 170), (981, 170), (987, 177), (987, 206), (944, 206)], 13.4, 13.4, 1.0, B, r=1)); p.append(cq([(862, 206), (951, 205), (951, 230), (946, 233), (863, 233)], 15.8, 15.8, .7, G, r=1)); p.append(cq([(950, 205), (987, 205), (986, 219), (950, 221)], 13.0, 13.0, .6, G, r=1)); p.append(cq([(960, 218), (980, 218), (992, 234), (960, 236)], 9, 9, .8, D))
    for s in (1, -1):
        p.append(cq(cr([(877, 178), (882, 175), (916, 174), (921, 179), (921, 194), (916, 199), (882, 200), (877, 195)], 1), Y + .9, 1.0, .4, G, r=1, y=s * (Y - .2))); p += [disc(886, 189, Y + 1.3, 1.9, .8, s, D, 20), disc(886, 189, Y + 1.5, 1.0, .8, s, M['bol'], 6), disc(914, 189, Y + 1.9, 2.9, 1.4, s, D, 24)]; PL.append(disc(936, 180, Y + .35, .9, .5, s, M['cyn'], 14)); p += [disc(872, 220, 16, 1.5, .8, s, M['bol'], 6)] + sock(934, 217, 15.8, 2.6, s, 3.2)
        addp(p, lnC(T, [(865, 204), (875, 123), (881, 116), (897, 116)], s, E, .2, .05, 4), Lz([(864, 207), (950, 206)], 15.8, s, E, .16), Lz([(945, 171), (944, 205)], Y, s, K, .22))
    return J('Optic', [q for q in p if q])
def tryf(f, n):
    try: return f()
    except Exception:
        import traceback; e = traceback.format_exc().strip().split('\n'); print('BAD', n, [q.strip() for q in e if '<string>' in q][-3:], e[-1]); return cq([(700, 300), (710, 300), (710, 310), (700, 310)], 3, 3, .5, M['dk'])
PL = []; GC = []
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('jrx_' + n, a, b, **{**dict(metal=.45, rough=.5, wear='#b8b4ac', edge=1.1, scratch=.6, dirt=.7, patch=.35, pits=.3, rust=.03), **k}, seed=sd)
    for n, a, b, k in (('blu', '#47535e', '#3f4a54', dict(wear='#aeb0ae')), ('blu2', '#50617a', '#47566b', dict(wear='#b9bcbc')), ('blu3', '#2c343c', '#262d34', dict()), ('bld', '#434a50', '#3b4147', dict()), ('gry', '#3d3b36', '#35332f', dict(metal=.5)), ('dkb', '#3a3c40', '#323438', dict(metal=.45, rough=.52)), ('dk', '#25241f', '#1e1d1a', dict(metal=.4, rough=.55, wear='#6a665e', edge=.6)), ('gdk', '#33322f', '#2b2a28', dict(metal=.15, rough=.55, wear='#6d6a64', edge=.5)), ('blk', '#0c0c0b', '#080808', dict(metal=.1, rough=.75, wear='#262523', edge=.1, scratch=.05)), ('stl', '#7e7b74', '#6d6a64', dict(metal=.75, rough=.32, wear='#d5d1c8')), ('bol', '#6a655c', '#5a564e', dict(metal=.7, rough=.36)), ('cyl', '#55524b', '#48453f', dict(metal=.65, rough=.36, wear='#c5c0b6', edge=1.3)), ('edg', '#a3a098', '#8d8a83', dict(metal=.5, rough=.42, edge=.4)), ('rub', '#2b2a26', '#252420', dict(metal=0, rough=.72, wear='#4c4a44', edge=.4)), ('rub2', '#1b1a18', '#161513', dict(metal=0, rough=.75, edge=.2)), ('cop', '#b56a45', '#94512f', dict(metal=.75, rough=.28, wear='#e8a981', edge=.8, dirt=.4)), ('wht', '#aeb0ae', '#9a9c9a', dict(metal=0, rough=.7, edge=.2, patch=.4))): M[n] = W_(n, a, b, 98950 + len(n) * 31 + sum(map(ord, n)), **k)
    energy('cyn', '#5fe6e2', .9); M['gls'] = simple('jrx_gls', '#5a7aa8', rough=.08); M['pin'] = M['dk']; M['chp'] = M['edg']; O = {}; PL.clear(); GC.clear()
    for n, f in (('Shroud', build_shroud), ('Top', build_top), ('Core', build_core), ('Fore', build_fore), ('Rail', build_rail), ('Cylinder', build_cyl), ('Frame', build_frame), ('Grip', build_grip)):
        k0 = len(PL); O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
        if n == 'Cylinder': O['PlasmaCells'] = J('PlasmaCells', PL[k0:]); O['PlasmaCells'].name = 'PlasmaCells'; del PL[k0:]
    O['Optic'] = tryf(build_optic, 'Optic'); O['Optic'].name = 'Optic'; O['PlasmaLeds'] = J('PlasmaLeds', list(PL)); O['PlasmaLeds'].name = 'PlasmaLeds'
    O['Trigger'] = J('Trigger', [cq(cmo([(896, 470), (902, 490), (902, 515), (894, 543), (881, 566)], 5) + cmo([(897, 571), (910, 555), (922, 530), (928, 500), (928, 470)], 5), 4.4, 4.4, 1.0, M['stl'], r=.6)]); O['Trigger'].name = 'Trigger'
    for n, k in (('OpticGlass', GL), ('Glow', GP)):
        if k: O[n] = join(n, list(k)); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(xat(px, py, y), 1), round(zp(px, py, y), 1)); pr('GRIP', 1030, 560); pr('TRIG', 905, 520); pr('FORE', 420, 480); pr('SIGHT', 868, 152); tri_report(O)
    return finish(O, "JOHN'S IRON", {}, {'Trigger': P3(*R_(912, 470, 0)), 'Cylinder': P3(*R_(*CAM.proj(-280, 0, ZA), 0))})
_nrm0 = normals
def normals(o, *a, **k): n = o.name.split('.')[0]; return _nrm0(o, 40) if n in ('Grip',) else _nrm0(o, 28) if n in ('Shroud', 'Top', 'Cylinder', 'Frame', 'Rail', 'Fore') else _nrm0(o, *a, **k)
