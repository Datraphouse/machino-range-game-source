_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'refcam', 'nag_vp.py'), encoding='utf8').read().split('if __name__')[0]); BV_ = PY0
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
# BLUE STEEL parts (exec'd by build_nag.py; game id bps, build id nag). Traced from gridded zooms of Common Grade/New Age.jpg through refcam/nag_vp.py.
# Bore axis z = 0 at the crown (x = 0), rear = -x, near flank = +y. Ref parts (front -> back):
#   notched steel crown; fat rounded blue shroud with a separate curved top cover (11 raked slots, overhanging bright lip), channel with 11 round holes, front groove,
#   two cyan light channels; long steel top rail with 6 arched windows and a pivot screw; canted lamp puck; inner barrel + ring; humped rear cover over a charging rod;
#   blue magazine tube with a domed cap; pump = collar, worn flange, bulged polymer grip with 22 raised hexagons, two blue strap clamps on a dark block;
#   link plate with bolts; blue receiver (chamfered roof, sunk cover, charging boss + knob, speaker dots, end cone); black lower with ribs; open-hood reflex sight; ribbed pistol grip.
# Moving: Pump, Trigger. Glow = the cyan strips.
from mathutils.bvhtree import BVHTree
import numpy as _np
def ax_(px): return 354 - (px - 24) * .068                                  # photo row of the bore axis at column px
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

def LSP(): return full([(0, 28.2), (29.6, 28.2), (31.4, 25.6)] + cmc([(31.4, 25.6), (32.3, 18), (32.8, 8), (32.7, -4), (31.6, -15), (28.8, -25.5), (23.4, -34.5), (15.5, -41), (7, -44), (0, -44.6)], 4)[1:])
def cmc(P_, sub):
    out = []
    for i in range(len(P_) - 1):
        a, b, c, d = P_[max(i - 1, 0)], P_[i], P_[i + 1], P_[min(i + 2, len(P_) - 1)]
        for k in range(sub): t = k / sub; out.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in range(len(a))))
    return out + [P_[-1]]
def build_shroud():
    O_, D, B, E, W = M['blu'], M['dk'], M['blk'], M['edg'], M['brz']; p = []
    LS = LSP()
    x0 = xat(67, 350, 32); xa, za = CAM.at_y(972, 268, 31); xb_, zb = CAM.at_y(993, 340, 31); k = (xb_ - xa) / (zb - za); fr = lambda y, z: xa + k * (z - za)
    o = rloft([(x0, scl(LS, .965)), (x0 - 1.8, LS), (x0 - 180, LS), (x0 - 360, LS), (fr, LS)], O_); T = tree(o)
    TC = full(cmc([(0, 42.4), (8, 41.6), (15.5, 39.2), (22, 35.6), (27, 32), (30.6, 29.6)], 4) + [(33.4, 28.6), (33.6, 26.9), (28, 26.9), (0, 26.9)]); xt = xat(718, 262, 30); c = rloft([(x0, scl(TC, .975, 5)), (x0 - 1.6, TC), (x0 - 200, TC), (xt, TC)], O_); Tc = tree(c)
    SL = [[(258, 266), (276, 265), (292, 281), (290, 285), (275, 286)], [(301, 263), (320, 262), (335, 279), (333, 282), (318, 283)], [(343, 261), (362, 260), (378, 276), (376, 280), (361, 281)], [(386, 259), (405, 258), (420, 274), (418, 277), (404, 278)],
          [(427, 257), (443, 256), (460, 272), (458, 275), (444, 276)], [(462, 255), (479, 254), (496, 270), (494, 272), (480, 274)], [(503, 253), (520, 252), (535, 268), (533, 270), (520, 272)], [(543, 250.5), (561, 250), (575, 265), (573, 268), (560, 270)],
          [(581, 249), (599, 248), (614, 263), (612, 266), (600, 267)], [(620, 247), (637, 246), (652, 261), (650, 264), (637, 265)], [(658, 245), (675, 244), (690, 259), (688, 261), (676, 262)]]
    HL = [(82, 316), (148, 312), (211, 308), (272, 304), (333, 300), (392, 297), (449, 293), (504, 289.5), (559, 286), (612, 283), (665, 280)]
    det = []
    for s in (1, -1):
        for q in SL:                                                        # raked slots through the curved cover
            H = [hit(Tc, *a)[0] for a in q]; H = [h for h in H if h is not None]; P_ = [uv(h.x - at3(0, 0, 0).x, h.z - at3(0, 0, 0).z) for h in H]; sidecut(c, P_, 9.0, s)
            det.append(patch(Tc, q, s, B, -2.2, 9.0)); det.append(lnC(Tc, [q[1], q[2], q[3]], s, E, .3))
        for i, (a, b) in enumerate(HL):                                     # round holes in the channel under the lip
            h, n = hit(T, a, b); r = 3.6; P_ = [uv(h.x - at3(0, 0, 0).x + r * math.cos(t * math.pi / 8), h.z - at3(0, 0, 0).z + r * math.sin(t * math.pi / 8)) for t in range(16)]; sidecut(o, P_, 24, s)
            det.append(patch(T, [(a + 6.6 * math.cos(t * math.pi / 8), b + 6.6 * math.sin(t * math.pi / 8)) for t in range(16)], s, B, -1.6, 5.0)); det.append(strk([Vector((h.x + (r + .15) * math.cos(t * math.pi / 8), s * (h.y + .1), h.z + (r + .15) * math.sin(t * math.pi / 8))) for t in range(17)], .28, E))
        g = [(74, 414), (186, 405.5), (191, 402), (188, 398.5), (184, 398), (74, 406)]; g = [(a, b + 6) for a, b in g]
        H = [hit(T, *a)[0] for a in g]; P_ = [uv(h.x - at3(0, 0, 0).x, h.z - at3(0, 0, 0).z) for h in H if h is not None]; sidecut(o, P_, 24.5, s); det.append(plt(P_, s, 24.6, B, .25)); det.append(lnC(T, [(73, 411), (184, 403), (192, 405), (192, 410), (186, 414)], s, E, .4))
        det.append(lnC(Tc, [(66, 302.5), (210, 294.5), (360, 286.5), (530, 276.5), (716, 265)], s, E, .5)); det.append(lnC(Tc, [(64, 275), (62, 290), (64, 302)], s, E, .3)); det.append(lnC(Tc, [(703, 238), (714, 250), (718, 262)], s, E, .4))
        det.append(lnC(T, [(66, 318), (69, 350), (73, 385), (75, 408)], s, E, .45)); det.append(lnC(T, [(974, 272), (983, 300), (992, 336)], s, E, .4)); det.append(lnC(T, [(700, 284), (770, 281), (860, 275), (935, 270)], s, E, .4))
        det += strip(T, [(464, 371), (465, 363), (471, 354), (482, 350.5), (520, 348.5), (600, 343), (680, 337), (760, 331), (840, 325.5), (900, 321), (914, 317.5), (925, 308), (935, 297), (944, 284), (952, 273)], 13, s, D, .12)     # upper light channel
        det.append(lnC(T, [(470, 367), (484, 359), (600, 350), (760, 338), (896, 328), (914, 325), (926, 316), (940, 299), (955, 277)], s, E, .32)); det.append(lnC(T, [(461, 368), (463, 358), (470, 348), (484, 343.5), (600, 335.5), (760, 324), (896, 314), (908, 311), (919, 302), (931, 287)], s, B, .4))
        det += strip(T, [(790, 357), (860, 351.5), (930, 345.5), (993, 340)], 12, s, B, .12); det.append(lnC(T, [(790, 364), (880, 356.5), (991, 347)], s, E, .3))                                                                      # lower light channel
        det.append(lnC(T, [(465, 380), (468, 392), (463, 407)], s, B, .4)); det += stud(T, 454, 323, s, 2.6, E, B); det += stud(T, 464, 374, s, 2.6, W, B)
        det += stud(T, 782, 356, s, 5.6, W, None, .35, 28); det += stud(T, 782, 356, s, 4.3, D, None, .7, 24); det += stud(T, 782, 356, s, 2.6, W, B, 1.1)
    # slots expose the inner barrel; a black liner closes the front face round the bore
    p += [o, c] + det + [ann(x0 + .5, x0 - 3, 19.5, 26, D, 0, 44)]
    for t in range(10): a = 2 * math.pi * t / 10; q = at3(x0 + .5, 28.4 * math.cos(a) * .98, 30 * math.sin(a)); p.append(lathe3(q, q + Vector((.7, 0, 0)), [(0, 1.7), (1, 1.4)], W, 12))
    return J('Shroud', [q for q in p if q])

