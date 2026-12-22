# MAGGY THE MAGSTA heavy carbine (game id mag, build id mgs). Traced through the solved photo camera (refcam/mgs_vp.py) on Uncommon Grade/Maggy The Magsta.jpg. Maker emblem and serial text replaced by our own.
# Moving: Trigger, Mag. Self-lit: PlasmaLeds.
_h = open(os.path.join(_d, 'tmi_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]; _h = _h[_h.index('_p0 ='):]
exec(_h.replace("'tmi_vp.py'", "'mgs_vp.py'"))
R, ZT = 30.0, 0.0
import numpy as _np
YR, YH, YF, YM, YG, YO, YL = 27.0, 29.0, 24.4, 17.0, 10.4, 27.0, 21.5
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
KF = (YR - 14) / (29.6 - 16.0)
def fac(u, v, k=KF, y0=YR, z0=16.0):                                                      # photo px -> point on the sloped shoulder
    y = 20.0
    for _ in range(30): x, z = CAM.at_y(u, v, y); y = y0 - (z - z0) * k
    return x, y, z
def onfac(f, P_, s, k=KF, y0=YR, z0=16.0):                                                # flat print made on the side plane, then laid on the sloped shoulder
    Q = [CAM.proj(q[0], y0, q[2]) for q in (fac(u, v, k, y0, z0) for u, v in P_)]; o = f(Q); a = at3(0, 0, 0).z; b = at3(0, 0, 1).z - a
    for o_ in (o if isinstance(o, list) else [o]):
        for w in o_.data.vertices: w.co.y -= s * (((w.co.z - a) / b) - z0) * k
    return o
def densc(L, k=4.0): return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for a, b in zip(L, L[1:] + L[:1]) for n in [max(1, int(math.dist(a, b) / k))] for i in range(n)]
def build_brake():
    S, D, E, K = M['gun'], M['dk'], M['edg'], M['blk']; p = []; x0, x1 = 3.0, -59.0
    t = lx(0, 0, [(x0, 17.4), (x0, 21.6), (x0 - 1.6, 23.2), (x1, 23.2), (x1, 17.4)], S, 72)
    for sg in (0, 1):
        f = lambda L: [(x, a if sg == 0 else math.pi - a) for x, a in (onc(u, v, 23.2) for u, v in densc(L, 9))][::1 if sg == 0 else -1]
        for L in ([(78, 288), (85, 285.4), (108, 285.6), (113, 297), (119, 322), (104, 343), (93, 354), (82, 361), (70, 360.4), (62.6, 351), (63.6, 342), (79, 313), (82, 302)], [(142, 288), (150, 284), (172, 284), (178, 295), (182, 310), (165, 334), (148, 312)], [(150, 302), (172, 325), (124, 371), (108, 360), (118, 351)], [(119, 350), (125, 367), (118, 390), (88, 392), (92, 372), (106, 360)], [(170, 347.6), (182, 349), (184, 365), (180, 380), (170, 388), (152, 388), (140, 376)]): cut(t, rcut(f(L), 12, 28, K))
    for th in (49, 142):
        for a in arcs(th): cut(t, rcut([(x0 + 4, a - .40), (x0 - 2, a - .36), (x0 - 8.6, a - .06), (x0 - 8.6, a + .06), (x0 - 2, a + .36), (x0 + 4, a + .40)], 12, 28, D))
    p.append(bevel(t, .25, 1)); G_ = [(x1 + 1, 16), (x1 + 1, 20.6), (-61.4, 20.6), (-62.2, 22.2), (-63, 22.9), (-65.4, 22.9), (-66.2, 22.2), (-66.8, 20.4), (-68.4, 20.4), (-69, 22.2), (-70, 23), (-75.6, 23), (-77.4, 22.4), (-79.4, 20.8), (-99, 20.8), (-99, 16)]; p.append(lx(0, 0, G_, S, 72)); p.append(lx(0, 0, [(-25, 9.6), (-25, 13.4), (-104, 13.4), (-104, 9.6)], K, 40))
    return J('Brake', [q for q in p if q])
def build_shroud():
    S, D, E, K = M['gun'], M['dk'], M['edg'], M['blk']; p = []; r = R; p.append(lx(0, 0, [(-95.4, 16), (-95.4, 26.6), (-96.6, 28), (-98.8, 28), (-98.8, 28.8), (-99.6, 29.3), (-102.2, 29.3), (-102.6, 28), (-104, 28), (-104, 16)], S, 72))
    t = lx(0, 0, [(-103.2, 24), (-103.2, r - .6), (-103.8, r), (-221, r), (-221.4, r - .7), (-222.2, r - .7), (-222.6, r), (-226, r), (-226.6, r - 1.6), (-229.6, r - 1.6), (-230.2, r - .4), (-233.8, r - .4), (-234.4, r - 1.4), (-235.4, r - 1.4), (-235.4, 24)], S, 72)
    for th in (29.6, 86.4, 143):
        for a in arcs(th): cut(t, rcut(rs(-117, -221 + 1.6, a - .235, a + .235, r, 6), r - 1.5, r + 4, S)); cut(t, rcut(rs(-123, -214, a - .133, a + .133, r, 3.9), 20, r + 4, K))
    ho = lambda x, a, q, r_: [(x + q * math.cos(k * math.pi / 6), a + q / r_ * math.sin(k * math.pi / 6)) for k in range(12)]
    for th in (55, 117.4):
        for x in (-135.2, -149.3, -163.7, -177.6, -192, -206.3):
            for a in arcs(th): cut(t, rcut(ho(x, a, 4.4, r), 20, r + 4, K))
    p.append(bevel(t, .3, 1)); r2 = 30.7
    g = lx(0, 0, [(-235.4, 24), (-235.4, r2 - 1), (-236.2, r2), (-259.6, r2), (-260, r2 - .8), (-260.8, r2 - .8), (-261.2, r2), (-273.8, r2), (-274.6, r2 - 1), (-275.4, r2 - 2.6), (-279, r2 - 2.6), (-279, 24)], S, 72)
    for th in (27.6, 56.4, 86, 115.6, 143):
        for x in (-251.6, -267.6):
            for a in arcs(th): cut(g, rcut(ho(x, a, 4.1, r2), 20, r2 + 4, K))
    p.append(bevel(g, .3, 1)); q = [(-279, 16)]
    for x in (-279.2, -286.6, -294, -301.4): q += [(x, 28.4), (x - 1, 30.2), (x - 1.8, 30.9), (x - 4.4, 30.9), (x - 5.2, 30.2), (x - 5.8, 28.4)]
    p.append(lx(0, 0, q + [(-318, 28.4), (-318, 16)], S, 72)); p.append(lx(0, 0, [(-104, 0), (-104, 21), (-318, 21), (-318, 0)], K, 40)); p += [rcut(rs(-122, -215, a - .15, a + .15, r, 4), 18, 21.8, M['bar']) for a in arcs(86.4)]; return J('Shroud', [q for q in p if q])
SEAM = [(780, 328), (924, 320), (940, 301), (1167, 289.4)]
def build_receiver():
    B, D, K, E, S, W = M['blu'], M['dk'], M['blk'], M['ble'], M['gun'], M['wht']; p = []; H = [(8, 29.6), (14, 29.6), (YR, 16), (YR, -20.6), (20, -29), (8, -29)]; xf = Xn(700, 281, YR)
    b = rloft([(xf + 3.4, hs([(y - 2.4, z - (2.2 if z > 0 else -2.2)) for y, z in H])), (xf, hs(H)), (Xn(1230, 300, YR), hs(H))], B); both(b, [(1141, 200), (1141, 238), (1163, 268), (1167, 290), (1190, 326), (1190, 420), (1500, 420), (1500, 200)], YR, B); both(b, [(1077, 334.6), (1192, 326.4), (1192, 420), (1077, 420)], YR, B)
    side2(b, RP([(751.6, 256), (757, 253.6), (918, 256.6), (930, 262), (928, 266), (924, 266.8), (812, 269), (804, 275.4), (760, 276.4)], 20), 11, 1, K); side2(b, RP([(751.6, 256), (757, 253.6), (918, 256.6), (930, 262), (928, 266), (924, 266.8), (812, 269), (804, 275.4), (760, 276.4)], 20), 11, -1, K)
    for s in (1, -1): side2(b, RP([(690, 283), (770, 280), (778, 286), (780, 326), (772, 344), (690, 350)], YR), YR - 2.2, s, D)
    p.append(bevel(b, .35, 1)); T = tree(b)
    for s in (1, -1):
        p.append(cq([(781, 250.4), (799, 248), (807, 253), (810, 257), (810, 263.6), (804, 268.4), (788, 268), (782, 263.6)], 24, 4.0, .8, S, r=1.4, y=s * 20)); p.append(cq([(752, 258), (779, 257), (779, 274), (760, 274.6)], 18, 1.6, .4, S, r=1, y=s * 16.6))
        p.append(cq([(709, 291), (727, 290.4), (727, 343), (710, 344), (704.4, 330), (704.4, 308)], YR + 1.8, 2.2, .8, D, r=1, y=s * YR)); p.append(cq([(741, 286.4), (770, 284.6), (775, 289), (775.4, 334), (771, 341), (741, 343)], YR + 1.8, 2.2, .7, M['dkg'], r=1.4, y=s * YR)); p.append(cq([(774, 301), (784.6, 300.4), (784.6, 328.6), (774, 330)], YR + .6, 1.2, .3, M['dkg'], r=.6, y=s * (YR - .4)))
        p.append(plt(RP([(763, 309.4), (782, 308), (782, 317.4), (763, 319)], YR + 1.82), s, YR + 1.82, K, .08)); p.append(Lz([(742.4, 287.4), (769, 286)], YR + 1.84, s, M['chp'], .2)); p += [q for q in bl(717, 317, YR + 1.8, s, 2.0, .3)] if False else []
        p.append(lnC(T, SEAM, s, K, .42, .02, 6)); p.append(lnC(T, [(u, v + 1.6) for u, v in SEAM], s, E, .22, .02, 6)); p += [lnC(T, L, s, E, .24, .02, 6) for L in ([(702, 281.4), (752, 279.4)], [(812, 278), (1160, 268.2)])]
        q_ = lambda L, m, h=.08: plt(RP(L, YR), s, YR, m, h); p += [q_(L, M['tel']) for L in ([(918, 341.6), (942, 306.6), (970, 305.2), (946, 340.2)], [(953, 339.6), (977, 305), (1168, 295.6), (1180, 313.6), (1006, 326.6), (998, 337)], [(793, 332.6), (812, 331.6), (807, 343), (788, 344)])]
        p.append(q_([(784.6, 293), (792, 290), (800, 291), (807, 298), (810.6, 308), (809.4, 320.6), (784.6, 321.6)], M['pbl'])); p.append(tx('CAL: 12.7mm', (1108, 313), (1152, 310.6), YR + .1, s, W, 9.0)); p.append(tx('SERIAL: 886 718', (1108, 286.4), (1157, 283), YR, s, W, 7.6))
        p.append(onfac(lambda Q: tx('MG-217-MOD.01', Q[0], Q[1], YR, s, W, 14.0), [(1018, 267.6), (1118, 263.4)], s))
    return J('Receiver', [q for q in p if q])
H2 = [(8, 33.8), (14, 33.8), (26, 13.4), (26, -24), (20, -30), (8, -30)]; K2 = 12 / 20.4
def build_stock():
    B, G, D, K, E, S, W, C = M['blu'], M['grn'], M['dk'], M['blk'], M['ble'], M['gun'], M['wht'], M['chp']; p = []; Y = 26.0; Yb = 23.8; DG = [(1297, 180), (1298, 232), (1300.6, 262), (1266, 322)]; LO = [(1191, 326), (1268, 321.4)]
    a = rloft([(Xn(1120, 300, Y), hs(H2)), (Xn(1330, 300, Y), hs(H2))], B); both(a, [(1142, 180), (1142, 239), (1164, 268.6), (1168.6, 290), (1191, 326), (1191, 460), (1000, 460), (1000, 180)], Y, B); both(a, DG + [(1191, 326), (1191, 460), (1500, 460), (1500, 180)], Y, B)
    W1, W2 = [(1174.6, 277), (1177, 275), (1204, 273.4), (1207, 276), (1206.4, 312), (1203, 315.4), (1196, 316)], [(1217, 276), (1220, 273.6), (1286, 270), (1287, 272), (1264, 307), (1259, 310.6), (1219, 314.4), (1216, 312)]
    for s in (1, -1):
        for L in (W1, W2): side2(a, RP(L, Y), Y - 1.6, s, B)
    p.append(bevel(a, .35, 1)); Ta = tree(a)
    g = rloft([(Xn(1240, 300, Y), hs(H2)), (Xn(1337, 300, Y), hs(H2))], G); both(g, [(u - (.5 if i < 4 else 0), v) for i, (u, v) in enumerate(DG)] + [(1262, 331), (1262, 460), (1000, 460), (1000, 180)], Y, G); both(g, [(1200, 332.6), (1262, 331), (1334, 327), (1500, 320), (1500, 460), (1200, 460)], Y, G); p.append(bevel(g, .35, 1)); Tg = tree(g)
    p.append(bevel(hull([(1098, 234, 12.4), (1108, 226, 11), (1160, 224.6, 11), (1280, 223.6, 13), (1287, 229, 14.4), (1289, 253.6, 21.8), (1171, 259.4, 21.8), (1147, 238.6, 16), (1120, 235, 14)], M['blk2']), .7, 1))
    bk = cq([(1077, 336), (1180, 328.6), (1262, 329), (1336, 322), (1337, 380), (1331, 440), (1326, 478), (1314, 503), (1226, 514), (1214, 471), (1231, 453), (1199, 366), (1188, 355), (1077, 362)], Yb, Yb, 2.6, G, r=1.5)
    PK = [(1201, 354), (1235, 377), (1264, 374), (1268, 370), (1269.6, 350.6), (1316, 347.6), (1319, 350), (1316.6, 426), (1253, 429), (1249, 426), (1233.6, 379)]
    for s in (1, -1): side2(bk, RP(PK, Yb), Yb - 6.4, s, M['grd'])
    p.append(bevel(bk, .35, 1)); Tb = tree(bk)
    for s in (1, -1):
        p.append(Lz(W1 + W1[:1], Y, s, E, .22)); p.append(Lz(W2 + W2[:1], Y, s, E, .22)); p += [lnC(Ta, L, s, E, .24, .02, 5) for L in ([(1168, 268), (1296, 263)], [(1194, 326.4 - 2), (1264, 320.4)])]; p.append(Lz([(1191, 327), (1267, 322.4), (1300, 263.6)], Y - .4, s, K, .5))
        for u0, w, m in ((1302, 6.6, M['lgn']), (1312, 6.8, W)):
            dn = [(u0 + 1.4, 263.6), (u0 + w + 1.4, 263.4), (u0 - 37.6 + w + 1, 327), (u0 - 37.6, 327.6)]; p.append(plt(RP(dn, Y), s, Y, m, .1)); p.append(onfac(lambda Q: plt(RP(Q, Y), s, Y, m, .1), [(u0 - .4, 236), (u0 + w - .4, 236), (u0 + w + 1.2, 262), (u0 + 1.2, 262.4)], s, K2, Y, 13.4))
        p += mark(1325, 291, 12.5, Y, s, W); p.append(tx('UG', (1321, 274), (1331, 273.4), Y, s, W, 5))
        q_ = lambda L, m, h=.1, y=Yb: plt(RP(L, y), s, y, m, h); tr = [(1093, 342.6), (1104.6, 357), (1082.6, 358)]; p += [Lz(tr + tr[:1], Yb, s, M['yel'], .3), Lz([(1093, 346.4), (1093, 352)], Yb, s, M['yel'], .3), Lz([(1093, 354), (1093, 355)], Yb, s, M['yel'], .3)]; p += [tx(t_, (1096 + 1, v0), (1096 + w, v0 - w * .062), Yb, s, M['yel'], 3.2) for t_, v0, w in (('HIGH ENERGY CELL', 342.6, 38), ('VENT AFTER FIRING', 347.6, 40), ('KEEP HANDS CLEAR', 352.4, 34), ('GRADE UNCOMMON', 357, 28))]
        yp = Yb - 6.4; p.append(plt(RP([(1307.6, 349), (1318, 348.4), (1316, 425.6), (1307, 426)], yp), s, yp, K, .15)); p.append(cq([(1201, 354), (1235, 377), (1264, 374), (1268, 370), (1269.6, 351), (1262, 338), (1205, 341)], Yb - 1.2, 2.8, .4, G, r=1, y=s * (Yb - 4.0)))
        p += [lnC(Tb, L, s, C, .22, .02, 5) for L in ([(1079, 361), (1187, 354), (1194, 358), (1200, 368), (1230.6, 451)],)]; p.append(Lz([(1202, 354.6), (1235, 377.6), (1264, 374.6), (1268, 370.4)], Yb - 1.5, s, C, .2)); p += [Lz(L, Yb, s, C, .22) for L in ([(1264, 334), (1271, 349.4), (1316, 346.6), (1320.4, 351), (1318, 426)],)]
        lw = cq([(1215, 471), (1233.6, 459), (1253, 434.6), (1315.6, 428.6), (1315, 470), (1300, 505), (1225, 514), (1218, 492)], Yb + 2, 2.6, 1.0, G, r=1.2, y=s * Yb); p.append(lw); yl = Yb + 2 + 2.6 - 2.0; Tl = tree(lw)
        p += [lnC(Tl, L, s, C, .2, .02, 5) for L in ([(1234, 460.6), (1244.6, 488.6), (1292, 483)], [(1255, 436), (1296, 432.4)])]
        c_ = cq([(1299.6, 435.6), (1314, 434.6), (1314, 470), (1300, 498), (1288, 499), (1298, 477)], Yb + 5.0, 1.2, .5, M['pol'], r=1, y=s * (Yb + 4.0)); p.append(c_)
    pd = cq([(1322, 235), (1344, 237), (1357, 258), (1355.4, 290), (1346, 400), (1343.6, 452), (1344.6, 471), (1330, 496), (1311, 504), (1318, 478), (1322, 440), (1328, 380), (1331, 310), (1332, 262)], 21, 21, 3.4, M['rub'], r=2); p.append(pd); return J('Stock', [q for q in p if q])
def mark(cu, cv, r, Y, s, m):                                                             # our own unit mark: split shield, two chevrons, centre spike
    L = [[(-.72, -.9), (-.2, -.45), (-.2, .28), (-.72, -.02)], [(-.1, -.36), (.1, -.36), (.1, .34), (0, .46), (-.1, .34)], [(-.72, .14), (0, .62), (0, .84), (-.72, .36)], [(-.5, .66), (0, .98), (0, 1.16), (-.5, .84)]]; o = []
    for q in L: o.append(plt(RP([(cu + a * r, cv + b * r - a * r * .06) for a, b in q], Y), s, Y, m, .1))
    for q in (L[0], L[2], L[3]): o.append(plt(RP([(cu - a * r, cv + b * r + a * r * .06) for a, b in q][::-1], Y), s, Y, m, .1))
    return o
def build_fore():
    G, D, K, W, C, N = M['grn'], M['dk'], M['blk'], M['wht'], M['chp'], M['lgn']; p = []; Y = YF
    b = cq([(361, 402), (366, 400.6), (749, 374.6), (749, 468), (742, 492), (704, 497), (690, 496), (636, 473.4), (626, 473.2), (393, 495.4), (384, 508), (376, 516), (350, 519), (341, 520), (344.4, 490), (346, 440)], Y, Y, 5.0, G, r=2.5); p.append(b); T = tree(b); SM = [(353.4, 514), (357, 490), (357, 452), (361.6, 443), (372, 439.4), (632, 418.8), (641, 421), (708, 460.6), (712.6, 468), (704, 493)]
    for s in (1, -1):
        p.append(lnC(T, SM, s, K, .5, .02, 5)); p.append(lnC(T, [(u + 1.2, v + 1.8) for u, v in SM[2:8]], s, C, .2, .02, 5)); at = lambda u, v: (u + (v - 395) * .885, v)
        for a, b_, m in ((379, 389, N), (394.6, 413, N), (420, 428.6, W)):
            for v0, v1 in ((404, 435.4 if a < 390 else 433.6 if a < 400 else 431.6), (439 if a < 390 else 437.4 if a < 400 else 435.4, 479)): p.append(plt(RP([at(a, v0), at(b_, v0 - .7), at(b_, v1 - .7), at(a, v1)], Y), s, Y, m, .1))
        p.append(plt(RP([(451.6, 407.4), (643, 393.4), (643, 403.4), (459.4, 417.6)], Y), s, Y, N, .1)); p.append(tx('CAUTION: E-CELL VENTING', (650.6, 401.4), (741, 395), Y, s, W, 8.4)); p += mark(726.6, 424, 18, Y, s, N); p += [q for q in bl(372.4, 457, Y, s, 3.0, .3)]
    p.append(cq([(370, 398), (740, 372), (740, 392), (370, 418)], 15, 15, 2.4, G, r=1)); return J('Fore', [q for q in p if q])
def build_house():
    B, D, K, W, E, S, G = M['blu'], M['dk'], M['blk'], M['wht'], M['ble'], M['gun'], M['dkg']; p = []; Y = YH; x1 = Xn(783, 430, Y); H = [(8, -21.8), (24, -21.8), (Y, -31.8), (Y, -128), (8, -128)]; Hf = [(8, -31), (17, -31), (22.6, -38), (22.6, -128), (8, -128)]
    h = rloft([(x1 + 13.4, hs(Hf)), (x1, hs(H)), (Xn(960, 430, Y), hs(H))], B); both(h, [(600, 489), (735, 490), (783, 495.6), (903, 532.4), (938, 487), (936.6, 411), (931, 405), (930, 300), (1200, 300), (1200, 700), (600, 700)], Y, B); PN = [(827, 419), (834, 412.6), (927, 405.6), (931, 409), (931, 482), (926, 485), (834, 455.4), (826.6, 448)]
    for s in (1, -1): side2(h, RP(PN, Y), Y - 1.8, s, B)
    p.append(bevel(h, .4, 1)); T = tree(h); yp = Y - 1.8
    for s in (1, -1):
        q_ = lambda L, m, y=Y, h_=.08: plt(RP(L, y), s, y, m, h_); p += [Lz(PN + PN[:1], Y, s, E, .22), Lz([(812.4, 452), (812.4, 405), (820, 401.4), (929, 394.8)], Y, s, E, .34), Lz([(812.4, 452), (819, 458.6), (923, 491)], Y, s, E, .26), Lz([(811.4, 452), (811.4, 404)], Y, s, K, .3), Lz([(787.6, 377), (817, 401)], Y, s, K, .3), Lz([(785.6, 389), (809, 409.6)], Y, s, E, .16), Lz([(785.6, 463), (811, 451)], Y, s, K, .24), Lz([(785.6, 473.6), (811, 460)], Y, s, E, .2)]
        p += [q_([(785.6, 405), (791, 397), (809, 411.6), (809, 449.6), (785.6, 461)], M['tel']), q_([(787, 474.6), (811, 461.4), (844, 471.6), (822, 504.6), (791, 495)], M['tel']), q_([(797, 377.6), (830, 375), (843.6, 395.6), (821, 398.6)], M['pbl']), q_([(830.6, 419), (836, 415), (888, 411), (858, 460.4), (836, 453), (830.4, 446.6)], M['pbl'], yp), q_([(832, 374.8), (928, 368), (928, 391), (846, 395.4)], M['pb2'])]
        p += [txr('UNCOMMON UNIT', (849.6, 490.6), (906.6, 508.4), Y, s, W, 9.4), txr('/ BATCH 6', (866, 510), (901.6, 521), Y, s, W, 8.4)]; p += [lnC(T, L, s, E, .28, .02, 6) for L in ([(785, 372.6), (928, 363)], [(784.6, 376), (784.6, 492)], [(785, 494.6), (902, 530.4)])]
        p.append(Lz([(934, 411), (899, 416.6), (895.6, 421), (895.6, 448), (900, 453), (930, 452)], yp + .1, s, E, .24)); p.append(cq([(901.4, 422), (906, 417.6), (938, 415.4), (938, 446), (906, 447), (901.4, 443)], Y - .6, 1.2, .3, K, r=1, y=s * (yp + .4))); p.append(cq([(905, 424), (909, 421), (937.6, 419.4), (937.6, 441.4), (909, 443.4), (905, 441)], Y + .7, 1.2, .5, M['gdk'], r=1, y=s * (Y - .4)))
        r_ = cq([(926, 351), (938, 345.4), (1077, 334.6), (1077, 353), (1064, 361.6), (1023, 365.6), (1011, 380.6), (960, 385), (936, 410), (926, 412)], 26.4, 1.6, 1.0, B, r=1.4, y=s * 25); p.append(r_); p += [lnC(tree(r_), L, s, E, .22, .02, 5) for L in ([(939, 384), (955, 370.6), (1010, 366), (1024, 349), (1073, 344)],)]
    p.append(cq([(926, 351), (1077, 336), (1077, 353), (1064, 361.6), (1023, 365.6), (1011, 380.6), (960, 385), (936, 410), (926, 412)], 24.6, 24.6, 1, B, r=1)); return J('House', [q for q in p if q])
def build_frame():
    G, D, K, E, S, C, Q = M['grn'], M['dk'], M['blk'], M['edg'], M['gun'], M['chp'], M['rub']; p = []; Y = YL
    HO = [(941.6, 506), (942, 495), (936, 470), (936, 390), (1000, 380), (1062, 378), (1161, 370.6), (1169, 376), (1200.4, 450), (1198, 459), (1182, 479), (1146, 513), (1107, 556), (1071, 585), (1050, 597), (975, 610), (966, 606), (944.6, 532)]
    f = cq([(925, 498), (930, 420), (1062, 340), (1262, 336), (1262, 440), (1240, 470), (1222, 490), (1142, 581), (1126, 600), (1073, 608), (966, 624.4), (960, 620), (946, 586), (921, 517)], Y, Y, 4.6, G, r=2.5); both(f, HO, Y, M['grd']); p.append(bevel(f, .9, 1)); T = tree(f)
    ln = cq([(1062, 380), (1161, 372), (1168, 377), (1199, 450.6), (1197, 458), (1181, 478), (1148, 511), (1143, 508), (1172, 470), (1175, 452), (1151, 393), (1145, 389), (1080, 394.4), (1062, 399)], Y - 1, Y - 1, 1.6, Q, r=2); p.append(ln); TL = tree(ln)
    p.append(cq([(918, 516), (924, 518.6), (932, 541), (946, 586), (933, 597), (920, 575), (904, 531), (908, 522)], Y - 1, Y - 1, 1.6, S, r=1.2)); p.append(cq([(932, 598.6), (945.6, 588), (958, 620), (965, 626), (1076, 608.6), (1071, 620), (1063, 627), (950, 643), (943, 638)], Y - .2, Y - .2, 2.4, D, r=2))
    p.append(cq([(1141, 584), (1140, 572), (1146, 561), (1189, 517), (1195, 516.6), (1201, 522)], Y + .3, Y + .3, 1.0, M['pol'], r=1.6)); p.append(cq([(1196, 516), (1218, 491), (1222, 492), (1222, 500), (1202, 521)], Y - .8, Y - .8, .8, D, r=1))
    for s in (1, -1):
        p += field(TL, [(1070, 382), (1158, 375), (1166, 380), (1194, 448), (1192, 456), (1178, 472), (1177, 452), (1154, 390), (1146, 386), (1078, 391)], s, Q, 5.0, 2.8, 1.9, .5, -.02); p += [lnC(T, L, s, C, .22, .02, 5) for L in ([(976, 612), (1050, 599), (1072, 587), (1108, 558), (1147, 515)],)]; p.append(cq([(922, 546), (931, 541), (938, 563), (929, 570)], Y - .6, .8, .3, M['gdk'], r=.6, y=s * (Y - 1)))
        p += [Lz([(935, 598), (946, 589.6), (958.6, 621), (965.6, 626.6), (1074, 609.6)], Y - .3, s, K, .3), Lz([(951, 641), (1062, 625.4)], Y - 1.2, s, C, .2)]
    for L in ([(1062, 360), (1028, 365), (1012, 383), (958, 388), (936, 411), (940, 416), (1000, 409), (1064, 400)],): p.append(cq(L, 18, 18, 1.2, M['gdk'], r=1.5))
    for s in (1, -1):
        p.append(plt(RP([(984, 385), (1008, 383), (1008, 399), (984, 402)], 18), s, 18, M['pnl'], .15)); p += [plt(RP([(u, 393.6), (u + 6.4, 393), (u + 6.4, 397), (u, 397.6)], 18.2), s, 18.2, M['wht'], .1) for u in (991.6, 1000.6)]; p.append(cq(rsq(1020, 373.6, 1056, 397, 9, -.03), 18.6, .8, .3, K, r=1, y=s * 18)); p.append(cq(rsq(1024.6, 375.6, 1053, 394.6, 8, -.03), 22.4, 2.6, .9, M['pol'], r=1.4, y=s * 20)); p.append(Lz([(1030, 379.6), (1036, 379)], 22.45, s, E, .22))
    p.append(cq([(934.6, 460), (985, 458.4), (999, 447), (1006, 450), (1008, 474), (958, 475), (953.6, 482), (951.6, 494), (945, 501), (934.6, 501)], 11.6, 11.6, 1.8, M['gdk'], r=2)); return J('Frame', [q for q in p if q])
CKP = [(1022, 474), (1027, 469), (1046, 467), (1052, 474), (1073, 530), (1070, 541), (1052, 559), (1048, 556), (1034, 510), (1030, 504), (1020, 499), (1025, 490)]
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
def build_grip():
    D, K, E, S = M['rub'], M['blk'], M['edg'], M['gdk']; p = []; Y = YG; g = cq([(1002, 400), (1050, 396), (1062, 395), (1057, 418), (1057, 444), (1064, 455), (1075, 490), (1088, 531), (1098, 540), (1101, 548), (1094, 561), (1056, 588), (1040, 591), (1015, 588.6), (1003, 581), (1002, 573), (1007, 560), (998, 525), (991.6, 508), (983, 500), (980.6, 494), (983, 478), (980, 472), (999, 461), (1001, 440)], Y, Y, 5.0, D, r=4); p.append(g); T = tree(g)
    A = [(1004, 408), (1050, 403), (1054, 420), (1053, 443), (1061, 458), (1052, 467), (1046, 463), (1024, 466), (1017, 473), (1021, 488), (1016, 497), (1018, 503), (1028, 508), (1031, 513), (1045, 562), (1038, 584), (1018, 582), (1016, 574), (1018, 560), (1009, 522), (1003, 508), (995, 499), (993, 491), (995, 476), (1008, 464)]; B = [(1064, 466), (1070, 484), (1083, 532), (1094, 543), (1092, 556), (1056, 582), (1048, 584), (1056, 562), (1076, 543), (1079, 531), (1058, 473)]
    for s in (1, -1):
        p += field(T, A, s, D, 4.4, 2.5, 1.8, .7, 0); p += field(T, B, s, D, 4.4, 2.5, 1.8, .6, 0); q = cq(CKP, Y + .7, .9, .4, D, r=2, y=s * Y); p.append(q); p += field(tree(q), [(1026, 475), (1029, 472), (1045, 470.6), (1049, 476), (1069.6, 531), (1066, 541), (1053, 554), (1038, 508), (1032, 501), (1025, 497), (1029, 489)], s, D, 4.0, 2.3, 1.65, .55, 0); p.append(lnC(T, CKP + CKP[:1], s, K, .4, .02, 5)); c = R_(1077.6, 553, Y); p += [yc(c[0], c[1], 2.6, s, Y - 1.5, Y + .35, S, 24), yc(c[0], c[1], 1.5, s, Y - 1, Y + .5, K, 16)]
    p.append(cq([(971, 409), (996, 408), (999, 418), (998, 446), (986, 457), (975, 457), (978, 442), (978, 425)], 6.4, 6.4, 1.2, S, r=1.5)); return J('Grip', [q for q in p if q])
def build_mag():
    B, G, D, K, E, S, W, C = M['blu'], M['gdk'], M['dk'], M['blk'], M['ble'], M['gun'], M['wht'], M['chp']; p = []; Y = YM; b = cq([(757, 470), (902, 490), (888, 532), (853, 663), (780, 645), (732, 610), (729, 580)], Y, Y, 3.0, B, r=1.5); WN = [(780, 499), (813, 509), (791, 591), (760, 582)]
    for s in (1, -1): side2(b, RP(WN, Y), Y - 12, s, K); side2(b, RP([(822, 505), (892, 520), (856, 640), (805, 626.6), (799, 620), (798, 608)], Y), Y - .7, s, B)
    p.append(bevel(b, .3, 1)); Yb = 20.6
    p.append(hull([(735, 580.4, Yb), (750, 584.6, Yb), (767, 630, Yb), (767, 649, Yb), (735, 641, Yb), (701, 631, 13), (704, 601, 13), (711, 589, 13)], M['bsg'])); lo = cq([(748, 600), (767, 629.6), (838, 648.4), (838, 660.4), (852.6, 664), (849, 671), (842, 673.8), (748, 645)], Yb, Yb, 1.2, M['bsg'], r=1); p.append(lo); T = tree(lo)
    for s in (1, -1):
        q = lambda L, m, y=Y, h=.1: plt(RP(L, y), s, y, m, h); p.append(Lz(WN + WN[:1], Y, s, E, .2)); Yp = Y - .7
        a, b_ = at_px(791, 497, 9.4), at_px(771, 590, 9.4); pr = []; n = 15
        for i in range(n): f0, f1 = i / n, (i + .72) / n; r_ = 6.6 if 5 <= i <= 8 else 5.3; pr += [(f0, r_ - .3), (f0 + .008, r_), (f1, r_), (f1 + .008, r_ - 2.0 if not 5 <= i <= 8 else r_ - .15), (min(1, (i + 1) / n - .002), r_ - 2.0 if not 5 <= i <= 8 else r_ - .15)]
        p.append(lathe3(mir(a, s), mir(b_, s), [(0, 0)] + pr + [(1, 0)], M['brs'], 24))
        p += [txr('MG-217-MOD', (822, 545), (872.6, 560.6), Yp, s, W, 11), txr('SERIAL: 886 718', (817.4, 556), (866, 571), Yp, s, W, 6), txr('CAL .50 12.7mm E-CELL', (815, 566), (867, 582), Yp, s, W, 6)]; p += [txr('HIGH VOLTAGE CELL DO NOT OPEN', (813.6 - i * .9, 573 + i * 4.8), (861 - i * 5 - i * .9, 587 + i * 4.8 - i * 1.4), Yp, s, M['orn'], 2.6) for i in range(4)]
        p.append(q([(847, 601), (856, 603.4), (849, 632), (840, 629.4)], W, Yp)); random.seed(8); p += [q([(u, v), (u + 1.6, v + .4), (u + 1.3, v + 2), (u - .3, v + 1.6)], M['ink'], Yp + .1, .06) for i in range(12) for j in range(4) if random.random() < .5 for u, v in [(848 + j * 1.8 - i * .58, 603 + i * 2.2 + j * .5)]]
        p.append(cq([(787, 600), (794, 599), (795, 606), (790, 609), (786, 607)], Y + .8, .9, .3, D, r=.5, y=s * Y)); p.append(Lz([(820, 512), (797.6, 606), (799, 619.6), (806, 627.6), (853, 640.6)], Y, s, E, .22)); p.append(Lz([(736, 579), (750, 583.6), (767.6, 628.6), (838.6, 647.4)], Yb - .3, s, K, .4)); p += [lnC(T, L, s, C, .2, .02, 5) for L in ([(752, 643), (840, 669.6)],)]
    return J('Mag', [q for q in p if q])
def build_rail():
    D, K, E, S = M['rlk'], M['blk'], M['edg'], M['gun']; p = []; Y = 13.0
    p.append(cq([(680, 251), (680, 236), (690, 231), (1067, 221), (1070, 224), (1070, 242)], 11, 11, .8, D, r=1)); f = cq([(681, 235), (684, 229), (691, 224.4), (1052, 215), (1058, 217), (1066, 225), (1064, 228), (690, 238)], Y, Y, 1.4, D, r=1); cv = lambda u: 224 - (u - 691) * .0256
    for i in range(20):
        u = 721 + i * 17.6
        if u < 1048: both(f, [(u, 205), (u + 7.6, 205), (u + 7.6, cv(u) + 6.4), (u, cv(u) + 6.6)], Y, K)
    p.append(bevel(f, .3, 1))
    for s in (1, -1): p.append(Lz([(686, 236), (1062, 226.4)], Y - .9, s, E, .16)); p.append(cq([(777, 238.6), (823, 236.6), (824, 243), (820, 245.4), (778, 246.6)], 12.4, 1.4, .4, S, r=.6, y=s * 11.4)); p.append(cq([(829, 237), (834, 236.6), (834, 244.6), (828, 245)], 12.4, 1.2, .3, S, r=.5, y=s * 11.4))
    return J('Rail', [q for q in p if q])
def build_optic():
    G, D, K, E, S, N = M['grn'], M['dk'], M['blk'], M['chp'], M['gun'], M['nav']; p = []; Y = YO; yt = 24.2; zt, zb = 109.4, 36.6; r = 8.0; zw = Zn(893, 164, yt); xf, xr = Xn(897, 231, Y), Xn(1010, 228, Y); print('OPTIC', round(xf, 1), round(xr, 1), 'win', round(zw, 1), zt)
    ar = lambda y, z, q, i, t0, n=7: [(y - q + (q - i) * math.cos(t), z - q + (q - i) * math.sin(t)) for t in [math.radians(t0 + 90 * k / (n - 1)) for k in range(n)]]
    top = lambda i: ar(yt, zt, r, i, 0); half = [(Y, zb), (Y, 78.4), (yt, 82.4)] + top(0); h = xprism(half + [(-y, z) for y, z in half[::-1]], xf + 8, xr - 6, G); wi = lambda i: (lambda q: q + [(-y, z) for y, z in q[::-1]])([(yt - i - 1.6, zw), (yt - i, zw + 1.6)] + top(i))
    cut(h, xprism(wi(2.8), xf + 30, xr - 30, D)); both(h, [(700, 40), (898, 40), (902, 95), (904.4, 113), (901.6, 130), (900, 146), (899.6, 156), (897, 235), (600, 235), (600, 40)], Y, G); both(h, [(986, 40), (988, 97), (991.6, 106), (992, 125), (995, 134), (1001, 144), (1009, 153.6), (1010, 240), (1150, 240), (1150, 40)], Y, G); WR = rsq(974, 167, 1005, 201, 4, -.01)
    for s in (1, -1): side2(h, RP(WR, Y), Y - 4, s, D); side2(h, RP([(917.6, 236), (917.6, 201.6), (952, 201), (962, 211.6), (1012, 210.4), (1012, 213), (960, 214), (950, 204.6), (944.6, 204.6), (944.6, 221), (930, 221), (930, 236)], Y), Y - 2.4, s, K)
    bevel(h, .6, 1); p.append(h); xw = Xn(899, 130, yt) - 9.0; f = xprism(wi(2.6), xw + 5, xw - 4, N); cut(f, xprism([(y * .82, zw + 3 + (z - zw) * .86) for y, z in wi(2.8)], xw + 12, xw - 9, K)); p.append(bevel(f, .5, 1)); GL = join('OpticGlass', [xprism([(y * .84, zw + 2.8 + (z - zw) * .87) for y, z in wi(2.8)], xw - 1.4, xw - 1.9, M['lens'])])
    p.append(cq([(908, 168.4), (878, 169), (870, 174.6), (866.6, 184), (867.4, 204), (874, 211.4), (908, 211)], Y - 1.4, Y - 1.4, 3.0, N, r=3)); p.append(cq([(868.6, 208), (908, 211.4), (908, 228), (893, 227), (878, 219)], Y - 2, Y - 2, 1.4, N, r=1.5)); p.append(cq([(905, 226), (1004, 224), (1004, 236), (905, 240)], 12, 12, .8, K, r=1)); p.append(cq([(1004, 157), (1022, 156.6), (1022.6, 206), (1004, 207)], 15, 15, .9, D, r=1)); p.append(cq([(1004, 168), (1026, 167.6), (1029, 172), (1029.4, 190), (1025.6, 196), (1004, 196.6)], 11, 11, 1.2, S, r=1))
    for s in (1, -1):
        p += [Lz(WR + WR[:1], Y, s, E, .24)]; c = R_(992, 182, Y - 1); p += [yc(c[0], c[1], q, s, Y - 4.4, Y - 4 + h_, m, 32) for q, h_, m in ((5.4, 2.4, D), (4.6, 3.2, S))]; d = Y - .75; p.append(Lz([(988.6, 187), (996, 177.6)], d, s, E, .3)); p += [q for u, v in ((906.4, 199), (908.6, 220.6), (966, 198), (985.6, 219)) for q in bl(u, v, Y, s, 2.0, .3)]; p.append(cq([(918.6, 204), (944, 203.4), (944, 219.6), (918.6, 220.4)], Y - .9, 1.4, .4, S, r=.8, y=s * (Y - 2))); p.append(plt(RP([(919, 211), (940, 210.4), (940, 217), (919, 217.6)], Y - .85), s, Y - .85, K, .1)); p.append(cq([(919, 222), (930, 221.6), (930, 231), (919, 231.6)], Y - 1.2, 1.2, .3, S, r=.5, y=s * (Y - 2)))
        p.append(tx('UNCOMMON GRADE', (907, 190), (946, 189.4), Y, s, M['wht'], 3.0)); p += [Lz([(901, 154.6), (1008, 153.8)], Y - .3, s, E, .3), Lz([(963, 214.4), (1008, 213.2)], Y, s, E, .16)]; p.append(cq([(873, 173.4), (879, 170.4), (891, 170), (891, 209), (876, 208.6), (871, 202), (870, 184)], Y - 1.2, .8, .3, S, r=1, y=s * (Y - 1.6)))
    p.append(cq([(860 + 12, 205.6), (892, 208.6), (892, 211), (874, 209.4)], Y - .9, Y - .9, .4, K, r=.4)) if False else None; return J('Optic', [q for q in p if q]), GL
def build_leds():
    L = M['led']; p = []
    for s in (1, -1): p += [plt(RP(rsq(910, 428.4, 920.4, 436, 1.6, -.02), YH + .72), s, YH + .72, L, .12), plt(RP([(1156.4, 531), (1163, 523.6), (1164.6, 525), (1164.4, 528), (1159, 534.4), (1156.6, 534)], YL), s, YL, L, .15), plt(RP(rsq(1295, 409.4, 1301.6, 415.4, 1.4, -.03), 17.4), s, 17.4, L, .15), plt(RP(rsq(1304.6, 441, 1309.6, 449.4, 1.4, 0), 28.95), s, 28.95, L, .3)]
    for q, h in (([(906.4, 532), (921.6, 574), (918, 574.6), (902.8, 532.6)], 9), ([(934, 599), (938, 610), (934, 610.6), (929.8, 599.6)], 9)): p.append(yprism(mx(q, YL - 1), -h, h, M['lew']))
    return join('PlasmaLeds', p)
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('mgs_' + n, a, b, **{**dict(metal=.1, rough=.5, wear='#a9afb2', edge=.7, scratch=.12, dirt=.5, patch=.1, pits=.1, rust=.0), **k}, seed=sd)
    M['blu'] = W_('blu', '#61636b', '#575961', 91300, metal=.25); M['ble'] = W_('ble', '#a3a6ab', '#92959b', 91301, edge=.2); M['blk2'] = W_('blk2', '#666a74', '#5b5f69', 91302, metal=.2, edge=.4); M['grn'] = W_('grn', '#29472f', '#223c28', 91303, rough=.44, wear='#8fa391'); M['grd'] = W_('grd', '#1e3724', '#192e1e', 91326, edge=.3); M['bsg'] = W_('bsg', '#323d35', '#2a342d', 91327, edge=.5); M['chp'] = W_('chp', '#7f9582', '#6d836f', 91304, edge=.2); M['gun'] = W_('gun', '#6b6b72', '#5c5c62', 91305, metal=.78, rough=.27, wear='#a6a6a8', edge=.9); M['bar'] = W_('bar', '#4a4a47', '#3e3e3b', 91306, metal=.6, rough=.4, edge=.2); M['dk'] = W_('dk', '#3d3b38', '#33312f', 91307, metal=.4, rough=.48, wear='#8b8783'); M['dkg'] = W_('dkg', '#4d4c49', '#424140', 91308, metal=.4, rough=.45, wear='#9d9b92', edge=.9); M['gdk'] = W_('gdk', '#464744', '#3b3c39', 91309, metal=.3, rough=.5, wear='#8d908a')
    M['blk'] = W_('blk', '#0f0f10', '#0b0b0c', 91310, rough=.8, edge=.1, scratch=.1, dirt=.1, patch=0); M['pnl'] = W_('pnl', '#2c2b28', '#242320', 91311, edge=.2); M['rub'] = W_('rub', '#464442', '#3b3937', 91312, metal=0, rough=.75, edge=.3, patch=0); M['pol'] = W_('pol', '#393837', '#2f2e2d', 91313, metal=0, rough=.55, edge=.4); M['rlk'] = W_('rlk', '#3d3c3b', '#323130', 91314, metal=.4, rough=.45, wear='#8b8783', edge=.7); M['nav'] = W_('nav', '#34343a', '#2a2a30', 91315, metal=.2, rough=.5, edge=.6); M['tel'] = W_('tel', '#5f7b76', '#56716d', 91316, metal=0, edge=0, scratch=.2, patch=0); M['pbl'] = W_('pbl', '#4d5f69', '#45565f', 91317, metal=0, edge=0, scratch=.1, patch=0); M['pb2'] = W_('pb2', '#525c67', '#49535e', 91318, metal=0, edge=0, scratch=.1, patch=0); M['lgn'] = W_('lgn', '#a3bb9f', '#93ab8f', 91319, metal=0, edge=0, scratch=.2, patch=0); M['edg'] = W_('edg', '#9b9b9b', '#878787', 91320, metal=.5, rough=.36, edge=.2); M['wht'] = W_('wht', '#dfe1dc', '#d0d2cd', 91321, metal=0, edge=0, scratch=.2, patch=0); M['orn'] = W_('orn', '#a9763a', '#986930', 91322, metal=0, edge=0, scratch=.1, patch=0); M['yel'] = W_('yel', '#b5a04a', '#a5903c', 91323, metal=0, edge=0, scratch=.1, patch=0); M['ink'] = W_('ink', '#26282a', '#1f2123', 91324, metal=0, edge=0, patch=0); M['brs'] = W_('brs', '#7d543c', '#64422f', 91325, metal=.85, rough=.32, wear='#d3a27e', edge=.8)
    M['lens'] = simple('mgs_lens', '#8fc79a', rough=.05); M['led'] = simple('mgs_led', '#9dffa8', rough=.4); M['lew'] = simple('mgs_lew', '#fff0d0', rough=.4)
    M['stl'] = M['gun']; M['gye'] = M['edg']; M['gd2'] = M['gy2'] = M['st2'] = M['gun']; M['pin'] = M['dk']; M['tan'] = M['grn']; M['knu'] = M['pol']; O = {}
    for n, f in (('Brake', build_brake), ('Shroud', build_shroud), ('Receiver', build_receiver), ('Stock', build_stock), ('Fore', build_fore), ('House', build_house), ('Frame', build_frame), ('Grip', build_grip), ('Mag', build_mag), ('Rail', build_rail), ('PlasmaLeds', build_leds)): O[n] = f(); O[n].name = n; print('PART', n, len(O[n].data.polygons), flush=True)
    O['Optic'], O['OpticGlass'] = build_optic(); O['Optic'].name = 'Optic'; O['OpticGlass'].name = 'OpticGlass'
    O['Trigger'] = J('Trigger', [cq([(963, 409), (971, 409), (968, 425), (969.6, 443), (974, 455), (968, 459), (961.6, 455), (964.4, 438)], 3.4, 3.4, 1.0, M['blk'], r=1), cq([(968, 412), (975, 412), (975, 440), (971, 452), (969.4, 443)], 4.0, 4.0, .6, M['gdk'], r=1)]); O['Trigger'].name = 'Trigger'
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(xat(px, py, y), 1), round(zp(px, py, y), 1)); pr('GRIP', 1030, 480); pr('TRIG', 966, 435); pr('FORE', 540, 440); tri_report(O)
    return finish(O, 'MAGGY THE MAGSTA', {}, {'Trigger': P3(*R_(966, 410, 0)), 'Mag': P3(*R_(790, 580, 0))})
_nrm0 = normals
def normals(o, *a, **k): n = o.name.split('.')[0]; return _nrm0(o, 40) if n in ('Brake', 'Shroud') else _nrm0(o, 30) if n in ('Optic', 'Stock', 'Grip', 'Fore') else _nrm0(o, 18) if n in ('House', 'Mag') else _nrm0(o, *a, **k)
