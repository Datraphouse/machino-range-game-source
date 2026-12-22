_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'refcam', 'kng_vp.py'), encoding='utf8').read().split('if __name__')[0]); BV_ = PY0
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
# KINGSMAN parts (exec'd by build_kng.py; game id cgs, build id kng). Traced from gridded zooms of Common Grade/Kingsman.jpg; same photo camera as Hardliner, so barrel, receiver core, stock, grip and mag are shared.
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
        dead = []
        for v in b_.verts:
            s = 1 if v.co.y > 0 else -1; q = T.ray_cast(Vector((v.co.x, s * 200, v.co.z)), Vector((0, -s, 0)))[0]
            if q is not None and abs(q.y) > 4: v.co.y = s * (abs(q.y) + abs(v.co.y) - y0 + h)
            else: dead.append(v)
        if dead: bmesh.ops.delete(b_, geom=dead, context='VERTS')               # nothing under it: never leave a whisker in the air
        if not b_.verts: b_.free(); bpy.data.objects.remove(o); continue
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

def at_px(px, py, y): q = CAM.at_y(px, py, y); return at3(q[0], y, q[1])
def lathe3(P0, P1, prof, m, n=32):                                        # turned part on any axis P0 -> P1: prof = [(fraction along, radius mm)]
    ax = (P1 - P0); u = ax.normalized().orthogonal().normalized(); w = ax.normalized().cross(u); V = []; k = len(prof)
    for t, r in prof: V += [tuple(P0 + ax * t + (u * math.cos(2 * math.pi * i / n) + w * math.sin(2 * math.pi * i / n)) * r) for i in range(n)]
    return _mesh('l3', V, [tuple(range(n))[::-1], tuple(range(n * (k - 1), n * k))] + [(n * s + i, n * s + (i + 1) % n, n * (s + 1) + (i + 1) % n, n * (s + 1) + i) for s in range(k - 1) for i in range(n)], m)

HGY, RY, FY = 27.0, 25.0, 29.0
def build_handguard():
    """slotted tube: long slots on the upper and lower facets, a bolted accessory rail on each flank"""
    O_, O2, S, D, B, W, U_ = M['olv'], M['olw'], M['stl'], M['dk'], M['blk'], M['wht'], M['gun']; Y = HGY; p = []; RW = (254, 291, 331, 345)
    H = lambda t: [(11, t), (15, t + 1.5), (17.5, 254.5), (Y, 291), (Y, 331), (18.5, 360.5)]
    o = body([(566.5, [(10, 253), (14, 254), (16.8, 256), (Y - .8, 292), (Y - .8, 330), (17.8, 359.5)]), (568.5, H(251.5)), (744, H(250)), (758, H(252)), (872, H(250)), (889, H(250))], O_, .3)
    U1, U2 = pill(581.5, 267, 820, 281.5, 8), pill(582, 338.5, 820.5, 353.5, 8)
    for P_ in (U1, U2): thru(o, P_, 20.0)
    p.append(o); T = bvh(o)
    p.append(cq([(574, 262), (830, 262), (830, 286), (574, 286)], 13, 13, 2.0, B, r=1)); p.append(cq([(574, 343.6), (828, 342), (828, 357), (574, 357.5)], 12, 12, 1.5, B, r=1))    # inner barrel sleeve seen through the slots
    p += [ln(RP([(584, 272), (818, 271)], 13), s, 13.0, D, .5) for s in (1, -1)]
    TT = [(580.8, 597), (605, 613), (623, 631), (641, 648.5), (659, 667), (676.5, 684.5), (694, 702), (711.6, 719.6), (729, 737), (747, 755), (765, 773), (782, 790), (801, 809.5)]
    for s in (1, -1):
        d = [L2(q + [q[0]], s, Y, O2, .32) for q in (pill(580.3, 265.8, 821.2, 282.7, 8), pill(580.8, 337.3, 821.7, 354.7, 8))]
        d += [L2([(569, 291), (580, 291)], s, Y, O2, .35), L2([(810, 291), (886, 290.5)], s, Y, O2, .38), L2([(569, 331), (884, 331)], s, Y, O2, .28), L2([(569.5, 254), (569.5, 358)], s, Y, O2, .25), L2([(572, 255), (740, 254)], s, Y, O2, .22), L2([(880, 252), (880, 288), (883, 292), (883, 330)], s, Y, B, .4),
              L2([(826, 338), (838, 347), (838, 358)], s, Y, B, .25), L2([(571, 356), (882, 356.5)], s, Y, B, .3)]
        p += drape(T, d, Y, 0, RW); p += bolt(870.5, 309, 10.0, s, Y, S, 2.4)
        p.append(cast(RP([(579, 294.5), (810, 294.5), (810, 327), (579, 327.5)], Y), 1.6, .5, U_, r=1.0, y=s * (Y + .8)))                       # rail base
        for a, b in TT:                                                                                  # dovetail teeth: chamfered top and bottom lips
            p.append(cast(RP([(a, 293), (b, 293), (b, 328.5), (a, 328.5)], Y + 5), 2.4, .7, U_, r=.6, y=s * (Y + 4.0)))
            p.append(P2(bx(a + .8, 294.2, b - .8, 297.4), s, Y + 6.2, M['edg'], .22)); p.append(P2(bx(a + .8, 324, b - .8, 327.2), s, Y + 6.2, M['edg'], .16))
        for x_, y_ in ((600, 309.5), (653.5, 310), (707, 308.5), (795, 307.5)):
            q = R_(x_, y_, Y + 3); p += [yc(q[0], q[1], 5.8, s, Y + 1, Y + 5.2, B, 28), yc(q[0], q[1], 4.7, s, Y + 1, Y + 5.6, S, 28), yc(q[0], q[1], 2.5, s, Y + 1, Y + 5.75, B, 6)]
    p.append(cR([(757, 246), (886, 245), (886, 253), (757, 254)], 12.5, 12.5, 1.0, D, r=1)); p.append(cR([(742, 249.5), (760, 248), (760, 254), (742, 254)], 10, 10, .8, D, r=1))      # start of the top rail under the laser
    return J('Handguard', [o for o in p if o])

