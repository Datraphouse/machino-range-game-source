# SAGE anti-materiel rifle parts (exec'd by build_sge.py; game id amr). Traced on Common Grade/Ghost.jpg (white-bg copy) through refcam/sge_vp.py. Bore z = 0, muzzle x = 0, rear = -x, near flank = +y.
# Ref parts: octagonal 2-port brake (bore face, chamfered ends), heavy round barrel, octagonal handguard with front collar + 2 rows of 5 trapezoid windows,
# receiver with screwed bridge block, twin guide rods, exposed recoil spring + small bolt spring + knob, diagonal brace plate, scope rail + clamp mount,
# big thermal scope (square hood, amber objective with reticle, body box, side module with buttons + grille, turret, knurled eyepiece),
# dark lower block, magazine with flared base, pistol grip, trigger + guard, skeleton thumbhole stock with cheek riser, butt pad, folding monopod with foot.
# Moving: Magazine, Trigger, Bolt (knob + spring), Monopod.
_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'refcam', 'sge_vp.py'), encoding='utf8').read().split('if __name__')[0]); BV_ = PY0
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

# silhouette-true tracing: an outline point on an edge facing image +y-direction is a near-face edge, one facing away is a far-face edge.
_pc = CAM.proj(-700, 0, 0); _p1 = CAM.proj(-700, 10, 0); _yd = ((_p1[0] - _pc[0]) / 10, (_p1[1] - _pc[1]) / 10); _yn = math.hypot(*_yd); _yd = (_yd[0] / _yn, _yd[1] / _yn)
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

def build_barrel():
    S, D, B, K = M['stl'], M['dk'], M['blk'], M['st2']; p = []
    x0, x1 = 5.0, xat(267, 366, 0)
    o = loft8([(x0, 27, 26), (x0 - 7, 34, 35), (x1 + 6, 34, 35), (x1, 27, 27)], S, -2.0); p.append(o)
    for a, b in ((118, 178), (196, 256)): cut(o, gbox('pt', xat(a, 366, 34), xat(b, 366, 34), -50, 50, -20, 18))     # two big side ports straight through
    cut(o, drum(x0 + 2, x0 - 30, 10.5, B, -2.0, 28)); p.append(drum(x0 - 4, xat(256, 366, 0) - 1, 15.0, D, -2.0, 28))  # bore + inner bore tube seen through the ports
    for a in (118, 178, 196, 256): p.append(ann(xat(a, 366, 34) + 1, xat(a, 366, 34) - 1, 11.4, 22.0, K, -2.0, 8, .3))  # baffle edges inside
    p += [ann(x0 + .3, x0 - 1.5, 10.6, 13.8, K, -2.0, 28, .3)]
    xb0 = x1 - 2; xb1 = xat(500, 350, 0)
    p += [drum(xb0, xb1, 22.4, S, -1.5, 48, 1.2), ann(x1 + 1, x1 - 10, 22.2, 25.0, K, -1.5, 48, .8)]                        # heavy barrel + brake collar
    for k in range(2): p.append(ann(xb1 + 22 + 6 * k, xb1 + 19 + 6 * k, 22.3, 23.2, D, -1.5, 48, .2))                    # witness lines near the handguard
    return J('Barrel', [o for o in p if o])

def build_handguard():
    S, S2, D, B = M['olv'], M['ol2'], M['dk'], M['blk']; p = []
    xa, xb, xc, xd = xat(497, 350, -40) + 2, xat(575, 345, -40), xat(905, 330, 40), xat(948, 330, 40)
    o = loft8([(xa, 34, 40), (xa - 4, 40, 45), (xb, 40, 45), (xb - 3, 38, 44), (xc, 38, 43), (xc - 2, 40, 44), (xd, 40, 44)], S, 1.0, .55); p.append(o)
    UP = [(630, 293), (670, 291), (667, 318), (627, 320)]; LO = [(618, 373), (656, 371), (653, 392), (615, 394)]
    for k in range(5):
        for P_ in (UP, LO):
            q = [(a + 52 * k, b - 1.6 * k) for a, b in P_]; cut(o, yprism(Qy(q, 40), -60, 60, B))                         # see-through windows (both flanks)
    cut(o, drum(xa + 2, xd - 4, 26.5, B, 0, 40))                                                                       # hollow for the free-floated barrel
    p.append(drum(xa + 1, xa - 6, 26.6, D, 0, 40))
    for s in (1, -1):
        p.append(ln(RP([(570, 340), (905, 326)], 40), s, 40.4, M['edg'], .45))
        for px, py in ((524, 296), (524, 392)): p += scr(px, py, 41, s, 2.4)
        p.append(plt(RP([(700, 335), (760, 333), (760, 339), (700, 341)], 40), s, 40.3, S2, .4))
    return J('Handguard', [o for o in p if o])

