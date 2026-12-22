_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'refcam', 'aen_vp.py'), encoding='utf8').read().split('if __name__')[0]); BV_ = PY0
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
# AETHER-9 v2 parts (exec'd by build_aen.py; game id ae9). Rebuilt part by part from gridded 3x zooms of refs/myth/ae9_ref.jpg, traced through refcam/aen_vp.py.
# Bore z = 0, x = 0 at the front pin, rear = -x, near flank = +y. Outlines that already fit the photo silhouette (v10, IoU 0.929) are kept; every part is rebuilt on them.
# Ref parts (front -> back):
#   two thin-walled brushed loops (rounded-rect rings, inner lip, dark bore), brushed top fin with a step, faceted brushed nose cap, pin boss with cyan core;
#   slate front cover + rear cover split by a curved seam, slate barrel shroud (oval, rounded rear end) with 7 countersunk holes and 2 cyan inlays;
#   brushed side plate with a stepped edge and a torx screw boss, brushed lower rail with 4 rounded windows;
#   round brushed slide tube with a domed rear end sweeping out of the cover; red-dot optic (hood, glass, cyan reticle, pill button with 2 slots, cross screw, rear riser);
#   slate receiver panel with AETHER-9 + wing emblem and a cyan bracket at the rear, ledge, cyan strip in a bezel, serrated steel slide stop in a notch, pin holes;
#   angular trigger guard with chamfers, steel trigger with pivot pins, web behind the guard;
#   rounded grip with a beavertail, stippled front panel with finger grooves and stippled back panel (both inside a lip), checkered steel mag release, lanyard slots;
#   flared mag base with a checkered front edge and a steel insert. Moving: Slide, Trigger, Mag.

def circ_px(cx, cy, r, n=16): return [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)]
def inpoly(x, y, P_):
    c = False; n = len(P_)
    for i in range(n):
        (x0, y0), (x1, y1) = P_[i][:2], P_[i - 1][:2]
        if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0: c = not c
    return c
def stip_(P_, s, y, m, d=9.0, r=.55):                                    # moulded stipple: staggered bumps inside a photo outline
    xs = [p[0] for p in P_]; ys = [p[1] for p in P_]; o = []; j = 0; yy = min(ys) + d * .5
    while yy < max(ys):
        xx = min(xs) + d * (.25 + .5 * (j % 2))
        while xx < max(xs):
            if inpoly(xx, yy, P_): o.append(yc(*R_(xx, yy, y), r, s, y - .3, y + .35, m, 6))
            xx += d
        yy += d * .87; j += 1
    return o
def chk_(x0, y0, x1, y1, nx, ny, s, y, m, t=.45):                        # checkering: grid of raised plates
    o = []; dx, dy = (x1 - x0) / nx, (y1 - y0) / ny
    for i in range(nx):
        for j in range(ny):
            a, b = x0 + i * dx, y0 + j * dy; o.append(plt(RP([(a + dx * .18, b + dy * .18), (a + dx * .82, b + dy * .18), (a + dx * .82, b + dy * .82), (a + dx * .18, b + dy * .82)], y), s, y + .05, m, t))
    return o
def loftz(st, m, n=36, p=2.0):                                          # tube with its own centre per station: [(x mm, z mm, ry, rz)]
    V = []; S_ = len(st)
    for x, zc, ry, rz in st:
        for i in range(n):
            t = 2 * math.pi * i / n; c, s_ = math.cos(t), math.sin(t)
            V.append(tuple(at3(x, ry * math.copysign(abs(c) ** (2 / p), c), zc + rz * math.copysign(abs(s_) ** (2 / p), s_))))
    F = [tuple(range(n))[::-1], tuple(range(n * (S_ - 1), n * S_))] + [(n * s + i, n * s + (i + 1) % n, n * (s + 1) + (i + 1) % n, n * (s + 1) + i) for s in range(S_ - 1) for i in range(n)]
    o = _mesh('lz', V, F, m)
    for f in o.data.polygons: f.use_smooth = len(f.vertices) == 4
    return o
def pz(px, top, bot):                                                    # station from a photo column: x mm, centre z, half height
    a, b = zc_(px, top), zc_(px, bot); return xat(px, (top + bot) / 2, 0), (a + b) / 2, abs(a - b) / 2