def build_foregrip():
    """open loop hand stop hung under the handguard, railed top and bottom, and the short rail behind it that carries the bipod"""
    O_, O2, S, D, B = M['olv'], M['olw'], M['stl'], M['dk'], M['blk']; p = []; Y = 11.5
    F = [(548, 362), (553, 357), (743, 358), (747, 363), (746, 387), (728, 417), (720, 424), (583, 425), (573, 420), (548, 391)]
    f = cR(F, Y, Y, 2.2, O_, r=3); HL = [(575, 381), (579, 374), (712, 373.5), (716.5, 379), (716.5, 392), (708, 401), (700, 403.5), (585, 408.5), (580, 406), (575, 396)]; thru(f, HL); p.append(f)
    p.append(cR([(576, 360.5), (716, 360.5), (716, 372), (576, 372.5)], Y + 2.2, Y + 2.2, 1.5, O_, r=2)); p += teeth([(580, 594), (605, 613), (622.5, 630.5), (640, 648), (657.5, 665.5), (674.5, 682.5), (692, 714)], 367, 375.8, Y + 2.6, O_)
    p.append(cR([(567, 413), (727, 411.5), (720, 422.5), (577, 423.5)], Y + 2.2, Y + 2.2, 1.6, O_, r=2)); p += teeth([(577, 586.5), (596, 604), (614, 622), (631.5, 639.5), (649, 657), (667, 675), (684, 692.5), (700, 715)], 418, 427.2, Y + 2.6, O_)
    for s in (1, -1):
        p += bolt(562, 373.5, 8.4, s, Y) + bolt(731.5, 372, 8.4, s, Y)
        p += [P2(pill(582, 365, 708, 368.6), s, Y + 2.2, B, .3), ln(RP([(576, 416), (718, 415)], Y + 2), s, Y + 2.2, O2, .3), ln(RP([(583, 409.6), (702, 405)], Y), s, Y, O2, .32), ln(RP([(574, 383), (574, 397), (579, 407)], Y), s, Y, O2, .25), ln(RP([(717.5, 380), (717.5, 392), (709, 402)], Y), s, Y, O2, .25), ln(RP([(552, 391), (574, 418)], Y), s, Y, O2, .2)]
    p.append(cR([(751, 358), (884, 358), (884, 371), (760, 371), (751, 363)], 13, 13, 2.0, O_, r=2)); p.append(cR([(752, 366), (776, 366), (775, 376), (761, 376), (752, 371)], 13.5, 13.5, 1.4, D, r=2))
    p += teeth([(838, 846.5), (852, 860.5), (865, 873), (877, 884)], 364, 375.5, 14, D)
    for s in (1, -1): p += [ln(RP([(754, 363), (884, 363)], 13), s, 13, O2, .3)]
    return J('Foregrip', [o for o in p if o])

def build_bipod():
    """deployed bipod: rail clamp, swivel body, hinge cheeks, two splayed legs with collars, catches and rubber feet"""
    S, S2, D, B, O_ = M['bst'], M['bs2'], M['dk'], M['blk'], M['olv']; p = []
    p.append(cR([(777, 367), (836.5, 367), (836.5, 382), (777, 381.5)], 17, 17, 1.4, S, r=1.5))                                 # rail clamp
    for s in (1, -1): p += [cast(RP(bx(800.5, 370, 814.5, 380), 17), 1.6, .6, S, r=1, y=s * 18), P2(bx(779, 379, 834, 380.4), s, 17, B, .25)]
    p.append(cq([(777, 380), (835, 380), (835, 396), (777, 396)], 12.5, 12.5, 1.2, D, r=1)); p.append(cq([(774, 383), (781, 383), (783, 397), (774, 397)], 15, 15, 1, D, r=1))
    p.append(drum(xs(818, 389), xs(841, 389), 4.0, S, zs(830, 389), 24, .6))                                                    # tension screw across the clamp
    p.append(cR([(773.5, 393), (844, 392), (844, 408), (832, 424), (822, 430), (802, 432), (789, 423), (773.5, 407)], 18, 18, 2.0, S, r=2))   # swivel body
    p.append(cR([(836, 392), (844.5, 391.5), (845, 408), (838, 410)], 20.5, 20.5, 1.2, S, r=1.5)); p.append(cR([(772.5, 393.5), (780, 393.5), (782, 415), (773, 407)], 20.5, 20.5, 1.2, D, r=1.5))
    p.append(cR([(806, 427), (829, 433), (829, 441.5), (806, 443)], 15, 15, 1.4, D, r=1.5))
    for s in (1, -1): p += [ln(RP([(827, 424), (838, 409.5)], 18), s, 18, S2, .35), ln(RP([(781, 396), (781, 414)], 20), s, 18, B, .4)]
    # legs: (axis points traced in the photo, depth of hinge / foot), profile in photo rows
    for s, (x0, r0), (x1, r1), y0, y1, k in ((1, (801.6, 435), (762.2, 557), 26.0, 44.0, 1.0), (-1, (794.6, 435), (747.4, 532), -26.0, -44.0, .795)):
        P0, P1 = at_px(x0, r0, y0), at_px(x1, r1, y1); L_ = (P1 - P0).length; q = lambda *a: [(t / 126.5, r / MP) for t, r in a]
        p.append(lathe3(P0, P1, [(-.09, 6.5), (0.02, 6.5)], D, 20))
        p.append(lathe3(P0, P1, q((-2, 13), (-.5, 17.5), (2, 19.4), (9, 19.8), (10.5, 18.6)), S, 40)); p.append(lathe3(P0, P1, q((10, 18.2), (13.5, 18.2)), D, 40)); p.append(lathe3(P0, P1, q((13, 19.4), (14.5, 20.8), (24.5, 20.8), (27.5, 18.6), (28, 14)), S, 40))
        p.append(lathe3(P0, P1, q((26, 14.8), (70, 14.8)), S, 36)); p.append(lathe3(P0, P1, q((69.6, 14.2), (71.4, 14.2)), B, 36)); p.append(lathe3(P0, P1, q((71, 14.8), (89, 14.8)), S, 36))
        p.append(lathe3(P0, P1, q((88, 14.8), (89.5, 15.9), (105, 16.2), (106, 15.6)), S, 36)); p.append(lathe3(P0, P1, q((104, 16), (106, 18.0), (111, 18.6), (114.5, 18.0), (115, 16.4)), S, 40))
        p.append(lathe3(P0, P1, q((114, 16.0), (117.5, 15.4), (118, 13.6), (120.5, 12.8), (121, 10.8), (123.5, 9.6), (124, 7), (126, 5.5)), D, 36))                            # stepped rubber foot
        p.append(lathe3(P0, P1, q((90.5, 16.1), (91.5, 16.1)), S2, 36))
    p.append(cast(RP([(753, 517), (766.5, 517.5), (770, 500.5), (757, 500)], 40), 5.0, .9, S, r=1.5, y=43)); p += [P2(bx(759, 505, 766, 506.6), 1, 48, B, .3), P2(bx(760.5, 503, 764, 508.5), 1, 48, S2, .3)]     # leg-length catch
    p.append(cast(RP([(740.5, 497), (744.5, 481.5), (756, 485.5), (772, 497), (769, 504.5), (752, 501)], -40), 7.0, 1.0, D, r=1.5, y=-40))
    for s in (1, -1):
        HN = [(801, 395.5), (806, 392), (814, 392), (823, 397.5), (826.5, 405), (818.5, 434.5), (790, 425.5)]
        p.append(cast(RP(HN, 24), 2.6, .8, S2, r=2.5, y=s * 23.4)); p += bolt(811.8, 405.5, 6.2, s, 26.0, S2, 2.0); p.append(ln(RP([(793, 424.5), (817, 432)], 26), s, 26.0, S2, .3)); p.append(P2(bx(809, 419, 811, 420.5), s, 26.0, M['wht'], .2))
    return J('Bipod', [o for o in p if o])

