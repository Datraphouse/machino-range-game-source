from mathutils import Vector
# CRIME STOPPER bullpup rifle (game id crs, build id crx). Traced through the solved photo camera (refcam/crx_vp.py) on Legendary Grade/Crime Stopper.jpg + its turnaround sheet. Maker marks are our own.
# Moving: Mag, Trigger.
_h = open(os.path.join(_d, 'tmi_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]; _h = _h[_h.index('_p0 ='):]
exec(_h.replace("'tmi_vp.py'", "'crx_vp.py'"))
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
R0 = random.Random(11)
KY = [.70]                                                                                 # real half width / the width used in the numbers below (front view of the sheet + far edges in the photo = 38 mm body)
_ay, _pj = CAM.at_y, CAM.proj; CAM.at_y = lambda u, v, y: _ay(u, v, y * KY[0]); CAM.proj = lambda x, y, z: _pj(x, y * KY[0], z)
_B1, _C1 = _B.copy(), _CP.copy()
def setk(k):                                                                               # the skin tracer keeps its own copy of the camera: stretch it the same way
    global _B, _CP, _O
    KY[0] = k; _B = _B1 / _np.array([[1.], [k], [1.]]); _CP = _C1 / _np.array([1., k, 1.]); _O = _CP
def squash(o):
    for v in o.data.vertices: v.co.y *= KY[0]
    o.data.update()
X_ = lambda u, v, Y=0.: CAM.at_y(u, v, Y)[0]
Z_ = lambda u, v, Y=0.: CAM.at_y(u, v, Y)[1]
SX = lambda a: -(a - 35) * 1.3                                                             # turnaround sheet px -> mm
SZ = lambda b: (132.5 - b) * 1.284
def scq(P, hw, ch, m, r=1.0, y=0.0): d = hw + abs(y) - 1.14 * min(ch, hw * .8) if y == 0 else hw - 1.14 * min(ch, hw * .8); return cq([tuple(CAM.proj(SX(a), d, SZ(b))) for a, b in P], hw, hw, ch, m, r=r, y=y)
def pl(P, Y, th, ch, m, s, r=1.0): return cq(P, Y, th, ch, m, r=r, y=s * (Y - th))          # plate whose outer face stands at Y on side s
def gl(T, L, s, r=.34, m='pin2', st=3, h=.08): return lnC(T, cmo(L, st) if len(L) > 2 else L, s, M[m], r, h, st)
def bolt_(u, v, Y, r, s): return [disc(u, v, Y + .15, r * 1.3, 1.6, s, M['blk'], 28), disc(u, v, Y + .7, r, 1.8, s, M['gld'], 28), disc(u, v, Y + .75, r * .52, 1.2, s, M['gdd'], 20), disc(u, v, Y + .9, r * .3, 1.0, s, M['blk'], 6)]
# ---- broad pen lettering (own blackletter alphabet)
GLY = dict(M=(1.12, [[(.02, .1), (.18, .16), (.18, .84), (.3, .95)], [(.2, .16), (.46, .02), (.56, .14), (.56, .84), (.66, .95)], [(.58, .16), (.84, .02), (.94, .14), (.94, .84), (1.06, .95)], [(.06, .92), (.2, .84)]]), O=(.9, [[(.5, .0), (.14, .2), (.14, .8), (.48, 1.0)], [(.42, .0), (.8, .2), (.8, .8), (.44, 1.0)], [(.46, .2), (.46, .8)]]), N=(.95, [[(.02, .08), (.18, .14), (.18, .86), (.06, .98)], [(.18, .1), (.76, .92)], [(.72, .02), (.8, .12), (.8, .9)]]),
 E=(.84, [[(.22, .08), (.22, .92)], [(.06, .12), (.3, .03), (.7, .09)], [(.7, .04), (.72, .22)], [(.22, .49), (.54, .47)], [(.54, .38), (.55, .6)], [(.04, .97), (.3, .92), (.68, .95)], [(.68, .95), (.76, .78)]]), Y=(.92, [[(.04, .06), (.18, .14), (.2, .5), (.44, .64), (.74, .5)], [(.68, .02), (.8, .12), (.78, .8), (.5, 1.16), (.14, 1.1)], [(.48, .1), (.48, .6)]]), A=(.95, [[(.4, .0), (.22, .3), (.14, .84), (.02, .97)], [(.3, .04), (.6, .06), (.76, .2), (.76, .84), (.92, .97)], [(.16, .56), (.74, .52)]]),
 K=(.92, [[(.04, .08), (.18, .14), (.18, .86), (.04, .97)], [(.72, .04), (.3, .46), (.2, .5)], [(.3, .48), (.66, .82), (.88, .95)], [(.24, .06), (.4, .12)]]), R=(.95, [[(.04, .08), (.18, .14), (.18, .86), (.04, .97)], [(.12, .06), (.54, .02), (.72, .16), (.68, .38), (.24, .5)], [(.34, .48), (.66, .8), (.9, .96)]]))
def pen(ch, x0, z0, h, w, Y, s, m, sl=0.0, nib=.17):                                      # one letter: top left corner in mm, reading direction already in w's sign
    o = []; a = math.radians(38); nx, nz = nib / 2 * math.cos(a), nib / 2 * math.sin(a)
    for P in GLY[ch][1]:
        for (a0, b0), (a1, b1) in zip(P, P[1:]):
            q = [(a0 - nx, b0 + nz), (a0 + nx, b0 - nz), (a1 + nx, b1 - nz), (a1 - nx, b1 + nz)]; d = abs((q[1][0] - q[0][0]) * (q[3][1] - q[0][1]) - (q[1][1] - q[0][1]) * (q[3][0] - q[0][0]))
            if d < .012: q = [(a0 - nx * .5, b0 - nz * .6), (a0 + nx * .5, b0 + nz * .1), (a1 + nx * .5, b1 + nz * .6), (a1 - nx * .5, b1 - nz * .1)]
            q = [(x0 + w * u, z0 - h * v + sl * w * u) for u, v in q]; ar = sum(q[i][0] * q[(i + 1) % 4][1] - q[(i + 1) % 4][0] * q[i][1] for i in range(4))
            o.append(yprism(q if ar > 0 else q[::-1], min(s * (Y - .5), s * (Y + .28)), max(s * (Y - .5), s * (Y + .28)), m))
    return o
def word(t, a, b, Y, s, m, h):                                                            # word between two photo points on the baseline
    p, q = CAM.at_y(*a, Y), CAM.at_y(*b, Y); W = sum(GLY[c][0] if c != ' ' else .5 for c in t); L = abs(q[0] - p[0]); w = L / W; sl = (q[1] - p[1]) / (q[0] - p[0]); x = p[0] if s > 0 else q[0]; d = -1 if s > 0 else 1; o = []; z = p[1] if s > 0 else q[1]
    for c in t:
        if c != ' ': o += pen(c, x, z + h, h, d * w, Y, s, m, sl)
        k = (GLY[c][0] if c != ' ' else .5) * w; x += d * k; z += d * k * sl
    return o
def mono(u, v, h, Y, s, m):                                                              # own grip monogram: a pen M standing on a split diamond
    x, z = CAM.at_y(u, v, Y); d = -1 if s > 0 else 1; o = pen('M', x - d * h * .5, z + h * .5, h, d * h * .9, Y, s, m, 0, .2); k = h * .74
    if h > 9:
        for f in (1.0, .86):
            P = [(x, z + k * f * 1.25), (x + k * f, z), (x, z - k * f * 1.25), (x - k * f, z)]
            for a, b in zip(P, P[1:] + P[:1]): o.append(bar((a[0], s * (Y + .1), a[1]), (a[0] + (b[0] - a[0]) * .86, s * (Y + .1), a[1] + (b[1] - a[1]) * .86), .42 if f == 1 else .22, m, 6))
    return o
def crown(u, v, w, Y, s, m):
    x, z = CAM.at_y(u, v, Y); o = []; h = w * .92; bx = lambda a, b: (x + a * w, s * (Y + .15), z + b * h)
    for b in (-.5, -.41, -.3): o.append(hose3([bx(a, b - .05 * (1 - (a / .4) ** 2)) for a in (-.4, -.2, 0, .2, .4)], .42 if b != -.41 else .8, m, 8))
    for i, a in enumerate((-.5, -.25, 0, .25, .5)):
        t = (.22, .32, .46, .32, .22)[i]; c = a * .78; o += [bar(bx(c - .075, -.28), bx(a, t), .62, m, 8), bar(bx(c + .075, -.28), bx(a, t), .62, m, 8), disc(*CAM.proj(x + a * w, Y, z + (t + .06) * h), Y + .7, 1.15 if i != 2 else 1.5, 1.2, s, m, 16)]
        if i < 4: c2 = (a + .125) * .85; o.append(bar(bx(c2, -.28), bx(c2, .02), .4, m, 6))
    return o
def hose3(P, r, m, n=6):
    V = []; F = []; A = [at3(*q) for q in P]
    for i, a in enumerate(A):
        t = (A[min(i + 1, len(A) - 1)] - A[max(i - 1, 0)]).normalized(); u = t.cross(Vector((0, 0, 1)) if abs(t.z) < .9 else Vector((1, 0, 0))).normalized(); w = u.cross(t); V += [tuple(a + (u * math.cos(6.2832 * k / n) + w * math.sin(6.2832 * k / n)) * r) for k in range(n)]
    for i in range(len(A) - 1): F += [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for k in range(n)]
    F += [tuple(range(n))[::-1], tuple(range((len(A) - 1) * n, len(A) * n))]; return fix_(_mesh('h3', V, F, m))
def cells(C, m, dp=None):                                                                 # LED cells: list of 4 corner mm points; dp = how far each block goes into the panel (mm vector)
    V = []; F = []
    for q in C:
        k = len(V); V += [tuple(at3(*c)) for c in q]; F.append((k, k + 1, k + 2, k + 3))
        if dp: V += [tuple(at3(*[c[i] + dp[i] for i in range(3)])) for c in q]; F += [(k + (i + 1) % 4, k + i, k + 4 + i, k + 4 + (i + 1) % 4) for i in range(4)]
    return _mesh('led', V, F, m)
def sidecells(P, du, dv, cu, cv, sl, Y, s, m):                                            # upright LED grid clipped to a px outline, following the slope sl (dv per du)
    C = []; us = [q[0] for q in P]; vs = [q[1] for q in P]; u = min(us) + du / 2
    while u < max(us):
        v = min(vs) - 30 + (u - min(us)) * sl
        while v < max(vs) + 30:
            if inside(P, u, v):
                q = [CAM.at_y(u + a * cu, v + b * cv + a * cu * sl, Y) for a, b in ((-.5, -.5), (-.5, .5), (.5, .5), (.5, -.5))]; C.append([(x, s * (Y + .12), z) for x, z in q][::s])
            v += dv
        u += du
    return cells(C, m, (0, -s * 1.6, 0))
def xinv(q): a, b = at3(0, 0, 0).x, at3(1, 0, 0).x; return (q - a) / (b - a)
def build_barrel():
    B, K, G, D = M['blu'], M['blk'], M['gld'], M['dk']; p = []
    o = lx(0, 0, [(-46, .3), (-46, 11.2), (-45, 11.8), (-1.6, 11.8), (0, 10.6), (0, 7.6), (-1, 6.9), (-42, 6.9), (-42, .3)], B, 36)
    for i in range(8):
        a = math.radians(22.5 + 45 * i)
        for x in (-17, -26.4, -35.8): cut(o, lathe3(at3(x, 5 * math.cos(a), 5 * math.sin(a)), at3(x, 15 * math.cos(a), 15 * math.sin(a)), [(0, .1), (0, 2.45), (1, 2.45), (1, .1)], K, 24))
    p.append(bevel(o, .25, 1, 30)); p.append(lx(0, 0, [(-40, .3), (-40, 6.7), (-41.5, 6.7), (-41.5, .3)], K, 32))
    p.append(lx(0, 0, [(-45.5, .3), (-45.5, 10.0), (-48.6, 10.0), (-49.4, 12.0), (-50.4, 12.5), (-54.2, 12.5), (-55.0, 11.8), (-55.2, 10.2), (-58.0, 10.0), (-58.4, 11.8), (-59.6, 12.9), (-59.8, .3)], G, 72))
    hx = [(13.6 * math.cos(math.radians(60 * i + 8 + j)), 13.6 * math.sin(math.radians(60 * i + 8 + j))) for i in range(6) for j in (6, 54)]; h = xprism(hx, -59.4, -67.6, G); p.append(bevel(h, .8, 2)); p.append(lx(0, 0, [(-59, .3), (-59, 12.9), (-68.4, 12.9), (-69, 12.0), (-69, .3)], G, 72))
    for x in (-51.4, -53.0): p.append(lx(0, 0, [(x + .3, 12.3), (x + .3, 12.75), (x - .3, 12.75), (x - .3, 12.3)], M['gdd'], 64))
    p.append(lx(0, 0, [(-68, .3), (-68, 9.4), (-240, 9.4), (-240, .3)], M['brl'], 28)); p.append(lx(0, 0, [(-226, 9), (-226, 11.4), (-227, 12), (-236, 12), (-236, 10), (-275, 10), (-275, 9)], K, 64))
    p.append(lx(0, 3.2, [(-272.6, .3), (-272.6, 12.2), (-307, 12.2), (-307.4, .3)], M['brs'], 72)); p.append(lx(0, 3.4, [(-307, .3), (-307, 12.8), (-308, 13.4), (-337, 13.4), (-338, 14.0), (-341, 14.0), (-342, 13.2), (-342, .3)], G, 72)); p.append(lx(0, 0, [(-341, .3), (-341, 11), (-440, 11), (-440, .3)], D, 32))
    p.append(cq([(628, 349), (633, 346), (662, 341), (669, 343), (668, 349), (630, 354)], 5, 5, 1, G, r=1)); o = J('Barrel', p)
    for v in o.data.vertices:                                                              # muzzle device a touch shorter, as measured in the photo
        x = xinv(v.co.x)
        if x > -70: v.co.x += at3(-3 + x * .957, 0, 0).x - at3(x, 0, 0).x
    return o
FS = [(13.6, 57.0), (18.8, 55.4), (21.4, 51.0), (24.2, 45.0), (26.6, 38.6), (28.1, 32.0), (27.6, 30.0)]
def build_slide():
    B, K, G, D, P2 = M['blu'], M['blk'], M['gld'], M['dk'], M['pin2']; p = []; b0 = X_(482, 340, 27.6)
    st = [(b0, 0, 0), (-344, 0, 0), (-352, 1, 0), (-361, 4.0, .6), (-366, 4.6, .8), (-416, 4.6, .8), (-424, 3.4, .6), (-436, 0, 0), (-562, 0, 0)]
    o = rloft([(x, hs([(y + (w if y > 18 else 0), z + dz * max(0, min(1, (z - 34) / 14))) for y, z in FS])) for x, dz, w in st], B); xa, za = CAM.at_y(690, 354, 27.4); xb, zc = CAM.at_y(1031, 305.4, 27.4); LO = lambda d, z: hs([(27.9 - d, 34), (28.6 - d, z + 3.4), (27.2 - d, z)]); lo = rloft([(xa + 6.5, LO(.6, za + 11)), (xa + 3, LO(.1, za + 7.5)), (xa, LO(0, za)), (xb, LO(0, zc))], B)
    cut(o, xprism(hs([(6.5, 58.5), (6.5, 54.4), (15.2, 53.0), (18.6, 49.4), (21.6, 43), (24.2, 36), (25, 28)]), b0 + 2, b0 - 26, K)); cut(o, xprism(hs([(9.4, 60), (9.4, 55.8)]), b0 + 2, -345, K)); PO = [(846, 296), (846, 280), (850, 271), (858, 266), (1036, 243.5), (1036, 284), (860, 307), (850, 305)]
    both(o, PO, 19.6, B); both(lo, PO, 19.6, B); FL = [(494, 326), (496, 320), (500, 317.5), (676, 295.5), (679, 297), (679, 303), (676, 305), (500, 327)]; fa, fb = CAM.at_y(498, 322.6, 25.4), CAM.at_y(675, 300.4, 25.4); [cut(o, lathe3(at3(fa[0], q * 28.6, fa[1]), at3(fb[0], q * 28.6, fb[1]), [(0, .2), (.002, 1.6), (.01, 3.2), (.024, 4.2), (.976, 4.2), (.99, 3.2), (.998, 1.6), (1, .2)], B, 28)) for q in (1, -1)]; p += [bevel(o, .5, 2, 25), lo]; p.append(rloft([(x, hs([(8.8, 57.0), (8.8, 54.0)])) for x in (b0 - 1, -343.6)], M['chs'])); [p.append(cq_(x0, x1, 57.4, y, .5, M['chs'])) for x0, x1, y in ((b0 - 8, -338, 4.2), (b0 - 8, -338, -4.2))]
    p.append(rloft([(x, hs([(8, 56), (8, 34)])) for x in (b0 + 5, b0 - 40)], M['chs'])); T = tree(o); Tl = tree(lo); To = tree(joincopy([o, lo])) 
    for s in (1, -1):
        p.append(cq([(852, 308), (1031, 285), (1031, 303), (858, 317.5), (852, 314)], 28.9, 3.4, 2.6, B, r=1.5, y=s * 25.4))
        p.append(pl([(840, 298), (840, 278), (846, 266), (856, 261), (1041, 238), (1041, 288), (860, 311), (846, 309)], 19.6, 1.6, .1, B, s, .4)); L_ = [(864, 291), (866, 283), (873, 279.4), (1019, 261), (1019, 280.6), (874, 300.6), (867, 298)]; q = pl(L_, 20.9, 1.2, .3, D, s, 1); p.append(q)
        led = lambda P: PL.append(pl(P, 21.5, .5, .15, M['amb'], s, .4)); led([(888.4, 280.6), (907.4, 278.2), (907.4, 291.6), (888.4, 294)]); [led([(913, 276.8 + i * 5.7), (923.4, 275.5 + i * 5.7), (923.4, 279 + i * 5.7), (913, 280.3 + i * 5.7)]) for i in range(3)]; led([(970, 272.8), (978, 271.8), (978, 278), (970, 279)]); led([(982.6, 271.2), (990.8, 270.2), (990.8, 276.4), (982.6, 277.4)])
        p.append(frm([(886.6, 279.2), (909.2, 276.4), (909.2, 293), (886.6, 295.8)], 21.2, s, K, .35)); p += [disc(u, v, 21.2, 1.0, .8, s, M['gry'], 12) for u, v in ((883, 281.4), (883, 294.6), (931, 276), (931, 288.4), (949, 273.6), (949, 286), (1014, 265.4), (1014, 277.4))]; p += [disc(961, 279.6, 22.2, 3.9, 2, s, M['gry'], 32), disc(961, 279.6, 22.5, 2.7, 1, s, K, 24), disc(961, 279.6, 22.7, 1.6, 1, s, M['gry'], 6)]
        g = lambda L, r=.36, st=3: addp(p, gl(To, L, s, r, 'pin2', st))
        for L in ([(556, 294.5), (640, 283), (700, 278), (716, 275)], [(716, 275), (722, 271.5), (732, 265.6), (780, 259.6), (829, 253.6)], [(829, 253.6), (841, 260), (900, 253), (1027, 237.4)], [(1027, 237.4), (1016, 244), (990, 249), (900, 260.4), (862, 265), (850, 268), (841.6, 275), (838, 288), (837.6, 303), (840, 314), (847, 321.4), (858, 322.6), (930, 314), (1026, 302.6)], [(848, 263.4), (840, 270), (835.4, 281), (834.8, 303), (837.4, 317), (842, 324)], [(1026, 302.6), (1014, 301.4), (940, 310.6), (880, 318.4)], [(691.4, 350.4), (760, 341), (850, 328), (940, 316.6), (1024, 305.6)],
                  [(492, 341), (506, 334.4), (522, 331), (600, 321), (676, 310.8), (688, 312.6), (695, 319), (698.6, 326)], [(492, 341), (580, 329.6), (672, 317), (683, 319), (689, 326), (691.6, 338), (691.4, 350)], [(691.4, 350), (698, 345), (708, 342.4), (724, 341.6)]): g(L)
        SC = ([(710, 301), (714, 289), (722, 279.6), (735, 275.4), (752, 277), (770, 285), (790, 293.4), (806, 296), (818, 293), (827, 284), (831, 273), (829.6, 265)], [(724, 291), (732, 284.4), (745, 283), (762, 288), (782, 295), (800, 298.4), (812, 298)], [(682, 279), (698, 284), (712, 281.4), (722, 276.4)], [(767, 273), (782, 275), (798, 283.4), (815, 290)], [(770, 272), (788, 283), (811, 292)], [(790, 267), (795, 275.4), (804, 283), (817, 288)], [(818, 283), (821, 276), (816.4, 271.4), (815, 266.6), (820, 263.8), (827, 266), (830.6, 274)],
              [(710, 324.6), (716, 334.4), (726, 339.6), (742, 339.4), (760, 332.4), (782, 319), (802, 306), (814, 302), (825, 306), (831.4, 316), (830.6, 326)], [(724, 330.4), (738, 333.4), (754, 330), (772, 319.6), (792, 307), (812, 299.6)], [(768, 334), (784, 331.6), (799, 321), (815, 312)], [(775, 332), (791, 319), (812, 309.4)], [(793, 332), (798, 321.6), (807, 314.6), (817, 311)], [(817, 313), (822.6, 317), (818.6, 322), (817.6, 326.6), (822, 328.8), (828.6, 325), (831.4, 317)], [(832, 262), (836.6, 270)], [(812, 298.6), (822, 294), (829, 284), (834, 268)], [(812, 299), (823, 302), (831, 311), (836, 324)], [(819, 298.6), (826, 291), (830, 298), (828, 306)])
        for L in SC: g(L, .3, 2)
    return J('Slide', [q for q in p if q])
def cq_(x0, x1, z, y, h, m): return xprism([(y - h, z - .6), (y + h, z - .6), (y + h, z), (y - h, z)], x0, x1, m)
def frm(P, Y, s, m, r): return J('fr', [bar((*(lambda c: (c[0], s * Y, c[1]))(CAM.at_y(*a, Y)),), (*(lambda c: (c[0], s * Y, c[1]))(CAM.at_y(*b, Y)),), r, m, 6) for a, b in zip(P, P[1:] + P[:1])])
def build_frame():
    K, C, G, D, E = M['blk'], M['chs'], M['gld'], M['dk'], M['edg']; p = []
    W1 = 12.2; f = cq([(468, 334), (573, 324), (573.6, 382), (469, 396)], W1, W1, 2.6, C, r=1); w = [(487, 364), (490, 358.6), (531, 353), (542, 352), (547, 356), (548, 388), (544, 392), (492, 399), (487, 395)]; cut(f, yprism([CAM.at_y(u, v, W1) for u, v in w][::-1], -40, 40, K)); p.append(f)
    x0, x1 = X_(480, 408, 27), X_(578, 398, 27); zi, zo, zb = Z_(520, 381, W1), Z_(530, 403, 27), Z_(486, 424, 27); LS = lambda d: hs([(W1 - d, zi - d * .6), (27 - d * 1.6, zo - d * .6), (27 - d * 1.6, zb), (23, zb - 2.4)]); lg = rloft([(x0 + .4, LS(1.0)), (x0 - .8, LS(0)), (x1 + .6, LS(0)), (x1, LS(.8))], C); cut(lg, yprism([CAM.at_y(u, v, W1) for u, v in w][::-1], -W1 - 1.5, W1 + 1.5, K)); p.append(lg)
    p.append(cq([(468, 350), (468.6, 318), (472, 308.4), (486, 306), (486, 420), (469.6, 422)], W1, W1, 2.2, C, r=1)); p.append(cq([(470, 416), (484, 416), (484, 448), (474, 447), (470.6, 440)], 7, 7, 1.6, C, r=1))
    xn = X_(483, 440, 28); nz = lambda d: hs([(27.6 - d, -9.0), (28.6 - d, -17.0), (26.4 - d, -25.5), (19 - d, -31.4 + d * .5)]); lo = rloft([(xn, nz(1.4)), (xn - 1.6, nz(0)), (X_(514, 440, 28), nz(0))], C); cut(lo, xprism(hs([(22.5, -10.5), (23.5, -17), (20.5, -25), (12, -28)]), xn + 3, xn - 15, K)); cut(lo, xprism([(-40, -60), (-9, -60), (-9, 0), (-40, 0)], xn + 3, xn - 13, C)); p.append(lo)
    l = cq(ell(443, 332, 4, 6.4, 24)[:] , 3.6, 3.6, .8, C, r=0); p.append(l); p.append(cq([(443, 319), (460, 313), (464, 345), (444, 345)], 3.6, 3.6, .8, C, r=1)); [cut(q, ycm(X_(440, 332, 3.6), Z_(440, 332, 3.6), 2.3, 1, -9, 9, K)) for q in p[-2:]]; p += [q for s in (1, -1) for q in (disc(456, 332, 4.6, 1.9, 1.6, s, G, 20), disc(456, 332, 4.8, .8, 1.6, s, K, 6))]
    gx, gz = CAM.at_y(460, 455.4, 4); rg = ycm(gx, gz, 6.2, 1, -3.4, 3.4, G, 40); cut(rg, ycm(gx, gz, 2.2, 1, -9, 9, G, 24)); p.append(bevel(rg, .9, 2, 30)); p.append(cq([(462, 449), (482, 455), (482, 466), (463, 465)], 4.4, 4.4, 1, G, r=1)); p += [disc(472, 462, 5.2, 2.0, 1.2, q, M['gdd'], 16) for q in (1, -1)]
    p.append(xprism(hs([(20, 14.6), (24, 10.6), (24, 7), (20, 3)]), -335, -552, K)); p.append(xprism(hs([(15, 31), (22, 24), (22, 19), (15, 12)]), -335, -600, D))
    for s in (1, -1):
        p += [cq([(692, 361), (948, 326), (948, 329), (692, 364)], 25.4, 1.0, .4, C, y=s * 24.6), cq([(700, 367), (930, 336), (930, 338.6), (700, 369.6)], 25.2, .8, .3, D, y=s * 24.6)]; c = CAM.at_y(966, 329, 21); p.append(lx(s * 18, c[1], [(c[0] + 6, .3), (c[0] + 6, 7.6), (c[0] - 2, 7.6), (c[0] - 2.5, 6), (c[0] - 30, 6), (c[0] - 30, .3)], G, 40))
        for i in range(6): p.append(lx(s * 18, c[1], [(c[0] - 4 - 3.4 * i, 5.4), (c[0] - 4.6 - 3.4 * i, 7.3), (c[0] - 6.2 - 3.4 * i, 7.3), (c[0] - 6.8 - 3.4 * i, 5.4)], G, 32))
        addp(p, lnC(tree(lg), [(487, 421), (576, 406)], s, E, .2, .04, 6))
    return J('Frame', [q for q in p if q])
def build_chassis():
    C, K, G, D, B, E = M['chs'], M['blk'], M['gld'], M['dk'], M['blu'], M['edg']; p = []; Y = 28.6
    c1 = cq([(508, 418), (655, 392.6), (668, 388), (677, 380), (684, 372.6), (953, 337.6), (959, 340), (968, 351), (1004, 346.4), (1004, 384), (968, 388.6), (866, 401), (700, 430), (512, 466)], Y, Y, 2.8, C, r=2)
    c2 = cq([(1003, 313), (1333, 268), (1331, 326), (1322, 346), (1099, 513), (1106, 464), (1095, 437), (1083, 421), (1066, 417), (1053, 408), (1046, 392), (1046, 372), (1038, 375), (1003, 383.6)], Y, Y, 3.0, C, r=2); hx, hz = CAM.at_y(1077, 393, Y); cut(c2, ycm(hx, hz, 18.6, 1, -40, 40, C, 72)); [cut(c2, lathe3(at3(hx, q * (Y - 5), hz), at3(hx, q * (Y + .4), hz), [(0, .3), (0, 18.4), (.35, 19.1), (.7, 20.6), (1, 23), (1, .3)], C, 72)) for q in (1, -1)]; p += [c1, c2]; globals()['C2T'] = _dup(c2); both(c2, [(1008, 319), (1098, 307), (1104, 310), (1104, 319), (1098, 323), (1008, 335)], 25.4, K); p.append(cq([(684, 380), (1000, 340), (1320, 292), (1319, 300), (1000, 352), (700, 392)], 25.6, 25.6, .8, K))
    lp = cq([(516, 470), (530, 461), (640, 425), (728, 399), (742, 396), (846, 390.4), (860, 393), (870, 402), (877, 424), (875, 439), (858, 432), (838, 421.6), (806, 420.6), (700, 437.4)], 29.4, 29.4, 3.6, M['ch2'], r=3); p.append(lp)
    T1, T2, Tp = tree(c1), tree(c2), tree(lp)
    for s in (1, -1):
        p.append(cq([(1008, 346.6), (1010, 330), (1330, 286.6), (1330, 303.6), (1130, 332)], 28.9, .8, .4, C, r=1, y=s * 28.1) if 0 else cq([(1003, 344), (1331, 299), (1331, 301.4), (1003, 346.4)], 28.75, .6, .2, K, r=0, y=s * 28.2)); [addp(p, lnC(T2, L, s, E, .16, .04, 8)) for L in ([(1005, 342), (1329, 297.6)], [(1006, 316), (1330, 271)])]; addp(p, lnC(T1, [(686, 375), (952, 340.4), (966, 353), (1000, 349)], s, E, .16, .04, 8)); addp(p, lnC(Tp, cmo([(534, 462), (640, 427.4), (728, 401.4), (744, 398.4), (846, 392.8), (858, 395.4), (867, 404), (873, 424)], 5), s, E, .2, .04, 6))
        FP = [(509, 418), (560, 409.6), (634, 397.6), (622, 416), (612, 428), (540, 453), (512, 464)]; q = pl(FP, Y + .5, 1.2, .3, B, s, 1); p.append(q); Tq = tree(joincopy([q, c1])); g = lambda L, r=.3: addp(p, gl(Tq, L, s, r, 'pin2', 2))
        for L in ([(530, 422), (600, 411), (670, 400.6)], [(547, 420), (563, 424), (582, 422.6), (593, 416)], [(532, 425.6), (546, 430), (565, 435), (586, 430), (606, 421.6), (619, 411)], [(540, 424.4), (558, 431.4), (578, 431), (600, 422), (622, 412), (650, 404)], [(518.6, 424), (517, 440), (518.6, 458)], [(515.4, 429), (516.4, 450), (512.8, 465)], [(537, 433), (541.6, 438.6), (538.4, 445)], [(534, 437.4), (530, 434), (527.6, 437.6), (530.4, 441.6), (536, 439), (536.4, 431), (529.6, 426), (522.4, 431), (521.4, 439), (526, 445), (534, 445.4)]): g(L)
        p += bolt_(737, 409, 29.4, 4.5, s) + bolt_(835, 403, 29.4, 4.5, s) + bolt_(963, 367.4, Y, 2.8, s) + bolt_(1130, 356.6, Y, 4.4, s) + bolt_(1315.4, 327.6, Y, 4.0, s) + bolt_(1271.4, 299.6, Y, 2.4, s)
        p += [disc(995.6, 364, Y + .3, 7.6, 1.6, s, K, 48), disc(995.6, 364, Y + 1.0, 6.9, 1.8, s, G, 48), disc(995.6, 364, Y + 1.15, 6.0, .8, s, G, 48)]; p += word('MONEY MAKER', (801, 384.6), (957, 361), Y, s, M['pin3'], 12.2) + crown(1026.6, 360.6, 17.6, Y, s, M['pin3'])
        q = cq([(1251, 285), (1255, 281), (1264, 280.4), (1268, 284), (1268, 309), (1264, 313.6), (1256, 314.4), (1251, 310)], 33, 3.2, 1.4, G, r=2, y=s * 30); p.append(q); addp(p, lnC(tree(q), [(1257, 286), (1257, 309)], s, M['gdd'], .5, .0, 4)); p.append(cq([(1107, 300.6), (1125, 298), (1124, 301), (1108, 303.4)], 28.4, .8, .3, K, y=s * 28))
    return J('Chassis', [q for q in p if q])
def build_grip():
    C, K, G, E = M['chs'], M['blk'], M['gld'], M['edg']; p = []; Hx, Hz = CAM.at_y(1077, 393, 28.6)
    hp = cq([(856, 392), (1010, 372), (1056, 520), (1060, 537), (1000, 566), (984, 575), (963, 579), (944, 576), (926, 562), (914, 541)], 15.2, 15.2, 5.6, C, r=3); hl = cr([(901, 380), (893, 408), (893, 420), (938, 548), (945, 555), (957, 554), (1008, 526), (1028, 514), (1000, 440), (985, 372)], 1); cut(hp, yprism([CAM.at_y(u, v, 11) for u, v in hl][::-1], -40, 40, C)); p.append(bevel(hp, 1.6, 2, 30))
    gr = cq(cmo([(978, 380), (977, 394), (973, 407), (966.6, 418), (966, 427), (971, 435), (981, 439.6), (990, 441), (994.4, 452), (996, 468), (1002, 478), (1009, 487), (1014, 502), (1018, 517), (1028, 530), (1040, 537)], 4) + [(1062, 535), (1100, 513), (1140, 440), (1150, 400), (1150, 340), (1050, 346), (990, 356)], 22, 22, 10.5, C, r=1); cut(gr, ycm(Hx, Hz, 18.6, 1, -40, 40, C, 72)); p.append(bevel(gr, 1.4, 2, 28)); 
    PN = cr([(1013, 390), (1041, 385), (1047, 371), (1049, 372), (1049, 390), (1055, 406), (1066, 416), (1083, 420), (1095, 436), (1107, 463), (1098, 503), (1092, 511), (1053, 523), (1043, 492), (1031, 467), (1026, 445), (1018, 431), (1008, 426), (1013, 416)], 1)
    for s in (1, -1):
        q = pl(PN, 22.9, 1.0, .3, M['lth'], s, 1); p.append(q); T = tree(q); p += scan(T, PN, s, M['lt2'], 3.0, 20, .3, .02) + scan(T, PN, s, M['lt2'], 3.0, -52, .3, .02); L = [(1033, 402, 8), (1032, 436, 8), (1046, 419, 6), (1075, 428, 6.4), (1091, 446, 7.4), (1096, 475, 7.4), (1036, 463, 6), (1052, 492, 7), (1078, 490, 6.6), (1064, 511, 6), (1087, 504, 5.4)]
        p += mono(1064, 458, 17, 23.0, s, M['pin3']); [p.extend(mono(u, v, h * .86, 23.0, s, M['pin3'])) for u, v, h in L]; addp(p, lnC(tree(gr), [(1056, 531.6), (1073, 523)], s, M['wht'], .28, .05, 4))
        addp(p, lnC(tree(hp), [(872, 404), (936, 549), (950, 562), (966, 566), (984, 563), (1034, 536)], s, E, .16, .04, 6))
    return J('Grip', [q for q in p if q])
def build_fairing():
    B, K, G = M['blu'], M['blk'], M['gld']; p = []; Y = 28.6
    UP = [(1121, 372), (1131, 372), (1140, 366), (1146, 351), (1151, 350), (1164, 345.4), (1186, 342), (1306, 324), (1307, 331), (1311, 340.4), (1276, 368), (1266, 363), (1190, 380), (1160, 392), (1144, 406), (1126, 436), (1121, 445), (1130, 414), (1129, 392)]
    bl_ = cr([(1096, 514), (1095, 505), (1132, 431), (1144, 410), (1165, 393.6), (1261, 363.6), (1272, 363.4), (1276, 369), (1268, 382)], 1)
    for s in (1, -1):
        u = pl(UP, Y + .55, 1.3, .3, B, s, 1); p.append(u); Tu = tree(u); q = cq(bl_, 32.6, 5.0, 2.8, B, r=1, y=s * 27.6); p.append(bevel(q, .7, 2, 25)); Tb = tree(q); g = lambda T, L, r=.32: addp(p, gl(T, L, s, r, 'pin2', 2))
        Tc = tree(joincopy([u, C2T]))
        for L in ([(1120.6, 371.4), (1130, 373), (1139, 367), (1144, 356), (1146, 349)], [(1160, 347), (1172, 344), (1188, 341.6), (1250, 332.4), (1306.6, 323.6)], [(1306.6, 323.6), (1307, 332), (1311.6, 340.4)], [(1311.6, 340.4), (1294, 354), (1276, 368.4)], [(1276, 368.4), (1272, 363.6), (1265, 362), (1240, 367), (1200, 377), (1172, 387), (1152, 396), (1139, 411), (1128, 430), (1120, 446)], [(1186, 342), (1204, 352), (1224, 360), (1238, 357.6), (1247, 349)], [(1188, 341.6), (1200, 349), (1216, 357), (1232, 356)], [(1166, 362), (1180, 360), (1205, 364), (1230, 366.4), (1254, 362), (1268, 355), (1277, 349)], [(1165, 373), (1184, 366.4), (1210, 367.4), (1235, 370), (1256, 365)], [(1158, 384), (1178, 374), (1205, 371), (1232, 371)], [(1150, 362), (1152.4, 354), (1160, 350.4), (1169, 354), (1174, 364), (1172.4, 375), (1165, 385)], [(1150, 362), (1154, 367), (1162, 367.4), (1167, 370)], [(1121, 372), (1129, 385), (1133, 400), (1129, 420)], [(1120, 387), (1128, 399), (1131, 414), (1126, 431)], [(1118, 399), (1126, 408), (1128.6, 420), (1124, 435)], [(1146, 350), (1148.6, 365), (1147.6, 382), (1137, 407)], [(1141, 379), (1140, 392), (1135, 409)], [(1154, 373), (1150, 388), (1139, 407)]): g(Tc, L)
        for L in ([(1109, 501.6), (1124, 470), (1143, 434)], [(1143, 434), (1155, 413), (1172, 401), (1218, 388), (1265, 375.6)], [(1265, 375.6), (1258, 384), (1190, 440), (1109, 501.6)], [(1115, 491), (1131, 466), (1149, 433), (1159, 418), (1176, 405), (1206, 397.6), (1250, 384)], [(1115, 491), (1164, 455), (1232, 403)], [(1143, 434), (1145, 445), (1153, 450.4), (1160, 447), (1163, 441)], [(1164, 435.6), (1159, 433), (1159, 426), (1165, 422), (1171.6, 425), (1174.6, 435), (1170, 447), (1155, 461), (1121, 487)], [(1149, 435), (1157, 420), (1170, 409.6), (1190, 404), (1220, 400), (1242, 391), (1261, 378)], [(1170, 415), (1180, 418), (1182.6, 429), (1175, 445)], [(1174, 412.6), (1185, 417.6), (1190, 424), (1188, 432.6)], [(1180, 411), (1191, 413), (1197, 421)], [(1172, 411.4), (1195, 410), (1224, 401.6)], [(1122, 482), (1128, 476), (1132, 471)]): g(Tb, L)
        p += bolt_(1217.4, 344, Y + .55, 4.2, s)
    return J('Fairing', [q for q in p if q])
def build_stock():
    B, K, C, D, G = M['blu'], M['blk'], M['chs'], M['dk'], M['gld']; p = []
    for s in (1, -1):
        for P in ([(1030, 276), (1144, 261.6), (1144, 286), (1140, 289), (1030, 303.4)], [(1152, 261), (1334, 237.6), (1337, 240), (1336, 265.6), (1152, 290)]): q = cq(P, 28.2, 4.6, 3.9, B, r=1, y=s * 23.6); p.append(bevel(q, .8, 2, 25))
        p.append(cq([(1139, 262), (1156, 260), (1156, 290), (1139, 292)], 25.6, 2, .6, K, y=s * 23)); p += [cq([(1028, 278), (1033, 277.4), (1033, 302.6), (1028, 303)], 28.6, 2, .5, B, y=s * 26)]
    p.append(xprism(hs([(21, 26), (21, 17)]), -556, -812, K)); p.append(xprism(hs([(26, 32), (26, 20)]), -690, -812, D)); p.append(xprism(hs([(14, 36.5), (21, 34), (21, 20)]), -606, -700, K))
    p.append(cq([(1034, 229.6), (1062, 226), (1066, 228), (1066, 238), (1062, 243), (1062, 262), (1034, 266)], 23.6, 23.6, 2.2, C, r=1)); q = cq([(1018, 262), (1062, 256), (1062, 276), (1018, 282)], 24.6, 24.6, .8, D, r=1); p.append(q)
    nk = hs([(9.4, 60.4), (13.4, 58.4), (15.4, 55), (15.4, 51.6), (12, 50)]); p.append(rloft([(-566, [(a, b - 3) for a, b in nk]), (-600, [(a, b - 2.6) for a, b in nk]), (-700, nk)], C))
    p.append(rloft([(-688, hs([(9.4, 61), (14.6, 58.6), (17.4, 53), (21.6, 40), (22.6, 31)])), (-700, hs([(9.4, 61.6), (15, 59), (18.4, 53), (23, 40), (24, 31)])), (-738, hs([(9.4, 62.4), (15, 60), (18.6, 53.6), (23.4, 40), (24.2, 31)])), (-752, hs([(9.4, 60.4), (15, 57.6), (18.6, 52.6), (23.4, 40), (24.2, 31)])), (-778, hs([(9.4, 51.4), (15, 49.2), (18.6, 47), (23.4, 39), (24.2, 31)])), (-818, hs([(9.4, 36.4), (15, 35.4), (18.6, 34), (23.4, 32), (24.2, 29)]))], C)); T = tree(p[-1])
    for i in range(11): x = -585 - 10.4 * i; zt = 57.6 + (x + 566) / -134 * 3.0; p.append(xprism(hs([(8.6, zt + .5), (9.4, zt - .3), (9.4, zt - 1.5)]), x, x - 5.4, C))
    for i in range(7):
        for j in range(5): p.append(xprism([(-7 + 3.2 * j, 62.2), (-5.2 + 3.2 * j, 62.2), (-5.2 + 3.2 * j, 60.8), (-7 + 3.2 * j, 60.8)], -702 - 5 * i, -705 - 5 * i, C))
    for s in (1, -1):
        p.append(cq([(1118, 224.4), (1160, 217.4), (1166, 220), (1171, 232), (1142, 237), (1134, 236)], 16.8, 1.4, .5, C, r=1, y=s * 15.4)); p.append(cq([(1067, 240), (1082, 236), (1078, 242), (1068, 252)], 15, 2, .5, C, y=s * 13)); addp(p, lnC(T, [(1172, 242), (1230, 231), (1284, 220)], s, M['blk'], .4, .0, 5))
        p += [disc(1244, 274, 28.6, 2.6, 1, s, K, 20)]
    # recoil pad, hinge and lower bracket
    DX = 4.6; mv = lambda L: [(u - 0 + DX, v) for u, v in L]
    a = scq(cr(mv([(657, 103), (662, 100.6), (668, 101), (668.6, 203), (663, 204), (658.6, 200), (658.6, 160)]), 1), 21.5, 7, C, r=1); b_ = scq(cr(mv([(667.6, 103), (671, 98.4), (680.6, 98.4), (685, 103), (684.4, 112), (681.4, 134), (681, 170), (681.6, 200), (678.6, 206), (671, 206.4), (667.6, 203)]), 2), 24.6, 8.4, M['rub'], r=1); p += [bevel(a, 1.6, 3, 28), bevel(b_, 1.6, 3, 28)]; p.append(scq(mv([(667.2, 103), (669, 103), (669, 202.6), (667.2, 202.6)]), 19, 2, K))
    zz = [SZ(118 + 3.4 * i) for i in range(23)]; p += [xprism([(-13 + 6.5 * j + (3.2 if i % 2 else 0), z - 1.0), (-8 + 6.5 * j + (3.2 if i % 2 else 0), z - 1.0), (-8 + 6.5 * j + (3.2 if i % 2 else 0), z + 1.0), (-13 + 6.5 * j + (3.2 if i % 2 else 0), z + 1.0)], SX(_np.interp(118 + 3.4 * i, [112, 134, 170, 200], [684.4, 681.4, 681, 681.6]) - 3 + DX), SX(_np.interp(118 + 3.4 * i, [112, 134, 170, 200], [684.4, 681.4, 681, 681.6]) + DX) - .6, M['rub']) for i, z in enumerate(zz) for j in range(4)]
    c = CAM.at_y(1283, 381, 14); p.append(cq([(1262, 372), (1290, 370), (1318, 363), (1320, 379), (1292, 385), (1286, 392), (1272, 392), (1258, 388)], 13.4, 13.4, 1.6, C, r=1)); p.append(cq([(1234, 372), (1256, 372), (1250, 416), (1246, 422), (1238, 421), (1232, 417)], 9, 9, 1.6, C, r=1)); p.append(cq(cr([(1291, 370), (1326, 350), (1326, 424), (1312, 422), (1298, 414), (1290, 400)], 3), 10, 10, 1.6, C, r=1))
    for s in (1, -1): p += [ycm(c[0], c[1], 7.4, s, 6, 14.0, K, 40), ycm(c[0], c[1], 4.6, s, 8, 15.0, G, 32), ycm(c[0], c[1], 2.6, s, 9, 15.4, M['gdd'], 20), ycm(c[0], c[1], 1.6, s, 9, 15.7, G, 6)]
    return J('Stock', [q for q in p if q])
def build_handle():
    G, K, D = M['gld'], M['blk'], M['gdd']; p = []; a = CAM.at_y(1012, 326.4, 28); b = CAM.at_y(1097, 314.4, 28); p.append(bar((a[0], 28, a[1]), (b[0], 28, b[1]), 2.6, G, 20)); c = CAM.at_y(1042.6, 331.4, 50); c = (c[0], c[1])
    p.append(lathe3(at3(c[0], 24, c[1]), at3(c[0], 51, c[1]), [(0, .3), (0, 4.4), (.2, 4.4), (.22, 6.2), (.3, 6.4), (.32, 5.4), (.38, 5.4), (.42, 7.0), (.94, 7.2), (1, 6.4), (1, .3)], G, 48))
    for i in range(28): t = 6.2832 * i / 28; p.append(bar((c[0] + 7.1 * math.cos(t), 36.5, c[1] + 7.1 * math.sin(t)), (c[0] + 7.1 * math.cos(t), 48, c[1] + 7.1 * math.sin(t)), .38, D, 5))
    p.append(cq([(1012, 322), (1034, 319), (1036, 327), (1032, 334), (1012, 334)], 30, 2.4, .8, G, r=1, y=27.6)); p.append(bar((a[0], -28, a[1]), (b[0], -28, b[1]), 2.4, G, 16)); p.append(xprism([(-44, c[1] - 5), (-26, c[1] - 5), (-26, c[1] + 5), (-44, c[1] + 5)], c[0] + 6, c[0] - 8, K)); p.append(xprism([(-44.6, c[1] - 3), (-43, c[1] - 3), (-43, c[1] + 3), (-44.6, c[1] + 3)], c[0] + 4, c[0] - 6, G)); return J('Handle', p)
def build_mag():
    B, K, G, L = M['blm'], M['blk'], M['gld'], M['blh']; p = []; Y = 17.4
    o = cq([(1124, 430), (1237, 380), (1236, 412), (1225.6, 549), (1213.4, 552), (1213, 556), (1200, 558.4), (1198, 553.4), (1142.6, 567.6), (1141, 571.4), (1121, 575), (1118, 566)], Y, Y, 6.4, B, r=1); p.append(bevel(o, .7, 2, 25)); T = tree(o)
    for s in (1, -1):
        p.append(cq([(1151.6, 460), (1190.6, 430), (1187, 553), (1147, 563)], Y + .8, 1.4, .7, B, r=1, y=s * (Y - .6))); p.append(cq([(1206, 420), (1231, 400), (1221, 548), (1200.6, 553)], Y + .8, 1.4, .7, B, r=1, y=s * (Y - .6))); p.append(cq([(1190, 529.4), (1198.6, 527.6), (1198.6, 531), (1190, 532.6)], Y + .9, .9, .3, L, r=1, y=s * Y)); addp(p, lnC(T, [(1140, 470), (1137, 564)], s, M['blh'], .16, .04, 8), lnC(T, [(1204, 440), (1199, 548)], s, K, .5, .0, 8))
    p.append(cq([(1130, 566), (1224, 545), (1224, 549.6), (1131, 571)], 15, 15, 1, K)); return J('Mag', [q for q in p if q])
def build_catch():
    G = M['gld']; o = cq([(1096, 512), (1120, 498), (1119, 510), (1110, 516), (1108, 526), (1100, 533), (1092, 531), (1088, 523), (1092, 516)], 6, 6, 1.6, G, r=2); p = [o]; p += [disc(1097, 523, 6.5, 2.6, 1.2, s, M['gdd'], 18) for s in (1, -1)] + [disc(1097, 523, 6.8, 1.5, 1.2, s, G, 14) for s in (1, -1)]; return J('Catch', p)
def build_optic():
    C, K, G, D, B = M['chs'], M['blk'], M['gld'], M['dk'], M['blu']; p = []; Y = 19; zl, zh = 80.0, 97.5
    P = [(858, 212), (913, 173), (922, 171), (1027, 160), (1052, 197), (1052, 204), (1037, 206), (1014, 208), (1014, 213), (884, 221), (868, 226), (858, 226)]; SE = lambda e: xprism(hs([(9.6 + e, 103.4 + e), (15.0 + e, 100.2 + e), (Y + e, 94.4 + e), (Y + e, 40)]), -400, -680, C); o = cq(P, Y, Y, .5, C, r=1); cut(o, SE(0), op='INTERSECT'); xt = at3(X_(884, 200, Y), 0, 0).x; xe = at3(X_(858, 215, Y), 0, 0).x
    for v in o.data.vertices: t_ = max(0, min(1, (v.co.x - xt) / (xe - xt))); v.co.y *= 1 - .16 * t_
    hd = cq([(1025, 160), (1040, 157), (1053, 159), (1063, 167), (1079, 189.6), (1079, 193), (1051, 196.8)], Y + .5, Y + .5, .5, B, r=2); cut(hd, SE(.5), op='INTERSECT'); lipo = cq([(1015, 199.4), (1051, 196), (1079, 192.4), (1078.4, 198), (1074, 201.6), (1037, 206), (1015, 208)], Y, Y, 2.0, C, r=1)
    ho = lambda e: xprism(hs([(9 + e, zh + e), (12 + e, zh - 1.4 + e), (13.6 + e, zh - 4.6), (13.6 + e, zl + 3.4), (12 + e, zl + .8 - e), (9 + e, zl - e)]), -420, -660, K); cut(o, ho(0)); cut(hd, ho(.4)); cut(lipo, ho(.2)); p.append(bevel(lipo, .7, 2, 25))
    W = [(880, 216), (881, 208), (917, 176), (926, 171.4), (1003, 164.6), (1012, 168), (1014.4, 176), (1014.4, 208), (888, 220.4)]; both(o, W, Y - 1.8, K); p += [pl([(872, 224), (874, 206), (914, 170), (926, 166), (1006, 160), (1018, 164), (1020, 212), (888, 226)], Y - 1.8, 1.5, .1, K, q, .4) for q in (1, -1)]; p += [bevel(o, .7, 2, 25), bevel(hd, .8, 2, 25)]; To = tree(o)
    A = CAM.at_y(858, 211.5, Y); B2 = CAM.at_y(913, 173, Y); dx, dz = B2[0] - A[0], B2[1] - A[1]; L = math.hypot(dx, dz); nx, nz = -dz / L * (1 if dz > 0 else -1), abs(dx) / L; nx = abs(nx); C_ = []; sl_ = lambda a, e: (A[0] + dx * a + nx * e, A[1] + dz * a + nz * e); _q = [sl_(.05, 2), sl_(.05, -1.5), sl_(.96, -1.5), sl_(.96, 2)]; _a = sum(_q[i][0] * _q[(i + 1) % 4][1] - _q[(i + 1) % 4][0] * _q[i][1] for i in range(4)); cut(o, yprism(_q if _a > 0 else _q[::-1], -14.4, 14.4, K))
    for i in range(12):
        for j in range(9): t0, t1 = .1 + .066 * i, .1 + .066 * i + .046; y0 = -10.4 + 2.33 * j; e = -1.2; C_.append([(A[0] + dx * a + nx * e, y, A[1] + dz * a + nz * e) for a, y in ((t0, y0), (t0, y0 + 1.65), (t1, y0 + 1.65), (t1, y0))][::-1])
    SC.append(cells(C_, M['am1'], (-nx * .9, 0, -nz * .9))); q = lambda e, a0, a1, w0, w1, m: xprism_s(A, dx, dz, nx, nz, e, a0, a1, w0, w1, m); GL.append(q(-.2, .05, .96, -14.4, 14.4, M['gls']))
    p.append(cq([(861, 223), (882, 221), (882, 243), (861, 247)], 13.6, 13.6, 1.6, C, r=1)); mt = cq([(862, 226), (1014, 208), (1037, 205), (1037, 226), (1012, 230), (862, 250)], 14.6, 14.6, 1.2, C, r=1); cut(mt, yprism([CAM.at_y(u, v, 14.6) for u, v in ((900.6, 221), (900.6, 228), (908.6, 227), (908.6, 220))], -30, 30, K)); p.append(mt); p.append(cq([(860, 238), (924, 228), (924, 236), (860, 246)], 14.4, 14.4, 1.4, K, r=1)); p.append(cq([(913, 160.6), (919, 158), (928, 158), (932, 161), (932, 166), (913, 168)], 5, 5, 1, C, r=1)); p.append(disc(917, 162, 5.4, 1.7, .8, 1, G, 14))
    for s in (1, -1):
        PL.append(sidecells([(888, 217), (888, 204), (915, 181.6), (964.6, 177), (964.6, 209)], 3.62, 5.0, 2.7, 3.9, -.105, Y - 1.7, s, M['amb'])); PL.append(sidecells([(985 + 16.4 * math.cos(6.2832 * i / 24), 191 + 19.6 * math.sin(6.2832 * i / 24)) for i in range(24)], 3.9, 5.0, 2.9, 3.9, -.105, Y - 1.7, s, M['amb']))
        rl = cq([(928, 220.6), (1000, 211.4), (1000, 229.6), (928, 238.4)], 18.6, 1.8, .8, C, r=1, y=s * 16.8); p.append(rl); p += [disc(982.6, 221.6, 19.0, 5.6, 1.2, s, K, 32), disc(982.6, 221.6, 19.6, 3.6, 1.2, s, G, 28), disc(982.6, 221.6, 19.8, 1.8, 1.2, s, M['gdd'], 6), disc(949, 227, 18.9, 4.2, .8, s, K, 24), disc(949, 227, 19.1, 3.2, .8, s, C, 24)]
        p.append(cq([(1014, 186.4), (1041, 183.4), (1050, 196), (1016, 199.6)], Y + .9, 1.2, .5, D, r=1, y=s * (Y - .2))); p += [disc(1021.4, 192.4, Y + 1.2, 5.0, 1.0, s, K, 32), disc(1021.4, 192.4, Y + 1.9, 4.0, 1.6, s, G, 32), disc(1021.4, 192.4, Y + 2.1, 2.4, 1.6, s, G, 28), disc(1021.4, 192.4, Y + 2.15, 1.0, 1.6, s, M['gdd'], 6)]; addp(p, lnC(To, [(860, 212.4), (914, 174.6), (923, 172.6), (1026, 161.6)], s, M['edg'], .18, .04, 5), lnC(To, W + W[:1], s, M['edg'], .16, .02, 5)); p.append(cq([(1003, 212.6), (1004.6, 212.4), (1004.6, 229), (1003, 229.2)], 14.9, .5, .1, K, y=s * 14.6))
        for i in range(3): p.append(disc(1006 + i * 5, 163 - i * .7, Y - 1.2, .5, .6, s, K, 8)) if 0 else None
    return J('Optic', [q for q in p if q])
def xprism_s(A, dx, dz, nx, nz, e, a0, a1, w0, w1, m):                                    # flat strip lying on the slanted front screen
    V = [tuple(at3(A[0] + dx * a + nx * k, w, A[1] + dz * a + nz * k)) for k in (e, e - .8) for a, w in ((a0, w0), (a0, w1), (a1, w1), (a1, w0))]; return fix_(_mesh('st', V, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], m))
def tryf(f, n):
    try: return f()
    except Exception:
        import traceback; e = traceback.format_exc().strip().split('\n'); print('BAD', n, [q.strip() for q in e if '<string>' in q][-3:], e[-1]); return cq([(700, 380), (710, 380), (710, 390), (700, 390)], 3, 3, .5, M['dk'])
PL = []; GC = []; SC = []
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('crx_' + n, a, b, **{**dict(metal=.35, rough=.42, wear='#8a8a8a', edge=.5, scratch=.12, dirt=.25, patch=.1, pits=.1, rust=.0), **k}, seed=sd)
    for n, a, b, k in (('blu', '#0a3f9c', '#08358a', dict(metal=.62, rough=.17, wear='#5b8fe0', edge=.5)), ('blm', '#0a3688', '#082c74', dict(metal=.55, rough=.26, wear='#4a7ccc', edge=.6)), ('blh', '#4f9be8', '#3f8adc', dict(metal=.3, rough=.3)), ('chs', '#2a2a2b', '#242425', dict(metal=.25, rough=.5, wear='#606062')), ('ch2', '#262627', '#202021', dict(metal=.2, rough=.46, wear='#5a5a5c')), ('brl', '#2c2d2f', '#262729', dict(metal=.55, rough=.36, wear='#77787c')), ('brs', '#4a4640', '#3c3933', dict(metal=.85, rough=.24, wear='#8c877c')), ('dk', '#1b1b1c', '#161617', dict(metal=.3, rough=.5, edge=.3)), ('blk', '#0a0a0b', '#070708', dict(metal=.1, rough=.65, edge=.1, scratch=.03)), ('gry', '#4a4a4c', '#3e3e40', dict(metal=.6, rough=.35)), ('gld', '#dcae48', '#c99a38', dict(metal=1.0, rough=.2, wear='#f6dc94', edge=.6)), ('gdd', '#6a4a16', '#543a10', dict(metal=.9, rough=.35)), ('pin2', '#e3c88e', '#d6b878', dict(metal=.25, rough=.38, edge=.1, scratch=.05)), ('pin3', '#cfa14c', '#be9040', dict(metal=.55, rough=.38, wear='#efd390', edge=.3)), ('edg', '#5e5e61', '#545457', dict(metal=.4, rough=.4, edge=.2)), ('lth', '#232324', '#1a1a1b', dict(metal=0, rough=.72, edge=.2)), ('lt2', '#3c3c3d', '#323233', dict(metal=0, rough=.7, edge=.1)), ('rub', '#2b2b2d', '#252527', dict(metal=0, rough=.68, wear='#4a4a4d', edge=.3)), ('wht', '#c8c8c8', '#b4b4b4', dict(metal=0, rough=.5))): M[n] = W_(n, a, b, 99010 + len(n) * 31 + sum(map(ord, n)), **k)
    energy('amb', '#ff9a10', 1.0); energy('am1', '#ffa41c', 1.0); M['am1'].use_backface_culling = True; M['gls'] = simple('crx_gls', '#c08a40', rough=.06); M['pin'] = M['dk']; M['chp'] = M['edg']; O = {}; PL.clear(); GC.clear(); SC.clear()
    for n, f in (('Barrel', build_barrel), ('Slide', build_slide), ('Frame', build_frame), ('Chassis', build_chassis), ('Grip', build_grip), ('Fairing', build_fairing), ('Stock', build_stock), ('Handle', build_handle), ('Mag', build_mag), ('Catch', build_catch), ('Optic', build_optic)):
        setk(1.0 if n == 'Barrel' else .70); k0 = [len(q) for q in (PL, SC, GL)]; O[n] = tryf(f, n); O[n].name = n
        for q in [O[n]] + [w for L_, a in zip((PL, SC, GL), k0) for w in L_[a:]]: squash(q)
        print('PART', n, len(O[n].data.polygons))
    O['PlasmaLeds'] = J('PlasmaLeds', list(PL)); O['PlasmaLeds'].name = 'PlasmaLeds'; O['PlasmaScreen'] = J('PlasmaScreen', list(SC)); O['PlasmaScreen'].name = 'PlasmaScreen'
    O['Trigger'] = J('Trigger', [cq(cmo([(946, 370), (948.6, 386), (950, 398), (949.6, 410), (946.4, 426)], 3) + [(954, 429)] + cmo([(955, 426), (961, 410), (963, 396), (962, 384), (961, 369)], 3), 4.6, 4.6, 1.4, M['gld'], r=.6)]); O['Trigger'].name = 'Trigger'; squash(O['Trigger'])
    for n, k in (('OpticGlass', GL),):
        if k: O[n] = join(n, list(k)); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(xat(px, py, y), 1), round(zp(px, py, y), 1)); pr('GRIP', 1000, 450); pr('TRIG', 950, 405); pr('FORE', 720, 435); setk(.7); print('SIGHT', round(X_(1040, 178, 0), 1), (80.0 + 97.5) / 2); tri_report(O)
    return finish(O, 'CRIME STOPPER', {}, {'Trigger': P3(*R_(956, 384, 0)), 'Mag': P3(*R_(1180, 420, 0))})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
