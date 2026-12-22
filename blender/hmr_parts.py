# HV-50 / THE HAMMER parts (exec'd by build_hmr.py; game id hvr). Traced on Common Grade/The Hammer.jpg through refcam/hmr_vp.py. Muzzle x = 0 (photo 16, 401), rear = -x, near flank = +y.
# Ref parts: octagonal 2-port brake with knurled end cap, heavy top shroud (4 hexagonal vents on the top chamfer, amber light strips, ribbed dark recess, upper port, front sight),
# lower shroud with a proud clipped side panel + square button, frame with bronze side plate + dark hex panel, topstrap with rear sight, 6-shot fluted cylinder with amber glow ring,
# cylinder latch, hammer, trigger + guard, checkered wrap-around grip with medallion screw, bronze butt cap with amber light. Moving: Cylinder, Hammer, Trigger.
_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'refcam', 'hmr_vp.py'), encoding='utf8').read().split('if __name__')[0]); BV_ = PY0
for _k in ('photo_kit', 'cast_kit', 'mould_kit'): exec(open(os.path.join(_d, _k + '.py'), encoding='utf8').read())
def sm(P_, y, d=5): return ro(RP(P_, y), d, 3)
def ann(x0, x1, r0, r1, m, z=0.0, n=44, e=.8): return xtube('an', [(U(x0), r0), (U(x0), r1 - e), (U(x0 - e), r1), (U(x1 + e), r1), (U(x1), r1 - e), (U(x1), r0), (U(x0), r0)], 0, Vz(z), m, n)
def drum(x0, x1, r, m, z=0.0, n=44, e=.8): return xtube('dr', [(U(x0), 0), (U(x0), r - e), (U(x0 - e), r), (U(x1 + e), r), (U(x1), r - e), (U(x1), 0)], 0, Vz(z), m, n)
def at3(x, y, z): return Vector((X(U(x)), y, Z(Vz(z))))
def scr(px, py, y, s, r=2.6, m=None):
    q = R_(px, py, y); m = m or M['st2']; return [yc(q[0], q[1], r, s, y - .8, y + .7, m, 16), yc(q[0], q[1], r * .42, s, y + .2, y + .95, M['blk'], 6)]
def octo(x0, x1, r0, r1, m, z=0.0):                                         # octagon prism along the bore, flats on top/sides, tapering r0 -> r1
    V = []; k8 = [(math.cos(math.pi / 8 + k * math.pi / 4) / math.cos(math.pi / 8), math.sin(math.pi / 8 + k * math.pi / 4) / math.cos(math.pi / 8)) for k in range(8)]
    for x, r in ((x0, r0), (x1, r1)): V += [tuple(at3(x, a * r, z + b * r)) for a, b in k8]
    F = [tuple(range(8))[::-1], tuple(range(8, 16))] + [(i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i) for i in range(8)]
    me = bpy.data.meshes.new('oc'); me.from_pydata(V, [], F); o = bpy.data.objects.new('oc', me); bpy.context.collection.objects.link(o)
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); return mat(o, m)
def zprism(P_, z0, z1, m):
    V = [tuple(at3(x, y, z)) for z in (z0, z1) for x, y in P_]; n = len(P_)
    F = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    me = bpy.data.meshes.new('zp'); me.from_pydata(V, [], F); o = bpy.data.objects.new('zp', me); bpy.context.collection.objects.link(o)
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); return mat(o, m)
def yprism(Q, y0, y1, m):
    V = [tuple(at3(x, y, z)) for y in (y0, y1) for x, z in Q]; n = len(Q)
    F = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    me = bpy.data.meshes.new('yp'); me.from_pydata(V, [], F); o = bpy.data.objects.new('yp', me); bpy.context.collection.objects.link(o)
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); return mat(o, m)
def hexv(cx, cy, w=32, h=21): return [(cx - w, cy + 1), (cx - w * .55, cy - h), (cx + w * .55, cy - h - 2), (cx + w, cy - 1), (cx + w * .55, cy + h), (cx - w * .55, cy + h + 2)]