def build_laser():
    """rail-mounted aiming laser: swept hood over a dark emitter, big push button, side clamp, ribbed cell window, knurled battery cap"""
    G, S, S2, D, B, E = M['lsr'], M['stl'], M['st2'], M['dk'], M['blk'], M['edg']; Y = 17.0; p = []
    H = lambda t, e=0: [(9 + e, t), (14 + e, t + 3.5), (Y + e, t + 11), (Y + e, 236), (13.5 + e, 246.4)]
    o = body([(682.5, H(195.5, -.6)), (701, H(194, -.6)), (702, H(193, -.2)), (723, H(192.4, -.2)), (724, H(191.2, .3)), (768.5, H(191.2, .3)), (772, H(193, .1)), (823, H(193, .1)), (826, H(195.2, -.3)), (864, H(195.2, -.3)), (868.5, H(198, -1.6))], G, .35)
    cut(o, yprism(Qy([(680, 188), (686, 188), (687.5, 196), (692, 208), (700, 222.5), (711, 236), (706, 240), (704, 250), (680, 250)]), -40, 40, B)); T = bvh(o)
    c_ = cq([(680, 199), (716, 199), (716, 243), (680, 243)], 12.6, 12.6, 1, B); cut(o, c_); p.append(o)
    p.append(cR([(683.8, 195), (730, 195), (730, 235.6), (685, 235.6)], 12.4, 12.4, 2.5, B, r=2)); p.append(cR([(698, 223), (730, 223), (730, 245.5), (704, 245.5), (698, 241)], 12.8, 12.8, 1.6, D, r=2))
    for y_, r_, z_ in ((0, 9.0, 211), (-6, 4.2, 229.5), (6, 4.2, 229.5)):
        a = drum(xs(683.3, 210), xs(690, 210), r_, D, zs(688, z_), 32, .6); b = drum(xs(682.9, 210), xs(690, 210), r_ - 1.6, M['len'], zs(688, z_), 32, .4)
        for q in (a, b): q.data.transform(Matrix.Translation((0, y_, 0))); p.append(q)
    for s in (1, -1):
        d = [L2([(688.5, 197), (693, 208), (701, 222.5), (711.5, 236)], s, Y, E, .4), L2([(702, 197), (702, 209), (704, 220)], s, Y, E, .25), L2([(724, 193), (725.5, 240)], s, Y, B, .35), L2([(726, 193), (727.5, 240)], s, Y, E, .22)]
        SH = [(771.5, 195), (823, 195), (823, 220.6), (781, 220.6), (774.5, 215.5), (771.5, 208)]; d += [P2(SH, s, Y, G, .9), L2([(769, 193), (771.3, 208), (774.3, 215.8), (781, 221), (823, 221)], s, Y + .5, E, .35), L2([(825, 197), (826.5, 218)], s, Y, B, .3), L2([(827, 197), (828.5, 218)], s, Y, E, .2)]
        for k in range(13): d.append(P2(bx(800.5 + 1.75 * k, 221.4, 801.5 + 1.75 * k, 223.6), s, Y, E, .3))
        d += [L2([(861.8, 229), (861.8, 243)], s, Y, E, .25), L2([(712, 238), (795, 238)], s, Y, E, .2)]; p += drape(T, d, Y, 0, (207, 236))
        q = R_(755.5, 219, Y); p += [yc(q[0], q[1], 8.7, s, Y - 1, Y + 1.0, G, 40), yc(q[0], q[1], 8.0, s, Y - 1, Y + 1.3, E, 40), yc(q[0], q[1], 7.2, s, Y - 1, Y + 1.4, D, 40), yc(q[0], q[1], 5.8, s, Y - 1, Y + 1.0, B, 36)]     # push button
        P0 = at_px(755.5, 219, s * Y); N_ = Vector((0, s * 1.0, 0)); p.append(lathe3(P0, P0 + N_ * 4, [(0, 4.9), (.3, 4.8), (.6, 4.0), (.85, 2.6), (.98, .8)], S, 28))
        q = pill(772, 228, 791, 239); sidecut(p[0], RP(q, Y), Y - 3, s); p += [P2(q, s, Y - 3, B, .5), cast(RP(pill(774.5, 231, 789, 236), Y), 1.4, .8, G, r=1, y=s * (Y - 1.4)), ln(RP(q + [q[0]], Y), s, Y, E, .25)]
        CL = [(795.5, 227), (799, 224), (818, 224), (823, 229), (824.5, 249.5), (795, 249.5)]; p.append(cast(RP(CL, Y + 1), 2.6, 1.2, S, r=2, y=s * (Y + .8))); p += [P2(bx(796.5, 241.5, 823, 242.3), s, Y + 3.4, B, .25), P2([(804, 245), (815, 245), (812, 247), (807, 247)], s, Y + 3.4, B, .3)]
        for x_ in (800, 817): q = R_(x_, 231, Y + 3); p += [yc(q[0], q[1], 1.7, s, Y + 2, Y + 3.6, S2, 16), yc(q[0], q[1], .8, s, Y + 2, Y + 3.8, B, 6)]
        q = [(833, 202), (858.5, 202), (858.5, 215), (833, 215)]; sidecut(p[0], RP(q, Y), Y - 4.5, s); p += [P2(q, s, Y - 4.5, B, .4), ln(RP(q + [q[0]], Y), s, Y - .3, E, .25)]
        for k in range(5): p.append(cast(RP(bx(834, 203 + 2.4 * k, 858, 204.8 + 2.4 * k), Y), 1.2, .4, M['cel'], r=.4, y=s * (Y - 3.2)))
        p += bolt(860, 225, 3.9, s, Y - .3, S2, 1.0)
    for y_ in (-6, 6): p.append(lathe3(at_px(860, 196.5, y_), at_px(860, 192, y_), [(0, 2.6), (.8, 2.6), (1, 1.9)], S, 18))
    p.append(tube_px(867, 871, 215, 14, B, 40)); p.append(tube_px(870, 879.6, 215, 15.4, S, 48, 1.6)); p.append(tube_px(872, 880.4, 215, 11, D, 40, .5))
    for k in range(30):                                                                                      # knurled battery cap
        a = 2 * math.pi * k / 30; o_ = drum(xs(871.5, 215), xs(878, 215), .75, S2 if k % 2 else S, zs(875, 215) + 15.4 / MP * math.sin(a), 6, .2); o_.data.transform(Matrix.Translation((0, 15.4 / MP * math.cos(a), 0))); p.append(o_)
    p.append(cR([(757, 243), (866, 243), (866, 250), (757, 250)], 13, 13, 1.2, D, r=1))
    return J('Laser', [o for o in p if o])

