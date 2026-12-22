_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'refcam', 'bgb_vp.py'), encoding='utf8').read().split('if __name__')[0]); BV_ = PY0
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
# BIG BANG parts (exec'd by build_bgb.py; game id hxr, build id bgb). Traced from gridded zooms of Common Grade/Big Bang.jpg through refcam/bgb_vp.py.
# Bore axis z = 0 at the muzzle face (x = 0), rear = -x, near flank = +y. Ref parts (front -> back):
#   long olive barrel housing: big bore in the flat muzzle face, front sight fin, top rib, front panel seam, open side slot showing the inner barrel, small vertical slot,
#   stepped lower panel with seams, dark recess + screw at the muzzle foot, toothed under-rail (long front flat + 10 teeth);
#   polished steel barrel shroud with collars, olive round shroud, top strap with 2 screws, rear sight;
#   olive lower frame with MODEL Z-UTIL stamp, stamped serial plate with 2 screws, steel crane latch (two plates, 3 screws, big slotted screw), WARNING EXPOSED CYLINDER stamp;
#   big steel cylinder with flat hex-patterned flute panels and an "04" disc; rear frame with "04" disc, screws, hammer spur;
#   steel trigger guard (squared loop), steel trigger; black rubber grip with finger swells and a stippled inset panel. Moving: Cylinder, Hammer, Trigger, Latch.
MP = 3.0
def xs(px, py=232): return xat(px, py, 0)
def zs(px, py): return zc_(px, py)
def tube_px(pxa, pxb, pyc, rpx, m, n=36): return drum(xs(pxa, pyc), xs(pxb, pyc), rpx / MP, m, zs((pxa + pxb) / 2, pyc), n)
def ring_px(pxa, pxb, pyc, rpx, m, n=36): return ann(xs(pxa, pyc), xs(pxb, pyc), rpx / MP - 1.2, rpx / MP, m, zs((pxa + pxb) / 2, pyc), n)
def adj(P, Y):                                                                 # photo outline -> near-face outline: where an edge faces the far-face shift, the photo edge is the FAR face
    Q = [(p[0], p[1]) for p in P]; n = len(Q); A = sum(Q[i][0] * Q[(i + 1) % n][1] - Q[(i + 1) % n][0] * Q[i][1] for i in range(n)); sg = 1 if A > 0 else -1
    out = []
    for i, p in enumerate(P):
        a, b, c = Q[i - 1], Q[i], Q[(i + 1) % n]
        nx, ny = 0., 0.
        for u, v in ((a, b), (b, c)):
            ex, ey = v[0] - u[0], v[1] - u[1]; L = math.hypot(ex, ey) or 1; nx += sg * ey / L; ny += -sg * ex / L
        L = math.hypot(nx, ny) or 1; nx, ny = nx / L, ny / L
        x, z = CAM.at_y(b[0], b[1], Y); f = CAM.proj(x, -Y, z); dx, dy = f[0] - b[0], f[1] - b[1]; dl = math.hypot(dx, dy) or 1
        w = .5 * max(0., min(1., (nx * dx + ny * dy) / dl))
        out.append((b[0] - dx * w, b[1] - dy * w) + tuple(p[2:]))
    return out
def rbot(x): return 340 - .0218 * (x - 70)                                    # rail base underside row in the photo
def disc(cx, cy, r, y, m, n=28):                                               # flat disc decal (photo centre + px radius) on plane y
    return plt(RP([(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)], y), 1, y + .1, m, .2)
def ann_ring(cx, cy, r0, r1, y, m):
    a = [R_(cx + r1 * math.cos(2 * math.pi * k / 24), cy + r1 * math.sin(2 * math.pi * k / 24), y) for k in range(24)]
    b = [R_(cx + r0 * math.cos(2 * math.pi * k / 24), cy + r0 * math.sin(2 * math.pi * k / 24), y) for k in range(24)]
    V = [(X(q[0]), y + .4, Z(q[1])) for q in a] + [(X(q[0]), y + .4, Z(q[1])) for q in b]
    o = _mesh('ar', V, [(i, (i + 1) % 24, 24 + (i + 1) % 24, 24 + i) for i in range(24)], m)
    sol = o.modifiers.new('s', 'SOLIDIFY'); sol.thickness = .0004; return o