def build_barrel():
    S, D, B, K = M['stl'], M['dk'], M['blk'], M['st2']; p = []
    xe, xb = xat(60, 400, 0), xat(320, 386, 0); zb = 0.0
    o = octo(xe - 1, xb + 2, 17.4, 18.0, S, zb)
    for a, b in ((95, 150), (165, 232)): cut(o, gbox('pt', xat(a, 390, 18), xat(b, 388, 18), -40, 40, zb - 9.5, zb + 9.5))      # two side ports straight through
    p.append(o)
    c = octo(0, xe, 18.6, 18.6, K, zb); cut(c, drum(2, -30, 7.0, B, zb, 28)); p.append(c)                                    # knurled end cap with the bore
    p += [drum(-1, -34, 7.2, B, zb, 28), ann(xe, xe - 2.5, 14, 17.9, D, zb, 8, .3)]
    for sg in (1, -1):                                                                                                          # diamond knurl on the cap
        for k in range(16):
            a0 = 2 * math.pi * k / 16; p.append(mat(tube_path('kn', [at3(-1.5 + (xe + 1.5) * i / 4,18.9 * math.cos(a0 + sg * i * .22), zb + 18.9 * math.sin(a0 + sg * i * .22)) for i in range(5)], .38, B, 3), B))
    for a, b in ((95, 150), (165, 232)):
        xa, xb_ = xat(a, 390, 18), xat(b, 388, 18); p += [drum(xa + .2, xb_ - .2, 10.5, D, zb, 24)]                                 # bore liner seen through the ports
    p.append(drum(xb + 2, xat(345, 386, 0), 15.0, D, zb, 32, .6))
    return J('Barrel', [o for o in p if o])

def build_shroud():
    S, S2, D, B, A, E = M['stl'], M['st2'], M['dk'], M['blk'], M['amb'], M['edg']; Y = 19.0; p = []
    ST = [(318, 214, 1), (338, 196), (890, 176), (905, 196), (905, 272), (330, 286, 1)]
    o = cR(ST, Y, Y, 7.0, S, r=4); p.append(o)
    LS = [(322, 300, 1), (905, 266), (905, 420), (840, 420), (780, 430), (700, 440), (600, 452), (520, 461), (440, 471), (410, 456), (330, 442, 1)]
    o2 = cR(LS, Y + 1, Y + 1, 6.0, S, r=4); p.append(o2)
    p.append(cq([(330, 280), (905, 260), (905, 274), (332, 294)], Y - 2, Y - 2, 1.5, B, r=1))                                          # dark seam between the two shells
    zp = zat(330, 240, 0)
    p += [ann(xat(318, 240, 0) + 1, xat(318, 240, 0) - 8, 5.5, 9.0, S2, zp, 32, .6), drum(xat(318, 240, 0) - 1, xat(318, 240, 0) - 20, 5.6, B, zp, 24)]   # upper port
    p.append(cq([(368, 184), (426, 180), (430, 204), (366, 206)], 4, 4, 1.2, D, r=1))                                                    # front sight blade
    for cx, cy in ((530, 218), (645, 210), (740, 204), (830, 199)):
        Q = [CAM.at_y(a, b, Y) for a, b in hexv(cx, cy, 30, 18)]; cut(o, yprism(Q, -Y - 4, Y + 4, B))          # hex windows straight through the upper shroud
        p.append(yprism([CAM.at_y(a, b, 0) for a, b in hexv(cx, cy, 30, 18)], -1.2, 1.2, D))   # centre web seen through the window
    PN = [(440, 318), (800, 294), (812, 304), (808, 428), (472, 458), (446, 450)]
    for s in (1, -1):
        for P_ in ([(470, 250), (552, 245), (552, 251), (470, 256)], [(628, 243), (690, 240), (690, 246), (628, 249)], [(764, 237), (812, 235), (812, 241), (764, 243)]):
            p.append(plt(RP(P_, Y), s, Y + .1, A, .5))                                                                               # amber light strips
        p += pock(o, [(460, 256), (900, 238), (900, 268), (460, 280)], Y, 2.2, s, D)                                                    # ribbed recess
        for k in range(16):
            x0 = 470 + 27 * k; y0 = 278 - 0.042 * (x0 - 460); p.append(plt(RP([(x0, y0), (x0 + 13, y0 - 18), (x0 + 26, y0)], Y - 2.2), s, Y - 2.1, S2, .5))
        p.append(cast(sm(PN, Y + 2, 6), 2.4, 1.0, M['pnl'], r=3, y=s * (Y + 2.2)))                                                     # proud side panel
        for cx, cy in ((545, 318), (690, 304)): p.append(plt(RP([(cx - 6, cy), (cx + 6, cy), (cx + 2, cy + 12), (cx - 2, cy + 12)], Y + 4.25), s, Y + 4.3, B, .4))
        for cx, cy in ((517, 425), (748, 405)):
            p.append(cast(sm([(cx - 10, cy - 18), (cx + 10, cy - 20), (cx + 10, cy + 4), (cx - 10, cy + 6)], Y + 4, 2), 1.2, .5, S2, r=1, y=s * (Y + 4.0)))   # panel clips
        p += [ln(RP([(470, 350), (775, 330)], Y + 4.25), s, Y + 4.3, E, .5), ln(RP([(470, 356), (775, 336)], Y + 4.25), s, Y + 4.3, B, .4)]
        p += [ln(RP([(560, 440), (620, 380)], Y + 4.25), s, Y + 4.3, E, .22), ln(RP([(580, 446), (650, 372)], Y + 4.25), s, Y + 4.3, E, .18)]
        p.append(cast(sm([(853, 324), (884, 322), (886, 352), (856, 355)], Y + 1, 4), 1.6, .8, S2, r=1, y=s * (Y + 1.6)))               # square button
        p.append(plt(RP([(370, 322), (408, 320), (408, 329), (370, 331)], Y + 1), s, Y + 1.05, M['wht'], .3))
        p += [ln(RP([(330, 294), (905, 270)], Y + 1), s, Y + 1, B, .4)]
    return J('Shroud', [o for o in p if o])