def build_barrel():
    S, D, B, E, O_, W = M['stl'], M['dk'], M['blk'], M['edg'], M['blu'], M['brz']; p = []
    b = xtube('cr', [(U(0), 9.4), (U(0), 17.4), (U(-1.2), 18.7), (U(-34), 18.7), (U(-34), 9.4), (U(0), 9.4)], 0, BV_, S, 48)
    c = gbox('nt', -13, 6, -40, 40, -4.6, 4.6); c.data.transform(Matrix.Translation(at3(0, 0, 0))); cut(b, c)
    b2 = lathe3(at3(-13, -40, 0), at3(-13, 40, 0), [(0, 4.6), (1, 4.6)], B, 20); cut(b, b2); p.append(b)
    p.append(xtube('bi', [(U(-3), 9.45), (U(-3), 8.2), (U(-60), 8.2), (U(-60), 9.45), (U(-3), 9.45)], 0, BV_, B, 32)); p.append(drum(-40, -44, 8.4, B, 0, 28))
    p += [ann(-9.5, -11.5, 18.2, 18.95, D, 0, 44), ann(-20, -30, 18, 20.4, D, 0, 44)]
    for s in (1, -1): p.append(strk([at3(-.1, s * math.sqrt(max(0, 17.6 ** 2 - z * z)), z) for z in (5, 8, 11, 14)], .3, E))
    # exposed inner barrel behind the slotted cover: sleeve, step ring, rear sleeve
    x1, x2 = xb(700), xb(748); p += [drum(x1 + 6, x2, 31.0, M['blu2'], 0, 56), ann(x2, x2 - 3, 28, 31.9, B, 0, 56), drum(x2 - 3, x2 - 24, 32.2, O_, 0, 56)]
    for a in (1, -1): p.append(strk([at3(x1 - 9, 31.05 * math.cos(t), 31.05 * math.sin(t)) for t in [(.35 + a * .0) + i * .1 for i in range(13)]], .3, E))
    # canted lamp puck between the shroud and the tube
    for s in (1, -1):
        P0, P1 = at_px(204, 455, 27), at_px(250, 449, 0); P0.y *= s; P1.y *= s
        p.append(lathe3(P0, P1, [(-.02, 12.4), (0, 13.4), (.95, 13.4), (1, 11.5)], M['tan'], 40)); ax = (P1 - P0); p.append(lathe3(P0 - ax * .05, P0, [(0, 11.8), (1, 12.3)], M['blu2'], 40))
        u = ax.normalized().orthogonal().normalized(); w = ax.normalized().cross(u); p.append(strk([P0 - ax * .03 + (u * math.cos(t * math.pi / 16) + w * math.sin(t * math.pi / 16)) * 12.6 for t in range(33)], .5, E))
    p.append(cq([(82, 424), (360, 402), (362, 440), (82, 456)], 7, 7, 1.5, B, r=2)); p.append(cq([(236, 424), (440, 406), (440, 424), (262, 442), (240, 442)], 22, 22, 3, M['blu2'], r=2))
    for s in (1, -1): p.append(ln(RP([(262, 440), (356, 431)], 22), s, 21.4, E, .3))
    return J('Barrel', [q for q in p if q])
def at_px(px, py, y): q = CAM.at_y(px, py, y); return at3(q[0], y, q[1])

def build_rail():
    S, D, B, E, W = M['rl'], M['dk'], M['blk'], M['edg'], M['brz']; Y = 13.0; p = []
    OL = [(63, 257), (74, 255), (300, 243), (430, 236), (680, 223), (720, 220.5), (729, 222), (738, 231), (738, 248), (731, 256), (725, 236), (720, 233), (700, 242), (360, 262), (66, 276)]
    o = cR(OL, Y, Y, .8, S, r=1)
    WN = [[(137, 276), (138, 267), (143, 261.5), (150, 259.5), (198, 257), (204, 259), (208, 274)], [(249, 272), (250, 260), (254, 255.5), (262, 254), (318, 250), (324, 253), (326, 266)], [(373, 264), (375, 252), (380, 247.5), (432, 244.5), (437, 247), (440, 259)],
          [(486, 257), (488, 246), (493, 241.5), (544, 238), (549, 241), (552, 254)], [(596, 251), (598, 240.5), (603, 236.5), (649, 233), (654, 236), (657, 248)], [(668, 247), (670, 237), (676, 233), (716, 230), (722, 233), (726, 246)]]
    for w in WN: pcut(o, RP(w, Y))
    p.append(o)
    for s in (1, -1):
        for w in WN: p.append(ln(RP(w[1:6], Y), s, Y, E, .28))
        p.append(ln(RP([(66, 257.5), (300, 244.5), (430, 237.5), (680, 224.5), (719, 222)], Y), s, Y, E, .5))
        q = R_(85, 262, Y); p += [yc(q[0], q[1], 5.4, s, Y - 1, Y + 1.0, W, 28), yc(q[0], q[1], 4.2, s, Y, Y + 1.5, S, 24), yc(q[0], q[1], 1.9, s, Y, Y + 1.7, B, 6)]
        p.append(ln(RP([(727, 222), (727, 233)], Y), s, Y, B, .4))
        for a, b in ((116, 262), (232, 257.5), (350, 251), (462, 245), (574, 239), (662, 234)): p += scr(a, b, Y, s, 1.6)
    p.append(cq([(120, 262), (330, 250), (330, 272), (120, 284)], 8, 8, .6, B, r=1))
    # raised spine along the front half, then a low sighting rib to the rear post
    p.append(cq([(72, 250), (80, 243), (242, 235), (262, 241), (262, 250), (72, 258)], 5, 8.5, 1.6, S, r=1)); p.append(cq([(262, 239.5), (700, 217.5), (722, 217), (722, 226), (262, 248)], 3, 6.5, 1.0, S, r=1))
    for k in range(9): a = 92 + 17 * k; p.append(cq([(a, 241.6 - .5 * k), (a + 4, 241.4 - .5 * k), (a + 4, 247 - .5 * k), (a, 247 - .5 * k)], 5, 8.8, .3, D, r=.4))
    for k in range(14): a = 285 + 30 * k; p.append(cq([(a, 238 - 1.5 * k), (a + 3, 237.8 - 1.5 * k), (a + 3, 243 - 1.5 * k), (a, 243 - 1.5 * k)], 3, 6.8, .3, D, r=.4))
    p.append(cq([(59, 249), (70, 248), (70, 272), (62, 273)], 9, 10, 1.4, D, r=1))
    return J('Rail', [q for q in p if q])

