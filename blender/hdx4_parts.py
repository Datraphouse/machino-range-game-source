# HOME DEFENDER v4 parts (exec'd by build_hdx.py). Traced on the original 3/4 photo through its solved camera (refcam/hdx_vp.py + photo_kit.py):
# every number below in photo px is projected onto its real plane. Bore z = 0, muzzle x = 515 mm. Section toolkit + sec_kit (never-quick-template-guns).
# Ref parts: flared muzzle, winged front sight on a truss, barrel band to the mag tube, knurled domed cap; perforated round heat shield with
# notched skirts, bolts and a top window; ribbed pump with steel collar and twin action bars; receiver tube with rail, open port + bolt,
# stamped flank, selector, safety, screws; ear-type rear sight; side sling bracket; squared guard; stippled grip; dark wood stock + gear badge.
# Moving: Forend (pump), Trigger, Safety, Ejector (bolt), Shell (hidden).
_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
def osec(vt, vb, w, n=12, e=2.5):                                       # superellipse half section, top -> bottom
    c, h = (vt + vb) / 2, (vb - vt) / 2; o = []
    for k in range(n + 1):
        a = math.pi * k / n; s_, c_ = math.sin(a), math.cos(a); o.append((max(.4, w * abs(s_) ** (2 / e)), c - h * math.copysign(abs(c_) ** (2 / e), c_)))
    return o
def radial(o, u, r, a, s, y0=10, y1=40, v=None, n=14):                   # round hole through a bore tube at angle a above the horizon
    c = cyl('rh', P(u, BV_ if v is None else v), r, *yb(s, y0, y1), 'Y', n); cut(o, rotX(c, s * a, Z(BV_ if v is None else v)))
def rbolt(u, r0, a, s, r, m, v=None):                                    # screw head sitting on a tube
    zc = Z(BV_ if v is None else v); return [rotX(q, s * a, zc) for q in (yc(u, BV_ if v is None else v, r, s, r0 - 1, r0 + .8, m, 16), yc(u, BV_ if v is None else v, r * .45, s, r0 - 1, r0 + 1.0, M['blk'], 6))]


exec(open(os.path.join(_d, 'refcam', 'hdx_vp.py'), encoding='utf8').read()); BV_ = PY0
exec(open(os.path.join(_d, 'photo_kit.py'), encoding='utf8').read())
MZ = -32.2; MV = uv(0, MZ)[1]; RB_, RM, RS, RT = 11.3, 8.8, 18.0, 18.6                # bore, mag tube, shield, receiver tube radii (from the photo)
def xs_(px, py, y=0.0): return UX(px, py, y)