def build_frame():
    S, S2, D, B, Z_, A, E = M['stl'], M['st2'], M['dk'], M['blk'], M['brz'], M['amb'], M['edg']; Y = 17.0; p = []
    FR = [(890, 180, 1), (948, 174), (985, 153), (1040, 147), (1200, 149), (1210, 196), (1238, 250), (1248, 330), (1226, 390), (1100, 392), (1060, 400), (1042, 456), (1030, 470), (1004, 470), (905, 470), (890, 446, 1)]
    o = cR(FR, Y, Y, 5.5, S, r=4); p.append(o)
    p.append(cq([(1162, 140), (1186, 138), (1188, 154), (1160, 156)], 3, 3, 1, D, r=1))                                                   # rear sight
    for s in (1, -1):
        p += pock(o, [(1066, 200), (1205, 196), (1214, 350), (1076, 356)], Y, 6.0, s, B)                                               # cylinder window
        p.append(cast(sm([(893, 222), (958, 222), (965, 290), (1002, 350), (1002, 378), (905, 386), (893, 362)], Y + 1.5, 4), 1.8, .8, Z_, r=2, y=s * (Y + 1.6)))   # bronze side plate
        p.append(cast(sm([(870, 418), (990, 410), (1004, 432), (992, 456), (880, 460), (866, 440)], Y + 1.5, 4), 2.0, .9, D, r=2, y=s * (Y + 1.6)))   # dark hex panel
        p.append(plt(RP([(930, 268), (960, 266), (960, 274), (930, 276)], Y + 3.3), s, Y + 3.4, M['wht'], .3))
        p += scr(985, 232, Y, s, 3.4) + scr(915, 395, Y + 3.3, s, 3.0) + scr(1100, 372, Y, s, 2.6)
        q = R_(1060, 178, Y); p += [yc(q[0], q[1], 7.5, s, Y - 1, Y + 1.2, S2, 28), yc(q[0], q[1], 3.4, s, Y, Y + 1.6, D, 16)]                   # topstrap pivot
        p += [ln(RP([(950, 168), (1040, 158), (1200, 156)], Y), s, Y, E, .4), ln(RP([(1004, 360), (1060, 356), (1100, 354)], Y), s, Y, B, .4)]
        p.append(plt(RP([(1190, 218), (1200, 230), (1210, 270), (1206, 315), (1198, 318), (1202, 270), (1193, 232)], Y + .5), s, Y + .6, A, .5))   # amber glow ring edge
        p.append(plt(RP([(1145, 196), (1168, 196), (1168, 201), (1145, 201)], Y + .5), s, Y + .6, A, .4))
    p.append(mat(tube_path('tg', [at3(xat(a, b, 0), 0, zat(a, b, 0)) for a, b in ((1040, 395), (1046, 445), (1090, 476), (1150, 482), (1176, 462), (1180, 425), (1192, 400))], 3.6, S, 14), S))   # trigger guard
    p.append(cq([(1038, 392), (1052, 390), (1050, 418), (1038, 418)], 5, 5, 1.6, S, r=2))
    zc = zat(1035, 266, Y); p += [drum(xat(1028, 266, Y) + 3, xat(1046, 266, Y), 6.0, S2, zc, 24, .8)]                                    # cylinder latch
    for k in range(18): a0 = 2 * math.pi * k / 18; p.append(mat(tube_path('lk', [at3(xat(1028, 266, Y), 6.1 * math.cos(a0), zc + 6.1 * math.sin(a0)), at3(xat(1046, 266, Y) + 1, 6.1 * math.cos(a0), zc + 6.1 * math.sin(a0))], .35, B, 3), B))
    return J('Frame', [o for o in p if o])