def stip(x0, y0, x1, y1, nx, ny, y, m, s=1):                                    # stipple bumps on a grip panel (staggered)
    o = []
    for i in range(nx):
        for j in range(ny):
            a = x0 + (i + .5 * (j % 2)) * (x1 - x0) / nx; b = y0 + j * (y1 - y0) / ny
            if not pin_(a + 1.5, b + 1.5, PN_): continue
            o.append(plt(RP([(a, b), (a + 3, b), (a + 3, b + 3), (a, b + 3)], y), s, y + .1, m, .35))
    return o
PN_ = [(1189, 314), (1233, 326), (1258, 402), (1284, 500), (1296, 598), (1287, 634), (1229, 648), (1197, 634), (1180, 558), (1170, 480), (1172, 402), (1178, 350)]
def pin_(x, y, P):
    c = False
    for i in range(len(P)):
        (a, b), (e, f) = P[i], P[i - 1]
        if (b > y) != (f > y) and x < (e - a) * (y - b) / (f - b + 1e-9) + a: c = not c
    return c
def hexrow(x0, y0, x1, y1, y, m, s=1):                                         # hex cells pressed into a cylinder flute panel
    o = []; n = 5; w = (x1 - x0) / n; h = y1 - y0
    for i in range(n):
        a = x0 + i * w
        for b, d in ((y0, .5), (y0 + h * .5, 0)):
            c = a + w * d * .5; Q = [(c + w * .25, b + h * .05), (c + w * .7, b + h * .05), (c + w * .85, b + h * .25), (c + w * .7, b + h * .45), (c + w * .25, b + h * .45), (c + w * .1, b + h * .25)]
            o.append(ln(RP(Q + [Q[0]], y), s, y, m, .3))
    return o

