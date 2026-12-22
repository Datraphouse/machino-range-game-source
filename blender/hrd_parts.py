_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'refcam', 'hrd_vp.py'), encoding='utf8').read().split('if __name__')[0]); BV_ = PY0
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
# HARDLINER parts (exec'd by build_hrd.py; game id cga, build id hrd). Traced from gridded zooms of Common Grade/Hardliner.jpg through refcam/hrd_vp.py.
# Bore axis z = 0 at the muzzle (x = 0), rear = -x, near flank = +y. Bodies are half-sections lofted along the gun (body()), every decal is draped onto the real skin (drape()).
from mathutils.bvhtree import BVHTree
MP = 1.35
def xs(px, py=304.5): return xat(px, py, 0)
def zs(px, py): return zc_(px, py)
def tube_px(pxa, pxb, pyc, rpx, m, n=44, e=.8): return drum(xs(pxa, pyc), xs(pxb, pyc), rpx / MP, m, zs((pxa + pxb) / 2, pyc), n, e)
def ring_px(pxa, pxb, pyc, r0px, rpx, m, n=44, e=.8): return ann(xs(pxa, pyc), xs(pxb, pyc), r0px / MP, rpx / MP, m, zs((pxa + pxb) / 2, pyc), n, e)
def _dk(P_, i, hw, kd):                                                    # depth of the silhouette at outline point i: near face where the outline faces the way near things shift, far face otherwise
    n = len(P_); A2 = sum(P_[k][0] * P_[(k + 1) % n][1] - P_[(k + 1) % n][0] * P_[k][1] for k in range(n)); o_ = 1 if A2 > 0 else -1
    a, b = P_[i - 1], P_[(i + 1) % n]; tx, ty = b[0] - a[0], b[1] - a[1]; L = math.hypot(tx, ty) or 1; x, z = CAM.at_y(P_[i][0], P_[i][1], 0); p0, p1 = CAM.proj(x, 0, z), CAM.proj(x, 10, z); sh = ((p1[0] - p0[0]) / .6, (p1[1] - p0[1]) / .6)
    return hw * max(-1.0, min(1.0, (ty / L * o_ * sh[0] - tx / L * o_ * sh[1]) * kd))
def sil(P_, hw, kd=2.5): return [tuple(CAM.proj(*(lambda q: (q[0], hw, q[1]))(CAM.at_y(p[0], p[1], _dk(P_, i, hw, kd))))[:2]) for i, p in enumerate(P_)]
def holeQ(P_, hw, kd=2.5): return [CAM.at_y(p[0], p[1], -_dk(P_, i, hw, kd)) for i, p in enumerate(P_)]
def body(ST, m, b=.7):                                                     # ST = [(photo x, [(half width mm, photo row), ...top to bottom])] -> closed chamfered shell
    V = []; k = len(ST[0][1]); n = 2 * k
    for px, H in ST:
        ym = max(q[0] for q in H); r = (H[0][1] + H[-1][1]) / 2; x = CAM.at_y(px, r, ym if ST[0][0] < px else ym)[0]
        A = [(x, w, CAM.at_y(px, row, w)[1]) for w, row in H]; V += [tuple(at3(*q)) for q in A] + [tuple(at3(q[0], -q[1], q[2])) for q in A[::-1]]
    F = [tuple(range(n))[::-1], tuple(range(n * (len(ST) - 1), n * len(ST)))] + [(n * s + i, n * s + (i + 1) % n, n * (s + 1) + (i + 1) % n, n * (s + 1) + i) for s in range(len(ST) - 1) for i in range(n)]
    o = _mesh('bd', V, F, m); return mat(bevel(o, b, 1), m) if b else o
def bvh(*os):
    V, F = [], []
    for o in os:
        k = len(V); V += [v.co.copy() for v in o.data.vertices]; F += [[i + k for i in p.vertices] for p in o.data.polygons]
    return BVHTree.FromPolygons(V, F)
def drape(T, os, y0, h=0.0, rows=()):                                      # slide flat side decals (built on the plane |y| = y0) onto the skin T; rows = photo rows of the skin's creases
    out = []
    for o in [q for q in os if q]:
        if len(o.data.vertices) == 0: continue
        b_ = bmesh.new(); b_.from_mesh(o.data)
        for r in rows:
            z = Z(Vz(CAM.at_y(900, r, y0)[1])); bmesh.ops.bisect_plane(b_, geom=b_.verts[:] + b_.edges[:] + b_.faces[:], plane_co=(0, 0, z), plane_no=(0, 0, 1), dist=1e-5)
        for v in b_.verts:
            s = 1 if v.co.y > 0 else -1; q = T.ray_cast(Vector((v.co.x, s * 200, v.co.z)), Vector((0, -s, 0)))[0]
            if q is not None and abs(q.y) > 4: v.co.y = s * (abs(q.y) + abs(v.co.y) - y0 + h)
        b_.to_mesh(o.data); b_.free(); out.append(o)
    return out
def P2(P_, s, y, m, t=.5): return plt(RP(P_, y), s, y + t * .5, m, t)
def L2(P_, s, y, m, r=.35, n=6):                                           # engraved line with enough points to follow a crease
    Q = [P_[0]]
    for a, b in zip(P_, P_[1:]): Q += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(1, n + 1)]
    return strk([V3(u, v, s * (y + .02)) for u, v in RP(Q, y)], r, m)