def fluted(x0, x1, R, zc, m, ch=2.0, fd=3.6, n=96):
    # fluted revolver cylinder as one clean loft: 6 shallow scallops between the chambers, chamfered front/rear edges (no booleans)
    def rr(a, k): return k - fd * max(0.0, math.cos(6 * (a - math.pi / 6))) ** 3 * (k / R)
    st = [(x0, R - ch), (x0 - ch, R), (x1 + ch, R), (x1, R - ch)]; V = []
    for x, k in st:
        for i in range(n): a = 2 * math.pi * i / n; r_ = rr(a, k); V.append(tuple(at3(x, r_ * math.cos(a), zc + r_ * math.sin(a))))
    F = []
    for s_ in range(len(st) - 1):
        for i in range(n): F.append((s_ * n + i, s_ * n + (i + 1) % n, (s_ + 1) * n + (i + 1) % n, (s_ + 1) * n + i))
    F += [tuple(range(n))[::-1], tuple(range((len(st) - 1) * n, len(st) * n))]
    me = bpy.data.meshes.new('fc'); me.from_pydata(V, [], F); o = bpy.data.objects.new('fc', me); bpy.context.collection.objects.link(o)
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); return mat(o, m)

def build_cylinder():
    S, S2, D, B, A = M['cyl'], M['st2'], M['dk'], M['blk'], M['amb']; p = []
    zc = 17.5; x0, x1 = xat(1062, 272, 25), xat(1206, 272, 25); Rc = 27.0
    p.append(fluted(x0, x1, Rc, zc, S))
    def mv(o, q):
        for v in o.data.vertices: v.co = v.co + Vector((0, q.y, q.z))
        return o
    for k in range(6):                                                                                                         # chambers on the front face
        a0 = k * math.pi / 3; q = at3(0, 16.0 * math.cos(a0), zc + 16.0 * math.sin(a0)) - at3(0, 0, 0)
        p += [mv(ann(x0 + .6, x0 - .4, 5.6, 7.4, S2, 0, 24, .3), q), mv(drum(x0 + .5, x0 - .2, 5.7, B, 0, 24, .2), q)]
        p.append(mv(ann(x0 + .7, x0 + .1, 3.2, 4.4, M['brz'], 0, 16, .2), q))                                                     # cartridge rim
    p += [drum(x0 + 3, x0, 7.0, S2, zc, 24), drum(x1, x1 - 4, 23.0, D, zc, 48, .8), ann(x1 + 1.5, x1 - 1.5, 23.5, 27.6, A, zc, 72, .4)]   # ejector boss, rear face, amber ring
    p.append(drum(x0 + 6, x1 - 3, 4.2, S2, zc, 20, .4))                                                                     # crane rod through the middle
    for k in range(6):                                                                                                         # stop notches
        a0 = k * math.pi / 3
        p.append(mat(tube_path('sn', [at3(x1 + 16, (Rc - .6) * math.cos(a0), zc + (Rc - .6) * math.sin(a0)), at3(x1 + 8, (Rc - .6) * math.cos(a0), zc + (Rc - .6) * math.sin(a0))], 1.1, B, 6), B))
    return J('Cylinder', [o for o in p if o])

