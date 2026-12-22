_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'refcam', 'hrn_vp.py'), encoding='utf8').read().split('if __name__')[0]); BV_ = PY0
for _k in ('photo_kit', 'cast_kit', 'mould_kit'): exec(open(os.path.join(_d, _k + '.py'), encoding='utf8').read())
def sm(P_, y, d=5): return ro(RP(P_, y), d, 3)
def ann(x0, x1, r0, r1, m, z=0.0, n=44, e=.8): return xtube('an', [(U(x0), r0), (U(x0), r1 - e), (U(x0 - e), r1), (U(x1 + e), r1), (U(x1), r1 - e), (U(x1), r0), (U(x0), r0)], 0, Vz(z), m, n)
def drum(x0, x1, r, m, z=0.0, n=44, e=.8): return xtube('dr', [(U(x0), 0), (U(x0), r - e), (U(x0 - e), r), (U(x1 + e), r), (U(x1), r - e), (U(x1), 0)], 0, Vz(z), m, n)
def at3(x, y, z): return Vector((X(U(x)), y, Z(Vz(z))))
def scr(px, py, y, s, r=2.6, m=None):
    q = R_(px, py, y); m = m or M['st2']; return [yc(q[0], q[1], r, s, y - .8, y + .7, m, 16), yc(q[0], q[1], r * .42, s, y + .2, y + .95, M['blk'], 6)]
def _mesh(nm, V, F, m):
    me = bpy.data.meshes.new(nm); me.from_pydata(V, [], F); o = bpy.data.objects.new(nm, me); bpy.context.collection.objects.link(o)
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); return mat(o, m)
def octo(x0, x1, ry0, rz0, ry1, rz1, m, z=0.0, k=.41):              # octagon prism along the bore (separate half-width / half-height, chamfer fraction k)
    V = []
    for x, ry, rz in ((x0, ry0, rz0), (x1, ry1, rz1)):
        c = k * min(ry, rz); V += [tuple(at3(x, a, z + b)) for a, b in ((ry, rz - c), (ry - c, rz), (-ry + c, rz), (-ry, rz - c), (-ry, -rz + c), (-ry + c, -rz), (ry - c, -rz), (ry, -rz + c))]
    F = [tuple(range(8))[::-1], tuple(range(8, 16))] + [(i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i) for i in range(8)]
    return _mesh('oc', V, F, m)
def loft8(st, m, z=0.0, k=.41):                                      # chain of octagon stations [(x, ry, rz)] -> one closed shell
    V = []; n = len(st)
    for x, ry, rz in st:
        c = k * min(ry, rz); V += [tuple(at3(x, a, z + b)) for a, b in ((ry, rz - c), (ry - c, rz), (-ry + c, rz), (-ry, rz - c), (-ry, -rz + c), (-ry + c, -rz), (ry - c, -rz), (ry, -rz + c))]
    F = [tuple(range(8))[::-1], tuple(range(8 * (n - 1), 8 * n))] + [(8 * s + i, 8 * s + (i + 1) % 8, 8 * (s + 1) + (i + 1) % 8, 8 * (s + 1) + i) for s in range(n - 1) for i in range(8)]
    return _mesh('l8', V, F, m)
def yprism(Q, y0, y1, m):
    V = [tuple(at3(x, y, z)) for y in (y0, y1) for x, z in Q]; n = len(Q)
    return _mesh('yp', V, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m)

_pc = CAM.proj(-150, 0, 0); _p1 = CAM.proj(-150, 10, 0); _yd = ((_p1[0] - _pc[0]) / 10, (_p1[1] - _pc[1]) / 10); _yn = math.hypot(*_yd); _yd = (_yd[0] / _yn, _yd[1] / _yn)
def sil(P_, hw, kd=2.5):
    Q = [(p[0], p[1]) for p in P_]; n = len(Q); A2 = sum(Q[i][0] * Q[(i + 1) % n][1] - Q[(i + 1) % n][0] * Q[i][1] for i in range(n)); o_ = 1 if A2 > 0 else -1; out = []
    for i, p in enumerate(P_):
        a, b = Q[i - 1], Q[(i + 1) % n]; tx, ty = b[0] - a[0], b[1] - a[1]; L = math.hypot(tx, ty) or 1
        nx, ny = (ty / L) * o_, (-tx / L) * o_                                   # outward normal (image px, y down)
        sdot = max(-1.0, min(1.0, (nx * _yd[0] + ny * _yd[1]) * kd)); d = hw * sdot
        x, z = CAM.at_y(p[0], p[1], d); u, v = CAM.proj(x, hw, z)[:2]; out.append((u, v) + tuple(p[2:]))
    return out
def holeQ(P_, hw, kd=2.5):                                              # through-hole outline in mm: the visible opening is near-left edge + far-right edge
    Q = [(p[0], p[1]) for p in P_]; n = len(Q); A2 = sum(Q[i][0] * Q[(i + 1) % n][1] - Q[(i + 1) % n][0] * Q[i][1] for i in range(n)); o_ = 1 if A2 > 0 else -1; out = []
    for i, p in enumerate(Q):
        a, b = Q[i - 1], Q[(i + 1) % n]; tx, ty = b[0] - a[0], b[1] - a[1]; L = math.hypot(tx, ty) or 1
        nx, ny = (ty / L) * o_, (-tx / L) * o_; d = -hw * max(-1.0, min(1.0, (nx * _yd[0] + ny * _yd[1]) * kd)); out.append(CAM.at_y(p[0], p[1], d))
    return out
def cS(P_, ty, hw, *a, **k): return cR(sil(P_, ty, k.pop('kd', 2.5)), ty, hw, *a, **k)
def Qy(P_, y=0.0): return [CAM.at_y(a, b, y) for a, b in P_]
def zc_(px, py): return CAM.at_y(px, py, 0)[1]

def sloft(st, m, z=0.0, n=32, p=2.6):                                # rounded (superellipse) stations [(x, ry, rz)] -> smooth closed shell; p 2 = oval, higher = squarer
    V = []; S_ = len(st)
    for x, ry, rz in st:
        for i in range(n):
            t = 2 * math.pi * i / n; c, s_ = math.cos(t), math.sin(t)
            V.append(tuple(at3(x, ry * math.copysign(abs(c) ** (2 / p), c), z + rz * math.copysign(abs(s_) ** (2 / p), s_))))
    F = [tuple(range(n))[::-1], tuple(range(n * (S_ - 1), n * S_))] + [(n * s + i, n * s + (i + 1) % n, n * (s + 1) + (i + 1) % n, n * (s + 1) + i) for s in range(S_ - 1) for i in range(n)]
    o = _mesh('sl', V, F, m)
    for f in o.data.polygons: f.use_smooth = len(f.vertices) == 4
    return o
from mathutils.bvhtree import BVHTree
import numpy as _np
def ax_(px): return 432 - (px - 53) * .0876                                  # photo row of the bore axis at column px
def xb(px, y=0.0): return xat(px, ax_(px), y)
def zp(px, py, y=0.0): return CAM.at_y(px, py, y)[1]
_B = _np.array([CAM.X, CAM.Y, CAM.Z]); _CP = -_B @ CAM.T
def tree(o): return BVHTree.FromPolygons([v.co for v in o.data.vertices], [p.vertices for p in o.data.polygons])
def hit(T, px, py):                                                         # photo pixel -> point + normal on the real skin (the camera ray itself)
    d = _B @ CAM.ray(px, py); a = at3(*_CP); b = at3(*(_CP + d)); q = T.ray_cast(a, (b - a).normalized())
    return (q[0], q[1]) if q[0] is not None else (None, None)
def mir(p, s): return Vector((p.x, p.y * s, p.z))
def lnC(T, path, s, m, r=.35, h=.05, step=9):
    L = []
    for a, b in zip(path, path[1:]):
        n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / step))
        for k in range(n): L.append((a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n))
    L.append(path[-1]); Q = [hit(T, *p) for p in L]; Q = [mir(q + n * h, s) for q, n in Q if q is not None]
    return strk(Q, r, m) if len(Q) > 1 else None
def patch(T, poly, s, m, t=.3, sink=.6):                                    # thin plate laid on the skin
    Q = [hit(T, *p) for p in poly]; Q = [q for q in Q if q[0] is not None]
    if len(Q) < 3: return None
    n = sum((q[1] for q in Q), Vector()).normalized(); A = [mir(q + n * t, s) for q, _ in Q]; B = [mir(q - n * sink, s) for q, _ in Q]; k = len(Q)
    return _mesh('pt', [tuple(v) for v in A + B], [tuple(range(k)), tuple(range(k, 2 * k))[::-1]] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)], m)
def strip(T, c, w, s, m, t=.3, sink=.6, ends=1):                            # ribbon following a centre line on the skin, w = photo px width
    o = []
    N = len(c); L, Rr = [], []
    for i, p in enumerate(c):
        a, b = c[max(i - 1, 0)], c[min(i + 1, N - 1)]; tx, ty = b[0] - a[0], b[1] - a[1]; l = math.hypot(tx, ty) or 1
        L.append((p[0] - ty / l * w / 2, p[1] + tx / l * w / 2)); Rr.append((p[0] + ty / l * w / 2, p[1] - tx / l * w / 2))
    for i in range(N - 1): o.append(patch(T, [L[i], L[i + 1], Rr[i + 1], Rr[i]], s, m, t, sink))
    return o
def lathe3(P0, P1, prof, m, n=32):
    ax = (P1 - P0); u = ax.normalized().orthogonal().normalized(); w = ax.normalized().cross(u); V = []; k = len(prof)
    for t, r in prof: V += [tuple(P0 + ax * t + (u * math.cos(2 * math.pi * i / n) + w * math.sin(2 * math.pi * i / n)) * r) for i in range(n)]
    return _mesh('l3', V, [tuple(range(n))[::-1], tuple(range(n * (k - 1), n * k))] + [(n * s + i, n * s + (i + 1) % n, n * (s + 1) + (i + 1) % n, n * (s + 1) + i) for s in range(k - 1) for i in range(n)], m)
def stud(T, px, py, s, r, m, m2=None, h=.7, n=18):                          # screw / rivet seated on the skin normal
    q, nn = hit(T, px, py)
    if q is None: return []
    a, b = mir(q - nn * 1.2, s), mir(q + nn * h, s); o = [lathe3(a, b, [(0, r), (.75, r), (1, r * .82)], m, n)]
    if m2: o.append(lathe3(mir(q, s), mir(q + nn * (h + .15), s), [(0, r * .42), (1, r * .42)], m2, 6))
    return o
def hexC(T, cx, cy, r, s, m, e, t=1.7):                                     # raised pointy-top hexagon pad with bevelled sides and a lit upper edge
    q, n = hit(T, cx, cy)
    if q is None: return []
    q2, _ = hit(T, cx, cy - 4); up = (q2 - q); up = (up - n * up.dot(n)).normalized(); rt = up.cross(n).normalized(); rm = r / 1.72
    P_ = lambda k, rr, h: q + (rt * math.sin(k * math.pi / 3) + up * math.cos(k * math.pi / 3)) * rr + n * h
    V = [mir(P_(k, rm, -1.6), s) for k in range(6)] + [mir(P_(k, rm, .3), s) for k in range(6)] + [mir(P_(k, rm * .8, t), s) for k in range(6)] + [mir(q + n * (t + .9), s)]
    o = [_mesh('hx', [tuple(v) for v in V], [tuple(range(6))] + [(12 + i, 12 + (i + 1) % 6, 18) for i in range(6)] + [(6 * j + i, 6 * j + (i + 1) % 6, 6 * j + 6 + (i + 1) % 6, 6 * j + 6 + i) for j in (0, 1) for i in range(6)], m)]
    o.append(strk([mir(P_(0, rm * .8, t), s), mir(P_(1, rm * .8, t), s)], .34, e))
    for k in range(6): o.append(strk([mir(P_(k, rm * 1.03, .12), s), mir(P_(k + 1, rm * 1.03, .12), s)], .4, M['blk']))
    return o
