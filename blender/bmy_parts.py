from mathutils import Vector
# BLOODY MASSACRE bayonet hand cannon (game id bmx, build id bmy). Traced through the solved photo camera (refcam/bmy_vp.py) on Mythic Grade/Bloody Massacre.jpg. Maker marks are our own.
# Moving: Cylinder, Trigger.
_h = open(os.path.join(_d, 'tmi_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]; _h = _h[_h.index('_p0 ='):]
exec(_h.replace("'tmi_vp.py'", "'bmy_vp.py'"))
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
ZC, AP, XF, XB = 0.0, 25.0, -223.0, -265.0
R0 = random.Random(7)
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
VS = []
def spike(c, n, r, h, m, ring):                                                           # thorn: ribbed cone standing on a facet, with its seat ring
    c = Vector(c); n = Vector(n).normalized(); P = lambda k: at3(*(c + n * k)); return [lathe3(P(-1), P(h), [(0, .3), (0, r), (.25, r * .86), (.55, r * .52), (.8, r * .25), (1, .08)], m, 24), lathe3(P(-1), P(.7), [(0, .3), (0, r * 1.25), (.6, r * 1.25), (1, r * 1.05), (1, .3)], ring, 24)]
def facet(u, v, a, b):                                                                    # photo pixel -> point on the slanted shroud facet through section points a and b
    y = (a[0] + b[0]) / 2
    for _ in range(12): x, z = CAM.at_y(u, v, y); t = (z - a[1]) / (b[1] - a[1]); y = a[0] + (b[0] - a[0]) * max(-.1, min(1.1, t))
    return x, y, z
def skull(u, v, w, Y, s, m, dk, seed=0):                                                  # own scratched skull: dome, cheeks, broken teeth
    q = random.Random(seed); f = lambda L: [(u + a * w * .5 + q.uniform(-.4, .4), v + b * w * .5 + q.uniform(-.4, .4)) for a, b in L]
    o = [cq(f([(-.5, -1.35), (0, -1.5), (.5, -1.35), (.9, -.8), (1, -.1), (.85, .45), (.5, .7), (.45, 1.25), (.2, 1.35), (0, 1.25), (-.25, 1.38), (-.45, 1.2), (-.5, .7), (-.85, .45), (-1, -.1), (-.9, -.8)]), Y + .1, .3, .05, m, r=0, y=s * (Y - .2))]
    for L in ([(-.72, -.1), (-.3, -.22), (-.12, .1), (-.35, .38), (-.7, .25)], [(.72, -.1), (.3, -.22), (.12, .1), (.35, .38), (.7, .25)], [(0, .35), (.14, .68), (-.14, .68)], [(-.3, .95), (-.24, .95), (-.22, 1.3), (-.3, 1.3)], [(-.03, .95), (.03, .95), (.03, 1.3), (-.03, 1.3)], [(.24, .95), (.3, .95), (.3, 1.3), (.24, 1.3)], [(.2, -1.2), (.28, -1.2), (.5, -.6), (.42, -.55)], [(-.9, -.5), (-.3, -.75), (-.32, -.68), (-.88, -.42)], [(-.1, -1.3), (-.02, -1.3), (-.2, -.5), (-.27, -.52)], [(.55, .1), (.95, .3), (.9, .38), (.55, .2)]): o.append(cq(f(L), Y + .16, .3, .04, dk, r=0, y=s * (Y - .14)))
    return o
SEC = [(15.5, 29), (27, 19.6), (27, -18), (15.5, -25.6)]
def build_shroud():
    S, K, E, D, L = M['drk'], M['blk'], M['edg'], M['dk'], M['stl']; p = []; ins = lambda e: hs([(15.5 - e * .5, 29 - e), (27 - e, 19.6 - e * .5), (27 - e, -18 + e * .5), (15.5 - e * .5, -25.6 + e)])
    b = rloft([(-33.4, ins(2.6)), (-35.8, ins(0)), (-200.5, ins(0)), (-200.8, ins(-.5)), (-216.8, ins(-.5)), (-218.4, ins(1.2))], S); cut(b, xprism(ins(6.5), -30, -38.5, K))
    for s in (1, -1):
        for i, X in enumerate((262, 284, 300, 322, 344, 372, 392, 420, 446)): x = -(X - 150) * .47; q = yprism([(x + 1.6, 24), (x + 1.6, 33), (x - 1.6, 33), (x - 1.6, 24)], min(s * 14.2, s * 17.6), max(s * 14.2, s * 17.6), K); cut(b, q)
    facemat(b, lambda n, c: n.z > .55 and abs(n.y) > .3, M['shl']); p.append(b); VS.append(_dup(b)); T = tree(b); p.append(lx(0, 0, [(-37, .3), (-37, 11), (-38.4, 11), (-38.4, .3)], D, 32))
    for i in range(10): t = 2 * math.pi * i / 10 + .3; p.append(bar((-37.6, 16 * math.cos(t), 1.5 + 17 * math.sin(t)), (-39.6, 16 * math.cos(t), 1.5 + 17 * math.sin(t)), 2.2, D, 10))
    for s in (1, -1):
        for u, v in ((502, 228), (631, 222), (749, 218)): c = facet(u, v, SEC[0], SEC[1]); p += spike((c[0], s * c[1], c[2]), (0, s * .82, .57), 3.9, 11.5, M['thn'], D)
        for u, v in ((572, 292), (688, 288), (510, 367), (636, 362), (750, 347)): c = CAM.at_y(u, v, 27); p += spike((c[0], s * 27, c[1]), (0, s, .04), 3.8, 11.5, M['thn'], D)
        addp(p, lnC(T, [(437, 217), (480, 215.5), (560, 211)], s, E, .24, .05, 5)) ; addp(p, lnC(T, [(445, 344.5), (600, 336), (800, 326), (944, 318)], s, K, .34, .02, 8), lnC(T, [(445, 343), (600, 334.6), (800, 324.6), (944, 316.6)], s, E, .2, .06, 6), lnC(T, [(441, 253.4), (520, 250), (700, 242), (930, 228)], s, E, .26, .06, 6), lnC(T, [(440, 254), (443, 320), (446, 391)], s, E, .24, .06, 5), lnC(T, [(446, 392), (600, 381), (760, 368), (940, 352)], s, E, .18, .05, 7), lnC(T, [(506, 391), (505, 404)], s, K, .3, .02, 3))
        for k, (u, v, n) in enumerate(((757, 275, 33), (803, 267, 36), (848, 270, 36))):                                             # tallies
            for i in range(4): a = u - 16 + 10 * i; addp(p, lnC(T, [(a, v - n / 2 + R0.uniform(-2, 2)), (a + R0.uniform(-1, 1), v), (a + 1, v + n / 2 + R0.uniform(-2, 2))], s, M['bon'], .3, .05, 5))
            addp(p, lnC(T, [(u - 24, v + 13), (u, v), (u + 24, v - 15)], s, M['bon'], .28, .1, 5))
        for i, (u, v, w) in enumerate(((892, 257, 25), (933, 262, 23), (800, 330, 22), (845, 324, 22), (889, 324, 25))): p += skull(u, v, w, 27.0, s, M['bon'] if i != 2 else M['bon2'], D, i)
        # hinge clamp over the rear end
        cl = cq([(947, 266), (980, 262), (980, 344), (957, 372), (954, 397), (927, 402), (929, 372), (948, 344)], 29.2, 5.4, 1.0, S, r=1, y=s * 23.8); p.append(cl); Tc = tree(cl); p.append(cq([(945, 257), (981, 254), (981, 262), (946, 265)], 27.4, 1.2, .1, K, y=s * 26.4)); addp(p, Lz([(980, 264), (949, 267), (949, 343), (930, 371), (929, 400)], 29.2, s, E, .26), Lz([(970, 266), (970, 343), (950, 370)], 29.2, s, E, .16))
        for i in range(46):                                                                # chipped paint near the rear corner
            u = R0.uniform(905, 948); v = R0.uniform(228, 236) if i % 2 else R0.uniform(328, 350); w = R0.uniform(1, 3.6); p.append(cq([(u, v), (u + w, v - 1), (u + w * .7, v + R0.uniform(1, 2.5))], 27.06, .3, .02, L, r=0, y=s * 26.8))
    return J('Shroud', [q for q in p if q])
def build_rail():
    L, S, K, E, D, R_ = M['stl'], M['drk'], M['blk'], M['edg'], M['dk'], M['rst']; p = []
    a1 = cq([(305, 146), (310, 135), (320, 134), (331, 143), (337, 157), (344, 172), (352, 184), (364, 194), (396, 200), (396, 218), (306, 222)], 14.2, 14.2, 1.6, L, r=1); a2 = cq([(380, 197), (560, 193), (764, 186), (764, 205), (560, 212), (380, 219)], 14.0, 14.0, 2.6, L, r=1); p += [a1, a2]; k_ = joincopy([a1, a2]); T = tree(k_); dele(k_)
    p.append(cq([(298, 190), (306, 188), (312, 205), (420, 204), (418, 222), (404, 238), (300, 241), (296, 226)], 15.2, 15.2, 2.4, D, r=1)); p.append(cq([(404, 212), (762, 203), (762, 214), (410, 226)], 8.5, 8.5, .8, D))
    b = cq([(764, 180), (771, 184), (812, 184), (988, 128), (1106, 126), (1124, 131), (1124, 145), (1120, 155), (1104, 158), (1098, 172), (976, 186), (960, 195), (772, 201), (764, 195)], 17.2, 17.2, 4.2, S, r=1); facemat(b, lambda n, c: n.z > .55, M['shl2']); p.append(b); VS.append(_dup(b)); Tb = tree(b)
    # bracket that carries the crown and the blade
    br = cq([(313, 236), (361, 236), (366, 285), (366, 471), (312, 480)], 9.0, 9.0, .9, S, r=1); cut(br, sol(0, -1.5, 5, -60, 12, K, 40)); p.append(br); Tr = tree(br)
    for s in (1, -1):
        addp(p, lnC(T, [(307, 152), (307, 205)], s, E, .24, .06, 3), lnC(T, [(396, 201.6), (560, 198), (760, 191)], s, E, .24, .06, 7), lnC(T, [(323, 139), (333, 147), (343, 168), (352, 185), (364, 195), (396, 201)], s, E, .22, .06, 4), lnC(Tb, [(772, 189), (812, 188.6), (990, 133), (1102, 131.6)], s, E, .3, .07, 6), lnC(Tb, [(765, 181), (771, 188), (772, 199)], s, E, .2, .06, 3), lnC(Tr, [(314, 400), (314, 478)], s, E, .22, .06, 4))
        for i in range(24): u = R0.uniform(308, 372); v = R0.uniform(196, 226); L_ = R0.uniform(10, 34); addp(p, lnC(T, [(u, v), (u + L_ * .28, v - L_ * .42), (u + L_ * .75, v - L_ * .72 + R0.uniform(-3, 3))], s, K, .12 + .16 * R0.random(), .03, 4))
        for u, v in ((334, 430), (353, 462)): c = CAM.at_y(u, v, 9.0); p += [ycm(c[0], c[1], 3.1, s, 8, 9.9, M['stl'], 24), ycm(c[0], c[1], 2.1, s, 8, 10.0, R_, 20), ycm(c[0], c[1], 1.1, s, 9, 10.05, K, 6)]
        p.append(cq([(320, 448), (336, 447), (338, 468), (318, 473)], 9.1, .3, .05, R_, r=0, y=s * 8.85))
        for u in (1096, 1101, 1107): addp(p, lnC(Tb, [(u - 3, 127), (u, 131)], s, K, .24, .03, 2))
    return J('Rail', [q for q in p if q])
def claw(u, v, R_, m, sd):                                                               # torn steel talon whose point lands on the photo pixel (u, v) at radius R_
    best = None; d = CAM.ray(u, v)
    for k in range(720):
        th = math.radians(k * .5); a = CAM.Y * math.cos(th) + CAM.Z * math.sin(th); q = np.linalg.solve(np.array([CAM.X, a, -d]).T, -(CAM.T + CAM.Z * -1.5))
        if 2 < q[0] < 26 and q[1] > 0 and sd[0] <= k * .5 <= sd[1] and (best is None or abs(q[1] - R_) < best[0]): best = (abs(q[1] - R_), th, float(q[0]), float(q[1]))
    _, t, tx_, tr = best; g = random.Random(int(u)); a, b = Vector((0, math.cos(t), math.sin(t))), Vector((0, -math.sin(t), math.cos(t))); V = []; F = []; sk = g.uniform(-1.2, 1.2)
    st = [(-19, 15.6, 12.6, 1.6, 0), (-10, 16.2, 12.4, 2.2, 0), (-5, 17.4, 11.6, 3.0, sk * .3), (-5 + (tx_ + 5) * .30, 17 + (tr - 17) * .55, 9.6, 3.3, sk), (-5 + (tx_ + 5) * .34, 17 + (tr - 17) * .6, 7.6, 2.6, sk * 1.2), (-5 + (tx_ + 5) * .7, 17 + (tr - 17) * .92, 4.2, 1.9, sk * .7), (tx_, tr, .2, .2, 0)]
    for x, r, w, h, o in st:
        for q, e in ((-w / 2, -.4), (-w * .12 + sk * .5, h), (w * .3, h * .7), (w / 2, -.4), (0, -h * .6)): c = a * (r + e - .3) + b * (q + o); V.append(tuple(at3(x, c.y, c.z - 1.5)))
    n = 5
    for j in range(len(st) - 1): F += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    F += [tuple(range(n))[::-1], tuple(range((len(st) - 1) * n, len(st) * n))]; print('CLAW', round(math.degrees(t)), round(tx_, 1), round(tr, 1)); return fix_(_mesh('claw', V, F, m))
def build_crown():
    L, D, K, R_, G = M['stl'], M['dk'], M['blk'], M['rst'], M['gun']; z = -1.5; p = [lx(0, z, [(-40, 9.6), (-1, 9.6), (0, 10.2), (0, 12.6), (-1.4, 13.6), (-20, 13.6), (-20, 11), (-40, 11)], G, 64), lx(0, z, [(-26, .3), (-26, 9.8), (-27, 9.8), (-27, .3)], K, 40), lx(0, z, [(-1.6, 9.2), (-1.6, 9.7), (-26, 9.7), (-26, 9.2)], K, 48)]
    p.append(lx(0, z, [(-6.5, 13), (-6.5, 15.4), (-8, 16.2), (-19.5, 16.2), (-19.5, 13)], L, 64)); p.append(lx(0, z, [(-19.4, 12), (-19.4, 16.8), (-20.4, 17.8), (-24.0, 17.8), (-25.4, 16.4), (-25.4, 12)], R_, 64))
    for i, (u, v, R_, sd) in enumerate(((212, 252, 21.5, (80, 125)), (194, 278, 22, (126, 158)), (242, 289, 20, (30, 62)), (197, 332, 20, (160, 200)), (257, 339, 19, (-1, 12)), (197, 391, 22, (205, 245)), (225, 399, 19.5, (300, 325)), (232, 384, 18, (255, 290)))): p.append(claw(u, v, R_, L if i % 3 else M['thn2'], sd))
    for u, v, big in ((351, 286, 1), (363, 367, 1), (350, 310, 0), (343, 321, 0), (360, 311, 0), (337, 334, 0)):
        x, t = oncz(u, v, 17.2, z)
        for t in (t, math.pi - t): q = lambda r: (x, r * math.cos(t), z + r * math.sin(t)); p.append(lathe3(at3(*q(14.5)), at3(*q(18.0)), [(0, .3), (0, 2.8), (.85, 2.8), (1, 2.6), (1, 1.7), (.7, 1.6), (.7, .3)], L, 20) if big else lathe3(at3(*q(14.5)), at3(*q(17.6)), [(0, .3), (0, 1.0), (1, .8), (1, .3)], K if v % 2 else L, 10))
    k_ = lx(0, z, [(-20, .3), (-20, 11), (-45, 11), (-45, .3)], G, 48); VS.append(k_)
    return J('Crown', p)
def build_knife():
    B, K, E, D, W, R_ = M['bld'], M['blk'], M['edg'], M['dk'], M['rub'], M['blo']; p = []; U_ = lambda d: 212 + 1.76 * d - .00048 * d * d; vb = lambda u: 527 - .124 * (u - 212); teeth = []
    for i in range(15): d = 15.8 * i; teeth += [(U_(d), vb(U_(d))), (U_(d + 4), vb(U_(d + 4)) - 9), (U_(d + 6), vb(U_(d + 6)) - 9.5), (U_(d + 10), vb(U_(d + 10)))]
    P = [(17.5, 494), (194, 439), (360, 421), (636, 400), (636, vb(636))] + teeth[::-1] + [(186, 531), (140, 533), (100, 529), (78, 524), (48, 510)]
    b = cq(P, 2.0, 2.0, .5, B, r=0); c = CAM.at_y(190, 468.5, 2.0); both(b, ell(190, 468.5, 2.0, 3.3, 12), 2.0, B); p.append(b); T = tree(b)
    for s in (1, -1):
        up = [(66, 497), (100, 486), (118, 492), (140, 481), (160, 497), (185, 494), (205, 501), (228, 486), (240, 494), (262, 482), (286, 497), (306, 488), (330, 497), (356, 484), (380, 478), (400, 489), (430, 474), (452, 481), (470, 473)]; lo = [(470, 487), (400, 497), (300, 509), (215, 517), (186, 529), (140, 531), (100, 527), (78, 522), (50, 509)]; up = [(a[0] + (b[0] - a[0]) * i / 6, a[1] + (b[1] - a[1]) * i / 6 + R0.choice((-1, 1)) * R0.uniform(0, 5) * (i % 6 > 0)) for a, b in zip(up, up[1:]) for i in range(6)]; p.append(cq(up + lo, 2.06, .2, .0, R_, r=0, y=s * 1.9))
        for i in range(110): u = R0.uniform(60, 560); v = 470 + R0.uniform(0, 30) - .1 * (u - 200) * (u > 200); w = R0.uniform(.5, 2.6); p.append(cq([(u, v), (u + w, v - w * .5), (u + w * 1.3, v + w * .6), (u + w * .2, v + w)], 2.08, .2, .02, R_, r=0, y=s * 1.9)) if math.dist((u, v), (190, 468)) > 15 and inside(P, u, v - 3) and inside(P, u + 5, v + 5) else None
        addp(p, lnC(T, [(28, 493), (194, 443), (300, 432), (620, 404)], s, E, .16, .05, 8), lnC(T, [(200, 446), (240, 478), (420, 462), (612, 440)], s, D, .18, .03, 8))
    zc = -37.4; x0 = Xn(646, 430, 4); x1 = Xn(760, 420, 8); p.append(xprism([(12.0 * math.cos(2 * math.pi * i / 40), -42 + 17.5 * math.copysign(abs(math.sin(2 * math.pi * i / 40)) ** .8, math.sin(2 * math.pi * i / 40))) for i in range(40)], x0 + 3.0, x0 - .8, D))
    pr = [(x0 - 1, .3), (x0 - 1, 10.6)]; n = 7; w = (x0 - 1 - x1) / n
    for i in range(n): a = x0 - 1 - w * i; h = 11.8 if i in (2, 5) else 10.8; pr += [(a - .4, h - .9), (a - 1.4, h), (a - w + 1.4, h), (a - w + .4, h - .9)]
    p.append(lx(0, zc + .5, pr + [(x1, .3)], W, 40)); return J('Knife', [q for q in p if q])
def build_cyl():
    S, D, K, E = M['cyl'], M['dk'], M['blk'], M['edg']; p = []; oc = lambda a: [(a / math.cos(math.pi / 8) * math.cos(math.pi / 8 + math.pi / 4 * i), a / math.cos(math.pi / 8) * math.sin(math.pi / 8 + math.pi / 4 * i)) for i in range(8)]
    b = rloft([(XF, oc(AP - 3)), (XF - 3, oc(AP)), (XB, oc(AP)), (XB - .4, oc(AP - 1.6)), (XB - 4.4, oc(AP - 1.6)), (XB - 4.8, oc(AP - .4)), (XB - 11, oc(AP - .8)), (XB - 16, oc(AP - 7))], S); f = xprism(oc(AP - 3.4), XF + .5, XF - .4, K)
    for i in range(8):
        a = math.pi / 4 * i; y, z = 16.5 * math.cos(a), 16.5 * math.sin(a); cut(b, sol(y, z, XF + 4, XF - 36, 4.7, K, 28)); cut(f, sol(y, z, XF + 4, XF - 4, 4.7, K, 28)); p.append(lx(y, z, [(XF - 30, .3), (XF - 30, 4.8), (XF - 34, 4.8), (XF - 34, .3)], K, 20)); PL.append(lx(y, z, [(XF - 3, .3), (XF - 3, 2.6), (XF - 5, 2.6), (XF - 5, .3)], M['hot'], 14)) if 0 else None
        q = yprism([(XB + 11, -1.4), (XB + 11, 1.4), (XB + 5, 1.4), (XB + 5, -1.4)], AP - 1.5, AP + 4, K); q.data.transform(Matrix.Rotation(a + math.pi / 8 * 0, 4, 'X')); cut(b, q)
    p += [bevel(b, .3, 1), f]; T = tree(b)
    GC.append(xprism([(q[0] * 1.0, q[1] * 1.0) for q in oc(AP - .9)], XB - 1.4, XB - 3.4, M['hot2'])); GCV = []
    for s in (1, -1):
        addp(p, lnC(T, [(992, 212), (1003, 235), (1008, 262), (1008, 300)], s, K, .24, .02, 4), lnC(T, [(1052, 210), (1066, 235), (1072, 262), (1072, 300)], s, K, .24, .02, 4))
        for L, r in (([(985, 218), (1010, 221), (1030, 219), (1047, 229), (1066, 229), (1094, 227)], .8), ([(998, 236), (1015, 231), (1038, 240), (1046, 229)], .6), ([(1004, 264), (1015, 270), (1035, 268), (1047, 265), (1057, 272), (1066, 279), (1094, 278)], 1.0), ([(1006, 288), (1026, 281), (1047, 266)], .7), ([(1002, 306), (1030, 300), (1048, 297), (1060, 287), (1067, 279)], .9), ([(1022, 282), (1034, 292), (1048, 297)], .6), ([(1010, 330), (1040, 326), (1060, 330), (1090, 324)], .7)): addp(p, tube(T, L, s, M['ven'], r * .55, r))
        for v in (262, 308): y_, z_ = CAM.at_x(985, v, -220.5); PL.append(lathe3(at3(-219, s * y_, z_), at3(-222.8, s * y_, z_), [(0, .3), (0, 1.1), (.3, 1.7), (.7, 1.7), (1, 1.2), (1, .3)], M['hot2'], 16)); p.append(bar((-217, s * y_, z_), (-224, s * y_, z_), 1.2, K, 8))
    p.append(lx(0, 0, [(XF + 4, .3), (XF + 4, 6.5), (XF - 2, 6.5), (XF - 2, .3)], D, 32)); p.append(lx(0, 0, [(XB - 14, .3), (XB - 14, 8), (XB - 20, 8), (XB - 20, .3)], D, 32)); return J('Cylinder', p)
def build_frame():
    S, K, E, D, R_, L = M['drk'], M['blk'], M['edg'], M['dk'], M['rst'], M['stl']; p = []; Y = 17.0
    a0_ = cq([(952, 199), (1002, 182), (1104, 178), (1118, 196), (1118, 214), (1096, 191), (1002, 194), (952, 206)], Y - 1.2, Y - 1.2, 1.0, S, r=1); p.append(a0_); a = cq([(1100, 168), (1122, 152), (1154, 153), (1160, 160), (1160, 236), (1184, 282), (1196, 306), (1178, 334), (1116, 330), (1114, 214), (1098, 194)], Y, Y, 1.8, S, r=1); c = cq([(904, 374), (958, 364), (990, 352), (1092, 349), (1116, 326), (1150, 300), (1192, 304), (1180, 366), (1160, 396), (1146, 418), (1145, 440), (1136, 476), (1122, 470), (1112, 430), (1090, 396), (1060, 388), (1003, 398), (995, 420), (984, 427), (900, 439), (903, 420)], Y, Y, 1.8, S, r=1); p += [a, c]; k_ = joincopy([a, c]); T = tree(k_); VS.append(k_)
    p.append(cq([(1120, 142), (1154, 140), (1166, 153), (1165, 236), (1192, 288), (1184, 290), (1158, 240), (1156, 157), (1120, 157)], 14.6, 14.6, 2.0, R_, r=1)); tg = cq([(1180, 282), (1196, 287), (1227, 291), (1226, 318), (1196, 320)], 12.6, 12.6, 1.6, S, r=1); p.append(tg); p.append(xprism(hs([(14, 27.6), (14, 25)]), XF + 6, XB - 16, D))
    # red lower rail with its slot
    lr = cq([(757, 389), (904, 373), (904, 438), (860, 437), (760, 452)], 11, 11, 2.2, D, r=1); p.append(lr)
    G = cq([(984, 426), (984, 474), (985.5, 482), (988, 489), (992, 495), (998, 500), (1005, 503.5), (1013, 505), (1074, 496), (1083, 493), (1092, 487), (1102, 479), (1110, 472), (1124, 470), (1112, 430), (1088, 394), (996, 398)], 10.0, 10.0, 1.4, R_, r=1); both(G, [(997, 418), (997, 476), (998.5, 482), (1002, 486), (1007, 488.5), (1013, 489), (1068, 481), (1078, 477), (1088, 470), (1096, 463), (1102, 454), (1106, 440), (1100, 424), (1082, 402), (1000, 404)], 10.0, R_); p.append(bevel(G, .4, 1)); Tg = tree(G)
    # hammer spur bracket
    p.append(cq([(1160, 168), (1192, 166), (1200, 159), (1206, 150), (1206, 226), (1160, 226)], 1.4, 1.4, .3, D, r=1)); hb = cq([(1204, 138), (1210, 132), (1221, 132), (1216, 235), (1160, 238), (1160, 224), (1203, 221)], 3.0, 3.0, .8, R_, r=1); p.append(hb); p.append(cq([(1171, 138), (1175, 132), (1184, 132), (1183, 168), (1166, 168)], 3.0, 3.0, .8, R_, r=1)); ht = CAM.at_y(1196, 211, 1.4)
    for q in p[-3:]: cut(q, bar((ht[0], -9, ht[1]), (ht[0], 9, ht[1]), 2.7, K, 20))
    c_ = CAM.at_y(1218, 281, 8)
    for s in (1, -1):
        p.append(bar((c_[0], s * 8, c_[1] - 4), (c_[0], s * 8, c_[1] + 1.2), 1.7, L, 12)); pl = cq([(770, 405), (904, 389), (904, 421), (770, 438)], 12.2, 1.6, .6, R_, r=0, y=s * 10.6); p.append(pl); Tp = tree(pl); addp(p, lnC(Tp, [(770, 406), (902, 390)], s, E, .16, .05, 5), *[lnC(Tp, [(u + R0.uniform(-1, 1), v + d + R0.uniform(-1.6, 1.6)) for u, v in cmo([(903, 397), (884, 402), (868, 407), (853, 415), (851, 422), (858, 428)], 3)], s, k, w, .04, 2) for d, k, w in ((0, K, .4), (1.6, E, .2), (-1.8, E, .16), (.6, K, .3))])
        p += [disc(792, 424, 12.5, 2.5, 1, s, L, 24), disc(792, 424, 12.6, 1.2, 1, s, D, 12)]; p.append(cq([(790, 387), (800, 384), (898, 374), (900, 380), (800, 392), (792, 391)], 11.1, .4, .05, K, y=s * 10.8)); PL.append(cq([(830, 384.6), (890, 378), (890, 380.4), (830, 387.4)], 11.4, .4, .1, M['hot'], y=s * 11.05))
        # pivot disc, bolts, thumb latch
        dc = CAM.at_y(1151, 373, 19.5); p.append(lathe3(at3(dc[0], s * 15, dc[1]), at3(dc[0], s * 20.4, dc[1]), [(0, .3), (0, 9.4), (.6, 9.4), (.9, 8.4), (1, 7.4), (1, 6.4), (.72, 6.1), (.72, .3)], L, 48)); p.append(ycm(dc[0], dc[1], 5.4, s, 18, 19.9, M['stl2'], 40)); p.append(ycm(dc[0], dc[1], .7, s, 19, 20.0, K, 10))
        for u, v in ((967, 389), (1087, 374)): p += [disc(u, v, Y + .1, 3.4, .8, s, K, 28), disc(u, v, Y + .7, 2.8, 1.2, s, L, 28), disc(u, v, Y + .85, 1.2, 1, s, D, 6)]
        for u, v, r in ((917, 418, 1.8), (919, 380, 1.1)): p += [disc(u, v, Y + .1, r + .5, .8, s, K, 20), disc(u, v, Y + .5, r, 1, s, L, 20)]
        p.append(cq(cr([(1128, 292), (1134, 286), (1152, 285), (1156, 292), (1154, 303), (1136, 306), (1129, 302)], 1), Y + 4.4, 5, 1.2, D, r=1, y=s * (Y - .6))); p.append(cq(cr([(1118, 292), (1128, 284), (1154, 292), (1152, 312), (1130, 318), (1118, 308)], 1), Y + .15, .5, .05, K, y=s * (Y - .25)))
        p.append(tx('MAIM 06 SERIES', (948, 412), (983, 407), Y + .1, s, M['yel'], 6))
        addp(p, lnC(T, [(978, 189), (1094, 191), (1112, 210), (1116, 240)], s, E, .14, .05, 5), lnC(T, [(1158, 158), (1160, 236), (1182, 282)], s, E, .22, .06, 4), lnC(T, [(992, 353), (1092, 351), (1114, 329)], s, E, .24, .06, 4), lnC(T, [(906, 376), (904, 436)], s, E, .2, .05, 4), lnC(T, [(930, 404), (956, 401)], s, E, .22, .05, 3), lnC(T, [(906, 437), (984, 426), (994, 420), (1002, 399)], s, E, .16, .05, 4), lnC(Tg, [(998, 420), (998, 479), (1004, 487), (1013, 489), (1068, 481), (1087, 472), (1103, 455)], s, M['rsth'], .3, .06, 4))
        for i in range(26): u, v = R0.uniform(905, 1180), R0.uniform(350, 425); h = hit(T, u, v)[0]; addp(p, lnC(T, [(u, v), (u + R0.uniform(2, 8), v - R0.uniform(-1, 2))], s, E, .1, .04, 3)) if h is not None else None
    return J('Frame', [q for q in p if q])
def build_grip():
    L, S, K, E, D, W_L, H = M['stl'], M['drk'], M['blk'], M['edg'], M['dk'], M['lth'], M['lthe']; p = []; Y = 14.5
    OUT = [(1192, 322), (1230, 316), (1229, 385), (1250, 401), (1273, 438), (1288, 478), (1302, 530), (1309, 566), (1309, 584), (1300, 598), (1236, 662), (1220, 669), (1202, 667), (1170, 652), (1157, 626), (1136, 585), (1119, 548), (1109, 526), (1110, 478), (1136, 478), (1146, 450), (1148, 419), (1172, 394), (1186, 366)]
    g = cq([(1192, 322), (1230, 316), (1229, 385), (1250, 401), (1273, 438), (1287, 478), (1289, 496), (1150, 500), (1140, 478), (1146, 450), (1148, 419), (1172, 394), (1186, 366)], Y, Y, 1.8, L, r=1); WN = [(1222, 387), (1240, 404), (1262, 440), (1270, 466), (1222, 482), (1190, 464), (1183, 452), (1183, 420), (1204, 402)]; wn = [CAM.at_y(*q, Y) for q in WN]
    for s in (1, -1): cut(g, yprism(wn, min(s * 4, s * 22), max(s * 4, s * 22), K))
    p.append(g); T = tree(g); p.append(cq([(1232, 386), (1252, 401), (1276, 438), (1289, 478), (1280, 478), (1262, 436), (1244, 408), (1230, 394)], Y + .4, Y + .4, 2.0, S, r=1))
    e = .66; gg = lambda c: math.copysign(abs(c) ** e, c); GT = []
    for v, uf, ub, W in ((470, 1118, 1284, 14.6), (482, 1112, 1288, 15), (505, 1111, 1294, 15.4), (526, 1108, 1300, 15.4), (545, 1117, 1304, 15), (560, 1126, 1307, 14.8), (585, 1137, 1309, 14.8), (600, 1144, 1306, 14.8), (626, 1158, 1302, 14.6), (650, 1168, 1298, 14.4), (690, 1186, 1292, 14.2)):
        z = CAM.at_y((uf + ub) / 2, v, 8)[1]; xf, xb = CAM.at_y(uf, v, 0)[0], CAM.at_y(ub, v, 0)[0]
        for _ in range(14):
            us = [CAM.proj((xf + xb) / 2 + (xf - xb) / 2 * gg(math.cos(q)), W * gg(math.sin(q)), z)[0] for q in [2 * math.pi * k / 60 for k in range(60)]]; xf -= (uf - min(us)) / 3.2; xb -= (ub - max(us)) / 3.2
        GT.append((z, xf, xb, W))
    def sec(z):
        zs = [q[0] for q in GT][::-1]; return [float(np.interp(z, zs, [q[k] for q in GT][::-1])) for k in (1, 2, 3)]
    def pt(ph, z, h=0.0):
        xf, xb, W = sec(z); a = (xf - xb) / 2 + h; w = W + h; return (xf + xb) / 2 + a * gg(math.cos(ph)), w * gg(math.sin(ph)), z
    n = 56; V = [tuple(at3(*pt(2 * math.pi * i / n, q[0]))) for q in GT for i in range(n)]; F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(GT) - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(range((len(GT) - 1) * n, len(GT) * n))]; lo = fix_(_mesh('lg', V, F, L))
    BT = [CAM.at_y(*q, 13) for q in ((1330, 560), (1309, 586), (1300, 599), (1237, 662), (1221, 669), (1203, 667), (1169, 652), (1120, 634), (1120, 800), (1330, 800))]; cut(lo, yprism(BT, -30, 30, L)); [cut(lo, yprism(wn, min(s * 4, s * 22), max(s * 4, s * 22), K)) for s in (1, -1)]; bevel(lo, 1.0, 1, 40); p.append(lo); Tl = tree(lo)
    sh = [(1254, 596), (1264, 634), (1300, 599), (1311, 584), (1311, 556)]; p.append(cq([(1256, 594), (1306, 560), (1308, 584), (1299, 597), (1264, 632)], Y + .3, Y + .3, 2.0, S, r=1))
    def loc(u, v):                                                                        # photo pixel -> (angle, height) on the grip's near half
        y = 12.0
        for _ in range(14): x, z = CAM.at_y(u, v, y); xf, xb, W = sec(z); f = max(-1, min(1, (x - (xf + xb) / 2) / ((xf - xb) / 2))); ph = math.acos(math.copysign(abs(f) ** (1 / e), f)); y = y * .5 + .5 * W * gg(math.sin(ph))
        return ph, z
    def wrap(top, bot, h, m, me):                                                         # leather strap: a closed band around the real grip section
        a, b = sorted(loc(*q) for q in cmo(top, 6)), sorted(loc(*q) for q in cmo(bot, 6)); f = lambda L, ph: float(np.interp(ph if ph <= math.pi else 2 * math.pi - ph, [q[0] for q in L], [q[1] for q in L])); n = 96; V = []; F = []; R = []; ZT = [f(a, 2 * math.pi * i / n) for i in range(n)]; ZB = [f(b, 2 * math.pi * i / n) for i in range(n)]
        for _ in range(5): ZT = [(ZT[i - 1] + 2 * ZT[i] + ZT[(i + 1) % n]) / 4 for i in range(n)]; ZB = [(ZB[i - 1] + 2 * ZB[i] + ZB[(i + 1) % n]) / 4 for i in range(n)]
        for i in range(n):
            ph = 2 * math.pi * i / n; zt, zb = ZT[i], ZB[i]; zb = min(zb, zt - .6); j_ = .25 * math.sin(ph * 9 + h * 5)
            for w, k in ((0, -.8), (0, h * .7), (.07, h), (.3, h + .15 + j_ * .4), (.7, h + .15 - j_ * .4), (.93, h), (1, h * .7), (1, -.8)): V.append(tuple(at3(*pt(ph, zb + (zt - zb) * w + j_ * (k > 0), k))))
            for w, q in ((.06, 0), (.94, 1)): R.append((q, Vector(at3(*pt(ph, zb + (zt - zb) * w + j_, h + .05)))))
        for i in range(n): F += [(i * 8 + j, i * 8 + (j + 1) % 8, ((i + 1) % n) * 8 + (j + 1) % 8, ((i + 1) % n) * 8 + j) for j in range(8)]
        out = [fix_(_mesh('wr', V, F, m))]
        for q in (0, 1): P_ = [c for k, c in R if k == q]; out += [o_ for o_ in [strk(P_ + [P_[0]], .2, me)] if o_]
        return out
    for tp, bt, h in (([(1107, 477), (1140, 492), (1166, 494), (1196, 486), (1240, 476), (1284, 460)], [(1108, 511), (1135, 524), (1166, 528), (1205, 520), (1240, 508), (1287, 478)], 1.4), ([(1145, 588), (1165, 600), (1185, 605), (1216, 600), (1256, 576), (1300, 562)], [(1156, 621), (1180, 634), (1206, 636), (1232, 620), (1252, 600), (1275, 582), (1302, 566)], 1.1), ([(1141, 565), (1194, 575), (1240, 545), (1262, 520), (1301, 492)], [(1145, 585), (1200, 585), (1238, 556), (1268, 542), (1304, 524)], 1.5), ([(1144, 588), (1170, 592), (1196, 590), (1236, 562), (1264, 547), (1304, 526)], [(1150, 598), (1168, 603), (1196, 608), (1222, 600), (1262, 575), (1307, 556)], 2.0), ([(1117, 546), (1134, 552), (1166, 559), (1194, 555), (1214, 538), (1236, 512), (1262, 482), (1287, 457)], [(1141, 580), (1164, 591), (1194, 592), (1216, 580), (1240, 552), (1266, 520), (1300, 488)], 2.5)): p += wrap(tp, bt, h, W_L, H)
    for s in (1, -1):
        for i in range(70): w = R0.random(); u = np.interp(w, [0, .55, 1], [1196, 1188, 1168]) + abs(R0.gauss(0, 7)); v = np.interp(w, [0, .55, 1], [328, 368, 402]); addp(p, lnC(T, [(u, v), (u + R0.uniform(-2, 3), v + R0.uniform(1, 5))], s, M['blo'], R0.uniform(.15, .55), .02, 2))
        addp(p, lnC(T, [(1231, 318), (1231, 384)], s, E, .2, .05, 4), lnC(T, [((a - 1222) * 1.05 + 1222, (b - 434) * 1.05 + 434) for a, b in WN + WN[:1]], s, S, .9, .0, 3), lnC(T, [(1195, 326), (1190, 366), (1174, 396), (1150, 420)], s, M['blo'], .7, .03, 4), lnC(T, [(1197, 330), (1192, 368)], s, M['blo'], .5, .03, 4), *[lnC(Tq, [(a + R0.uniform(-1.5, 1.5), b + R0.uniform(-1.5, 1.5)) for a, b in cmo(L_, 4)], s, K, .13, .02, 2) for Tq, L_ in ((T, [(1186, 430), (1176, 455), (1184, 480)]), (T, [(1160, 440), (1150, 470)]), (T, [(1210, 340), (1200, 365), (1206, 385)]), (Tl, [(1170, 648), (1200, 650), (1215, 662)]), (Tl, [(1185, 640), (1192, 660)]), (Tl, [(1235, 640), (1250, 625)]), (Tl, [(1130, 530), (1150, 545), (1180, 548)]))])
        p.append(gear(1189, 425, 9.0, s, 9.2, 11.4, 20, 2.4, M['stl'], 5.4))
        g2 = gear(1236, 448, 11.0, s, 7.0, 8.8, 20, 2.4, M['stl'], 1.6); p += g2 if isinstance(g2, list) else [g2]; p += [disc(1236, 448, 11.4, 5.4, 1, s, M['gun'], 30), disc(1236, 448, 11.8, 3.6, 1, s, M['stl2'], 24), disc(1236, 448, 12.0, 1.7, 1, s, K, 16), disc(1189, 425, 7.2, 7.4, 3.6, s, M['ven'], 24), disc(1189, 425, 8.4, 3.0, 3, s, D, 20), disc(1236, 448, 8, 2.2, 7, s, D, 16)]
        for a in ([(1214, 392), (1230, 412)], [(1222, 390), (1240, 414)], [(1240, 420), (1256, 445)], [(1206, 462), (1220, 470)], [(1190, 440), (1200, 460)]): x0, z0 = CAM.at_y(*a[0], 4.5); x1, z1 = CAM.at_y(*a[1], 4.5); p.append(bar((x0, s * 4.4, z0), (x1, s * 4.4, z1), 1.7, M['ven'], 10)); PL.append(bar((x0, s * 5.6, z0), (x1, s * 5.6, z1), .55, M['hot'], 8))
        sl = [(1258, 594), (1278, 578), (1294, 566), (1296, 574), (1290, 584), (1270, 602), (1262, 603)]; p.append(cq(sl, Y + .9, .5, .05, K, y=s * (Y + .5))); PL.append(cq([(1260, 594), (1279, 580), (1281, 583), (1263, 597)], Y + 1.3, .6, .2, M['hot'], y=s * (Y + .75))); addp(p, Lz([(1264, 604), (1272, 603), (1292, 585), (1297, 573)], Y + .95, s, E, .2))
    return J('Grip', [q for q in p if q])
def build_veins(O):
    k_ = join('tmp_v', list(VS)); T = tree(k_); dele(k_); V, p = M['ven'], []
    MAIN = [([(383, 304), (396, 303), (408, 300), (420, 292), (432, 288), (455, 288), (480, 289), (500, 291), (517, 297), (530, 305), (550, 318), (572, 331), (595, 342), (618, 351)], 1.7), ([(383, 334), (396, 335), (408, 339), (425, 344), (450, 346), (470, 343), (490, 336), (505, 327), (514, 314), (518, 301)], 1.6), ([(538, 297), (548, 284), (570, 276), (590, 282), (602, 277), (620, 269), (640, 262), (655, 251), (662, 245), (690, 253), (710, 256), (735, 252), (755, 245), (771, 234), (777, 218), (783, 208), (800, 208), (825, 217), (850, 213), (870, 202)], 1.3), ([(870, 202), (884, 184), (902, 175), (930, 180), (950, 175), (967, 160), (985, 166), (1010, 165), (1060, 165), (1094, 163), (1104, 175), (1115, 184), (1122, 200), (1122, 225), (1127, 243), (1140, 257), (1156, 261), (1162, 278), (1160, 305), (1149, 320), (1130, 328), (1118, 347), (1092, 360), (1075, 367), (1060, 377), (1010, 383), (985, 380), (971, 369), (960, 364)], 1.6)]
    SUB = [([(383, 318), (400, 318), (416, 312), (428, 296)], .8), ([(383, 344), (400, 346), (416, 349), (440, 350)], .9), ([(618, 351), (632, 345), (648, 341), (660, 347), (680, 342), (700, 338), (720, 338), (738, 345)], .9), ([(478, 345), (500, 349), (520, 354), (540, 357), (560, 348), (572, 342), (598, 343)], .8), ([(500, 290), (520, 276), (545, 259), (580, 244), (600, 236), (617, 227)], .85), ([(490, 290), (502, 276), (508, 262), (512, 250), (520, 240), (538, 228), (541, 216)], .7), ([(522, 280), (550, 271), (580, 269), (600, 262), (612, 250), (620, 243)], .75), ([(572, 331), (595, 318), (620, 308), (650, 303), (675, 303), (686, 309)], .8), ([(588, 329), (598, 312), (601, 298), (610, 286), (630, 277), (652, 268), (665, 258)], .8), ([(1144, 268), (1126, 284), (1111, 305), (1092, 326)], 1.0), ([(541, 358), (550, 378), (570, 388)], .4), ([(560, 349), (568, 360), (578, 378)], .42), ([(470, 347), (488, 360), (497, 378)], .5), ([(616, 352), (626, 366), (645, 377)], .5), ([(658, 348), (680, 357), (700, 351), (722, 347)], .5), ([(660, 351), (690, 366), (706, 358)], .42), ([(656, 344), (668, 325), (680, 311), (695, 300)], .55), ([(648, 250), (655, 236), (653, 222), (645, 213)], .4), ([(660, 246), (668, 230), (668, 214), (665, 205)], .42), ([(612, 257), (630, 248), (652, 236)], .4), ([(866, 204), (890, 210), (905, 208), (925, 209)], .45), ([(868, 205), (890, 215), (905, 214), (915, 219)], .42), ([(700, 262), (710, 242), (727, 226), (735, 207)], .45), ([(708, 296), (712, 284), (724, 270), (735, 252)], .5), ([(1092, 164), (1101, 152), (1106, 149)], .8), ([(780, 210), (770, 218), (758, 224)], .4), ([(665, 245), (680, 238), (690, 226)], .4), ([(690, 340), (720, 322), (750, 304), (778, 286)], .4), ([(738, 347), (756, 340), (778, 330)], .4), ([(690, 256), (703, 240), (722, 236)], .35), ([(545, 258), (560, 246), (575, 236)], .3), ([(720, 340), (730, 352), (736, 362)], .4), ([(956, 172), (975, 172), (990, 168)], .7)]
    for s in (1, -1):
        for L_, r in MAIN + SUB:
            r = r if r > .95 else r * 1.22; addp(p, tube(T, [(a, b - r * 1.35) for a, b in L_], s, M['ven3'], r * .42, r * .2, .9, 6, 4) if r > .6 else None, tube(T, L_, s, V, r * 1.05, r * (.9 if r > .95 else .35)), tube(T, [(a, b + r * 1.6) for a, b in L_], s, M['ven2'], r * .8, r * .4, .1, 6, 5))
        for a, b, hr in (((438, 288), (450, 288), 1.95), ((512, 296), (520, 299), 1.95), ((446, 346), (452, 346), 1.85), ((608, 274), (640, 262), 1.5), ((1012, 383), (1022, 382), 1.85), ((1146, 259), (1155, 262), 1.85), ((1128, 336), (1120, 345), 1.85), ((1020, 165), (1035, 165), 1.85), ((1062, 165), (1075, 164), 1.85), ((1122, 205), (1122, 216), 1.85), ((776, 222), (772, 232), 1.5)): PL.append(tube(T, [(a[0] * 1.3 - b[0] * .3, a[1] * 1.3 - b[1] * .3), a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b, (b[0] * 1.3 - a[0] * .3, b[1] * 1.3 - a[1] * .3)], s, M['hot2'], hr, hr, .37, 8, 1.5, .05, 1))
        PL.append(tube(T, [(392, 358), (402, 357.5), (414, 356)], s, M['hot2'], .9, .9, .5, 8, 2, .05, 1))
    PL[:] = [q for q in PL if q]; return J('Veins', [q for q in p if q])
def build_optic():
    S, D, K, E = M['drk'], M['dk'], M['blk'], M['edg']; p = []; xa = Xn(1024, 60, 13.6); zt, zb = Zn(1024, 43, 13.6), Zn(1024, 101, 13.6); w = 13.8; o = hs([(w - 3.6, zt), (w, zt - 4), (w, zb + 4), (w - 3.6, zb)]); h = hs([(w - 5, zt - 1.7), (w - 1.8, zt - 5), (w - 1.8, zb + 5), (w - 5, zb + 2)])
    f = xprism(o, xa, xa - 8.5, S); cut(f, xprism(h, xa + 3, xa - 12, M['rst'])); p.append(bevel(f, .4, 1)); GL.append(xprism([(a * .985, zb + (z - zb) * .99 + .1) for a, z in h], xa - 4.4, xa - 5.2, M['gls']))
    p.append(cq([(1020, 101), (1074, 101), (1074, 119), (1018, 120)], 14.4, 14.4, 1.0, S, r=1)); p.append(cq([(1036, 88), (1050, 90), (1074, 91), (1074, 103), (1036, 103)], 13, 13, .8, D, r=1)) if 0 else None
    p.append(cq([(1074, 93), (1100, 93), (1100, 118), (1072, 119)], 10, 10, 1.0, D, r=1)); p.append(cq([(1008, 115), (1080, 115), (1068, 126), (1012, 126)], 11, 11, .8, D))
    for s in (1, -1):
        p.append(cq([(1026, 44), (1040, 44), (1045, 54), (1047, 74), (1054, 87), (1074, 92), (1074, 103), (1022, 103)], 13.7, 2.4, .7, S, r=1, y=s * 11.3)); addp(p, Lz([(1026, 45), (1040, 45), (1045, 55), (1047, 75), (1054, 88), (1073, 92)], 13.7, s, E, .2), Lz([(1021, 104), (1073, 103)], 14.4, s, E, .18))
        for u, v in ((1030, 110), (1066, 110)): p += [disc(u, v, 14.6, 2.3, 1, s, K, 20), disc(u, v, 15.1, 1.9, 1.2, s, M['stl'], 20)]
    for i in range(3): z = zb - 1.6 - 1.7 * i; p.append(bar((xa + .9, -9, z), (xa + .9, 9, z), .3, K, 5)) if 0 else None
    return J('Optic', [q for q in p if q])
def tryf(f, n):
    try: return f()
    except Exception:
        import traceback; e = traceback.format_exc().strip().split('\n'); print('BAD', n, [q.strip() for q in e if '<string>' in q][-3:], e[-1]); return cq([(700, 300), (710, 300), (710, 310), (700, 310)], 3, 3, .5, M['dk'])
PL = []; GC = []
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('bmy_' + n, a, b, **{**dict(metal=.5, rough=.5, wear='#b0aca6', edge=1.2, scratch=.7, dirt=.8, patch=.4, pits=.35, rust=.05), **k}, seed=sd)
    for n, a, b, k in (('drk', '#4b4946', '#413f3c', dict(wear='#a5a19b')), ('stl', '#8a8782', '#777470', dict(metal=.65, rough=.42, wear='#d0ccc6')), ('stl2', '#97938e', '#86827d', dict(metal=.7, rough=.36)), ('cyl', '#6a6764', '#5c5a57', dict(metal=.65, rough=.38, wear='#b9b5ae')), ('gun', '#3e3c3a', '#343230', dict(metal=.65, rough=.4, wear='#9a9690')), ('dk', '#26241f', '#1f1d1a', dict(metal=.4, rough=.6, wear='#6a6660', edge=.6)), ('blk', '#0b0a0a', '#080808', dict(metal=.1, rough=.75, wear='#262423', edge=.1, scratch=.05)), ('shl', '#75726d', '#676460', dict(metal=.6, rough=.42, wear='#d2cec6', edge=1.4, patch=.8)), ('shl2', '#5e5b57', '#524f4b', dict(metal=.55, rough=.45, wear='#b9b5ad')), ('edg', '#8f8a82', '#7b766f', dict(metal=.55, rough=.4, edge=.4)), ('rst', '#4d2220', '#431c1a', dict(metal=.2, rough=.6, wear='#8a6a62')), ('rsth', '#6d3a35', '#5f302c', dict(metal=.2, rough=.55)), ('blo', '#2c0506', '#220304', dict(metal=0, rough=.42, wear='#4a0c0c', edge=.2, scratch=.1)), ('bld', '#1f1f20', '#19191a', dict(metal=.45, rough=.5, wear='#75757a', edge=.8)), ('ven', '#7c0614', '#5a040d', dict(metal=.0, rough=.18, wear='#c81c30', edge=.9, scratch=.0, dirt=.3, patch=.2, pits=.0)), ('ven3', '#b0142a', '#8c0a1c', dict(metal=0, rough=.16, edge=.2, scratch=0, dirt=.1, patch=.1, pits=0)), ('ven2', '#1c0507', '#160405', dict(metal=0, rough=.5, edge=.1, scratch=0)), ('thn', '#2e2726', '#251e1d', dict(metal=.3, rough=.5, wear='#8a7f7a')), ('thn2', '#6e6863', '#5b5550', dict(metal=.6, rough=.42, wear='#cfc8c0')), ('bon', '#958c80', '#857c70', dict(metal=0, rough=.8, edge=.2, patch=.5)), ('bon2', '#6f685f', '#625b53', dict(metal=0, rough=.8, edge=.2, patch=.6)), ('lth', '#2f2a26', '#26211e', dict(metal=0, rough=.72, wear='#6b5138', edge=1.0, scratch=.3)), ('lth2', '#39332e', '#302b26', dict(metal=0, rough=.75, edge=.2)), ('lthe', '#4f3a27', '#3f2e20', dict(metal=0, rough=.75, edge=.3)), ('rub', '#1c1b1b', '#171616', dict(metal=0, rough=.65, wear='#4a4846', edge=.5)), ('yel', '#8c7a26', '#75661e', dict(metal=0, rough=.7, edge=.1))): M[n] = W_(n, a, b, 98930 + len(n) * 31 + sum(map(ord, n)), **k)
    energy('hot', '#d00010', .8); energy('hot2', '#d00010', .8); M['pin'] = M['dk']; M['chp'] = M['edg']; O = {}; PL.clear(); GC.clear(); VS.clear(); M['gls'] = simple('bmy_gls', '#bdb7b4', rough=.08)
    for n, f in (('Shroud', build_shroud), ('Rail', build_rail), ('Crown', build_crown), ('Knife', build_knife), ('Cylinder', build_cyl), ('Frame', build_frame), ('Grip', build_grip), ('Veins', lambda: build_veins(O)), ('Optic', build_optic)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    O['PlasmaVeins'] = J('PlasmaVeins', list(PL)); O['PlasmaVeins'].name = 'PlasmaVeins'; O['PlasmaRing'] = J('PlasmaRing', list(GC)); O['PlasmaRing'].name = 'PlasmaRing'
    O['Trigger'] = J('Trigger', [cq(cr([(1062, 398), (1067, 420), (1066, 440), (1060, 452), (1051, 460), (1055, 471), (1064, 473), (1076, 460), (1083, 440), (1088, 415), (1090, 398)], 1), 4.0, 4.0, 1.0, M['gun'], r=.6)]); O['Trigger'].name = 'Trigger'
    for n, k in (('OpticGlass', GL), ('Glow', GP)):
        if k: O[n] = join(n, list(k)); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(xat(px, py, y), 1), round(zp(px, py, y), 1)); pr('GRIP', 1190, 540); pr('TRIG', 1068, 440); pr('FORE', 830, 430); pr('SIGHT', 1024, 72); tri_report(O)
    return finish(O, 'BLOODY MASSACRE', {}, {'Trigger': P3(*R_(1076, 398, 0)), 'Cylinder': P3(*R_(*CAM.proj(XF - 20, 0, ZC), 0))})
_nrm0 = normals
def normals(o, *a, **k): n = o.name.split('.')[0]; return _nrm0(o, 40) if n in ('Veins',) else _nrm0(o, 28) if n in ('Crown', 'Shroud', 'Rail', 'Cylinder', 'Frame') else _nrm0(o, *a, **k)