def build_grip():
    G, K, D, B, Z_, A, S = M['grp'], M['chk'], M['dk'], M['blk'], M['brz'], M['amb'], M['st2']; Y = 14.0; p = []
    GR = [(1226, 282), (1248, 228), (1260, 232), (1284, 258), (1296, 342), (1310, 386), (1328, 474), (1346, 540), (1342, 592), (1258, 600), (1232, 574), (1236, 548), (1228, 524), (1236, 500), (1222, 478), (1226, 440), (1240, 380), (1232, 330)]
    o = cR(GR, Y, Y, 6.0, G, r=6); p.append(o)
    CK = [(1252, 398), (1328, 384), (1342, 470), (1338, 560), (1292, 580), (1262, 560), (1266, 480)]
    for s in (1, -1):
        p.append(cast(sm(CK, Y + 1.2, 6), 2.0, 1.0, K, r=3, y=s * (Y + 1.0)))
        for k in range(-6, 12):                                                                                                 # checkering
            for sg in (1, -1):
                a, b = (1250 + k * 9, 380), (1250 + k * 9 + sg * 70, 590)
                for q_ in [q for q in clipseg(a, b, CK) if math.dist(*q) > 6]: p.append(ln(RP(q_, Y + 3.2), s, Y + 3.25, B, .28))
        q = R_(1305, 448, Y + 3); p += [yc(q[0], q[1], 7.0, s, Y + 2, Y + 4.2, S, 28), yc(q[0], q[1], 4.6, s, Y + 3.0, Y + 4.6, D, 24), yc(q[0], q[1], 1.4, s, Y + 3.5, Y + 5, B, 8)]   # medallion screw
        p.append(plt(RP([(1286, 552), (1306, 548), (1306, 554), (1286, 558)], Y + 3.2), s, Y + 3.4, A, .5))
        p.append(ln(RP([(1232, 334), (1246, 380), (1236, 440)], Y), s, Y, B, .4))
    p.append(cR([(1252, 580), (1342, 588), (1346, 612), (1320, 634), (1262, 646), (1252, 622)], Y + 2, Y + 2, 4.0, D, r=3))           # butt cap
    p.append(cq([(1256, 592), (1340, 598), (1342, 612), (1258, 608)], Y + 2.6, Y + 2.6, 1.5, Z_, r=2))                                # bronze band
    for s in (1, -1): p += scr(1342, 616, Y + 2, s, 3.0)
    return J('Grip', [o for o in p if o])

def clipseg(a, b, P_):
    dx, dy = b[0] - a[0], b[1] - a[1]; T_ = []
    for (x0, y0), (x1, y1) in zip(P_, P_[1:] + P_[:1]):
        ex, ey = x1 - x0, y1 - y0; d = dx * ey - dy * ex
        if abs(d) < 1e-9: continue
        t = ((x0 - a[0]) * ey - (y0 - a[1]) * ex) / d; u = ((x0 - a[0]) * dy - (y0 - a[1]) * dx) / d
        if 0 <= u < 1 and 0 <= t <= 1: T_.append(t)
    T_.sort(); return [[(a[0] + dx * t, a[1] + dy * t) for t in q] for q in zip(T_[::2], T_[1::2])]