def build_housing():
    O_, G, B, D, W, E = M['olv'], M['olv2'], M['blk'], M['dk'], M['wht'], M['edg']; Y = 12.0; p = []
    HB = [(50, 156, 1), (60, 154), (612, 154), (614, 320), (72, 338), (50, 336)]
    p.append(cS(HB, Y, Y, 5.0, O_, r=3))                                                                                   # barrel housing
    p.append(cR([(64, 160), (612, 153), (612, 162), (64, 170)], 9.0, 11.0, 2.0, O_, r=1))                                   # top rib
    p.append(cR([(70, 160), (96, 154), (106, 145), (116, 146), (122, 159)], 3.0, 3.0, 1.0, O_, r=1))                         # front sight fin
    p.append(cR([(268, 272), (604, 264), (604, 318), (234, 328), (234, 304)], Y + .8, Y + .8, 1.2, G, r=2))                   # stepped lower panel
    xf = CAM.at_y(58, 232, Y)[0]; p.append(drum(xf - 1.4, xf - 8.0, 11.0, B, 0.0, 32))                                                           # bore
    p.append(ann(xf - 1.2, xf - 2.0, 11.0, 12.5, D, 0.0, 32))                                                        # bore crown
    p.append(ann(xf - .4, xf - 3.0, 10.4, 11.0, M['stl'], 0.0, 32))                                               # bright bore lip
    for s in (1, -1):
        p.append(ln(RP([(68, 176), (600, 166)], Y), s, Y, B, .45))                                                         # top rib seam
        p.append(ln(RP([(205, 176), (207, 332)], Y), s, Y, B, .5))                                                         # front panel seam
        p.append(ln(RP([(358, 172), (360, 262)], Y), s, Y, B, .4))
        p.append(ln(RP([(234, 304), (268, 272), (604, 264)], Y + .9), s, Y + .9, E, .25))                                 # bright step edge
        p.append(ln(RP([(470, 268), (470, 322)], Y + .9), s, Y + .9, B, .35)); p.append(ln(RP([(507, 267), (507, 321)], Y + .9), s, Y + .9, B, .35))   # lower panel seams
        p.append(plt(RP([(352, 204), (585, 198), (592, 213), (585, 228), (352, 234), (345, 219)], Y + .05), s, Y + .1, B, .4))   # open side slot
        p.append(ln(RP([(360, 212), (580, 207)], Y + .15), s, Y + .15, M['stl'], 1.2))                                     # inner barrel glint in the slot
        p.append(ln(RP([(352, 204), (585, 198), (592, 213), (585, 228), (352, 234), (345, 219), (352, 204)], Y + .2), s, Y + .2, E, .25))
        p.append(plt(RP([(333, 205), (345, 205), (345, 240), (333, 240)], Y + .05), s, Y + .1, B, .3))                     # small vertical slot
        p.append(plt(RP([(66, 284), (115, 282), (117, 318), (68, 320)], Y + .05), s, Y + .1, D, .6))                       # muzzle foot recess
        p += scr(84, 308, Y - .4, s, 2.0)                                                                                # its screw
        p += scr(247, 207, Y, s, 2.2); p += scr(245, 305, Y + .8, s, 1.2)
        p.append(ln(RP([(68, 178), (68, 330)], Y), s, Y, E, .3))                                                           # muzzle face edge highlight
        p.append(plt(RP([(98, 160), (112, 160), (112, 168), (98, 168)], Y + .1), s, Y + .2, D, .2))                        # worn patch / stamp
    p.append(tfit('BB-04', (120, 312), (180, 310), Y + .3, 1, W, 8))
    for s in (1, -1):
        p += scr(76, 168, Y, s, 1.0); p += scr(84, 166, Y, s, 1.0); p += scr(80, 172, Y, s, .9)                       # punched dot cluster by the muzzle
        p += scr(112, 157, 3.2, s, .9)                                                                                   # front sight pin
        p.append(ln(RP([(212, 330), (600, 322)], Y), s, Y, B, .3))                                                         # rail seat seam
        p.append(plt(RP([(150, 300), (170, 299), (170, 306), (150, 307)], Y + .05), s, Y + .1, E, .15))                    # worn chip
        p.append(plt(RP([(282, 318), (300, 317), (300, 323), (282, 324)], Y + .85), s, Y + .95, E, .15))                   # worn chip on the step panel
        p.append(plt(RP([(430, 196), (442, 196), (442, 200), (430, 200)], Y + .05), s, Y + .1, E, .15))                    # worn chip above the slot
        p.append(ln(RP([(212, 186), (350, 182)], Y), s, Y, B, .3))                                                         # upper panel line
    for s in (1, -1):
        p.append(ln(RP([(66, 284), (115, 282), (117, 318), (68, 320), (66, 284)], Y + .1), s, Y + .1, E, .2))           # muzzle recess edge
    p.append(cR([(84, 163), (128, 161), (128, 166), (84, 168)], 4.0, 4.0, .8, O_, r=1))                                     # front sight base
    return J('Housing', [o for o in p if o])

def build_rail():
    S, D, B = M['stl'], M['dk'], M['blk']; p = []
    p.append(cR([(66, 330), (626, 318), (626, 330), (70, rbot(70))], 12.0, 12.0, 1.5, D, r=1))                               # rail base
    p.append(cR([(70, rbot(70) - 2), (180, rbot(180) - 2), (180, 354), (62, 360)], 10.0, 10.0, 1.2, D, r=1))                 # long front flat
    for k in range(10):
        a = 240 + 39 * k; b = rbot(a) - 2
        p.append(cR([(a, b), (a + 23, b - .5), (a + 23, b + 8), (a, b + 8.5)], 10.0, 10.0, 1.2, D, r=1))                   # teeth
    for s in (1, -1):
        p.append(ln(RP([(70, rbot(70) - 6), (626, rbot(626) - 6)], 12.1), s, 12.1, B, .3))                                  # rail groove
        p += scr(150, 342, 10.2, s, 1.2); p += scr(600, 326, 12.2, s, 1.2)
    for s in (1, -1):
        p.append(ln(RP([(72, 350), (178, 348)], 10.1), s, 10.1, B, .3))                                                    # front flat groove
        p += scr(110, 350, 10.2, s, 1.1)
    p.append(cR([(612, rbot(612) - 2), (626, rbot(626) - 2), (626, rbot(626) + 6), (612, rbot(612) + 6)], 11.0, 11.0, 1.0, D, r=1))   # rear rail stop
    return J('Rail', [o for o in p if o])