def build_cover():
    O_, O2, D, B, E, W, S = M['blu'], M['blu2'], M['dk'], M['blk'], M['edg'], M['brz'], M['stl']; p = []
    ST = [(752, 231, 256), (790, 230, 258), (830, 231, 255), (856, 225, 252.5), (884, 214.5, 249), (906, 210.5, 244), (930, 207.5, 238.5), (952, 206.5, 236.5), (968, 211, 235.5), (979, 219, 235)]; L = []
    for px, t, l in cmc(ST, 5):
        x = xat(px, (t + l) / 2, 22); zt, zl = zp(px, t, -4), zp(px, l, 29); h = zt - zl; L.append((x, full(cmc([(0, zt), (9, zt - .05 * h), (17.5, zt - .21 * h), (24.5, zt - .49 * h), (29.4, zl + 1.8)], 5) + [(29.8, zl), (27.5, zl - .1), (0, zl - .1)])))
    c = rloft(L, O_); T = tree(c); p.append(c)
    for s in (1, -1): p.append(lnC(T, [(774, 259), (830, 254), (884, 248), (930, 237.5), (977, 234.5)], s, E, .5)); p.append(lnC(T, [(756, 236), (768, 246), (773, 257)], s, E, .45)); p.append(lnC(T, [(790, 247), (860, 240), (925, 226), (970, 224)], s, O2, .25))
    p.append(cq([(752, 262), (986, 240), (984, 300), (756, 300)], 26, 26, 3, B, r=2))                                                       # dark core under the hump
    for s in (1, -1):
        Y = 27.5; p.append(cq([(768, 268), (864, 262), (866, 268), (780, 276), (772, 275)], Y, 3, 1.0, D, r=1, y=s * (Y - 3))); p.append(ln(RP([(772, 274), (780, 275.5), (865, 267.5)], Y), s, Y, E, .5))
        a, b = at_px(896, 257, 29), at_px(938, 253, 29); a.y *= s; b.y *= s; p.append(lathe3(a, b, [(0, 3.6), (.05, 4.7), (1, 4.7)], O2, 24)); p.append(lathe3(a, a + (b - a) * .09, [(-.4, 4.4), (0, 5.0), (1, 5.0)], W, 24))   # charging rod
        a, b = at_px(938, 253, 29), at_px(980, 250, 29); a.y *= s; b.y *= s; p.append(lathe3(a, b, [(0, 5.4), (.08, 6.0), (.92, 6.0), (1, 5.4)], D, 24))
        for px, py in ((948, 253), (974, 252)): q = R_(px, py, 33); p += [yc(q[0], q[1], 4.7, s, 28, 35.5, S, 24), yc(q[0], q[1], 3.4, s, 30, 36.3, E, 20)]
        p.append(ln(RP([(780, 270), (862, 264.5)], Y), s, Y, B, .5)); p.append(cq([(866, 262), (900, 254), (900, 268), (868, 270)], 26.5, 2, .8, B, r=1, y=s * 25))
    return J('Cover', [q for q in p if q])

ZT = zp(85, 477, 0)
def build_tube():
    O_, D, B, E, W = M['blu2'], M['dk'], M['blk'], M['edg'], M['brz']; p = []; R0 = 17.4; xf = xat(43, 480, 0); xe = xat(965, 397, 0)
    p.append(xtube('tb', [(U(xf), 0), (U(xf), 7.5), (U(xf - .6), 9.6), (U(xf - 1.6), 11.6), (U(xf - 3.2), 13.6), (U(xf - 5.4), 15.4), (U(xf - 7.8), 16.6), (U(xf - 10.5), R0), (U(xe), R0), (U(xe), 0)], 0, Vz(ZT), O_, 52))
    for px, w, r, m in ((71, .8, .3, E), (74, 1.4, .2, B), (82, .7, .3, E), (84, 1.2, .2, B)): x = xat(px, 477, 0); p.append(ann(x + w / 2, x - w / 2, R0 - 1, R0 + r, m, ZT, 52))
    p.append(drum(xf + .4, xf - 1, 5.2, D, ZT, 24)); p.append(drum(xf + .7, xf - 1, 2.0, B, ZT, 6))
    p.append(ann(xat(893, 400, 0), xat(900, 400, 0), R0 - 1, R0 + .6, B, ZT, 52)); p.append(ann(xat(945, 398, 0), xat(958, 398, 0), R0 - 1, R0 + .9, D, ZT, 52))
    p.append(cq([(890, 368), (1012, 357), (1010, 384), (890, 392)], 20, 20, 3, D, r=2))
    for s in (1, -1): p.append(ln(RP([(896, 374), (960, 368)], 20), s, 20, E, .3))
    return J('Tube', [q for q in p if q])