def build_all():
    materials()
    W_ = lambda n, a, b, sd, **k: wornH('hmr_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#a9a69c', edge=1.1, scratch=.3, dirt=.45, patch=.3, pits=.0, rust=.0), **k}, seed=sd)
    G_ = dict(edge=0, scratch=0, dirt=0, patch=0)
    M['stl'] = W_('stl', '#7a7b7c', '#5e5f60', 79401, metal=.95, rough=.4, wear='#c4c5c6', edge=1.8, scratch=1.0, dirt=1.4, patch=.9, pits=.8)
    M['st2'] = W_('st2', '#8a8b8c', '#727374', 79402, metal=.95, rough=.32, wear='#d0d1d2', edge=1.4, scratch=.7, dirt=.7)
    M['cyl'] = W_('cyl', '#6c6d6e', '#565758', 79403, metal=.95, rough=.36, wear='#bcbdbe', edge=1.6, scratch=.8, dirt=1.0, patch=.5)
    M['pnl'] = W_('pnl', '#4e4f50', '#3e3f40', 79404, metal=.85, rough=.45, wear='#9a9b9c', edge=1.5, scratch=.9, dirt=1.3, patch=.8)
    M['dk'] = W_('dk', '#2c2d2e', '#232425', 79405, metal=.6, rough=.48, wear='#6a6b6c', edge=.9)
    M['blk'] = W_('blk', '#101011', '#0c0c0d', 79406, metal=.3, rough=.6, wear='#35353a', edge=.3)
    M['brz'] = W_('brz', '#8a5a34', '#734a2a', 79407, metal=1.0, rough=.34, wear='#d09a6a', edge=1.3, scratch=.5, dirt=.6)
    M['grp'] = W_('grp', '#5a5446', '#4a4538', 79408, metal=.1, rough=.62, wear='#8e8878', edge=1.2, dirt=.7, patch=.3)
    M['chk'] = W_('chk', '#2a2a28', '#222220', 79409, metal=.1, rough=.7, wear='#56564f', edge=.5)
    M['edg'] = W_('edg', '#a2a3a4', '#8e8f90', 79410, metal=.7, rough=.38, edge=.3, scratch=.1)
    M['wht'] = W_('wht', '#c8c8c4', '#b8b8b4', 79411, metal=.2, rough=.5, **G_); M['amb'] = W_('amb', '#ffa020', '#ff8c10', 79412, metal=0, rough=.3, **G_)
    O = {}
    for n, f in (('Barrel', build_barrel), ('Shroud', build_shroud), ('Frame', build_frame), ('Cylinder', build_cylinder), ('Grip', build_grip)): O[n] = f(); O[n].name = n
    tg = sm([(1124, 380), (1148, 382), (1150, 400), (1160, 430), (1156, 470), (1142, 472), (1146, 440), (1134, 416)], 0, 4); O['Trigger'] = join('Trigger', [cast(tg, 3.6, 1.4, M['st2'], r=1.6)]); O['Trigger'].name = 'Trigger'
    hm = sm([(1214, 182), (1236, 176), (1246, 172), (1252, 182), (1244, 192), (1236, 232), (1214, 232)], 0, 3); O['Hammer'] = join('Hammer', [cast(hm, 4.2, 1.6, M['st2'], r=1.6)] + [ln(RP([(1236 + 4 * k, 176 - k), (1240 + 4 * k, 186 - k)], 4.2), s, 4.25, M['blk'], .3) for k in range(5) for s in (1, -1)]); O['Hammer'].name = 'Hammer'
    taper_z(O['Shroud'], lambda x, z: 1 - .18 * _st(40, 72, z)); taper_z(O['Frame'], lambda x, z: 1 - .14 * _st(50, 70, z)); taper_z(O['Grip'], lambda x, z: 1 + .10 * _st(-60, -110, z))
    print('SIGHT', round(xat(1192, 140, 0), 1), round(zat(1192, 140, 0), 1))
    tri_report(O)
    return finish(O, 'HV-50', {}, {'Cylinder': P3(*R_(1134, 272, 0)), 'Trigger': P3(*R_(1122, 398, 0)), 'Hammer': P3(*R_(1225, 230, 0))})