def ann_px(cx, cy, r0, r1, y, m):                                        # flat countersink ring round a photo hole, sloping into it
    a = [R_(cx + r1 * math.cos(2 * math.pi * k / 20), cy + r1 * math.sin(2 * math.pi * k / 20), y) for k in range(20)]
    b = [R_(cx + r0 * math.cos(2 * math.pi * k / 20), cy + r0 * math.sin(2 * math.pi * k / 20), y - 1.2) for k in range(20)]
    V = [(X(q[0]), y, Z(q[1])) for q in a] + [(X(q[0]), y - 1.2, Z(q[1])) for q in b]
    return _mesh('ar', V, [(i, (i + 1) % 20, 20 + (i + 1) % 20, 20 + i) for i in range(20)], m)

def loop8(x0, x1, ry, rz, iy, iz, m, zc):                               # thin-walled rounded-rect ring facing forward, eased front lip
    o = sloft([(x0, ry - 1.5, rz - 1.5), (x0 - 1.2, ry, rz), (x1 + 1.2, ry, rz), (x1, ry - 1.5, rz - 1.5)], m, zc, 36, 4.5)
    cut(o, sloft([(x0 + 4, iy, iz), (x1 - 4, iy, iz)], m, zc, 36, 4.5)); return o

def build_loops():
    S, B, D, E, C = M['brs'], M['blk'], M['dk'], M['edg'], M['cyn']; p = []
    p.append(loop8(16.0, 5.0, 20.0, 35.5, 13.0, 26.0, S, 12.5))                                                           # front ring
    p.append(loop8(7.0, -7.0, 22.0, 41.0, 15.0, 30.0, S, 19.5))                                                           # rear (taller) ring
    p.append(sloft([(15.2, 13.6, 26.6), (14.0, 13.6, 26.6)], E, 12.5, 36, 4.5))                                          # bright inner lip, front ring
    p.append(sloft([(6.2, 15.6, 30.6), (5.0, 15.6, 30.6)], E, 19.5, 36, 4.5))                                            # bright inner lip, rear ring
    p.append(sloft([(4.0, 12.6, 25.6), (2.5, 12.6, 25.6)], D, 12.5, 36, 4.5))                                            # dark bore wall seen through the front ring
    p.append(sloft([(-5.0, 14.6, 29.6), (-6.0, 14.6, 29.6)], D, 19.5, 36, 4.5))
    p.append(sloft([(5.2, 20.6, 36.0), (4.2, 20.6, 36.0)], D, 12.5, 36, 4.5))                                            # seam band between the rings
    fin = [(62, 196), (110, 186), (120, 178), (232, 180), (236, 190), (120, 192), (112, 199)]
    p.append(cq(fin, 6.0, 6.0, 1.6, S, r=2))                                                                               # brushed top fin with its step
    for s in (1, -1):
        p.append(ln(RP([(118, 180), (114, 198)], 6.2), s, 6.2, B, .3))                                                     # step seam on the fin
    NB = [(110, 368), (150, 360), (168, 400), (178, 450), (176, 510), (150, 540), (112, 532), (100, 470)]
    p.append(cR(NB, 19.0, 19.0, 4.0, S, r=3))                                                                               # faceted brushed nose block joining rings to shroud
    for s in (1, -1):
        p.append(ln(RP([(112, 450), (176, 452)], 19.1), s, 19.1, D, .3))                                                      # facet break
        p.append(ln(RP([(100, 470), (112, 532), (150, 540)], 19.1), s, 19.1, B, .3))
    for s in (1, -1):
        p.append(yc(*R_(110, 458, 19.0), 7.0, s, 17.5, 21.6, M['st2'], 28))                                                 # side pin boss on the nose block
        p.append(yc(*R_(110, 458, 19.0), 5.2, s, 21.0, 22.2, E, 24))                                                         # its bright face
        p.append(yc(*R_(110, 458, 19.0), 3.0, s, 21.6, 22.6, B, 18))                                                         # bore
        p.append(yc(*R_(110, 458, 19.0), 1.8, s, 21.8, 22.8, C, 12))                                                         # cyan core
        p.append(yc(*R_(130, 520, 19.0), 2.4, s, 18.6, 19.8, M['st2'], 12))                                                  # lower pivot pin
    for s in (1, -1):
        p += scr(150, 188, 6.0, s, 1.2)                                                                                      # fin rivets
        p += scr(205, 186, 6.0, s, 1.2)
        p.append(ln(RP([(118, 400), (166, 396)], 19.1), s, 19.1, D, .3))                                                     # upper facet break on the nose block
    return J('Loops', [o for o in p if o])