def build_pump():
    G, G2, D, B, E, W, O_, O2 = M['pol'], M['pow'], M['dk'], M['blk'], M['edg'], M['brz'], M['blu'], M['blu2']; p = []; zc = zp(284, 481, 0)
    p += [drum(xat(262, 482, 0), xat(312, 479, 0), 17.8, O2, zc, 52), ann(xat(270, 482, 0), xat(273, 482, 0), 17, 18.4, E, zc, 52), drum(xat(306, 480, 0), xat(315, 480, 0), 20.2, D, zc, 40)]
    p.append(cloft([(xat(a, 479, 0), 0, zc, b, c) for a, b, c in ((308, 20.5, 19.5), (311, 22.4, 21.2), (320, 23.0, 21.8), (324, 21.6, 20.6), (330, 21.6, 20.6), (334, 23.4, 22), (345, 23.4, 22))], M['stl'], 44)); 
    # bulged polymer fore-end: chamfered shoulder, near-vertical flank, tucked belly; raked front edge
    ST = [(341, 452, 531, 20), (364, 449, 536, 25.5), (400, 443, 538.5, 29.5), (480, 431, 541.5, 31), (545, 422, 543.5, 31.5), (612, 412.5, 533.5, 31.5), (680, 404, 510.5, 31), (770, 393, 488, 29.5), (826, 388, 480, 28.5)]; L = []
    zt = zp(560, 402, 25)
    for i, (px, e, b, w) in enumerate(ST):
        x = xat(px, (e + b) / 2, w); ze, zb = zp(px, e, w), zp(px, b, w * .6); H = full([(0, zt), (w * .62, zt), (w * .93, ze + 1.2), (w, ze - 5), (w, (ze + zb) / 2 - 4), (w * .9, zb + 8), (w * .62, zb), (0, zb - .4)])
        k = -.33 if i == 0 else -.2 if i == 1 else 0; zm = (ze + zb) / 2; L.append(((lambda y, z, x=x, k=k, zm=zm: x + k * (z - zm)) if k else x, H))
    f = rloft(L, G); T = tree(f); p.append(f)
    HX = [(426, 486, 17), (469, 483, 17), (512, 479, 17), (555, 475, 17), (596, 471, 16.5), (636, 467, 16), (676, 463, 16), (717, 453, 15), (758, 441, 15), (447, 517, 16), (489, 513, 16), (532, 509, 16), (574, 504, 16), (614, 499, 15.5), (655, 494, 15.5), (697, 486, 15), (739, 474, 14.5), (470, 536, 10), (512, 535, 11), (553, 532, 11), (594, 524, 11)]
    for s in (1, -1):
        for a, b, r in HX: p += hexC(T, a, b, r, s, G, G2)
        p.append(lnC(T, [(372, 448), (430, 440), (480, 431), (560, 420), (640, 409), (760, 395)], s, G2, .3)); p.append(lnC(T, [(356, 446), (344, 480), (330, 520)], s, G2, .3))
        for k in range(3): p.append(lnC(T, [(384 + 9 * k, 462 - k), (376 + 9 * k, 500 - k)], s, B, .4))
    p.append(cq([(770, 381), (930, 364), (930, 392), (770, 404)], 20, 20, 2, B, r=2))
    # clamp: dark block + two blue straps, worn lower lip, rivets, rear drum lug
    Y = 33.0; bk = cR([(803, 398), (886, 389), (890, 430), (886, 470), (879, 480), (872, 486), (862, 488), (858, 493), (792, 500.5), (781, 497), (771, 488), (800, 470)], Y - 1.5, Y - 1.5, 2.2, D, r=3); p.append(bk)
    for P_, lo in (([(816, 396), (841, 393), (848, 404), (852, 418), (852, 440), (848, 466), (846, 478), (811, 481), (814, 460), (817, 436), (814, 410)], [(811, 480), (846, 476)]),
                   ([(859, 391.5), (882, 389), (888, 401), (891, 418), (890, 440), (885, 462), (882, 474), (850, 477), (853, 456), (857, 432), (856, 406)], [(850, 476), (882, 472)])):
        c = cR(P_, Y + 1, Y + 1, 1.7, O_, r=2); Tk = tree(c); p.append(c); x0, x1 = P_[0][0], P_[1][0]
        for s in (1, -1):
            p.append(cq([(lo[0][0] - 1, lo[0][1] - 5), (lo[1][0] + 1, lo[1][1] - 5), (lo[1][0] + 1, lo[1][1] + 1), (lo[0][0] - 1, lo[0][1] + 1)], Y + 2.6, 2.2, .8, W, r=1, y=s * (Y + .6))); p.append(ln(RP([(lo[0][0], lo[0][1] - 4.4), (lo[1][0], lo[1][1] - 4.4)], Y + 2.6), s, Y + 2.6, E, .6)); p.append(lnC(Tk, [(x0 + 1, P_[0][1] + 2), (x1 - 1, P_[1][1] + 2)], s, E, .5)); p.append(lnC(Tk, [(P_[1][0] - .5, P_[1][1] + 3), P_[2], (P_[3][0] - 1, P_[3][1]), (P_[4][0] - 1, P_[4][1])], s, E, .35)); p.append(lnC(Tk, [(P_[0][0], P_[0][1] + 4), (P_[-1][0] + 1.5, P_[-1][1]), (P_[-2][0] + 1.5, P_[-2][1]), (P_[-3][0] + 1.5, P_[-3][1])], s, W, .5))
            for a, b in ((x0 + 5, P_[0][1] + 6), (x1 - 4, P_[1][1] + 6)): p += stud(Tk, a, b, s, 1.2, D, None, .4, 12)
    p.append(cq([(884, 428), (903, 427), (901, 438), (894, 446), (884, 448)], 14, 14, 2, M['tan'], r=2))
    for s in (1, -1): p.append(ln(RP([(793, 490), (858, 483), (872, 478)], Y - 1.5), s, Y - 1.5, W, .4))
    return J('Pump', [q for q in p if q])

