from mathutils import Vector
# HAND OF THE LAW revolver (game id hol, build id hlx). Traced through the solved photo camera (refcam/hlx_vp.py) on Legendary Grade/Hand Of The Law.jpg. Maker marks are our own.
# Moving: Cylinder, Trigger, Hammer.
_h = open(os.path.join(_d, 'tmi_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]; _h = _h[_h.index('_p0 ='):]
exec(_h.replace("'tmi_vp.py'", "'hlx_vp.py'"))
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
ZC, AP, XF, XB = 8.8, 26.0, -236.5, -304.0                                                 # cylinder axis, apothem of the hexagon, front and rear faces
LED = []
def _dup(q): c = q.copy(); c.data = q.data.copy(); bpy.context.collection.objects.link(c); return c
def joincopy(L): return join('tmp_tree', [_dup(q) for q in L])
def strip(L, w, Y, s, m, T=None, d=1.2):                                                  # flat mitred band of w px along a pixel line
    n = len(L); N = []; out = []
    for i in range(n):
        a, b = L[max(i - 1, 0)], L[min(i + 1, n - 1)]; l = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; N.append((-(b[1] - a[1]) / l * w / 2, (b[0] - a[0]) / l * w / 2))
    for i in range(n - 1): (u0, v0), (u1, v1), n0, n1 = L[i], L[i + 1], N[i], N[i + 1]; out.append(cq([(u0 + n0[0], v0 + n0[1]), (u1 + n1[0], v1 + n1[1]), (u1 - n1[0], v1 - n1[1]), (u0 - n0[0], v0 - n0[1])], Y, d, .2, m, y=s * (Y - d)))
    return out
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
def led(P, Y, s, m): LED.append(cq(P, Y, .8, .25, m, y=s * (Y - .8)))
def tapr(o, Y, fn):                                                                       # narrow a part toward one end while its near outline stays on the photo line
    W = Matrix.Rotation(0, 4, 'X')
    for q in o.data.vertices:
        c = q.co; mm = back3(c); t_ = fn(CAM.proj(mm[0], Y, mm[2])[0])
        if t_ >= .999: continue
        u, v = CAM.proj(mm[0], Y, mm[2]); x, z = CAM.at_y(u, v, Y * t_); q.co = at3(x, mm[1] * t_, z)
    return o
def back3(c): o0 = at3(0, 0, 0); ax = at3(1, 0, 0) - o0; ay = at3(0, 1, 0) - o0; az = at3(0, 0, 1) - o0; d = c - o0; return d.dot(ax) / ax.length_squared, d.dot(ay) / ay.length_squared, d.dot(az) / az.length_squared
def ramp(a, b, lo): return lambda u: lo + (1 - lo) * max(0, min(1, (u - a) / (b - a)))
def fitw(st, e):                                                                          # pull rounded sections in until their silhouette (not their centre line) meets the photo outline
    out = []; g = lambda c: math.copysign(abs(c) ** e, c)
    for v, u0, u1, W in st:
        for k_ in range(12):
            a, b = u0, u1; ok = True
            for _ in range(8):
                xa, xb = Xn(a, v, 0), Xn(b, v, 0); za, zb = Zn(a, v, 0), Zn(b, v, 0); us = []
                for i in range(60): t_ = 2 * math.pi * i / 60; k = (1 - g(math.cos(t_))) / 2; us.append(CAM.proj(xa + (xb - xa) * k, W * g(math.sin(t_)), za + (zb - za) * k)[0])
                a += (u0 - min(us)) * .8; b += (u1 - max(us)) * .8
                if b - a < .5 * (u1 - u0): ok = False; break
            if ok: break
            W *= .85
        out.append((v, a, b, W))
    return out
def csec(zt, zb, w=16.0): return hs([(w - 9.5, zt), (w - 2.6, zt - 3.0), (w - .4, zt - 6.2), (w, zt - 9), (w, zb + 2.8), (w - 2.4, zb)])
def build_cover():
    S, K, E, D = M['stl'], M['blk'], M['edg2'], M['dk']; p = []; Y = 16.0
    st = [(-3.0, 45.0, 29.4, 15.4), (-3.9, 45.7, 28.8, 16), (-150, 45.3, 28.8, 16), (-158, 45.3, 33.2, 16), (-204, 45.3, 33.2, 16), (-207, 45.4, 30.2, 16), (-212, 46.2, 30.1, 16.2), (-216, 48.0, 30.1, 16.4), (-224, 52.2, 30.4, 16.6), (-228, 53.0, 30.6, 16.6), (-232, 53.2, 36.2, 16.6), (-240, 53.2, 37.0, 16.6), (-246, 52.2, 37.0, 16.6), (-250, 49.8, 37.4, 16.2), (-252.6, 47.0, 38.4, 15.6)]
    b = rloft([(x, csec(zt, zb, w)) for x, zt, zb, w in st], S); cut(b, xprism(hs([(8.4, 44.2), (12.4, 41.4), (13.0, 37), (13.0, 20)]), 4, -200, K))
    S1 = [(318, 206), (320, 200), (326, 196.6), (334, 196), (640, 184), (645, 186), (656, 203), (652, 206), (334, 219.6), (326, 219), (320, 214)]; S2 = [(664, 183.4), (820, 178), (826, 180), (829.4, 185), (829, 192), (824, 196.4), (683, 204.6), (678, 202)]
    for q in (S1, S2):
        for s in (1, -1): side2(b, RP(q, Y), 8.0, s, K)
    top = cq([(0, 0), (1, 0), (1, 1)], 1, 1, .1, S) if 0 else None
    cut(b, xprism([(-3.6, 60), (3.6, 60), (3.6, 46.0), (-3.6, 46.0)], -6, -184, S)); p.append(b); T = tree(b)
    x0, x1 = Xn(318, 206, Y), Xn(829, 188, Y); p.append(yprism([(x0 + 1, 33), (x1 - 1, 33), (x1 - 1, 38.7), (x0 + 1, 38.7)], -12, 12, K)); u = lambda a, v: Xn(a, v, Y)
    p.append(yprism([(u(584, 190), 38), (u(608, 190), 38), (u(608, 190), 44.6), (u(584, 190), 44.6)], -10, 10, D)); p.append(yprism([(u(632, 190), 38), (u(700, 190), 38), (u(700, 190), 44.6), (u(632, 190), 44.6)], -10, 10, K)); p.append(yprism([(u(765, 184), 38), (u(835, 184), 38), (u(835, 184), 44.6), (u(765, 184), 44.6)], -9, 9, K))
    for i in range(9): xx = u(340 + 27 * i, 206); p.append(lx(7.5, 40.0, [(xx, .2), (xx, 1.0), (xx - 4, 1.0), (xx - 4, .2)], D, 10)) if 0 else None
    for s in (1, -1):
        for a, v in ((160, 214), (275, 210)): p += [disc(a, v, Y + .1, 2.15, 1, s, K)] + bl(a, v, Y + .1, s, 1.75, .8, S)
        p.append(disc(982, 160, 16.9, 4.2, 1.2, s, K)); p.append(disc(982, 160, 17.1, 3.7, 1.4, s, S)); p.append(disc(982, 160, 17.25, 2.9, 1.4, s, D)); p.append(disc(982, 160, 17.3, 2.6, 1.4, s, S)); p.append(disc(140.5, 243, Y + .1, 1.7, 1, s, K)); LED.append(disc(140.5, 243, Y + .3, 1.25, 1, s, M['cya']))
        p.append(cq([(616, 212), (620, 206), (639, 204.6), (642.6, 211), (638, 218.4), (620, 220)], Y + .1, .8, .2, K, y=s * (Y - .7))); led([(619, 212.6), (622, 208.4), (636, 207.4), (639, 211), (636, 215.6), (621.6, 217)], Y + .3, s, M['cya']); p.append(cq([(919, 218), (925, 212.4), (940, 211.4), (945, 216.4), (940, 223.6), (924, 225)], Y + .5, .8, .2, K, y=s * (Y - .3))); led([(923, 218), (928, 214.6), (938, 213.8), (941.6, 217), (938, 221), (927, 222.4)], Y + .7, s, M['red'])
        LED.append(yprism([(u(790, 184), 40.6), (u(812, 184), 40.6), (u(812, 184), 42.6), (u(790, 184), 42.6)], min(s * 9, s * 9.6), max(s * 9, s * 9.6), M['red']))
        addp(p, *[lnC(T, L, s, E, r_, .06, 5) for L, r_ in (([(122, 263), (400, 247), (690, 231)], .2), (S1[4:7] + [(334, 220.4)], .18), ([(330, 195), (640, 183)], .16), ([(683, 205.6), (824, 197.6)], .16), ([(885, 213), (930, 210), (948, 203), (962, 187), (1000, 184), (1006, 170), (1004, 160)], .2), ([(110, 185), (400, 174), (850, 160)], .16))])
    fr = xprism(csec(45.9, 28.6, 16.2), -3.4, -5.2, E); cut(fr, xprism(hs([(8.0, 44.4), (12.6, 41.6), (13.6, 37.4), (13.6, 20)]), 4, -14, E)); p.append(fr); return J('Cover', [q for q in p if q])
def bsec(x, e=0, o=0.0, zt=44.0): d = -x * .047; return hs([(8.6 - e, zt), (11.8 - e, zt - 3), (12.2 + o - e, 20.3), (17.4 + o - e, 6.9), (17.6 + o - e, -8 - d * .6), (15.4 + o - e, -14.6 - d), (10.6 + o - e, -18.6 - d + e)])
def build_body():
    B, K, E, G, S, D = M['blu'], M['blk'], M['edg'], M['gun'], M['stl'], M['dk']; p = []; Y = 17.5; xf = -2.8
    a = rloft([(xf, bsec(0, .7, 0, 33.4)), (xf - .8, bsec(0, 0, 0, 34)), (-158, bsec(-158, 0, 0, 34)), (-176, bsec(-176, 0, 0, 34))], B)
    for s in (1, -1): side2(a, RP([(106.6, 388.6), (120.6, 388), (122, 434.6), (109, 435), (107, 430)], Y), 14.6, s, K)
    cut(a, sol(0, 0, 5, -30, 13.4, K, 64)); p.append(a); T = tree(a); nk = rloft([(xf - 1.5, hs([(8.0, 44), (11.2, 41), (11.5, 31), (6, 31)])), (xf - 2.2, hs([(8.6, 44.6), (11.8, 41.6), (12.1, 31), (6, 31)])), (-42, hs([(8.6, 44.6), (11.8, 41.6), (12.1, 31), (6, 31)]))], B); p.append(nk); p.append(lx(0, 0, [(-26, 7.5), (-.2, 7.5), (0, 7.8), (0, 10.5), (-.6, 11.1), (-3.3, 13.8), (-4.2, 14.0), (-6, 14.0), (-26, 14.0)], S, 96)); p.append(lx(0, 0, [(-24, .3), (-24, 8), (-25, 8), (-25, .3)], K, 48)); p.append(lx(0, 0, [(-2, 7.2), (-2, 7.56), (-25, 7.56), (-25, 7.2)], K, 64))
    p.append(lx(0, 33, [(xf + .9, 5.4), (xf + .9, 7.0), (xf + .4, 7.5), (xf - 2, 7.5), (xf - 2, 5.4)], G, 56)); p.append(lx(0, 33, [(xf + .5, .3), (xf + .5, 1.6), (xf - .4, 1.8), (xf - .4, 3.4), (xf + .5, 3.6), (xf + .5, 5.0), (xf, 5.5), (xf - 2, 5.5), (xf - 2, .3)], S, 56))
    # rear box, wider by a millimetre, notched for the thumb wheel
    bx = rloft([(x, hs([(12.6, 22.0), (13.6, 20.8), (18.7, 7.6), (18.7, -14.6), (16.8, -21.6)])) for x in (-176.4, -223.6)], B)
    for s in (1, -1): side2(bx, RP([(906, 278), (922, 272), (945, 268), (945, 300), (936, 351), (918, 351), (909, 346), (905, 338), (904, 290)], 18.7), 4.0, s, K); pass
    p.append(bx); Tb = tree(bx); bl_ = cq([(640, 452), (720, 440), (790, 380), (930, 372), (924, 405), (916, 452), (965, 447), (972, 440), (980, 400), (984, 380), (1036, 372.6), (984, 447), (960, 480), (940, 488), (808, 508), (765, 499), (723, 447)], 16.6, 16.6, 2.6, B, r=1); tapr(bl_, 16.6, ramp(700, 800, .08)); p.append(bl_); Tl = tree(bl_)
    p.append(cq([(846, 502), (940, 486), (962, 480), (966, 493), (868, 510)], 9.6, 9.6, 1.4, B, r=1)); p.append(cq([(818, 212), (868, 208), (878, 214), (882, 224), (882, 246), (876, 256), (866, 260), (818, 266)], 13.6, 13.6, 1.4, B, r=1)); p.append(cq([(880, 231), (919, 229), (921, 258), (878, 262)], 12.6, 12.6, .9, B, r=1))
    for s in (1, -1):
        p.append(disc(852, 235, 13.9, 3.6, 1, s, K)); p.append(disc(852, 235, 14.3, 3.1, 1.4, s, S)); p += bl(852, 235, 14.2, s, 2.0, .7, G)
        PN = [(224, 484), (230, 455), (231, 420), (229, 372), (224.6, 352), (227, 339), (236, 329), (250, 325), (530, 304), (655, 295.6), (668, 299), (678, 312), (683, 329), (683, 400), (681, 424), (672, 446), (662, 460)]
        addp(p, lnC(T, PN, s, K, .34, .03, 4), lnC(T, [(u + 1.3, v + 1.3) for u, v in PN[3:]], s, M['blu2'], .16, .05, 4), lnC(T, [(129.6, 331), (135, 348), (182.6, 344.4), (179.6, 328)], s, M['blu2'], .3, .06, 3), lnC(T, [(132, 331), (178, 328)], s, K, .24, .03, 3))
        MB = [(792, 316.6), (748, 320), (739, 325), (735, 334), (735.4, 371), (740, 377.4), (750, 379), (792, 374)]; addp(p, lnC(T, MB, s, K, .3, .03, 3), lnC(T, [(u - 1.1, v + .9) for u, v in MB], s, M['blu2'], .16, .05, 3))
        addp(p, lnC(T, [(100, 311), (96, 322), (106, 372), (107, 386)], s, E, .22, .05, 3), lnC(T, [(110, 437), (112.6, 455), (110, 480), (104, 492)], s, E, .26, .06, 2), lnC(T, [(130, 309), (400, 292), (700, 270)], s, M['blu2'], .16, .03, 6))
        LB = [(811, 266), (825, 299), (826.6, 382), (812, 426)]; addp(p, lnC(Tb, [(789, 270), (790, 310), (790, 422)], s, M['blu2'], .16, .05, 4)); LB = cr([(809, 266), (819, 284), (825, 303), (827, 340), (824, 384), (816, 412), (809, 428)], 0); addp(p, lnC(Tb, LB, s, K, .3, .02, 4), lnC(Tb, [(u + 1.6, v) for u, v in LB], s, M['blu2'], .14, .05, 4), lnC(Tb, [(790, 267), (803, 266)], s, E, .15, .05, 3), lnC(Tb, [(824, 425), (838, 399), (916, 389.6), (920, 394), (917, 412)], s, K, .34, .03, 3), lnC(Tb, [(838, 397.4), (917, 388)], s, M['blu2'], .2, .06, 4), lnC(Tb, [(904, 292), (907, 281), (918, 274.6), (925, 273)], s, E, .16, .05, 3), lnC(Tb, [(906, 340), (912, 348), (920, 351.4), (933, 351)], s, E, .15, .05, 3), lnC(Tb, [(932, 353), (928, 402)], s, E, .2, .05, 3), lnC(Tb, [(800, 429), (926, 404)], s, K, .4, .02, 4))
        addp(p, lnC(Tl, cr([(797, 446), (870, 433), (880, 436), (899, 464), (892, 478), (830, 488), (818, 484), (799, 456)], 1) + [(797, 446)], s, M['blu2'], .22, .04, 3), lnC(Tl, cr([(893, 426), (908, 422), (913, 425), (912, 444), (906, 453), (901, 448)], 1) + [(893, 426)], s, M['blu2'], .22, .04, 3), lnC(Tl, [(916, 451), (963, 446), (972, 438), (981, 386)], s, E, .17, .05, 3), lnC(Tl, [(985, 379.6), (1034, 373)], s, E, .2, .06, 3), lnC(Tl, [(1032, 378), (985, 445), (962, 476), (942, 485), (868, 498)], s, M['blu2'], .22, .04, 4))
        for u, v, r in ((996, 402, 2.9), (960, 482, 2.1)): p.append(disc(u, v, 16.8, r + .6, .8, s, K)); p.append(disc(u, v, 17.2, r, 1.2, s, S)); p.append(disc(u, v, 17.35, r * .62, 1.2, s, G))
        # status light window
        yq = hit(Tb, 866, 284)[0]; yq = yq.y if yq is not None else 16; p.append(cq([(850, 276), (872, 273.6), (877, 277), (883, 293), (860, 296), (855, 293)], yq + .5, 1.2, .3, K, y=s * (yq - .7))); led([(852.6, 278.4), (872, 276.4), (874.6, 282.6), (855, 284.8)], yq + .8, s, M['cya']); led([(856, 287), (875, 285), (877.6, 291), (859, 293.6)], yq + .8, s, M['red'])
        p += [tx('HAND OF THE LAW', (428, 428), (672, 407), 17.75, s, M['wht'], 25), tx('HL-44', (814, 346), (895, 338), 18.75, s, M['wht'], 26), tx('PEACEKEEPER', (806, 371), (901, 361), 18.75, s, M['wht'], 12.4)]
    return J('Body', [q for q in p if q])
def build_truss():
    G, K, E = M['tru'], M['blk'], M['edg2']; p = []
    for s in (1, -1):
        pl = cq([(202, 256), (700, 222), (735, 206), (822, 204), (820, 250), (812, 254), (700, 262), (216, 292), (206, 288), (203, 280)], 14.2, 2.0, .5, G, r=1, y=s * 12.2); holes = [[(213, 262), (246, 259), (236, 279), (220, 281)], [(254, 262), (284, 258), (302, 275), (243, 278)], [(304, 258), (337, 255), (327, 274), (314, 275)], [(346, 256), (374, 253), (388, 270), (335, 274)], [(388, 252), (423, 250), (413, 268), (400, 270)], [(431, 250), (460, 247), (473, 264), (421, 268)], [(473, 247), (508, 245), (499, 262), (485, 264)], [(516, 246), (541, 243), (553, 259), (507, 262)], [(556, 243), (587, 241), (576, 257), (564, 259)], [(594, 242), (618, 238), (628, 253), (583, 257)], [(633, 238), (658, 236), (647, 251), (639, 252)], [(664, 237), (688, 235), (698, 248), (654, 252)], [(740, 217), (750, 217), (768, 244), (723, 247)], [(760, 214), (800, 211), (786, 243), (777, 244)]]
        for h in holes: side2(pl, RP(h, 14.2), 13.0, s, K)
        p.append(pl); p.append(cq([(204, 258), (818, 208), (816, 248), (212, 286)], 11.4, 1.2, .1, M['tru2'], y=s * 11.6)); Tp = tree(pl)
        for h in holes: addp(p, Lz([h[0], h[3], h[2], h[1]], 14.25, s, E, .13))
        addp(p, Lz([(204, 268), (205, 284), (212, 290), (700, 260), (812, 252)], 14.2, s, E, .2))
    return J('Truss', [q for q in p if q])
def build_star():
    A, K, E = M['gld'], M['blk'], M['gldh']; p = []; Y = 18.9; ST = [(541.5, 282), (568, 293.6), (585, 278), (598.6, 305), (622, 312.6), (610.6, 335), (619, 366), (593, 366), (579, 393), (564, 370), (537.5, 374), (548, 345), (524.5, 323), (547, 312)]; cu, cv = 577.4, 332
    for s in (1, -1):
        b = cq(ST, Y, 1.5, .5, A, r=0, y=s * (Y - 1.5)); p.append(disc(577, 334, Y - 1.2, 9, 7, s, K)); p.append(b); p += [q for q in [Lz([(cu + (u - cu) * .93, cv + (v - cv) * .93) for u, v in ST + ST[:1]], Y, s, E, .22)] if q]
        rng = lambda k: [(cu - .4 + 27.4 * k * math.cos(t), cv + 1.5 + 29.6 * k * math.sin(t)) for t in [2 * math.pi * i / 40 for i in range(40)]]
        p.append(cq(rng(1), Y + 1.0, 1.0, .4, A, y=s * Y)); p.append(cq(rng(.8), Y + 1.25, .8, .15, M['blu'], y=s * (Y + .45))); addp(p, Lz(rng(.8) + rng(.8)[:1], Y + 1.2, s, E, .28), Lz(rng(.985) + rng(.985)[:1], Y + .8, s, E, .2))
        arc = lambda k, a0, a1: [(cu - .4 + 27.4 * k * math.cos(math.radians(a)), cv + 1.5 + 29.6 * k * math.sin(math.radians(a))) for a in [a0 + (a1 - a0) * i / 14 for i in range(15)]]
        for a0, a1 in ((205, 335), (25, 155)):
            p.append(cq(arc(1.1, a0, a1) + arc(.8, a1, a0), Y + 1.7, 1.2, .3, A, r=0, y=s * (Y + .5))); addp(p, Lz(arc(1.06, a0, a1), Y + 1.7, s, E, .16), Lz(arc(.84, a0, a1), Y + 1.7, s, E, .16))
            for q in arc(.95, a0 + 10, a1 - 10): x, z = CAM.at_y(*q, Y + 1.7); p.append(ycm(x, z, .5, s, Y + 1.4, Y + 1.95, E, 5))
        c0 = CAM.at_y(cu, cv + 1, Y + 1.2); P5 = [(577.6, 308), (582.6, 323), (596, 321), (585.6, 334.6), (592.4, 350), (578.6, 341), (566.6, 352), (569, 337), (556, 327.6), (570.6, 324.6)]; W = [CAM.at_y(u, v, Y + 1.2) for u, v in P5]                    # faceted five-point star
        me = bmesh.new(); top = me.verts.new((c0[0], s * (Y + 3.0), c0[1])); rv = [me.verts.new((x, s * (Y + 1.25), z)) for x, z in W]; lo = [me.verts.new((x, s * (Y + .4), z)) for x, z in W]
        for i in range(10): j = (i + 1) % 10; me.faces.new((top, rv[i], rv[j])); me.faces.new((rv[i], lo[i], lo[j], rv[j]))
        me.faces.new(lo); bmesh.ops.recalc_face_normals(me, faces=me.faces); d = bpy.data.meshes.new('st5'); me.to_mesh(d); me.free(); o = bpy.data.objects.new('st5', d); bpy.context.collection.objects.link(o); o.data.materials.append(M['gldh']); p.append(o)
        import random; R = random.Random(5)
        for i in range(0, 14, 2):                                                          # stippled points
            t = ST[i]; a, c = ST[i - 1], ST[(i + 1) % 14]
            for k in range(90):
                w = sorted((R.random(), R.random())); u = t[0] * w[0] + a[0] * (w[1] - w[0]) + c[0] * (1 - w[1]); v = t[1] * w[0] + a[1] * (w[1] - w[0]) + c[1] * (1 - w[1]); u, v = cu + (u - cu) * .9, cv + (v - cv) * .9
                if math.hypot((u - cu) / 28, (v - cv - 1.5) / 30) > 1.02: x, z = CAM.at_y(u, v, Y); p.append(ycm(x, z, (.2 + .14 * R.random()), s, Y - .3, Y + .2, E if k % 2 else A, 5))
    return J('Star', [q for q in p if q])
def hexs(a, e=2.3):                                                                        # hexagon with flat sides, blunt corners
    P = []; h = a * math.tan(math.pi / 6) - e
    for i in range(6):
        t = math.pi / 3 * i; c, s_ = math.cos(t), math.sin(t)
        for k in (-h, h): P.append((a * c - k * s_, ZC + a * s_ + k * c))
    return P
def build_cyl():
    S, D, K, E = M['stl'], M['dk'], M['blk'], M['edg2']; p = []; b = rloft([(XF, hexs(AP - 1.0)), (XF - 1.0, hexs(AP)), (XB + 1.4, hexs(AP)), (XB, hexs(AP - 1.6)), (XB - 6.5, hexs(AP - 7))], S); fd = xprism(hexs(AP - 1.6), XF + .5, XF - .4, K)
    for i in range(6):
        a = math.radians(60 * i + 30); y, z = 18.2 * math.cos(a), ZC + 18.2 * math.sin(a); cut(b, sol(y, z, XF + 4, XF - 40, 5.3, K, 36)); cut(fd, sol(y, z, XF + 4, XF - 4, 5.3, K, 36)); p.append(lx(y, z, [(XF - 38, .3), (XF - 38, 5.4), (XF - 41, 5.4), (XF - 41, .3)], K, 24))
        R_m = Matrix.Translation((0, 0, ZC)) @ Matrix.Rotation(a, 4, 'X')
        for x in (XF - 11, XB + 8): q = yprism([(x + 2.2, -3.6), (x + 2.2, 3.6), (x - 2.2, 3.6), (x - 2.2, -3.6)], AP + .8, AP + 9, K); q.data.transform(R_m); cut(b, q)
    p += [bevel(b, .3, 1), fd]; p.append(lx(0, ZC, [(XF + 3, .3), (XF + 3, 7), (XF + 2.4, 7.6), (XF - 2, 7.6), (XF - 2, .3)], D, 40)); p.append(lx(0, ZC, [(XB - 6, .3), (XB - 6, 14), (XB - 8, 14), (XB - 8, .3)], D, 40))
    return J('Cylinder', p)
def build_frame():
    S, B, K, G, E, D = M['stl'], M['blu'], M['blk'], M['gun'], M['edg2'], M['dk']; p = []; Y = 12.6
    st = cq([(960, 139), (1126, 136), (1137, 139), (1146, 152), (1146, 186), (1124, 186), (1116, 182.6), (1005, 187.4), (960, 189)], Y, Y, 2.6, S, r=1); rr = cq([(1122, 184), (1146, 184), (1145, 214), (1157, 243), (1187, 229), (1220, 257), (1222, 269), (1196, 271), (1190, 302), (1176, 336), (1152, 360), (1108, 366), (1119, 350), (1123, 330)], Y, Y, 1.6, S, r=1); lb = cq([(935, 380), (1112, 358), (1122, 352), (1126, 364), (1040, 378), (935, 394)], Y, Y, 1.0, S, r=1)
    p += [st, rr, lb]; T = tree(joincopy(p)); p.append(xprism(hs([(9.5, 38.4), (9.5, 36.2)]), XF + 4, XB + 2, K)); p.append(xprism(hs([(6, 53.4), (6.8, 52.4), (6.8, 48)]), -240, -306, S))
    p.append(lx(0, ZC, [(XB - 4, .3), (XB - 4, 13), (XB - 14, 13), (XB - 14, .3)], S, 64))
    # blue lower frame and guard
    lf = cq([(985, 380), (1040, 373.6), (1150, 359), (1176, 337), (1190, 304), (1197, 270), (1222, 268), (1222, 276), (1207, 330), (1182, 362), (1146, 402), (1134, 450), (1118, 480), (1110, 430), (1092, 400), (1040, 409), (1000, 420), (984, 447)], 11.6, 11.6, 1.6, B, r=1); p.append(lf); Tf = tree(lf)
    OUT = cr([(985, 440), (962, 478), (956, 492), (990, 506), (1030, 519), (1062, 524), (1094, 515), (1120, 482), (1133, 452), (1140, 410), (1090, 396), (1030, 404)], 1); g = cq(OUT, 7.6, 7.6, 2.0, B, r=1); H = cr([(988, 447), (1003, 422), (1040, 412), (1090, 403), (1110, 409), (1120, 430), (1121, 456), (1110, 483), (1090, 503), (1062, 512), (1030, 507), (1002, 492), (990, 472)], 1); both(g, H, 7.6, B); p.append(bevel(g, .5, 1)); Tg = tree(g)
    for s in (1, -1):
        bs = cq([(1156, 244), (1166, 247.4), (1180, 246), (1191, 251), (1196, 262), (1190, 301), (1176, 335), (1153, 359), (1112, 365), (1121, 346), (1150, 334), (1157, 318)], Y + 2.0, 1.8, .7, S, r=1, y=s * (Y + .4)); p.append(bs); To = tree(bs)
        p.append(disc(1180, 270, Y + 2.4, 5.7, 1, s, K)); p.append(disc(1180, 270, Y + 3.0, 5.2, 1.6, s, S)); p += strip([(1180, 255.6), (1180, 284.6)], 1.3, Y + 3.1, s, K, d=.3) + strip([(1170, 270.6), (1190, 269.4)], 1.3, Y + 3.1, s, K, d=.3); addp(p, Lz([(1181.2, 256), (1181.2, 284)], Y + 3.05, s, E, .1), Lz([(1170, 272), (1190, 270.8)], Y + 3.05, s, E, .1))
        KN = [(1155, 283), (1160, 286), (1179, 287), (1180.6, 292), (1172, 315), (1160, 321.6), (1152, 322)]; p.append(cq(KN, Y + 3.4, 1.6, .6, G, r=.8, y=s * (Y + 1.8))); p += hatch(KN, Y + 3.45, s, D, 2.4, 40, .22) + hatch(KN, Y + 3.45, s, D, 2.4, -40, .22); addp(p, Lz([(1155, 283), (1160, 286), (1179, 287)], Y + 3.4, s, E, .24))
        p.append(cq(cr([(1132, 336), (1139, 329), (1157, 326), (1165, 332), (1163, 340), (1147, 346), (1136, 344)], 1), Y + 5.0, 2.4, 1.2, G, r=1, y=s * (Y + 2.6)))
        p.append(disc(1197, 304, 11.9, 2.4, 1, s, K)); LED.append(disc(1197, 304, 12.1, 1.7, 1, s, M['red'])); p.append(cq([(1112, 379.6), (1124, 378), (1124, 386.6), (1112, 388)], 11.75, .8, .1, K, y=s * 11)); led([(1114, 380.8), (1122.4, 379.6), (1122.4, 385.4), (1114, 386.6)], 12.0, s, M['red'])
        addp(p, lnC(T, [(1005, 163.6), (1144, 153.4)], s, E, .22, .06, 4), lnC(T, [(1008, 186), (1116, 181.6), (1124, 186)], s, E, .2, .05, 4), lnC(T, [(1145.4, 156), (1144.6, 210)], s, E, .2, .05, 4), lnC(To, [(1157, 245), (1166, 249), (1180, 247.6), (1190, 252), (1194.6, 262)], s, E, .22, .06, 3), lnC(T, [(1160, 243), (1187, 230.4), (1219, 257)], s, E, .22, .06, 3), lnC(T, [(1040, 372.6), (1110, 363)], s, E, .3, .06, 3), lnC(Tg, [(1006, 499), (1030, 510), (1062, 515), (1092, 506), (1112, 487), (1122, 462)], s, M['blu2'], .3, .07, 3), lnC(Tf, [(1197, 272), (1189, 305), (1176, 338), (1151, 361), (1040, 376)], s, K, .3, .02, 4))
    # rear sight
    p.append(cq([(1066, 122), (1080, 122), (1080, 138), (1066, 138)], 4.6, 4.6, .6, G)); p.append(cq([(1080, 128), (1102, 127), (1102, 138), (1080, 138)], 4.0, 4.0, .4, D)); hd = cq([(1100, 124), (1128, 121.6), (1135, 126), (1136, 138), (1100, 138)], 5.2, 5.2, .7, G, r=1); cut(hd, xprism([(-1.2, 60), (1.2, 60), (1.2, 52.4), (-1.2, 52.4)], -280, -330, K)); p.append(hd)
    for s in (1, -1): p += bl(1113, 134, 5.3, s, 1.7, .6, S)
    return J('Frame', [q for q in p if q])
def build_crane():
    S, G, K, D = M['stl'], M['gun'], M['blk'], M['dk']; p = [cq([(900, 236), (962, 232), (985, 300), (984, 446), (914, 450), (900, 380)], 8.6, 8.6, .5, K)]
    p.append(lx(0, 0, [(-221, .4), (-221, 12.8), (-228, 12.8), (-229, 11.6), (XF + 1.2, 11.6), (XF + 1.2, .4)], S, 64)); p.append(lx(0, ZC, [(-229.5, .4), (-229.5, 12.4), (-230.3, 13.2), (XF + 1.4, 13.2), (XF + 1.4, .4)], D, 64)); p.append(cq([(920, 350), (948, 338), (950, 376), (936, 388), (922, 396)], 12.4, 12.4, 1.2, S, r=1)); p.append(cq([(920, 408), (962, 400), (962, 408), (920, 416)], 9.4, 9.4, .5, G))
    for s in (1, -1):
        KU = [(930, 233.6), (955, 231), (957, 246), (932, 249.4)]; p.append(cq(KU, 11.6, 5, .6, G, y=s * 6.6)); p += hatch(KU, 11.65, s, S, 2.2, 45, .16) + hatch(KU, 11.65, s, S, 2.2, -45, .16)
        xw = Xn(912, 322, 16); w = lx(s * 9.6, .8, [(xw + 1, .3), (xw + 1, 8.2), (xw, 9.0), (xw - .6, 9.6), (xw - 6.4, 9.6), (xw - 7, 9.0), (xw - 7, .3)], G, 48); p.append(w)
        for i in range(44):
            t = 2 * math.pi * i / 44; q = lambda x, dt: (x, s * 9.6 + 9.65 * math.cos(t + dt), .8 + 9.65 * math.sin(t + dt)); p += [bar(q(xw - .8, 0), q(xw - 6.2, .3), .24, S, 5), bar(q(xw - .8, .3), q(xw - 6.2, 0), .24, S, 5)]
    return J('Crane', p)
def build_grip():
    R_, K, E, S, B, V = M['rub'], M['blk'], M['edg2'], M['stl'], M['blu'], M['slv']; p = []
    st = [(264, 1214, 1227, 7), (272, 1210, 1230, 8.4), (290, 1210, 1230, 9.6), (312, 1203, 1230, 10.8), (340, 1186, 1238, 12.4), (370, 1162, 1250, 14), (398, 1144, 1263, 15.4), (420, 1136, 1273, 16.4), (445, 1130, 1277, 16.8), (468, 1126, 1278, 16.8), (486, 1130, 1280, 16.6), (508, 1137, 1282, 16.2), (530, 1141, 1285, 15.8), (552, 1149, 1287, 15.6), (574, 1152, 1288, 15.4), (598, 1149, 1289, 15.4), (618, 1150, 1289, 15.4), (632, 1153, 1280, 15.2), (642, 1160, 1262, 15), (650, 1172, 1238, 14.8), (657, 1186, 1218, 14.4)]
    st = fitw(st, .56); N = 90; vs = [st[0][0] + (st[-1][0] - st[0][0]) * k / N for k in range(N + 1)]
    def cu(v, c):
        k = max(0, min(len(st) - 2, sum(q[0] <= v for q in st) - 1)); a, b = st[k], st[k + 1]; t = (v - a[0]) / (b[0] - a[0]); m = lambda n: (st[min(n + 1, len(st) - 1)][c] - st[max(n - 1, 0)][c]) / (st[min(n + 1, len(st) - 1)][0] - st[max(n - 1, 0)][0]); d = b[0] - a[0]; h1 = 2 * t ** 3 - 3 * t * t + 1; return h1 * a[c] + (t ** 3 - 2 * t * t + t) * d * m(k) + (1 - h1) * b[c] + (t ** 3 - t * t) * d * m(k + 1)
    g = vloft([(v, cu(v, 1), cu(v, 2), cu(v, 3)) for v in vs], R_, e=.56); p.append(g); T = tree(g)
    PX = cr([(1234, 377), (1242, 377), (1256, 396), (1272, 424), (1278, 460), (1282, 520), (1285, 586), (1280, 602), (1226, 634), (1215, 630), (1211, 616), (1214, 580), (1207, 550), (1197, 520), (1192, 482), (1175, 459), (1176, 450), (1212, 408)], 1)
    BD = cr([(1231, 463), (1239, 454.6), (1246, 457), (1252, 451), (1259, 449), (1265, 455), (1272, 472), (1275, 496), (1270, 522), (1262, 539), (1251, 550), (1240, 543), (1230, 529), (1224, 505), (1225, 480)], 1)
    for s in (1, -1):
        addp(p, lnC(T, PX + PX[:1], s, K, .75, .02, 3), lnC(T, [(1230 + (u - 1230) * 1.03, 505 + (v - 505) * 1.015) for u, v in PX + PX[:1]], s, M['rub2'], .26, .08, 3)); p.append(studs(T, PX, s, M['rub2'], 5.2, 5.0))
        hs_ = [hit(T, u, v)[0] for u, v in ((1235, 480), (1262, 480), (1250, 530), (1250, 460))]; yb = max([h.y for h in hs_ if h is not None] or [16])
        p.append(cq(BD, yb + 1.5, 1.8, .6, V, r=0, y=s * (yb - .3))); cb = (1249.5, 500); sc = lambda k: [(cb[0] + (u - cb[0]) * k, cb[1] + (v - cb[1]) * k) for u, v in BD + BD[:1]]; addp(p, Lz(sc(.9), yb + 1.5, s, M['slvh'], .22), Lz(sc(.62), yb + 1.5, s, M['slvh'], .18))
        for k in (-1, 1):                                                                 # raised name ribbons above and below the seal
            rb = [(1229 + 42 * i / 10, 500 + 24.5 * k - 4.5 * math.sin(math.pi * i / 10) + (.5 if k < 0 else 1.5) * (1 - i / 10)) for i in range(11)]; rb = [q for q in rb if inside(BD, *q)]
            if len(rb) > 3:
                p.append(cq([(u, v - 5) for u, v in rb] + [(u, v + 5) for u, v in rb[::-1]], yb + 2.1, .9, .25, M['slvh'], r=0, y=s * (yb + 1.2)))
                for q in rb[1:-1]: x, z = CAM.at_y(q[0], q[1], yb + 2.1); p.append(bar((x, s * (yb + 2.05), z - .95), (x, s * (yb + 2.05), z + .95), .2, M['slvd'], 5))
        el = lambda a, b: [(cb[0] + 1 + a * math.cos(t), cb[1] - 2 + b * math.sin(t)) for t in [2 * math.pi * i / 28 for i in range(28)]]; p.append(cq(el(9, 13), yb + 2.2, .8, .3, V, y=s * (yb + 1.4))); addp(p, Lz(el(7, 10.4) + el(7, 10.4)[:1], yb + 2.2, s, M['slvd'], .24)); p.append(cq([(cb[0] + 1 + (6 if i % 2 == 0 else 2.6) * .8 * math.sin(math.pi * i / 5), cb[1] - 2 - (6 if i % 2 == 0 else 2.6) * 1.25 * math.cos(math.pi * i / 5)) for i in range(10)], yb + 2.6, .5, .1, M['slvh'], y=s * (yb + 2.1)))
        for k in (-1, 1): p += [q for q in (Lz([(1230 + 1 * abs(k), 500 + 24 * k + 2), (1240, 494 + 26 * k), (1258, 492 + 26 * k), (1270, 495 + 24 * k)], yb + 1.55, s, M['slvh'], .3), Lz([(1231, 504 + 24 * k + 2), (1240, 498 + 26 * k), (1258, 496 + 26 * k), (1269, 499 + 24 * k)], yb + 1.5, s, M['slvd'], .2)) if q]
        for i in range(44): t = 2 * math.pi * i / 44; w_ = CAM.at_y(cb[0] + 17.6 * math.cos(t) * (1 - .12 * max(0, math.sin(t))), cb[1] + 41 * math.sin(t), yb); p.append(ycm(w_[0], w_[1], .42, s, yb + 1.1, yb + 1.75, M['slvh'], 6)) if inside(BD, cb[0] + 19 * math.cos(t), cb[1] + 43 * math.sin(t)) else None
        for i in range(9): t = -1.9 + i * .47; p += [q for q in [Lz([(cb[0] + 1 + 10.5 * math.cos(t), cb[1] - 2 + 14.6 * math.sin(t)), (cb[0] + 1 + 14.6 * math.cos(t), cb[1] - 2 + 19 * math.sin(t))], yb + 1.5, s, M['slvd'], .16)] if q]
    up = cq([(1172, 674), (1190, 655), (1288, 608), (1292, 616), (1266, 652), (1184, 684)], 14.6, 14.6, 1.4, B, r=1); tapr(up, 14.6, ramp(1176, 1236, .5)); p.append(up)
    bs = cq([(1174, 684), (1190, 680), (1262, 651), (1284, 616), (1290, 601), (1297, 604), (1299, 630), (1303, 660), (1220, 705), (1203, 706), (1174, 693)], 16, 16, 2.2, S, r=1); tapr(bs, 16, ramp(1176, 1236, .48)); p.append(bs); Tb = tree(bs)
    for s in (1, -1): addp(p, lnC(Tb, [(1178, 685), (1192, 681), (1262, 653), (1284, 618), (1291, 603)], s, E, .17, .05, 3), lnC(Tb, [(1204, 703), (1220, 702), (1300, 659)], s, E, .2, .05, 4)); p.append(disc(1294, 640, 16.2, 3.6, 1, s, K)); p += bl(1294, 640, 16.2, s, 3.0, .8, S)
    return J('Grip', [q for q in p if q])
def build_hammer():
    S, A = M['stl'], M['tan']; p = [cq([(1146, 160), (1158, 164), (1167, 180), (1172, 196), (1163, 199), (1176, 229), (1160, 243), (1146, 216)], 6.6, 6.6, .9, S, r=1), cq([(1160, 199), (1168, 196), (1178, 192.6), (1183, 199), (1187, 200), (1196, 189), (1223, 187), (1225, 192), (1188, 219), (1184, 229), (1174, 229)], 3.6, 3.6, .6, A, r=.6), cq([(1146, 153), (1156, 155), (1166, 163), (1172, 177), (1168, 178), (1158, 166), (1146, 162)], 3.0, 3.0, .5, S, r=1)]
    for s in (1, -1): p += bl(1155, 181, 6.7, s, 1.9, .7, M['gun']) + bl(1176, 214, 3.7, s, 1.5, .6, M['gun'])
    for i in range(7): x, z = CAM.at_y(1199 + 3.6 * i, 188.6 - .22 * i, 3.6); p.append(bar((x, -3.4, z), (x, 3.4, z), .45, M['dk'], 6))
    return J('Hammer', p)
def tryf(f, n):
    try: return f()
    except Exception:
        import traceback; e = traceback.format_exc().strip().split('\n'); print('BAD', n, [q.strip() for q in e if '<string>' in q][-3:], e[-1]); return cq([(700, 300), (710, 300), (710, 310), (700, 310)], 3, 3, .5, M['dk'])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('hlx_' + n, a, b, **{**dict(metal=.3, rough=.46, wear='#b9b7b0', edge=.9, scratch=.4, dirt=.5, patch=.2, pits=.1, rust=.0), **k}, seed=sd)
    for n, a, b, k in (('blu', '#0c1f36', '#0a1a2e', dict(metal=.1, rough=.44, wear='#6f7f95', edge=.5, scratch=.06, patch=.0, pits=.0, dirt=.25)), ('blu2', '#2c4460', '#263c56', dict(metal=.1, rough=.45, edge=.2, scratch=.1)), ('stl', '#7f7c75', '#74716b', dict(metal=.75, rough=.3, wear='#c9c6bf', edge=.8, scratch=.35)), ('gun', '#4b4a47', '#42413f', dict(metal=.6, rough=.42, wear='#a5a29b')), ('tru', '#67645d', '#5c5953', dict(metal=.55, rough=.46, wear='#aaa79e')), ('tru2', '#33332f', '#2b2b28', dict(metal=.4, rough=.6, edge=.2)), ('dk', '#2a2a2b', '#232324', dict(metal=.5, rough=.46, wear='#7a7a7a', edge=.5)), ('blk', '#0d0e11', '#0b0c0e', dict(metal=.2, rough=.6, wear='#2a2a2d', edge=.15)), ('edg', '#a9b3c0', '#98a3b1', dict(metal=.2, rough=.42, edge=.3)), ('edg2', '#c6c3ba', '#b5b2a9', dict(metal=.65, rough=.32, edge=.2)), ('gld', '#c99f4a', '#b58c3c', dict(metal=.85, rough=.34, wear='#efd48f', edge=.9, dirt=.6)), ('gldh', '#dcb964', '#cba553', dict(metal=.85, rough=.28, wear='#f6e2ab', edge=.5, dirt=.2)), ('slv', '#a6a7a9', '#97989a', dict(metal=.8, rough=.36, wear='#dcdcdc', edge=.8)), ('slvh', '#c5c6c8', '#b4b5b7', dict(metal=.8, rough=.3, edge=.2, dirt=.2)), ('slvd', '#37383a', '#2f3032', dict(metal=.7, rough=.45, edge=.1)), ('tan', '#9c8a66', '#8a7958', dict(metal=.6, rough=.4, wear='#d8c9a4')), ('rub', '#171615', '#131211', dict(metal=0, rough=.66, wear='#4a4845', edge=.35, scratch=.15)), ('rub2', '#2e2d2a', '#272624', dict(metal=0, rough=.6, edge=.2)), ('wht', '#c9ced4', '#bcc2c9', dict(metal=0, rough=.6, edge=.2))): M[n] = W_(n, a, b, 98920 + len(n) * 31 + sum(map(ord, n)), **k)
    energy('cya', '#18c8f0', 1.2); energy('red', '#f01824', 1.2); M['pin'] = M['dk']; M['chp'] = M['edg2']; O = {}; LED.clear()
    for n, f in (('Cover', build_cover), ('Body', build_body), ('Truss', build_truss), ('Star', build_star), ('Cylinder', build_cyl), ('Frame', build_frame), ('Crane', build_crane), ('Grip', build_grip), ('Hammer', build_hammer)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    c = CAM.at_y(1186, 246, 5); LED.append(ycm(c[0], c[1], 6.6, 1, -5, 5, M['cya'], 40)); c = CAM.at_y(1183, 194, 1); LED.append(cq([(1172, 186), (1192, 186), (1190, 200), (1176, 200)], 1.6, 1.6, .2, M['cya']))
    O['PlasmaLeds'] = J('PlasmaLeds', list(LED)); O['PlasmaLeds'].name = 'PlasmaLeds'
    O['Trigger'] = J('Trigger', [cq(cr([(1049, 404), (1056, 418), (1062, 436), (1062, 460), (1058, 480), (1049, 499), (1053, 503), (1062, 503), (1076, 486), (1082, 464), (1084, 440), (1086, 402)], 1), 4.0, 4.0, 1.0, M['gun'], r=.6)]); O['Trigger'].name = 'Trigger'
    for n, k in (('OpticGlass', GL), ('Glow', GP)):
        if k: O[n] = join(n, list(k)); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(xat(px, py, y), 1), round(zp(px, py, y), 1)); pr('GRIP', 1160, 520); pr('TRIG', 1062, 450); pr('FORE', 830, 505); pr('SIGHT', 1134, 122); tri_report(O)
    return finish(O, 'HAND OF THE LAW', {}, {'Trigger': P3(*R_(1070, 404, 0)), 'Hammer': P3(*R_(1160, 236, 0)), 'Cylinder': P3(*R_(*CAM.proj(XF - 30, 0, ZC), 0))})
_nrm0 = normals
def normals(o, *a, **k): n = o.name.split('.')[0]; return _nrm0(o, 40) if n in ('Grip', 'Crane') else _nrm0(o, 16) if n == 'Body' else _nrm0(o, 28) if n in ('Cover', 'Body', 'Cylinder', 'Frame') else _nrm0(o, *a, **k)