def build_shroud():
    S, S2, O_, D, B = M['stl'], M['st2'], M['olv'], M['dk'], M['blk']; p = []
    sh = tube_px(608, 726, 204, 40, S); p.append(sh)                                                                         # polished steel shroud
    p.append(ring_px(608, 618, 204, 42, D)); p.append(ring_px(716, 728, 204, 42, D))                                       # collars
    ol = tube_px(726, 884, 205, 50, O_, 40); p.append(ol)                                                                  # olive round shroud
    p.append(ring_px(726, 734, 205, 52, M['olv2'])); p.append(ring_px(872, 884, 205, 52, M['olv2']))
    p.append(cR([(590, 140), (1030, 122), (1032, 146), (880, 150), (590, 165)], 9.0, 9.0, 2.0, O_, r=1))                     # top strap
    for s in (1, -1):
        p += scr(770, 152, 9.2, s, 2.6); p += scr(850, 150, 9.2, s, 2.6)
        p.append(lnS(sh, [(620, 186), (712, 183)], 11, s, M['edg'], .5))                                                   # shroud glint
        p.append(lnS(ol, [(740, 175), (868, 172)], 16, s, M['edg'], .4))
        p.append(lnS(ol, [(760, 215), (800, 214)], 16, s, B, .4))                                                          # wear scratch
        p.append(ln(RP([(595, 158), (1000, 146)], 9.1), s, 9.1, B, .3))                                                    # strap seam
    for s in (1, -1):
        p += scr(950, 133, 9.2, s, 2.2); p += scr(990, 131, 9.2, s, 2.2)                                                 # rear top strap screws
        p.append(lnS(sh, [(640, 230), (700, 228)], 11, s, B, .35))                                                         # shroud wear line
    p.append(ring_px(660, 666, 204, 41, D))                                                                                # mid shroud groove
    p.append(ring_px(800, 806, 205, 51, M['olv2']))                                                                        # olive shroud band
    return J('Shroud', [o for o in p if o])