def build_receiver():
    S, B, D, C, E, W = M['slt'], M['blk'], M['dk'], M['cyn'], M['edg'], M['wht']; Y = 17.0; p = []
    RC = [(120, 192, 1), (200, 184), (470, 182), (620, 186), (760, 194), (830, 205), (1062, 204), (1088, 216), (1097, 240), (1095, 300), (1080, 345), (1040, 398),
          (1022, 418), (900, 432), (760, 448), (722, 450), (722, 300), (480, 272), (470, 345), (120, 350)]
    o = cS(RC, Y, Y, 7.0, S, r=4); p.append(o)
    PN = [(742, 300), (760, 272), (880, 266), (1088, 266), (1100, 280), (1102, 340), (1092, 356), (1060, 368), (760, 382), (742, 372)]
    p.append(cq(PN, Y + 1.0, Y + 1.0, 1.4, S, r=4))                                                                        # proud receiver panel carrying the name
    for s in (1, -1):
        p.append(ln(RP([(455, 182), (474, 200), (482, 240), (492, 264), (520, 270)], Y), s, Y, B, .5))                       # curved front / rear cover seam
        p.append(ln(RP([(492, 264), (600, 282), (718, 300)], Y), s, Y, B, .5))                                              # cover / plate seam
        p.append(ln(RP([(1062, 368), (1060, 380), (1040, 398)], Y + .5), s, Y + .5, B, .4))                                 # step under the panel
        p.append(ln(RP([(722, 386), (900, 378), (1040, 372)], Y), s, Y, B, .45))                                            # receiver / frame ledge
        p.append(plt(RP([(459, 325), (466, 322), (488, 286), (481, 284)], Y + .6), s, Y + .7, C, .5))                       # cyan inlay at the cover seam
        p.append(plt(RP([(456, 330), (470, 328), (494, 282), (480, 280)], Y + .2), s, Y + .3, B, .3))                       # its bezel
        p.append(plt(RP([(1082, 272), (1096, 272), (1096, 330), (1082, 330), (1084, 322), (1090, 322), (1090, 280), (1084, 280)], Y + 1.3), s, Y + 1.4, C, .5))   # cyan rear bracket
        p.append(plt(RP([(1078, 268), (1100, 268), (1100, 334), (1078, 334)], Y + 1.1), s, Y + 1.2, B, .25))
        for a, b in ((140, 225), (300, 216), (440, 214), (560, 236)): p += scr(a, b, Y, s, 1.8)                            # cover screws
        p.append(yc(*R_(1010, 432, Y), 3.2, s, Y - 2.0, Y + .3, B, 16))                                                    # rear pin hole
        p.append(yc(*R_(1010, 432, Y), 2.0, s, Y - 1.8, Y + .5, M['st2'], 12))
    p.append(tfit('AETHER-9', (813, 326), (976, 318), Y + 1.25, 1, W, 26))                                                  # stamped name
    WG = [[(781, 330), (770, 318), (752, 300), (764, 304), (781, 318)], [(778, 318), (762, 300), (752, 288), (766, 294), (780, 308)],     # near wing: 3 swept feathers
          [(776, 306), (764, 290), (758, 278), (770, 286), (779, 298)]]
    for q in WG + [[(2 * 783 - x, y) for x, y in f] for f in WG]: p.append(plt(RP(q, Y + 1.25), 1, Y + 1.35, W, .3))          # mirrored far wing
    p.append(plt(RP([(783, 310), (792, 336), (787, 336), (783, 324), (779, 336), (774, 336)], Y + 1.25), 1, Y + 1.35, W, .3))    # centre A chevron
    p.append(plt(RP([(780, 338), (786, 338), (783, 348)], Y + 1.25), 1, Y + 1.35, W, .3))                                     # tail point
    p.append(tfit('A9-0417', (840, 352), (930, 348), Y + 1.25, 1, M['edg'], 12))                                              # small serial stamp under the name
    for s in (1, -1):
        p.append(plt(RP([(830, 262), (1080, 262), (1080, 270), (830, 272)], Y - .3), s, Y - .2, B, .4))                        # dark channel under the slide
        p += scr(1062, 350, Y + 1.0, s, 1.4)                                                                                 # panel screws
        p += scr(760, 360, Y + 1.0, s, 1.4)
        p.append(ln(RP([(1040, 300), (1040, 360)], Y + 1.1), s, Y + 1.1, B, .35))                                            # panel split line ahead of the bracket
        p.append(ln(RP([(1086, 276), (1086, 326)], Y + 1.45), s, Y + 1.45, B, .2))                                           # bracket inner line
        p += scr(480, 300, Y, s, 1.4)                                                                                        # seam screw by the cyan inlay
    return J('Receiver', [o for o in p if o])