def build_receiver():
    O_, O2, D, B, E, W, S = M['blu'], M['blu2'], M['dk'], M['blk'], M['edg'], M['brz'], M['stl']; Y = 26.0; p = []
    ST = [(1003, 243.5, 214.5), (1040, 241, 219), (1062, 240.5, 229), (1092, 247.5, 236), (1112, 250.5, 238.5), (1150, 249, 238), (1210, 246, 234), (1272, 242.5, 229), (1284, 250, 234), (1302, 260.5, 247), (1321, 262, 251)]; L = []; zb = zp(1180, 324, Y)
    for px, e, t in cmc(ST, 3): x = xat(px, 280, Y); ze, zt = zp(px, e, Y), zp(px, t, 11); L.append((x, full([(0, zt + .3), (11, zt), (19, zt * .45 + ze * .55), (Y - .5, ze + .7), (Y - .1, ze - .6), (Y - 4.6, ze - 1.4), (Y - 4.6, zb), (0, zb)])))
    o = rloft(L, O_); p.append(o); SD = {}
    fl_ = [(px, e + 1.0) for px, e, t in cmc(ST, 3)] + [CAM.proj(xat(px, 300, Y), Y, zb)[:2] for px in (1321, 1003)]
    for s in (1, -1): SD[s] = cq(fl_, Y, 3.2, .5, O_, r=.4, y=s * (Y - 3.2)); p.append(SD[s])
    T = tree(SD[1])
    # neck collar in front of the receiver, narrowing to the shroud
    N_ = [(972, 34), (984, 33), (996, 31.5), (1006, 29.5)]; p.append(cloft([(xat(px, 270, 20), 0, 6, 24.5, r) for px, r in N_], O2, 44)); p.append(cq([(984, 262), (1024, 258), (1026, 352), (996, 356)], 24, 24, 2.5, D, r=2))
    CV = [(1042, 281), (1046, 272), (1054, 268), (1148, 259.5), (1155, 262), (1157, 268), (1157, 292), (1152, 299), (1146, 300.5), (1058, 308), (1047, 306), (1042, 298)]
    BR = [(1168, 254), (1276, 243.5), (1279, 247), (1278, 259), (1172, 268), (1168, 265)]; BS = [(1170, 274), (1176, 271), (1209, 268), (1210, 272), (1206, 297), (1202, 300), (1172, 302), (1167, 298)]
    for s in (1, -1):
        q = RP(CV, Y); sidecut(SD[s], q, Y - 3.4, s); p += [plt(q, s, Y - 3.5, D, .3), rim(q, s, Y, .4)]
        p.append(cq([(1048, 279), (1056, 274), (1150, 265.5), (1152, 269), (1152, 290), (1148, 294), (1056, 302), (1048, 298)], Y - .8, 2.0, .8, M['pol'], r=2, y=s * (Y - 2.6)))                   # sunk cover
        c_ = R_(1058, 285, Y - .6); p += [yc(c_[0], c_[1], 3.2, s, Y - 2, Y - .35, B, 20), yc(c_[0], c_[1], 2.2, s, Y - 2, Y - .2, D, 18)]
        for a, b in (((1088, 284), (1150, 278.5)), ((1088, 292), (1150, 286.5))): p.append(ln(RP([a, b], Y - .6), s, Y - .6, M['pow'], .45))
        p.append(ln(RP([(1112, 270.5), (1148, 267.5)], Y - .6), s, Y - .6, E, .4))
        p.append(cq(BR, Y + 2.2, 2.4, 1.2, O_, r=1, y=s * Y)); p.append(ln(RP([(1171, 255.5), (1276, 245)], Y + 1.6), s, Y + 1.7, E, .5)); p.append(ln(RP([(1174, 267), (1230, 262)], Y + 1.2), s, Y + 1.5, E, .4)); p.append(ln(RP([(1170, 270), (1278, 261)], Y), s, Y, B, .8))
        p.append(cq(BS, Y + 1.6, 2.0, .9, O2, r=2, y=s * Y)); c_ = R_(1191, 285, Y + 2); p += [yc(c_[0], c_[1], 6.2, s, Y, Y + 2.6, B, 26), yc(c_[0], c_[1], 5.2, s, Y, Y + 6.5, S, 26), yc(c_[0], c_[1], 4.0, s, Y, Y + 7.4, W, 22)]
        for k in range(12): a = k * math.pi / 6; p.append(yc(c_[0] + 5.2 / MMPX * math.cos(a), c_[1] + 5.2 / MMPX * math.sin(a), .55, s, Y + 3, Y + 6.3, D, 6))
        for i in range(8):                                                   # speaker grille
            for j in range(8):
                if (i in (0, 7)) and (j in (0, 7)): continue
                c_ = R_(1216 + 3.05 * i, 276.4 + 2.9 * j - .26 * i, Y); p.append(yc(c_[0], c_[1], .55, s, Y - .4, Y + .12, B, 6))
        c_ = R_(1227, 284, Y); p.append(yc(c_[0], c_[1], 1.0, s, Y, Y + .35, M['wht'], 12))
        p.append(lnC(T, [(1284, 251), (1287, 268), (1285, 312)], s, B, .4))
        p.append(cq([(1022, 262), (1030, 262), (1031, 298), (1035, 312), (1034, 334), (1026, 338), (1022, 334)], Y + 1.2, 1.8, .7, O_, r=1, y=s * Y)); p.append(ln(RP([(1025, 264), (1026, 300), (1024, 334)], Y + 1.2), s, Y + 1.3, E, .5))   # front flange
        p.append(lnC(T, [(1004, 246), (1040, 243), (1062, 242.5), (1092, 249.5), (1112, 252.5), (1150, 251), (1272, 244.5), (1284, 252), (1302, 262.5), (1320, 264)], s, E, .5))
        for a, b, m, r in (((1034, 313), (1156, 303.5), E, .6), ((1034, 323), (1158, 313.5), E, .75), ((1036, 331), (1318, 308.5), B, .5), ((1160, 311), (1318, 298.5), E, .45)): p.append(ln(RP([a, b], Y), s, Y, m, r))
        p.append(cq([(1036, 317), (1158, 307.5), (1162, 314), (1036, 325)], Y + .7, 1.0, .5, M['stl'], r=1, y=s * Y))
        p.append(ln(RP([(1033, 285), (1041, 284)], Y), s, Y, E, .3)); p.append(lnC(T, [(1319, 265), (1319, 300)], s, E, .35))
        for a, b in ((1062, 253), (1140, 256), (1270, 290), (1303, 275)): p += scr(a, b, Y, s, 1.7)
    # link plate between shroud and receiver
    for s in (1, -1):
        Z_ = 27.0; p += [cq([(991, 276), (998, 271), (1006, 272), (1012, 280), (1010, 294), (1000, 298), (1000, 308), (992, 310)], Z_, 2, .8, S, r=3, y=s * (Z_ - 2)), cq([(1002, 297), (1022, 294), (1021, 346), (1002, 348)], Z_ - 1, 2.4, .8, D, r=1, y=s * (Z_ - 3))]
        c_ = R_(1004, 284, Z_); p += [yc(c_[0], c_[1], 5.2, s, Z_ - 1, Z_ + 1.0, M['wht2'], 28), yc(c_[0], c_[1], 3.6, s, Z_, Z_ + 1.5, B, 24), yc(c_[0], c_[1], 2.6, s, Z_, Z_ + 1.8, M['wht2'], 20), yc(c_[0], c_[1], 1.2, s, Z_, Z_ + 2, B, 6)]
        c_ = R_(997, 316, Z_); p += [yc(c_[0], c_[1], 4.0, s, Z_ - 3, Z_ + .7, D, 22), yc(c_[0], c_[1], 2.4, s, Z_, Z_ + 1.1, S, 18), yc(c_[0], c_[1], 1.3, s, Z_, Z_ + 1.3, B, 12)]
        p.append(plt(RP([(1008, 308), (1017, 307), (1017, 341), (1008, 342)], Z_ - 1), s, Z_ - .9, B, .3)); p.append(ln(RP([(1003, 296.5), (1021, 294)], Z_ - 1), s, Z_ - 1, E, .5))
        for k in range(4): p.append(ln(RP([(1009, 314 + 7 * k), (1016, 313.3 + 7 * k)], Z_ - .6), s, Z_ - .6, S, .4))
        p.append(cq([(994, 326), (1001, 328), (1005, 338), (1002, 348), (996, 350), (991, 345)], Z_, 1.8, .8, O2, r=2, y=s * (Z_ - 2)))
    # end cone
    p.append(cloft([(xat(px, 275, 0), 0, z, a, b) for px, z, a, b in ((1268, -4, 21.5, 24.4), (1284, -4, 21.5, 24.4), (1300, -4, 22.5, 24.6), (1312, -4.5, 22.5, 23.8), (1322, -7.5, 19.5, 21), (1333, -12.5, 15, 16.5), (1341, -16, 10.5, 12), (1348, -18.5, 6.5, 7.5), (1353, -20, 3, 3.4), (1354.5, -19.7, 1.5, 1.5))], M['cap'], 48, 2.0))
    p.append(cloft([(xat(px, 275, 0), 0, -4, 23.1, 25.1) for px in (1310, 1314)], B, 48, 2.0))
    return J('Receiver', [q for q in p if q])
def cloft(ST, m, n=36, pw=2.3):                                             # elliptical stations with their own centres [(x, yc, zc, ry, rz)]
    V = []
    for x, y, z, a, b in ST:
        for i in range(n): t = 2 * math.pi * i / n; c, s_ = math.cos(t), math.sin(t); V.append(tuple(at3(x, y + a * math.copysign(abs(c) ** (2 / pw), c), z + b * math.copysign(abs(s_) ** (2 / pw), s_))))
    return _mesh('cl', V, [tuple(range(n))[::-1], tuple(range(n * (len(ST) - 1), n * len(ST)))] + [(n * k + i, n * k + (i + 1) % n, n * (k + 1) + (i + 1) % n, n * (k + 1) + i) for k in range(len(ST) - 1) for i in range(n)], m)