def bx(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def pill(x0, y0, x1, y1, n=6):
    r = (y1 - y0) / 2; c = (y0 + y1) / 2
    return [(x1 - r + r * math.sin(math.pi * k / n), c - r * math.cos(math.pi * k / n)) for k in range(n + 1)] + [(x0 + r - r * math.sin(math.pi * k / n), c + r * math.cos(math.pi * k / n)) for k in range(n + 1)]
def bolt(px, py, r, s, y, m=None, h=1.6):                                 # flanged cap screw: ring, sunk head, hex socket (r in photo px)
    q = R_(px, py, y); m = m or M['stl']; r = r / MP
    return [yc(q[0], q[1], r, s, y - 1.5, y + h * .6, m, 24), yc(q[0], q[1], r * .74, s, y - 1, y + h * .62 + .05, M['blk'], 24), yc(q[0], q[1], r * .6, s, y - 1, y + h, M['stl'], 24), yc(q[0], q[1], r * .3, s, y, y + h + .1, M['blk'], 6)]
def thru(o, P_, y=0.0, w=80.0): cut(o, yprism(Qy(P_, y), -w, w, M['blk']))
def YP_(P_, s, y, m, h=.35): return yprism(Qy(P_, y), s * (y - .3), s * (y + h), m)
def thruQ(o, hw, P_, w=80.0): cut(o, yprism(holeQ(P_, hw), -w, w, M['blk']))
def teeth(L, y0, y1, hw, m): return [cq([(a, y0), (b, y0), (b, y1), (a, y1)], hw, hw, .8, m, r=.6) for a, b in L]
def gear_px(cx, cy, r0, r1, n, a0, a1, y, s, m):                            # toothed half ring as one outline
    P_ = []; st = (a1 - a0) / n
    out = []; at_ = lambda r, a: (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
    for k in range(n):
        for f0, f1, r in ((0, .25, r1 - 4), (.25, .5, r1), (.5, .75, r1), (.75, 1, r1 - 4)):
            a, b = a0 + st * (k + f0), a0 + st * (k + f1); out.append(yprism(Qy([at_(r0, a), at_(r, a), at_(r, b), at_(r0, b)], y), s * (y - .3), s * (y + .35), m))
    return out

def build_barrel():
    S, S2, O_, D, B = M['stl'], M['st2'], M['olv'], M['dk'], M['blk']; p = []; ax = 305.2
    mz = tube_px(25, 40, ax, 23, D, 44, 2.0); cut(mz, drum(xs(20), xs(39), 7.2, B, 0, 28)); 
    for a in range(4): c_ = gbox('ms', xs(33), xs(20), -2.6, 2.6, 8, 30); c_.data.transform(Matrix.Rotation(math.pi / 2 * a, 4, 'X')); cut(mz, c_)      # muzzle castellations
    p.append(mz); p.append(ring_px(27, 31, ax, 10.5, 14, S2, 32, .3))
    for r in (296, 313): p.append(ring_px(28 + (r > 300) * 4, 29.5 + (r > 300) * 4, ax, 20, 23.4, B, 44, .1))
    p.append(ring_px(37, 60, ax, 10, 26.6, S, 48, 1.4)); p.append(ring_px(59.5, 61.5, ax, 20, 26.9, S2, 48, .3)); p.append(ring_px(39, 41, ax, 20, 27.0, D, 48, .2))
    p.append(tube_px(61, 224, ax, 24.6, S, 56))
    p.append(ring_px(62.5, 64.5, ax, 20, 25.0, D, 48, .2)); p.append(ring_px(218, 222, ax, 20, 25.8, D, 48, .3))
    p.append(ring_px(224, 248, ax, 20, 31.4, S, 56, 2.2)); p.append(ring_px(243, 246.5, ax, 20, 32.0, S2, 56, .4)); p.append(ring_px(228, 230, ax, 20, 31.9, D, 56, .3))
    a, b = xs(247), xs(546)
    ob = xtube('sh', [(U(a), 0), (U(a), 28.6 / MP), (U(b), 34.2 / MP), (U(b), 0)], 0, Vz(0), O_, 56)
    for k in range(8):                                                       # eight long flutes with rounded ends
        c_ = yprism([(q[0], q[1]) for q in [(xs(274) - 3.5 + 3.5 * math.cos(math.pi / 2 + math.pi * j / 6) * -1, 3.4 * math.sin(math.pi / 2 + math.pi * j / 6)) for j in range(7)] + [(xs(534) + 3.5 - 3.5 * math.cos(math.pi / 2 - math.pi * j / 6), -3.4 * math.sin(math.pi / 2 - math.pi * j / 6)) for j in range(7)]], 16.2, 40, B)
        c_.data.transform(Matrix.Translation((0, 0, -Z(PY0))) if abs(Z(PY0)) > 1e-6 else Matrix()); c_.data.transform(Matrix.Rotation(math.pi / 4 * k, 4, 'X')); cut(ob, c_)
    p.append(ob); p.append(drum(xs(270), xs(538), 17.0, B, 0, 48))
    for k in range(8):                                                       # worn flute lips
        for e in (-1, 1):
            t = math.pi / 4 * k; L = []
            for u in (282, 400, 526):
                r = (28.6 + 5.6 * (u - 247) / 299) / MP + .05; w = e * 3.6; q = math.sqrt(r * r - w * w); L.append(at3(xs(u), q * math.cos(t) - w * math.sin(t), q * math.sin(t) + w * math.cos(t)))
            p.append(mat(tube_path('fl', L, .28, M['olw'], 5), M['olw']))
    p.append(ring_px(546, 570, ax, 20, 40.4, S, 60, 2.2)); p.append(ring_px(549, 552, ax, 20, 40.9, S2, 60, .4)); p.append(ring_px(556, 558, ax, 20, 40.8, D, 60, .2)); p.append(ring_px(543, 547, ax, 20, 36.5, D, 60, .5))
    return J('Barrel', [o for o in p if o])

HGY, RY, FY = 27.0, 25.0, 29.0
def build_handguard():
    O_, O2, S, D, B, W, E = M['olv'], M['olw'], M['stl'], M['dk'], M['blk'], M['wht'], M['edg']; Y = HGY; p = []; RW = (238, 252, 292, 328, 344)
    H = lambda t: [(11, t - 1), (15, t + 2), (17.5, 252), (Y, 292), (Y, 328), (18.5, 360.5)]
    o = body([(566.5, [(11, 250), (14, 251), (17.0, 253), (Y - .6, 292), (Y - .6, 328), (18, 360)]), (585, H(236)), (720, H(233.5)), (866, H(231)), (873, [(11, 246), (15, 247), (17.5, 252), (Y, 292), (Y, 328), (18.5, 360.5)]), (889, [(11, 246), (15, 247), (17.5, 252), (Y, 292), (Y, 328), (18.5, 360.5)])], O_, .3)
    T = bvh(o)
    HP = [(662, 258), (701, 258), (713, 266), (740, 300), (742, 312), (740, 332), (722, 354), (677, 354), (669, 344), (690, 324), (727, 323), (732, 318), (726, 298), (690, 298), (662, 268)]
    hx = []
    for r, (y, xx, d) in enumerate(((264, range(5), 0), (270.5, range(4), 15), (277.5, range(5), 0))):
        for i in xx:
            c = 739 + 30 * i + d + (3 if r == 2 and i == 0 else 0); rx, ry = (6.9, 5.6); hx.append([(c + rx * math.cos(math.pi / 3 * k), y + ry * math.sin(math.pi / 3 * k) / .87) for k in range(6)])
    for i in range(4): c = 754 + 30 * i; hx.append([(c - 7, 283), (c - 4, 279.5), (c + 4, 279.5), (c + 7, 283)])
    webs = []
    for s in (1, -1):
        w_ = P2([(717, 258), (721, 255.5), (868, 254), (872, 260), (871, 285), (732, 286)], s, Y, O_, 2.0)
        for q in hx: cut(w_, yprism(Qy(q, Y), s * (Y - 9), s * (Y + 9), B))
        webs += drape(T, [w_], Y, -.9, RW); q = [(729, 257.5), (866, 256.5), (867, 283), (735, 284)]; sidecut(o, RP(q, Y), Y - 14, s)
        p.append(P2(q, s, Y - 14, B, .6))                                                                       # dark cavity behind the honeycomb
    p += webs
    for P_ in (pill(584, 340, 667, 352.5), pill(751, 338, 820, 350.5)): thru(o, P_, 21.0)                              # two see-through slits
    for s in (1, -1):
        q = [(594, 305), (612, 301.5), (722, 301), (729, 306), (730, 316), (724, 319), (600, 319), (594, 315)]; sidecut(o, RP(q, Y), Y - 5, s); p.append(P2(q, s, Y - 5, D, .5))
        p.append(cast(RP([(618, 303.5), (720, 302.5), (723, 306), (723, 315), (720, 318), (618, 318.5), (615, 311)], Y), 2.6, 1.2, M['gun'], r=2, y=s * (Y - 1.6)))   # sprung latch lever
        for k in range(8): p.append(P2(bx(619 + 3.2 * k, 304, 620.6 + 3.2 * k, 318), s, Y + .8, S, .7))                    # its thumb serrations
        p.append(P2(bx(642.5, 303, 646, 318.5), s, Y + .8, M['st2'], .5))
        q = [(783, 299.5), (842, 300), (847, 304), (847, 318), (843, 321), (783, 320.5)]; sidecut(o, RP(q, Y), Y - 2.2, s); p.append(P2(q, s, Y - 2.2, O_, .4)); p += [L2([(783, 299.5), (842, 300), (847, 304), (847, 318)], s, Y, B, .45), L2([(847, 318), (843, 321), (783, 320.5)], s, Y, O2, .3)]
    p.append(o); p.append(cq([(580, 344.8), (826, 343.5), (826, 353), (580, 354)], 12, 12, .8, B, r=1))
    for s in (1, -1):
        d = [P2(HP, s, Y, O_, 1.7)]                                                                              # raised hook plate round the latch
        d += [L2(HP + [HP[0]], s, Y + 1.7, O2, .3), L2([(660, 257), (660, 269), (688.5, 299)], s, Y + .2, B, 1.1), L2([(690, 299.6), (726, 299.6)], s, Y + .3, B, .8), L2([(669, 346), (689, 326)], s, Y + .2, B, .7)]
        p += drape(T, d, Y, 0, RW)
        d = [L2([(601, 253), (601, 267), (606, 273), (661, 273)], s, Y, B, .4), L2([(603, 253), (603, 266), (607, 271.5), (661, 271.5)], s, Y, O2, .25), L2([(633, 277), (652, 302)], s, Y, B, .35), L2([(659, 276), (677, 301)], s, Y, B, .35), L2([(652, 322), (633, 344)], s, Y, B, .35),
             L2([(567, 293), (661, 293)], s, Y, O2, .3), L2([(742, 290.5), (884, 288)], s, Y, O2, .35), L2([(568, 328), (668, 328)], s, Y, O2, .22), L2([(742, 328), (884, 328)], s, Y, O2, .22), L2([(568, 252), (884, 252)], s, Y, O2, .22),
             L2([(716, 258), (720, 254.8), (868, 253.4), (873, 260), (872, 286), (731, 287), (716, 258)], s, Y, B, .35), L2([(584, 353.5), (667, 353.5)], s, Y, O2, .3), L2([(752, 351.5), (820, 351.5)], s, Y, O2, .3),
             L2([(584, 238), (720, 236), (866, 233.5)], s, Y, O2, .25)]
        for a, b in ((772, 813), (821, 862)):                                                                  # amber status lights in dark frames
            d += [P2(pill(a, 237.5, b, 248.5), s, Y, D, .5), P2(pill(a + 2.5, 239.5, b - 2.5, 246.5), s, Y + .3, M['led'], .5)]
        for k, (a, b) in enumerate(((830, 873), (830, 860), (830, 852), (830, 853))):                              # worn micro print (illegible in the photo)
            for j in range(int((b - a) / 3)): d.append(P2(bx(a + 3 * j, 337.5 + 4.6 * k, a + 3 * j + (1.2 if (j * 7 + k) % 3 else 2.1), 339.8 + 4.6 * k), s, Y, M['mic'], .2))
        p += drape(T, d, Y, 0, RW)
        p += drape(T, bolt(761, 243.5, 4.2, s, Y, S, 1.0), Y, -.2)
        p += bolt(870.5, 309, 9.6, s, Y)
    return J('Handguard', [o for o in p if o])

def build_foregrip():
    """hollow rail bracket under the handguard + the short rail behind it"""
    O_, O2, S, D, B = M['olv'], M['olw'], M['stl'], M['dk'], M['blk']; p = []; Y = 11.0
    F = [(557, 357), (742, 359.5), (747, 366), (748, 384), (731, 418), (721, 427), (590, 427), (576, 424), (564, 413), (564, 386), (546, 384), (546, 371)]
    f = cR(F, Y, Y, 2.0, O_, r=3); thru(f, [(583, 377), (700, 377), (716, 384), (718, 412), (580, 412), (575, 405), (575, 384)]); p.append(f)
    p.append(cR([(566, 408), (720, 408), (718, 422), (580, 422)], Y + 2, Y + 2, 1.5, O_, r=2))                               # lower rail bar
    p += teeth([(579, 588), (596, 605), (614, 623), (631.5, 640), (649, 657.5), (666.5, 675.5)], 418, 428, Y + 3.5, O_)
    p.append(cR([(582, 361), (710, 361), (710, 369.5), (582, 369.5)], Y + 2, Y + 2, 1.5, D, r=2)); p += teeth([(595.5, 605.5), (622, 632), (648, 658.5), (674.5, 684)], 368, 376.5, Y + 3.2, D)
    for s in (1, -1):
        p += bolt(562, 374, 8.2, s, Y) + bolt(731, 372, 8.0, s, Y)
        p += [ln(RP([(717, 418), (728, 414)], Y), s, Y, O2, .3), ln(RP([(570, 411), (716, 411)], Y + 2), s, Y + 2, O2, .25), P2(bx(584, 364, 708, 368), s, Y + 2, B, .3)]
    p.append(cR([(751, 358), (884, 358), (884, 371), (760, 371), (751, 363)], 13, 13, 2.0, O_, r=2))                         # rear lower rail
    p.append(cR([(754, 364), (800, 364), (800, 376.5), (762, 376.5)], 12, 12, 1.5, D, r=2))
    p += teeth([(804, 811.5), (820, 831), (835.5, 846.5), (851, 862), (866, 877)], 364, 376.5, 14, D)
    for s in (1, -1): p += [ln(RP([(754, 363), (884, 363)], 13), s, 13, O2, .3)]
    return J('Foregrip', [o for o in p if o])

def build_bipod():
    S, S2, D, B, O_ = M['stl'], M['st2'], M['dk'], M['blk'], M['olv']; p = []; yl = 21.0
    for s in (1, -1):
        def dr(a, b, c0, r, m, e=.8, n=36, y=yl):                             # leg tubes lie along x beside the bracket
            o = drum(xat(a, c0, y), xat(b, c0, y), r / MP, m, zat(a, c0, y), n, e); o.data.transform(Matrix.Translation((0, s * y, 0))); return o
        p += [dr(373.5, 384, 404, 13.5, B, 3.5), dr(379, 389, 404, 17, S, 1.4), dr(377, 379.5, 404, 14.6, S2, .3), dr(388, 404, 403, 16.4, S, .6), dr(403, 406, 403, 17, S2, .3), dr(405, 424, 402.5, 15.8, S), dr(423, 427, 402.5, 16.4, S2, .4)]
        p += [dr(426, 545, 400.5, 14.6, S), dr(540, 558, 399.5, 20.4, S, 1.6), dr(546, 548, 399.5, 20.9, D, .2), dr(553, 555, 399.5, 20.8, S2, .2), dr(557, 660, 400.5, 13.6, S)]
        p += [dr(655, 678, 398, 20.8, S, 2.4), dr(660, 662.5, 398, 21.3, D, .2), dr(671, 673, 398, 21.2, S2, .2), dr(676, 684, 398, 15, D)]
        p.append(dr(432, 658, 388.5, 4.2, D, .4, 16))                                                              # return-spring rod above the leg
        for a, b, t in ((389, 395, 382.5), (406, 414, 382.5), (418, 432.5, 380)): p.append(cast(RP([(a, t), (b, t), (b, 391.5), (a, 391.5)], yl), 4.2, .7, S, r=1, y=s * yl))   # catch lugs
        p.append(P2(bx(420, 382, 431, 384.5), s, yl + 4.1, S2, .3))
        HN = [(678, 384), (707, 385), (714, 390), (717.5, 400), (714, 410), (706, 414), (678, 410)]
        p.append(cast(RP(HN, yl + 6), 3.0, .9, S2, r=2, y=s * (yl + 5))); p += bolt(703.5, 400, 6.4, s, yl + 7.6, S, 1.8)     # pivot cheek
        p.append(cast(RP([(684, 383), (694, 375), (712, 372), (714, 384), (717, 400), (716, 436), (706, 437), (690, 427), (684, 412)], yl - 2), 4.0, 1.2, S, r=2, y=s * (yl - 3)))   # swivel fork
        p.append(ln(RP([(688, 420), (704, 430)], yl + 1), s, yl + 1, S2, .3)); p.append(cast(RP([(704, 428), (717, 427), (717, 437.5), (704, 437.5)], yl - 2), 5.0, 1.0, D, r=1, y=s * (yl - 3)))
    p.append(cq([(686, 374), (712, 374), (712, 420), (690, 420)], 19, 19, 1.5, D, r=2))                                    # cross block through the bracket
    return J('Bipod', [o for o in p if o])

def build_receiver():
    O_, O2, S, D, B, W, E = M['olv'], M['olw'], M['stl'], M['dk'], M['blk'], M['wht'], M['edg']; Y, F = RY, FY; p = []; RW = (249, 258, 273, 284)
    R = lambda t, b, c=284: [(12, t), (16.5, t + 2.5), (18.5, t + 10), (Y, c), (Y, b - 7), (21, b)]
    o = body([(966, R(248, 341)), (1139, R(249, 341)), (1142, R(249, 330)), (1162, R(249, 329)), (1186, R(249, 311)), (1251, R(247, 311)), (1264, R(252, 311, 285)), (1274, R(264, 310, 287)), (1279, R(279, 305, 294))], O_, .35); T = bvh(o)
    q = bx(1161, 255, 1224, 278); 
    for s in (1, -1): sidecut(o, RP(q, Y), 9.0, s); p.append(P2(q, s, 9.0, B, .5))                                       # ejection port
    for P_ in (bx(1250.5, 276, 1256, 288), pill(1242, 294, 1248, 303)):
        for s in (1, -1): sidecut(o, RP(P_, Y), 17, s); p.append(P2(P_, s, 17.0, B, .4))
    p.append(o); p.append(cq([(1128, 324), (1168, 322), (1150, 348), (1128, 348)], 17, 17, 1.2, O_, r=1))
    SN = [(1035, 261), (1111, 259.5), (1121, 284), (1117, 293), (1048, 294.5), (1040, 286)]; MD = [(1040, 302), (1116, 300.5), (1121, 307), (1116, 319), (1028, 319.5)]
    for s in (1, -1):
        d = [P2(SN, s, Y, O_, 1.0), L2(SN + [SN[0]], s, Y + 1, O2, .3), P2(MD, s, Y, M['ol2'], 1.0), L2(MD + [MD[0]], s, Y + 1, O2, .3)]    # raised S/N and MODEL plates
        d += [P2([(985, 264), (1029, 263), (1036, 270), (1040, 283), (985, 284)], s, Y, O_, .7), L2([(985, 264), (1029, 263), (1036, 270), (1041, 285)], s, Y + .7, O2, .25), L2([(988, 284.5), (1040, 284.5)], s, Y + .7, O2, .35)]
        d += [L2([(995, 315), (1012, 288.5), (1033, 288.5), (1017, 315), (995, 315)], s, Y, B, .35), L2([(1119, 297), (1126, 289), (1149, 289), (1136, 307)], s, Y, B, .35), L2([(1113, 259), (1124, 288), (1119, 299), (1141, 329)], s, Y, B, .45)]
        d += [P2([(981, 321), (1118, 321), (1123, 311), (1138, 329.5), (981, 329.5)], s, Y, M['gun'], .6), L2([(980, 320.5), (1118, 320.5)], s, Y + .4, B, .4), P2([(1001, 332), (1138.5, 331), (1138.5, 340), (1005, 340.5)], s, Y, O_, 1.0), L2([(1118, 332), (1138, 331.5)], s, Y + 1, O2, .3)]
        d += [L2([(1125, 283), (1152, 283)], s, Y, O2, .3), L2([(1230, 282), (1262, 282.5)], s, Y, O2, .3), L2([(1190, 308), (1270, 307)], s, Y, B, .4), L2([(988, 254), (1140, 252)], s, Y, B, .3)]
        PT = [(1156, 249.5), (1227, 249.5), (1230, 254), (1230, 276), (1227, 280.5), (1155, 281), (1150, 275), (1151, 255)]
        fr = P2(PT, s, Y, O_, 3.0); cut(fr, yprism(Qy(q, Y), s * (Y - 9), s * (Y + 9), B)); d += [fr, L2([(1158, 252), (1226, 252), (1228, 256), (1228, 278)], s, Y + 3, O2, .3)]       # ejection port frame
        p += drape(T, d, Y, 0, RW)
    t = [tfit('S/N: DX-6784-C', (1043, 272), (1110, 271), Y + 1, 1, W, 8), tfit('MODEL-CGA UTIL', (1044, 310), (1112, 309), Y + 1, 1, W, 8)]; p += drape(T, t, Y, .9, RW)
    # front block with the gear emblem
    G = lambda a, w=0: [(13, a), (18, a + 2), (20, 252), (F - w, 274), (F - w, 327), (F - 3 - w, 332)]
    f = body([(880, G(247, 3)), (883, G(247)), (974, G(248)), (985, G(256, 2)), (989, [(13, 262), (17, 264), (19, 266), (F - 5, 285), (F - 5, 302), (F - 6, 310)])], O_); 
    for s in (1, -1): sidecut(f, RP([(910, 249), (961, 248), (963, 263), (912, 263.5)], F), 20.0, s)
    p.append(f); T = bvh(f)
    for s in (1, -1):
        d = [L2([(884, 274), (972, 273), (986, 283)], s, F, O2, .35), L2([(892, 319), (896, 326), (905, 328.5), (968, 328.5)], s, F, O2, .3), L2([(912, 264), (963, 263.5)], s, F, O2, .3), P2(pill(914, 251.5, 956, 260), s, F, D, .6), P2(pill(916, 253, 954, 258.5), s, F + .3, M['led'], .6)]
        d += gear_px(939, 301, 13.2, 19.5, 7, -4, 184, F, s, W)                                                     # half gear
        d.append(YP_([(934.8, 303), (932, 298), (931.4, 293), (934, 289.5), (934.4, 293), (936.6, 296), (941.4, 296), (943.6, 293), (944, 289.5), (946.6, 293), (946, 298), (943.2, 303), (945, 312), (939, 325.5), (933, 312)], s, F, W))     # horned mask + blade
        for e in (-1, 1): d += [P2([(939 + e * 3, 325), (939 + e * 17, 308), (939 + e * 8, 313), (939 + e * 7, 303.5), (939 + e * 5.5, 303.5)], s, F, W, .3)]
        d += [P2([(936, 299), (938.4, 300.5), (936, 301.6)], s, F + .3, D, .25), P2([(942, 299), (939.8, 300.5), (942, 301.6)], s, F + .3, D, .25), L2([(939, 303), (939, 321)], s, F + .3, D, .18)]
        p += drape(T, d, F, 0, (252, 274))
    # dark accessory block under it
    p.append(cR([(885, 333), (1000, 332), (1001, 340), (974, 345), (973, 368), (964, 376), (893, 377), (884, 366)], F - 2, F - 2, 2.2, M['gun'], r=2)); p.append(cq([(885, 333), (999, 332), (999, 338), (898, 343)], F + .5, F + .5, 1.2, O_, r=1))
    for s in (1, -1):
        for a, b in ((899, 915), (921, 943), (950, 968)): p.append(cast(RP([(a, 344), (b, 344), (b + 1, 372), (a - 2, 372)], F - 2), 1.6, .8, D, r=1.5, y=s * (F - 1.6)))
        p.append(P2(bx(928, 347, 935, 368), s, F - .2, B, .3)); p.append(P2([(936, 347), (943, 347), (941, 356), (936, 360)], s, F - .1, S, .5)); p.append(ln(RP([(900, 342.6), (916, 342.6)], F - .2), s, F - .2, O2, .3))
    return J('Receiver', [o for o in p if o])

def build_rail():
    D, S, B, O2 = M['gun'], M['stl'], M['blk'], M['edg']; p = []
    p.append(cR([(867, 236), (1020, 236), (1150, 231.5), (1233, 229.5), (1247, 249.5), (870, 249.5)], 13.0, 13.0, 1.6, D, r=1))
    fr = [(868.5 + 15 * k, 879 + 15 * k) for k in range(11)]; p += teeth(fr, 229.8, 240, 11.5, D)
    md = [(1036 + 14.4 * k, 1046 + 14.4 * k) for k in range(8)]; p += teeth(md, 228.0, 240, 11.5, D)
    rr = [(1154, 1165), (1168.5, 1179.5), (1183.5, 1194), (1197.5, 1208.5), (1213, 1229)]; p += teeth(rr, 225.2, 236, 11.5, D)
    for s in (1, -1): p += [ln(RP([(870, 240), (1238, 239.5)], 13), s, 13, B, .4), ln(RP([(870, 247), (1241, 247)], 13), s, 13, O2, .2)]
    for a in (905, 1005, 1170, 1210):
        for s in (1, -1): p += scr(a, 244, 13, s, 1.6)
    return J('Rail', [o for o in p if o])

def build_lower():
    O_, O2, S, D, B, W = M['olv'], M['olw'], M['stl'], M['dk'], M['blk'], M['wht']; Y = 23.0; p = []
    MW = [(983, 343), (1139, 339), (1139, 420.5), (1119, 420.5), (1090, 411), (1068, 404.5), (992, 405), (988, 396), (980, 378), (973, 366), (973, 352)]
    o = cS(MW, Y, Y, 2.4, O_, r=4); PN = [(1013, 353), (1124, 351.5), (1127, 355), (1127, 404), (1121, 410), (1105, 405), (1068, 391), (1016, 394), (1011, 389), (1011, 356)]
    for s in (1, -1):
        sidecut(o, RP(PN, Y), Y - 1.8, s); p += [P2(PN, s, Y - 1.8, O_, .3), ln(RP(PN + [PN[0]], Y), s, Y, O2, .32), ln(RP([(1014, 397), (1068, 395), (1104, 408.5), (1122, 413)], Y), s, Y, O2, .22), ln(RP([(988, 350.5), (1130, 347)], Y), s, Y, O2, .25), ln(RP([(1131.5, 348), (1131.5, 408)], Y), s, Y, B, .35)]
        p += bolt(989.5, 357, 9.4, s, Y); q = R_(1131.5, 413.5, Y); p.append(yc(q[0], q[1], 2.2, s, Y - .5, Y + .25, B, 14))
        p += [ln(RP([(1012, 389), (1012, 356), (1014, 354), (1124, 352.5)], Y), s, Y, B, .5)]
    p.append(o); p.append(cq([(985, 335), (1136, 333), (1136, 352), (985, 352)], 18, 18, 1.0, D, r=1)); p.append(cq([(979, 378), (990, 378), (990, 404), (980, 400)], Y - 4, Y - 4, 1.5, D, r=1))
    p.append(tfit('MASS-PRODUCTION UNIT', (1018, 364.5), (1118.5, 363), Y - 1.0, 1, W, 9)); p.append(tfit('CAL: 12.7mm E-AUTO', (1018.5, 377), (1104, 376), Y - 1.0, 1, W, 9))
    # trigger housing + guard
    Yt = 17.0; TH = [(1139, 372), (1163, 344), (1180, 338), (1284, 338), (1276, 346), (1262, 360), (1252, 369), (1217, 371), (1214, 418), (1141, 418)]
    t = cR(TH, Yt, Yt, 1.8, O_, r=3); thruQ(t, Yt, [(1153, 372.5), (1191, 372), (1199, 378), (1201, 394), (1195, 406), (1190, 409.5), (1155, 410), (1147, 401), (1146, 381)]); p.append(t)
    for s in (1, -1):
        p += [ln(RP([(1153, 411.4), (1190, 411), (1197, 406)], Yt), s, Yt, O2, .3), ln(RP([(1140, 371), (1212, 368.5)], Yt), s, Yt, O2, .25), P2(bx(1204, 378, 1210, 398), s, Yt, M['ol2'], .3)]
        q = R_(1204, 409, Yt); p.append(yc(q[0], q[1], 1.7, s, Yt - .5, Yt + .3, B, 12))
        q = R_(1233, 352, Yt); p += [yc(q[0], q[1], 6.0, s, Yt - 1, Yt + 3.2, S, 28), yc(q[0], q[1], 4.6, s, Yt, Yt + 3.6, M['st2'], 28)]           # takedown pin
        p.append(cast(RP(pill(1236, 347.5, 1258.5, 356), Yt), 1.5, .5, S, r=1, y=s * (Yt + 1)))
    p.append(cR([(1126, 419), (1138, 419), (1145.5, 440), (1143.5, 444), (1135, 442)], 7, 7, 1.2, D, r=1.5))                 # mag release paddle
    for s in (1, -1): p += [ln(RP([(1131, 424), (1140, 441)], 7), s, 7, S, .35)]
    return J('Lower', [o for o in p if o])

def build_stock():
    O_, O2, S, D, B, R_b, G, W = M['olv'], M['olw'], M['stl'], M['dk'], M['blk'], M['rub'], M['pol'], M['wht']; Y = 16.0; p = []
    H = lambda t, b=339: [(8, t), (13, t + 2), (Y, t + 11), (Y, b - 8), (13.5, b - 1), (12, b)]
    o = body([(1262, H(273)), (1345, H(271.5)), (1500, H(267.5)), (1541, H(267.5))], O_); p.append(o)
    p.append(cR([(1139, 342), (1158, 331), (1182, 311), (1280, 310), (1280, 338), (1180, 339), (1160, 347), (1140, 372)], 19.5, 19.5, 1.8, O_, r=2))                    # beam root under the receiver
    p.append(cR([(1512, 330), (1541, 326), (1541, 451), (1533, 453.5), (1515, 451)], Y, Y, 2.0, O_, r=2))                       # rear upright
    T = bvh(o)
    for s in (1, -1):
        d = [L2([(1278, 284), (1352, 282)], s, Y, O2, .3), L2([(1182, 333), (1512, 331)], s, Y, O2, .22), L2([(1379, 309.5), (1333, 310), (1331, 313), (1331, 319), (1333, 321.5), (1381, 321)], s, Y, O2, .35), P2(bx(1333, 311.5, 1378, 320), s, Y, M['ol2'], .25), L2([(1509, 269), (1514, 280), (1499, 305), (1488, 306)], s, Y, B, .45), L2([(1516, 280), (1538, 279.5)], s, Y, O2, .4)]
        p += drape(T, d, Y, 0, (278.5, 282.5)); p += bolt(1529.5, 304.5, 5.6, s, Y, S, .9)
        p += [ln(RP([(1537, 270), (1541, 280), (1540, 400), (1533, 452)], Y), s, Y, B, .4), ln(RP([(1525, 335), (1526, 440)], Y), s, Y, O2, .3)]
        for k, (a, b) in enumerate(((1177, 1239), (1177, 1234), (1177, 1202))):
            for j in range(int((b - a) / 3)): p.append(P2(bx(a + 3 * j, 316.4 + 5 * k, a + 3 * j + (1.2 if (j * 5 + k) % 3 else 2.1), 318.8 + 5 * k), s, 19.5, M['mic'], .2))        # micro print
    # cheek riser
    CK = [(8, 0), (15, 3), (20.5, 14)]
    c = cS([(1341, 269.5), (1346, 261), (1355, 255), (1420, 253), (1494, 251.5), (1503, 256), (1506, 265), (1505, 280), (1479, 320), (1471, 326), (1398, 328.5), (1390, 324), (1358, 286), (1352, 272)], 21, 21, 3.0, R_b, r=5); p.append(c); T = bvh(c)
    for s in (1, -1):
        TX = [(1452, 281), (1489, 280.5), (1470, 315), (1452, 315)]; d = [P2(TX, s, 21, B, .4)]
        for i in range(10):
            for j in range(9):
                a, b = 1455 + 4.6 * i + (j % 2) * 2.3, 284 + 4 * j
                if a < 1493 - (b - 281) * .56 - 6 and b < 313: d.append(P2([(a - 1.7, b), (a, b - 1.6), (a + 1.7, b), (a, b + 1.6)], s, 21.4, R_b, .7))
        d += [L2([(1358, 279), (1500, 277)], s, 21, M['pow'], .25), L2([(1392, 322), (1400, 325.5), (1470, 323.5), (1477, 318)], s, 21, M['pow'], .22)]; p += drape(T, d, 21, 0)
    p.append(cR([(1358, 268), (1370, 268), (1404, 320), (1394, 320)], 17.8, 17.8, 1.0, B, r=1))
    # recoil pad
    b = cS([(1532, 267), (1566, 268), (1575, 272), (1579, 281), (1577, 300), (1571, 352), (1571, 395), (1575, 420), (1575, 438), (1570, 452), (1565, 456.5), (1526, 453), (1532, 400)], 19, 19, 2.6, R_b, r=4)
    p.append(b); T = bvh(b)
    for s in (1, -1): p += drape(T, [L2([(1555, 273), (1555, 390), (1548, 448)], s, 19, B, .5), L2([(1558, 273), (1558, 390), (1551, 448)], s, 19, M['pow'], .22), L2([(1558, 420), (1573, 419)], s, 19, B, .3)], 19)
    for k in range(17): a = 1578 - min(k, 9) * .8 + max(0, k - 12) * .5; p.append(cR([(a - 7, 296 + 7 * k), (a - .2, 296 + 7 * k), (a - .2, 300 + 7 * k), (a - 7, 300 + 7 * k)], 14, 14, .5, B, r=.8))
    return J('Stock', [o for o in p if o])

def build_grip():
    G, B, S, W, L_ = M['pol'], M['blk'], M['stl'], M['wht'], M['pow']; Y = 15.0; p = []
    GP = [(1209, 368), (1244, 365), (1253, 352), (1264, 340), (1276, 332), (1516, 332), (1516, 451.5), (1398, 433), (1392, 435), (1306, 495), (1270, 515), (1257, 520), (1250, 518), (1247, 511), (1251, 500), (1246, 486), (1231, 457), (1221, 446), (1220, 440), (1221, 432), (1217, 421), (1211, 417.5)]
    o = cS(GP, Y, Y, 3.4, G, r=4)
    HL = [(1283, 359), (1346, 358), (1352, 364), (1372, 393), (1374, 400), (1370, 410), (1319, 449), (1310, 451), (1301, 449), (1279, 405), (1270, 396), (1267, 385), (1269, 373), (1275, 364)]
    H2 = [(1431, 418), (1435, 415), (1491, 413), (1493, 430), (1488, 432.5), (1433, 424)]
    for P_ in (HL, H2): thruQ(o, Y, P_)
    SR = [(1391, 348), (1395, 346.5), (1504, 345), (1505, 387), (1500, 390), (1470, 390), (1464, 386), (1462, 364), (1400, 364), (1394, 359)]
    PN = [(1243, 417), (1264, 418), (1277, 428), (1290, 461), (1286, 480), (1272, 499), (1251, 503), (1246, 486), (1234, 460), (1230, 440), (1236, 424)]
    for s in (1, -1): sidecut(o, RP(SR, Y), Y - 6, s); p.append(P2(SR, s, Y - 6, B, .4))
    p.append(o); wy = lambda x: x
    for s in (1, -1):
        p.append(cast(RP(pill(1411, 347.5, 1470, 363), Y), 2.6, .8, G, r=1.5, y=s * (Y - 2.6)))                                 # adjuster slide
        for k in range(8): p.append(P2(bx(1418 + 3.2 * k, 349, 1419.7 + 3.2 * k, 361.5), s, Y, B, .4))
        p.append(P2(bx(1476, 350, 1500, 385), s, Y - 5.6, M['dk'], .4)); p += [ln(RP(SR + [SR[0]], Y), s, Y, L_, .28)]
        bz = inset(HL, 7) if False else [(1278, 352), (1349, 351), (1358, 359), (1380, 390), (1383, 400), (1378, 413), (1322, 456), (1310, 459), (1295, 455), (1272, 409), (1262, 398), (1260, 384), (1262, 370), (1269, 359)]
        p.append(ln(RP(bz + [bz[0]], Y), s, Y, L_, .3)); p.append(cast(RP(PN, Y - 2), 1.8, .8, M['pnl'], r=4, y=s * (Y - .4)))              # textured palm panel
        for i in range(17):
            for j in range(28):
                a, b = 1231 + 3.6 * i + (j % 2) * 1.8, 420 + 3.0 * j
                if pin_(a, b, inset(PN, 3)): p.append(P2([(a - 1.0, b), (a, b - 1.0), (a + 1.0, b), (a, b + 1.0)], s, Y + 1.4, G, .5))
        p.append(ln(RP(PN + [PN[0]], Y), s, Y + .2, L_, .25))
        p += [ln(RP([(1415, 431), (1418, 408), (1424, 402), (1505, 400), (1514, 396)], Y), s, Y, B, .4), ln(RP([(1419, 409), (1425, 403.5), (1512, 401)], Y), s, Y, L_, .22), ln(RP([(1514, 344), (1514, 396)], Y), s, Y, B, .4), ln(RP([(1509, 346), (1508, 376)], Y), s, Y, B, .35)]
        for P_ in ([(1343, 456), (1371, 433), (1377, 434), (1376, 440), (1348, 460), (1343, 460)], [(1285, 502), (1303, 490), (1305, 493), (1288, 506)]): p += [P2(P_, s, Y, M['ol2'], .3), ln(RP(P_ + [P_[0]], Y), s, Y + .1, L_, .25)]
        w = .42; z = Y + .1; zz = Y + 2.0                                                                       # etched glyphs
        for Q in ([(1227, 381), (1238, 381), (1232, 389), (1227, 397), (1239, 397)], [(1230, 381), (1239, 389), (1239, 396)], [(1254, 380), (1244, 388), (1254, 396)], [(1244, 380), (1247, 385)]): p.append(ln(RP(Q, Y), s, z, W, w))
        for Q in ([(1255, 432), (1261, 429), (1259, 437), (1254, 437), (1266, 437)], [(1262, 430), (1264, 436)], [(1265, 446), (1260, 456), (1270, 455), (1265, 446)], [(1260, 458), (1273, 457.5)], [(1268, 467), (1278, 474), (1277, 464), (1271, 466)], [(1269, 475), (1278, 474)]): p.append(ln(RP(Q, Y), s, zz, W, w))
        p.append(ln(RP([(1224, 400), (1236, 408), (1254, 407)], Y), s, Y, L_, .3)); p.append(ln(RP([(1259, 503), (1270, 501)], Y), s, Y, B, .4))
    p.append(cR([(1257, 505), (1270, 505), (1274, 513), (1262, 519), (1255, 517.5), (1253, 511)], Y + 1.2, Y + 1.2, 1.8, G, r=3))   # flared heel
    return J('Grip', [o for o in p if o])

def pin_(x, y, P):
    c = False
    for i in range(len(P)):
        (a, b), (e, f) = P[i][:2], P[i - 1][:2]
        if (b > y) != (f > y) and x < (e - a) * (y - b) / (f - b + 1e-9) + a: c = not c
    return c

def rrs(hw, z0, z1, rt, rb, n=7, hw1=None):                                # rounded section in the (y, z) plane: half width hw (hw1 at the top), radii at top / bottom
    hw1 = hw if hw1 is None else hw1; Q = []
    for sx, cz, r, w, a0 in ((1, z1, rt, hw1, 0), (-1, z1, rt, hw1, 90), (-1, z0, rb, hw, 180), (1, z0, rb, hw, 270)):
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n); Q.append((sx * (w - r) + r * math.cos(a), cz + (-r if a0 < 180 else r) + r * math.sin(a)))
    return Q
def xprism(Q, x0, x1, m):                                                 # extrude a (y, z) section along the bore
    n = len(Q); V = [tuple(at3(x, y, z)) for x in (x0, x1) for y, z in Q]
    return _mesh('xp', V, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m)
def xframe(Qo, Qi, x0, x1, m): o = xprism(Qo, x0, x1, m); cut(o, xprism(Qi, x0 + 40 * (1 if x0 > x1 else -1), x1 - 40 * (1 if x0 > x1 else -1), m)); return o
def xdisc(x0, x1, y, z, r, m, n=28, e=.5): o = drum(x0, x1, r, m, z, n, e); o.data.transform(Matrix.Translation((0, y, 0))); return o
def crom(P, k=6):                                                         # smooth open curve through photo points
    out = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for j in range(k): t = j / k; out.append(tuple(.5 * (2 * p1[c] + (p2[c] - p0[c]) * t + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t * t + (3 * p1[c] - p0[c] - 3 * p2[c] + p3[c]) * t ** 3) for c in (0, 1)))
    return out + [P[-1]]

def build_optic():
    """open holographic sight: thin one-piece shroud, big clear window, slim electronics housing, battery tube across the front, quick-release clamp"""
    O_, O2, S, S2, D, B, W, G = M['olv'], M['olw'], M['stl'], M['st2'], M['dk'], M['blk'], M['wht'], M['gun']; Y = 23.0; p = []; X_ = lambda px: xs(px, 170); Zr = lambda r: zs(1090, r)
    # shroud + housing in one skin: side silhouette x rounded section, then hollowed to a thin wall
    FR_ = crom([(1057, 121.5), (1058.5, 135), (1058, 150), (1053, 164), (1044, 175), (1040, 186)]); RR = crom([(1126, 121.5), (1128.5, 128), (1128.5, 141), (1133, 154), (1143, 164), (1148.5, 176), (1150.5, 198), (1153, 224)])
    o = yprism(Qy(FR_[::-1] + RR + [(1147, 227), (1106, 227), (1096, 219), (1040, 219)]), -40, 40, O_)
    cut(o, xprism(rrs(Y, Zr(232), Zr(121.5), 8.5, 3, hw1=Y - .8), X_(1000), X_(1200), B), op='INTERSECT')
    wi = lambda g=0.0, r=6.0: rrs(Y - 3.0 - g, Zr(171) + g, Zr(121.5) - 2.8 - g, r, 3.0, hw1=Y - 3.6 - g)
    cut(o, xprism(wi(), X_(1000), X_(1200), B)); bevel(o, .45, 2); T = bvh(o); p.append(o)
    p.append(xframe(wi(-.25), wi(.55), X_(1068), X_(1122), B))                                                              # matt black lining
    for u in (1066, 1119): p.append(xframe(wi(-.25), wi(1.5, 5.0), X_(u), X_(u + 3.2), D))                                  # window holders
    p.append(xframe(wi(1.3, 5.0), wi(2.0, 4.6), X_(1069.5), X_(1070.8), M['amb']))                                           # amber edge of the glass
    # raked front bezel standing ahead of the shroud
    bz = xframe(rrs(Y - 1.6, Zr(180), Zr(122.2), 8, 3, hw1=Y - 2.2), wi(.8), X_(1010), X_(1075), G)
    cut(bz, yprism(Qy(crom([(1041, 121), (1040, 132), (1037.5, 146), (1032.5, 160), (1025, 172), (1022, 182)]) + crom([(1034, 182), (1039, 170), (1044, 156), (1047.5, 142), (1050, 121)])), -40, 40, B), op='INTERSECT'); p.append(bevel(bz, .3, 1))
    p.append(xframe(rrs(Y - 2.2, Zr(172), Zr(122.6), 7.6, 3, hw1=Y - 2.8), wi(-.1), X_(1046), X_(1064), B))                    # shadow gap between bezel and shroud
    for s in (1, -1): sidecut(p[-1], RP([(1040, 129), (1066, 129), (1066, 160), (1052, 168), (1040, 168)], Y), 12.0, s)                 # open flank: the lens edge shows from the side
    # window floor: emitter hump and sight-line groove
    p.append(cR([(1046, 168.5), (1062, 165), (1078, 168.5), (1078, 176), (1046, 176)], 9, 9, 1.0, B, r=2)); p.append(P2(bx(1066, 167.4, 1071, 169), 1, 9, M['amb'], .3))
    p.append(cq([(1040, 170.8), (1140, 170.8), (1140, 178), (1040, 178)], Y - 4, Y - 4, .5, B, r=1))
    for k in range(5): p.append(cq([(1098 + 5 * k, 169.8), (1100 + 5 * k, 169.8), (1100 + 5 * k, 172), (1098 + 5 * k, 172)], 13, 13, .3, D, r=.4))   # anti-glare steps
    # rear face: two round push buttons, latch, screws (what you see while aiming)
    xr = X_(1150); zb = Zr(197)
    p.append(xprism(rrs(17.5, Zr(216), Zr(181), 3, 3), X_(1140), X_(1153.2), G))
    for y_, up in ((-9.2, 1), (9.2, -1)):
        p += [xdisc(X_(1150), X_(1154.6), y_, zb, 6.6, D, 32), xdisc(X_(1150), X_(1156.6), y_, zb, 5.0, S, 32, .9)]
        z_ = lambda q: zb + up * q; x_ = X_(1156.8); V = [tuple(at3(x_ + dx, y_ + a, z_(b))) for dx in (.8, -.35) for a, b in ((-2.6, -1.5), (0, 2.4), (2.6, -1.5))]; p.append(_mesh('ar', V, [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], B))
    p.append(xprism(rrs(2.0, zb - 6, zb + 6, .8, .8, 3), X_(1150), X_(1155), D)); p.append(xprism(rrs(9, Zr(214.5), Zr(208.5), 1, 1, 3), X_(1150), X_(1155.4), S))
    for y_ in (-15, 15):
        for r_ in (184.5, 212.5): p += [xdisc(X_(1150), X_(1154.4), y_, Zr(r_), 1.7, S2, 14, .3), xdisc(X_(1150), X_(1154.8), y_, Zr(r_), .75, B, 6, .1)]
    # battery tube across the front with screw caps
    q = R_(1000, 199, 0)
    for s in (1, -1):
        p += [yc(q[0], q[1], 15.4, s, -.2, 17.0, G, 48), yc(q[0], q[1], 16.3, s, 16.6, 18.0, D, 48), yc(q[0], q[1], 16.0, s, 17.8, 22.4, O_, 48), yc(q[0], q[1], 13.6, s, 22.2, 23.0, O_, 48), yc(q[0], q[1], 10.6, s, 22.6, 23.15, M['ol2'], 40)]
        for k in range(28): a = 2 * math.pi * k / 28; c_ = (q[0] + 16.0 / MMPX * math.cos(a), q[1] + 16.0 / MMPX * math.sin(a)); p.append(yc(c_[0], c_[1], .75, s, 18.2, 22.0, M['ol2'], 6))   # grip flutes on the cap
        a_ = .5; u_, v_ = math.cos(a_) * 9 / MMPX, math.sin(a_) * 9 / MMPX; nx, ny = -math.sin(a_) * 1.2 / MMPX, math.cos(a_) * 1.2 / MMPX
        p.append(plt([(q[0] - u_ + nx, q[1] - v_ + ny), (q[0] + u_ + nx, q[1] + v_ + ny), (q[0] + u_ - nx, q[1] + v_ - ny), (q[0] - u_ - nx, q[1] - v_ - ny)], s, 23.2, B, .4))              # coin slot
    for k in (-9, 0, 9): p.append(yc(q[0], q[1], 15.9, 1, k - 1, k + 1, D, 48))                                              # ribs on the tube
    nk = yprism(Qy([(1002, 182), (1022, 178), (1048, 173), (1048, 217), (1022, 219), (1002, 215)]), -40, 40, O_); cut(nk, xprism(rrs(16.0, Zr(222), Zr(170), 5, 3), X_(980), X_(1080), B), op='INTERSECT'); p.append(bevel(nk, .5, 1))
    # flank details
    for s in (1, -1):
        d = [L2([(1062, 160), (1100, 159.5), (1131, 159.5)], s, Y, O2, .22), L2([(1050, 173), (1046, 182), (1045, 214)], s, Y, B, .4), L2([(1044, 217), (1096, 217), (1107, 225)], s, Y, B, .45)]
        d += [P2([(1105, 197), (1144, 196), (1147, 199), (1147, 213), (1144, 216.5), (1108, 217), (1104, 213)], s, Y, D, .6), L2([(1108, 217.8), (1144, 217.2)], s, Y, O2, .28)]
        for a in (1108, 1128):
            d.append(P2(bx(a, 200, a + 15, 213), s, Y + .5, G, 1.6))
            for i in range(4):
                for j in range(3): d.append(P2(bx(a + 2 + 3 * i, 202 + 3.4 * j, a + 3.7 + 3 * i, 203.8 + 3.4 * j), s, Y + 2.0, S2, .3))
        q2 = R_(1132, 180, Y); d += [yc(q2[0], q2[1], 7.8, s, Y - 1, Y + .7, O_, 32), yc(q2[0], q2[1], 6.0, s, Y - 1, Y + .8, B, 28), yc(q2[0], q2[1], 5.2, s, Y - 1, Y + 1.7, S, 28)]; d.append(P2([(1127.5, 176.5), (1129, 175.3), (1136.5, 183.5), (1135, 184.7)], s, Y + 1.7, B, .3))
        d += bolt(1054, 210.5, 5.6, s, Y, S, .8) + bolt(1093, 210, 5.6, s, Y, S, .8); d.append(P2(bx(1066, 186, 1092, 187.2), s, Y, M['mic'], .2)); d.append(P2(bx(1066, 190, 1084, 191.2), s, Y, M['mic'], .2))
        p += drape(T, d, Y, 0)
    # quick-release rail clamp
    p.append(cR([(1024, 217), (1148, 220), (1147, 239), (1032, 239), (1024, 233)], 14, 14, 1.2, D, r=1.5))
    p.append(cR([(1061, 219), (1097, 219), (1107, 226), (1147, 226.5), (1147, 237), (1061, 238)], 18, 18, 1.2, O_, r=1.5)); p.append(cR([(1043.5, 220), (1061, 220), (1061, 241), (1043.5, 241)], 20, 20, 1.6, O_, r=1.5))
    q3 = R_(1052, 231, 20); p += [yc(q3[0], q3[1], 4.6, 1, 19, 23.5, S, 28), yc(q3[0], q3[1], 5.2, 1, 19.5, 21.0, D, 28), plt([(q3[0] - 5, q3[1] - 1), (q3[0] + 5, q3[1] - 1), (q3[0] + 5, q3[1] + 1), (q3[0] - 5, q3[1] + 1)], 1, 23.7, B, .4), yc(q3[0], q3[1], 4.0, -1, 19, 22.5, S, 6)]
    p.append(cast(RP([(1062, 224), (1084, 223.5), (1087, 227.5), (1084, 231.5), (1062, 231)], 19), 1.8, .7, S, r=1.5, y=19.2))   # throw lever
    for s in (1, -1): p += [ln(RP([(1059, 223), (1059, 239)], 20), s, 20, O2, .3)] + scr(1135, 232, 18, s, 1.8)
    global GLASS_; GLASS_ = xprism(wi(1.4, 5.0), X_(1069.6), X_(1070.6), M['amb'])
    return J('Optic', [o for o in p if o])

def build_mag():
    O_, O2, D, B = M['olv'], M['olw'], M['dk'], M['blk']; Y = 16.0; p = []
    o = cS([(989, 396), (1123, 396), (1123, 491), (989, 475)], Y, Y, 2.2, O_, r=2)
    for s in (1, -1):
        q = [(1035, 392), (1049, 392), (1049, 472.5), (1035, 470.5)]; sidecut(o, RP(q, Y), Y - 1.6, s); p += [P2(q, s, Y - 1.6, M['ol2'], .3), ln(RP([(1035, 404), (1035, 470.5), (1049, 472.5), (1049, 404)], Y), s, Y, O2, .3)]
        q = [(1103, 424), (1107, 424), (1107, 484), (1101, 483)]; sidecut(o, RP(q, Y), Y - 1.0, s); p += [P2(q, s, Y - 1.0, D, .3), ln(RP([(1107.5, 426), (1107.5, 484)], Y), s, Y, O2, .25)]
        p += [ln(RP([(998, 405), (998, 475)], Y), s, Y, B, .45), ln(RP([(995.5, 405), (995.5, 474.5)], Y), s, Y, O2, .25), ln(RP([(1050, 450), (1062, 457)], Y), s, Y, O2, .2), ln(RP([(1010, 430), (1012, 418)], Y), s, Y, O2, .2)]
    p.append(o); p.append(cS([(986, 473.5), (1122, 490), (1126.5, 495), (1125, 499), (1119, 499), (990, 481), (985.5, 477)], Y + 2, Y + 2, .8, O_, r=1.5))
    for s in (1, -1): p += [ln(RP([(990, 477.6), (1124, 495)], Y + 2), s, Y + 2, B, .35), ln(RP([(989, 475.4), (1122, 492)], Y + 2), s, Y + 2, O2, .25)]
    p.append(cR([(1000, 386), (1112, 386), (1112, 398), (1000, 398)], 11, 11, 1.5, D, r=1))
    for k in range(3): o_ = drum(xs(1004 + 0 * k, 384), xs(1100, 384), 6.0, M['brs'], zs(1050, 384 + 0 * k) - 2, 24, .8); p.append(o_) if k == 0 else bpy.data.objects.remove(o_)
    p.append(xtube('blt', [(U(xs(1004, 384)), 0), (U(xs(996, 384)), 2.6), (U(xs(1005, 384)), 5.6), (U(xs(1005, 384)), 0)], 0, Vz(zs(1050, 384) - 2), M['brs'], 24))
    return J('Mag', [o for o in p if o])

def build_bolt():
    S, S2, B = M['stl'], M['st2'], M['blk']; p = []
    p.append(cR([(1163, 257), (1222, 256.5), (1222, 276), (1163, 276.5)], 12.5, 12.5, 1.2, M['gun'], r=1))                      # bolt carrier in the port
    for s in (1,):
        p.append(cast(RP(pill(1164.5, 262, 1206, 273.5), 19), 7.5, 1.4, S, r=2, y=s * 18.5)); p.append(P2(pill(1169, 266, 1198, 270), s, 26.0, M['dk'], .4))
        p.append(cast(RP([(1206, 253.5), (1213, 257), (1222, 266), (1221, 271), (1212, 278.5), (1206, 276), (1203, 268)], 22), 9.0, 3.2, S, r=1.5, y=s * 23.5)); p.append(ln(RP([(1207, 256), (1212, 266), (1212, 277)], 32), s, 32.4, S2, .4))
        for k in range(4): p.append(P2(bx(1215 + 1.8 * k, 264 - .4 * k, 1215.9 + 1.8 * k, 272), s, 32.4, B, .3))
    return J('Bolt', [o for o in p if o])

_nrm0 = normals
def normals(o, *a, **k):                                                # flat-faced bodies: every crease over 14 deg stays hard (40 deg smeared dark patches across the facets)
    return _nrm0(o, 14) if o.name.split('.')[0] in ('Handguard', 'Receiver', 'Rail', 'Lower', 'Foregrip') else _nrm0(o, *a, **k)

def build_all():
    materials()
    W_ = lambda n, a, b, sd, **k: wornH('hrd_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b0ad9e', edge=1.5, scratch=.8, dirt=.8, patch=.5, pits=.3, rust=.1), **k}, seed=sd)
    G_ = dict(edge=0, scratch=0, dirt=0, patch=0)
    M['olv'] = W_('olv', '#6b6950', '#5b5a42', 85401, metal=.3, rough=.52, wear='#b5b3a0', edge=1.7, scratch=.9, dirt=.9, patch=.5)
    M['ol2'] = W_('ol2', '#55543f', '#474634', 85402, metal=.3, rough=.55, wear='#99977f', edge=1.0, dirt=1.0)
    M['olw'] = W_('olw', '#b3b19f', '#97957f', 85403, metal=.5, rough=.42, **G_)
    M['stl'] = W_('stl', '#8f8c87', '#6f6c68', 85404, metal=.8, rough=.4, wear='#b9b8b4', edge=1.5, scratch=.9, dirt=1.1, pits=.7, rust=.3)
    M['st2'] = W_('st2', '#b5b1aa', '#98948d', 85405, metal=.8, rough=.34, wear='#d8d6d2', edge=1.4, scratch=.8, dirt=.8)
    M['gun'] = W_('gun', '#6b6960', '#57554d', 85406, metal=.7, rough=.46, wear='#85847c', edge=1.4, scratch=.7)
    M['dk'] = W_('dk', '#48463f', '#393731', 85407, metal=.6, rough=.5, wear='#6a6960', edge=1.0)
    M['blk'] = W_('blk', '#111110', '#0b0b0b', 85408, metal=.4, rough=.6, wear='#333330', edge=.3, dirt=.4)
    M['edg'] = W_('edg', '#8f8e84', '#7c7b70', 85409, metal=.6, rough=.4, edge=.3, scratch=.2)
    M['wht'] = W_('wht', '#cfcfc2', '#bdbdb0', 85410, metal=.1, rough=.5, **G_)
    M['pol'] = W_('pol', '#4e4e4a', '#42423f', 85411, metal=.05, rough=.62, wear='#6f6f6b', edge=1.2, scratch=.5, dirt=.5, patch=.1, pits=0, rust=0)
    M['pow'] = W_('pow', '#92928c', '#80807a', 85412, metal=.1, rough=.5, **G_)
    M['rub'] = W_('rub', '#505052', '#444446', 85413, metal=0, rough=.75, wear='#5a5a5c', edge=1.0, scratch=.3, dirt=.5, patch=.1, pits=0, rust=0)
    energy('led', '#ffc400', .9); energy('amb', '#d07000', .35)
    M['mic'] = W_('mic', '#94937f', '#838270', 85414, metal=.1, rough=.6, **G_); M['pnl'] = W_('pnl', '#3a3a38', '#31312f', 85415, metal=0, rough=.75, wear='#4a4a46', edge=.6, scratch=.3, dirt=.4, patch=0, pits=0, rust=0)
    O = {}
    for n, f in (('Barrel', build_barrel), ('Handguard', build_handguard), ('Foregrip', build_foregrip), ('Bipod', build_bipod), ('Receiver', build_receiver), ('Rail', build_rail), ('Lower', build_lower),
                 ('Stock', build_stock), ('Grip', build_grip), ('Optic', build_optic), ('Mag', build_mag), ('Bolt', build_bolt)): O[n] = f(); O[n].name = n
    O['OpticGlass'] = GLASS_; GLASS_.name = 'OpticGlass'
    tg = sm([(1180, 368), (1197, 368), (1196, 383), (1191, 391), (1185, 406), (1180, 407), (1177, 404), (1182, 393), (1183, 384)], 0, 2)
    tp = [cast(tg, 3.4, 1.2, M['dk'], r=1.4)]
    for s in (1, -1): tp.append(ln(RP([(1186, 376), (1187, 388), (1181, 403)], 3.4), s, 3.4, M['stl'], .3))
    O['Trigger'] = join('Trigger', [o for o in tp if o]); O['Trigger'].name = 'Trigger'
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    print('SIGHT', round(xs(1150, 150), 1), round(zs(1150, 150), 1), 'GRIP', round(xs(1240, 440), 1), round(zs(1240, 440), 1), 'FORE', round(xs(800, 370), 1), round(zs(800, 370), 1), 'MAG', round(xs(1056, 440), 1), round(zs(1056, 440), 1))
    tri_report(O)
    return finish(O, 'Hardliner', {}, {'Mag': P3(*R_(1056, 400, 0)), 'Trigger': P3(*R_(1188, 370, 0)), 'Bolt': P3(*R_(1190, 267, 0)), 'Bipod': P3(*R_(703, 400, 0))})