def build_receiver():
    S, S2, D, B, E = M['olv'], M['ol2'], M['dk'], M['blk'], M['edg']; Y = 30.0; p = []
    RC = [(890, 262, 1), (1010, 248), (1160, 244), (1300, 252), (1300, 318), (1250, 330), (1172, 352), (1040, 360), (940, 352), (890, 352, 1)]
    o = cS(RC, Y, Y, 9.0, S, r=4); p.append(o)
    p.append(cR([(1240, 318), (1306, 316), (1308, 348), (1240, 350)], Y - 4, Y - 4, 4.0, S, r=3))                       # rear block under the bolt
    for s in (1, -1):
        p += pock(o, [(1160, 290), (1268, 286), (1268, 336), (1172, 344)], Y, 14.0, s, D)                               # spring bay
        p += pock(o, [(1010, 274), (1150, 268), (1150, 292), (1010, 298)], Y, 8.0, s, D)                                # rod bay
    BR = [(890, 258, 1), (1000, 258), (1004, 300), (1000, 336), (890, 336, 1)]                                          # screwed bridge block over the handguard end
    p.append(cS(BR, Y + 6, Y + 6, 8.0, S2, r=3))
    for s in (1, -1):
        p += scr(905, 268, Y + 6, s, 3.4) + scr(930, 268, Y + 6, s, 3.4) + scr(960, 268, Y + 6, s, 3.0)
        p.append(cast(sm([(1004, 300), (1160, 262), (1176, 270), (1040, 320), (1004, 330)], Y + 1, 3), 3.0, 1.2, S2, r=2, y=s * (Y + 1.5)))   # diagonal brace plate
        p.append(plt(RP([(965, 327), (1020, 324), (1020, 330), (965, 333)], Y + 6), s, Y + 6.2, B, .4))
        p += [ln(RP([(890, 300), (1004, 300)], Y + 6), s, Y + 6.1, E, .4), ln(RP([(1040, 356), (1250, 330)], Y), s, Y, B, .4)]
    for zz, yy in ((zc_(1080, 272), 9.0), (zc_(1080, 286), -9.0)):                                                         # twin guide rods
        p.append(drum(xat(1004, 280, 0), xat(1170, 276, 0), 6.0, M['st2'], zz, 20, .5))
    p.append(drum(xat(1140, 262, 0), xat(1300, 262, 0), 12.0, D, zc_(1200, 256), 8, .6))                                 # rail spine under the mount
    zr = zc_(1100, 246)
    for k in range(9):
        p.append(cq([(1150 + 17 * k, 252), (1158 + 17 * k, 252), (1158 + 17 * k, 260), (1150 + 17 * k, 260)], 13, 13, 1.2, S2, r=1))   # rail teeth
    return J('Receiver', [o for o in p if o])

def build_lower():
    S, S2, D, B = M['olv'], M['ol2'], M['dk'], M['blk']; Y = 26.0; p = []
    LW = [(912, 352), (1172, 352), (1290, 340), (1322, 340), (1324, 400), (1250, 440), (1100, 440), (1000, 444), (912, 446)]
    o = cS(LW, Y, Y, 8.0, S, r=4); p.append(o)
    cut(o, yprism(Qy([(1242, 384), (1300, 380), (1306, 470), (1240, 470)], 0), -8.0, 8.0, B))          # trigger slot open at the bottom
    DB = [(866, 392), (962, 386), (964, 464), (920, 466), (868, 458)]                                                    # dark front block
    p.append(cR(DB, Y + 4, Y + 4, 4.5, D, r=3))
    for s in (1, -1):
        p += [ln(RP([(850, 415), (935, 412)], Y + 4), s, Y + 4.1, B, .5), ln(RP([(850, 430), (935, 428)], Y + 4), s, Y + 4.1, B, .5)]
        p.append(cast(sm([(950, 360), (1160, 356), (1160, 392), (952, 400)], Y + 1, 4), 2.0, .9, D, r=2, y=s * (Y + 1.4)))   # recessed side panel
        for k in range(8): p.append(ln(RP([(960 + 24 * k, 366), (960 + 24 * k, 392)], Y + 3.3), s, Y + 3.4, B, .5))
        p += scr(968, 432, Y, s, 3.0) + scr(1185, 378, Y, s, 2.6)
        p.append(cq([(1170, 372), (1200, 370), (1200, 384), (1170, 386)], Y + 2, Y + 2, 1.0, B, r=1))                    # mag release

    return J('Lower', [o for o in p if o])