def build_frame():
    O_, G, B, D, W, E = M['olv'], M['olv2'], M['blk'], M['dk'], M['wht'], M['edg']; Y = 14.0; p = []
    FR = [(598, 258), (730, 245), (880, 250), (1062, 330), (1095, 330), (1090, 378), (890, 382), (780, 372), (760, 364), (660, 366), (625, 352), (604, 338)]
    p.append(cS(FR, Y, Y, 5.0, O_, r=3))                                                                                   # lower frame
    RB = [(1053, 133), (1082, 135), (1086, 190), (1100, 203), (1147, 210), (1175, 262), (1180, 280), (1140, 300), (1095, 335), (1050, 335)]
    p.append(cS(RB, Y, Y, 5.0, O_, r=3))                                                                                   # rear frame
    p.append(cR([(1030, 132), (1034, 94), (1076, 93), (1080, 132)], 6.0, 6.0, 1.5, O_, r=1))                                # rear sight
    p.append(cR([(680, 302), (762, 299), (762, 326), (680, 329)], Y + .6, Y + .6, .8, G, r=1))                               # serial plate
    for s in (1, -1):
        p.append(plt(RP([(1049, 96), (1057, 96), (1057, 110), (1049, 110)], 6.1), s, 6.2, B, .3))                        # rear sight notch
        p += scr(690, 340, Y, s, 2.4); p += scr(762, 335, Y, s, 2.4)                                                     # plate screws
        p += scr(1100, 230, Y, s, 2.6); p += scr(1098, 314, Y, s, 2.6); p += scr(1066, 160, Y, s, 2.2)                   # rear frame screws
        p.append(ln(RP([(640, 350), (885, 352)], Y), s, Y, B, .3))
        p.append(ln(RP([(1062, 140), (1062, 330)], Y), s, Y, B, .4))                                                       # cylinder window rear edge
        p.append(ln(RP([(600, 262), (730, 250)], Y), s, Y, E, .25))
        
    p.append(ann_ring(1128, 270, 15, 18, Y + .3, W)); p.append(tfit('04', (1116, 270), (1140, 270), Y + .4, 1, W, 20))     # "04" disc on the frame
    p.append(tfit('MODEL Z-UTIL', (606, 248), (680, 246), Y + .3, 1, W, 8))
    p.append(tfit('WARNING CHASSIS CYLINDER', (606, 256), (686, 254), Y + .3, 1, W, 5))
    p.append(tfit('SP/A11-0010842', (684, 310), (758, 308), Y + .9, 1, W, 8))
    p.append(tfit('SO111-0013842', (684, 320), (758, 318), Y + .9, 1, W, 8))
    p.append(tfit('WARNING: EXPOSED CYLINDER', (935, 360), (1045, 356), Y + .3, 1, W, 7))
    for s in (1, -1):
        p.append(yc(*R_(1036, 107, 6.1), 1.4, s, 5.8, 6.6, W, 10)); p.append(yc(*R_(1068, 107, 6.1), 1.4, s, 5.8, 6.6, W, 10))   # rear sight dots
        p += scr(905, 365, Y, s, 1.8); p += scr(1080, 358, Y, s, 1.8)                                                    # guard screws
        p.append(ln(RP([(890, 352), (1060, 345)], Y), s, Y, B, .3))                                                        # cylinder window floor seam
        p.append(plt(RP([(1068, 170), (1080, 170), (1080, 200), (1068, 200)], Y + .1), s, Y + .2, D, .25))                 # cylinder latch slot
        p.append(yc(*R_(1128, 270, Y + .2), 19.5, s, Y - .2, Y + .25, G, 28))                                              # "04" disc base
    for s in (1, -1):
        p.append(ln(RP([(682, 304), (760, 301), (760, 324), (682, 327), (682, 304)], Y + .7), s, Y + .7, E, .2))         # serial plate border
        p += scr(1062, 124, 6.1, s, 1.2)                                                                                 # rear sight elevation screw
    return J('Frame', [o for o in p if o])

def build_latch():
    S, S2, B, D = M['stl'], M['st2'], M['blk'], M['dk']; Y = 15.0; p = []
    LA = [(705, 255), (720, 243), (800, 240), (840, 230), (855, 248), (852, 282), (780, 300), (735, 285), (705, 275)]
    p.append(cR(LA, Y, Y, 1.4, S, r=2))                                                                                    # upper crane plate
    LB = [(772, 295), (830, 290), (850, 318), (868, 340), (885, 372), (870, 395), (835, 398), (812, 380), (800, 330)]
    p.append(cR(LB, Y + .8, Y + .8, 1.4, S, r=2))                                                                          # lower crane arm
    for s in (1, -1):
        for a, b in ((727, 262), (850, 255), (805, 287)):
            p.append(yc(*R_(a, b, Y), 3.4, s, Y - .2, Y + 1.0, S2, 18)); p.append(yc(*R_(a, b, Y), 1.6, s, Y + .6, Y + 1.3, B, 8))   # plate screws
        p.append(yc(*R_(860, 360, Y + .8), 7.5, s, Y + .4, Y + 2.4, S2, 28))                                                # big slotted screw
        p.append(plt(RP([(848, 366), (872, 352), (874, 356), (850, 370)], Y + 2.4), s, Y + 2.5, B, .4))                     # its slot
        p.append(ln(RP([(776, 297), (830, 292), (866, 342)], Y + .9), s, Y + .9, M['edg'], .3))
    for s in (1, -1):
        p.append(yc(*R_(860, 360, Y + .8), 9.5, s, Y + .3, Y + .9, M['dk'], 28))                                            # big screw counterbore
        p.append(yc(*R_(727, 262, Y), 5.0, s, Y - .3, Y + .4, M['dk'], 18))                                                # ear washer
    for s in (1, -1):
        p += scr(836, 384, Y + .8, s, 1.4); p += scr(845, 305, Y + .8, s, 1.4)                                           # crane arm rivets
    return J('Latch', [o for o in p if o])