def build_lower():
    G, G2, D, B, E, W, S = M['pol'], M['pow'], M['dk'], M['blk'], M['edg'], M['brz'], M['stl']; Y = 23.0; p = []
    o = cR([(1018, 343), (1032, 339), (1150, 329), (1320, 313.5), (1341, 313), (1347, 319), (1346, 329), (1341, 335), (1340, 345), (1331, 361), (1314, 366), (1307, 376), (1291, 379), (1100, 395), (1016, 404)], Y, Y, 2.4, G, r=3); T = tree(o); p.append(o)
    p.append(cR([(960, 372), (1022, 366), (1022, 402), (1014, 404), (1008, 411), (1000, 415), (961, 420)], Y - 2, Y - 2, 2.4, D, r=3)); p.append(cq([(973, 361), (1020, 353), (1021, 370), (974, 379)], Y + 1.5, Y + 1.5, 1.6, D, r=1))
    PN = [(1136, 333), (1286, 319), (1287, 345), (1150, 356.5), (1143, 355), (1138, 347)]
    for s in (1, -1):
        p.append(cq(PN, Y + 1.1, 1.4, .6, G, r=1, y=s * Y)); p.append(ln(RP([PN[5], PN[4], PN[3], PN[2]], Y), s, Y + .1, B, .5)); p.append(ln(RP([PN[0], PN[1]], Y + .9), s, Y + .9, G2, .3))
        for a, b in (((1161, 338.5), (1278, 327.5)), ((1170, 346.5), (1278, 336)), ((1172, 351.5), (1278, 342))): p.append(ln(RP([a, b], Y + 1.1), s, Y + 1.1, B, .75)); p.append(ln(RP([(a[0], a[1] + 1.8), (b[0], b[1] + 1.8)], Y + 1.1), s, Y + 1.1, G2, .32))
        c_ = R_(1057, 357, Y); p += [yc(c_[0], c_[1], 6.4, s, Y - 1, Y + .5, B, 26), yc(c_[0], c_[1], 5.0, s, Y, Y + 4.2, W, 26), yc(c_[0], c_[1], 4.4, s, Y, Y + 4.8, S, 24)]; p.append(plt([(c_[0] - 9, c_[1] + 1), (c_[0] + 9, c_[1] - 1), (c_[0] + 9, c_[1] + .6), (c_[0] - 9, c_[1] + 2.6)], s, Y + 4.7, B, .25))
        c_ = R_(1046, 378, Y); p += [yc(c_[0], c_[1], 1.7, s, Y - 1, Y + .5, S, 14), yc(c_[0], c_[1], .8, s, Y, Y + .7, B, 6)]
        q = RP([(1157, 360), (1187, 357), (1186, 363), (1178, 375), (1174, 378), (1152, 380)], Y); sidecut(o, q, Y - 2.2, s); p += [plt(q, s, Y - 2.3, B, .3)]; p.append(cq([(1160, 365), (1174, 363.5), (1173, 377), (1153, 379)], Y - .4, 1.3, .5, G2, r=1, y=s * (Y - 1.4)))
        p.append(ln(RP([(1285, 346), (1284, 378)], Y), s, Y - .3, B, .4)); p.append(ln(RP([(1026, 343), (1024, 402)], Y), s, Y, B, .5)); p.append(ln(RP([(1286, 319.5), (1340, 315)], Y), s, Y, G2, .3)); p.append(ln(RP([(1318, 347), (1339, 336)], Y), s, Y, B, .7))
        p.append(ln(RP([(976, 362), (1019, 354.5)], Y + 1.5), s, Y + 1.5, G2, .35)); p += scr(1303, 338, Y, s, 1.8) + scr(1112, 378, Y, s, 1.8) + scr(1236, 372, Y, s, 1.8)
    return J('Lower', [q for q in p if q])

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
def build_grip():
    G, G2, D, B, E, S = M['pol'], M['pow'], M['dk'], M['blk'], M['edg'], M['stl']; Y = 17.0; p = []
    o = fitloft([((1200, 386), (1291, 378), 17, 4), ((1200, 398), (1281, 392), 17, 4), ((1199, 412), (1277.5, 403), 17, 4), ((1194, 427), (1277, 415), 17, 4), ((1180, 436), (1277, 422), 17, 4), ((1171, 442), (1278, 427), 17, 4), ((1173, 448), (1281, 432), 17, 4), ((1182, 454.5), (1286, 439), 17, 3.8), ((1203, 458), (1296, 449), 16.5, 3.6),
                 ((1208, 473), (1302, 460), 16.2, 3.6), ((1214, 494), (1310, 477), 16.2, 3.6), ((1220, 517), (1318, 497), 16.4, 3.6), ((1226, 537), (1326, 516), 16.6, 3.6), ((1230.5, 555), (1336, 538), 16.8, 3.8), ((1227, 561), (1338, 545), 17, 3.9), ((1224, 567), (1338, 550), 17.2, 4), ((1224, 577), (1334, 557), 17.2, 4), ((1227, 582), (1328, 561), 16.4, 3.8)], G, 72, (8, 14, 13, 1.7)); T = tree(o); p.append(o)
    gd = cq([(1105, 392), (1113, 398), (1116, 404), (1118, 426), (1121, 436), (1128, 441), (1140, 441), (1151, 443.5), (1173, 442), (1206, 434), (1216, 420), (1216, 383)], 10, 10, 2.2, D, r=4)
    cut(gd, yprism(Qy([(1134, 402), (1139, 397), (1199, 392), (1203, 418), (1195, 432), (1165, 437), (1147, 435), (1134, 425)], 10), -60, 60, B)); p.append(gd)
    p.append(cq([(1270, 424), (1280, 427), (1294, 431), (1299, 438), (1297, 450), (1290, 449), (1272, 440)], 11, 11, 2.2, G, r=2))
    LF = [(1215, 468), (1227, 511), (1240, 553)]; RG = [(1252, 453), (1262, 463), (1270, 482), (1279, 501), (1286, 520), (1294, 541), (1291, 556)]
    def lerpP(P_, t):
        k = t * (len(P_) - 1); i = min(int(k), len(P_) - 2); f = k - i; return (P_[i][0] + (P_[i + 1][0] - P_[i][0]) * f, P_[i][1] + (P_[i + 1][1] - P_[i][1]) * f)
    for s in (1, -1):
        p.append(lnC(T, [(1200, 449), (1214, 440), (1230, 431.5), (1246, 430), (1258, 434), (1264, 444), (1269, 462), (1284, 500), (1294, 515), (1311, 523), (1317, 538), (1312, 555), (1298, 566), (1280, 573)], s, B, .55)); p.append(lnC(T, [(1200, 447), (1214, 438), (1230, 429.5), (1246, 428), (1259, 432)], s, G2, .35))
        p.append(lnC(T, [(1229, 559), (1244, 568), (1262, 573), (1280, 575)], s, B, .6)); p.append(lnC(T, [(1280, 575), (1272, 584), (1264, 591)], s, G2, .3)); p.append(lnC(T, [(1267, 445), (1280, 485), (1293, 514)], s, B, .35))
        p += [cq([(1280, 431), (1292, 434), (1295, 440), (1292, 446), (1284, 440)], 11.8, 1.4, .6, D, r=1, y=s * 11), ln(RP([(1281, 432), (1290, 435), (1294, 441)], 11.8), s, 12.3, G2, .3)]
        p += stud(T, 1300, 545, s, 2.4, D, B, .4) + stud(T, 1244, 408, s, 2.2, D, B, .4)
    return J('Grip', [q for q in p if q])