def build_receiver():
    O_, O2, S, D, B, W, E = M['olv'], M['olw'], M['stl'], M['dk'], M['blk'], M['wht'], M['edg']; Y, F = RY, FY; p = []; RW = (249, 258, 273, 284)
    R = lambda t, b, c=284: [(12, t), (16.5, t + 2.5), (18.5, t + 10), (Y, c), (Y, b - 7), (21, b)]
    o = body([(966, R(248, 341)), (1139, R(249, 341)), (1142, R(249, 330)), (1162, R(249, 329)), (1186, R(249, 311)), (1251, R(247, 311)), (1264, R(252, 311, 285)), (1274, R(264, 310, 287)), (1279, R(279, 305, 294))], O_, .35); T = bvh(o)
    q = bx(1161, 255, 1224, 278); 
    for s in (1, -1): sidecut(o, RP(q, Y), Y - 5.0, s)                                       # ejection port
    for P_ in (bx(1250.5, 276, 1256, 288), pill(1242, 294, 1248, 303)):
        for s in (1, -1): sidecut(o, RP(P_, Y), 17, s); p.append(P2(P_, s, 17.0, B, .4))
    p.append(o); p.append(cq([(1128, 324), (1168, 322), (1150, 348), (1128, 348)], 17, 17, 1.2, O_, r=1))
    SN = [(1036, 260), (1112, 259.5), (1121.5, 283), (1045, 285), (1041, 280)]; MD = [(1041, 301), (1113, 300), (1123, 310), (1115, 319.5), (1029, 320)]
    for s in (1, -1):
        d = [P2(SN, s, Y, O_, 1.0), L2(SN + [SN[0]], s, Y + 1, O2, .3), P2(MD, s, Y, M['gun'], 1.0), L2([(1031, 264), (1043, 293.5), (1115, 293), (1122, 285)], s, Y, O2, .32), L2([(1032, 266), (1044.5, 295), (1115, 294.6)], s, Y, B, .4), L2([(1122, 288), (1148, 289), (1138, 308), (1122, 289)], s, Y, B, .28), L2([(1181, 283), (1226, 283)], s, Y, O2, .22), L2(MD + [MD[0]], s, Y + 1, O2, .3)]    # raised S/N and MODEL plates
        d += [P2([(985, 264), (1029, 263), (1036, 270), (1040, 283), (985, 284)], s, Y, O_, .7), L2([(985, 264), (1029, 263), (1036, 270), (1041, 285)], s, Y + .7, O2, .25), L2([(988, 284.5), (1040, 284.5)], s, Y + .7, O2, .35)]
        d += [L2([(995, 315), (1012, 288.5), (1033, 288.5), (1017, 315), (995, 315)], s, Y, B, .35), L2([(1119, 297), (1126, 289), (1149, 289), (1136, 307)], s, Y, B, .35), L2([(1113, 259), (1124, 288), (1119, 299), (1141, 329)], s, Y, B, .45)]
        d += [P2([(981, 321), (1118, 321), (1123, 311), (1138, 329.5), (981, 329.5)], s, Y, M['gun'], .6), L2([(980, 320.5), (1118, 320.5)], s, Y + .4, B, .4), P2([(1001, 332), (1138.5, 331), (1138.5, 340), (1005, 340.5)], s, Y, O_, 1.0), L2([(1118, 332), (1138, 331.5)], s, Y + 1, O2, .3)]
        d += [L2([(1125, 283), (1152, 283)], s, Y, O2, .3), L2([(1230, 282), (1262, 282.5)], s, Y, O2, .3), L2([(1190, 308), (1270, 307)], s, Y, B, .4), L2([(988, 254), (1140, 252)], s, Y, B, .3)]
        PT = [(1156, 249.5), (1227, 249.5), (1230, 254), (1230, 276), (1227, 280.5), (1155, 281), (1150, 275), (1151, 255)]
        fr = P2(PT, s, Y, O_, 3.0); cut(fr, yprism(Qy(q, Y), s * (Y - 9), s * (Y + 9), B)); d += [fr, L2([(1156, 280), (1152, 274), (1153, 256), (1158, 251.4), (1226, 251.4), (1228.6, 256), (1228.6, 278)], s, Y + 3, O2, .42)]       # ejection port frame
        p += drape(T, d, Y, 0, RW)
    p += drape(T, [tfit('SN: OX:8784-C', (1165.5, 293.5), (1226.5, 293), Y, 1, W, 8)], Y, 0, RW)
    # front block with the gear emblem
    G = lambda a, w=0: [(13, a), (18, a + 2), (20, 252), (F - w, 274), (F - w, 327), (F - 3 - w, 332)]
    f = body([(880, G(247, 3)), (883, G(247)), (974, G(248)), (985, G(256, 2)), (989, [(13, 262), (17, 264), (19, 266), (F - 5, 285), (F - 5, 302), (F - 6, 310)])], O_); 
    p.append(f); T = bvh(f)
    for s in (1, -1):
        d = [L2([(884, 274), (972, 273), (986, 283)], s, F, O2, .35), L2([(892, 319), (896, 326), (905, 328.5), (968, 328.5)], s, F, O2, .3), L2([(912, 264), (963, 263.5)], s, F, O2, .3), P2([(913, 249.8), (958.5, 249.3), (960.5, 261.2), (914, 261.6)], s, F, O_, 1.6), L2([(914, 261.6), (960.5, 261.2)], s, F + 1.6, O2, .3), L2([(913.5, 250), (914.5, 261)], s, F + 1.6, O2, .22)]
        d += gear_px(939, 301, 13.2, 19.5, 7, -4, 184, F, s, W)                                                     # half gear
        d.append(YP_([(934.8, 303), (932, 298), (931.4, 293), (934, 289.5), (934.4, 293), (936.6, 296), (941.4, 296), (943.6, 293), (944, 289.5), (946.6, 293), (946, 298), (943.2, 303), (945, 312), (939, 325.5), (933, 312)], s, F, W))     # horned mask + blade
        for e in (-1, 1): d += [P2([(939 + e * 3, 325), (939 + e * 17, 308), (939 + e * 8, 313), (939 + e * 7, 303.5), (939 + e * 5.5, 303.5)], s, F, W, .3)]
        d += [P2([(936, 299), (938.4, 300.5), (936, 301.6)], s, F + .3, D, .25), P2([(942, 299), (939.8, 300.5), (942, 301.6)], s, F + .3, D, .25), L2([(939, 303), (939, 321)], s, F + .3, D, .18)]
        p += drape(T, d, F, 0, (252, 261, 274))
    # dark accessory block under it
    p.append(cR([(885, 333), (1000, 332), (1001, 340), (974, 345), (973, 368), (964, 376), (893, 377), (884, 366)], F - 2, F - 2, 2.2, M['gun'], r=2)); p.append(cq([(885, 333), (999, 332), (999, 338), (898, 343)], F + .5, F + .5, 1.2, O_, r=1))
    for s in (1, -1):
        for a, b in ((899, 915), (921, 943), (950, 968)): p.append(cast(RP([(a, 344), (b, 344), (b + 1, 372), (a - 2, 372)], F - 2), 1.6, .8, D, r=1.5, y=s * (F - 1.6)))
        p.append(P2(bx(928, 347, 935, 368), s, F - .2, B, .3)); p.append(P2([(936, 347), (943, 347), (941, 356), (936, 360)], s, F - .1, S, .5)); p.append(ln(RP([(900, 342.6), (916, 342.6)], F - .2), s, F - .2, O2, .3))
    return J('Receiver', [o for o in p if o])