def build_stock():
    S, S2, D, B, R_b = M['olv'], M['ol2'], M['dk'], M['blk'], M['rub']; Y = 15.0; p = []
    ST = [(1282, 258, 1), (1360, 266), (1552, 264), (1560, 272), (1558, 440), (1550, 462), (1530, 466), (1500, 461), (1436, 446), (1400, 452), (1380, 446), (1320, 430), (1300, 420, 1)]
    o = cS(ST, Y, Y, 6.0, S, r=5, kd=1.0); p.append(o)
    TH = [(1351, 354), (1377, 352), (1389, 378), (1387, 408), (1361, 410), (1347, 388)]                                  # thumbhole
    W2 = [(1442, 355), (1494, 353), (1496, 389), (1446, 391)]                                                             # rear window
    for P_ in (TH, W2): cut(o, yprism(holeQ(P_, Y), -Y - 6, Y + 6, B))
    p.append(cR([(1360, 262), (1440, 246), (1505, 240), (1515, 258), (1440, 268), (1362, 282)], 17, 17, 5.0, R_b, r=6))      # cheek riser pad
    p.append(cq([(1380, 280), (1520, 262), (1522, 276), (1382, 290)], 12, 12, 2, D, r=2))                                  # riser posts base
    p.append(cR([(1536, 256), (1560, 258), (1562, 440), (1550, 460), (1538, 462)], Y + 2, Y + 2, 4.0, R_b, r=4))                        # butt pad
    for k in range(10): p.append(ln(RP([(1560, 280 + 18 * k), (1566, 280 + 18 * k)], Y + 2), 1, Y + 2.1, B, .6))
    for s in (1, -1):
        p.append(cast(sm([(1420, 296), (1520, 282), (1522, 318), (1430, 326)], Y + 1, 4), 1.8, .8, S2, r=2, y=s * (Y + 1.2)))
        p += scr(1460, 305, Y + 3, s, 2.4) + scr(1500, 300, Y + 3, s, 2.4)
    return J('Stock', [o for o in p if o])

def build_grip():
    G, D, B = M['rub'], M['dk'], M['blk']; Y = 14.0; p = []
    GP = [(1290, 404), (1316, 404), (1330, 430), (1385, 450), (1405, 464), (1396, 482), (1372, 508), (1344, 526), (1330, 524), (1326, 492), (1318, 450)]
    p.append(cR(GP, Y, Y, 5.0, G, r=5))
    for s in (1, -1):
        for k in range(6): p.append(ln(RP([(1314 + 2 * k, 452 + 10 * k), (1376 - 4 * k, 470 + 8 * k)], Y), s, Y + .1, B, .45))
    return J('Grip', [o for o in p if o])