def build_slide():
    S, B, E, D = M['brs'], M['blk'], M['edg'], M['dk']; Y = 18.6; p = []
    SL = [(762, 197, 1), (830, 205), (1076, 200), (1108, 206), (1124, 234), (1118, 264), (1000, 272), (900, 262), (852, 250), (822, 228)]
    o = cS(SL, Y, Y, 6.0, S, r=5); p.append(o)                                                                                  # round-nosed brushed slide
    for s in (1, -1):
        for k in range(7): p.append(lnS(o, [(1000 + 12 * k, 232), (1000 + 12 * k, 262)], Y, s, B, .45))                      # rear serrations on the skin
        p.append(lnS(o, [(905, 214), (905, 258)], Y, s, D, .35)); p.append(lnS(o, [(1066, 208), (1070, 262)], Y, s, D, .35))  # seam rings
    for s in (1, -1):
        p.append(lnS(o, [(1098, 212), (1102, 262)], Y, s, D, .35))                                                         # domed rear cap seam
        p.append(lnS(o, [(840, 214), (900, 212)], Y, s, E, .25))                                                           # brushed top glint
    return J('Slide', [o for o in p if o])

def build_optic():
    S, B, D, C, G, E = M['slt'], M['blk'], M['dk'], M['cyn'], M['gls'], M['edg']; Y = 13.0; p = []
    hd = cS([(810, 212), (818, 120), (833, 100), (902, 98), (924, 114), (924, 214)], Y, Y, 3.0, D, r=4); p.append(hd)            # hood
    wz = zc_(866, 148); cut(hd, sloft([(xat(780, 148, 0), 9.0, 8.5), (xat(960, 148, 0), 9.0, 8.5)], D, wz, 28, 3.0))         # open sight window through the hood
    p.append(sloft([(xat(905, 148, 0), 9.6, 9.1), (xat(908, 148, 0), 9.6, 9.1)], M['edg'], wz, 28, 3.0))                      # bright lens rim at the rear of the window
    cut(p[-1], sloft([(xat(890, 148, 0), 8.6, 8.1), (xat(920, 148, 0), 8.6, 8.1)], D, wz, 28, 3.0))
    p.append(cR([(822, 200), (1060, 190), (1062, 216), (822, 220)], Y - 2, Y - 2, 3.0, D, r=3))                               # base plate
    p.append(cR([(1010, 176), (1060, 170), (1074, 182), (1074, 214), (1010, 214)], Y - 1, Y - 1, 3.0, D, r=3))                 # rear riser
    p.append(cR([(913, 104), (948, 110), (978, 140), (1002, 176), (1010, 210), (913, 212)], Y - 1, Y - 1, 2.5, S, r=3))        # emitter housing
    p.append(cR([(1000, 168), (1018, 166), (1018, 176), (1000, 178)], Y - 3, Y - 3, 1.0, B, r=1))                            # riser notch
    for s in (1, -1):
        p.append(cq([(919, 179), (976, 177), (976, 206), (919, 207)], Y + 1, Y + 1, .8, B, r=8))                               # pill button
        p.append(plt(RP([(924, 182), (946, 181), (946, 203), (924, 204)], Y + 1.0), s, Y + 1.05, D, .3))                  # two press slots
        p.append(plt(RP([(950, 181), (972, 180), (972, 202), (950, 203)], Y + 1.0), s, Y + 1.05, D, .3))
        p.append(ln(RP([(929, 192), (941, 192)], Y + 1.1), s, Y + 1.1, E, .25)); p.append(ln(RP([(955, 191), (967, 191)], Y + 1.1), s, Y + 1.1, E, .25))
        p += scr(907, 204, Y - .5, s, 1.5)                                                                                   # cross screw under the hood
        p += scr(1030, 200, Y - 1, s, 1.5)
    p.append(plt(RP([(880, 128), (893, 158), (887, 158), (880, 140), (873, 158), (867, 158)], Y + .5), 1, Y + .6, C, .5))     # cyan reticle
    p.append(plt(RP([(870, 150), (890, 150), (890, 154), (870, 154)], Y + .5), 1, Y + .6, C, .5))
    for s in (1, -1):
        p.append(yc(*R_(985, 160, Y - .5), 4.0, s, Y - 1.5, Y + .4, M['st2'], 20))                                           # windage dial
        for k in range(8): p.append(ln(RP([(985 + 4.3 * math.cos(k * .785), 160 + 4.3 * math.sin(k * .785)), (985 + 3.0 * math.cos(k * .785), 160 + 3.0 * math.sin(k * .785))], Y + .45), s, Y + .45, B, .25))   # dial knurl
        p += scr(850, 212, Y - 1.9, s, 1.3)                                                                                  # base clamp screws
        p += scr(1052, 204, Y - 1.9, s, 1.3)
        p.append(yc(*R_(940, 140, Y - .4), 2.2, s, Y - 1.2, Y + .1, C, 12))                                                  # emitter window
    for s in (1, -1):
        p.append(ln(RP([(940, 112), (972, 140)], Y - 1.05), s, Y - 1.05, B, .3))                                                 # emitter housing seam
    return J('Optic', [o for o in p if o])