def build_rail():
    D, S, B, O2 = M['gun'], M['stl'], M['blk'], M['edg']; p = []
    p.append(cR([(867, 236), (1020, 236), (1150, 231.5), (1233, 229.5), (1247, 249.5), (870, 249.5)], 13.0, 13.0, 1.6, D, r=1))
    fr = [(884 + 15 * k, 894 + 15 * k) for k in range(12)]; p += teeth(fr, 229.0, 240, 11.5, D)
    rr = [(1168.5, 1179.5), (1183.5, 1195.5), (1199.5, 1210.5), (1213.5, 1230)]; p += teeth(rr, 225.2, 236, 11.5, D)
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
    p.append(o); p.append(cq([(985, 335), (1136, 333), (1136, 352), (985, 352)], 18, 18, 1.0, D, r=1)); p.append(cq([(976.5, 374), (990, 374), (990, 404.5), (978, 401)], Y - 4, Y - 4, 1.5, D, r=1))
    p.append(tfit('SERVICE MODEL D-S', (1058, 362.8), (1119.5, 362.2), Y - 1.0, 1, W, 7))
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
    o = body([(1248, H(273.2)), (1345, H(271.5)), (1500, H(267.5)), (1541, H(267.5))], O_); p.append(o)
    p.append(cR([(1139, 342), (1158, 331), (1182, 311), (1253, 310), (1253, 338), (1180, 339), (1160, 347), (1140, 372)], 19.5, 19.5, 1.8, O_, r=2))                    # beam root under the receiver
    p.append(cR([(1512, 330), (1541, 326), (1541, 451), (1533, 453.5), (1515, 451)], Y, Y, 2.0, O_, r=2))                       # rear upright
    T = bvh(o)
    for s in (1, -1):
        d = [L2([(1278, 284), (1352, 282)], s, Y, O2, .3), L2([(1182, 333), (1512, 331)], s, Y, O2, .22), L2([(1379, 309.5), (1333, 310), (1331, 313), (1331, 319), (1333, 321.5), (1381, 321)], s, Y, O2, .35), P2(bx(1333, 311.5, 1378, 320), s, Y, M['ol2'], .25), L2([(1509, 269), (1514, 280), (1499, 305), (1488, 306)], s, Y, B, .45), L2([(1516, 280), (1538, 279.5)], s, Y, O2, .4)]
        p += drape(T, d, Y, 0, (278.5, 282.5)); p += bolt(1529.5, 304.5, 5.6, s, Y, S, .9)
        p += [ln(RP([(1537, 270), (1541, 280), (1540, 400), (1533, 452)], Y), s, Y, B, .4), ln(RP([(1525, 335), (1526, 440)], Y), s, Y, O2, .3)]
    p += drape(T, [tfit('SER: N1-22485', (1257, 319), (1316.5, 318.5), Y, 1, W, 8)], Y, 0)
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
    GP = [(1209, 368), (1244, 365), (1253, 352), (1264, 340), (1276, 332), (1516, 332), (1516, 451.5), (1398, 433), (1392, 435), (1306, 495), (1270, 515), (1257, 520), (1250, 518), (1247, 511), (1251, 500), (1248.5, 486), (1233, 457), (1221.5, 446), (1220, 440), (1221, 432), (1217, 421), (1211, 417.5)]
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
    """long-range scope: faceted slant-cut sunshade, cone, twin clamped rings on a one-piece mount, elevation / windage turrets, ribbed focus ring"""
    O_, O2, S, S2, D, B, O3 = M['olv'], M['olw'], M['stl'], M['st2'], M['dk'], M['blk'], M['ol2']; p = []; ax = 177.0; zc = zs(1120, ax)
    H = lambda w0, w1, a, b, c, d: [(w0, a), (w1, b), (w1, c), (w0, d)]
    o = body([(900, H(16, 27, 137.8, 152.5, 200.5, 216.8)), (1013, H(16, 27, 137.6, 152.5, 200.5, 216.2)), (1060, H(8, 17.5, 156.5, 166.5, 190, 202))], O_, .6)
    cut(o, yprism(Qy([(890, 130), (909, 130), (909.5, 145), (934, 217), (934, 224), (890, 224)]), -50, 50, B)); T = bvh(o)
    cav = body([(880, H(14.4, 24.6, 140.6, 154, 199, 213.6)), (962, H(14.4, 24.6, 140.6, 154, 199, 213.6))], B, 0); cut(o, cav); p.append(o)
    lin = body([(913, H(14.6, 24.8, 140.4, 153.8, 199.2, 213.8)), (963, H(14.6, 24.8, 140.4, 153.8, 199.2, 213.8))], B, 0); cut(lin, body([(880, H(13.8, 23.8, 141.4, 154.6, 198.4, 212.8)), (961, H(13.8, 23.8, 141.4, 154.6, 198.4, 212.8))], B, 0)); cut(lin, yprism(Qy([(890, 130), (912, 130), (912.5, 145), (937, 217), (937, 224), (890, 224)]), -50, 50, B)); p.append(lin)                 # black flocked lining
    p.append(ring_px(950, 958, ax, 26.5, 31.5, D, 48, .8)); p.append(tube_px(954, 959, ax, 27, M['len'], 48, 1.2)); p.append(ring_px(952.5, 954.5, ax, 25.5, 27.2, S2, 48, .3))
    for s in (1, -1):
        d = [L2([(945, 143), (945, 153), (948.5, 180), (955, 201), (955, 211)], s, 27, B, .4), L2([(947, 143), (947, 153), (950.5, 180), (957, 201), (957, 211)], s, 27, O2, .22), L2([(919, 152.5), (1013, 152.5), (1056, 166)], s, 27, O2, .35), L2([(930, 200.5), (1013, 200.5), (1054, 190)], s, 27, O2, .3), L2([(1012, 143), (1012.5, 152.5), (1012.5, 200.5), (1012, 210)], s, 27, O2, .38), L2([(915, 148), (917, 153.5), (932.5, 200), (937, 211)], s, 27, O2, .4)]
        for x_, r_ in ((1005, 189), (1008, 186), (1009, 192), (1005.5, 194)): d.append(P2(bx(x_, r_, x_ + 1.4, r_ + 2.4), s, 27, B, .2))
        p += drape(T, d, 27, 0, (152.5, 200.5))
    # main tube, saddle, turrets
    p.append(tube_px(1054, 1194, ax, 21, O_, 56)); p.append(sloft([(xs(1091), 15.6, 15.6), (xs(1097), 18.0, 18.0), (xs(1104), 18.8, 18.8), (xs(1141), 18.8, 18.8), (xs(1148), 18.0, 18.0), (xs(1153), 15.6, 15.6)], O_, zc, 48, 2.7))
    up = lambda r: at_px(1118.5, r, 0)
    a, b = up(158), up(131.3); p.append(lathe3(a, b, [(0, 13.6), (.28, 13.2), (.5, 12.8), (.52, 12.0), (.57, 12.0)], O_, 44)); p.append(lathe3(a, b, [(.55, 14.8), (.58, 15.2), (.68, 15.2), (.7, 14.7)], O_, 44)); p.append(lathe3(a, b, [(.69, 14.9), (.94, 14.9), (1.0, 13.8), (1.0, 6), (.985, 5.8)], O_, 44))
    for k in range(32): an = 2 * math.pi * k / 32; v = Vector((14.9 * math.cos(an), 14.9 * math.sin(an), 0)); p.append(lathe3(a + (b - a) * .72 + v, a + (b - a) * .93 + v, [(0, .55), (1, .55)], O3, 6))
    for s, rr in ((1, 18.6), (-1, 17.0)):
        q = R_(1128, 177.8, 24); r = rr / MP; p += [yc(q[0], q[1], r + .3, s, 12, 21.5, O_, 48), yc(q[0], q[1], r - .8, s, 21, 22.3, B, 48), yc(q[0], q[1], r + .2, s, 22, 27.0, O_, 48), yc(q[0], q[1], r - .7, s, 26.5, 27.9, O_, 48), yc(q[0], q[1], r - 1.6, s, 27.5, 28.1, O3, 48)]
        P0 = at_px(1128, 177.8, 24.0); P0.y = s * 28.0; p.append(lathe3(P0, P0 + Vector((0, s * .5, 0)), [(0, r - .9), (1, r - 1.1), (1, r - 1.9), (0, r - 2.0)], O2, 48))
        for k in range(30): an = 2 * math.pi * k / 30; c = P0 + Vector(((r + .2) * math.cos(an), 0, (r + .2) * math.sin(an))); p.append(lathe3(c - Vector((0, s * 5.4, 0)), c - Vector((0, s * 1.6, 0)), [(0, .5), (1, .5)], O3, 6))
    # rings and mount
    for a_, b_ in ((1061, 1092), (1149, 1179.5)):
        p.append(ring_px(a_, b_, ax, 20, 25.4, O_, 56, 1.0)); p.append(cR([(a_ + 1, 163), (b_ - 1, 163), (b_ - 1, 193), (a_ + 1, 193)], 21.5, 21.5, 1.8, O_, r=2)); c = (a_ + b_) / 2 + 2
        p.append(cR([(a_ - .5, 186), (b_ + .5, 186), (b_ + .5, 222), (a_ - .5, 222)], 15.5, 15.5, 1.4, O_, r=2))
        for s in (1, -1):
            p.append(cast(RP([(a_ + 7, 170.5), (b_ - 1, 170.5), (b_ - 1, 187.5), (a_ + 7, 187.5)], 22), 1.5, .7, O_, r=1, y=s * 22.2)); p += [P2(bx(a_ + 6, 178, b_ - 1, 179.2), s, 23.6, B, .25), ln(RP([(a_ + 8, 171.8), (b_ - 2, 171.8)], 23.7), s, 23.7, O2, .28)]
            for x_ in (c - 6.5, c + 6.5):
                for r_ in (166.3, 191.3): q = R_(x_, r_, 21.4); p += [yc(q[0], q[1], 2.7, s, 20, 21.9, S, 20), yc(q[0], q[1], 1.5, s, 20, 22.1, B, 6)]
    bs = cR([(1059, 218), (1062, 209), (1181, 209), (1181, 236.5), (1066, 236.5), (1060, 234)], 17, 17, 1.6, O_, r=2); thru(bs, [(1089, 200), (1147, 200), (1147, 207), (1143, 211.5), (1094, 211.5), (1089, 207)]); p.append(bs)
    p.append(cR([(1056.5, 218.5), (1066, 218.5), (1066, 235), (1057, 235)], 13.5, 13.5, 1.2, D, r=1)); p.append(cR([(1064, 217.5), (1180.5, 217.5), (1180.5, 236.5), (1066, 236.5)], 19.5, 19.5, 1.6, O_, r=1.5))
    for s in (1, -1):
        p += [ln(RP([(1067, 218.6), (1178, 218.4)], 19.5), s, 19.4, O2, .35), ln(RP([(1068, 234.8), (1178, 234.6)], 19.5), s, 19.4, O2, .2), ln(RP([(1089, 212.5), (1147, 212.5)], 17), s, 17, O2, .28)]
        for x_ in (1082, 1165.5): q = R_(x_, 227.3, 19.5); p += [yc(q[0], q[1], 4.0, s, 18, 20.2, S, 28), yc(q[0], q[1], 3.2, s, 18, 20.4, S2, 28), plt([(q[0] - 4, q[1] - .8), (q[0] + 4, q[1] - .8), (q[0] + 4, q[1] + .8), (q[0] - 4, q[1] + .8)], s, 20.5, B, .3)]
    # eyepiece
    p.append(ring_px(1186, 1192.5, ax, 15, 23.5, O_, 56, 1.2)); p.append(ring_px(1192, 1220.5, ax, 15, 27.8, O_, 56, 1.6)); p.append(ring_px(1219.5, 1222, ax, 15, 26.0, B, 56, .2))
    for k in range(18):
        an = 2 * math.pi * (k + .5) / 18; o_ = gbox('rb', xs(1201.5), xs(1218), -3.1, 3.1, 27.0 / MP, 29.0 / MP); o_.data.transform(Matrix.Translation((0, 0, -Z(PY0))) if abs(Z(PY0)) > 1e-6 else Matrix()); o_.data.transform(Matrix.Rotation(an, 4, 'X')); o_.data.transform(Matrix.Translation((0, 0, zc)) if True else Matrix()); p.append(mat(bevel(o_, .4, 1), O_))
    p.append(ring_px(1221.5, 1258.5, ax, 15, 27.0, O_, 56, 1.0)); p.append(ring_px(1257, 1263.5, ax, 15, 24.2, B, 56, .4)); p.append(ring_px(1262.5, 1276.6, ax, 21.5, 26.4, D, 56, 2.0)); p.append(ring_px(1273.6, 1275.2, ax, 21, 26.0, S2, 56, .3)); p.append(ring_px(1260, 1274, ax, 19, 22.5, B, 48, .5))
    p.append(tube_px(1260, 1270, ax, 20.5, M['len'], 48, 1.4))
    for r_ in (1224.5, 1255.5): p.append(ring_px(r_, r_ + 1, ax, 20, 27.2, O2, 56, .1))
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
    S, S2, B, D = M['stl'], M['st2'], M['blk'], M['dk']; p = []; Y = 21.0
    p.append(cR([(1162, 256), (1223, 256), (1223, 277.5), (1162, 277.5)], Y, Y, .8, M['cel'], r=1))                             # worn bolt body filling the port
    for s in (1, -1): p += [ln(RP([(1163, 257.6), (1222, 257.6)], Y), s, Y, B, .4), ln(RP([(1214, 263), (1214, 272)], Y), s, Y, S2, .22), ln(RP([(1208, 268), (1219, 267)], Y), s, Y, S2, .22), ln(RP([(1210, 264.5), (1218, 271)], Y), s, Y, S2, .16), P2(bx(1164, 275, 1221, 276.2), s, Y, B, .2)]
    a, b = at_px(1209, 267, -18), at_px(1213, 283, -55); p += [lathe3(a, b, [(0, 6.4), (.2, 6.4), (.24, 5.0), (.3, 4.2), (.72, 3.8), (.76, 5.0)], S, 24), lathe3(a, b, [(.75, 5.0), (.79, 7.6), (.98, 8.2), (1.06, 7.0), (1.08, 4.0)], D, 28)]
    for k in range(3): p.append(lathe3(a, b, [(.82 + .05 * k, 8.4), (.835 + .05 * k, 8.4)], S2, 28))
    return J('Bolt', [o for o in p if o])