def build_scope():
    O_, O2, D, B, A, G = M['olv'], M['ol2'], M['dk'], M['blk'], M['amb'], M['gls']; p = []
    zs = 142.5; Ys = 46.0; Yb = 62.0; xf = -699.0
    o = loft8([(xf, 64, 66), (xf - 3, 70, 68), (xf - 22, 70, 68), (xf - 26, 64, 66), (-940, 62, 66), (-945, 58, 61)], O_, zs, .45); p.append(o)
    cut(o, drum(xf + 2, xf - 16, 56.0, B, zs, 64)); p += [drum(xf - 15, xf - 18, 56.5, D, zs, 64), drum(xf - 12, xf - 16, 50.0, A, zs, 64, 2.0)]   # hood mouth + amber objective
    p.append(ann(xf - 11.5, xf - 12.5, 48.0, 51.0, D, zs, 64, .2))
    xh = xf - 11.0
    p.append(loft8([(-940, 44, 50), (-944, 46, 52), (-1040, 46, 52), (-1047, 42, 48)], O2, 128.0, .45))                    # rear module
    for s in (1, -1):
        p.append(cast(sm([(1172, 126), (1216, 124), (1218, 222), (1176, 226)], Yb - 2, 4), 6.0, 2.0, D, r=3, y=s * (Yb - 1)))   # side cap module
        q = R_(1196, 150, Yb + 4); p += [yc(q[0], q[1], 7.5, s, Yb + 2, Yb + 6, A, 24), yc(q[0], q[1], 9.0, s, Yb + 1.5, Yb + 4.2, D, 24)]   # amber lens
        p.append(cq([(1188, 182), (1206, 180), (1206, 204), (1188, 206)], Yb + 2.5, Yb + 2.5, 1.0, B, r=1))                  # port
        p.append(cast(sm([(1095, 180), (1150, 178), (1150, 194), (1095, 196)], Yb + 1, 2), 1.4, .6, D, r=1, y=s * (Yb + 1)))  # grille plate
        for k in range(10): p.append(ln(RP([(1100 + 5 * k, 182), (1100 + 5 * k, 192)], Yb + 2.2), s, Yb + 2.3, B, .5))
        p.append(cast(sm([(1252, 150), (1290, 148), (1290, 196), (1252, 198)], Ys - 4, 3), 1.5, .6, O_, r=2, y=s * (Ys - 4)))  # battery door
        p += scr(1236, 196, Ys - 6, s, 2.2) + scr(1236, 214, Ys - 6, s, 2.2) + scr(1060, 210, Yb, s, 2.0)
        p.append(plt(RP([(1235, 147), (1262, 146), (1262, 151), (1235, 152)], Ys - 6), s, Ys - 5.8, M['wht'], .3))
        p.append(ln(RP([(1010, 120), (1170, 124)], Yb), s, Yb, M['edg'], .4))
    xe0, xe1 = -1049.0, -1137.0; ze = 147.0
    p += [drum(xe0 + 4, xe1, 34.0, O2, ze, 48, 2.0), ann(xe0 - 30, xe0 - 62, 34.0, 39.0, D, ze, 48, 1.0)]                  # eyepiece + knurled ring
    for k in range(24):
        a0 = 2 * math.pi * k / 24; p.append(mat(tube_path('kr', [at3(xe0 - 31, 39.2 * math.cos(a0), ze + 39.2 * math.sin(a0)), at3(xe0 - 61, 39.2 * math.cos(a0), ze + 38.2 * math.sin(a0))], .7, B, 4), B))
    p.append(drum(xe1 + 1, xe1 - 2, 24.0, G, ze, 40, .5))
    p.append(cq([(1206, 96), (1234, 96), (1236, 126), (1204, 126)], 12, 12, 2.0, D, r=2))                                     # turret
    MT = [(1180, 236), (1262, 236), (1266, 258), (1176, 258)]                                                             # mount + clamp
    p.append(cR(MT, 22, 22, 3.0, D, r=2))
    for s in (1, -1): p += scr(1190, 247, 22, s, 2.6, M['st2']) + scr(1250, 247, 22, s, 2.6, M['st2'])
    return J('Scope', [o for o in p if o])

def build_mag():
    S, D, B = M['dk'], M['blk'], M['olv']; Y = 22.0; p = []
    MG = [(1130, 430), (1250, 422), (1254, 510), (1134, 516)]
    p.append(cS(MG, Y, Y, 6.0, S, r=3))
    p.append(cS([(1112, 504), (1236, 498), (1250, 512), (1250, 560), (1120, 548), (1110, 530)], Y + 3, Y + 3, 4.0, B, r=3))   # olive flared base
    for s in (1, -1):
        for k in range(3): p.append(cq([(1124 + 38 * k, 440), (1146 + 38 * k, 439), (1146 + 38 * k, 500), (1124 + 38 * k, 501)], Y + .6, Y + .6, .8, D, r=1))   # ribs
        
    return J('Magazine', [o for o in p if o])

def build_monopod():
    S, D, B = M['st2'], M['dk'], M['blk']; p = []
    p.append(cR([(1478, 458), (1520, 458), (1522, 520), (1500, 545), (1476, 520)], 9, 9, 2.5, D, r=3))                       # folding leg bracket
    p.append(cR([(1426, 504), (1460, 506), (1530, 552), (1526, 568), (1500, 570), (1428, 522)], 12, 12, 3.0, D, r=3))         # foot
    p.append(cR([(1490, 452), (1520, 452), (1522, 470), (1492, 470)], 12, 12, 2.0, S, r=2))                                  # hinge block
    for s in (1, -1): p += scr(1506, 462, 12, s, 2.4) + scr(1498, 535, 9, s, 2.0)
    for k in range(5): p.append(ln(RP([(1440 + 18 * k, 516 + 8 * k), (1448 + 18 * k, 528 + 8 * k)], 12), 1, 12.1, B, .5))
    return J('Monopod', [o for o in p if o])