def build_hammer():
    S, B = M['stl'], M['blk']; p = []
    p.append(cR([(1087, 197), (1086, 157), (1090, 147), (1122, 147), (1123, 156), (1101, 160), (1100, 197)], 4.0, 4.0, 1.2, S, r=1))     # hammer spur
    for s in (1, -1):
        for k in range(4): p.append(ln(RP([(1100 + 6 * k, 148), (1100 + 6 * k, 155)], 4.1), s, 4.1, B, .25))             # knurl
    for s in (1, -1): p.append(yc(*R_(1093, 190, 4.2), 1.6, s, 3.8, 4.8, M['st2'], 10))                                  # hammer pivot
    return J('Hammer', [o for o in p if o])

def build_cylinder():
    S, S2, B, D, W = M['stl'], M['st2'], M['blk'], M['dk'], M['wht']; p = []
    x0, x1 = xs(884, 238), xs(1062, 238); zc = zs(970, 238); r = 100 / MP
    o = drum(x0, x1, r, S, zc, 12); p.append(o)                                                                            # faceted cylinder (12 flats)
    p.append(drum(x0 + .8, x0 - 3.0, r - .6, S2, zc, 12)); p.append(drum(x1 + 3.0, x1 - .8, r - .6, S2, zc, 12))            # chamfer bands
    p.append(drum(x0 + 2.0, x0, r * .55, D, zc, 24))                                                                       # front face recess
    for k in range(6):                                                                                                     # chamber mouths
        t = 2 * math.pi * k / 6; c = drum(x0 + 2.2, x0 - 1.0, 5.5, B, zc + math.sin(t) * r * .6, 16); c.location.y = math.cos(t) * r * .6; p.append(c)
    for k in range(6):                                                                                                     # 6 long flute recesses
        t = 2 * math.pi * k / 6 + .52; cy, cz = math.cos(t) * (r - 1.0), math.sin(t) * (r - 1.0)
        fl = sloft([(x0 - 9, 4.4, 2.4), (x0 - 13, 6.0, 2.8), (x1 + 13, 6.0, 2.8), (x1 + 9, 4.4, 2.4)], D, zc + cz, 16, 2.0)
        for v in fl.data.vertices: v.co.y += cy
        p.append(fl)
    for s in (1, -1):
        p += hexrow(915, 190, 990, 214, r + .2, M['blk'], s)                                                             # hex pattern, upper flat
        p += hexrow(912, 282, 990, 306, r + .2, M['blk'], s)                                                             # hex pattern, lower flat
        p.append(lnS(o, [(900, 230), (1050, 226)], r, s, M['edg'], .4))                                                    # glint
    p.append(ann_ring(1030, 248, 17, 21, r + .3, W)); p.append(tfit('04', (1016, 250), (1044, 248), r + .4, 1, W, 24))      # "04" disc
    for k in range(6):                                                                                                     # cylinder stop notches
        t = 2 * math.pi * k / 6 + .52; c = sloft([(x1 + 4.0, 1.6, 1.4), (x1 + 1.2, 1.6, 1.4)], B, zc + math.sin(t) * (r + .1), 10, 2.0); c.location.y = math.cos(t) * (r + .1); p.append(c)
    p.append(ann(x0 + .5, x0 - 1.2, r - 4.0, r - 2.6, D, zc, 36))                                                          # front face ring groove
    p.append(drum(x0 + 3.5, x0, 4.0, S2, zc, 20))                                                                          # ejector rod tip
    for s in (1, -1): p.append(lnS(o, [(895, 180), (1050, 176)], r, s, D, .3))                                             # flat edge line
    for s in (1, -1):
        p.append(plt(RP([(1022, 288), (1040, 288), (1040, 298), (1022, 298)], r + .2), s, r + .3, B, .3))                 # stop notch beside the 04 disc
        p.append(lnS(o, [(1035, 175), (1050, 175)], r, s, B, .8))                                                        # upper stop notch
        p.append(ln(RP([(912, 188), (992, 187), (996, 215), (914, 216), (912, 188)], r + .25), s, r + .25, M['edg'], .3))   # upper flat panel border
        p.append(ln(RP([(910, 280), (992, 279), (996, 307), (912, 308), (910, 280)], r + .25), s, r + .25, M['edg'], .3))   # lower flat panel border
    return J('Cylinder', [o for o in p if o])