def build_plate():
    S, B, E = M['brs'], M['blk'], M['edg']; Y = 17.8; p = []
    BP = [(478, 272), (722, 300), (722, 345), (700, 420), (650, 470), (610, 500), (570, 530), (520, 545), (470, 545)]
    p.append(cR(BP, Y, Y, 2.5, S, r=4))
    for s in (1, -1):
        p.append(yc(*R_(605, 490, Y + .3), 8.0, s, Y - .5, Y + 1.2, M['dk'], 24))                                            # screw boss ring
        p.append(yc(*R_(605, 490, Y + .9), 6.0, s, Y + .4, Y + 1.8, M['st2'], 24))
        p.append(yc(*R_(605, 490, Y + 1.5), 3.6, s, Y + 1.2, Y + 2.2, E, 18))
        p.append(yc(*R_(605, 490, Y + 2.0), 1.6, s, Y + 1.9, Y + 2.5, B, 6))                                                 # torx socket
    for s in (1, -1):
        p += scr(500, 290, Y + .2, s, 1.4)
        p += scr(700, 318, Y + .2, s, 1.4)
        p.append(ln(RP([(480, 520), (560, 520)], Y + .1), s, Y + .1, B, .3))                                                 # lower plate seam
    return J('Plate', [o for o in p if o])

def build_shroud():
    S, S2, B, C, E, D = M['slt'], M['brs'], M['blk'], M['cyn'], M['edg'], M['dk']; p = []
    zc = 7.0
    o = sloft([(-12.5, 18.0, 18.5), (-14.5, 20.6, 20.6), (-98.0, 20.6, 20.6), (-108.0, 19.5, 18.5), (-116.0, 16.0, 14.0), (-120.0, 11.0, 9.0)], S, zc, 40, 2.3); p.append(o)
    HO = ((325, 417), (370, 407), (412, 403), (305, 466), (351, 458), (394, 452), (436, 446))
    for cx, cy in HO: cut(o, yprism(Qy(circ_px(cx, cy, 14.5), 18.0), 6.0, 30.0, B))
    for cx, cy in HO:
        p.append(ann_px(cx, cy, 14.5, 18.0, 20.2, D))                                                                          # countersink ring round each hole
        p.append(yc(*R_(cx, cy, 8.0), 3.4, 1, 4.0, 9.0, B, 16))                                                              # dark bore seen inside
    p.append(octo(0.0, -13.0, 16.0, 17.5, 19.0, 20.5, S2, zc, .45))                                                           # faceted nose cap
    p.append(octo(-13.0, -15.0, 19.0, 20.5, 19.6, 21.0, D, zc, .45))                                                         # cap seam
    p.append(drum(4.5, -1.0, 4.6, M['st2'], 0.0, 24)); p.append(drum(5.2, 4.0, 3.0, E, 0.0, 18)); p.append(drum(5.6, 4.8, 1.6, C, 0.0, 12))   # pin boss, cyan core
    for s in (1, -1):
        p.append(plt(RP([(184, 372), (192, 370), (204, 410), (196, 413)], 19.5), s, 19.6, C, .5))                              # cyan inlays on the nose
        p.append(plt(RP([(200, 500), (207, 498), (210, 518), (203, 520)], 19.0), s, 19.1, C, .5))
        p.append(plt(RP([(180, 368), (196, 365), (208, 412), (192, 416)], 19.2), s, 19.3, B, .3))
        p.append(plt(RP([(196, 496), (211, 494), (214, 522), (199, 524)], 18.7), s, 18.8, B, .3))
    p.append(sloft([(-97.0, 20.9, 20.9), (-99.0, 20.9, 20.9)], D, zc, 40, 2.3))                                               # rear seam band
    for cx, cy in HO:
        p.append(ln(RP([(cx - 11, cy + 9), (cx, cy + 14), (cx + 11, cy + 9)], 20.6), 1, 20.6, E, .3))                         # bright lower lip of each hole
    return J('Shroud', [o for o in p if o])