def rloft(ST, m):                                                           # ST = [(x or fx(y, z), closed profile [(y, z)])] -> capped loft
    V = []; n = len(ST[0][1])
    for x, P_ in ST: V += [tuple(at3(x(y, z) if callable(x) else x, y, z)) for y, z in P_]
    return _mesh('rl', V, [tuple(range(n))[::-1], tuple(range(n * (len(ST) - 1), n * len(ST)))] + [(n * k + i, n * k + (i + 1) % n, n * (k + 1) + (i + 1) % n, n * (k + 1) + i) for k in range(len(ST) - 1) for i in range(n)], m)
def full(H): return H + [(-y, z) for y, z in H[::-1] if abs(y) > 1e-6]
def tubeP(P_, Q_, f0, f1, m):                                               # hollow hood: outer + inner closed profiles, front / rear faces x = f(z)
    n = len(P_); V = [tuple(at3(f(z), y, z)) for f in (f0, f1) for C in (P_, Q_) for y, z in C]; F = []
    for i in range(n): j = (i + 1) % n; F += [(i, j, 2 * n + j, 2 * n + i), (n + j, n + i, 3 * n + i, 3 * n + j), (j, i, n + i, n + j), (2 * n + i, 2 * n + j, 3 * n + j, 3 * n + i)]
    return _mesh('tp', V, F, m)
def scl(P_, k, zc=0.0): return [(y * k, zc + (z - zc) * k) for y, z in P_]

def cmc(P_, sub):
    out = []
    for i in range(len(P_) - 1):
        a, b, c, d = P_[max(i - 1, 0)], P_[i], P_[i + 1], P_[min(i + 2, len(P_) - 1)]
        for k in range(sub): t = k / sub; out.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in range(len(a))))
    return out + [P_[-1]]
def cloft(ST, m, n=36, pw=2.3):                                             # elliptical stations with their own centres [(x, yc, zc, ry, rz)]
    V = []
    for x, y, z, a, b in ST:
        for i in range(n): t = 2 * math.pi * i / n; c, s_ = math.cos(t), math.sin(t); V.append(tuple(at3(x, y + a * math.copysign(abs(c) ** (2 / pw), c), z + b * math.copysign(abs(s_) ** (2 / pw), s_))))
    return _mesh('cl', V, [tuple(range(n))[::-1], tuple(range(n * (len(ST) - 1), n * len(ST)))] + [(n * k + i, n * k + (i + 1) % n, n * (k + 1) + (i + 1) % n, n * (k + 1) + i) for k in range(len(ST) - 1) for i in range(n)], m)