def build_guard():
    S, B = M['stl'], M['blk']; p = []
    GD = [(922, 372), (942, 372), (944, 436), (952, 443), (1030, 441), (1034, 372), (1050, 372), (1056, 452), (1062, 466), (952, 467), (930, 460), (923, 444)]
    p.append(cR(GD, 6.0, 6.0, 1.6, S, r=2))                                                                                 # squared steel guard
    for s in (1, -1):
        p.append(ln(RP([(925, 458), (1045, 454)], 6.1), s, 6.1, B, .3))
        p.append(yc(*R_(932, 382, 6.0), 2.2, s, 5.6, 6.8, M['st2'], 12)); p.append(yc(*R_(1048, 382, 6.0), 2.2, s, 5.6, 6.8, M['st2'], 12))   # guard pins
    for s in (1, -1): p.append(ln(RP([(934, 380), (936, 450)], 6.1), s, 6.1, M['edg'], .25))                                # front bar glint
    for s in (1, -1): p.append(ln(RP([(960, 452), (1028, 450)], 6.1), s, 6.1, M['edg'], .25))                              # bottom bar glint
    return J('Guard', [o for o in p if o])

def build_grip():
    R_k, D, B, W = M['rub'], M['rb2'], M['blk'], M['wht']; Y = 15.0; p = []
    GP = [(1080, 300), (1140, 295), (1178, 270), (1217, 280), (1222, 296), (1212, 330), (1216, 362), (1238, 420), (1285, 500), (1312, 562), (1323, 630), (1323, 662), (1290, 680), (1250, 696), (1207, 710), (1168, 720), (1146, 712), (1140, 690), (1142, 650), (1148, 615), (1114, 585), (1116, 545), (1114, 505), (1096, 470), (1064, 452), (1056, 432), (1058, 385), (1070, 345)]
    p.append(cR(GP, Y, Y, 6.0, R_k, r=6))                                                                                   # rubber grip
    PN = [(1183, 305), (1238, 318), (1265, 400), (1291, 500), (1303, 600), (1293, 642), (1227, 656), (1191, 642), (1173, 560), (1163, 480), (1165, 400), (1171, 345)]
    p.append(cR(PN, Y + 1.2, Y + 1.2, 1.2, D, r=5))                                                                         # stippled inset panel
    for s in (1, -1):
        p.append(ln(RP(PN + [PN[0]], Y + .7), s, Y + .7, B, .45))                                                          # panel gap
        p += stip(1170, 316, 1290, 646, 13, 32, Y + 1.25, B, s)
    for s in (1, -1):
        p.append(ln(RP([(1200, 300), (1215, 296)], Y), s, Y, B, .3))                                                      # grip top / frame seam
        p.append(plt(RP([(1230, 640), (1250, 636), (1252, 642), (1232, 646)], Y + 2.4), s, Y + 2.5, M['rb2'], .2))         # moulded mark at the panel foot
        p += scr(1120, 300, 14.0, s, 1.6)                                                                                # grip-to-frame screw
    return J('Grip', [o for o in p if o])