def build_rail():
    S, B, D, E = M['brs'], M['blk'], M['dk'], M['edg']; Y = 13.0; p = []
    RL = [(150, 528, 1), (250, 518), (470, 478), (540, 470), (580, 480), (585, 520), (565, 552), (350, 588), (200, 591), (150, 574)]
    o = cS(RL, Y, Y, 4.0, S, r=4); p.append(o)
    WS = ([(225, 532), (318, 520), (318, 560), (232, 568), (222, 550)], [(334, 517), (394, 507), (394, 551), (334, 561)],
          [(406, 504), (462, 494), (462, 541), (406, 551)], [(478, 490), (528, 482), (528, 526), (478, 535)])
    for s in (1, -1):
        for W in WS:
            p.append(plt(RP(W, Y), s, Y + .05, B, .35))                                                                      # dark window recess
            p.append(plt(RP([(W[0][0] + 6, W[0][1] + 8), (W[1][0] - 6, W[1][1] + 8), (W[1][0] - 6, W[1][1] + 20), (W[0][0] + 6, W[0][1] + 20)], Y), s, Y + .45, D, .1))   # inner wall seen through it
    for s in (1, -1):
        for W in WS:
            p.append(ln(RP(W + [W[0]], Y), s, Y, E, .3))                                                                      # bright window rims
    p.append(cR([(140, 532), (160, 526), (166, 580), (146, 582)], 13.5, 13.5, 2.0, M['st2'], r=3))                             # front rail end cap
    for s in (1, -1):
        p += scr(190, 556, Y, s, 1.6)
        p += scr(548, 512, Y, s, 1.6)
    for s in (1, -1):
        p += scr(153, 556, 13.6, s, 1.2)                                                                                     # end cap screw
    return J('Rail', [o for o in p if o])

def build_frame():
    S, B, D, E, C = M['slt'], M['blk'], M['dk'], M['edg'], M['cyn']; Y = 14.0; p = []
    FR = [(600, 522), (650, 482), (722, 452), (900, 436), (1018, 416), (1034, 402), (1012, 432), (1018, 458), (1024, 492), (900, 520), (860, 560), (838, 520),
          (820, 500), (700, 505), (640, 508)]
    p.append(cR(FR, Y, Y, 4.0, S, r=4))
    p.append(cR([(800, 536), (852, 522), (892, 560), (880, 616), (822, 614)], 11.0, 11.0, 3.0, S, r=4))                        # web between guard and grip
    GD = [(564, 534), (595, 592), (640, 658), (720, 650), (862, 614), (858, 594), (820, 600), (665, 624), (616, 540), (600, 525)]
    p.append(cR(GD, 8.0, 8.0, 3.0, S, r=4))                                                                                     # angular trigger guard
    for s in (1, -1):
        p.append(ln(RP([(650, 486), (700, 470), (722, 460), (840, 446)], Y), s, Y, B, .35))
        p.append(plt(RP([(866, 368), (941, 366), (941, 428), (866, 430)], 18.1), s, 18.15, B, .3))                             # slide-stop notch
        p.append(cq([(875, 374), (935, 372), (935, 414), (875, 416)], 19.4, 19.4, 1.2, M['brs'], r=4))                        # serrated slide stop
        for k in range(6): p.append(ln(RP([(884 + 9 * k, 378), (884 + 9 * k, 410)], 19.45), s, 19.45, B, .3))
        p.append(plt(RP([(730, 386), (800, 384), (800, 404), (730, 406)], 17.2), s, 17.3, B, .3))                             # strip bezel
        p.append(plt(RP([(738, 392), (791, 391), (791, 399), (738, 400)], 17.6), s, 17.7, C, .5))                             # cyan strip
        p.append(yc(*R_(666, 412, Y + 2.5), 3.4, s, Y + 1.0, Y + 2.8, B, 16)); p.append(yc(*R_(666, 412, Y + 2.5), 2.2, s, Y + 1.5, Y + 3.2, M['st2'], 12))   # takedown pin
        p.append(yc(*R_(790, 478, Y), 1.8, s, Y - .5, Y + .6, M['st2'], 10)); p.append(yc(*R_(790, 492, Y), 1.8, s, Y - .5, Y + .6, M['st2'], 10))   # trigger pins
    for s in (1, -1):
        p.append(yc(*R_(907, 448, Y + 3), 1.6, s, Y + 1.5, Y + 3.4, B, 10))                                                  # rear frame pin
    for s in (1, -1):
        p.append(plt(RP([(800, 470), (830, 468), (830, 476), (800, 478)], Y + .1), s, Y + .2, B, .3))                         # trigger bar slot
        p.append(ln(RP([(722, 452), (900, 436), (1010, 420)], Y + .2), s, Y + .2, B, .35))                                   # dust-cover ledge seam
    for s in (1, -1):
        p.append(yc(*R_(796, 486, Y + .4), 1.2, s, Y, Y + .8, E, 8))                                                         # trigger pivot head
    return J('Frame', [o for o in p if o])