def build_optic():
    O_, D, B, E, S, G, W = M['blu'], M['opt'], M['blk'], M['edg'], M['stl'], M['pow'], M['brz']; p = []; Y = 17.0
    # one-piece arched hood tapering to the top, open right through; blue skin laid over the dark body, sill block at the bottom, glass at the back
    z0, z1, zs_ = zp(1072, 232, Y), zp(1072, 163.3, 0), zp(1100, 210.5, Y); r = 9.5
    def arch(g, zt, zb, r=r, n=9): w = lambda z: (11.2 + 5.8 * min(1, max(0, (z1 - z) / 42.0))) - g; k = w(zt - r); return full([(0, zt)] + [(k - r + r * math.sin(t * math.pi / 2 / n), zt - r + r * math.cos(t * math.pi / 2 / n)) for t in range(n + 1)] + [(w(zt - 18), zt - 18), (w((zt + zb) / 2 - 5), (zt + zb) / 2 - 5), (w(zb), zb), (0, zb)])
    xf = xat(1070, 200, Y); xr0, xr1 = xat(1090, 165.5, 4), xat(1103, 207, Y); fr = lambda z: xr1 + (xr0 - xr1) * max(0, min(1, (z - zs_) / (z1 - zs_)))
    zw = zp(1066, 206, Y - 4); A, I = arch(.5, z1 - .4, z0), arch(2.6, z1 - 2.5, zw, r - 2); p.append(tubeP(A, I, lambda z: xf, fr, D))
    A2, I2 = arch(0, z1, zs_), arch(1.4, z1 - 1.4, zs_ + 1.2, r - 1.4); bl = tubeP(A2, I2, lambda z: xf - 2.6, lambda z: fr(z) + 1.2, O_); Th = tree(bl); p.append(bl)
    A3, I3 = arch(2.5, z1 - 2.4, zw - .1, r - 2), arch(4.0, z1 - 3.9, zw + 1.6, r - 3.4); p.append(tubeP(A3, I3, lambda z: xf - 1.2, lambda z: xf - 3.2, B)); p.append(tubeP(A3, I3, lambda z: fr(z) + 4.5, lambda z: fr(z) + 2.0, B))
    global GLASS_; q_ = arch(3.6, z1 - 3.5, zw + 1.2, r - 3); GLASS_ = rloft([(lambda y, z: fr(z) + 3.8, q_), (lambda y, z: fr(z) + 3.0, q_)], M['gls'])
    for k in range(3): z_ = zw - 4 - 5 * k; p.append(strk([at3(xf + .1, y, z_) for y in (-13, 13)], .4, B))
    for s in (1, -1):
        p.append(lnC(Th, [(1075, 172), (1075.5, 190), (1074.5, 209.5), (1098, 208.5)], s, E, .4)); p.append(lnC(Th, [(1093, 172), (1097, 188), (1099.5, 206)], s, E, .35)); p += stud(Th, 1090, 198.5, s, 1.0, E, B, .2, 12)
    # base + electronics block behind the window
    p.append(cR([(1072, 211), (1101, 211), (1110, 213), (1186, 208.5), (1192, 212), (1194, 222), (1190, 226), (1130, 230), (1122, 238), (1098, 239), (1082, 236), (1072, 232)], Y - .4, Y - .4, 1.4, D, r=2)); p.append(cq([(1102, 206), (1150, 203), (1158, 205), (1161, 211), (1104, 216)], 8, 10, 1.4, D, r=1)); p.append(cq([(1108, 204.5), (1148, 202), (1148, 206), (1108, 208)], 4, 5.5, .5, B, r=1))
    p.append(cq([(1070, 230), (1200, 224), (1202, 236), (1080, 242)], 11, 11, 1.2, B, r=1))
    for s in (1, -1):
        c_ = R_(1091, 222, Y); p += [yc(c_[0], c_[1], 5.6, s, Y - 3, Y + .4, B, 26), yc(c_[0], c_[1], 4.6, s, Y - 2, Y + 2.2, G, 26), yc(c_[0], c_[1], 1.7, s, Y, Y + 2.4, B, 6)]
        for k in range(14): a = k * math.pi / 7; p.append(yc(c_[0] + 4.6 / MMPX * math.cos(a), c_[1] + 4.6 / MMPX * math.sin(a), .4, s, Y - .5, Y + 2.0, B, 6))
        p.append(tfit('PuU', (1102, 224.5), (1115, 223.5), Y - .35, s, M['wht'], 8)); p.append(ln(RP([(1130, 229.5), (1135, 224), (1190, 219)], Y - 1), s, Y - 1, B, .5));
        p += scr(1152, 230, Y - 5.6, s, 1.8) + scr(1178, 228, Y - 5.6, s, 1.8)
        p.append(ln(RP([(1050, 228), (1050, 228.2)], 5), s, 5, B, .1) if False else None)
    # rail behind the sight
    p.append(cq([(1160, 230), (1262, 222.5), (1266, 226), (1266, 234), (1160, 240)], 11, 11, 1.2, D, r=1))
    for k, (a, b) in enumerate(((1181, 220.5), (1205, 218.5), (1232, 217))): p.append(cq([(a, b), (a + 18, b - 1), (a + 23, b + 8.5), (a + 23, b + 11), (a + 3, b + 12)], 11.5, 11.5, 1.6, S if k else D, r=1)); [p.append(ln(RP([(a + 1, b + 1.5), (a + 18, b + .5)], 11), s, 11, E, .4)) for s in (1, -1)]
    return J('Optic', [q for q in p if q])

def build_glow():
    c = M['cyn']; o = []
    LS = LSP(); x0 = xat(67, 350, 32); t = rloft([(x0, LS), (x0 - 700, LS)], c); T = tree(t); bpy.data.objects.remove(t)
    UP = [[(485.5, 353), (505, 351.5), (524, 350)], [(535.5, 349.5), (555, 348), (575, 346.5)], [(585.5, 345.5), (605, 344), (624.5, 342.5)], [(635.5, 341.5), (655, 340), (674, 338.5)], [(683.5, 337.5), (701, 336), (719.5, 334.8)], [(729.5, 334), (747, 332.6), (765.5, 331.4)], [(775.5, 330.4), (793, 329), (811, 327.8)], [(820.5, 327), (838, 325.6), (855.5, 324.4)], [(865.5, 323.6), (882, 322.4), (898.5, 321)], [(915, 317), (921, 312.5), (927, 306.5), (933.5, 299)], [(938.5, 291.5), (944, 284), (950.5, 275)]]
    LO = [[(793.5, 357), (811, 355.6), (827.5, 354)], [(836.5, 353.6), (853, 352), (869.5, 350.4)], [(878, 349.8), (894, 348.4), (911, 346.8)], [(919.5, 346.2), (936, 344.8), (952, 343.2)], [(960, 342.8), (976, 341.4), (991.5, 340)]]
    for s in (1, -1):
        for q in UP: o += strip(T, q, 8.4, s, c, .55, .1)
        for q in LO: o += strip(T, q, 7.0, s, c, .55, .1)
    return join('Glow', [q for q in o if q])

