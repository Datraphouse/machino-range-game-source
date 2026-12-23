import re
t=open('bmy_parts.py',encoding='utf8').read()
def r(a,b,c=1):
    global t
    if a not in t: print('MISS',a[:90]); return
    t=t.replace(a,b) if c==0 else t.replace(a,b,c)
def rng(a,b,new):
    global t
    i=t.index(a); j=t.index(b,i); t=t[:i]+new+t[j:]
helpers='''def dele(o): bpy.data.objects.remove(o, do_unlink=True)
def cmo(L, st=3.0):                                                                       # open smooth curve through px points
    A = [(2 * L[0][0] - L[1][0], 2 * L[0][1] - L[1][1])] + list(L) + [(2 * L[-1][0] - L[-2][0], 2 * L[-1][1] - L[-2][1])]; out = []
    for i in range(1, len(A) - 2):
        a, b, c, d = A[i - 1:i + 3]; n = max(1, int(math.dist(b, c) / st))
        for j in range(n): w = j / n; out.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * w + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * w * w + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * w ** 3) for k in (0, 1)))
    return out + [L[-1]]
def tube(T, path, s, m, r0, r1=None, sink=.35, n=8, st=3.0, lump=.12):                     # raised vein: round tube lying on the skin, gaps bridged, ends drawn to a point
    r1 = r0 if r1 is None else r1; Q = [hit(T, *q) for q in cmo(path, st)]; k = [i for i, q in enumerate(Q) if q[0] is not None]
    if len(k) < 3: return None
    Q = Q[k[0]:k[-1] + 1]; k = [i - k[0] for i in k]; C = []; N = []
    for i in range(len(Q)):
        a = max(j for j in k if j <= i); b = min(j for j in k if j >= i); w = 0 if a == b else (i - a) / (b - a); C.append(Q[a][0].lerp(Q[b][0], w)); q = Q[a][1].lerp(Q[b][1], w); q = q if q.y > 0 or q.z > .3 else -q; N.append(q.normalized())
    for _ in range(2): C = [C[0]] + [(C[i - 1] + C[i] * 2 + C[i + 1]) / 4 for i in range(1, len(C) - 1)] + [C[-1]]; N = [N[0]] + [(N[i - 1] + N[i] * 2 + N[i + 1]).normalized() for i in range(1, len(N) - 1)] + [N[-1]]
    V = []; F = []; ph = R0.uniform(0, 6)
    for i, c in enumerate(C):
        T_ = (C[min(i + 1, len(C) - 1)] - C[max(i - 1, 0)]).normalized(); nn = (N[i] - T_ * N[i].dot(T_)).normalized(); bb = T_.cross(nn); w = i / (len(C) - 1); q = (r0 + (r1 - r0) * w) * (1 + lump * math.sin(i * .9 + ph) + lump * .7 * math.sin(i * .37 + ph * 2)); c = c + nn * q * sink
        V += [tuple(mir(c + (nn * math.cos(2 * math.pi * j / n) + bb * math.sin(2 * math.pi * j / n)) * q, s)) for j in range(n)]
    for i in range(len(C) - 1): F += [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for j in range(n)]
    F += [tuple(range(n))[::-1], tuple(range((len(C) - 1) * n, len(C) * n))]; return fix_(_mesh('vn', V, F, m))
def facemat(o, fn, m):                                                                    # recolour the faces whose normal/centre pass the test
    o.data.materials.append(m); k = len(o.data.materials) - 1; o.data.update()
    for f in o.data.polygons:
        if fn(f.normal, f.center): f.material_index = k
VS = []
def spike('''
r('def spike(',helpers); r("(1, .3)], ring, 20)]","(1, .3)], ring, 24)]"); r("(1, .08)], m, 14)","(1, .08)], m, 24)")
r('(0, s * .63, .78), 3.7, 12.5','(0, s * .82, .57), 3.9, 11.5')
r("    p.append(b); T = tree(b); p.append(lx(0, 0, [(-37, .3)","    facemat(b, lambda n, c: n.z > .55 and abs(n.y) > .3, M['shl']); p.append(b); VS.append(_dup(b)); T = tree(b); p.append(lx(0, 0, [(-37, .3)")
r("addp(p, lnC(T, [(445, 344.5)","addp(p, lnC(T, [(437, 217), (480, 215.5), (560, 211)], s, E, .24, .05, 5)) ; addp(p, lnC(T, [(445, 344.5)")
# distressed skulls
r("def cone_teeth(): return None\n","")
r("(.5, -.6), (.42, -.55)]): o.append","(.5, -.6), (.42, -.55)], [(-.9, -.5), (-.3, -.75), (-.32, -.68), (-.88, -.42)], [(-.1, -1.3), (-.02, -1.3), (-.2, -.5), (-.27, -.52)], [(.55, .1), (.95, .3), (.9, .38), (.55, .2)]): o.append")
# rail
r("a = cq([(300, 137), (320, 137), (331, 145), (341, 166), (350, 183), (362, 193), (395, 199), (560, 196), (762, 189), (762, 205), (560, 212), (420, 219), (300, 226), (306, 205), (306, 150)], 12, 12, 3.2, L, r=1); p.append(a); T = tree(a)",
"a1 = cq([(306, 147), (311, 137), (320, 136), (331, 145), (337, 157), (344, 172), (352, 184), (364, 194), (396, 200), (396, 218), (306, 222)], 12.6, 12.6, 1.6, L, r=1); a2 = cq([(380, 199), (560, 195), (764, 188), (764, 205), (560, 212), (380, 219)], 12.6, 12.6, 3.0, L, r=1); p += [a1, a2]; k_ = joincopy([a1, a2]); T = tree(k_); dele(k_)")
r("(296, 226)], 13, 13, 2.4, D","(296, 226)], 13.6, 13.6, 2.4, D")
r("p.append(b); Tb = tree(b)","facemat(b, lambda n, c: n.z > .55, M['shl2']); p.append(b); VS.append(_dup(b)); Tb = tree(b)")
r("for i in range(16): u = 308 + i * 4.2; v = 226 - i * 2.4; addp(p, lnC(T, [(u, v), (u + 9, v - 17), (u + 17 + R0.uniform(-3, 5), v - 30 - R0.uniform(0, 8))], s, K, .16 + .1 * R0.random(), .03, 5))",
"for i in range(24): u = R0.uniform(308, 372); v = R0.uniform(196, 226); L_ = R0.uniform(10, 34); addp(p, lnC(T, [(u, v), (u + L_ * .28, v - L_ * .42), (u + L_ * .75, v - L_ * .72 + R0.uniform(-3, 3))], s, K, .12 + .16 * R0.random(), .03, 4))")
# crown
rng('def claw(t, m, jr, jl):','def build_crown():','''def claw(u, v, R_, m, sd):                                                               # torn steel talon whose point lands on the photo pixel (u, v) at radius R_
    best = None; d = CAM.ray(u, v)
    for k in range(720):
        th = math.radians(k * .5); a = CAM.Y * math.cos(th) + CAM.Z * math.sin(th); q = np.linalg.solve(np.array([CAM.X, a, -d]).T, -(CAM.T + CAM.Z * -1.5))
        if 2 < q[0] < 26 and q[1] > 0 and sd[0] <= k * .5 <= sd[1] and (best is None or abs(q[1] - R_) < best[0]): best = (abs(q[1] - R_), th, float(q[0]), float(q[1]))
    _, t, tx_, tr = best; g = random.Random(int(u)); a, b = Vector((0, math.cos(t), math.sin(t))), Vector((0, -math.sin(t), math.cos(t))); V = []; F = []; sk = g.uniform(-1.2, 1.2)
    st = [(-19, 15.6, 12.6, 1.6, 0), (-10, 16.2, 12.4, 2.2, 0), (-5, 17.4, 11.6, 3.0, sk * .3), (-5 + (tx_ + 5) * .30, 17 + (tr - 17) * .55, 9.6, 3.3, sk), (-5 + (tx_ + 5) * .34, 17 + (tr - 17) * .6, 7.6, 2.6, sk * 1.2), (-5 + (tx_ + 5) * .7, 17 + (tr - 17) * .92, 4.2, 1.9, sk * .7), (tx_, tr, .2, .2, 0)]
    for x, r, w, h, o in st:
        for q, e in ((-w / 2, -.4), (-w * .12 + sk * .5, h), (w * .3, h * .7), (w / 2, -.4), (0, -h * .6)): c = a * (r + e - .3) + b * (q + o); V.append(tuple(at3(x, c.y, c.z - 1.5)))
    n = 5
    for j in range(len(st) - 1): F += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    F += [tuple(range(n))[::-1], tuple(range((len(st) - 1) * n, len(st) * n))]; print('CLAW', round(math.degrees(t)), round(tx_, 1), round(tr, 1)); return fix_(_mesh('claw', V, F, m))
''')
rng("    for i in range(8): t = math.radians(22.5","    return J('Crown', p)",'''    for i, (u, v, R_, sd) in enumerate(((212, 252, 21.5, (80, 125)), (194, 278, 22, (126, 158)), (242, 289, 20, (30, 62)), (197, 332, 20, (160, 200)), (257, 339, 19, (-1, 12)), (197, 391, 22, (205, 245)), (225, 399, 19.5, (300, 325)), (232, 384, 18, (255, 290)))): p.append(claw(u, v, R_, L if i % 3 else M['thn2'], sd))
    for u, v, big in ((351, 286, 1), (363, 367, 1), (350, 310, 0), (343, 321, 0), (360, 311, 0), (337, 334, 0)):
        x, t = oncz(u, v, 17.2, z)
        for t in (t, math.pi - t): q = lambda r: (x, r * math.cos(t), z + r * math.sin(t)); p.append(lathe3(at3(*q(14.5)), at3(*q(18.6)), [(0, .3), (0, 3.0), (.85, 3.0), (1, 2.6), (1, 1.7), (.7, 1.6), (.7, .3)], L, 20) if big else lathe3(at3(*q(14.5)), at3(*q(17.6)), [(0, .3), (0, 1.0), (1, .8), (1, .3)], K if v % 2 else L, 10))
    k_ = lx(0, z, [(-20, .3), (-20, 11), (-45, 11), (-45, .3)], G, 48); VS.append(k_)
''')
r("(-40, 9.6), (-1, 9.6)","(-40, 9.6), (-1, 9.6)")
# knife
r("p.append(cq(up + lo, 2.06, .2, .02, R_, r=0, y=s * 1.9))","up = [(a[0] + (b[0] - a[0]) * i / 9, a[1] + (b[1] - a[1]) * i / 9 + R0.choice((-1, 1)) * R0.uniform(0, 4.5) * (i % 9 > 0)) for a, b in zip(up, up[1:]) for i in range(9)]; p.append(cq(up + lo, 2.06, .2, .0, R_, r=0, y=s * 1.9))")
r("for i in range(90): u = R0.uniform(60, 560)","for i in range(210): u = R0.uniform(60, 560)"); r("w = R0.uniform(.8, 3.4); p.append(cq([(u, v), (u + w, v - w * .5)","w = R0.uniform(.5, 2.6); p.append(cq([(u, v), (u + w, v - w * .5)")
r("xprism(hs([(5, -25.5), (8.5, -28), (8.5, -55), (5, -59)]), x0 + 2.2, x0 - 2.0, D)","xprism([(8.6 * math.cos(2 * math.pi * i / 40), -42 + 17.5 * math.copysign(abs(math.sin(2 * math.pi * i / 40)) ** .8, math.sin(2 * math.pi * i / 40))) for i in range(40)], x0 + 3.0, x0 - .8, D)")
# cylinder
r("XB - 1.0, XB - 3.8, M['hot']","XB - 1.4, XB - 3.4, M['hot2']")
rng("        for L, r in (([(985, 218)","    p.append(lx(0, 0, [(XF + 4, .3)","""        for L, r in (([(985, 218), (1010, 221), (1030, 219), (1047, 229), (1066, 229), (1094, 227)], .8), ([(998, 236), (1015, 231), (1038, 240), (1046, 229)], .6), ([(1004, 264), (1015, 270), (1035, 268), (1047, 265), (1057, 272), (1066, 279), (1094, 278)], 1.0), ([(1006, 288), (1026, 281), (1047, 266)], .7), ([(1002, 306), (1030, 300), (1048, 297), (1060, 287), (1067, 279)], .9), ([(1022, 282), (1034, 292), (1048, 297)], .6), ([(1010, 330), (1040, 326), (1060, 330), (1090, 324)], .7)): addp(p, tube(T, L, s, M['ven'], r * .55, r))
        for v in (262, 308): y_, z_ = CAM.at_x(985, v, -220.5); PL.append(lathe3(at3(-219, s * y_, z_), at3(-222.8, s * y_, z_), [(0, .3), (0, 1.6), (.3, 2.5), (.7, 2.5), (1, 1.8), (1, .3)], M['hot2'], 16)); p.append(bar((-217, s * y_, z_), (-224, s * y_, z_), 1.2, K, 8))
""")
# frame
r("a = cq([(976, 186), (1100, 165), (1122, 152), (1156, 153), (1160, 175), (1160, 236), (1184, 282), (1196, 306), (1178, 334), (1150, 330), (1116, 330), (1113, 240), (1092, 200), (976, 206)], Y, Y, 1.8, S, r=1)",
"a0_ = cq([(952, 199), (1002, 182), (1104, 178), (1118, 196), (1118, 214), (1096, 191), (1002, 194), (952, 206)], Y - 1.2, Y - 1.2, 1.0, S, r=1); p.append(a0_); a = cq([(1100, 168), (1122, 152), (1154, 153), (1160, 160), (1160, 236), (1184, 282), (1196, 306), (1178, 334), (1116, 330), (1114, 214), (1098, 194)], Y, Y, 1.8, S, r=1)")
r("p += [a, c]; T = tree(joincopy([a, c]))","p += [a, c]; k_ = joincopy([a, c]); T = tree(k_); VS.append(k_)")
r("G = cq([(980, 426), (981, 478), (990, 495), (1011, 505), (1074, 496), (1091, 488), (1110, 472), (1124, 470), (1112, 430), (1088, 394), (996, 398)], 8.4, 8.4, 1.6","G = cq([(984, 426), (984, 478), (989, 491), (1000, 501), (1013, 505), (1074, 496), (1091, 488), (1110, 472), (1124, 470), (1112, 430), (1088, 394), (996, 398)], 10.0, 10.0, 1.4")
r("(1100, 424), (1082, 402), (1000, 404)], 8.4, R_)","(1100, 424), (1082, 402), (1000, 404)], 10.0, R_)")
r("(1206, 226), (1160, 226)], 4.2, 4.2, .5, D","(1206, 226), (1160, 226)], 1.4, 1.4, .3, D")
r("(1203, 221)], 5.4, 5.4, 1.0","(1203, 221)], 3.0, 3.0, .8"); r("(1183, 168), (1166, 168)], 5.4, 5.4, 1.0","(1183, 168), (1166, 168)], 3.0, 3.0, .8"); r("[(1166, 140), (1172, 132)","[(1171, 138), (1175, 132)")
r("ht = CAM.at_y(1196, 211, 4.2)","ht = CAM.at_y(1196, 211, 1.4)")
r("[(0, .3), (0, 12.4), (.7, 12.4), (1, 10.4), (1, 8.8), (.72, 8.4), (.72, .3)]","[(0, .3), (0, 9.4), (.6, 9.4), (.9, 8.4), (1, 7.4), (1, 6.4), (.72, 6.1), (.72, .3)]"); r("dc[1], 7.6, s, 18, 19.8","dc[1], 5.4, s, 18, 19.9"); r("dc[1], 1.0, s, 19, 19.95","dc[1], .7, s, 19, 20.0")
r("(947, 413), (984, 408), Y + .1, s, M['yel'], 9)","(948, 412), (983, 407), Y + .1, s, M['yel'], 6)")
r("lnC(Tp, [(903, 394), (880, 401), (866, 407), (850, 416), (855, 426)], s, E, .2, .05, 3), lnC(Tp, [(903, 397), (882, 404), (868, 410), (854, 418)], s, K, .24, .03, 3)","*[lnC(Tp, [(u + R0.uniform(-1, 1), v + d + R0.uniform(-1.6, 1.6)) for u, v in cmo([(903, 397), (884, 402), (868, 407), (853, 415), (851, 422), (858, 428)], 3)], s, k, w, .04, 2) for d, k, w in ((0, K, .4), (1.6, E, .2), (-1.8, E, .16), (.6, K, .3))]")
# grip
i=t.index("    g = cq(OUT, Y, Y, 4.4, L, r=1)"); j=t.index("    for s in (1, -1):\n        addp(p, lnC(T, [(1231, 318)",i)
t=t[:i]+'''    g = cq([(1192, 322), (1230, 316), (1229, 385), (1250, 401), (1273, 438), (1287, 478), (1289, 496), (1150, 500), (1140, 478), (1146, 450), (1148, 419), (1172, 394), (1186, 366)], Y, Y, 1.8, L, r=1); WN = [(1222, 387), (1240, 404), (1262, 440), (1270, 466), (1222, 482), (1190, 464), (1183, 452), (1183, 420), (1204, 402)]; wn = [CAM.at_y(*q, Y) for q in WN]
    for s in (1, -1): cut(g, yprism(wn, min(s * 4, s * 22), max(s * 4, s * 22), K))
    p.append(g); T = tree(g); p.append(cq([(1232, 386), (1252, 401), (1276, 438), (1289, 478), (1280, 478), (1262, 436), (1244, 408), (1230, 394)], Y + .4, Y + .4, 2.0, S, r=1))
    e = .66; gg = lambda c: math.copysign(abs(c) ** e, c); GT = []
    for v, uf, ub, W in ((470, 1118, 1284, 14.6), (482, 1112, 1288, 15), (505, 1111, 1294, 15.4), (526, 1108, 1300, 15.4), (545, 1117, 1304, 15), (560, 1126, 1307, 14.8), (585, 1137, 1309, 14.8), (600, 1144, 1306, 14.8), (626, 1158, 1302, 14.6), (650, 1168, 1298, 14.4), (690, 1186, 1292, 14.2)):
        z = CAM.at_y((uf + ub) / 2, v, 8)[1]; xf, xb = CAM.at_y(uf, v, 0)[0], CAM.at_y(ub, v, 0)[0]
        for _ in range(14):
            us = [CAM.proj((xf + xb) / 2 + (xf - xb) / 2 * gg(math.cos(q)), W * gg(math.sin(q)), z)[0] for q in [2 * math.pi * k / 60 for k in range(60)]]; xf -= (uf - min(us)) / 3.2; xb -= (ub - max(us)) / 3.2
        GT.append((z, xf, xb, W))
    def sec(z):
        zs = [q[0] for q in GT][::-1]; return [float(np.interp(z, zs, [q[k] for q in GT][::-1])) for k in (1, 2, 3)]
    def pt(ph, z, h=0.0):
        xf, xb, W = sec(z); a = (xf - xb) / 2 + h; w = W + h; return (xf + xb) / 2 + a * gg(math.cos(ph)), w * gg(math.sin(ph)), z
    n = 56; V = [tuple(at3(*pt(2 * math.pi * i / n, q[0]))) for q in GT for i in range(n)]; F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(GT) - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(range((len(GT) - 1) * n, len(GT) * n))]; lo = fix_(_mesh('lg', V, F, L))
    BT = [CAM.at_y(*q, 13) for q in ((1330, 560), (1309, 586), (1300, 599), (1237, 662), (1221, 669), (1203, 667), (1169, 652), (1120, 634), (1120, 800), (1330, 800))]; cut(lo, yprism(BT, -30, 30, L)); bevel(lo, 1.0, 1, 40); p.append(lo); Tl = tree(lo)
    sh = [(1254, 596), (1264, 634), (1300, 599), (1311, 584), (1311, 556)]; p.append(cq([(1256, 594), (1306, 560), (1308, 584), (1299, 597), (1264, 632)], Y + .3, Y + .3, 2.0, S, r=1))
    def loc(u, v):                                                                        # photo pixel -> (angle, height) on the grip's near half
        y = 12.0
        for _ in range(14): x, z = CAM.at_y(u, v, y); xf, xb, W = sec(z); f = max(-1, min(1, (x - (xf + xb) / 2) / ((xf - xb) / 2))); ph = math.acos(math.copysign(abs(f) ** (1 / e), f)); y = y * .5 + .5 * W * gg(math.sin(ph))
        return ph, z
    def wrap(top, bot, h, m, me):                                                         # leather strap: a closed band around the real grip section
        a, b = sorted(loc(*q) for q in cmo(top, 6)), sorted(loc(*q) for q in cmo(bot, 6)); f = lambda L, ph: float(np.interp(ph if ph <= math.pi else 2 * math.pi - ph, [q[0] for q in L], [q[1] for q in L])); n = 96; V = []; F = []; R = []
        for i in range(n):
            ph = 2 * math.pi * i / n; zt, zb = f(a, ph), f(b, ph); zb = min(zb, zt - .6); j_ = .25 * math.sin(ph * 9 + h * 5)
            for w, k in ((0, -.8), (0, h * .7), (.07, h), (.3, h + .15 + j_ * .4), (.7, h + .15 - j_ * .4), (.93, h), (1, h * .7), (1, -.8)): V.append(tuple(at3(*pt(ph, zb + (zt - zb) * w + j_ * (k > 0), k))))
            for w, q in ((.06, 0), (.94, 1)): R.append((q, Vector(at3(*pt(ph, zb + (zt - zb) * w + j_, h + .05)))))
        for i in range(n): F += [(i * 8 + j, i * 8 + (j + 1) % 8, ((i + 1) % n) * 8 + (j + 1) % 8, ((i + 1) % n) * 8 + j) for j in range(8)]
        out = [fix_(_mesh('wr', V, F, m))]
        for q in (0, 1): P_ = [c for k, c in R if k == q]; out += [o_ for o_ in [strk(P_ + [P_[0]], .3, me)] if o_]
        return out
    for tp, bt, h in (([(1107, 477), (1140, 492), (1166, 494), (1196, 486), (1240, 476), (1284, 460)], [(1108, 511), (1135, 524), (1166, 528), (1205, 520), (1240, 508), (1287, 478)], 1.4), ([(1145, 588), (1165, 600), (1185, 605), (1216, 600), (1256, 576), (1300, 562)], [(1156, 621), (1180, 634), (1206, 636), (1232, 620), (1252, 600), (1275, 582), (1302, 566)], 1.1), ([(1141, 565), (1194, 575), (1240, 545), (1262, 520), (1301, 492)], [(1145, 585), (1200, 585), (1238, 556), (1268, 542), (1304, 524)], 1.5), ([(1144, 588), (1170, 592), (1196, 590), (1236, 562), (1264, 547), (1304, 526)], [(1150, 598), (1168, 603), (1196, 608), (1222, 600), (1262, 575), (1307, 556)], 2.0), ([(1117, 546), (1134, 552), (1166, 559), (1194, 555), (1214, 538), (1236, 512), (1262, 482), (1287, 457)], [(1141, 580), (1164, 591), (1194, 592), (1216, 580), (1240, 552), (1266, 520), (1300, 488)], 2.5)): p += wrap(tp, bt, h, W_L, H)
'''+t[j:]
r("lnC(T, WN + WN[:1], s, D, .7, .02, 3)","lnC(T, [((a - 1222) * 1.05 + 1222, (b - 434) * 1.05 + 434) for a, b in WN + WN[:1]], s, S, .9, .0, 3)")
r("lnC(T, [(1186, 430), (1176, 455), (1184, 480)], s, K, .16, .03, 3), lnC(T, [(1160, 440), (1150, 470)], s, K, .14, .03, 3), lnC(T, [(1170, 645), (1200, 650), (1215, 660)], s, K, .14, .03, 3)","*[lnC(Tq, [(a + R0.uniform(-1.5, 1.5), b + R0.uniform(-1.5, 1.5)) for a, b in cmo(L_, 4)], s, K, .13, .02, 2) for Tq, L_ in ((T, [(1186, 430), (1176, 455), (1184, 480)]), (T, [(1160, 440), (1150, 470)]), (T, [(1210, 340), (1200, 365), (1206, 385)]), (Tl, [(1170, 648), (1200, 650), (1215, 662)]), (Tl, [(1185, 640), (1192, 660)]), (Tl, [(1235, 640), (1250, 625)]), (Tl, [(1130, 530), (1150, 545), (1180, 548)]))]")
r("W, H = M['stl'], M['drk'], M['blk'], M['edg'], M['dk'], M['lth'], M['lthe']","W_L, H = M['stl'], M['drk'], M['blk'], M['edg'], M['dk'], M['lth'], M['lthe']")
# veins
r("T = tree(joincopy([O['Shroud'], O['Rail'], O['Frame']])); V, p","k_ = join('tmp_v', list(VS)); T = tree(k_); dele(k_); V, p")
r("[(388, 300), (406, 300), (420, 291), (432, 288)","[(383, 304), (396, 303), (408, 300), (420, 292), (432, 288)"); r("[(388, 336), (405, 338)","[(383, 334), (396, 335), (408, 339)")
r("SUB = [(","SUB = [([(383, 318), (400, 318), (416, 312), (428, 296)], .8), ([(383, 344), (400, 346), (416, 349), (440, 350)], .9), ([(383, 364), (400, 363), (416, 361)], .7), (")
rng("            Q = [(a + R0.uniform(-.8, .8)","        for a, b in (((438, 288)","            addp(p, tube(T, L_, s, V, r * 1.05, r * (.9 if r > .95 else .35)), tube(T, [(a, b + r * 1.6) for a, b in L_], s, M['ven2'], r * .8, r * .4, .1, 6, 5))\n")
rng("q = lnC(T, [a, ((a[0] + b[0]) / 2","    return J('Veins'","PL.append(tube(T, [(a[0] * 1.3 - b[0] * .3, a[1] * 1.3 - b[1] * .3), a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b, (b[0] * 1.3 - a[0] * .3, b[1] * 1.3 - a[1] * .3)], s, M['hot2'], 1.55, 1.55, .55, 8, 1.5))\n        PL.append(tube(T, [(392, 364), (402, 363), (414, 361)], s, M['hot2'], .8, .8, .7, 8, 2))\n")
r("return J('Veins', [q for q in p if q])","PL[:] = [q for q in PL if q]; return J('Veins', [q for q in p if q])")
r("addp(p, lnC(T, L_, s","addp(p, lnC(T, L_, s") if 0 else None
r("PL = []; GC = []","PL = []; GC = []") ; r("PL.clear(); GC.clear()","PL.clear(); GC.clear(); VS.clear(); M['gls'] = simple('bmy_gls', '#bdb7b4', rough=.08)")
r("energy('hot', '#ff1a2c', 1.6)","energy('hot', '#ff0a18', 1.0); energy('hot2', '#e80818', .9)")
r("('edg', '#b9b4ab', '#9f9a92'","('shl', '#75726d', '#676460', dict(metal=.6, rough=.42, wear='#d2cec6', edge=1.4, patch=.8)), ('shl2', '#5e5b57', '#524f4b', dict(metal=.55, rough=.45, wear='#b9b5ad')), ('edg', '#8f8a82', '#7b766f'")
r("('cyl', '#5b5956', '#4e4c49'","('cyl', '#6a6764', '#5c5a57'"); r("('ven', '#6a0a16', '#520610', dict(metal=.15, rough=.22, wear='#c0303f'","('ven', '#7c0614', '#5a040d', dict(metal=.0, rough=.18, wear='#c81c30'")
r("if n in ('Veins', 'Crown')","if n in ('Veins',)"); r("_nrm0(o, 28) if n in (","_nrm0(o, 28) if n in ('Crown', ")
compile(t,'x','exec'); open('bmy_parts.py','w',encoding='utf8').write(t)