def build_grip():
    G, R, B, D, S, E = M['slt'], M['rub'], M['blk'], M['dk'], M['brs'], M['edg']; Y = 15.0; p = []
    GP = [(890, 560), (915, 520), (1018, 486), (1034, 502), (1070, 580), (1088, 690), (1094, 780), (1080, 792), (950, 808), (944, 760), (936, 690), (920, 615)]
    p.append(cR(GP, Y, Y, 7.0, G, r=6))
    GA = [(916, 612), (940, 596), (960, 600), (976, 640), (982, 700), (980, 760), (972, 790), (938, 800), (930, 760), (928, 712), (946, 690), (934, 660), (920, 650)]   # front panel, finger groove
    GB = [(1010, 512), (1030, 506), (1058, 560), (1076, 640), (1084, 700), (1080, 760), (1060, 770), (1052, 740), (1040, 690), (1030, 640), (1012, 590), (998, 548)]   # back panel
    for s in (1, -1):
        for P_ in (GA, GB):
            p.append(cR(P_, Y + .9, Y + .9, .8, R, r=5))                                                                      # rubber panel inside the lip
            p.append(ln(RP(P_ + [P_[0]], Y + .6), s, Y + .6, B, .35))                                                         # lip gap
            p += stip_(P_, s, Y + 1.0, R, 9.0, .6)                                                                            # stipple
        p.append(cq([(894, 568), (936, 562), (940, 600), (898, 606)], 16.4, 16.4, 1.0, S, r=4))                               # mag release
        p += chk_(900, 570, 934, 600, 5, 4, s, 16.45, E, .4)                                                                   # its checkering
        p.append(ln(RP([(1040, 742), (1062, 726), (1074, 734), (1052, 752)], Y + 1.8), s, Y + 1.8, E, .3))                    # lanyard slot rims
        p.append(plt(RP([(1044, 744), (1062, 730), (1070, 736), (1052, 750)], Y + 1.2), s, Y + 1.3, B, .3))
    for s in (1, -1):
        p.append(cR([(1000, 768), (1050, 760), (1060, 790), (1004, 798)], 15.5, 15.5, 1.5, S, r=3))                           # lanyard boss at the heel
        p.append(plt(RP([(936, 690), (978, 684), (980, 714), (938, 720)], Y + .7), s, Y + .8, D, .3))                          # finger groove recess
        p.append(ln(RP([(900, 562), (1000, 520)], Y + .3), s, Y + .3, B, .35))                                               # panel top step
    for s in (1, -1):
        p.append(plt(RP([(886, 560), (944, 554), (948, 610), (890, 614)], 16.0), s, 16.05, D, .25))                           # recess round the mag release
        p.append(ln(RP([(1012, 600), (1030, 640), (1040, 690), (1052, 740)], Y + 1.0), s, Y + 1.0, B, .3))                    # grip panel inner seam
    for s in (1, -1):
        p.append(cR([(924, 790), (1000, 782), (1002, 800), (928, 808)], 14.6, 14.6, 1.2, R, r=2))                            # rubber heel lip above the mag
        p.append(ln(RP([(1032, 500), (1062, 570)], Y + .4), s, Y + .4, B, .3))                                               # beavertail split
    return J('Grip', [o for o in p if o])

