from mathutils import Vector
# BLACK HUNTER void rifle (game id bhn, build id bhx). Traced through the solved photo camera (refcam/bhx_side.py) on Mythic Grade/Black Hunter.jpg + its turnaround sheet. Maker marks are our own.
# Moving: Mag, Trigger.
_h = open(os.path.join(_d, 'tmi_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]; _h = _h[_h.index('_p0 ='):]
exec(_h.replace("'tmi_vp.py'", "'bhx_side.py'"))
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
R0 = random.Random(7); K_ = .885
SX = lambda u: -(u - 233) * K_
SZ = lambda v: (150.5 - v) * K_
def scroll(T, P, s, m, R, r, h=.05):                                                      # filigree: spirals with a tail, packed inside an outline
    out = []; us = [q[0] for q in P]; vs = [q[1] for q in P]; j = 0; v = min(vs) + R * .8
    while v < max(vs):
        u = min(us) + R * (.8 if j % 2 else 1.9)
        while u < max(us):
            a0 = R0.uniform(0, 6.28); d = 1 if R0.random() < .5 else -1; L = [(u + R * (1 - .8 * t / 13) * math.cos(a0 + d * t * .62), v + R * (1 - .8 * t / 13) * math.sin(a0 + d * t * .62)) for t in range(14)]; L = [q for q in L if inside(P, *q)]
            if len(L) > 5: addp(out, lnC(T, L, s, m, r * 1.45, h, 6))
            e = [(u + R * 1.05 * math.cos(a0 + 2.6 + .4 * k), v + R * (1.05 + .1 * k) * math.sin(a0 + 2.6 + .4 * k)) for k in range(5)]; e = [q for q in e if inside(P, *q)]
            if len(e) > 3: addp(out, lnC(T, e, s, m, r * 1.2, h, 6))
            u += R * 1.75
        v += R * 1.5; j += 1
    return out
def knot(T, L, w, per, s, m, r, rim=None):                                                # two strands woven along a line, with an optional pair of rims
    A = cmo(L, 1.2); D = [0]; [D.append(D[-1] + math.dist(a, b)) for a, b in zip(A, A[1:])]; N = []
    for i in range(len(A)): a, b = A[max(0, i - 1)], A[min(len(A) - 1, i + 1)]; q = math.dist(a, b) or 1; N.append((-(b[1] - a[1]) / q, (b[0] - a[0]) / q))
    of = lambda f: [(a[0] + n[0] * f(d), a[1] + n[1] * f(d)) for a, n, d in zip(A, N, D)]; out = []
    addp(out, lnC(T, of(lambda d: w * math.sin(d / per * 6.283)), s, m, r, .06, 3), lnC(T, of(lambda d: -w * math.sin(d / per * 6.283)), s, m, r, .06, 3))
    if rim: addp(out, lnC(T, of(lambda d: w * 1.45), s, rim, r * .9, .05, 6), lnC(T, of(lambda d: -w * 1.45), s, rim, r * .9, .05, 6))
    return out
def bgp(P, Y, s): return cq(P, Y + .1, .3, .02, M['egb'], r=0, y=s * (Y - .19))          # blackened recess behind flat engraving
def almond(u0, u1, v, h, y0, yh, m, s, a=0.0, b=1.0, g=0.0, p=.75):                       # pointed capsule standing off the side wall; a..b = part of its length
    ST = []; n = 18
    for i in range(n + 1):
        t = a + (b - a) * i / n; q = max(.02, math.sin(math.pi * t ** .8)) ** p; hh = h * K_ * q + g; yy = yh * q + g; ST.append((SX(u0 + (u1 - u0) * t), [(s * (y0 - 1.5 + (yy + 1.5) * math.sin(math.pi * k / 12)), SZ(v) + hh * math.cos(math.pi * k / 12)) for k in range(13)][::s]))
    return rloft(ST, m)
def mark(T, u, v, w, s, m, k):                                                            # own hunter signs: 0 eye over crossed blades, 1 claw, 2 crescent, 3 spear star
    o = []; L = {0: [[(-1, .8), (0, -1), (1, .8)], [(-1, -.9), (0, .95), (1, -.9)], [(-.4, -.1), (0, -.38), (.4, -.1), (0, .16), (-.4, -.1)]], 1: [[(-.6, -1), (-.2, 0), (-.5, 1)], [(0, -1), (.2, .1), (0, 1)], [(.6, -.9), (.5, .2), (.55, .9)], [(-.8, -.4), (.8, -.6)]], 2: [cmo([(.3, -1), (-.6, -.5), (-.7, .3), (.2, .95)], .2), cmo([(.3, -1), (-.1, -.3), (-.1, .4), (.2, .95)], .2), [(.4, 0), (.9, 0)], [(.65, -.3), (.65, .3)]], 3: [[(0, -1), (0, 1)], [(-.7, -.4), (.7, .4)], [(.7, -.4), (-.7, .4)], [(-.4, .8), (0, 1), (.4, .8)]]}[k]
    for q in L: addp(o, lnC(T, [(u + a * w, v + b * w) for a, b in q], s, m, .36, .06, 3))
    return o
def frame_(T, P, s, m, r=.3): return [q for q in [lnC(T, P + P[:1], s, m, r, .06, 5)] if q]
def screw(u, v, Y, r, s, m, m2, slot=True):
    p = [disc(u, v, Y + .2, r * 1.25, 1.2, s, m2, 32), disc(u, v, Y + .9, r, 1.8, s, m, 32)]
    if slot: c = CAM.at_y(u, v, Y); p.append(bar((c[0] - r * .55, s * (Y + .95), c[1]), (c[0] + r * .55, s * (Y + .95), c[1]), .32, M['blk'], 6))
    return p
def shose(L, r, m, s, **k): return hose([(u, v, s * y) for u, v, y in L], r, m, **k)      # sheet px do not shift with depth, so far-side tubes can be drawn directly
def build_barrel():
    D, K, E, L = M['drk'], M['blk'], M['edg'], M['stl']; p = []; X = SX
    p.append(lx(0, 0, [(-30, 5.2), (-1.5, 6.0), (0, 7.2), (0, 8.7), (-1.2, 9.5), (X(251), 9.9), (X(252.5), 9.9), (X(252.6), 9.0), (X(254.6), 9.0), (X(254.8), 10.3), (X(400), 10.3), (X(400), .3)], D, 72)); p.append(lx(0, 0, [(-28, .3), (-28, 5.4), (-30, 5.4), (-30, .3)], K, 24))
    r_ = cq([(265, 143), (265, 126), (269, 122), (350, 122), (350, 143)], 2.5, 2.5, .5, D, r=1); [cut(r_, yprism([CAM.at_y(u, v, 0) for u, v in q], -9, 9, K)) for q in ([(272, 129.7), (296, 129.7), (296, 132.5), (272, 132.5)], [(301, 129.7), (344, 129.7), (344, 132.5), (301, 132.5)])]; p.append(r_)
    for v in (138,): p += [cq([(266, v), (346, v), (346, v + 4), (266, v + 4)], 3.4, 3.4, .5, D, r=1)]
    T = tree(p[0]); [addp(p, lnC(T, [(238, 144.5), (250, 144)], s, E, .12, .03, 6), lnC(T, [(258, 143), (342, 143)], s, E, .1, .03, 12)) for s in (1, -1)]; return J('Barrel', p)
def build_collar():
    C, K, E, D, G = M['col'], M['blk'], M['edg'], M['drk'], M['eng']; p = []; X = SX
    o = lx(0, 0, [(X(362), .3), (X(362), 22.5), (X(346) - 1, 25.2), (X(345), 25.8), (X(345), 27.4), (X(346.5), 28.3), (X(391), 28.8), (X(392.5), 28.2), (X(392.5), .3)], C, 96); p.append(o); T = tree(o)
    p.append(lx(0, 0, [(X(356), 11.0), (X(352), 13.0), (X(351), 15.6), (X(360), 16.2), (X(362), 11.0)], D, 48))
    for i in range(6): t = math.radians(30 + 60 * i); p.append(bar((X(355), 13 * math.cos(t), 13 * math.sin(t)), (X(355), 24.5 * math.cos(t), 24.5 * math.sin(t)), 2.7, D, 8))
    p.append(lx(0, 0, [(X(392), 28.0), (X(392.4), 29.3), (X(394.4), 29.5), (X(395), 28.9), (X(395), 28.0)], E, 96)); p.append(lx(0, 0, [(X(345.2), 27.2), (X(345.2), 28.1), (X(347.0), 28.5), (X(347.4), 27.8)], E, 96))
    EM = [(353, 159), (358, 155), (362, 151), (366, 151), (371, 155), (376, 158), (376.5, 163), (373, 166), (366, 163.5), (361, 166), (355, 164)]
    for s in (1, -1):
        addp(p, paint(T, [(361, 367, 151.4), (356.6, 372, 154.8), (353.6, 376, 158.6), (354.4, 376.4, 162.8), (361, 372, 165.4)], s, K, .12, 6, 3), lnC(T, EM + EM[:1], s, E, .45, .06, 2)); p += [disc(u, v, 28.6, 1.5, .8, s, D, 14) for u, v in ((360, 160), (366, 157), (371, 162))]
    return J('Collar', p)
HB = [(8, 27.0), (15, 24.2), (21, 19.2), (25.2, 11.5), (27.0, 3), (27.2, -5.4)]
def build_body():
    B, K, E, G, D, H, C = M['bdy'], M['blk'], M['edg'], M['eng'], M['drk'], M['hrn'], M['crm']; p = []; X = SX
    fr = rloft([(x, hs(HB + [(20, -6.2)])) for x in (X(394), X(501))], B); mid = rloft([(x, hs([(5.5, 27.2), (5.6, 21.0), (15.5, 20.8), (20.4, 16.6), (21.8, 11), (22.6, 10.4), (22.8, 3.2), (24.2, 2.6), (24.4, -5.2), (18, -6.2)])) for x in (X(500), X(866))], B); lo = rloft([(x, hs([(27.0, -5.8), (26.4, -11.6), (23.2, -17.8), (16.4, -23.2), (7.6, -25.8)])) for x in (X(394), X(546))], M['bdk'])
    W1 = [(442, 143), (444.5, 139.6), (484, 139.6), (486.6, 142), (486.6, 149), (483, 153.6), (447, 153.6), (443, 150)]; both(fr, W1, 19.0, K)
    p += [fr, mid, lo]; T = tree(fr); Tm = tree(mid); Tl = tree(lo); p.append(lx(0, 0, [(X(543), .3), (X(543), 12), (X(860), 12), (X(860), .3)], D, 32))
    for s in (1, -1):
        PL.append(rloft([(x, [(s * a, b) for a, b in [(16, 14), (21.6, 12.5), (24.2, 6.5), (24.8, 2.5), (24.0, -2), (20.5, -5), (15, -5)]][::s]) for x in (X(442.4), X(486.2))], M['pur']))
        HO = [(396, 119.5), (440, 119.5), (498, 120), (500, 128), (499, 137.5), (489, 138.5), (478, 135.5), (447, 132.5), (424, 135), (408, 140), (400, 147), (396, 152)]; pn = lambda P, m, h: paint(T, P, s, m, h, 10, 3)
        addp(p, pn([(395.5, 498, 119.3), (395.5, 499.5, 124), (395.5, 499.5, 130, 133), (395.5, 470, 135, 134.4), (395.5, 425, 139, 134.5), (395.5, 407, 144, 140), (395.5, 399, 151, 147)], H, .35))
        addp(p, paint(T, [(433, 494, 127.5, 122.5), (428, 495.5, 128.6, 126), (440, 495, 130.4, 131), (462, 490, 131.4, 133.4)], s, C, .6, 12, 3), paint(T, [(405, 440, 126, 124.2), (402, 446, 127.4, 126)], s, M['crd'], .55, 8, 2))
        for L in ([(436, 128), (460, 125.6), (488, 123.6)], [(436, 129.4), (462, 128.6), (492, 128.4)], [(444, 130.6), (470, 131), (490, 132)], [(478, 124), (486, 127), (493, 130)]): addp(p, lnC(T, cmo(L, 4), s, M['crd'], .18, .6, 4))
        BD = [(499, 119), (501, 130), (499.5, 137), (495, 139), (486, 137.5), (470, 134.6), (447, 133.4), (426, 136), (411, 140.5), (403, 148), (400, 156)]; addp(p, lnC(T, cmo(BD, 3), s, E, .5, .15, 4)); FL = [(396, 154), (400, 147), (408, 140.4), (422, 136), (440, 133.5), (458, 133.6), (445, 137.5), (425, 139.6), (415, 143), (412, 150), (411.5, 155.5), (396, 155.5)]
        addp(p, lnC(T, cmo([(456, 137.4), (438, 138.4), (424, 140), (415, 143.5), (412.4, 150), (412, 156)], 3), s, E, .5, .15, 4)); p += scroll(T, FL, s, G, 2.5, .24, .1); FK = [(396, 157), (412, 157), (412, 182), (396, 182)]; p += scroll(Tl, FK, s, G, 3.4, .28, .1); addp(p, lnC(Tl, [(412, 157), (412, 166), (412, 178), (411, 181.5)], s, E, .5, .15, 4))
        addp(p, lnC(T, [(413, 147.2), (441, 147)], s, K, .4, .0, 6), lnC(T, [(488, 147), (500, 147)], s, K, .4, .0, 6)); addp(p, *[lnC(Tl, [(413, 157.6), (451, 157.6), (453, 159), (487, 159), (489, 157.6), (545, 157.6)], s, E, .2, .05, 6)]); addp(p, lnC(T, [(442, 143), (444, 139), (485, 139), (487.4, 142), (487.4, 149.5), (483.6, 154.4), (446, 154.4), (442, 150), (442, 143)], s, E, .4, .1, 3))
        addp(p, tube(Tl, [(416, 170), (440, 170.4), (470, 170), (506, 169)], s, M['crd'], 1.1, .3, .1, 8, 4, .1, 1), lnC(Tl, cmo([(414, 169), (440, 167.4), (470, 168.2), (507, 169)], 5), s, K, .5, .0, 6), lnC(Tl, cmo([(414, 171), (440, 173), (470, 172), (507, 169)], 5), s, K, .5, .0, 6)); p += [disc(429, 170, 25.6, 1.7, .8, s, K, 18)]
        addp(p, lnC(Tm, [(502, 138.4), (583, 138.4)], s, E, .16, .04, 10), lnC(Tm, [(502, 147), (700, 146.6)], s, K, .35, .0, 10), lnC(Tm, [(586, 139), (788, 138.6)], s, K, .3, .0, 10))
        # blade shaped plate that runs into the fox
        q = cq([(664, 152), (667, 149), (690, 146.4), (708, 144), (712, 156), (668, 156)], 26.4, 1.6, .5, B, r=1, y=s * 24.8); p.append(q); p.append(cq([(692, 143), (697, 141), (708, 140.6), (708, 144), (692, 146)], 25.4, 1.2, .4, D, y=s * 24)); addp(p, lnC(tree(q), [(666, 151), (668, 149.6), (708, 145)], s, E, .16, .04, 5))
        PL.append(bar((X(746), s * 23.6, SZ(150.8)), (X(824), s * 23.6, SZ(150.8)), 1.9, M['pur'], 14)); p.append(cq([(744, 146.5), (828, 146.5), (828, 148.4), (744, 148.4)], 26, 1.4, .3, D, y=s * 24.4)); p.append(cq([(744, 153.4), (800, 153.4), (798, 156.4), (744, 156.4)], 26, 1.4, .3, D, y=s * 24.4))
        PL.append(bar((X(447), s * 24.7, SZ(146.2)), (X(482), s * 24.7, SZ(146.2)), .9, M['puh'], 10)); PL.append(bar((X(750), s * 25.2, SZ(150.2)), (X(822), s * 25.2, SZ(150.2)), .55, M['puh'], 8)); PL.append(bar((X(502), s * 9.6, SZ(122.6)), (X(624), s * 9.6, SZ(122.6)), 2.9, M['pur'], 18)); p.append(bar((X(500), s * 15.6, SZ(124.6)), (X(628), s * 15.6, SZ(124.6)), 2.0, D, 14))
    # engraved top spine
    p.append(cq([(394, 119.2), (640, 119.2), (640, 121.6), (394, 121.6)], 6.6, 6.6, .4, M['bdy'], r=0)); zt = SZ(119.2)
    for k in range(2):
        L = [(X(395 + i * .9), (4.0 if k else -4.0) * math.sin(i * .9 / 8 * 6.283)) for i in range(int(243 / .9))]; p.append(hose3([(x, y, zt + .15) for x, y in L], .34, G))
    for y in (-5.6, 5.6): p.append(bar((X(395), y, zt + .05), (X(640), y, zt + .05), .4, E, 6))
    return J('Body', [q for q in p if q])
def hose3(P, r, m, n=5):
    V = []; F = []; A = [at3(*q) for q in P]
    for i, a in enumerate(A):
        t = (A[min(i + 1, len(A) - 1)] - A[max(i - 1, 0)]).normalized(); u = t.cross(Vector((0, 0, 1))).normalized(); w = u.cross(t); V += [tuple(a + (u * math.cos(6.2832 * k / n) + w * math.sin(6.2832 * k / n)) * r) for k in range(n)]
    for i in range(len(A) - 1): F += [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for k in range(n)]
    F += [tuple(range(n))[::-1], tuple(range((len(A) - 1) * n, len(A) * n))]; return fix_(_mesh('h3', V, F, m))
def build_rod():
    D, K, E, G, A, B = M['drk'], M['blk'], M['edg'], M['eng'], M['gld'], M['bdy']; p = []; X = SX; zr = SZ(105.2)
    p.append(lx(0, zr, [(X(511), .3), (X(511), 3.6), (X(512), 4.3), (X(800), 4.3), (X(800), .3)], D, 40)); p.append(cq([(640, 119), (788, 118.4), (788, 121), (640, 121)], 5, 5, .6, D))
    out = [(5.0, 46.2), (9.4, 43.6), (12.0, 38), (17.6, 27), (19.6, 21), (18.0, 20.4), (15.8, 26.4), (10.0, 37.4), (7.8, 41.4), (4.2, 43.6)]
    for a, b in ((514.5, 528.5), (557, 569)):
        for s in (1, -1):
            pr = [(0, 46.8), (5.0, 46.2), (9.4, 43.6), (12.4, 38), (17.8, 28), (20.6, 21.0), (18.4, 20.4), (15.6, 27), (10.0, 37.4), (7.6, 41.4), (4.2, 43.4), (0, 44.0)]; o = xprism([(s * y, z) for y, z in pr][::s], X(a), X(b), B); p.append(o)
            for x in (a + .8, b - .8): p.append(hose3([(X(x), s * y, z + .15) for y, z in pr[:6]], .75, E, 6))
            c = (a + b) / 2; w = (b - a) * .24 * K_; Q = pr[:6]; D_ = [0]; [D_.append(D_[-1] + math.dist(q, r)) for q, r in zip(Q, Q[1:])]
            for k in (1, -1):
                P = []
                for i in range(46): d = D_[-1] * i / 45; j = max(n for n in range(5) if D_[n] <= d + 1e-9) if d < D_[-1] else 4; t = (d - D_[j]) / (D_[j + 1] - D_[j]); y = Q[j][0] + (Q[j + 1][0] - Q[j][0]) * t; z = Q[j][1] + (Q[j + 1][1] - Q[j][1]) * t; P.append((X(c) + k * w * math.sin(d * .95), s * (y + .25), z + .2))
                p.append(hose3(P, .42, A, 6))
    return J('Rod', p)
def build_covers():
    H, E, G, A, K = M['hrn'], M['edg'], M['eng'], M['gld'], M['blk']; p = []; X = SX
    for s in (1, -1):
        pr = [(8.6, 28.8), (15, 28.2), (20.6, 25.4), (24.4, 20.6), (26.0, 15), (26.0, 11.8), (22, 11.6), (21, 17), (15, 22), (8.6, 22.4)]; o = rloft([(x, [(s * a, b) for a, b in pr][::s]) for x in (X(583), X(600), X(700), X(787.5))], H); cut(o, yprism([CAM.at_y(*q, 0) for q in ((560, 100), (631, 100), (627, 124.4), (610, 125), (586, 126), (560, 126))], -50, 50, H), yprism([CAM.at_y(*q, 0) for q in ((560, 137.6), (588, 137.6), (584, 134), (581, 126), (560, 124))], -50, 50, H)); p.append(o); T = tree(o)
        lo_ = [(585, 134.6), (600, 135.6), (690, 135.2), (770, 134.8), (784, 134.4)]; p += knot(T, lo_, .75, 3.2, s, A, .2, A); up = [(588, 128), (598, 130.6), (606, 133.4)]; 
        L1 = cmo([(587, 128), (597, 131), (607, 134)], 3); L2 = cmo([(612, 126.4), (628, 125), (640, 119.8), (655, 117.8)], 3); L3 = cmo([(753, 117.8), (766, 121), (778, 126.4), (785, 130)], 3); L4 = cmo([(786, 133), (776, 133.4), (764, 131)], 3)
        for L in (L1, L2, L3): addp(p, lnC(T, L, s, A, .42, .1, 4))
        addp(p, lnC(T, [(585, 127), (610, 126), (627, 125), (631, 118)], s, E, .4, .1, 4), lnC(T, [(585, 127), (586, 133), (589, 136.6), (780, 136), (786, 133.4), (787, 126)], s, E, .4, .1, 5))
        p += scroll(T, [(587, 129), (597, 132), (606, 134.6), (589, 135)], s, G, 1.7, .2); p += scroll(T, [(612, 126), (629, 124.6), (642, 118.2), (632, 118)], s, G, 1.8, .2); p += scroll(T, [(768, 120), (787, 119), (786, 128), (778, 125)], s, G, 1.9, .2); p += scroll(T, [(764, 132), (775, 133), (785, 131), (786, 134), (766, 134)], s, G, 1.3, .18)
        p.append(txS('NX-13 NIGHTFALL', 700, 758, 127.6, T, s, M['wht'], 5.6)); p += scroll(T, [(671, 124.5), (680, 125), (681, 130), (676, 129)], s, M['wht'], 1.5, .2) + mark(T, 688, 127, 3.4, s, M['wht'], 2)
        addp(p, lnC(T, [(640, 124.4), (700, 123.6), (760, 124)], s, E, .1, .02, 10))
    return J('Covers', [q for q in p if q])
def txS(t, u0, u1, v, T, s, m, h):                                                        # own text laid on a leaning wall: placed at the wall depth found under its centre
    q = [hit(T, u0 + (u1 - u0) * i / 6, v)[0] for i in range(7)]; Y = max(abs(e.y) for e in q if e is not None) / abs(at3(0, 1, 0).y); return tx(t, (u0, v), (u1, v), Y + .15, s, m, h)
def build_fox():
    M1, M2, E, K = M['fox'], M['fxd'], M['edg'], M['blk']; p = []; c = 727
    N = dict(tip=(-20.5, 133, 28.6), ein=(-10, 139.4, 31), brow=(0, 138.2, 32.4), eo=(-17.4, 146, 30), chk=(-20.4, 152.6, 29), clo=(-15.6, 159.6, 30.2), jaw=(-6.4, 167, 32), nose=(0, 173.4, 33.6), sn=(0, 156, 37.4), sn2=(0, 146, 35.8), ei=(-5.2, 154.4, 33.6), ex=(-14, 149.6, 32), et=(-9, 149.6, 33.4), eb=(-10, 154.6, 32.6), em=(-15.4, 140, 29.2))
    F_ = [('tip', 'ein', 'em'), ('tip', 'em', 'eo'), ('em', 'ein', 'eo'), ('ein', 'brow', 'sn2'), ('ein', 'sn2', 'et'), ('ein', 'et', 'ex'), ('ein', 'ex', 'eo'), ('eo', 'ex', 'chk'), ('chk', 'ex', 'eb'), ('chk', 'eb', 'clo'), ('clo', 'eb', 'ei'), ('clo', 'ei', 'jaw'), ('jaw', 'ei', 'sn'), ('jaw', 'sn', 'nose'), ('ei', 'et', 'sn2'), ('ei', 'sn2', 'sn'), ('et', 'ei', 'eb'), ('et', 'eb', 'ex')]
    rim = ['tip', 'eo', 'chk', 'clo', 'jaw', 'nose']
    for s in (1, -1):
        V = []; F = []; ix = {}
        def vid(n, q, d=0):
            k = (n, 0 if N[n][0] == 0 else q, d)
            if k not in ix: a = N[n]; ix[k] = len(V); V.append(tuple(at3(SX(c + a[0] * q), s * (24.6 if d else a[2]), SZ(a[1]))))
            return ix[k]
        for q in (1, -1):
            for f in F_: t = [vid(n, q) for n in f]; F.append(tuple(t))
            for a, b in zip(['brow', 'ein'] + rim, ['ein', 'tip'] + rim[1:]): F.append((vid(a, q), vid(b, q), vid(b, q, 1), vid(a, q, 1)))
        lp = ['brow', 'ein'] + rim; F.append(tuple([vid(n, 1, 1) for n in lp] + [vid(n, -1, 1) for n in lp[-2:0:-1]])); o = fix_(_mesh('fox', V, F, M1)); p.append(o); T = tree(o)
        for q in (1, -1):
            g = lambda L: [(c + q * a, b) for a, b in L]
            addp(p, lnC(T, cmo(g([(-14, 149.4), (-10.5, 148.8), (-6.5, 151.4), (-5.2, 154.4), (-9, 154.6), (-13, 152), (-14, 149.4)]), 1.5), s, K, .55, .05, 2), lnC(T, cmo(g([(-13, 150.4), (-9.6, 151.4), (-6, 154)]), 1.5), s, M['eng'], .6, .1, 2), lnC(T, cmo(g([(-20, 134), (-17.6, 140), (-16, 145)]), 2), s, E, .4, .05, 3), lnC(T, cmo(g([(-19.6, 134), (-14, 137.4), (-10, 140.6), (-6, 147), (-3.4, 153), (-2.6, 162), (-1.2, 171)]), 2), s, K, .4, .02, 3), lnC(T, cmo(g([(-16.6, 146), (-19.4, 152), (-15, 158.6), (-6.2, 166), (-1, 172)]), 2), s, E, .4, .05, 3), lnC(T, cmo(g([(-16, 153), (-13, 157.6), (-6.4, 163), (-2.4, 168)]), 2), s, K, .3, .02, 3), lnC(T, cmo(g([(-17.6, 137.4), (-14.8, 142.6)]), 2), s, K, .8, .0, 3))
            for k in range(4): addp(p, lnC(T, cmo(g([(-8.4 + k * 2.1, 141 - k * .4), (-6.4 + k * 1.7, 144.6), (-4.6 + k * 1.3, 148)]), 2), s, M2, .22, .05, 3))
        p.append(disc(727, 172.4, 34.2, 1.2, .8, s, K, 12))
    return J('Fox', [q for q in p if q])
def build_under():
    B, K, E, G, D, S = M['bdy'], M['blk'], M['edg'], M['eng'], M['drk'], M['slv2']; p = []; X = SX
    [PL.append(bar((X(546), y, SZ(168) + 6.6 * .5), (X(640), y, SZ(168) + 6.6 * .5), 1.3, M['puh'], 8)) for y in (7.6, -7.6)]; PL.append(lx(0, SZ(168), [(X(538), .3), (X(538), 8.8), (X(660), 8.8), (X(660), .3)], M['pur'], 32)); p.append(cq([(546, 158), (690, 157), (690, 162), (560, 162)], 9, 9, .6, D))
    o = rloft([(x, hs([(25.4, SZ(162.4)), (25.8, SZ(172)), (24.0, SZ(181)), (18, SZ(188.6)), (12.6, SZ(188.8)), (13, SZ(186)), (20.2, SZ(179)), (21.6, SZ(171)), (21.4, SZ(162.4))])) for x in (X(583), X(628))], B); p.append(o); To = tree(o)
    bk = rloft([(x, hs([(25.4, SZ(162.4)), (25.8, SZ(172)), (24.2, SZ(180)), (20, SZ(183)), (9, SZ(183))])) for x in (X(626), X(790))], B); both(bk, [(695, 160), (695.6, 166.4), (698, 168), (757, 167.4), (760, 160)], 24.6, B); both(bk, [(622, 178.6), (752, 177.6), (752, 181.6), (622, 182.4)], 20, K); p.append(bk); Tb = tree(bk)
    p.append(cq([(618, 183), (752, 181.6), (753.5, 191), (621, 193), (618, 190)], 19.6, 19.6, 1.4, D, r=1)); p.append(cq([(628, 176), (752, 176), (752, 178), (628, 178)], 24.8, 24.8, .5, B, r=0))
    for s in (1, -1):
        PL.append(cq([(626, 178.4), (750, 177.8), (750, 181.8), (626, 182.4)], 21, .8, .2, M['pur'], r=0, y=s * 19.8)); p.append(disc(624, 181, 24.4, 2.1, 3, s, D, 20)); p.append(disc(624, 181, 24.7, 1.2, 1, s, E, 14))
        addp(p, lnC(To, [(584, 163.6), (584, 172), (584, 181), (585, 187.4)], s, E, .5, .1, 4), lnC(To, [(584, 163.4), (627, 163.4)], s, E, .3, .06, 6), lnC(Tb, [(628, 163.4), (694, 163.4)], s, E, .24, .06, 6), lnC(Tb, [(696, 163), (696.6, 167.2), (699, 169), (757, 168.4), (760.6, 163)], s, E, .28, .06, 4), lnC(Tb, [(628, 175.4), (752, 174.8)], s, E, .16, .04, 8))
        p += scroll(To, [(587, 164.6), (601, 164.6), (596, 169), (590, 170)], s, G, 1.9, .3); p += scroll(To, [(610, 164.6), (621, 164.6), (614, 169.4)], s, G, 1.6, .24); p += [q for a, b in ((587.6, 172), (595, 172)) for q in (disc(a, b, 26.1, 1.7, 1.2, s, S, 20), disc(a, b, 26.3, .9, 1.2, s, D, 14))]
        W = [(757, 184.4), (757, 180), (766, 174), (778, 170), (789, 163.4), (800, 161), (843, 161), (847, 164.4), (847, 179), (844, 181)]; w_ = cq(W, 28.0, 2.6, 1.5, B, r=1, y=s * 26); p.append(w_); Tw = tree(w_); p.append(bgp([(761, 184), (761, 181), (768, 176.4), (780, 172.4), (791, 165.8), (801, 163), (841.6, 163), (844.6, 166), (844.6, 178.8)], 28, s)); p += scroll(Tw, cr([(763, 183), (768, 176), (780, 172), (791, 166), (800, 163.6), (841, 163.6), (844, 167), (844, 178.4)], 1), s, G, 3.0, .28); p += frame_(Tw, [(759, 184.6), (759, 181), (767, 175.6), (779, 171.6), (790, 165), (800, 162.4), (842, 162.4), (845.4, 165), (845.4, 179.4)], s, E, .3)
        for i in range(3): addp(p, lnC(Tw, [(804 + 14 * math.cos(t / 9 * 3.14 + 3.14) * (1 - i * .28), 179 + 13 * math.sin(t / 9 * 3.14 + 3.14) * (1 - i * .28)) for t in range(10)], s, E, .3, .08, 3))
    p.append(cq([(757, 163), (846, 162), (846, 178), (757, 182)], 24, 24, 1.0, D))
    return J('Under', [q for q in p if q])
def build_recv():
    B, K, E, G, D, A, C, S = M['rcv'], M['blk'], M['edg'], M['eng'], M['drk'], M['gld'], M['col'], M['slv2']; p = []; X = SX
    o = rloft([(x, hs([(19, SZ(97)), (23.6, SZ(100)), (27.8, SZ(106)), (28.2, SZ(108)), (28.2, SZ(133)), (26, SZ(135)), (16, SZ(135))])) for x in (X(788), X(937))], B); p.append(o); T = tree(o); p.append(rloft([(x, hs([(17.6, SZ(98.4)), (22, SZ(101)), (25.8, SZ(107)), (25.8, SZ(133)), (17, SZ(134))])) for x in (X(785.6), X(790))], D)); p.append(cq([(784, 99), (800, 97), (800, 112), (784, 112)], 11, 11, 1, D))
    sh = rloft([(X(u), hs([(w * .55, SZ(v)), (w * .86, SZ(v + 3.4)), (w, SZ(v + 7.6)), (w, SZ(104)), (w - 3, SZ(105))])) for u, v, w in ((882, 95.6, 22), (888, 93, 24), (912, 89.6, 26), (965, 89.6, 27), (985, 91.4, 27), (1002, 94.4, 25.4))], C); p.append(sh); Ts = tree(sh); b2 = cq([(960, 96), (1004.6, 95), (1005, 108.4), (960, 109)], 26.6, 26.6, 2.4, C, r=1); p.append(b2)
    rb = cq([(936.6, 98), (985, 99), (989.6, 101.6), (989.6, 107.4), (973, 108.6), (964, 119), (957, 121.4), (951, 133), (948, 146), (944, 146), (937, 134)], 30.2, 30.2, 2.0, B, r=1); p.append(rb); Tr = tree(rb); lb = cq([(953, 132.6), (977, 132), (983, 122), (989, 119.6), (1005, 119.6), (1005, 147.6), (979, 147.6), (976, 143), (950, 142.6)], 29, 29, 1.8, B, r=1); p.append(lb); Tl = tree(lb)
    p.append(cq([(950, 106), (1000, 106), (1000, 136), (946, 140)], 23, 23, .8, K)); p += [cq([(956 - i * .8, 113.4 + i * 4.2), (996, 112 + i * 4.2), (996, 114.4 + i * 4.2), (955 - i * .8, 115.8 + i * 4.2)], 25.4, 25.4, .5, D) for i in range(5)]
    dk = cq([(762, 134), (950, 134), (950, 151), (930, 151), (926, 149), (870, 149.6), (861, 153), (855, 164), (849, 175), (846, 175), (846, 160), (790, 159), (762, 157)], 24.6, 24.6, 1.2, D, r=1); p.append(dk); Td = tree(dk); p.append(cq([(862, 152), (878, 150), (878, 172), (868, 171), (860, 166)], 15, 15, .8, K))
    for s in (1, -1):
        F1 = [(790, 107.6), (934, 107.6), (934, 133), (790, 133)]; p += frame_(T, F1, s, E, .5); p += knot(T, [(792, 102.4), (840, 102.4), (884, 102.2)], 1.6, 8.5, s, G, .3, E); addp(p, lnC(T, [(789, 98), (789, 107), (789, 134)], s, E, .5, .1, 4))
        p += [bgp([(791, 108.6), (812, 108.6), (799, 114.5), (795, 119), (800, 125), (814, 132), (791, 132)], 28.2, s), bgp([(846, 108.6), (866.4, 108.6), (866.4, 132), (842, 132), (857, 126), (863.6, 119), (856, 112)], 28.2, s)]; p += scroll(T, [(792, 109), (806, 109), (799, 114), (794, 119), (799, 126), (808, 131), (792, 131.4)], s, G, 1.9, .22); p += scroll(T, [(848, 109), (866, 109), (866, 131), (846, 131), (857, 125), (862, 119), (856, 113)], s, G, 2.0, .22); p += [lnC(T, [(867, 109), (867, 131.6)], s, G, .2, .05, 6)]
        p += mark(T, 874, 120, 9, s, G, 1) + mark(T, 909, 120, 11, s, G, 0); addp(p, lnC(T, [(884, 131), (898, 118), (909, 109.4), (921, 119), (932, 131)], s, G, .24, .05, 4), lnC(T, cmo([(905, 113.4), (909, 111.6), (913, 113.4), (909, 115.4), (905, 113.4)], 1), s, G, .2, .05, 2)); p += [disc(909, 113.4, 28.5, .9, .5, s, G, 12)]
        a = almond(793.6, 861, 119, 10.2, 28.2, 6.0, B, s); p.append(a); Ta = tree(a); PL.append(almond(793.6, 861, 119, 10.2, 28.2, 6.0, M['pud'], s, .30, .58, .35)); p.append(almond(792.4, 862.4, 119, 11.4, 27.6, 1.8, E, s)); p += scroll(Ta, [(835, 112), (855, 117), (855, 121), (835, 127)], s, G, 1.7, .2) + scroll(Ta, [(799, 117), (811, 111), (811, 127), (799, 121)], s, G, 1.7, .2)
        for u in (812.6, 833.0): t = (u - 793.6) / 67.4; q = math.sin(math.pi * t ** .8) ** .75; p.append(hose3([(X(u), s * (28.2 + 6.0 * q * math.sin(math.pi * k / 12) + .35), SZ(119) + (10.2 * K_ * q + .3) * math.cos(math.pi * k / 12)) for k in range(13)], .45, E, 6))
        SC = [(911, 91.2), (964, 91), (964, 95.6), (912, 96.4)]; p += scroll(Ts, SC, s, G, 1.8, .24); p += frame_(Ts, [(909, 90.6), (966, 90.4), (966, 96.4), (911, 97)], s, E, .28); p += scroll(Ts, [(886, 97), (898, 92.6), (908, 96), (900, 100)], s, G, 1.8, .22); addp(p, lnC(Ts, [(883, 101), (893, 98.6), (908, 92)], s, E, .28, .06, 4))
        p += frame_(Tr, [(939, 100), (984, 101), (987.6, 103), (987.6, 106), (972, 106.8), (963, 117.4), (956, 119.6), (949.6, 131.6), (948, 137), (939, 133)], s, E, .4); p.append(bgp([(940, 101), (984, 102), (987, 105.6), (971.4, 106.4), (962, 117), (955.4, 119.2), (949, 131.4), (940, 131.6)], 30.2, s)); p += scroll(Tr, [(941, 102), (984, 103), (984, 105), (970, 106), (961, 116), (954.4, 118.6), (948, 131), (941, 131)], s, G, 2.5, .28)
        p += frame_(Tl, [(953.4, 134.4), (978, 134), (984.6, 123.6), (990, 121.4), (1003.2, 121.4), (1003.2, 145.8), (980, 145.8), (977, 141.4), (952, 141)], s, E, .4); p += [bgp([(953.4, 134.8), (979, 134.6), (977, 140.8), (953.4, 140.6)], 29, s), bgp([(985, 124.4), (990, 122), (1002.8, 122), (1002.8, 145), (981, 145)], 29, s)]; p += scroll(Tl, [(954, 135.4), (977, 135.4), (977, 140), (954, 140)], s, G, 1.9, .26) + scroll(Tl, [(985, 125), (990, 123), (1002, 123), (1002, 131), (992, 128), (984, 131)], s, G, 1.8, .24); addp(p, lnC(Tl, [(983, 134), (991, 143), (1000, 134), (1001, 130)], s, E, .28, .06, 3), lnC(Tl, [(985, 132), (991, 127), (998, 133), (991, 140), (985, 132)], s, G, .24, .06, 3))
        # purple line, gold bridle and braid
        PL.append(bar((X(842), s * 25.6, SZ(139.6)), (X(931), s * 25.6, SZ(139.6)), 1.9, M['pur'], 14)); [p.append(shose(L, .85, A, s, n=7, step=2)) for L in ([(781, 160, 28.8), (800, 153, 27.8), (820, 143.6, 26.6), (834, 137, 27), (846, 136, 27.2), (900, 136, 27.2), (936, 136, 27.4)], [(783, 161.6, 28.8), (802, 154.6, 27.8), (822, 145.4, 26.6), (836, 139, 27), (844, 137.4, 27.2)], [(842, 143.6, 27), (880, 143.4, 27), (934, 143.4, 27.2)])]
        PL.append(bar((X(844), s * 27.2, SZ(139.2)), (X(928), s * 27.2, SZ(139.2)), .55, M['puh'], 8)); br = cq([(929, 135), (944, 134), (951, 137), (951, 143), (947, 147), (930, 144.6)], 28.4, 2.6, 1.2, A, r=1, y=s * 27.4); p.append(br); Tb = tree(br); [addp(p, lnC(Tb, [(931 + 4 * k, 135), (936 + 4 * k, 140), (931 + 4 * k, 145.6)], s, M['gdd'], .5, .05, 2), lnC(Tb, [(935 + 4 * k, 135), (931 + 4 * k, 140), (935 + 4 * k, 145.6)], s, M['gdd'], .5, .05, 2)) for k in range(4)]
        p.append(cq([(829, 148), (838, 148), (839, 149.4), (839, 153.6), (837, 155), (830, 155), (828.6, 153), (828.6, 149.4)], 25.6, 1.0, .4, S, r=1, y=s * 25)); p.append(cq([(831, 150), (836.6, 150), (836.6, 153.4), (831, 153.4)], 26.1, .5, .1, K, y=s * 25.8))
        p += [cq([(794, 134), (806, 134), (803, 141), (800, 143), (797, 141)], 26, 1.4, .4, K, y=s * 25)]
        for u0, u1, v0, v1 in ((916, 926, 151, 162), (928, 955, 152, 161), (958, 968, 152, 160), (973, 984, 153, 161)): p.append(cq([(u0, v0), (u1, v0), (u1, v1), (u0, v1)], 21.5, 2.4, .5, D if u1 - u0 > 10.5 else B, r=1, y=s * 19.6))
        p += [disc(u, v, 23, r, 1.2, s, A, 14) for u, v, r in ((962, 156, 1.5), (976, 157, 1.8), (981, 158, 1.2))]
    p.append(cq([(908, 148), (1000, 147), (1000, 164), (908, 164)], 18.4, 18.4, .8, K)); p.append(cq([(985, 147), (1041, 145), (1036, 161), (991, 162)], 22, 22, 1.4, C, r=1))
    return J('Receiver', [q for q in p if q])
def build_rear():
    B, K, E, G, D, A, Z, C, S = M['rcv'], M['blk'], M['edg'], M['eng'], M['drk'], M['gld'], M['brz'], M['col'], M['slv2']; p = []
    bar_ = cq([(871, 156), (908, 155), (915, 161), (1030, 161), (1034, 170), (1010, 169.4), (945, 169.4), (884, 170), (881, 186), (871, 180), (869, 168)], 17, 17, 1.8, B, r=1); p.append(bar_); Tb = tree(bar_)
    rb = cq([(1022, 162), (1036, 156), (1041, 148), (1040, 140), (1045, 138), (1060, 139), (1084, 148), (1108, 165), (1126, 186), (1134, 206), (1134, 222), (1131, 229), (1092, 230), (1068, 228), (1064, 221), (1056, 220), (1034, 236), (1004, 258), (986, 270), (978, 273), (964, 277), (966, 264), (976, 251), (998, 249), (1008, 238), (1023, 202), (1031, 184), (1027, 172), (1012, 168)], 27, 27, 3.2, B, r=2); p.append(rb); T = tree(rb)
    hump = cq([(1040, 147), (1040, 139), (1046, 137), (1062, 138.4), (1086, 147), (1101, 158.6), (1084, 163), (1040, 162.6)], 28.4, 28.4, 4.0, Z, r=2); p.append(hump); Th = tree(hump)
    fr = cq([(1018, 197), (1000, 236), (992, 243), (970, 245), (956, 262), (964, 264), (980, 262), (1010, 246), (1030, 200)], 19, 19, 2.4, M['drk'], r=1); p.append(fr)
    for s in (1, -1):
        BG = [(1032, 173.4), (1038, 166.4), (1099, 166.4), (1105, 173.4), (1099, 180.6), (1038, 180.6)]; q = cq(BG, 28.0, 1.0, .5, D, r=0, y=s * 27.4); p.append(q); p += frame_(tree(q), [(1033.4, 173.4), (1038.8, 167.6), (1098.2, 167.6), (1103.4, 173.4), (1098.2, 179.4), (1038.8, 179.4)], s, M['crm'], .45); p.append(tx('DARK HUNTER', (1040, 173.6), (1097.6, 173.6), 28.7, s, M['crm'], 10.2))
        P1 = [(1050, 186), (1091, 186), (1091, 221), (1066, 221), (1054, 216), (1040, 208), (1048, 198)]; P2 = [(1094.4, 186), (1123, 186), (1131, 204), (1131.6, 218), (1128, 222), (1094.4, 222)]
        for P in (P1, P2): p += frame_(T, P, s, E, .4)
        p += [bgp([(1051, 187), (1090.4, 187), (1090.4, 220), (1066, 220), (1054, 215), (1041, 208), (1049, 198)], 27, s), bgp([(1095, 187), (1122.6, 187), (1130, 204), (1130.6, 218), (1127.6, 221.4), (1095, 221.4)], 27, s), bgp([(1010, 223), (1021, 205), (1034, 209), (1050, 220), (1030, 233), (1004, 252), (1001, 245)], 27, s)]; p += scroll(T, [(1054, 197), (1070, 197), (1068, 214), (1054, 211)], s, G, 2.3, .2) + scroll(T, [(1096, 188), (1118, 188), (1118, 200), (1105, 204), (1096, 204)], s, G, 2.1, .2) + mark(T, 1081, 208, 9, s, E, 3); addp(p, *[lnC(T, [(1111 + 8 * a * k, 193.6), (1111, 193.6 - 6.5 * k), (1111 - 8 * a * k, 193.6), (1111, 193.6 + 6.5 * k), (1111 + 8 * a * k, 193.6)], s, G, .24, .05, 3) for k in (1, .66, .33) for a in (1,)])
        p += [disc(1039, 197, 27.6, 9.4, 2, s, E, 48), disc(1039, 197, 28.0, 8.6, 2, s, D, 48), disc(1039, 197, 28.6, 6.6, 2, s, K, 48), cq([(1034.6, 196.4), (1043.4, 195.4), (1043.4, 197), (1034.6, 198)], 29.1, .5, .1, S, y=s * 28.7)]
        for u, v, r in ((1059.6, 190, 3.0), (1078, 192.4, 3.6), (1084, 192.4, 3.6), (1100.6, 212, 4.8), (1117, 212.6, 5.0), (1123.6, 201.6, 3.4)): p += [disc(u, v, 28.4, r + .8, 2, s, D, 28), lathe3(at3(SX(u), s * 27, SZ(v)), at3(SX(u), s * (28.4 + r * .5), SZ(v)), [(0, .3), (0, r), (.55, r), (.85, r * .8), (1, r * .3)], B, 28)]
        FN = [(1010, 222), (1021, 204), (1034, 208), (1046, 217), (1052, 220), (1030, 234), (1004, 253), (1000, 245)]; p += frame_(T, FN, s, E, .36); p += scroll(T, [(1002, 246), (1012, 226), (1022, 208), (1030, 212), (1020, 228), (1006, 248)], s, G, 2.0, .22); [addp(p, lnC(T, [(1024 + r * math.cos(t / 8 * 2.4 - .6), 222 + r * math.sin(t / 8 * 2.4 - .6)) for t in range(9)], s, E, .28, .06, 3)) for r in (4, 7, 10)]; [addp(p, lnC(T, [(1024, 222), (1024 + 10 * math.cos(t * .5 - .5), 222 + 10 * math.sin(t * .5 - .5))], s, G, .22, .06, 3)) for t in range(5)]
        p.append(cq([(982, 251), (994, 250), (997, 255), (980, 268), (976, 264)], 27.6, 1.2, .5, K, r=1, y=s * 26.4)); p.append(cq([(954, 297), (950.6, 292), (951.4, 285), (957, 278), (967, 271.4), (977, 266), (980, 273), (985, 276.6), (993, 275.6), (987, 283), (977, 290), (965, 296)], 28.2, 2.4, 1.2, C, r=3, y=s * 26)); addp(p, lnC(tree(p[-1]), [(956, 295), (952.6, 291.4), (953, 286), (958, 279.8), (967.6, 273.4), (976, 268.6), (979, 274.6), (985, 278.2), (990.6, 277.4)], s, E, .3, .06, 3))
        rp = [(989, 277), (1006, 264), (1024, 251.6), (1042, 238), (1062, 222.6)]; k = cq([(988, 275), (1005, 262), (1024, 249), (1042, 235.6), (1060, 221), (1064, 222), (1064, 224.6), (1044, 240.6), (1026, 254), (1008, 266.8), (991, 279)], 30.2, 2.4, .9, C, r=0, y=s * 28.6); p.append(k); Tk = tree(k); p += knot(Tk, rp, 1.0, 4.0, s, A, .42, E)
        p.append(cq([(1070, 224), (1092, 224), (1092, 229.4), (1070, 229.4)], 27.8, .8, .2, K, y=s * 27.2)); p += [cq([(1072 + i * 4.4, 225), (1074.4 + i * 4.4, 225), (1074.4 + i * 4.4, 228.6), (1072 + i * 4.4, 228.6)], 28.3, .5, .1, B, y=s * 27.8) for i in range(4)]; p += [q for q in [Lz([(1094, 226), (1115, 226)], 27.2, s, E, .5)] if q]
        addp(p, lnC(Tb, [(886, 170.6), (945, 170.4), (1008, 170.4)], s, E, .24, .05, 8), lnC(Th, [(1041, 140), (1044, 138.8), (1060, 140), (1084, 148.6), (1099, 158.4)], s, E, .24, .05, 4), lnC(Th, cmo([(1043, 150), (1060, 149), (1082, 153), (1094, 160)], 3), s, M['crm'], .7, .0, 4))
        # stock frame plate
    # bronze palm grip: rounded rows read off the sheet
    g = vloft([(169, 885, 942, 13), (178, 883, 939, 15.4), (188, 882, 937, 17), (200, 883.5, 938, 17.6), (208, 885.5, 942, 17.6), (216, 891.5, 947, 17.2), (224, 898.5, 954, 16.6), (232, 905.5, 961, 16.2), (241, 912, 967, 16), (250, 918.5, 965, 16), (258, 925, 959, 15.4), (266, 930.5, 953, 14), (273, 936, 947, 10)], Z, 56, .74); p.append(g); Tg = tree(g)
    for s in (1, -1):
        for a in ([(917, 921, 207), (917.4, 930, 213), (921, 936, 221), (926, 942, 230), (932, 947, 239), (938, 950, 246), (943, 947, 253)], [(888, 892, 209), (889.6, 902, 215), (896, 909, 224), (905, 918, 236), (914, 926, 248), (922, 932, 257), (929, 932, 264)]):
            addp(p, paint(Tg, a, s, M['hrn'], .22, 4, 4)); addp(p, lnC(Tg, cmo([(q[1] + .6, q[2]) for q in a], 3), s, M['crm'], .34, .1, 3), lnC(Tg, cmo([(q[0] - .6, q[2]) for q in a], 3), s, Z, .5, .1, 3))
        p += screw(911, 193, 17.4, 5.6, s, D, K, False) + [disc(911, 193, 18.7, 3.6, .8, s, B, 24), disc(911, 193, 18.9, 1.4, .8, s, K, 12)] + screw(942, 250, 15.6, 3.8, s, D, K, False) + [disc(942, 250, 16.8, 1.6, .8, s, E, 14)]; p.append(cq([(906, 171), (934, 170), (934, 174), (920, 176.4), (908, 175)], 16.4, 1.6, .3, K, y=s * 15)); p += [disc(927, 173.4, 16.9, 2.4, 1.2, s, A, 14)]
    p.append(cq([(938, 270), (950, 262), (962, 252), (972, 256), (974, 288), (958, 293), (942, 284)], 16, 16, 1.4, D, r=1))
    return J('Lower', [q for q in p if q])
def build_stock():
    B, K, E, G, D, C, S = M['rcv'], M['blk'], M['edg'], M['eng'], M['drk'], M['col'], M['slv2']; p = []
    TOP = [(1000, 94.6), (1030, 93.4), (1056, 96), (1082, 103), (1108, 115.6), (1132, 133.6), (1152, 156), (1168, 181), (1180, 208), (1188, 230)]; BOT = [(1000, 131), (1026, 131), (1048, 132.4), (1070, 138.6), (1092, 150.6), (1112, 168), (1130, 191), (1144, 213), (1155, 234)]; a = cmo(TOP, 6); b = cmo(BOT, 6)
    core = cq(a + b[::-1], 13, 13, 2.0, D, r=0); p.append(core); mid = lambda t, L: L[min(len(L) - 1, int(t * (len(L) - 1)))]
    W = lambda u: 17.5 + 3.5 * max(0, min(1, (u - 1030) / 120)); off = lambda f: [(q[0] + (r[0] - q[0]) * f, q[1] + (r[1] - q[1]) * f) for i in range(15) for q, r in [(mid(i / 14, a), mid(i / 14, b))]]
    for s in (1, -1):
        for f, r, m, dy in ((.05, 2.6, D, 0), (.30, 3.9, None, -.6), (.50, 3.6, D, .6), (.74, 4.6, None, -.6), (.96, 2.6, D, 0)):
            L = off(f); L = L[:-1] if m is None else L; o = shose([(u, v, W(u) + dy) for u, v in L], r, m or M['pur'], s, n=14, step=5); (p if m else PL).append(o)
        for f, w in ((.27, 3.4), (.71, 4.1)): PL.append(shose([(u, v, W(u) - .6 + w * .72) for u, v in off(f)[:-1]], 1.35, M['puh'], s, n=8, step=5))
        for f in (.14, .42, .60, .90): p.append(shose([(u, v, W(u) + 1.6) for u, v in off(f)], .55, E if f in (.14, .6) else K, s, n=6, step=6))
        c = cq([(1005, 112), (1048, 112.6), (1050, 115), (1046, 118.6), (1005, 118.6)], 23.4, 3, 1.0, D, r=1, y=s * 20.6); p.append(c)
    PL.append(hose([(u, v - 1.0, 0) for u, v in cmo(TOP, 20)[2:-3]], 3.4, M['pur'], n=12, step=5)); p.append(hose([(1006, 93, 0), (1030, 91.6, 0), (1050, 93, 0)], 3.2, D, n=10)); p.append(cq([(1044, 95), (1045, 92), (1056, 92), (1059, 96)], 7, 7, .8, D, r=1)); p.append(cq([(1052, 131), (1060, 133), (1060, 142), (1052, 140)], 5, 5, .6, D))
    # butt: engraved wedge frame, dark web, rubber pad
    BF = [(1129, 127), (1138, 124.6), (1203, 124), (1203, 136.6), (1191, 138), (1186.6, 143), (1186.6, 150), (1192, 168), (1201, 184), (1201.6, 234), (1194, 234.6), (1186, 208), (1172, 176), (1152, 148)]; w_ = cq(BF, 24.6, 24.6, 2.0, B, r=1); p.append(w_); Tw = tree(w_)
    p.append(cq([(1184, 136), (1205, 136), (1205, 232), (1200, 232), (1188, 170)], 15, 15, .8, K)); p += [cq([(1188, v), (1204, v), (1204, v + 5), (1188, v + 5)], 18, 18, 1, D, r=1) for v in (143, 152)]
    PL.append(hose([(1160, 160, 0), (1174, 186, 0), (1184, 212, 0), (1189, 228, 0)], 5, M['pud'], n=12, step=5)); pd = cq([(1203.4, 126), (1206, 124.4), (1217, 125), (1219.6, 127), (1217.4, 150), (1217, 190), (1219.6, 233), (1218, 236), (1203, 235)], 23.4, 23.4, 3.0, M['rub'], r=1); p.append(pd); Tp = tree(pd); p.append(cq([(1131, 125.6), (1202, 122.6), (1202, 126), (1136, 128)], 19, 19, 1.4, C, r=1))
    for s in (1, -1):
        I = [(1136, 129), (1141, 127), (1200, 126.6), (1200, 134), (1190, 135.4), (1184, 141.6), (1184, 150.6), (1189.6, 169), (1198.6, 185), (1199, 231), (1195, 231), (1188, 207), (1174, 175), (1154, 147)]; p += frame_(Tw, I, s, E, .42); p += [bgp([(1140, 128), (1199, 127.4), (1199, 133), (1189, 134.4), (1160, 135), (1146, 134)], 24.6, s), bgp([(1176, 158), (1184.4, 158), (1189, 170), (1197.6, 186), (1198, 229), (1190, 206), (1180, 180)], 24.6, s)]; p += scroll(Tw, [(1146, 129), (1198, 128.6), (1198, 132.6), (1188, 133.6), (1160, 135)], s, G, 1.7, .22) + scroll(Tw, [(1178, 158), (1186, 160), (1194, 180), (1197, 200), (1196, 226), (1190, 206), (1180, 180)], s, G, 2.3, .26); p += scan(Tw, [(1160, 137), (1182, 137), (1181, 146), (1164, 146)], s, G, 2.4, 0, .3, .05) + mark(Tw, 1184, 176, 6.5, s, E, 1) + mark(Tw, 1194, 212, 4.5, s, E, 2)
        p += [disc(1212, v, 23.6, .9, .6, s, E, 10) for v in (135, 228)]
        p.append(disc(1172, 215, 22, 6, 3, s, D, 28)); p.append(cq([(1160, 221), (1178, 221), (1180, 229), (1162, 230)], 21, 3, 1, D, r=1, y=s * 17))
    p.append(cq([(1156, 230), (1204, 230), (1204, 236), (1158, 236)], 13, 13, 1.2, D, r=1)); p.append(cq([(1167, 243), (1172, 240.6), (1212, 241.6), (1217, 243.4), (1216, 249.4), (1204, 252.4), (1178, 253), (1169, 255), (1165, 249)], 11, 11, 1.8, D, r=1)); p += [cq([(1165, 234), (1170, 234), (1174, 245), (1168, 245)], 5, 5, .8, K), cq([(1180, 234), (1186, 234), (1184, 245), (1179, 245)], 6, 6, .8, S), cq([(1200, 234), (1205, 234), (1202, 245), (1197, 245)], 5, 5, .8, K)]
    for s in (1, -1): c = CAM.at_y(1188, 254, 0); p += [ycm(c[0], c[1], 4.0, s, -1, 9, S, 24), ycm(c[0], c[1], 5.2, s, 9, 12.4, D, 24)]
    return J('Stock', [q for q in p if q])
def build_mag():
    D, K, E, G, B, S = M['mgb'], M['blk'], M['edg'], M['eng'], M['bdk'], M['slv2']; p = []
    o = cq([(1036, 243), (1070, 262), (1024, 348.5), (1018, 348.5), (972, 324), (971, 318)], 15.5, 15.5, 1.8, D, r=1); p.append(o); T = tree(o); pass
    sp = cq([(1067, 262), (1081, 270), (1082, 277), (1049, 346), (1041, 352.5), (1022, 348)], 12.6, 12.6, 1.4, M['drk'], r=1); p.append(sp); fr = cq([(1034, 246), (1040, 249), (981, 323), (972, 318)], 13, 13, 1.2, M['drk'], r=1); p.append(fr)
    d = (.866, .5); e = (-.5, .866); P = lambda a, b: (1036 + d[0] * a + e[0] * b, 243 + d[1] * a + e[1] * b)
    p.append(cq([P(8, -50), P(60, -50), P(60, 6), P(6, 6)], 12.4, 12.4, 1, K)); col = cq([P(1, -21), P(65, -21), P(65, -8), P(1, -8)], 18, 18, 2.0, B, r=1); p.append(col); Tc = tree(col); c2 = cq([P(0, -7), P(64, -7), P(64, 3), P(0, 3)], 18.8, 18.8, 1.6, C_(), r=1); p.append(c2)
    p += [cq([P(12, -48 + 5.2 * i), P(67 - 3 * (i % 2), -48 + 5.2 * i), P(67 - 3 * (i % 2), -44.2 + 5.2 * i), P(12, -44.2 + 5.2 * i)], 15.4, 15.4, 1.0, M['drk'], r=1) for i in range(5)]
    p.append(cq([(985, 325), (1040, 352), (1035, 359), (1003, 348.6)], 11, 11, 1, K, r=1)); p += [cq([P(-3.5, 72 + 6 * i), P(9, 72 + 6 * i), P(9, 76 + 6 * i), P(-3.5, 76 + 6 * i)], 15.3, 15.3, .8, M['drk'], r=1) for i in range(3)]
    for i in range(14): a, b = P(44, 18 + i * 5.4), P(49.5, 18 + i * 5.4); a2, b2 = P(44, 21 + i * 5.4), P(49.5, 21 + i * 5.4); p.append(cq([a, b, b2, a2], 13.2, 13.2, .5, K, r=0))
    for s in (1, -1):
        c = P(17, 45); tri_ = [P(9, 35), P(27, 46), P(9, 57)]; [addp(p, lnC(T, [(c[0] + (x - c[0]) * k, c[1] + (y - c[1]) * k) for x, y in tri_ + tri_[:1]], s, E if k == 1 else G, .5 * k, .08, 3)) for k in (1, .74, .4)]; addp(p, lnC(T, [P(10, 45), P(26, 41)], s, G, .3, .06, 3), lnC(T, [P(13, 38), P(21, 52)], s, G, .3, .06, 3))
        for i in range(5):
            for j in range(5):
                q = P(8 + i * 5, 66 + j * 4.2); p.append(cq([(q[0] - 1.5, q[1] - 1.6), (q[0] + 1.1, q[1] - .2), (q[0] + .3, q[1] + 1.5), (q[0] - 2.2, q[1] + .1)], 15.75, .3, .05, K, r=0, y=s * 15.6))
        addp(p, lnC(T, [P(5, 88), P(31, 88)], s, M['wht'], .4, .06, 6)); 
        for t, a, b0, b1, h in (('NX-7', 26, 34, 10, 5.0), ('VOID CELL', 33, 47, 12, 4.4), ('28 RDS ARC-LOCK', 32, 92, 52, 5.0), ('09', 17, 19, 10, 4.0)): p.append(txr(t, P(a, b0), P(a, b1), 15.6, s, M['wht'], h) if s > 0 else tx(t, P(a, b0), P(a, b1), 15.6, s, M['wht'], h))
        addp(p, lnC(T, [P(36, 4), P(36, 94)], s, E, .16, .04, 6), lnC(Tc, [(1047, 235.4), (1099, 257)], s, E, .3, .05, 5), lnC(Tc, [(1040, 246), (1080, 272)], s, E, .3, .05, 5))
    return J('Mag', [q for q in p if q])
def build_optic():
    D, K, E, S, V = M['opt'], M['blk'], M['edg'], M['slv2'], M['pud']; p = []; X = SX
    p.append(cq([(815, 87), (888, 90), (881, 97), (815, 97)], 10, 10, .8, K)); b = cq([(813.6, 81), (815, 78), (821, 74), (833, 73.6), (888, 77), (888.6, 89), (881, 90), (845, 91), (835, 91.6), (829, 88), (813.6, 87)], 14.6, 14.6, 1.6, D, r=1); p.append(b); T = tree(b)
    h = cq([(847, 80), (853, 73), (858.6, 66), (861.4, 58), (863.4, 55), (879.6, 55), (882.6, 60), (885, 69), (888.4, 75), (888.4, 82)], 14.6, 14.6, 1.8, D, r=1); cut(h, xprism(hs([(9.4, SZ(58)), (11.4, SZ(59.6)), (12.0, SZ(63)), (12.0, SZ(74)), (11, SZ(76.4))]), X(835), X(895), K)); p.append(h); Th = tree(h); cut(b, xprism(hs([(9.6, SZ(70)), (11, SZ(75.4)), (10, SZ(76.6))]), X(841), X(895), K))
    GL.append(xprism(hs([(9.4, SZ(58.2)), (11.4, SZ(59.8)), (11.9, SZ(63)), (11.9, SZ(74)), (11, SZ(76.2))]), X(869), X(869.8), M['gls']))
    for s in (1, -1):
        addp(p, lnC(Th, [(848, 80), (853.6, 74), (859.4, 66.6), (862.2, 59), (864, 56)], s, E, .3, .05, 3), lnC(Th, [(864, 56), (879, 56), (881.6, 61), (884, 70), (887.4, 76)], s, E, .16, .04, 3)); PL.append(cq([(853, 76), (875, 76), (875, 79), (852, 79)], 15.0, .5, .1, V, y=s * 14.7)); p += scroll(Th, [(867, 60), (879, 60), (882, 71), (865, 73)], s, M['pul'], 1.6, .22)
        p += [disc(837, 87, 15.6, 5.4, 2, s, D, 32), disc(837, 87, 15.9, 3.8, 1, s, K, 28), disc(837, 87, 16.1, 2.6, 1, s, B_o(), 24), disc(837, 87, 16.3, 1.0, 1, s, K, 6)]; p.append(cq([(843, 83.6), (857, 82.6), (861, 85), (857, 89), (845, 89.6)], 15.4, .8, .3, K, r=1, y=s * 15)); p.append(cq([(855, 83.4), (861, 82.4), (859.6, 86), (862, 86.4), (858, 88.6), (854, 88)], 16, .8, .3, S, r=0, y=s * 15.6)); p.append(cq([(862, 85), (876, 85), (876, 88), (862, 88)], 15.4, .8, .3, K, y=s * 15)); p.append(cq([(878, 74.6), (886, 74.6), (887.6, 90), (878, 90)], 16, 1.4, .6, D, r=1, y=s * 15)); p += [disc(881, 78.6, 16.6, 1.9, .8, s, S, 14)]
        addp(p, lnC(T, [(816, 79), (822, 75), (833, 74.6), (833, 88)], s, E, .16, .04, 3)); PL.append(cq([(818, 80.4), (829, 79.6), (829, 81), (818, 81.8)], 14.9, .4, .1, V, y=s * 14.7))
    return J('Optic', [q for q in p if q])
def B_o(): return M['bdy']
def C_(): return M['col']
def tryf(f, n):
    try: return f()
    except Exception:
        import traceback; e = traceback.format_exc().strip().split('\n'); print('BAD', n, [q.strip() for q in e if '<string>' in q][-3:], e[-1]); return cq([(700, 130), (710, 130), (710, 140), (700, 140)], 3, 3, .5, M['dk'])
PL = []; GC = []
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('bhx_' + n, a, b, **{**dict(metal=.7, rough=.42, wear='#8e8878', edge=1.2, scratch=.35, dirt=.8, patch=.2, pits=.3, rust=.0), **k}, seed=sd)
    for n, a, b, k in (('bdy', '#454548', '#38383b', dict(rough=.36)), ('bdk', '#2b2b2e', '#232326', dict(rough=.35)), ('rcv', '#55534f', '#454340', dict(metal=.75, rough=.36, wear='#aaa598', edge=1.6)), ('egb', '#23221f', '#1a1917', dict(metal=.5, rough=.5, edge=.2, scratch=.1)), ('col', '#666668', '#525254', dict(metal=.85, rough=.32, wear='#a9a498', edge=1.5)), ('drk', '#24252a', '#1d1e22', dict(metal=.5, rough=.42, wear='#66666c', edge=.8)), ('blk', '#0b0b0d', '#08080a', dict(metal=.2, rough=.6, edge=.1, scratch=.05)), ('edg', '#b5b0a2', '#9d988a', dict(metal=.35, rough=.4, edge=.3, dirt=.4)), ('eng', '#96917f', '#7c7768', dict(metal=.3, rough=.42, edge=.3, dirt=.5)), ('gld', '#c2a56a', '#a1854e', dict(metal=.5, rough=.34, wear='#ecd49a', dirt=.4)), ('gdd', '#4a3718', '#3a2b12', dict(metal=.9, rough=.45)), ('brz', '#4f463e', '#322c27', dict(metal=.92, rough=.2, wear='#b09a80', edge=1.6, patch=.5, pits=.0)), ('hrn', '#1c191a', '#141213', dict(metal=.2, rough=.18, wear='#4a4440', edge=.5)), ('crm', '#b7a78c', '#8f7f66', dict(metal=.1, rough=.4, wear='#d8cbb2', patch=.6)), ('crd', '#6a5a46', '#4e4233', dict(metal=.1, rough=.45)), ('fox', '#7d7466', '#625a4e', dict(metal=.85, rough=.36, wear='#c0b6a2', edge=1.6, dirt=1.2)), ('fxd', '#4c463c', '#3c3730', dict()), ('mgb', '#33343a', '#2a2b30', dict(metal=.45, rough=.45, wear='#77777c')), ('opt', '#363644', '#2b2b36', dict(metal=.5, rough=.36, wear='#80808e')), ('slv2', '#8d8c8a', '#74736f', dict(metal=.9, rough=.3)), ('rub', '#1c1c1f', '#161618', dict(metal=0, rough=.7, edge=.3)), ('wht', '#c2bfb6', '#aaa79e', dict(metal=0, rough=.6, edge=.2)), ('pul', '#6a4cc0', '#5238a0', dict(metal=.3, rough=.4))): M[n] = W_(n, a, b, 98960 + len(n) * 31 + sum(map(ord, n)), **k)
    energy('pur', '#6a14ea', .8); energy('pud', '#4a10b4', .6); energy('puh', '#b48cff', 1.0); M['gls'] = simple('bhx_gls', '#6a50d0', rough=.08); M['pin'] = M['dk']; M['chp'] = M['edg']; O = {}; PL.clear(); GC.clear()
    for n, f in (('Barrel', build_barrel), ('Collar', build_collar), ('Body', build_body), ('Rod', build_rod), ('Covers', build_covers), ('Fox', build_fox), ('Under', build_under), ('Receiver', build_recv), ('Lower', build_rear), ('Stock', build_stock), ('Mag', build_mag), ('Optic', build_optic)):
        O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    O['PlasmaVoid'] = J('PlasmaVoid', list(PL)); O['PlasmaVoid'].name = 'PlasmaVoid'
    O['Trigger'] = J('Trigger', [cq(cmo([(871, 184), (880, 185), (880, 196), (879, 206), (874, 209), (872, 206), (875, 196)], 3), 5, 5, 1.2, M['drk'], r=.6)]); O['Trigger'].name = 'Trigger'
    for n, k in (('OpticGlass', GL),):
        if k: O[n] = join(n, list(k)); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        [setattr(v, 'co', (v.co.x * 1.0056, v.co.y * .99565, v.co.z)) for v in b_.verts]                 # photo vs sheet proportions, solved by silfit2.py
        b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(xat(px, py, y), 1), round(zp(px, py, y), 1)); pr('GRIP', 912, 215); pr('TRIG', 876, 198); pr('FORE', 685, 193); pr('SIGHT', 869, 67); tri_report(O)
    return finish(O, 'BLACK HUNTER', {}, {'Trigger': P3(*R_(878, 184, 0)), 'Mag': P3(*R_(1055, 245, 0))})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 62 if o.name.startswith('Fox') else 32)