def build_barrel():
    S, S2, D, B, N2, N3, E, O_ = M['bst'], M['shd'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg'], M['ol']; p = []; u0 = uv(515, 0)[0]
    p.append(xtube('br', [(u0, 8.4), (u0 - 3, 8.8), (u0 - 3, 10.9), (u0 - 1.4, 11.4), (xs_(1200, 140), 11.3), (xs_(1200, 140), 0), (u0 + 110, 0), (u0 + 110, 8.4), (u0, 8.4)], 0, BV_, S, 56)); p.append(xtube('bi', [(u0 + 2, 8.5), (u0 + 2, 7.9), (u0 + 100, 7.9), (u0 + 100, 0), (u0 + 112, 0), (u0 + 112, 8.5), (u0 + 2, 8.5)], 0, BV_, B, 40))
    # front sight: one truss sitting on the barrel, flat plate, two rounded wings, hanging post
    f = bp(RP([(80, 146), (96, 122), (118, 96), (232, 98), (266, 141)], 7.0), 7.0, .9, D, 0); pcut(f, RP([(114, 126), (139, 99), (200, 99), (214, 125)], 7.0)); p.append(f)
    pl = RP([(127, 88), (229, 87), (234, 97), (124, 98)], 9.0); p.append(bp(pl, 9.2, .8, N2, 0))
    WG = [(137, 89), (138, 74), (147, 63), (163, 55), (182, 51), (203, 52), (212, 60), (222, 84), (222, 90)]
    c = R_(178, 100, 3); p += [bp([(c[0] - 9, c[1] - 3), (c[0] + 9, c[1] - 3), (c[0] + 9, c[1] + 6), (c[0] - 9, c[1] + 6)], 4.4, .6, D, 0), bp([(c[0] - 5, c[1] + 4), (c[0] + 5, c[1] + 4), (c[0] + 5, c[1] + 12), (c[0] - 5, c[1] + 12)], 3.0, .5, N3, 0), bp([(c[0] - 1.6, pl[0][1] - 11), (c[0] + 1.6, pl[0][1] - 11), (c[0] + 2.4, pl[0][1] + 3), (c[0] - 2.4, pl[0][1] + 3)], 1.0, .3, N3, 0)]
    for s in (1, -1):
        w = RP(WG, 9.0); p += [bp(cr2(w[:-1], 4), 1.3, .5, D, s * 8.2), gl(cr2(w[1:-2], 4), s, 9.52, .3, E)]
        q = RP([(90, 141), (252, 136)], 7); p += hexs(*q[0], s, 7.0, 1.4) + hexs(*q[1], s, 7.0, 1.4) + [gl(RP([(84, 143), (262, 139)], 7), s, 7.05, .3, E)]
    # block tying barrel to magazine tube + its ring
    a, b = R_(273, 220, 6.5)[0], R_(341, 220, 6.5)[0]; p.append(bp([(a, BV_ + 16), (b, BV_ + 16), (b + 1, MV - 12), (a, MV - 12)], 6.5, 1.1, D, 0))
    ra, rb = xs_(283, 290), xs_(354, 285); p.append(xtube('bm', [(ra, 8.6), (ra, 10.0), (ra + 2, 10.7), (rb - 2, 10.7), (rb, 10.0), (rb, 8.6)], 0, MV, D, 48))
    # magazine tube + domed cap with deep flutes
    p.append(xtube('mt', [(xs_(225, 290), 0), (xs_(225, 290), RM), (xs_(1215, 240), RM), (xs_(1215, 240), 0)], 0, MV, S, 48))
    c0, c1, c2_ = xs_(172, 287), xs_(228, 290), xs_(282, 290); L = c1 - c0
    p.append(xtube('mc', [(c0, 0)] + [(c0 + L * (1 - math.cos(a)), 10.6 * math.sin(a) ** .92) for a in [k * math.pi / 26 for k in range(2, 13)]] + [(c1, 10.6), (c2_, 10.6), (c2_, 0)], 0, MV, D, 52)); p.append(xtube('mh', [(c0 - .4, 0), (c0 - .4, 1.7), (c0 + 2, 1.7), (c0 + 2, 0)], 0, MV, B, 18))
    for k in range(22): o = gbox('kn', X(c2_ - 1.5), X(c1 + 3), -.95, .95, 10.2, 11.4); o.data.transform(Matrix.Translation((0, 0, Z(MV))) @ Matrix.Rotation(k * 2 * math.pi / 22, 4, 'X')); p.append(mat(bevel(o, .35, 1), N2))
    # heat shield: arched roof, straight skirts, pocketed lower edge, raked rounded front corners, open top window
    s0, s1 = xs_(455, 172, RS), xs_(1132, 95); n = 22; r_, t_ = RS, 1.5; bz = -12.6
    prof = [(math.cos(k * math.pi / n) * r_, math.sin(k * math.pi / n) * r_) for k in range(n + 1)]; ip = [(math.cos(k * math.pi / n) * (r_ - t_), math.sin(k * math.pi / n) * (r_ - t_)) for k in range(n + 1)][::-1]
    ring_ = [(r_, bz)] + prof + [(-r_, bz), (-(r_ - t_), bz)] + ip + [(r_ - t_, bz)]
    bm = bmesh.new(); A = [bm.verts.new((X(s0), y, z)) for y, z in ring_]; C = [bm.verts.new((X(s1), y, z)) for y, z in ring_]
    for k in range(len(ring_)): j = (k + 1) % len(ring_); bm.faces.new((A[k], A[j], C[j], C[k]))
    N_ = len(ring_); [bm.faces.new((V_[k], V_[k + 1], V_[N_ - 2 - k], V_[N_ - 1 - k])) for V_ in (A, C) for k in range(N_ // 2 - 1)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); h = mk('hs', bm); mat(h, S2)
    fc = RP([(455, 172), (459, 196), (470, 213), (492, 225)], RS); pcut(h, [(s0 - 30, fc[1][1] - 6)] + [(s0 - .5, fc[1][1] - 6)] + fc[1:] + [(fc[-1][0], fc[-1][1] + 30), (s0 - 30, fc[-1][1] + 30)])
    WN = RP([(872, 160), (856, 118), (848, 100)], RS * .9); w0, w1 = Rc(872, 158, RS)[0], Rc(985, 154, RS)[0]; wz = R_(930, 158, RS)[1]
    cut(h, gbox('hw', X(w1), X(w0), -11, 40, Z(wz), 40)); cut(h, gbox('hw', X(w1 - 3), X(w0 - 10), -11, 13, 10, 40)); p.append(gl([(w0 + 1, wz + .6), (w1 - 1, wz + .6)], 1, RS + .02, .3, E))
    PK = [((494, 193), (640, 189), 26), ((701, 187), (829, 181), 26), ((899, 184), (961, 182), 14), ((1012, 175), (1116, 171), 24)]
    for s in (1, -1):
        for hx, hy in [(488, 132), (561, 129), (628, 129), (697, 128), (760, 126), (826, 126), (1007, 122), (1057, 120), (1106, 120), (536, 171), (605, 169), (673, 167), (737, 164), (799, 162), (1041, 154), (1090, 153)]:
            u, a_, y_ = Rc(hx, hy, RS); radial(h, u, 3.5, a_, s, 9, 26, n=18)
        for hx, hy in [(500, 103), (577, 102), (643, 101), (707, 100), (765, 100), (1015, 98), (1066, 98)]:
            if s > 0: radial(h, Rc(hx, hy, RS)[0], 3.5, math.pi / 2, 1, 9, 26, n=18)
        for (ax_, ay), (bx_, by), d in PK:
            q0, q1 = R_(ax_, ay, RS), R_(bx_, by, RS); vb = uv(0, bz)[1] + 2; P_ = rr(q0[0], (q0[1] + q1[1]) / 2, q1[0], vb + 8, 5, 3); P_ = [(a_, min(b_, vb)) for a_, b_ in P_]
            sidecut(h, P_, RS - 1.15, s); p.append(gl([(q0[0] + 1, vb - 3), (q0[0] + 1, (q0[1] + q1[1]) / 2 + 4), (q0[0] + 5, (q0[1] + q1[1]) / 2), (q1[0] - 5, (q0[1] + q1[1]) / 2), (q1[0] - 1, (q0[1] + q1[1]) / 2 + 4), (q1[0] - 1, vb - 3)], s, RS + .02, .28, E))
        for q in (R_(911, 195, RS), R_(950, 193, RS)): p += hexs(*q, s, RS - .9, 1.7)
        p.append(gl([(fc[-1][0] + 4, uv(0, bz)[1] - .6), (s1 - 2, uv(0, bz)[1] - .6)], s, RS + .02, .3, E))
    p.append(h)
    # liner under the window with its raised lip
    p += [xtube('hl', [(w0 - 14, 10.9), (w0 - 14, 13.2), (w1 + 6, 13.2), (w1 + 6, 10.9)], 0, BV_, M['gy3'], 48), bp([(w0 - 4, BV_ - 22), (w0 + 8, BV_ - 30), (w1 - 12, BV_ - 30), (w1 - 6, BV_ - 22)], 5.0, .8, M['shd'], 0)]
    p.append(xtube('se', [(s1 - 1, 15), (s1 - 1, RS + .5), (s1 + 4, RS + .9), (s1 + 8, RS + .5), (s1 + 8, 15)], 0, BV_, O_, 56))
    return J('Barrel', [o for o in p if o])

def build_forend():
    O_, D, B, N2, N3, E = M['ol'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg']; p = []
    zt, zc, zb = -12.6, -30.0, -58.2; u0, u1 = xs_(628, 290, 21), xs_(1108, 262, 22)
    def lo(d, g=0): return [(22.2 + d, zc - 1.0), (22.2 + d, -41)] + [(4 + (18.2 + d) * math.cos(a), -41 - (17.2 + d) * math.sin(a)) for a in [k * math.pi / 14 for k in range(1, 8)]]
    def sc(k=1.0, d=0): q = [(15.0, zt), (16.4, zt - 1.2), (20.6, zc + 1.4), (22.2, zc)] + lo(d); return [(max(.4, w * k), uv(0, -36 + (z + 36) * (k if k < 1 else 1))[1]) for w, z in q]
    b = sta([(u0, sc(.95)), (u0 + 3, sc()), (u1 - 14, sc()), (u1 - 5, sc(.97)), (u1, sc(.9))], O_, 0); xcut(b, MV, RM + .3, u0 - 9, u1 + 9, 0, 40); xcut(b, MV, 14.6, u0 - 9, u0 + 10, 0, 40); p.append(b); p.append(sta([(u0 - 1.6, sc(.9)), (u0 + 1, sc(.95))], B, 0)); xcut(p[-1], MV, RM + .3, u0 - 9, u0 + 9, 0, 40)
    RX = [xs_(px, 284 - (px - 640) * .0703 + 6, 22.2) for px in (722, 742, 762, 782, 800, 819, 838, 856, 874, 891, 908, 925, 942, 958, 974, 989, 1004, 1019, 1033, 1047, 1061)]
    for u, un in zip(RX, RX[1:]):                                        # broad ribs, narrow grooves, only below the crease, as in the photo
        w_ = (un - u) * .66; q = [(w, uv(0, z)[1]) for w, z in lo(-.4)]; r_ = [(w, uv(0, z)[1]) for w, z in lo(1.7)]; q[0] = (q[0][0], q[0][1] + 2); r_[0] = (r_[0][0], r_[0][1] + 3); p.append(sta([(u, q), (u + 2.2, r_), (u + w_ - 1.6, r_), (u + w_, q)], O_, 0))
    for s in (1, -1):
        p += [gl([(u0 + 4, uv(0, zc)[1]), (u1 - 8, uv(0, zc)[1])], s, 22.25, .4, E), gl([(u0 + 4, uv(0, zt - 1.2)[1]), (u1 - 8, uv(0, zt - 1.2)[1])], s, 16.45, .3, E)]
        a, b_ = xs_(1090, 208, 10), xs_(1222, 206, 10); p.append(bp([(a - 30, uv(0, -13.4)[1]), (b_ + 14, uv(0, -13.4)[1]), (b_ + 14, uv(0, -20.5)[1]), (a - 30, uv(0, -20.5)[1])], 1.8, .5, N3, s * 9.5))
        c = R_(621, 283, 14); p.append(bp([(c[0] - 3, c[1] - 26), (c[0] + 1, c[1] - 26), (c[0] + 3, c[1] + 26), (c[0] - 1, c[1] + 26)], 1.1, .4, N2, s * 14.8))
    # black collar stack in front of the pump + lower lip
    k0, k1 = xs_(520, 275), xs_(630, 285); L = k1 - k0
    p.append(xtube('fc', [(k0, RM - .1), (k0, 11.2), (k0 + .16 * L, 12.8), (k0 + .3 * L, 12.8), (k0 + .34 * L, 11.6), (k0 + .42 * L, 11.6), (k0 + .46 * L, 14.2), (k0 + .66 * L, 14.6), (k0 + .7 * L, 13.2), (k0 + .78 * L, 13.2), (k0 + .82 * L, 15.4), (k1 + 6, 15.4), (k1 + 6, RM - .1)], 0, MV, B, 48))
    for f_, r_ in ((.2, 13.2), (.52, 14.8), (.6, 14.95)): p.append(xtube('fr', [(k0 + f_ * L, 11), (k0 + f_ * L, r_), (k0 + f_ * L + 2.4, r_), (k0 + f_ * L + 2.4, 11)], 0, MV, D, 48))
    lip = [(w, v) for w, v in [(3, uv(0, -47)[1]), (13, uv(0, -47)[1]), (16, uv(0, -51)[1]), (12, uv(0, -57)[1]), (4, uv(0, -59)[1])]]; p.append(sta([(xs_(590, 335), [(w * .7, v - 8) for w, v in lip]), (xs_(608, 345), [(w * .95, v - 3) for w, v in lip]), (u0 + 6, [(w, v - 2) for w, v in lip])], D, 0))
    return J('Forend', [o for o in p if o])

def build_receiver():
    O_, OD, D, B, N, N2, N3, E, W, S = M['ol'], M['od'], M['dk'], M['blk'], M['gy'], M['gy2'], M['gy3'], M['edg'], M['wh'], M['bst']; p = []; F = 16.6
    t0, t1 = xs_(1134, 95), xs_(1572, 95); t = xtube('rt', [(t0, 0), (t0, RT), (t1, RT), (t1, 0)], 0, BV_, O_, 56)
    po = RP([(1236, 131), (1392, 128), (1394, 180), (1236, 187)], F); port = [(po[0][0], po[0][1]), (po[1][0], po[1][1]), (po[2][0], po[2][1]), (po[3][0], po[3][1])]
    # the tube is open below the front hood: photo shows black space between hood and magazine tube
    pcut(t, RP([(1128, 172), (1222, 170), (1222, 215), (1128, 215)], 0)); sidecut(t, port, 5.5, 1); p.append(t); p.append(xtube('ri', [(t0 + 2, 0), (t0 + 2, 15), (t1 - 4, 15), (t1 - 4, 0)], 0, BV_, B, 32) if False else None)
    OL = RP([(1206, 184), (1590, 168), (1584, 204), (1566, 212), (1556, 244), (1400, 257), (1386, 249), (1262, 259), (1252, 270), (1244, 291), (1206, 296)], F); b = bp(cr2(OL, 1) if False else OL, F, 1.6, O_, 0); sidecut(b, port, 5.5, 1)
    st = RP([(1206, 206), (1361, 200), (1400, 247), (1386, 249), (1262, 259), (1252, 270), (1244, 291), (1206, 296)], F + .8)
    for s in (1, -1):
        sidecut(b, RP([(1272, 226), (1336, 224), (1336, 248), (1272, 250)], F + .8), F - 2.4, s); sidecut(b, RP([(1430, 220), (1506, 217), (1506, 233), (1430, 237)], F), F - 1.6, s)
    p.append(b)
    for s in (1, -1):                                                  # raised front panel with the diagonal step
        q = bp(st, 1.0, .45, O_, s * (F + .1)); sidecut(q, RP([(1272, 226), (1336, 224), (1336, 248), (1272, 250)], F + .8), F - 2.4, s); p += [q, gl(st[:3], s, F + 1.12, .32, E)]
        bt = RP([(1274, 228), (1302, 227), (1302, 247), (1274, 248)], F + .8); p += [bp(bt, 1.7, .5, N2, s * (F - .8)), gl(RP([(1306, 246), (1334, 245)], F), s, F - 2.2, .4, E)]
        p += [gl(RP([(1432, 235), (1504, 231)], F), s, F - 1.5, .4, W), gl(cl(RP([(1430, 220), (1506, 217), (1506, 233), (1430, 237)], F)), s, F + .05, .28, E)]
        for a in ((1240, 249), (1409, 227), (1467, 195), (1487, 211), (1548, 236), (1222, 284)): y_ = F + (1.1 if a[0] < 1390 else 0); p += hexs(*R_(*a, y_), s, y_, 2.3 if a[0] != 1467 else 1.6)
        p += [tfit('S/N H-CA 01436', (1240, 195), (1334, 191), F, s, W, 14), tfit('CAL. 12GA UTIL', (1240, 214), (1333, 209), F + 1.1, s, W, 14), tfit('ARMORY SERVICE', (1484, 193), (1569, 188), F, s, W, 11), tfit('UT-MOB-1', (1504, 208), (1550, 205), F, s, W, 11), tfit('SAFE-MODE', (1427, 218), (1468, 215), F, s, W, 8), tfit('UTIL-CG MODEL 7 / 136A', (1207, 115), (1371, 111), RT, s, W, 17, r=RT)]
    # port internals
    p += [bx(port[0][0] + 1, port[1][0] - 1, 4.5, 6.5, port[1][1], port[3][1], B, .3)] + [bx(port[0][0] + 2, port[0][0] + 44, 5, 11, port[0][1] + 5 + 9 * k, port[0][1] + 9.5 + 9 * k, N3, .5) for k in range(4)]
    # front upright plate and magazine-tube foot with knurled nut
    a = RP([(1210, 133), (1234, 131), (1234, 198), (1210, 202)], F + 1.2); p += [bp(a, 3.0, .7, OD, s * (RT - 1.2)) for s in (1, -1)]
    ft = RP([(1172, 260), (1212, 256), (1212, 290), (1196, 285), (1174, 285)], 9); p.append(bp(ft, 9.0, 1.6, OD, 0))
    n0, n1 = xs_(1148, 240), xs_(1205, 240); p.append(xtube('nk', [(n0, 8.6), (n0, 9.6), (n0 + 2, 10.2), (n1, 10.2), (n1, 8.6)], 0, MV, D, 40))
    for k in range(9): f_ = n0 + 5 + (n1 - n0 - 8) * k / 8; p.append(xtube('nr', [(f_, 10), (f_ + 1, 10.8), (f_ + 3, 10.8), (f_ + 4, 10)], 0, MV, N3, 32))
    p.append(xtube('nb', [(n1 - 2, 0), (n1 - 2, 9.8), (n1 + 60, 9.8), (n1 + 60, 0)], 0, MV, D, 32)); p.append(bp([(n1 - 2, uv(0, -8)[1]), (n1 + 40, uv(0, -8)[1]), (n1 + 40, uv(0, -24)[1]), (n1 - 2, uv(0, -24)[1])], 13.0, 1.0, B, 0))
    # rail
    ra, rb = R_(1190, 97, 8)[0], R_(1388, 96, 8)[0]; zt = 26.0; r = bp([(ra - 4, uv(0, zt)[1]), (rb, uv(0, zt)[1]), (rb + 4, uv(0, 23)[1]), (rb + 4, uv(0, 15)[1]), (ra + 2, uv(0, 15)[1]), (ra + 1, uv(0, 23)[1])], 8.6, 1.0, D, 0); L = rb - ra + 4
    for q in range(13): c = ra - 4 + L * (q + .5) / 13; pcut(r, [(c - 4, uv(0, zt + 4)[1]), (c + 4, uv(0, zt + 4)[1]), (c + 4, uv(0, zt - 3.2)[1]), (c - 4, uv(0, zt - 3.2)[1])])
    p.append(r)
    for s in (1, -1): p += [gl([(ra, uv(0, 22)[1]), (rb, uv(0, 22)[1])], s, 8.65, .3, E)] + [h_ for f_ in (.08, .5, .92) for h_ in hexs(ra + L * f_, uv(0, 19.4)[1], s, 8.6, 1.5)]
    # tube rings + rear flange that runs into the stock collar
    for px, d in ((1410, .35), (1434, .5)): u = xs_(px, 92); p.append(xtube('rg', [(u, RT - 1), (u, RT + d), (u + 3, RT + d), (u + 3, RT - 1)], 0, BV_, OD, 56))
    p.append(xtube('rc', [(t1 - 34, RT - .5), (t1 - 32, RT + 2.2), (t1 + 6, RT + 2.8), (t1 + 10, RT + 1.8), (t1 + 10, 8)], 0, BV_, D, 56))
    for s in (1, -1):                                                  # swept side bracket
        y_ = RT + 2.0; br = bp(cr2(RP([(1464, 168), (1470, 158), (1560, 150), (1578, 143), (1583, 127), (1612, 126), (1613, 163), (1602, 175), (1476, 182), (1465, 177)], y_), 3), 1.5, .5, N2, s * y_); pcut(br, RP([(1509, 162), (1590, 156), (1603, 158), (1598, 169), (1509, 175)], y_), *yb(s, y_ - 4, y_ + 4)); p.append(br); p += hexs(*R_(1484, 166, y_), s, y_ + 1.5, 2.8)
        sd = RP([(1509, 162), (1590, 156), (1603, 158), (1598, 169), (1509, 175)], y_); p.append(plt(sd, s, y_ - 1.0, B, .4)); p.append(bp(RP([(1470, 160), (1500, 158), (1500, 178), (1470, 180)], y_), 3.0, .6, D, s * (y_ - 3)))
    # squared trigger guard
    y_ = 5.5; g = bp(cr2(RP([(1390, 250)], -y_) + RP([(1500, 243), (1498, 306), (1484, 309), (1424, 315)], y_) + RP([(1398, 308), (1390, 298)], -y_), 2), y_, 1.1, OD, 0); pcut(g, RP([(1416, 252), (1490, 247), (1489, 297), (1417, 303)], y_)); p.append(g)
    return J('Receiver', [o for o in p if o])

def build_sights():
    D, B, N2, N3, E = M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg']; Y_ = 9.0; e_ = [(1430, 104), (1434, 92), (1442, 85), (1470, 80), (1478, 68), (1486, 58), (1497, 54), (1507, 59), (1514, 72), (1520, 84), (1520, 104)]
    a, b = R_(1430, 104, Y_), R_(1520, 104, Y_); p = [bp([(a[0] - 8, uv(0, 21.5)[1]), (b[0], uv(0, 21.5)[1]), (b[0], uv(0, 15)[1]), (a[0] - 8, uv(0, 15)[1])], Y_ - .4, .9, D, 0)]
    for s in (1, -1):
        q = RP(e_, Y_); o = bp([q[0]] + cr2(q[1:-1], 3) + [q[-1]], 1.2, .4, D, s * (Y_ - 1)); h = R_(1497, 72, Y_); pcut(o, circ(h[0], h[1], 5, 16), *yb(s, 4, 14)); p += [o, gl(cr2(q[1:-1], 3), s, Y_ + .22, .3, E)]
        for v_ in ((1444, 97), (1510, 95)): p += hexs(*R_(*v_, Y_), s, Y_ + .2, 1.9)
    c = R_(1497, 72, 0); p += [xtube('ap', [(c[0] - 4, 1.7), (c[0] - 4, 4.6), (c[0] + 4, 4.6), (c[0] + 4, 1.7), (c[0] - 4, 1.7)], 0, uv(0, 28)[1], N3, 28), bp([(c[0] - 4, uv(0, 24.2)[1]), (c[0] + 4, uv(0, 24.2)[1]), (c[0] + 5, uv(0, 20)[1]), (c[0] - 5, uv(0, 20)[1])], 4.4, .6, N2, 0)]
    return J('Sights', [o for o in p if o])

def build_grip():
    R, B, N3, E, O_ = M['rub'], M['blk'], M['gy3'], M['edg'], M['ol']; p = []
    FR = RP([(1482, 238), (1481, 300), (1483, 330), (1497, 355), (1505, 380), (1513, 405), (1516, 432), (1524, 448)], -4); BK = RP([(1545, 236), (1560, 280), (1580, 326), (1601, 372), (1622, 420)], 6)
    def ip(L_, v):
        for (a, b), (c, d) in zip(L_, L_[1:]):
            if b <= v <= d: return a + (c - a) * (v - b) / (d - b)
        (a, b), (c, d) = (L_[0], L_[1]) if v < L_[0][1] else (L_[-2], L_[-1]); return a + (c - a) * (v - b) / (d - b)
    v0, v1 = uv(0, -40)[1], uv(0, -138)[1]; bm = bmesh.new(); Rg = []; K = 13; W_ = [13, 13, 13.6, 14.2, 13.8, 13.6, 14, 14.4, 14.6, 14.8, 15.2, 15.4, 14.4]
    for k in range(K): v = v0 + (v1 - v0) * k / (K - 1); a, b, w = ip(FR, v), ip(BK, v), W_[k]; Rg.append([bm.verts.new((X((a + b) / 2 + (b - a) / 2 * math.copysign(abs(math.cos(q)) ** .8, math.cos(q))), w * math.copysign(abs(math.sin(q)) ** .8, math.sin(q)), Z(v + (0 if k < K - 2 else -9 * math.cos(q) * (k - K + 3) / 2)))) for q in [2 * math.pi * j / 28 for j in range(28)]])
    for A, C in zip(Rg, Rg[1:]):
        for k in range(28): bm.faces.new((A[k], A[(k + 1) % 28], C[(k + 1) % 28], C[k]))
    bm.faces.new(Rg[0]); bm.faces.new(Rg[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); g = mat(mk('gp', bm), R)
    PN = RP([(1546, 278), (1558, 284), (1613, 408), (1584, 420), (1532, 320)], 13.0)
    for s in (1, -1):
        sidecut(g, PN, 12.4, s); us, vs = [a for a, _ in PN], [b for _, b in PN]; j = 0; v = min(vs) + 4
        while v < max(vs) - 3:
            u = min(us) + (j % 2) * 3.4
            while u < max(us):
                if inpoly([((a - sum(us) / 5) * .84 + sum(us) / 5, (b - sum(vs) / 5) * .9 + sum(vs) / 5) for a, b in PN], u, v): p.append(yc(u, v, .85, s, 10.6, 13.0, R, 4))
                u += 6.8
            v += 5.4; j += 1
    p += [g, bp(RP([(1478, 246), (1556, 240), (1562, 256), (1484, 262)], 12), 12.6, 1.4, O_, 0)]
    return J('Grip', [o for o in p if o])

def build_stock():
    W, W2, B, N3, E, D = M['wd'], M['wd2'], M['blk'], M['gy3'], M['edg'], M['dk']; p = []
    TP = RP([(1545, 90), (1580, 90), (1605, 96), (1628, 109), (1649, 125), (1662, 113), (1680, 103), (1702, 100), (1825, 99), (1864, 99), (1900, 99)], 0); BT = RP([(1570, 209), (1592, 212), (1660, 239), (1755, 281), (1812, 303), (1832, 306), (1870, 312)], 5)
    def ip(L_, u):
        for (a, b), (c, d) in zip(L_, L_[1:]):
            if a <= u <= c: return b + (d - b) * (u - a) / (c - a)
        return L_[0][1] if u < L_[0][0] else L_[-1][1]
    ue = max(TP[-1][0], BT[-1][0]) - 6; u0 = BT[0][0]; US = sorted(set([u0 + (ue - u0) * k / 26 for k in range(27)] + [q[0] for q in TP[2:8]]))
    US = [u for u in US if u0 <= u <= ue]
    def wd(u): f_ = (u - u0) / (ue - u0); return 15.5 - 2.0 * math.sin(min(1, f_ * 2.4) * math.pi) + 5.0 * max(0, f_ - .3)
    ST = [(u, ip(TP, u), ip(BT, u), wd(u)) for u in US]
    o = sta([(u, osec(a, b, w, 14, 2.7)) for u, a, b, w in ST], W, 0)
    RE = RP([(1826, 98), (1850, 107), (1862, 125), (1869, 180), (1867, 255), (1858, 298), (1838, 307)], 13); pcut(o, [(RE[0][0], RE[0][1] - 30)] + RE + [(RE[-1][0], RE[-1][1] + 40), (ue + 60, RE[-1][1] + 40), (ue + 60, RE[0][1] - 30)]); p.append(o)
    def hw(u, v):
        for (a, *A), (b, *C) in zip(ST, ST[1:]):
            if a <= u <= b: t = (u - a) / (b - a); return sk(osec(*[i + (j - i) * t for i, j in zip(A, C)], 14, 2.7), v)
        return 17
    def drape(o_, s, d=.35):
        bm = bmesh.new(); bm.from_mesh(o_.data); zs = [q.co.z for q in bm.verts]; k = min(zs)
        while k < max(zs): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, k), plane_no=(0, 0, 1)); k += 1.6
        ym = (min(abs(q.co.y) for q in bm.verts) + max(abs(q.co.y) for q in bm.verts)) / 2
        for q in bm.verts: q.co.y = s * (hw(PX0 - q.co.x / MMPX, PY0 - q.co.z / MMPX) + (d if abs(q.co.y) > ym else -.5))
        bm.to_mesh(o_.data); bm.free(); return o_
    for s in (1, -1):
        random.seed(31); uE = R_(1836, 180, 17)[0]
        for k in range(46):                                            # weathered grain
            f_ = random.uniform(.08, .92); a = random.uniform(u0 + 60, uE - 40); L = random.uniform(40, 130); q = []
            for i in range(8):
                u = min(a + L * i / 7, uE); v = ip(TP, u) + (ip(BT, u) - ip(TP, u)) * (f_ + .008 * math.sin(i * 1.7 + k)); q.append(V3(u, v, s * (hw(u, v) + .02)))
            p.append(strk(q, random.uniform(.16, .38), W2 if k % 5 < 3 else M['wd3']))
        T = lambda pts, m=M['wh']: drape(plt(RP(pts, 17), s, 30, m, .1), s)
        c_ = (1819, 196)
        def pt(r_, a): return (c_[0] + r_ * .92 * math.cos(a), c_[1] - r_ * 1.05 * math.sin(a) - (math.cos(a) * r_ * .06))
        for k in range(12): a, b = math.pi * k / 12, math.pi * (k + 1) / 12; p.append(T([pt(20, a), pt(29.5, a), pt(29.5, b), pt(20, b)]))
        for k in range(7): a = math.pi * k / 6; p.append(T([pt(28, a - .13), pt(37, a - .1), pt(37, a + .1), pt(28, a + .13)]))
        p += [T([(1809, 211), (1809, 184), (1813, 184), (1813, 189), (1817, 189), (1817, 183), (1822, 183), (1822, 188), (1826, 187), (1826, 210)]), T([(1788, 216), (1794, 215), (1794, 221), (1801, 220), (1801, 215), (1837, 212), (1837, 217), (1844, 216), (1844, 211), (1846, 211), (1844, 245), (1813, 265), (1788, 245)])]
        p += [drape(plt(RP([(1808, 256), (1808, 240), (1812, 234), (1818, 234), (1822, 240), (1822, 254), (1813, 260)], 17), s, 30, W2, .1), s, .55)]
        for q in (R_(1590, 130, 15), R_(1588, 190, 15)): p += hexs(*q, s, hw(*q) + .1, 1.9)
    p.append(sta([(u0 - 14, osec(ip(TP, u0) + 1, ip(BT, u0) - 1, 16.2, 14, 3)), (u0 + 8, osec(ip(TP, u0) - .5, ip(BT, u0) + 1, 16.6, 14, 3)), (u0 + 14, osec(ip(TP, u0 + 14), ip(BT, u0 + 14), 15.8, 14, 3))], D, 0))
    a, b = R_(1750, 281, 0), R_(1822, 306, 0); p += [bp([(a[0] - 4, a[1] - 9), (b[0] + 4, b[1] - 9), (b[0] + 4, b[1] + 1.5), (a[0] - 4, a[1] + 1.5)], 3.0, .6, D, 0), wire([(a[0], a[1], 0), (a[0] + 10, a[1] + 9, 0), (b[0] - 12, b[1] + 8, 0), (b[0], b[1], 0)], 1, 1.5, N3, 10)]
    return J('Stock', [o for o in p if o])

def build_all():
    materials()
    W_ = lambda n, a, b, sd, **k: wornH('hd4_' + n, a, b, **{**dict(metal=.85, rough=.42, wear='#a9a69c', edge=1.1, scratch=.3, dirt=.4, patch=.3, pits=.0, rust=.0), **k}, seed=sd)
    M['bst'] = W_('bst', '#54534e', '#45443f', 75201, rough=.3, wear='#c0bdb3', scratch=.35, patch=.5); M['shd'] = W_('shd', '#716f68', '#605e57', 75202, rough=.32, wear='#c2bfb6', edge=1.4)
    M['ol'] = W_('ol', '#54503c', '#454230', 75203, metal=.5, rough=.42, wear='#b3ae99', edge=1.4); M['od'] = W_('od', '#3b382b', '#302e24', 75204, metal=.5, rough=.48, wear='#8d8876')
    M['dk'] = W_('dk', '#373632', '#2b2a27', 75205, rough=.44, wear='#98958b', edge=1.2); M['blk'] = W_('blk', '#1c1b19', '#141312', 75206, metal=.5, rough=.55, wear='#5a5852', edge=.7); M['rub'] = W_('rub', '#2b2a24', '#22211d', 75207, metal=0, rough=.68, wear='#55524a', edge=.6, scratch=.2)
    M['gy2'] = W_('gy2', '#4e4d48', '#403f3b', 75208, rough=.38); M['gy3'] = W_('gy3', '#77756e', '#64625c', 75209, rough=.34, wear='#cfccc3'); M['edg'] = W_('edg', '#8f8c80', '#7b786d', 75210, rough=.4, edge=.4)
    M['wd'] = W_('wd', '#352c20', '#201b14', 75211, metal=0, rough=.6, wear='#7d6b4f', edge=.8, scratch=.9, dirt=1.2, patch=.7); M['wd2'] = W_('wd2', '#17130e', '#110e0a', 75212, metal=0, rough=.75, wear='#2c2418', edge=.2); M['wd3'] = W_('wd3', '#66553c', '#54452f', 75213, metal=0, rough=.65, wear='#8a7756', edge=.3)
    O = {}
    for n, f in (('Barrel', build_barrel), ('Receiver', build_receiver), ('Forend', build_forend), ('Stock', build_stock), ('Grip', build_grip), ('Sights', build_sights)): O[n] = f(); O[n].name = n
    N2, N3, B, D = M['gy2'], M['gy3'], M['blk'], M['dk']
    y_ = 3.0
    O['Trigger'] = join('Trigger', [bp(cr2(RP([(1446, 250), (1449, 268), (1446, 285), (1440, 295)], 0), 3) + cr2(RP([(1448, 298), (1456, 286), (1461, 268), (1461, 249)], 0), 3), 2.6, .8, N3, 0), xtube('tp', [(R_(1446, 246, 0)[0], 0), (R_(1446, 246, 0)[0], 2.6), (R_(1462, 246, 0)[0], 2.6), (R_(1462, 246, 0)[0], 0)], 0, R_(1453, 247, 0)[1], N2, 12)])
    F = 16.6; sf = R_(1408, 196, F)
    O['Safety'] = join('Safety', [q for s in (1, -1) for q in [yc(sf[0], sf[1], 3.6, s, F - 2, F + 1.4, N3, 18), yc(sf[0], sf[1], 1.5, s, F, F + 1.7, B, 6), bp(RP([(1402, 190), (1429, 190), (1430, 198), (1404, 202)], F + 1), 1.2, .4, N2, s * (F + 1.2))]])
    y_ = 14.5; e = [bp(RP([(1303, 131), (1376, 128), (1380, 160), (1308, 164)], y_), 2.4, .8, N2, 11.5), bp(RP([(1318, 162), (1392, 157), (1393, 180), (1322, 184)], y_), 2.6, .8, N3, 14.4), bp(RP([(1302, 130), (1374, 127), (1380, 137), (1340, 142), (1318, 139)], y_), 2.0, .6, N3, 15.4), bp(RP([(1330, 146), (1352, 160), (1324, 161)], y_), 1.4, .4, B, 14.6)]
    a, b = R_(1300, 150, 8)[0], R_(1390, 150, 8)[0]; e.append(xtube('bo', [(a, 0), (a, 9.0), (a + 3, 10.4), (b, 10.4), (b, 0)], 3, uv(0, 1)[1], M['bst'], 36)); e += [strk([V3(*R_(px, 166, y_), 17.05), V3(*R_(px + 1, 180, y_), 17.05)], .35, B) for px in (1332, 1342, 1352)]
    O['Ejector'] = join('Ejector', e)
    a = R_(1300, 165, 0)[0]; sv = uv(0, -2)[1]
    O['Shell'] = join('Shell', [xtube('sh', [(a, 0), (a, 9.4), (a + 3, 9.8), (a + 96, 9.8), (a + 96, 0)], 0, sv, M['red'], 28), xtube('sb', [(a + 96, 0), (a + 96, 10.1), (a + 128, 10.1), (a + 130, 11), (a + 134, 11), (a + 134, 0)], 0, sv, M['brs'], 28)])
    tri_report(O)
    return finish(O, 'HomeDefender', {}, {'Forend': P3(R_(860, 290, 0)[0], MV), 'Trigger': P3(*R_(1453, 247, 0)), 'Safety': P3(*sf), 'Ejector': P3(*R_(1345, 155, 8)), 'Shell': P3(a + 60, sv)})