def build_mag():
    S, B, D, E = M['slt'], M['blk'], M['dk'], M['brs']; Y = 16.0; p = []
    MB = [(920, 800), (1064, 786), (1068, 820), (1060, 846), (966, 868), (918, 862), (914, 832)]
    p.append(cR(MB, Y, Y, 3.0, D, r=4))
    p.append(cR([(916, 770), (1058, 760), (1060, 800), (918, 812)], 12.0, 12.0, 1.5, D, r=2))                                  # mag body lip
    p.append(cR([(906, 846), (1000, 838), (1004, 856), (966, 866), (908, 860)], Y - 2, Y - 2, 1.5, M['st2'], r=2))             # steel floor plate
    for s in (1, -1):
        p.append(plt(RP([(1000, 816), (1040, 808), (1042, 822), (1002, 830)], Y + .2), s, Y + .3, E, .8))                     # steel insert
        p.append(ln(RP([(1002, 818), (1040, 810)], Y + 1.0), s, Y + 1.0, M['edg'], .2))
        p += chk_(912, 846, 998, 858, 10, 2, s, Y - 1.95, M['edg'], .35)                                                       # checkered front edge
    for s in (1, -1):
        p += scr(1030, 836, Y - .2, s, 1.3)                                                                                  # base plate screw
        p.append(ln(RP([(910, 836), (1062, 822)], Y + .1), s, Y + .1, B, .3))                                                # base / body seam
    return J('Mag', [o for o in p if o])

def build_all():
    materials()
    W_ = lambda n, a, b, sd, **k: wornH('aen_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#a9a69c', edge=1.1, scratch=.3, dirt=.45, patch=.3, pits=.0, rust=.0), **k}, seed=sd)
    G_ = dict(edge=0, scratch=0, dirt=0, patch=0)
    M['slt'] = W_('slt', '#4a5862', '#3f4c56', 82401, metal=.25, rough=.55, wear='#9aa6b0', edge=1.0, scratch=.35, dirt=.35)
    M['brs'] = W_('brs', '#b4b8bb', '#9a9ea2', 82402, metal=1.0, rough=.24, wear='#e2e4e6', edge=.7, scratch=1.2, dirt=.2)
    M['st2'] = W_('st2', '#8f9397', '#7a7e82', 82403, metal=.95, rough=.3, wear='#cfd0d2', edge=1.0, scratch=.6)
    M['dk'] = W_('dk', '#2e353c', '#272d33', 82404, metal=.35, rough=.5, wear='#5e666e', edge=.7, dirt=.4)
    M['blk'] = W_('blk', '#111316', '#0c0e10', 82405, metal=.3, rough=.6, wear='#33363a', edge=.3)
    M['rub'] = W_('rub', '#1e2226', '#191c20', 82406, metal=.05, rough=.85, wear='#4a4e54', edge=.4, dirt=.4)
    M['edg'] = W_('edg', '#c4c8cc', '#b0b4b8', 82407, metal=.9, rough=.26, edge=.3, scratch=.1)
    M['wht'] = W_('wht', '#dcdee0', '#cccfd2', 82408, metal=.5, rough=.35, **G_); M['cyn'] = W_('cyn', '#40f0ff', '#30e0f0', 82409, metal=.1, rough=.2, **G_)
    M['gls'] = W_('gls', '#18282e', '#122028', 82410, metal=.6, rough=.05, **G_)
    O = {}
    for n, f in (('Loops', build_loops), ('Receiver', build_receiver), ('Slide', build_slide), ('Optic', build_optic), ('Plate', build_plate), ('Shroud', build_shroud),
                 ('Rail', build_rail), ('Frame', build_frame), ('Grip', build_grip), ('Mag', build_mag)): O[n] = f(); O[n].name = n
    tg = sm([(790, 482), (818, 478), (822, 500), (806, 530), (790, 562), (782, 584), (772, 582), (774, 556), (786, 525), (790, 500)], 0, 3)
    tp = [cast(tg, 3.2, 1.2, M['brs'], r=1.4)]
    for s in (1, -1):
        for k in range(4): tp.append(ln(RP([(780 + 3 * k, 552 + 8 * k), (790 + 3 * k, 555 + 8 * k)], 3.3), s, 3.3, M['blk'], .25))   # trigger face grooves
    O['Trigger'] = join('Trigger', [o for o in tp if o]); O['Trigger'].name = 'Trigger'
    for o in O.values():                                                  # concave n-gon caps -> clean ear-clipped triangles (no streaks across panels)
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    print('SIGHT', round(xat(880, 145, 0), 1), round(zc_(880, 145), 1))
    tri_report(O)
    return finish(O, 'Aether', {}, {'Mag': P3(*R_(975, 800, 0)), 'Trigger': P3(*R_(790, 480, 0)), 'Slide': P3(*R_(950, 230, 0))})