_nrm0 = normals
def normals(o, *a, **k):                                                # flat-faced bodies: every crease over 14 deg stays hard (40 deg smeared dark patches across the facets)
    return _nrm0(o, 10) if o.name.split('.')[0] == 'Optic' else _nrm0(o, 14) if o.name.split('.')[0] in ('Handguard', 'Receiver', 'Rail', 'Lower', 'Foregrip', 'Laser') else _nrm0(o, *a, **k)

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
    M['bst'] = W_('bst', '#615c55', '#4b4742', 85423, metal=.7, rough=.46, wear='#a09c94', edge=1.5, scratch=.8, dirt=1.1, pits=.6, rust=.35); M['bs2'] = W_('bs2', '#8b867e', '#706c65', 85424, metal=.7, rough=.42, wear='#bdb9b2', edge=1.4, scratch=.8, dirt=.9, rust=.2); M['lsr'] = W_('lsr', '#5a5955', '#4c4b48', 85420, metal=.45, rough=.48, wear='#8d8c86', edge=1.4, scratch=.6, dirt=.8, patch=.2, pits=.1, rust=.1); M['cel'] = W_('cel', '#5e4c40', '#46392f', 85421, metal=.5, rough=.5, wear='#8a7868', edge=.8, scratch=.8, dirt=1.0, rust=.5); M['len'] = W_('len', '#141a2a', '#0c1220', 85422, metal=.9, rough=.08, **G_)
    M['mic'] = W_('mic', '#94937f', '#838270', 85414, metal=.1, rough=.6, **G_); M['pnl'] = W_('pnl', '#3a3a38', '#31312f', 85415, metal=0, rough=.75, wear='#4a4a46', edge=.6, scratch=.3, dirt=.4, patch=0, pits=0, rust=0)
    O = {}
    for n, f in (('Barrel', build_barrel), ('Handguard', build_handguard), ('Foregrip', build_foregrip), ('Bipod', build_bipod), ('Receiver', build_receiver), ('Rail', build_rail), ('Lower', build_lower),
                 ('Stock', build_stock), ('Grip', build_grip), ('Laser', build_laser), ('Optic', build_optic), ('Mag', build_mag), ('Bolt', build_bolt)): O[n] = f(); O[n].name = n
    tg = sm([(1180, 368), (1197, 368), (1196, 383), (1191, 391), (1185, 406), (1180, 407), (1177, 404), (1182, 393), (1183, 384)], 0, 2)
    tp = [cast(tg, 3.4, 1.2, M['dk'], r=1.4)]
    for s in (1, -1): tp.append(ln(RP([(1186, 376), (1187, 388), (1181, 403)], 3.4), s, 3.4, M['stl'], .3))
    O['Trigger'] = join('Trigger', [o for o in tp if o]); O['Trigger'].name = 'Trigger'
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    print('SIGHT', round(xs(1272, 177), 1), round(zs(1272, 177), 1), 'GRIP', round(xs(1240, 440), 1), round(zs(1240, 440), 1), 'FORE', round(xs(800, 370), 1), round(zs(800, 370), 1), 'MAG', round(xs(1056, 440), 1), round(zs(1056, 440), 1))
    tri_report(O)
    return finish(O, 'Kingsman', {}, {'Mag': P3(*R_(1056, 400, 0)), 'Trigger': P3(*R_(1188, 370, 0)), 'Bolt': P3(*R_(1192, 267, 0)), 'Bipod': P3(*R_(811.8, 405.5, 0))})