def fitloft(ST, m, n=40, ribs=None):                                                   # ST = [(front silhouette px, rear silhouette px, half width, power)]: each section is solved so its outline in the photo lands on both points
    V = []
    for F, G_, w, pw in ST:
        F, G_ = _np.array(F, float), _np.array(G_, float); d = (G_ - F) / _np.linalg.norm(G_ - F); a, b = F.copy(), G_.copy()
        for _ in range(12):
            A, B_ = CAM.at_y(*a, 0), CAM.at_y(*b, 0); Q = []
            for i in range(n): t = 2 * math.pi * i / n; c, q = math.cos(t), math.sin(t); k = .5 + .5 * math.copysign(abs(c) ** (2 / pw), c); y = w * math.copysign(abs(q) ** (2 / pw), q); Q.append((A[0] + (B_[0] - A[0]) * k, y, A[1] + (B_[1] - A[1]) * k))
            u = [float((_np.array(CAM.proj(*q)[:2]) - F) @ d) for q in Q]; a -= d * min(u) * .9; b -= d * (max(u) - float((G_ - F) @ d)) * .9
        V += [tuple(at3(*q)) for q in Q]
    if ribs:                                                                # finger ribs sculpted into the front half: rows follow the section, sweep up toward the back, grooves fade out on the flank
        j0, j1, cnt, dep = ribs; Rg = [V[n * j:n * j + n] for j in range(len(ST))]; N = cnt * 6; out = Rg[:j0]
        kk = [.5 + .5 * math.copysign(abs(math.cos(2 * math.pi * i / n)) ** (2 / 3.6), math.cos(2 * math.pi * i / n)) for i in range(n)]; sm_ = lambda e0, e1, v: (lambda q: q * q * (3 - 2 * q))(max(0, min(1, (v - e0) / (e1 - e0))))
        for r_ in range(N + 1):
            u = r_ / N; row = []; win = math.sin(math.pi * u) ** .35 if 0 < u < 1 else 0
            for i in range(n):
                w_ = max(0, min(j1 - j0, u * (j1 - j0) - win * .42 * sm_(.02, .55, kk[i]))) + j0; a_ = min(int(w_), len(ST) - 2); f_ = w_ - a_; q0, q1 = Vector(Rg[a_][i]), Vector(Rg[a_ + 1][i]); P_ = q0.lerp(q1, f_)
                c0 = (Vector(Rg[a_][0]) + Vector(Rg[a_][n // 2])) / 2; c1 = (Vector(Rg[a_ + 1][0]) + Vector(Rg[a_ + 1][n // 2])) / 2; C_ = c0.lerp(c1, f_); g_ = .5 - .5 * math.cos(2 * math.pi * cnt * u); g_ = g_ ** 1.6 * (1 - sm_(.3, .52, kk[i])) * win
                row.append(tuple(P_ + (C_ - P_).normalized() * dep * g_))
            out.append(row)
        out += Rg[j1 + 1:]; V = [q for r_ in out for q in r_]; K = len(out)
        return _mesh('fl', V, [tuple(range(n))[::-1], tuple(range(n * (K - 1), n * K))] + [(n * k + i, n * k + (i + 1) % n, n * (k + 1) + (i + 1) % n, n * (k + 1) + i) for k in range(K - 1) for i in range(n)], m)
    return _mesh('fl', V, [tuple(range(n))[::-1], tuple(range(n * (len(ST) - 1), n * len(ST)))] + [(n * k + i, n * k + (i + 1) % n, n * (k + 1) + (i + 1) % n, n * (k + 1) + i) for k in range(len(ST) - 1) for i in range(n)], m)
def at_px(px, py, y): q = CAM.at_y(px, py, y); return at3(q[0], y, q[1])
def ruled(rows, th, m, s, close=0):                                          # skin through rows of (photo points, depth): folded sheet-metal plate, th mm thick
    A = [[at_px(px, py, y) for px, py in P_] for P_, y in rows]; n = len(A[0]); K = len(A); c = [[Vector((q.x, q.y - th, q.z)) for q in r] for r in A]; V = [mir(q, s) for r in A for q in r] + [mir(q, s) for r in c for q in r]; N = n * K; F = []
    for k in range(K - 1):
        for i in range(n - 1): a = n * k + i; F += [(a, a + 1, a + n + 1, a + n), (N + a, N + a + n, N + a + n + 1, N + a + 1)]
    rim_ = list(range(n)) + [n * k + n - 1 for k in range(1, K)] + [n * (K - 1) + i for i in range(n - 2, -1, -1)] + [n * k for k in range(K - 2, 0, -1)]
    F += [(rim_[i], rim_[(i + 1) % len(rim_)], N + rim_[(i + 1) % len(rim_)], N + rim_[i]) for i in range(len(rim_))]
    return _mesh('ru', [tuple(v) for v in V], F, m)
def hook(A, B_, w, pw, m, n=36, sub=4, y=0):                               # curved limb: outer and inner photo edges give each section, rounded across
    a, b = cmc(A, sub), cmc(B_, sub); V = []; K = len(a)
    for k in range(K):
        q, e = at_px(a[k][0], a[k][1], y), at_px(b[k][0], b[k][1], y); c, h = (q + e) / 2, (q - e) / 2; f = 1 if 0 < k < K - 1 else .86
        for i in range(n):
            t = 2 * math.pi * i / n; C, D_ = math.cos(t), math.sin(t); V.append(tuple(c + h * f * math.copysign(abs(C) ** (2 / pw), C) + Vector((0, w * f * math.copysign(abs(D_) ** (2 / pw), D_), 0))))
    F = [(n * k + i, n * k + (i + 1) % n, n * k + n + (i + 1) % n, n * k + n + i) for k in range(K - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(n * (K - 1) + i for i in range(n))]
    o = _mesh('hk', V, F, m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def bend(p, A, B_, reach, dy, up=1):                                         # fold everything beyond the plane through model points A, B_ (x, z) inwards by dy
    ax, az, bx, bz = X(U(A[0])), Z(Vz(A[1])), X(U(B_[0])), Z(Vz(B_[1])); k = (bz - az) / (bx - ax); no = Vector((-k, 0, 1)).normalized() * up; co = Vector((ax, 0, az))
    for o in p:
        if o is None: continue
        M_ = o.matrix_world.copy(); b_ = bmesh.new(); b_.from_mesh(o.data); b_.transform(M_); d = [(v.co - co).dot(no) for v in b_.verts]
        if d and max(d) > .15:
            if min(d) < -.05: bmesh.ops.bisect_plane(b_, geom=b_.verts[:] + b_.edges[:] + b_.faces[:], plane_co=co, plane_no=no)
            for v in b_.verts:
                t = min(1, max(0, (v.co - co).dot(no) / reach))
                if t > 0: v.co.y -= math.copysign(min(abs(v.co.y) - .5, dy * t) if abs(v.co.y) > .5 else 0, v.co.y)
            b_.transform(M_.inverted()); b_.to_mesh(o.data)
        b_.free()
def inside(P_, x, y):
    c = False
    for (a, b), (d, e) in zip(P_, P_[1:] + P_[:1]):
        if (b > y) != (e > y) and x < (d - a) * (y - b) / (e - b) + a: c = not c
    return c
def dots(P_, y, s, m, step=5.0, r=1.15, h=1.1, T=None):                         # moulded checkering: staggered little pyramids over a photo outline
    V, F = [], []; x0, x1 = min(p[0] for p in P_), max(p[0] for p in P_); y0, y1 = min(p[1] for p in P_), max(p[1] for p in P_); j = 0; v = y0 + 1.5
    while v < y1:
        u = x0 + 1.5 + (step / 2 if j % 2 else 0)
        while u < x1:
            if inside(P_, u, v):
                if T is not None: q = hit(T, u, v)[0]
                else: q = at_px(u, v, y)
                if q is not None:
                    k = len(V); V += [tuple(mir(q + Vector((a, -.15, b)), s)) for a, b in ((r, 0), (0, r), (-r, 0), (0, -r))] + [tuple(mir(q + Vector((0, h, 0)), s))]; F += [(k, k + 1, k + 4), (k + 1, k + 2, k + 4), (k + 2, k + 3, k + 4), (k + 3, k, k + 4), (k + 3, k + 2, k + 1, k)]
            u += step
        v += step * .62; j += 1
    return _mesh('dt', V, F, m) if V else None
def gear(cx, cy, r, y, s, m, mh, asp=.86, nt=8):
    P_ = []
    for k in range(nt):
        for a, q in ((-.30, .76), (-.18, 1), (.18, 1), (.30, .76)): t = (k + a) * 2 * math.pi / nt; P_.append((cx + r * asp * q * math.cos(t), cy + r * q * math.sin(t)))
    H = [(cx + r * asp * .5 * math.cos(t * math.pi / 10), cy + r * .5 * math.sin(t * math.pi / 10)) for t in range(20)]
    return [plt(RP(P_, y), s, y, m, .3), plt(RP(H, y), s, y + .15, mh, .3)]
def pocketed(o, P_, y, d, s, m): q = RP(P_, y); sidecut(o, q, y - d, s); return [plt(q, s, y - d - .1, m, .25), rim(q, s, y, .3)]
def bl(px, py, y, s, r, h=1.0, m=None): q = R_(px, py, y); m = m or M['stl']; return [yc(q[0], q[1], r * 1.3, s, y - 1, y + .25, M['blk'], 24), yc(q[0], q[1], r, s, y - 1, y + h, m, 24), yc(q[0], q[1], r * .55, s, y, y + h + .2, M['dk'], 18), yc(q[0], q[1], r * .32, s, y, y + h + .35, M['blk'], 6)]
def rr(px, py, z0): return zp(px, py, 0) - z0

def build_suppressor():
    S, S2, D, B, E, W = M['sup'], M['sup2'], M['dk'], M['blk'], M['edg'], M['wht']; p = []; x = lambda px: xb(px)
    R1, R2, R3 = 26.6, 26.1, 26.1
    f = xtube('fr', [(U(0), 13), (U(0), 18.2), (U(-1.5), 19.4), (U(x(78)), 19.4), (U(x(78)), 13), (U(0), 13)], 0, BV_, S, 48)
    for a in (.62, 2.2, 3.77, 5.3):                                          # castle notches round the mouth
        d_ = Vector((0, math.cos(a), math.sin(a))); cut(f, lathe3(at3(-1, 0, 0) + d_ * 10, at3(-1, 0, 0) + d_ * 26, [(0, 4.6), (1, 5.4)], B, 6))
    p += [f, xtube('fi', [(U(-2), 13.05), (U(-2), 9), (U(x(120)), 9), (U(x(120)), 13.05), (U(-2), 13.05)], 0, BV_, B, 32), drum(-26, -30, 9.2, B, 0, 28)]
    p.append(xtube('cl', [(U(x(74)), 12), (U(x(74)), 20.5), (U(x(77)), 21.8), (U(x(86)), R1 - .6), (U(x(88)), R1), (U(x(107)), R1), (U(x(109)), R1 - .8), (U(x(109)), 12), (U(x(74)), 12)], 0, BV_, S, 56)); p.append(ann(x(79), x(80.4), 21, 23.3, B, 0, 48))
    p.append(drum(x(100), x(250), 15.5, B, 0, 40))
    for k in range(7):
        a = x(114.5 + 12.1 * k); r = R1 - .7 - .06 * k; p.append(xtube('fn', [(U(a + 1.3), 14.5), (U(a + 1.3), r - .7), (U(a + .7), r), (U(a - .7), r), (U(a - 1.3), r - .7), (U(a - 1.3), 14.5), (U(a + 1.3), 14.5)], 0, BV_, S, 52))
    d2 = xtube('d2', [(U(x(202)), 17), (U(x(202)), R2 - .8), (U(x(203.5)), R2), (U(x(246)), R2), (U(x(248)), R2 - .8), (U(x(248)), 17), (U(x(202)), 17)], 0, BV_, S, 56); T2 = tree(d2); p.append(d2)
    N = 40; V = []                                                          # upper half shell carried on to the rear band
    for u, r in ((x(245), R2), (x(273), R2), (x(274.5), R2 + .3), (x(280), R2 - .2)):
        for i in range(N + 1): t = math.radians(-2 + 184 * i / N); V.append(tuple(at3(u, r * math.cos(t), r * math.sin(t))))
    n = N + 1; V += [tuple(at3(xx, q * math.cos(math.radians(-2 + 184 * i / N)), q * math.sin(math.radians(-2 + 184 * i / N)))) for xx, q in ((x(280), 20), (x(245), 20)) for i in range(n)]
    p.append(_mesh('hs', V, [(n * a + i, n * a + i + 1, n * b + i + 1, n * b + i) for a, b in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)) for i in range(N)] + [tuple(n * a for a in range(6)), tuple(n * a + N for a in range(6))[::-1]], S)); T3 = tree(p[-1])
    for s in (1, -1):
        for a, b in ((220, 381.5), (240, 380), (259, 378.5), (232.5, 389.3), (252, 387.5), (271, 385.6), (224.5, 399.6), (244.5, 397.8), (263.5, 396)):
            Tk = T2 if a < 246 else T3; h, nn = hit(Tk, a, b)
            if h is not None: p += [lathe3(mir(h - nn * .5, s), mir(h + nn * .12, s), [(0, 2.5), (1, 2.5)], E, 18), lathe3(mir(h - nn * .5, s), mir(h + nn * .2, s), [(0, 2.1), (1, 2.1)], B, 18)]
        # flat nameplate bar over the fins
        Y = 27.2; p.append(cq([(101, 424), (104, 422.5), (232, 411.5), (234, 414), (234, 436), (231, 437.5), (106, 451), (102, 449)], Y, 5.5, .8, S, r=2, y=s * (Y - 5.5))); p += [ln(RP([(112, 422.5), (231, 412.8)], Y), s, Y, E, .4), ln(RP([(114, 449), (231, 436.5)], Y), s, Y, E, .3)]
        p.append(tfit('SB-1H-UTIL-1BBEZ', (114, 441.5), (181, 436.3), Y, s, W, 9)); p.append(tfit('TITANIUM  CAUTION', (114, 426.6), (164, 422.3), Y, s, S, 4)); p.append(tfit('07.76', (174, 424), (191, 422.5), Y, s, B, 5)); p.append(tfit('BXQOE', (200, 420.4), (224, 418.3), Y, s, S, 5)); p.append(tfit('VTR 09', (203, 428), (224, 426), Y, s, S, 4))
        # clip block with scraped ridges
        Y = 26.2; p.append(cq([(247, 414), (252, 409.5), (303, 405.5), (304, 431), (262, 436.5), (250, 435), (246.5, 428)], Y, 5, 1.0, S2, r=2, y=s * (Y - 5)))
        for a, b, c, e in ((262, 414.5, 303, 410.5), (262, 422, 303, 416), (268, 430, 303, 424)): p.append(ln(RP([(a, b), (c, e)], Y), s, Y, B, .8)); p.append(ln(RP([(a, b + 2), (c, e + 2)], Y), s, Y, E, .4))
        p.append(ln(RP([(264, 435), (303, 430)], Y), s, Y, E, .7)); p.append(ln(RP([(262, 409), (303, 405.8)], Y), s, Y, E, .45))
    p += [drum(x(246), x(300), 21.4, D, 0, 44), ann(x(264), x(272), 21, 23.6, S2, 0, 48), ann(x(274), x(281), 21, 23.0, S2, 0, 48), ann(x(290), x(296), 21, 22.6, S2, 0, 48)]
    # perforated can: true holes, staggered every 22.5 degrees
    c0, c1 = x(299), x(388.5); can = xtube('cn', [(U(c0), 21.8), (U(c0), R3), (U(c1), R3), (U(c1), 21.8), (U(c0), 21.8)], 0, BV_, S, 96); cs = []; hs = []; Tc = tree(can); hA = [hit(Tc, *q)[0] for q in ((341.7, 396), (370.3, 393.5))]; hB = [hit(Tc, *q)[0] for q in ((329, 415), (357.5, 412.5), (385.5, 409.5))]; aA, aB = [math.atan2(sum(q.z for q in H), sum(q.y for q in H)) for H in (hA, hB)]; print('ROWS', math.degrees(aA), math.degrees(aB))
    for k in range(16):
        t = aA + math.radians(22.5 * k); dr = Vector((0, math.cos(t), math.sin(t)))
        for h_ in (hA if k % 2 == 0 else hB):
            c = Vector((h_.x, 0, 0)); cs.append(lathe3(c + dr * 15, c + dr * 32, [(0, 4.75), (1, 4.75)], B, 20)); a1 = dr.cross(Vector((1, 0, 0))); hs.append(strk([c + Vector((1, 0, 0)) * 4.95 * math.cos(q * math.pi / 9) + (dr * math.sqrt(max(0, (R3 + .02) ** 2 - (4.95 * math.sin(q * math.pi / 9)) ** 2)) + a1 * 4.95 * math.sin(q * math.pi / 9)) for q in range(19)], .3, E))
    cut(can, join('cs', cs)); p.append(can); p += hs + [drum(c0 + 1, c1 - 1, 20.6, B, 0, 40)]
    p += [xtube('b1', [(U(x(286)), 18), (U(x(286)), R3 - .4), (U(x(288)), R3 + .5), (U(x(296)), R3 + .5), (U(x(297)), R3), (U(x(297)), 18), (U(x(286)), 18)], 0, BV_, S, 56), ann(x(297), x(299), 18, R3 - .8, B, 0, 48), ann(x(299), x(305.5), 22, R3 + .35, S, 0, 56), ann(x(305.5), x(306.3), 22, R3 - .1 + .2, B, 0, 48), ann(x(385.5), x(389.5), 18, R3 + .4, S, 0, 56)]
    # coded collar: 16 pads of raised data marks
    r0 = R3 - .9; p.append(xtube('kc', [(U(x(389)), 15), (U(x(389)), r0), (U(x(412)), r0), (U(x(420)), r0 - 3.2), (U(x(420)), 15), (U(x(389)), 15)], 0, BV_, D, 48)); V, F = [], []; Vp, Fp = [], []
    def pad(VV, FF, u0, u1, a0, a1, ra, rb):
        k = len(VV); VV += [tuple(at3(u, r * math.cos(a), r * math.sin(a))) for r in (ra, rb) for u, a in ((u0, a0), (u1, a0), (u1, a1), (u0, a1))]; FF += [(k + 4, k + 5, k + 6, k + 7), (k, k + 1, k + 5, k + 4), (k + 1, k + 2, k + 6, k + 5), (k + 2, k + 3, k + 7, k + 6), (k + 3, k, k + 4, k + 7), (k + 3, k + 2, k + 1, k)]
    ua, ub = x(391), x(411); rn = _rnd.Random(6)
    for k in range(16):
        a = 2 * math.pi * (k + .5) / 16; pad(Vp, Fp, ua, ub, a - .155, a + .155, r0 - 1, r0 + .7)
        for i in range(4):
            for j in range(5):
                u = ua + (ub - ua) * (.10 + .2 * i + .05); w = (ub - ua) * rn.choice((.05, .07, .035)); q = a - .115 + .056 * j; pad(V, F, u, u + w * 1.6, q - .016, q + .016, r0 + .5, r0 + 1.0)
    p += [_mesh('pd', Vp, Fp, S2), _mesh('mk', V, F, M['mrk'])]
    p.append(xtube('nk', [(U(x(416)), 8), (U(x(416)), 16.5), (U(x(424)), 15.6), (U(x(438)), 15.2), (U(x(442)), 13.2), (U(x(443)), 10.4), (U(x(452)), 10.2), (U(x(456)), 8), (U(x(416)), 8)], 0, BV_, S2, 44)); p += [ann(x(442), x(443.5), 9, 13.6, E, 0, 40), ann(x(446), x(448), 9, 10.8, B, 0, 36)]
    return J('Suppressor', [q for q in p if q])

HY = 21.0
def build_barrel():
    D, B, S, E, S2 = M['dk'], M['blk'], M['stl'], M['edg'], M['sup2']; p = [drum(xb(440), xb(560), 8.0, B, 0, 32)]
    zt = zp(455, 441, 0); a, b = xat(452, 441, 0), xat(560, 432, 0)
    p.append(xtube('pg', [(U(a), 5.4), (U(a), 8.2), (U(a - 1), 9.0), (U(a - 9), 9.0), (U(a - 11), 8.0), (U(b), 8.0), (U(b), 5.4), (U(a), 5.4)], 0, Vz(zt), S2, 40)); p.append(drum(a - 4, a - 7, 5.6, B, zt, 24))
    p.append(cq([(470, 372), (620, 358), (930, 332), (930, 398), (640, 420), (470, 442)], 13.5, 13.5, 2, B, r=2)); p.append(cq([(481, 398), (542, 392), (585, 388), (585, 436), (482, 445)], 17, 17, 1.5, D, r=2)); o = p[-1]
    for s in (1, -1):
        Y = 17.0; p += pocketed(o, [(495, 403), (532, 399.5), (532, 419), (496, 423)], Y, 4, s, B); p += [ln(RP([(496, 424), (532, 420)], Y), s, Y, E, .5), ln(RP([(484, 401), (485, 441)], Y), s, Y, S2, .35), cq([(540, 395), (542, 395), (543, 437), (541, 437)], Y + .3, 1.5, .2, B, r=.3, y=s * (Y - 1.2))]
        p += scr(503.5, 430.5, Y, s, 1.4) + scr(524.5, 428.5, Y, s, 1.4); p.append(cq([(547, 399), (584, 396), (584, 402), (548, 407)], Y + 2, 2, .6, S2, r=1, y=s * Y)); p.append(ln(RP([(548, 400), (583, 397)], Y + 2), s, Y + 2, E, .4)); p.append(cq([(552, 412), (565, 411), (566, 427), (553, 428)], Y + 1, 2, .6, D, r=1, y=s * (Y - 1)))
    return J('Barrel', [q for q in p if q])

def build_hand():
    O_, O2, D, B, E, W, S = M['olv'], M['olw'], M['dk'], M['blk'], M['edg'], M['wht'], M['stl']; p = []
    zt, zm, zb = zp(400, 313, -15), zp(437, 352, HY), zp(443, 372, HY); xt, xm, xb_ = xat(420, 320.5, 12.5), xat(436, 352, HY), xat(442, 373, HY)
    H = [(0, zt), (16.5, zt), (18, zt - 1.2), (HY - .6, zm + 1.6), (HY, zm - .4), (HY, zb), (HY - 2.6, zb), (HY - 2.6, zm), (15.6, zt - 3.4), (0, zt - 3.4)]; H2 = [(0, zt - 3.3), (15.6, zt - 3.3), (HY - 2.5, zm), (HY - 2.5, zb + .4), (HY - 3, zb + .4), (HY - 3, zm - .2), (15.4, zt - 3.9), (0, zt - 3.9)]; xf = lambda y, z: xt + (xm - xt) * min(1, max(0, (zt - z) / (zt - zm))) + (xb_ - xm) * min(1, max(0, (zm - z) / (zm - zb)))
    o = rloft([(xf, full(H)), (xat(820, 300, HY), full(H))], O_); p.append(o); T = tree(o); p.append(rloft([(lambda y, z: xf(y, z) - 1.6, full(H2)), (xat(815, 300, HY), full(H2))], B))
    p.append(cq([(470, 318), (815, 296), (815, 362), (470, 372)], 11, 11, 1, B, r=1))
    for s in (1, -1):
        Y = HY + .4; tb = cq([(486, 366), (530, 362), (584, 358), (584, 384), (570, 389.5), (491, 396), (487, 392)], Y, 2, .7, O_, r=2, y=s * (Y - 2)); p.append(tb); p.append(ln(RP([(488, 370), (489, 393), (492, 395), (560, 389.6)], Y), s, Y, E, .3))
        p.append(plt(RP([(496, 381), (520, 378), (513, 388.5), (496.5, 390)], Y), s, Y, M['mrk'], .25)); p += pocketed(tb, [(490, 369), (490, 369.5), (490.5, 370)], Y, .1, s, B)[:0]
        p.append(cq([(503, 359), (506, 355), (532, 353), (534, 364), (509, 366), (504, 364)], Y, .9, .3, B, r=2, y=s * Y)); p += bl(507.7, 359.8, Y + .6, s, 2.0, .5, O2); p.append(ln(RP([(507, 367), (534, 364.8)], Y), s, Y + .3, E, .35))
        p.append(lnC(T, [(421.5, 322), (437.5, 352.5), (443, 371)], s, E, .5)); p.append(lnC(T, [(444, 371.5), (486, 367.5)], s, E, .35)); p.append(lnC(T, [(424, 322.5), (470, 318.5), (514, 316)], s, E, .3)); p.append(lnC(T, [(439, 352), (500, 347), (530, 344.5)], s, O2, .3)); p += stud(T, 433, 324.5, s, 1.1, O2, B, .3, 12) + stud(T, 440, 351, s, 1.2, E, None, .3, 12)
        for a, b in ((470, 334), (500, 331)): p.append(lnC(T, [(a, b), (a + 16, b + 2.4), (a + 26, b + 1.6)], s, E, .16))
    # toothed top rail
    zr = zp(700, 288, -9) - 3.4; p.append(gbox('rb', xat(816, 290, 0), xat(554, 302, 0), -9, 9, zt - 1, zr + .2)); p[-1].data.transform(Matrix.Translation(at3(0, 0, 0))); mat(p[-1], B)
    for k in range(20):
        a = 564 + 12.3 * k; x0 = xat(a, 296, 8); w = 4.0; P_ = [(-9.5, zr - 1), (-9.5, zr + 2.4), (-7.8, zr + 3.9), (7.8, zr + 3.9), (9.5, zr + 2.4), (9.5, zr - 1)]; p.append(rloft([(x0 + w / 2, P_), (x0 - w / 2 - .6, P_)], D)); p.append(strk([at3(x0 + w / 2, y, zr + 3.95) for y in (-7.6, 7.6)], .25, S))
    return J('Hand', [q for q in p if q])

UH = [[(574, 318), (599, 315.5), (591, 331), (585, 332)], [(604, 330), (610, 316), (616, 314), (631, 328), (629, 330)], [(628, 314), (654, 312), (648, 328), (643, 328)], [(660, 326), (665, 311), (671, 310), (685, 324), (683, 326)], [(682, 311), (708, 308), (701, 324), (696, 324)], [(713, 321), (718, 307), (724, 306), (738, 319), (736, 322)], [(735, 305), (760, 303.5), (754, 320), (749, 320)]]
LH = [[(581, 361), (586, 346), (592, 344), (604, 357), (602, 360)], [(605, 344), (632, 341), (622, 357), (615, 358)], [(634, 356), (645, 340), (650, 339), (658, 354)], [(660, 341), (686, 338), (675, 353), (670, 354)], [(688, 352), (697, 336), (701, 335), (711, 349)], [(714, 337), (739, 333), (731, 349), (724, 350)], [(740, 348), (750, 333), (755, 332), (763, 345)]]
def build_truss():
    S, B, E, D, S2 = M['trs'], M['blk'], M['edg'], M['dk'], M['sup2']; p = []; Y = 26.0
    for s in (1, -1):
        A = [([(558, 311), (780, 297)], 17.5), ([(579, 338.5), (784, 325)], Y), ([(584, 367), (787, 353)], Y)]; o = ruled(A, 2.6, S, s); T = tree(ruled(A, 2.6, S, 1)); To = bpy.context.scene.objects
        for Q, fl in [(q, 1) for q in UH] + [(q, 0) for q in LH]:
            H = [hit(T, *a)[0] for a in Q]; H = [h for h in H if h is not None]; O0 = at3(0, 0, 0); P_ = [uv(h.x - O0.x, h.z - O0.z) for h in H]; sidecut(o, P_, 12.5, s); p.append(lnC(T, Q + [Q[0]], s, B if fl else E, .3, .02))
        p.append(o); p += [lnC(T, [(580, 338.7), (783, 325.2)], s, E, .55), lnC(T, [(562, 312), (778, 298.2)], s, E, .35), lnC(T, [(585, 366), (786, 352.3)], s, B, .4)]
        # front clamp with its standing ear
        e = 20.5; p.append(ruled([([(517, 291), (522, 287.7), (550, 286), (556, 291)], e), ([(518.5, 312), (524, 311.6), (554, 309.6), (561, 311)], e), ([(527, 337.5), (537, 337), (566, 335), (578, 339)], Y + 1.6), ([(547, 381), (553, 380.5), (572, 379), (583, 366)], Y + 1.6), ([(552, 386), (556, 386), (569, 385), (575, 381)], Y + 1.6)], 4.5, S, s))
        Tc = tree(ruled([([(517, 291), (522, 287.7), (550, 286), (556, 291)], e), ([(518.5, 312), (524, 311.6), (554, 309.6), (561, 311)], e), ([(527, 337.5), (537, 337), (566, 335), (578, 339)], Y + 1.6), ([(547, 381), (553, 380.5), (572, 379), (583, 366)], Y + 1.6), ([(552, 386), (556, 386), (569, 385), (575, 381)], Y + 1.6)], 4.5, S, 1)); junk = [o_ for o_ in bpy.data.objects if o_.name.startswith('ru') and o_ not in p]
        p += [lnC(Tc, [(528, 337.6), (577, 338.6)], s, E, .5), lnC(Tc, [(519, 291), (520, 312), (528, 337), (547, 380)], s, E, .4), lnC(Tc, [(522, 311.8), (558, 310.6)], s, E, .3)]
        Q = [(531, 341.5), (544, 341), (546, 344), (546.5, 374), (543.5, 376.5)]; p += [patch(Tc, Q, s, B, .12), lnC(Tc, Q + [Q[0]], s, S2, .35)]
        for a in ((585, 362.5), (615, 363.5)): p += stud(T, a[0], a[1], s, 1.0, S2, B, .2, 12)
        # rear strap over the hood
        p.append(ruled([([(789, 284), (802, 283)], 13), ([(794, 291), (808, 290)], 24.5), ([(799, 322), (813, 320)], Y + 1.8), ([(801, 350), (814, 348)], Y + 1.8), ([(805, 357), (811, 356)], Y + 1.8)], 3.4, M['trs'], s)); p += [ln(RP([(801, 325), (803, 350), (806, 356)], Y + 1.8), s, Y + 1.8, E, .4), ln(RP([(799.5, 322.5), (813, 320.6)], Y + 1.8), s, Y + 1.8, E, .45)]; p += bl(806.5, 349, Y + 1.8, s, 2.4, .4, D)
        p.append(ruled([([(781, 296), (792, 295)], 17), ([(787, 325), (799, 324)], Y - 1.5), ([(791, 360), (802, 358)], Y - 1.5)], 3, M['olw'], s))
    for s in (1, -1): p.append(cq([(794, 283.5), (806, 283), (808, 291), (795, 292)], 13.5, 7, 1.5, S2, r=1, y=s * 6.5))
    for o in list(bpy.data.objects):                                         # helper surfaces used only for tracing
        if o.type == 'MESH' and o.name.startswith('ru') and o not in p: bpy.data.objects.remove(o)
    return J('Truss', [q for q in p if q])

def build_siderail():
    D, S, B, E, S2 = M['dk'], M['stl'], M['blk'], M['edg'], M['sup2']; p = []; Y = 19.5
    for s in (1, -1):
        p.append(cq([(584, 372), (745, 360), (750, 364), (752, 378), (747, 391), (740, 393), (590, 406), (585, 400)], Y, 3, .8, B, r=2, y=s * (Y - 3)))
        for k in range(9):
            a = 588 + 14.6 * k; t = 375.6 - 1.07 * k; b = 404 - 1.12 * k; p.append(cq([(a, t + 1.5), (a + 2, t), (a + 8.2, t - .5), (a + 9.5, t + 1), (a + 9.5, b - 1), (a + 1.5, b)], Y + 4, 2.4, .8, D, r=.6, y=s * (Y + 1.6))); p += [ln(RP([(a + .8, t + .8), (a + 7.5, t + .3)], Y + 4), s, Y + 4, E, .6), ln(RP([(a + 1.2, t + 3), (a + 2.4, b - 2)], Y + 4), s, Y + 4, S, .35), ln(RP([(a + 5, t + 4), (a + 5.6, b - 4)], Y + 4), s, Y + 4, B, .35)]
        o = cq([(719, 366), (724, 362), (743, 360.5), (749, 364), (751, 370), (751, 380), (746, 390), (720, 392.5)], Y + 4.4, 2.6, .8, S, r=2, y=s * (Y + 1.8)); p.append(o); p += bl(736, 376, Y + 4.4, s, 2.7, .5, D); p.append(ln(RP([(722, 363.4), (742, 361.8), (748, 365)], Y + 4.4), s, Y + 4.4, E, .4))
        p.append(cq([(748, 372), (862, 362), (930, 357), (930, 372), (862, 378), (750, 386)], Y - 1, 2.6, .8, D, r=1, y=s * (Y - 3.6))); p += [ln(RP([(752, 379), (858, 370)], Y - 1), s, Y - 1, S, .45), ln(RP([(752, 372.4), (858, 363.6)], Y - 1), s, Y - 1, B, .6)]
    return J('SideRail', [q for q in p if q])

def build_guard():
    O_, O2, D, B, E, W = M['olv'], M['olw'], M['dk'], M['blk'], M['edg'], M['wht']; p = []; Y = 21.5
    OL = [(468, 447), (470, 445.5), (560, 437), (580, 413.5), (752, 395.5), (848, 388), (866, 366), (870, 364), (897, 362), (903, 380), (921, 379), (915, 398), (906, 409), (880, 419), (869, 422), (862, 451), (857, 455), (836, 456), (753, 445), (640, 456), (520, 467), (510, 488), (506, 491), (480, 493.5), (474, 489), (470, 470)]
    for s in (1, -1):
        o = cq(OL, Y, 4.6, 3.0, O_, r=2, y=s * (Y - 4.6)); p.append(o)
        p += [ln(RP([(471, 447), (559, 438.6), (580, 415.4), (752, 397.4), (848, 389.6)], Y - .4), s, Y - .5, E, .5), ln(RP([(849, 388.5), (867.5, 366.5), (895, 364.6), (902, 381.5), (918, 380.6)], Y - .4), s, Y - .5, E, .5)]
        # recessed long panel, seam, screws
        P1 = [(578, 424), (600, 421), (742, 406), (749, 407), (752.5, 412), (753, 432), (749, 437), (744, 438.5)]; p += [ln(RP(P1, Y), s, Y, B, .5), ln(RP([(580, 422.4), (742, 404.4), (751, 406)], Y), s, Y, E, .3)]
        p += [ln(RP([(534, 441), (534.5, 461)], Y), s, Y, B, .55)] + bl(543, 454.5, Y, s, 2.0, .3, O2) + bl(746, 433, Y, s, 1.6, .3, O2)
        p += [ln(RP([(470, 464), (516, 461.5), (753, 440), (836, 449), (856, 447)], Y), s, Y, O2, .35)]
        p += pocketed(o, [(769, 402), (829, 397), (830, 402), (770, 408)], Y, 1.6, s, B)
        P2 = [(759, 441), (762, 420), (768, 415), (822, 409.5), (830, 411), (850, 421), (869, 420)]; p += [ln(RP(P2, Y), s, Y, B, .5), ln(RP([(a + .8, b + 1.5) for a, b in P2[1:-1]], Y), s, Y, E, .25)]
        p.append(tfit('SN: CD-7734-F', (770, 430), (824, 424.6), Y, s, W, 10))
        for q in ([(858, 391), (875, 369), (884, 368), (868, 390), (881, 409), (872, 410)], [(874, 389.5), (890, 367.5), (899, 367), (884, 389), (897, 406), (888, 407)]): p.append(plt(RP(q, Y), s, Y, M['mrk'], .25))
        c_ = R_(487, 479, Y); p += [yc(c_[0], c_[1], 3.9, s, Y - 1, Y + .3, O2, 26), yc(c_[0], c_[1], 3.2, s, Y, Y + .5, D, 24), yc(c_[0], c_[1], 1.7, s, Y, Y + .7, O2, 16)]
        p += bl(887, 421, Y - 5, s, 1.8, .4, O2)
    G1 = R_(640, 451, Y); bend(p, G1, (G1[0] - 50, G1[1]), G1[1] - R_(487, 488, Y)[1], 10.5, -1)
    # floor with a fine toothed rail, dark hollow behind the mouth
    p.append(cq([(480, 446), (560, 440), (740, 410), (860, 400), (860, 440), (752, 434), (640, 446), (520, 455), (500, 458), (476, 458)], 17.5, 17.5, 1.0, B, r=1)); p.append(cq([(520, 455), (640, 446), (750, 436), (750, 443), (640, 455.5), (522, 466.5)], 11, 11, 1, D, r=1))
    for k in range(27): a = 526 + 8.3 * k; b = 467.6 - .102 * (a - 522); p.append(cq([(a, b - 5), (a + 5, b - 5.5), (a + 5, b + .6), (a, b + 1.1)], 10, 10, .5, D, r=.4))
    return J('Guard', [q for q in p if q])

def build_cowl():
    O_, O2, D, B, E, W, S = M['olv'], M['olw'], M['dk'], M['blk'], M['edg'], M['wht'], M['stl']; p = []; Y = 26.5
    OL = [(800, 296), (812, 293.5), (830, 287), (906, 259), (918, 254), (938, 252), (948, 256), (954, 265), (957, 276), (971, 279), (975, 284), (978, 292), (976, 298), (958, 303), (950, 313), (941, 332), (940, 357), (905, 360.5), (800, 369.5), (794, 364), (788, 346)]
    for s in (1, -1):
        o = cq(OL, Y, 5.0, 3.6, O_, r=4, y=s * (Y - 5.0)); p.append(o)
        p += [ln(RP([(800, 367), (905, 358)], Y), s, Y - .1, E, .3)]
        PN = [(882, 294), (890, 289), (913, 282.5), (949, 280.5), (953, 288.5), (961.5, 292), (960.5, 296), (948, 302), (943, 312), (938, 330), (912, 332), (887, 334.5)]
        p += [plt(RP(PN, Y), s, Y, B, .3), cq([(884.5, 295), (891, 291), (913.5, 284.7), (947.5, 282.7), (951.5, 290), (958.5, 293), (957.5, 295), (946, 300.5), (941, 311), (936, 328), (889, 332.2)], Y + .9, 1.2, .5, O_, r=1, y=s * (Y - .1))]; y2 = Y + .9
        p.append(tfit('FOUNDRY', (907, 302), (937, 299.4), y2, s, W, 9)); p.append(tfit('UTILITARIAN', (908, 312), (939, 309.3), y2, s, W, 7)); p.append(ln(RP([(886, 332), (936, 327.8)], y2), s, y2, E, .3))
        for a, b, r in ((892, 299, 2.8), (900, 298, 2.8), (893, 306, 2.8), (900.5, 306.5, 2.8), (896, 313, 2.8), (903, 313.5, 2.4)): q = R_(a, b, y2); p.append(yc(q[0], q[1], r, s, y2 - .5, y2 + .3, W, 12))
        for a, b in ((896, 302.4), (897, 310)): q = R_(a, b, y2); p.append(yc(q[0], q[1], 1.5, s, y2 - .5, y2 + .45, O_, 12))
        p += bl(920, 327, y2, s, 2.8, .5, S) + bl(906, 324.5, y2, s, 1.2, .2, O2)
        P3 = [(833, 311), (866, 299), (868.5, 303), (870.5, 318), (836, 321)]; p += [ln(RP(P3 + [P3[0]], Y), s, Y, B, .35), plt(RP(P3, Y), s, Y, O2, .15), plt(RP([(867, 300), (869, 318), (850, 319)], Y), s, Y + .1, M['mrk2'], .2), plt(RP([(842, 322), (856, 331), (868, 332), (850, 321.5)], Y), s, Y, B, .2)]
        p.append(plt(RP([(816, 313), (826, 311), (828.5, 336), (818, 338)], Y), s, Y, B, .25))
        for k in range(5): p.append(cq([(818, 315 + 4.4 * k), (825.5, 313.8 + 4.4 * k), (826, 316.4 + 4.4 * k), (818.5, 317.6 + 4.4 * k)], Y + .9, .8, .3, O_, r=.5, y=s * Y))
        p.append(tfit('SERVICE MODEL C-6', (829, 356), (898, 350), Y, s, W, 10))
        p.append(lnS(o, [(921, 331), (917, 345), (915, 360), (909, 372)], Y, s, B, 1.6) if False else ln(RP([(921, 331), (916.5, 345), (915, 358)], Y), s, Y, B, 1.5))
    A_, B__ = R_(812, 302, Y), R_(907, 267, Y); bend(p, A_, B__, 6.0, 16); C_ = R_(930, 263, Y); bend(p, C_, (C_[0] - 50, C_[1]), 6.0, 8); Tk = tree(p[0])
    for s in (1, -1): p.append(lnC(Tk, [(815, 302), (860, 285), (905, 268.5), (925, 264), (944, 264)], s, E, .45))
    # dark channel between the cheeks with the ramped cover lying in it
    p.append(cq([(800, 300), (905, 268), (948, 262), (960, 330), (935, 356), (800, 364)], 22, 22, 1, B, r=2)); p.append(cq([(798, 288), (810, 284), (886, 256), (919, 253), (950, 251), (952, 262), (920, 264), (890, 268), (812, 297)], -8, 8, 1.4, D, r=1))
    for s in (1, -1): p.append(ln(RP([(812, 284.6), (886, 257), (918, 254)], -9), s, 8.2, S, .35))
    return J('Cowl', [q for q in p if q])

def build_receiver():
    O_, O2, D, B, E, W, S, S2 = M['olv'], M['olw'], M['dk'], M['blk'], M['edg'], M['wht'], M['rcv'], M['sup2']; p = []; Y = 18.6
    o = cR([(927, 392), (928, 362), (941, 339), (1008, 333.5), (1030, 332), (1158, 321), (1166, 322), (1206, 318), (1206, 362), (1160, 370), (1150, 381), (1085, 387), (1030, 391.5), (928, 398)], Y, Y, 2.8, S, r=2); p.append(o)
    b = cR([(944, 334), (957, 305), (978, 292), (990, 277), (1030, 271), (1037, 272), (1037, 328), (1000, 333)], Y + 1, Y + 1, 3.2, D, r=2); p.append(b)
    p.append(cq([(934, 303), (960, 294), (960, 340), (936, 342)], 18, 18, 1, B, r=1))
    for s in (1, -1):
        Z_ = Y + 1; p += bl(981, 312.5, Z_, s, 3.6, .8, S2) + bl(1016, 299.5, Z_, s, 3.6, .8, S2); p += [ln(RP([(992, 278.6), (1030, 273)], Z_), s, Z_, E, .45), ln(RP([(978, 293), (988, 296), (992, 288), (992, 278)], Z_), s, Z_, B, .8), ln(RP([(946, 333), (1001, 329.5), (1036, 326)], Z_), s, Z_, B, .5)]
        p.append(cq([(1000, 335.5), (1030, 333), (1156, 322), (1162, 325), (1158, 330), (1030, 340.5), (1000, 342)], Y + 1.2, 1.8, .7, M['stl'], r=1, y=s * Y)); p.append(ln(RP([(1002, 336.8), (1030, 334.4), (1155, 323.4)], Y + 1.2), s, Y + 1.1, E, .4))
        p += pocketed(o, [(937, 346), (941, 343.5), (1006, 338.5), (1008.5, 342), (1008.5, 356), (955, 361), (949, 366), (947, 379), (943, 382), (938, 380)], Y, 4, s, B)
        p += [cq([(940, 350), (964, 347.5), (965, 357), (941, 359.5)], Y - 1.4, 1.6, .5, S2, r=1, y=s * (Y - 3))] + [ln(RP([(943 + 5 * k, 351 - .4 * k), (943.5 + 5 * k, 358 - .4 * k)], Y - 1.4), s, Y - 1.4, B, .5) for k in range(5)]
        p += pocketed(o, [(1012, 349), (1017, 345), (1068, 341), (1070, 344), (1069, 348), (1046, 350), (1042, 357), (1018, 359), (1013, 356)], Y, 3, s, B); q = R_(1038.5, 351.5, Y); p += [yc(q[0], q[1], 4.8, s, Y - 3, Y + 3.4, S2, 28), yc(q[0], q[1], 4.0, s, Y, Y + 4.0, S, 28), yc(q[0], q[1], 1.2, s, Y, Y + 4.2, B, 6)]
        for a, b2, c, d, m, r in ((958, 367.5, 1100, 356, E, .4), (958, 370, 1100, 358.5, B, .9), (958, 376, 1100, 363.5, E, .35), (958, 379, 1100, 367, B, .9), (959, 386, 1100, 373, E, .3)): p.append(ln(RP([(a, b2), (c, d)], Y), s, Y, m, r))
        p.append(cq([(1108, 338), (1143, 333.5), (1143, 366), (1107, 372)], Y + 1.4, 1.8, .6, S, r=1, y=s * Y)); y2 = Y + 1.4; p += [plt(RP([(1118.5, 344), (1125, 354), (1113, 355.5)], y2), s, y2, M['mrk'], .25), cq([(1109, 359), (1131, 356.5), (1132, 367), (1108, 370)], y2 + 1, 1.4, .5, S2, r=1, y=s * y2), ln(RP([(1109, 359.5), (1131, 357)], y2 + 1), s, y2 + 1, E, .4), ln(RP([(1108, 338.4), (1142, 334.2)], y2), s, y2, E, .4)]
        q = R_(1137, 361, y2); p += [yc(q[0], q[1], 2.2, s, y2, y2 + .4, M['mrk'], 14), yc(q[0], q[1], 1.2, s, y2, y2 + .55, S, 12)]
        a, b3 = at_px(1143, 344, Y - .5), at_px(1191, 339, Y - .5); a.y *= s; b3.y *= s; p.append(lathe3(a, b3, [(0, 3.6), (.03, 4.2), (.97, 4.2), (1, 3.6)], O2, 24))
        for u, v, r in ((1197, 338, 2.8), (1202.5, 351, 2.2), (1184.5, 356.5, 1.8), (1153, 355, 2.2), (1098, 342, 1.8), (1012, 384, 1.6), (990, 388, 1.6)): p += bl(u, v, Y, s, r, .6, S2)
        p.append(ln(RP([(1144, 350), (1188, 345)], Y), s, Y, B, .6))
    # block behind the scope base, scope rail
    p.append(cq([(1036, 268), (1062, 265), (1064, 300), (1037, 303)], 14, 14, 1.2, D, r=1)); p.append(cq([(1028, 300), (1041, 299), (1040, 312), (1034, 317), (1028, 318)], 17, 17, 1.2, O2, r=1)); p.append(cq([(1036, 260), (1100, 254.5), (1104, 258), (1104, 264), (1036, 268)], -9, 9, 1, O2, r=1))
    for s in (1, -1): p += [ln(RP([(1038, 275), (1062, 272)], 14), s, 14, S2, .6), ln(RP([(1038, 296), (1062, 293.5)], 14), s, 14, B, .8)]
    # olive rear hood: open tunnel under it (you can see straight through)
    HD = [(1061, 263), (1066, 261), (1129, 257.5), (1137, 263), (1155, 273), (1162, 281), (1165, 311), (1143, 313.5), (1140, 303), (1064, 307), (1062, 290)]
    h = cR(HD, 19.5, 19.5, 3.2, O_, r=2); p.append(h)
    for s in (1, -1):
        Z_ = 19.5; p += [plt(RP([(1071, 301.5), (1088, 285), (1106, 298.5)], Z_), s, Z_, M['mrk2'], .25), ln(RP([(1108, 288), (1117, 287), (1113, 297), (1108, 288)], Z_), s, Z_, M['mrk2'], .4), ln(RP([(1063, 266), (1066, 304)], Z_ - 1), s, Z_ - .7, E, .4), ln(RP([(1066, 305), (1139, 301), (1142.5, 311)], Z_), s, Z_ - .3, E, .3)]
    p.append(cq([(1112, 303), (1144, 300), (1166, 308), (1168, 322), (1128, 324), (1108, 312)], 12, 12, 1.2, B, r=1)); p.append(cq([(1130, 263), (1150, 263), (1160, 270), (1183, 296), (1185, 312), (1166, 316), (1140, 316), (1138, 290)], 13, 13, 2.2, D, r=2))
    p.append(cq([(1136, 311), (1184, 309.5), (1184, 315), (1162, 320), (1136, 322)], 17, 17, 1, O2, r=1))
    # riser under the scope
    p.append(cR([(957, 257), (1016, 251), (1020, 254.5), (1024, 256), (1021, 262), (1024, 265), (972, 270.5), (970, 263), (958, 262.5)], 12.5, 12.5, 1.2, S2, r=1)); p.append(cq([(976, 266), (1020, 261), (1020, 276), (976, 282)], 10, 10, .8, B, r=1)); p.append(cq([(958, 236), (1002, 232), (1002, 252), (958, 257)], 8, 8, 1.2, D, r=1))
    for s in (1, -1):
        Z_ = 12.5; p += bl(976, 262.5, Z_, s, 1.7, .4, D) + bl(1013, 259.5, Z_, s, 2.0, .4, D); p.append(ln(RP([(959, 258.4), (1015, 252.8)], Z_), s, Z_, E, .4)); p.append(tfit('MK-4', (959, 262), (969, 261), Z_, s, W, 4))
    return J('Receiver', [q for q in p if q])

def build_stock():
    O_, O2, D, B, E, W, S, S2 = M['olv'], M['olw'], M['dk'], M['blk'], M['edg'], M['wht'], M['rcv'], M['sup2']; p = []; Y = 14.6
    for (a, b), (c, d), r, m in (((1180, 299), (1282, 291), 4.6, M['stl']), ((1180, 309), (1282, 301), 4.4, S2)): P0, P1 = at_px(a, b, 6), at_px(c, d, 6); [p.append(lathe3(mir(P0, s), mir(P1, s), [(0, r), (1, r)], m, 26)) for s in (1, -1)]
    p.append(cR([(1170, 319), (1275, 310.5), (1275, 323), (1172, 333)], Y, Y, 1.4, D, r=1))
    fr = cR([(1172, 335), (1200, 331), (1276, 325), (1292, 326), (1299, 336), (1306, 376), (1310, 384), (1300, 396), (1272, 424), (1188, 458), (1165, 466), (1150, 440), (1157, 420), (1150, 384), (1160, 372), (1190, 366)], Y - 2, Y - 2, 1.8, O_, r=2); p.append(fr)
    bt = [(1277, 302), (1275, 291), (1269, 283), (1264, 277), (1271, 271), (1290, 268), (1311, 270), (1319, 277), (1321, 303), (1319, 372), (1314, 466), (1310, 475), (1307, 478), (1304, 476), (1301, 468), (1294, 424), (1298, 404), (1306, 378), (1298, 334), (1289, 326), (1276, 325)]
    p.append(cq(bt, Y - .5, Y - .5, 4.2, O_, r=3)); p.append(cq([(1315, 272), (1329, 273), (1336, 279), (1337, 287), (1323, 325), (1320, 374), (1314, 466), (1309, 476), (1302, 477), (1308, 380), (1318, 330)], Y - 1.5, Y - 1.5, 2.2, M['pol'], r=3))
    PN = [(1192, 366), (1210, 361), (1222, 348), (1288, 341), (1294, 345), (1306, 380), (1303, 389), (1296, 395), (1218, 425), (1208, 418), (1198, 402)]
    for s in (1, -1):
        Z_ = Y + 1; pn = cq(PN, Z_, 2, .9, O_, r=2, y=s * (Z_ - 2)); p.append(pn); p += [ln(RP([(1193, 366.5), (1210.5, 361.6), (1222.5, 349), (1287, 342.3), (1292.6, 346)], Z_), s, Z_, E, .45), ln(RP([(1303, 389), (1296, 394), (1219, 424)], Z_), s, Z_ - .4, E, .3)]
        SC = [(1236, 356), (1240, 353.5), (1288, 349.5), (1290.5, 352), (1290.5, 378), (1236, 384.5), (1233.5, 382)]; p += pocketed(pn, SC, Z_, 1.6, s, M['scr']); p += [ln(RP(SC + [SC[0]], Z_), s, Z_ + .1, E, .5), ln(RP([(1239, 357), (1287, 353)], Z_ - 1.5), s, Z_ - 1.4, D, .5)]
        for q in ([(1221, 363), (1224.5, 362.6), (1223.5, 372), (1220, 372)], [(1220, 381.5), (1223, 381), (1223, 410), (1220, 411)]): p.append(plt(RP(q, Z_), s, Z_, B, .25)); p.append(rim(RP(q, Z_), s, Z_, .2))
        for q in ([(1208, 436.5), (1212, 432), (1243, 419.5), (1247, 421), (1244, 425), (1212, 439)], [(1257, 416), (1262, 411), (1270, 408), (1272.5, 410.5), (1268, 415), (1259, 419)]): p += [plt(RP(q, Y - 2), s, Y - 2, B, .3), rim(RP(q, Y - 2), s, Y - 2, .3)]
        p.append(ln(RP([(1190, 432.5), (1213, 428), (1296, 396.5)], Y - 2), s, Y - 2, E, .3)); p.append(ln(RP([(1187.5, 433), (1188, 456)], Y - 2), s, Y - 2, B, .5))
        for u, v, r in ((1284, 332, 1.6), (1316.5, 332.5, 2.4), (1300, 381, 1.3), (1251, 390, 1.0)): p += bl(u, v, (Y - .5) if u > 1310 else (Y - 2) if u == 1284 else Z_, s, r, .4, D)
        p.append(tfit('FU 7.62', (1231, 392), (1246, 389), Z_, s, B, 3)); p.append(tfit('0-2-4', (1276, 387), (1290, 384.5), Z_, s, B, 3))
        p += gear(1305, 306.5, 13, Y - .5, s, M['mrk2'], O_, .74); p.append(ln(RP([(1310, 272), (1315, 279), (1313, 291)], Y - 2), s, Y - 1.2, E, .4)); p.append(ln(RP([(1296, 330), (1301, 350), (1307, 374), (1321, 372.5)], Y - .5), s, Y - .5, B, .5))
        p += [ln(RP([(1172, 320.6), (1274, 312)], Y), s, Y, E, .45), plt(RP([(1171, 319.5), (1192, 318), (1192, 330), (1173, 332)], Y), s, Y, S, .3)] + bl(1184.5, 324, Y, s, 2.6, .5, S2)
        # pivot link
        LK = [(1160, 374), (1166, 369.5), (1200, 366), (1206, 369), (1208, 378), (1207, 386), (1202, 391.5), (1166, 396), (1159, 391), (1157, 382)]; Z2 = Z_ + 3; p.append(cq([(a - 7, b - .5) for a, b in LK], Z2 - 2.2, 2.4, 1.0, D, r=3, y=s * (Z2 - 4.6))); p.append(cq(LK, Z2, 2.4, 1.0, O2, r=3, y=s * (Z2 - 2.4))); p.append(ln(RP(LK + [LK[0]], Z2), s, Z2 - .5, E, .35)); p += bl(1171, 381.5, Z2, s, 4.2, .5, S2) + bl(1198.5, 379.5, Z2, s, 3.6, .5, S2)
    return J('Stock', [q for q in p if q])

GF = 14.4
def build_frame():
    O_, O2, D, B, E, W, S2, G = M['olv'], M['olw'], M['dk'], M['blk'], M['edg'], M['wht'], M['sup2'], M['pol']; p = []; Y = GF
    OL = [(938, 397), (1005, 395), (1028, 394), (1019, 406), (1015, 418), (1016, 428), (1021, 438), (1031, 444.5), (1050, 452), (1060, 456), (1066, 467), (1072, 471.5), (1112, 455), (1150, 439), (1157, 424), (1156, 404), (1151, 384), (1162, 383), (1190, 398), (1190, 458), (1186, 460), (1150, 474), (1092, 497), (1076, 506), (1043, 592), (1036, 596), (1030, 590), (1034, 552), (1006, 552), (1000, 510), (990, 462), (966, 462), (952, 451), (962, 445), (971, 432), (973, 418), (967, 407), (955, 402), (938, 403)]
    o = cq(OL, Y, Y, 3.4, O_, r=2)
    p.append(o); T = tree(o)
    # checkered backstrap filling the rear of the thumb hole (rounded front face)
    bk = hook([(1150, 380), (1156, 404), (1157, 424), (1140, 446), (1102, 462), (1072, 472)], [(1081, 382), (1087, 403), (1087, 418), (1081, 434), (1069, 446), (1055, 453)], 13, 2.6, G, 44); Tb = tree(bk); p.append(bk)
    for s in (1, -1): p.append(dots([(1108, 387), (1149, 384), (1155, 404), (1156, 424), (1149, 438), (1090, 463), (1074, 468), (1068, 460), (1096, 446), (1108, 425)], 0, s, M['pow'], 5, 1.05, .8, Tb))
    GP = [(998, 460), (1008, 450.5), (1012, 450), (1052, 472), (1059, 480), (1058, 492), (1042, 532), (1035, 538), (1014, 541), (1011, 536)]
    for s in (1, -1):
        p += pocketed(o, GP, Y, 1.6, s, G); p.append(dots(GP, Y - 1.4, s, M['pow'], 5, 1.2, 1.4)); p.append(ln(RP([(1009, 449.5), (1053, 472), (1060, 480)], Y), s, Y, E, .5))
        p += [lnC(T, [(1150, 440), (1073, 474.5), (1064, 468)], s, E, .5), lnC(T, [(1090, 498.5), (1185, 460)], s, B, .4), lnC(T, [(996, 462), (1010, 543), (1034, 541)], s, O2, .35)]
        for u, v, r in ((1050, 536, 2.4), (1039.5, 574, 2.4), (1174.5, 420.5, 2.8), (1172, 442, 1.4), (996, 424, 1.3), (993, 412, 1.0)): p += bl(u, v, Y, s, r, .4, D)
        q = [(1175, 437), (1181.5, 435.5), (1181.5, 455), (1175.5, 457)]; p += pocketed(o, q, Y, 3, s, B); qq = R_(1178.5, 441, Y - 1); p.append(yc(qq[0], qq[1], 1.7, s, Y - 4, Y - .3, S2, 16))
    # dark front strap and the hinge under it
    p.append(cq([(965, 462), (986, 461), (998, 510), (1010, 551), (985, 548), (981, 545)], -9, 10, 3.0, D, r=2)); p.append(cq([(992, 549), (1030, 549), (1031, 566), (1024, 577), (1016, 579), (1006, 575), (998, 567)], -8, 11, 2.6, G, r=2)); p.append(cq([(1003, 571), (1016, 577), (1029, 593), (1034, 597), (1032, 605), (1026, 603), (1016, 596), (1013, 587), (1005, 582)], -8, 11, 2.2, D, r=2))
    p.append(cq([(903, 402), (930, 399), (962, 396), (962, 408), (932, 411), (926, 408), (908, 408)], 11, 11, 1, B, r=1))
    # trigger ring: dark well with a rolled lip
    for s in (1, -1): p.append(strk([mir(at_px(a, b, 9.5), s) for a, b in ((950, 446), (960, 441.5), (967, 433), (970.5, 422), (969, 412), (962, 405), (950, 401.5), (938, 402.5))], 2.6, O2))
    return J('Frame', [q for q in p if q])

def build_foregrip():
    O_, O2, G, E, B, D = M['olv'], M['olw'], M['pol'], M['edg'], M['blk'], M['dk']; p = []
    c = [(872, 420), (871, 445), (876, 466), (888, 482), (906, 491), (926, 495), (944, 494)]; w = [21, 21.5, 22.5, 24, 23.5, 21, 17]     # centre line and half thickness (photo px) of the hook
    OUT = [(853, 420), (846.5, 452), (849, 472), (856, 488), (866, 501), (882, 511), (900, 516), (916, 517), (937, 513.5), (940, 507)]; IN = [(890, 424), (891, 448), (898, 461), (908, 468), (920, 472), (934, 473), (941, 476), (939, 481), (938, 489), (939.5, 497)]
    o = hook(OUT, IN, 11.0, 2.7, G, 44); T = tree(o); p.append(o)
    for s in (1, -1): p.append(dots([(862, 432), (888, 428), (890, 448), (897, 463), (910, 474), (940, 482), (941, 508), (915, 512), (886, 506), (866, 492), (857, 472), (856, 452)], 0, s, M['pow'], 5, 1.05, .9, T))
    for s in (1, -1): p += stud(T, 910, 497, s, 2.2, O2, B, .5, 18)
    IO = [(893, 436), (893, 449), (900, 462), (908, 463), (915, 454), (923, 443), (932, 441), (944, 446), (955, 444)]; IU = [(888, 438), (889, 452), (896, 468), (912, 477), (932, 474), (944, 466), (950, 463), (957, 462), (966, 461)]                # olive saddle rolling up into the trigger ring
    p.append(hook(IU, IO, 13.4, 2.8, O_, 36))
    p.append(cR([(862, 418), (905, 408), (893, 428), (890, 436), (862, 432)], 15, 15, 1.6, O_, r=2))
    return J('Foregrip', [q for q in p if q])

def build_mag():
    O_, O2, G, D, B, E, G2 = M['olv'], M['olw'], M['pol'], M['dk'], M['blk'], M['edg'], M['pow']; p = []; Y = 12.0
    OL = [(1084, 503), (1092, 499), (1176, 463), (1184, 461), (1190, 466), (1192, 476), (1195, 538), (1199, 542), (1213, 547.5), (1218, 555), (1212, 590), (1200, 620), (1192, 629), (1181, 633), (1168, 631), (1120, 621), (1050, 601), (1047, 598), (1080, 511)]
    o = cR(OL, Y, Y, 3.4, O_, r=4); T = tree(o); p.append(o)
    IN = [(1090, 512), (1096, 507), (1172, 475), (1179, 475), (1182, 482), (1184, 546), (1188, 551), (1210, 557), (1212, 563), (1206, 592), (1194, 619), (1184, 627), (1170, 628), (1122, 618), (1058, 600)]
    PD = [[(1092, 535), (1100, 528), (1104, 531), (1103, 550), (1094, 570), (1088, 573), (1075, 568), (1080, 555)], [(1110, 511), (1126, 503), (1131, 507), (1131, 545), (1121, 578), (1114, 582), (1102, 576), (1108, 560)], [(1135, 554), (1140, 552), (1155, 557), (1156, 564), (1150, 585), (1143, 590), (1126, 583)], [(1163, 560), (1181, 564), (1182, 570), (1176, 592), (1170, 596), (1155, 590)],
          [(1190, 568), (1206, 566), (1207, 572), (1195, 610), (1183, 625), (1172, 622), (1185, 585)], [(1070, 575), (1076, 574), (1087, 580), (1088, 585), (1080, 602), (1073, 602), (1062, 598)], [(1090, 600), (1110, 605), (1108, 611), (1085, 606)], [(1117, 607), (1137, 612), (1135, 617), (1113, 614)], [(1147, 614), (1165, 617), (1163, 623), (1142, 619)]]
    for s in (1, -1):
        Z_ = Y + 1.7; pn = cq(IN, Z_, 2, .8, G, r=2, y=s * (Z_ - 2)); p.append(pn); p.append(ln(RP([(1083, 510), (1092, 502), (1176, 466.5), (1183, 465)], Y - 1.5), s, Y - 1, E, .7))
        for q in PD: p += pocketed(pn, q, Z_, 1.0, s, B)[:1]; p.append(ln(RP(q + [q[0]], Z_), s, Z_, G2, .32)); p.append(dots([(a, b) for a, b in q], Z_ - .9, s, G2, 4.8, 1.15, 1.2))
        q = [(1093, 586), (1099, 583), (1130, 593), (1168, 601.5), (1172, 607), (1166, 611), (1120, 603), (1096, 592)]; p.append(ln(RP(q + [q[0]], Z_), s, Z_, G2, .35)); p.append(ln(RP([(1100, 586), (1130, 596), (1167, 604.5)], Z_), s, Z_, B, 1.0))
        p += gear(1159.5, 507.5, 20.5, Z_, s, M['mrk2'], G, .78); p.append(ln(RP(IN + [IN[0]], Z_), s, Y + .05, B, .5))
    q = zp(1197, 532, 0); p.append(cq([(1190, 523), (1198, 525), (1199.5, 533), (1197, 540), (1190, 540)], 7, 7, 1.2, D, r=1))
    p.append(cR([(1100, 500), (1170, 470), (1168, 452), (1110, 476)], 11, 11, 1.4, D, r=2))
    return J('Mag', [q for q in p if q])

def build_scope():
    S, S2, D, B, E, W = M['sup'], M['sup2'], M['dk'], M['blk'], M['edg'], M['wht']; p = []; za = zp(970, 217, 0); x = lambda px: xat(px, 221 - (px - 900) * .042, 0); R_1 = lambda px, py: abs(zp(px, py, 0) - za)
    rf, rm, rt = R_1(893, 191), R_1(935, 196), R_1(1040, 187); rf, rm, rt = rf + .5, rm + .9, rt - .6; print('SCOPE z', round(za, 1), 'r', round(rf, 1), round(rm, 1), round(rt, 1), 'x', round(x(880), 1), round(x(1062), 1))
    p.append(xtube('sf', [(U(x(880)), rf - 5), (U(x(880)), rf - 1.4), (U(x(883)), rf), (U(x(908)), rf), (U(x(909)), rf - .7), (U(x(911)), rf - .7), (U(x(912)), rf - .1), (U(x(917)), rf - .6), (U(x(934)), rm), (U(x(1001)), rm), (U(x(1006)), rm + 1.2), (U(x(1013)), rm + 1.2), (U(x(1015)), rt - .6), (U(x(1019)), rt), (U(x(1032)), rt), (U(x(1033)), rt - .8), (U(x(1035)), rt - .8), (U(x(1036)), rt), (U(x(1043)), rt - .2), (U(x(1043)), rt - 4.4), (U(x(1019)), rt - 5), (U(x(1001)), rm - 3), (U(x(934)), rm - 3), (U(x(900)), rf - 5), (U(x(880)), rf - 5)], 0, Vz(za), S, 60))
    p.append(ann(x(879.5), x(886), rf - 5.4, rf - 3.0, B, za, 52)); p.append(ann(x(881), x(950), rf - 6.4, rf - 4.8, B, za, 44)); p.append(xtube('se', [(U(x(1043)), rt - 4.6), (U(x(1043)), rt - 1.4), (U(x(1045)), rt - .3), (U(x(1053)), rt - 1.0), (U(x(1054.5)), rt - 2.4), (U(x(1054.5)), rt - 4.6), (U(x(1043)), rt - 4.6)], 0, Vz(za), M['pol'], 56))
    p += [drum(x(891), x(893), rf - 5.2, M['lns'], za, 44), drum(x(1046), x(1044), rt - 4.7, M['lns'], za, 44), ann(x(1032.4), x(1035.6), rt - 2, rt - .5, B, za, 52), ann(x(1006), x(1013), rm, rm + 1.5, D, za, 52)]
    # maker marks round the bell, dial block, turrets
    for s in (1, -1):
        for k, t in enumerate('3x-9x40'): q = at3(x(905), (rf + .08) * math.cos(-.55 + .16 * k), za + (rf + .08) * math.sin(-.55 + .16 * k)); q.y *= s; p.append(strk([q + Vector((a, 0, b)) for a, b in ((1.2, 0), (-1.0, .3))], .3, W)) if t != 'x' else None
        p.append(strk([at3(x(917), s * (rf - .5) * math.cos(t), za + (rf - .5) * math.sin(t)) for t in [-.9 + .2 * i for i in range(11)]], .25, B))
        bx_ = cq([(951, 196), (973, 194), (977, 199), (977, 206), (952, 209)], rm + .6, 3.2, .8, D, r=1, y=s * (rm - 2.6)); p.append(bx_); p.append(plt(RP([(953, 197), (973, 195.4), (973, 202), (953, 203.5)], rm + .6), s, rm + .6, S, .25)); p.append(tfit('ZERO', (959, 202), (972, 200.8), rm + .8, s, W, 4))
    zt = za + rm - 1; xc = x(978)
    p.append(lathe3(at3(xc, 0, zt), at3(xc, 0, zt + 4), [(0, 9), (1, 9)], D, 32)); T1 = at3(xc, 0, zt + 3.4); up = Vector((0, 0, 1)); hh = max(5, R_1(978, 182.5) - rm - 2.4); p.append(lathe3(T1, T1 + up * hh, [(0, 9.4), (.1, 10), (.8, 10), (1, 8.8)], D, 40))
    for k in range(20): a = k * math.pi / 10; d = Vector((math.cos(a), math.sin(a), 0)); p.append(lathe3(T1 + d * 10 + up * .8, T1 + d * 10 + up * hh * .82, [(0, .8), (1, .8)], S2, 6))
    xs_ = xat(1002, 221, rm + 9); P0 = at3(xs_, rm - 2, za); P1 = at3(xs_, rm + 9.5, za); p.append(lathe3(P0, P1, [(0, 7.8), (.5, 7.8), (.55, 9.2), (.94, 9.2), (1, 8.4)], D, 40)); f = P1
    for k in range(22): a = k * math.pi / 11; d = Vector((math.cos(a), 0, math.sin(a))); p.append(lathe3(P0 + (P1 - P0) * .58 + d * 9.2, P0 + (P1 - P0) * .92 + d * 9.2, [(0, .7), (1, .7)], S2, 6))
    p += [strk([f + Vector((8.3 * math.cos(t * math.pi / 16), .05, 8.3 * math.sin(t * math.pi / 16))) for t in range(33)], .4, E), lathe3(f - Vector((0, .3, 0)), f + Vector((0, .5, 0)), [(0, 6.6), (1, 6.4)], S2, 32), strk([f + Vector((2.6, .7, 4.2)), f + Vector((-2.2, .7, -4.4))], .8, B)]
    p.append(lathe3(at3(xs_, rm - 6, za), at3(xs_, rm + 2.2, za), [(0, 10.6), (.8, 10.4), (1, 9.4)], S, 40)); p.append(lathe3(at3(xs_, -rm + 2, za), at3(xs_, -rm - 3.4, za), [(0, 8), (.7, 8), (1, 7)], D, 32))
    return J('Scope', [q for q in p if q])

def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('hrn_' + n, a, b, **{**dict(metal=.6, rough=.45, wear='#a9a69a', edge=1.4, scratch=.7, dirt=.8, patch=.4, pits=.2, rust=.0), **k}, seed=sd); G_ = dict(edge=0, scratch=0, dirt=0, patch=0)
    img = bpy.data.images.load(os.path.join(_d, 'refcam', 'hrn_wear.png')); img.colorspace_settings.name = 'Non-Color'; O0 = at3(0, 0, 0)
    def chips(ka, kb, c1, c2):
        def f(nt, c):
            x, y, z = nt.sub(c['x'], O0.x), nt.math('ABSOLUTE', c['y']), nt.sub(c['z'], O0.z); q = [nt.add(nt.add(nt.add(nt.mul(x, float(CAM.X[i])), nt.mul(y, float(CAM.Y[i]))), nt.mul(z, float(CAM.Z[i]))), float(CAM.T[i])) for i in range(3)]
            u = nt.math('DIVIDE', nt.add(nt.mul(nt.math('DIVIDE', q[0], q[2]), CAM.f), CAM.pp[0]), 1365.0); v = nt.sub(1.0, nt.math('DIVIDE', nt.add(nt.mul(nt.math('DIVIDE', q[1], q[2]), CAM.f), CAM.pp[1]), 768.0))
            t = nt.node('ShaderNodeTexImage', image=img, extension='CLIP'); nt.set(t.inputs['Vector'], nt.comb(u, v, 0.0)); s_ = nt.node('ShaderNodeSeparateColor'); nt.set(s_.inputs[0], t.outputs[0]); ch, ru = nt.mr(s_.outputs[0], .15, .7), nt.mr(s_.outputs[1], .15, .8)
            ny = nt.math('ABSOLUTE', nt.sep(nt.node('ShaderNodeNewGeometry').outputs['Normal'])[1]); k = nt.mr(ny, .35, .6)
            return {'base': nt.mixc(nt.mul(nt.mul(ru, kb), k), nt.mixc(nt.mr(c['n_med'], .3, .7), lin(c1), lin(c2)), lin('#25231b')), 'wearadd': nt.mul(nt.mul(ch, ka), k)}
        return f
    M['olv'] = W_('olv', '#5b5943', '#4c4a38', 86501, metal=.2, rough=.52, wear='#99968a', wear_metal=.5, wear_rough=.42, edge=1.5, scratch=.5, dirt=.9, patch=.15, custom=chips(.75, .8, '#5b5943', '#4d4b39'))
    M['olw'] = W_('olw', '#4d4a38', '#403e2f', 86502, metal=.25, rough=.5, wear='#8f8c7e', edge=1.3)
    M['trs'] = W_('trs', '#8a8984', '#72716d', 86503, metal=.8, rough=.42, wear='#bdbcb6', edge=1.7, scratch=1.0, patch=.5)
    M['sup'] = W_('sup', '#8e8c87', '#72706b', 86504, metal=.82, rough=.32, wear='#c2c0ba', edge=1.6, scratch=1.0, dirt=1.0, patch=.5)
    M['sup2'] = W_('sup2', '#69645b', '#554f47', 86505, metal=.85, rough=.4, wear='#a8a59c', edge=1.4, scratch=.9, dirt=.9)
    M['stl'] = W_('stl', '#7f7e7a', '#676661', 86506, metal=.85, rough=.38, wear='#bfbdb6', edge=1.5); M['rcv'] = W_('rcv', '#5a5a57', '#4a4a48', 86507, metal=.65, rough=.44, wear='#8d8c86', edge=1.5, scratch=.8)
    M['dk'] = W_('dk', '#3a3936', '#2d2c2a', 86508, metal=.5, rough=.5, wear='#6d6b65', edge=1.2, scratch=.6); M['blk'] = W_('blk', '#0e0e0e', '#0a0a0a', 86509, metal=.3, rough=.62, wear='#2c2c2a', edge=.3, dirt=.4)
    M['pol'] = W_('pol', '#262522', '#1f1e1c', 86510, metal=.05, rough=.68, wear='#4c4a45', edge=.9, scratch=.4, pits=0); M['pow'] = W_('pow', '#474640', '#3a3934', 86511, metal=.1, rough=.6, **G_)
    M['edg'] = W_('edg', '#aaa89e', '#8c8a80', 86512, metal=.7, rough=.38, edge=.3, scratch=.4, dirt=.6); M['mrk'] = W_('mrk', '#a39f8d', '#8d8a79', 86513, metal=.05, rough=.6, edge=0, scratch=1.0, dirt=.9, patch=0); M['mrk2'] = W_('mrk2', '#8f8b74', '#7d7a66', 86514, metal=.05, rough=.6, edge=0, scratch=1.0, dirt=.9, patch=0)
    M['wht'] = W_('wht', '#c9c7ba', '#b3b1a4', 86515, metal=.05, rough=.55, edge=0, scratch=.8, dirt=.5, patch=0); M['scr'] = W_('scr', '#15110c', '#110e0a', 86516, metal=.1, rough=.25, **G_); M['lens'] = simple('hrn_lens', '#0a1218', rough=.06); M['lns'] = W_('lns', '#0b1016', '#080b10', 86517, metal=.2, rough=.08, **G_); energy('amb', '#ff9a20', 1.1)
    M['st2'] = M['sup2']; M['gd2'] = M['sup2']; M['pin'] = M['dk']; M['gun'] = M['dk']; M['gy2'] = M['sup2']
    O = {}
    for n, f in (('Suppressor', build_suppressor), ('Barrel', build_barrel), ('Hand', build_hand), ('Truss', build_truss), ('SideRail', build_siderail), ('Guard', build_guard), ('Cowl', build_cowl), ('Receiver', build_receiver), ('Stock', build_stock), ('Frame', build_frame), ('Foregrip', build_foregrip), ('Mag', build_mag), ('Scope', build_scope)): O[n] = f(); O[n].name = n; print('PART', n, len(O[n].data.polygons), flush=True)
    gl = [tfit('A 30/120', (1240, 374), (1283, 370), 14.15, s, M["amb"], 15) for s in (1, -1)]; O['Glow'] = join('Glow', [g for g in gl if g]); O['Glow'].name = 'Glow'
    tp = [cR([(932, 398), (948, 398), (950, 408), (944, 420), (941, 432), (938, 441), (933, 440), (934, 425), (932, 410)], 4, 4, 1.2, M['dk'], r=1)]
    for s in (1, -1): tp.append(ln(RP([(936, 402), (938, 420), (936, 436)], 4), s, 4, M['edg'], .3))
    O['Trigger'] = join('Trigger', [o for o in tp if o]); O['Trigger'].name = 'Trigger'
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(xat(px, py, y), 1), round(zp(px, py, y), 1))
    pr('SIGHT', 1062, 213); pr('GRIP', 1020, 480); pr('TRIG', 942, 420); pr('FORE', 640, 455); pr('HOOK', 900, 500); pr('MAG', 1130, 560)
    tri_report(O)
    return finish(O, 'HomeRunner', {}, {'Mag': P3(*R_(1130, 520, 0)), 'Trigger': P3(*R_(941, 399, 0))})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 24) if o.name.split('.')[0] in ('Hand', 'Truss', 'Guard', 'Cowl', 'Receiver', 'Stock') else _nrm0(o, 55) if o.name.split('.')[0] == 'Foregrip' else _nrm0(o, *a, **k)