def build_all():
    materials()
    W_ = lambda n, a, b, sd, **k: wornH('sge_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#a9a69c', edge=1.1, scratch=.3, dirt=.45, patch=.3, pits=.0, rust=.0), **k}, seed=sd)
    G_ = dict(edge=0, scratch=0, dirt=0, patch=0)
    M['olv'] = W_('olv', '#8b9a88', '#77867a', 81401, metal=.15, rough=.5, wear='#c9cec4', edge=1.8, scratch=1.0, dirt=1.2, patch=.8)
    M['ol2'] = W_('ol2', '#7d8c7c', '#6c7a6c', 81402, metal=.15, rough=.48, wear='#bfc6ba', edge=1.6, scratch=.8, dirt=1.0)
    M['stl'] = W_('stl', '#5c5d5e', '#4a4b4c', 81403, metal=.95, rough=.38, wear='#b4b5b6', edge=1.6, scratch=1.0, dirt=1.2, patch=.8, pits=.6)
    M['st2'] = W_('st2', '#7a7b7c', '#66676a', 81404, metal=.95, rough=.32, wear='#c8c9ca', edge=1.2, scratch=.6, dirt=.6)
    M['dk'] = W_('dk', '#2e302e', '#252725', 81405, metal=.5, rough=.5, wear='#6c6e6c', edge=1.0, dirt=.8)
    M['blk'] = W_('blk', '#121313', '#0d0e0e', 81406, metal=.3, rough=.6, wear='#35363a', edge=.3)
    M['rub'] = W_('rub', '#2a2c2a', '#222422', 81407, metal=.05, rough=.75, wear='#55584f', edge=.6, dirt=.6)
    M['edg'] = W_('edg', '#b4bab0', '#a2a89e', 81408, metal=.4, rough=.4, edge=.3, scratch=.1)
    M['wht'] = W_('wht', '#d0d0cc', '#c0c0bc', 81409, metal=.2, rough=.5, **G_); M['amb'] = W_('amb', '#e09030', '#c87820', 81410, metal=.2, rough=.15, **G_)
    M['gls'] = W_('gls', '#1a2228', '#141a20', 81411, metal=.6, rough=.08, **G_)
    O = {}
    for n, f in (('Barrel', build_barrel), ('Handguard', build_handguard), ('Receiver', build_receiver), ('Lower', build_lower), ('Stock', build_stock),
                 ('Grip', build_grip), ('Scope', build_scope), ('Magazine', build_mag), ('Monopod', build_monopod)): O[n] = f(); O[n].name = n
    tg = sm([(1252, 366), (1270, 366), (1270, 392), (1274, 410), (1270, 422), (1260, 422), (1260, 408)], 0, 3); O['Trigger'] = join('Trigger', [cast(tg, 3.2, 1.2, M['st2'], r=1.4)]); O['Trigger'].name = 'Trigger'
    zb = zc_(1310, 318); xk = xat(1300, 318, 0)
    O['Bolt'] = join('Bolt', [mat(helix('bs', at3(xat(1172, 312, 0), 0, zb), at3(xat(1262, 312, 0), 0, zb), 15.0, 2.6, 11), M['st2']) if 'helix' in globals() else drum(xat(1172, 312, 0), xat(1262, 312, 0), 15.0, M['st2'], zb, 24),
                              drum(xat(1284, 316, 0), xat(1318, 316, 0), 7.0, M['st2'], zb, 20), drum(xk, xk - 8, 10.0, M['dk'], zb, 24)]); O['Bolt'].name = 'Bolt'
    print('SIGHT', round(xat(1330, 158, 0), 1), round(zc_(1330, 158), 1))
    tri_report(O)
    return finish(O, 'Sage', {}, {'Magazine': P3(*R_(1170, 430, 0)), 'Trigger': P3(*R_(1260, 392, 0)), 'Bolt': P3(*R_(1290, 318, 0)), 'Monopod': P3(*R_(1505, 460, 0))})