def build_all():
    materials()
    W_ = lambda n, a, b, sd, **k: wornH('bgb_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b0ad9e', edge=1.6, scratch=.9, dirt=.8, patch=.6, pits=.3, rust=.1), **k}, seed=sd)
    G_ = dict(edge=0, scratch=0, dirt=0, patch=0)
    M['olv'] = W_('olv', '#5c5a48', '#4c4a3a', 84401, metal=.35, rough=.5, wear='#bdbcac', edge=1.8, scratch=1.2, dirt=.9, patch=.8)
    M['olv2'] = W_('olv2', '#545240', '#464434', 84402, metal=.3, rough=.55, wear='#a8a894', edge=1.2, dirt=1.0)
    M['stl'] = W_('stl', '#86888a', '#66686a', 84403, metal=.95, rough=.32, wear='#d4d5d5', edge=1.6, scratch=1.1, dirt=.9, pits=.7)
    M['st2'] = W_('st2', '#9a9c9e', '#7a7c7e', 84404, metal=.95, rough=.28, wear='#e0e0e0', edge=1.4, scratch=.8)
    M['dk'] = W_('dk', '#2e2e2a', '#242420', 84405, metal=.6, rough=.5, wear='#5c5e5a', edge=.8)
    M['blk'] = W_('blk', '#121312', '#0c0d0c', 84406, metal=.4, rough=.6, wear='#333432', edge=.3)
    M['edg'] = W_('edg', '#c8c8be', '#b4b4aa', 84407, metal=.6, rough=.35, edge=.3, scratch=.2)
    M['wht'] = W_('wht', '#d0d0c4', '#c0c0b4', 84409, metal=.1, rough=.5, **G_)
    M['rub'] = W_('rub', '#262626', '#1e1e1e', 84410, metal=0, rough=.8, wear='#3a3a3a', edge=.6, scratch=.3, dirt=.7, patch=.3, pits=0, rust=0)
    M['rb2'] = W_('rb2', '#1c1c1c', '#161616', 84411, metal=0, rough=.9, wear='#303030', edge=.4, scratch=.2, dirt=.6, patch=.2, pits=0, rust=0)
    O = {}
    for n, f in (('Housing', build_housing), ('Rail', build_rail), ('Shroud', build_shroud), ('Frame', build_frame), ('Latch', build_latch), ('Hammer', build_hammer),
                 ('Cylinder', build_cylinder), ('Guard', build_guard), ('Grip', build_grip)): O[n] = f(); O[n].name = n
    tg = sm([(1008, 380), (1020, 382), (1022, 405), (1012, 428), (995, 443), (984, 441), (999, 420), (1006, 400)], 0, 3)
    tp = [cast(tg, 3.2, 1.2, M['stl'], r=1.4)]
    for s in (1, -1):
        for k in range(3): tp.append(ln(RP([(1004 + 2 * k, 400 + 8 * k), (1014 + 2 * k, 402 + 8 * k)], 3.3), s, 3.3, M['blk'], .25))
    O['Trigger'] = join('Trigger', [o for o in tp if o]); O['Trigger'].name = 'Trigger'
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    print('SIGHT', round(xs(1047, 100), 1), round(zs(1047, 100), 1), 'FRONT', round(xs(110, 140), 1), round(zs(110, 140), 1), 'GRIP', round(xs(1150, 380), 1), round(zs(1150, 380), 1))
    tri_report(O)
    return finish(O, 'Big Bang', {}, {'Cylinder': P3(*R_(970, 238, 0)), 'Trigger': P3(*R_(1010, 382, 0)), 'Hammer': P3(*R_(1093, 190, 0)), 'Latch': P3(*R_(727, 262, 0))})