def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('nag_' + n, a, b, **{**dict(metal=.6, rough=.45, wear='#a9a08e', edge=1.5, scratch=.8, dirt=.8, patch=.5, pits=.3, rust=.15), **k}, seed=sd)
    G_ = dict(edge=0, scratch=0, dirt=0, patch=0)
    img = bpy.data.images.load(os.path.join(_d, 'refcam', 'nag_wear.png')); img.colorspace_settings.name = 'Non-Color'; O0 = at3(0, 0, 0)
    def chips(ka, kb, c1, c2):
        def f(nt, c):
            x, y, z = nt.sub(c['x'], O0.x), nt.math('ABSOLUTE', c['y']), nt.sub(c['z'], O0.z); q = [nt.add(nt.add(nt.add(nt.mul(x, float(CAM.X[i])), nt.mul(y, float(CAM.Y[i]))), nt.mul(z, float(CAM.Z[i]))), float(CAM.T[i])) for i in range(3)]
            u = nt.math('DIVIDE', nt.add(nt.mul(nt.math('DIVIDE', q[0], q[2]), CAM.f), CAM.pp[0]), 1365.0); v = nt.sub(1.0, nt.math('DIVIDE', nt.add(nt.mul(nt.math('DIVIDE', q[1], q[2]), CAM.f), CAM.pp[1]), 768.0))
            t = nt.node('ShaderNodeTexImage', image=img, extension='CLIP'); nt.set(t.inputs['Vector'], nt.comb(u, v, 0.0)); s_ = nt.node('ShaderNodeSeparateColor'); nt.set(s_.inputs[0], t.outputs[0]); ch, ru = nt.mr(s_.outputs[0], .12, .45), nt.mr(s_.outputs[1], .04, .45)
            return {'base': nt.mixc(nt.mul(ru, kb), nt.mixc(nt.mr(c['n_med'], .3, .7), lin(c1), lin(c2)), lin('#33291d')), 'wearadd': nt.mul(nt.mul(ch, ka), nt.mul(nt.mr(nt.math('ABSOLUTE', nt.sep(nt.node('ShaderNodeNewGeometry').outputs['Normal'])[0]), .75, .9, 1.0, 0.0), nt.mr(nt.sep(nt.node('ShaderNodeNewGeometry').outputs['Normal'])[2], .9, .97, 1.0, 0.0)))}
        return f
    M['blu'] = W_('blu', '#5e7086', '#4d5e73', 86401, metal=.35, rough=.46, wear='#a39c8c', wear_metal=.35, wear_rough=.5, edge=1.3, scratch=.5, dirt=.8, patch=.2, rust=0, custom=chips(.95, .85, '#5c6c80', '#4e5d70'))
    M['blu2'] = W_('blu2', '#34434f', '#283540', 86402, metal=.4, rough=.42, wear='#8f8a7e', edge=1.2, scratch=.8, dirt=.8, patch=.4)
    M['rl'] = W_('rl', '#5b5c58', '#4a4a45', 86403, metal=.75, rough=.42, wear='#b9b6ac', edge=1.6, scratch=.7, dirt=1.1, patch=.4, rust=.15, custom=chips(.9, .8, '#4a4d4c', '#3a3c3b'))
    M['stl'] = W_('stl', '#75756f', '#5c5b55', 86404, metal=.85, rough=.38, wear='#c9c6bd', edge=1.6, scratch=1.0, dirt=1.0, pits=.5, rust=.25)
    M['dk'] = W_('dk', '#282c2f', '#1f2225', 86405, metal=.5, rough=.5, wear='#62645f', edge=1.0, scratch=.5)
    M['blk'] = W_('blk', '#0f1113', '#0a0b0c', 86406, metal=.4, rough=.6, wear='#303234', edge=.3, dirt=.4)
    M['edg'] = W_('edg', '#b5ae9f', '#968f80', 86407, metal=.6, rough=.4, edge=.3, scratch=.4, dirt=.6)
    M['brz'] = W_('brz', '#746956', '#594f40', 86408, metal=.8, rough=.42, wear='#bdb29a', edge=1.4, dirt=1.1, rust=.4)
    M['tan'] = W_('tan', '#6b685c', '#56544a', 86409, metal=.5, rough=.5, wear='#a8a290', edge=1.4, dirt=1.0)
    M['pol'] = W_('pol', '#373b3b', '#2d3131', 86410, metal=.05, rough=.62, wear='#5c5f61', edge=1.1, scratch=.5, dirt=.6, patch=.15, pits=0, rust=0)
    M['pol2'] = W_('pol2', '#4c5053', '#424649', 86417, metal=.05, rough=.58, **G_); M['pow'] = W_('pow', '#6c7174', '#5a5f62', 86411, metal=.1, rough=.55, **G_); M['cap'] = W_('cap', '#4a5054', '#3e4448', 86412, metal=.3, rough=.5, wear='#85888a', edge=1.0, dirt=.6)
    M['opt'] = W_('opt', '#363b3e', '#2c3033', 86413, metal=.3, rough=.5, wear='#7a7d7c', edge=1.3, scratch=.7, dirt=.6)
    M['wht'] = W_('wht', '#d2d2ca', '#c2c2ba', 86414, metal=.1, rough=.5, **G_); M['wht2'] = W_('wht2', '#a9aba6', '#8f918c', 86415, metal=.7, rough=.36, wear='#d8d8d4', edge=1.2)
    M['st2'] = W_('st2', '#8f8d85', '#75736b', 86416, metal=.85, rough=.34, wear='#d0cdc4', edge=1.2, dirt=.8); M['gd2'] = M['brz']; M['pin'] = M['dk']; M['gun'] = M['dk']
    energy('cyn', '#12cfc2', 1.2); M['gls'] = simple('nag_gls', '#2f8587', rough=.12)
    O = {}
    for n, f in (('Shroud', build_shroud), ('Barrel', build_barrel), ('Rail', build_rail), ('Cover', build_cover), ('Tube', build_tube), ('Pump', build_pump), ('Receiver', build_receiver), ('Lower', build_lower), ('Grip', build_grip), ('Optic', build_optic), ('Glow', build_glow)): O[n] = f(); O[n].name = n; print('PART', n, len(O[n].data.polygons), flush=True)
    O['OpticGlass'] = GLASS_; GLASS_.name = 'OpticGlass'
    tg = sm([(1170, 390), (1189, 389), (1190, 402), (1187, 418), (1180, 432), (1176, 432), (1176, 416), (1174, 402)], 0, 2); tp = [cast(tg, 4.0, 1.4, M['tan'], r=1.4)]
    for s in (1, -1):
        for a, b in ((1181, 403), (1182, 411), (1180, 419)): q = R_(a, b, 4); tp.append(yc(q[0], q[1], 1.0, s, 3.2, 4.15, M['blk'], 10))
    O['Trigger'] = join('Trigger', [o for o in tp if o]); O['Trigger'].name = 'Trigger'
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(xat(px, py, y), 1), round(zp(px, py, y), 1))
    pr('SIGHT', 1100, 190); pr('GRIP', 1250, 480); pr('FORE', 560, 480); pr('WIN', 1072, 188)
    tri_report(O)
    return finish(O, 'BlueSteel', {}, {'Pump': P3(*R_(560, 480, 0)), 'Trigger': P3(*R_(1182, 390, 0))})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 58) if o.name.split('.')[0] == 'Grip' else _nrm0(o, 24) if o.name.split('.')[0] in ('Shroud', 'Cover', 'Pump', 'Receiver', 'Lower', 'Rail', 'Tube') else _nrm0(o, *a, **k)
