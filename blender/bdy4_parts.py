# BIG DADY v4 parts (exec'd by build_bdy.py). Every number is a px on the original 3/4 photo projected through its solved camera (refcam/bdy_vp.py).
# Bore axis z = 8.2, muzzle x = 266 mm; cylinder axis lands on the old pivot (x 31, z -5.6). Moving: Cylinder, Hammer, Trigger.
_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'refcam', 'bdy_vp.py'), encoding='utf8').read()); BV_ = PY0
exec(open(os.path.join(_d, 'photo_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'cast_kit.py'), encoding='utf8').read())
def ux(x): return uv(x, 0)[0]
def vz(z): return uv(0, z)[1]
def mmx(px, py, y): return CAM.at_y(px, py, y)[0]
def mmz(px, py, y): return CAM.at_y(px, py, y)[1]
def rim(pts, y, s, m=None, r=.16): return gl(cl(ro(pts, 2)), s, y, r, m or M['edg'])
def tline(p0, p1, y, s, m=None, r=.16): return gl([R_(*p0, y), R_(*p1, y)], s, y + .02, r, m or M['edg'])
def scr(px, py, y, s, r=2.4, m=None): c = R_(px, py, y); return [yc(c[0], c[1], r, s, y - 1.5, y + .35, M['gy3'], 24), yc(c[0], c[1], r * .72, s, y - 1.5, y + .5, M['blk'], 20), yc(c[0], c[1], r * .5, s, y - 1.5, y + .65, m or M['gy3'], 6)]
def V_(px, py, y, s): u, v = R_(px, py, y); return V3(u, v, s * y)
def wire(P, y, s, r, m, n=6): return strk([V_(a, b, y, s) for a, b in crs(P, n)], r, m)
def crs(P, n):                                                            # Catmull-Rom through photo px
    Q = [P[0]] + list(P) + [P[-1]]; o = []
    for i in range(1, len(Q) - 2):
        for k in range(n): t = k / n; o.append(tuple(.5 * (2 * Q[i][j] + (Q[i + 1][j] - Q[i - 1][j]) * t + (2 * Q[i - 1][j] - 5 * Q[i][j] + 4 * Q[i + 1][j] - Q[i + 2][j]) * t * t + (3 * Q[i][j] - Q[i - 1][j] - 3 * Q[i + 1][j] + Q[i + 2][j]) * t ** 3) for j in range(len(P[0]))))
    return o + [tuple(P[-1])]
def ferr(px0, px1, py, y, s, r=2.5, m=None): u0, v = R_(px0, py, y); u1 = R_(px1, py, y)[0]; w = u1 - u0; return xtube('fr', [(u0, 0), (u0, r * .84), (u0 + w * .12, r * .9), (u0 + w * .6, r * .9), (u0 + w * .66, r * 1.12), (u0 + w * .8, r * 1.12), (u0 + w * .86, r * .95), (u1, r * .95), (u1, 0)], s * y, v, m or M['brs'], 20)
HB, HK, HM = 12.0, 10.8, 15.2
def rope(Q, r, m1, m2, s, n=6, step=1.3):                               # braided cable: core + crossed strands on a stable frame (path lies near the xz plane)
    q = [V3(u, v, s * y) for u, v, y in Q]; L = [0.0]
    for a, b in zip(q, q[1:]): L.append(L[-1] + (b - a).length)
    def at_(d):
        k = max(0, min(len(q) - 2, sum(1 for x in L if x <= d) - 1)); return q[k].lerp(q[k + 1], (d - L[k]) / max(1e-6, L[k + 1] - L[k]))
    N = int(L[-1] / step); C = [at_(L[-1] * i / N) for i in range(N + 1)]; F = []
    for i in range(N + 1): t_ = (C[min(i + 1, N)] - C[max(i - 1, 0)]).normalized(); e = t_.cross(Vector((0, 1, 0))).normalized(); F.append((e, t_.cross(e)))
    o = [mat(tube_path('rc', C[::2] + ([C[-1]] if N % 2 else []), r, m1, 10), m1)]
    for sg in (1, -1):
        for j in range(n): o.append(mat(tube_path('rs', [C[i] + (F[i][0] * math.cos(a) + F[i][1] * math.sin(a)) * (r + .06) for i in range(N + 1) for a in [sg * i * step * .42 + j * 2 * math.pi / n]], .3, m2, 3), m2))
    return o

def build_barrel():
    P, D, B, S, N3 = M['pnt'], M['dk'], M['blk'], M['stl'], M['gy3']; p = []
    h = cast(RP([(224, 186), (905, 163), (1128, 152), (1130, 198), (917, 207), (912, 214), (911, 278), (904, 283), (712, 294), (648, 306), (581, 306), (224, 329)], HB), HB, 5.0, P, r=2)
    win = RP([(648, 250), (655, 246), (792, 236), (792, 283), (712, 288), (700, 312), (648, 314)], HB); win2 = RP([(200, 214), (228, 217), (530, 240), (556, 250), (574, 272), (582, 300), (584, 320), (200, 345)], HB)
    for s in (1, -1): sidecut(h, win, 5.0, s); sidecut(h, win2, HB - 1.6, s)
    p.append(h); lp = cast(RP([(222, 214), (228, 217), (530, 241), (556, 252), (573, 273), (581, 301), (228, 325), (222, 325)], HB - 1.4), HB - 1.3, .9, D, r=1); p.append(lp)
    for s in (1, -1):
        p += [bp(RP([(634, 292), (634, 251), (643, 242), (788, 230), (790, 238), (654, 247), (648, 253), (648, 290)], HB), 2.0, .8, P, s * (HB - .5)), bp(win, .8, .2, B, s * 5.0), tline((232, 317), (586, 296), HB - 1.4, s, B, .3)] + scr(368, 215, HB, s, 2.2)
        p += [rim(RP([(583, 302), (576, 277), (557, 253), (530, 243), (232, 219)], HB), HB + .02, s) if False else tline((232, 218), (530, 241), HB, s)]
        cb = cast(RP([(786, 232), (796, 225), (828, 224), (836, 232), (836, 272), (828, 281), (789, 283)], HB + 2.6), HB + 2.6, 2.2, P, r=1.5) if s > 0 else None
        if cb: p.append(cb)
        p.append(tline((700, 297), (905, 281), HB, s, B, .3))
        for q in ((1112, 185),): p += scr(*q, HB, s, 2.0)
    # muzzle block with the chevron cut, bore ring, liner
    k0 = gbox('ki', mmx(219, 250, HK), mmx(172, 250, HK), -HK + 2.4, HK - 2.4, 8.2 + 7.0, mmz(190, 197, HK)); mat(k0, B); k = cast(RP([(160, 191), (225, 191), (228, 327), (163, 332), (155, 324)], HK), HK, 1.8, D, r=2)
    pcut(k, RP([(169, 180), (181, 180), (182, 209), (206, 238), (207, 249), (186, 278), (175, 278), (172, 262), (188, 242), (187, 235), (170, 217)], HK)); pcut(k, RP([(195, 180), (213, 180), (215, 224), (207, 227), (199, 212)], HK)); cut(k, k0); p.append(k)
    f = ux(266); p.append(xtube('rg', [(f, 5.6), (f, 7.0), (f + 2, 8.0), (f + 12, 8.0), (f + 14, 6.6), (f + 26, 6.6), (f + 26, 5.6), (f, 5.6)], 0, vz(8.2), M['gy2'], 48)); p.append(xtube('rb', [(f + 3, 5.7), (f + 3, 5.0), (f + 60, 5.0), (f + 60, 0), (f + 80, 0), (f + 80, 6.6), (f + 26, 6.6), (f + 26, 5.7)], 0, vz(8.2), B, 40)); p.append(xtube('rt', [(f + 70, 0), (f + 70, 7.6), (ux(75), 7.6), (ux(75), 0)], 0, vz(8.2), D, 36))
    for s in (1, -1): p += [yc(*R_(214, 306, HK), 1.3, s, HK - 1, HK + .25, M['gy2'], 16), tline((157, 200), (157, 322), HK - .6, s)]
    p.append(gbox('sf', mmx(1090, 205, HB), mmx(908, 205, HB), -10.2, 10.2, 18.6, 23.0)); mat(p[-1], D)
    # rail along the top, long front blade, lug under the barrel
    p += [cast(RP([(152, 184), (905, 158), (928, 160), (928, 172), (225, 188), (152, 191)], 8), 8.0, 1.2, D, r=1), cast(RP([(155, 171), (301, 165), (340, 178), (338, 184), (155, 189)], 3.6), 3.6, 1.0, D, r=1), cast(RP([(212, 316), (720, 288), (720, 318), (212, 346)], 7), 7.0, 1.6, M['dkb'], r=1)]
    for s in (1, -1): p.append(tline((150, 189), (900, 163), 8, s))
    return J('Barrel', [o for o in p if o])

def build_module():
    P, D, B, S, N3 = M['pnt'], M['dk'], M['blk'], M['stl'], M['gy3']; p = []
    h = cast(RP([(240, 352), (252, 345), (502, 327), (706, 312), (812, 395), (813, 414), (602, 437), (600, 497), (584, 513), (465, 527), (433, 559), (264, 580), (250, 558), (240, 520), (238, 366)], HM), HM, 4.6, P, r=2)
    wn = RP([(530, 367), (560, 360), (697, 337), (720, 345), (734, 364), (738, 380), (736, 411), (604, 425), (592, 428)], HM)
    sl = [RP(q, HM + 1.2) for q in ([(308, 480), (313, 467), (325, 465), (385, 512), (385, 520), (373, 534), (361, 534), (309, 492)], [(393, 447), (402, 434), (412, 434), (467, 481), (467, 490), (453, 503), (442, 502), (393, 456)])]; ss = RP([(265, 381), (270, 376), (286, 390), (281, 395)], HM)
    pcut(h, wn)
    for s in (1, -1):
        for q in sl: sidecut(h, q, HM - 7, s)
        sidecut(h, ss, HM - 1.6, s)
    fx_ = mmx(238, 500, 10); bk = gbox('bk', fx_ - 9.4, fx_ - 8.6, -8, 8, mmz(232, 514, 8), mmz(232, 468, 8)); mat(bk, B); p.append(bk); w = gbox('fw', fx_ - 9, fx_ + 12, -7.5, 7.5, mmz(232, 512, 8), mmz(232, 470, 8)); bevel(w, 1.5, 1); cut(h, w); p.append(h); p.append(bp(ro(wn, 2), 4.0, .5, B, 0))
    pl = RP([(289, 440), (298, 416), (320, 402), (530, 369), (597, 437), (594, 492), (579, 507), (463, 521), (431, 553), (287, 572)], HM + 1.2)
    for s in (1, -1):
        q = bp(ro(pl, 3), 2.2, .9, P, s * (HM + .1))
        for c in sl: sidecut(q, c, HM - 3, s)
        p += [q, gl(cl(ro(RP([(286, 440), (296, 414), (319, 399), (532, 366)], HM), 3))[:-1], s, HM + .05, .3, B)] + [bp(ro(c, 1), .6, .1, B, s * (HM - 6.8)) for c in sl] + scr(522, 382, HM + 1.2, s, 2.1) + [rim(c, HM + 1.22, s) for c in sl]
        p += [tline((258, 366), (506, 346), HM - .1, s), tline((506, 346), (520, 334), HM - .1, s), tline((522, 334), (704, 319), HM, s), rim(ss, HM + .02, s, B), rim(wn, HM + .02, s)]
        q = RP([(747, 415), (749, 398), (757, 391), (764, 396), (763, 414)], HM); p += [bp(ro(q, 1), .7, .3, D, s * (HM - .2)), bp(ro(inset(q, 1.0), .6), .7, .2, B, s * HM)]
    # end cap: screwed front plate, seam, body
    H1 = 10.4; p += [cast(RP([(195, 344), (207, 342), (213, 464), (201, 469)], H1), H1, 1.4, D, r=3), cast(RP([(210, 343), (262, 341), (262, 464), (215, 464)], H1 - .3), H1 - .3, 1.4, D, r=.8)]
    xc = mmx(197.5, 400, H1); za, zb = mmz(199, 356, H1), mmz(203, 456, H1)
    for y in (-6.4, 6.4):
        for z in (za - 1.5, zb + 2.5): p += [xtube('cs', [(ux(xc) - .5, 0), (ux(xc) - .5, 1.9), (ux(xc) + 2, 1.9), (ux(xc) + 2, 0)], y, vz(z), B, 16), xtube('ch', [(ux(xc) - .8, 0), (ux(xc) - .8, 1.2), (ux(xc) + 2, 1.2), (ux(xc) + 2, 0)], y, vz(z), N3, 6)]
    zc = (za + zb) / 2; p += [gbox('cp', xc - 1, xc + .35, -3.4, 3.4, zc - 6, zc + 6)]; mat(p[-1], B); p += [gbox('cq', xc - 1, xc + .6, -2.4, 2.4, zc - 5, zc + 5)]; mat(p[-1], D)
    # receiver block between module and cylinder: rod, hole, vent badge
    HR = 9.6; p.append(cast(RP([(690, 291), (856, 285), (856, 372), (846, 382), (852, 402), (800, 413), (690, 400)], HR), HR, 1.8, M['dkb'], r=1))
    for s in (1, -1):
        c = R_(819, 351, HR); p += [yc(c[0], c[1], 2.6, s, HR - 1, HR + .2, D, 28), yc(c[0], c[1], 2.2, s, HR - 1, HR + .3, B, 28), bp(RP([(730, 300), (842, 294), (842, 312), (730, 318)], HR), .5, .1, B, s * HR)]
        u, v = R_(735, 309, HR); u2, v2 = R_(765, 307, HR); u3 = R_(840, 302, HR)[0]; vm = (v + v2) / 2
        p += [xtube('kn', [(u, 0), (u, 2.2), (u + 1, 2.7), (u2 - 1, 2.7), (u2, 2.2), (u2, 0)], s * (HR - .6), vm, D, 20), xtube('kr', [(u2, 0), (u2, 1.6), (u3, 1.6), (u3, 0)], s * (HR - .6), vm, M['gy2'], 18)] + [xtube('kg', [(u + 2 + 2.2 * j, 0), (u + 2 + 2.2 * j, 2.95), (u + 3 + 2.2 * j, 2.95), (u + 3 + 2.2 * j, 0)], s * (HR - .6), vm, B, 20) for j in range(3)]
        p.append(bp(RP([(811, 376), (836, 373), (836, 386), (811, 389)], HR), .5, .1, B, s * HR)); p += [bp(RP([(814 + 4 * j, 377), (816 + 4 * j, 377), (816 + 4 * j, 386), (814 + 4 * j, 386)], HR + .3), .5, .1, N3, s * (HR + .3)) for j in range(6)]
        p.append(tline((742, 325), (842, 319), HR, s, D, .3))
    p += [cast(RP([(860, 291), (904, 286), (906, 384), (892, 396), (850, 392), (848, 378), (862, 350)], 12), 12.0, 2.2, S, r=1), cast(RP([(846, 388), (900, 384), (900, 432), (862, 440), (842, 416)], 10.6), 10.6, 1.8, D, r=1)]
    for s in (1, -1): p += [bp(RP([(863, 306), (873, 305), (873, 317), (863, 318)], 12), .5, .2, B, s * 12), bp(RP([(865, 308), (871, 307), (871, 315), (865, 316)], 12), .7, .2, S, s * 12), yc(*R_(892, 425, 10.6), 1.0, s, 9.6, 10.9, N3, 14)]
    return J('Module', [o for o in p if o])

def build_cables():
    p = []; C1, C2 = M['cop'], M['cop2']; Y = 11.0
    paths = [[(770, 246, 9.6), (735, 248, 9.8), (700, 254, 10), (675, 274, 10.6), (661, 302, 10.6), (656, 332, 9), (650, 354, 8.4), (630, 373, 9.6), (600, 374, 10.4), (570, 366, 10.6), (540, 371, 10.4)],
             [(770, 258, 8.6), (738, 258, 9), (707, 264, 9.6), (687, 284, 9.8), (678, 312, 9.6), (675, 346, 9), (666, 371, 9), (640, 388, 10.2), (600, 392, 10.6), (560, 393, 10.4)],
             [(757, 269, 10.6), (728, 270, 10.8), (704, 283, 11), (692, 302, 11), (688, 326, 9.6), (684, 350, 9.6), (672, 378, 10.8), (648, 399, 11.6), (615, 409, 11.4), (584, 415, 10.8)],
             [(716, 350, 8.4), (700, 351, 8.4), (688, 343, 8), (682, 326, 7.4)], [(716, 373, 9.4), (697, 376, 9.4), (672, 391, 9), (648, 403, 8.6), (618, 406, 8)], [(716, 399, 10.4), (684, 402, 10.2), (655, 404, 9.4), (628, 399, 8.4), (606, 392, 8)]]
    for s in (1, -1):
        for P_ in paths:
            Q = []
            for a, b, y in crs(P_, 5): u, v = R_(a, b, y); Q.append((u, v, y))
            p += rope(Q, 1.35, C2, C1, s)
        p += [ferr(754, 788, 246, 9.6, s, 2.5), ferr(754, 788, 268, 10.6, s, 2.6), ferr(709, 737, 351, 8.4, s, 2.4), ferr(709, 737, 373, 9.4, s, 2.5), ferr(709, 737, 399, 10.4, s, 2.5), ferr(550, 534, 371, 10.4, s, 2.2), ferr(569, 553, 393, 10.4, s, 2.2)]
        # rigid lines to the optic
        yb_ = HB + 1.3; p += [wire([(711, 203), (745, 205), (785, 210), (830, 209), (872, 205), (895, 192), (920, 183), (945, 181), (1055, 177), (1072, 171), (1081, 160), (1082, 148)], yb_, s, .85, C1), wire([(850, 246), (870, 246), (886, 235), (895, 215), (906, 199), (925, 193), (1058, 189), (1078, 183), (1092, 170), (1094, 158), (1088, 148)], yb_, s, .8, M['gy2'])]
        p += [ferr(690, 713, 202, yb_, s, 2.0), ferr(834, 852, 245, yb_, s, 2.1), bp(RP([(676, 200), (688, 198), (691, 213), (678, 215)], HB + 1.6), 1.8, .5, M['gy2'], s * (HB + 1)), yc(*R_(683, 207, HB + 2), 1.1, s, HB, HB + 3.1, M['blk'], 12)]
        p += [bp(RP([(937, 178), (951, 177), (951, 187), (937, 188)], yb_), 1.4, .4, M['gy3'], s * (yb_ - .1)), bp(RP([(937, 189), (951, 188), (951, 198), (937, 199)], yb_), 1.4, .4, M['gy3'], s * (yb_ - .1))]
    return J('Cables', [o for o in p if o])

CX0, CX1, CZ, RC = 0, 0, -5.6, 23.4
def build_cylinder():
    S, D, B, N2, W = M['cyl'], M['dk'], M['blk'], M['gy2'], M['wh']; p = []; xa, xb = mmx(935, 290, RC * .9), mmx(1083, 290, RC * .9); xf = xa + 5.4
    def ring(R, x, n=36):                                                 # rounded hexagon, flat facing sideways
        o = []
        for k in range(n): a = 2 * math.pi * k / n; d = ((a + math.pi / 6) % (math.pi / 3)) - math.pi / 6; f = min(1 / math.cos(d) * .93, 1.0); o.append((x, R * f * math.cos(a), CZ + R * f * math.sin(a)))
        return o
    L = [ring(RC * .80, xf), ring(RC * .84, xf - .6), ring(RC * .985, xa), ring(RC, xa - 1), ring(RC, xb + 1), ring(RC * .975, xb), ring(RC * .9, xb - .3)]; n = 36
    V = [v for l in L for v in l]; F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(L) - 1) for i in range(n)] + [tuple(range(n)), tuple(range((len(L) - 1) * n, len(L) * n))]
    import bmesh; me = bpy.data.meshes.new('cy'); me.from_pydata(V, [], F); c = bpy.data.objects.new('cy', me); bpy.context.collection.objects.link(c); q = bmesh.new(); q.from_mesh(me); bmesh.ops.recalc_face_normals(q, faces=q.faces); q.to_mesh(me); q.free(); mat(c, S)
    yf = RC * .93; X_ = lambda px, py: CAM.at_y(px, py, yf); add = []
    def spin(o, k): o.data.transform(Matrix.Translation((0, 0, CZ)) @ Matrix.Rotation(k * math.pi / 3, 4, 'X') @ Matrix.Translation((0, 0, -CZ))); return o
    sc = [(966, 293), (971, 276), (984, 270), (1068, 266), (1071, 312), (984, 318), (972, 312)]; wd = [(993, 278), (1062, 272), (1066, 306), (997, 311)]; sl_ = [(1038, 253), (1061, 252), (1062, 259), (1040, 260)]
    for k in range(6):
        w = prism([X_(*a) for a in ro(sc, 3, 3)], yf - 1.9, yf + 6, 'Y') if False else bp([(ux(a), vz(b)) for a, b in ro([X_(*a) for a in sc], 1.6, 3)], 4.0, 1.4, M['scp'], yf + 1.0); cut(c, spin(w, k))
        w = bp([(ux(a), vz(b)) for a, b in [X_(*a) for a in sl_]], 4.0, .1, B, yf + 1.6); cut(c, spin(w, k + .5 if False else k))
    for k in range(6):
        Q = [X_(*a) for a in wd]; add.append(spin(bp([(ux(a), vz(b)) for a, b in ro(inset([X_(*a) for a in sc], .5), 1.4, 3)], .6, .1, D, yf - 2.7), k)); add.append(spin(bp([(ux(a), vz(b)) for a, b in Q], .8, .2, B, yf - 2.2), k))
        for j in range(5):
            t0, t1 = j / 5 + .012, (j + 1) / 5 - .012; lp = lambda A, B_, t: (A[0] + (B_[0] - A[0]) * t, A[1] + (B_[1] - A[1]) * t); q4 = [lp(Q[0], Q[1], t0), lp(Q[0], Q[1], t1), lp(Q[3], Q[2], t1), lp(Q[3], Q[2], t0)]
            add.append(spin(bp([(ux(a), vz(b)) for a, b in q4], .9, .25, M['slat'], yf - 1.3), k))
            if j in (1, 2, 3, 4): xm, zm = (q4[0][0] + q4[1][0] + q4[2][0] + q4[3][0]) / 4, (q4[0][1] + q4[2][1]) / 2; add += [spin(yc(ux(xm), vz(zm + dz), .4, 1, yf - .7, yf - .3, W, 8), k) for dz in (-1.7, 0, 1.7)]
        a = math.pi / 6 + k * math.pi / 3; y0, z0 = 13.8 * math.cos(a), CZ + 13.8 * math.sin(a); add += [xtube('cb', [(ux(xf) - .4, 3.9), (ux(xf) - .4, 5.0), (ux(xf) + 1, 5.0), (ux(xf) + 1, 3.9)], y0, vz(z0), D, 24), xtube('cc', [(ux(xf) - .15, 0), (ux(xf) - .15, 4.2), (ux(xf) + 1, 4.2), (ux(xf) + 1, 0)], y0, vz(z0), B, 22)]
    add += [xtube('ax', [(ux(xf) - 3, 0), (ux(xf) - 3, 4), (ux(xf) + 1, 5.4), (ux(xf) + 1, 0)], 0, vz(CZ), D, 24), xtube('rt', [(ux(xb) - 1, 0), (ux(xb) - 1, RC * .82), (ux(xb) + 2.6, RC * .82), (ux(xb) + 2.6, 0)], 0, vz(CZ), D, 48)]
    return J('Cylinder', [c] + add)

def build_frame():
    P, D, B, S, W, DB = M['pnt'], M['dk'], M['blk'], M['stl'], M['wh'], M['dkb']; p = []; HF = 12.4
    p.append(cast(RP([(1094, 194), (1128, 153), (1138, 170), (1145, 203), (1160, 240), (1185, 257), (1228, 259), (1247, 272), (1247, 282), (1236, 289), (1212, 300), (1126, 304), (1116, 352), (1102, 378), (1099, 404), (1078, 404), (1078, 370), (1102, 342), (1115, 300), (1115, 240)], HF), HF, 2.4, P, r=2))
    p += [cast(RP([(898, 377), (1078, 363), (1078, 392), (898, 405)], HF - 1.2), HF - 1.2, 2.2, P, r=1)]
    xb = mmx(1083, 290, RC * .9); p.append(xtube('rs', [(ux(xb) + 2.4, 0), (ux(xb) + 2.4, 19.4), (ux(xb) + 4, 22.4), (ux(xb) + 12, 22.4), (ux(xb) + 16, 18), (ux(xb) + 16, 0)], 0, vz(CZ), D, 56))
    HG_ = 6.6; g = cast(RP([(826, 414), (846, 410), (905, 398), (1072, 385), (1100, 398), (1118, 428), (1122, 500), (1082, 533), (1042, 545), (968, 537), (934, 524), (880, 468)], HG_), HG_, 1.8, D, r=3)
    ho = RP([(942, 474), (940, 450), (948, 428), (966, 414), (1000, 408), (1062, 402), (1090, 418), (1106, 456), (1100, 494), (1074, 520), (1042, 535), (972, 526), (952, 506)], HG_); pcut(g, ro(ho, 4, 3)); p.append(g)
    for s in (1, -1):
        c = R_(918, 426, HG_); p += [yc(c[0], c[1], 4.6, s, HG_ - 2, HG_ + 1.4, D, 36), yc(c[0], c[1], 3.7, s, HG_, HG_ + 1.6, B, 32), yc(c[0], c[1], 3.2, s, HG_, HG_ + 1.9, M['gy2'], 32), yc(c[0], c[1], 1.6, s, HG_, HG_ + 2.3, M['gy3'], 20)]
        p += [rim(ho, HG_ + .02, s), bp(RP([(905, 448), (938, 462), (940, 500), (905, 478)], HG_), .6, .3, DB, s * (HG_ - .1)), tline((902, 444), (939, 461), HG_, s), tline((876, 446), (900, 445), HG_, s)]
        c = R_(1053, 377, HF - 1.2); p += [yc(c[0], c[1], 1.9, s, HF - 2.4, HF - 1.0, D, 24), yc(c[0], c[1], 1.5, s, HF - 2.4, HF - .9, B, 24), yc(*R_(1195, 277, HF), 1.6, s, HF - 1, HF + .15, B, 24), tline((910, 384), (1062, 371), HF - 1.2, s)]
        g_ = R_(1126, 250, HF); em = emblem(g_[0], g_[1], 18, s, HF + .1, W); bpy.data.objects.remove(em.pop()); p += em; p.append(gl([(g_[0] + 25 * math.sin(k * math.pi / 3), g_[1] + 25 * math.cos(k * math.pi / 3)) for k in range(7)], s, HF + .08, .5, W)); p += [tfit('BD-06 II', (1154, 272), (1184, 268), HF + .1, s, W, 9), tfit('MK 6 REVOLVER', (1143, 284), (1184, 279), HF + .1, s, W, 6)]
    return J('Frame', [o for o in p if o])

def egg(S_, m, e, n=44):                                                 # grip loft: flat-sided oval sections between a front and a back point
    L = []; K = []
    for k in range(len(S_) - 1):                                          # Catmull-Rom between stations
        g = [S_[max(0, min(len(S_) - 1, k + d))] for d in (-1, 0, 1, 2)]; fl = [[*a[0], *a[1], a[2]] for a in g]
        for q in range(4): c = q / 4; K.append([.5 * (2 * b + (d - a) * c + (2 * a - 5 * b + 4 * d - f_) * c * c + (3 * b - a - 3 * d + f_) * c ** 3) for a, b, d, f_ in zip(*fl)])
    K.append([*S_[-1][0], *S_[-1][1], S_[-1][2]])
    for u0, v0, u1, v1, w in K:
        l = []
        for i in range(n): a = 2 * math.pi * i / n; c, s = math.cos(a), math.sin(a); c, s = math.copysign(abs(c) ** (2 / 2.6), c), math.copysign(abs(s) ** (2 / e), s); l.append((X((u0 + u1) / 2 + (u1 - u0) / 2 * c), w * s, Z((v0 + v1) / 2 + (v1 - v0) / 2 * c)))
        L.append(l)
    import bmesh; me = bpy.data.meshes.new('egg'); me.from_pydata([v for l in L for v in l], [], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(L) - 1) for i in range(n)] + [tuple(range(n)), tuple(range((len(L) - 1) * n, len(L) * n))]); o = bpy.data.objects.new('egg', me); bpy.context.collection.objects.link(o)
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); return mat(o, m)
def build_grip():
    DB, D, B, R, S, W = M['dkb'], M['dk'], M['blk'], M['rub'], M['stl'], M['wh']; p = []; HG_ = 13.6
    T_ = lambda S_, yb_=9.0: [(R_(*a, -1.0), R_(*b, yb_), w) for a, b, w in S_]
    p.append(egg(T_([((1114, 300), (1214, 296), 11.8), ((1112, 335), (1211, 330), 12.6), ((1100, 370), (1219, 360), 13.4), ((1095, 402), (1246, 392), 13.6), ((1102, 440), (1274, 432), 13.6), ((1115, 488), (1291, 478), 13.6), ((1126, 540), (1301, 526), 13.6), ((1144, 585), (1306, 566), 13.6), ((1151, 615), (1307, 594), 13.6), ((1145, 652), (1307, 618), 13.4), ((1138, 676), (1303, 636), 13.0), ((1142, 686), (1282, 650), 12.0), ((1152, 692), (1240, 670), 9.5)]), DB, 5.0))
    p.append(egg(T_([((1119, 497), (1166, 488), 12.6), ((1121, 512), (1176, 502), 14.0), ((1130, 545), (1188, 536), 14.1), ((1142, 580), (1200, 572), 14.1), ((1150, 612), (1212, 604), 14.1), ((1145, 645), (1212, 636), 14.0), ((1139, 664), (1204, 660), 13.4), ((1143, 668), (1192, 669), 11.0)]), R, 4.0))
    p.append(cast(RP([(1190, 293), (1238, 284), (1226, 306), (1216, 324), (1190, 330)], 9), 9.0, 2.0, DB, r=3))
    ins = [RP(q, HG_) for q in ([(1105, 398), (1122, 373), (1145, 373), (1156, 405), (1147, 422)], [(1161, 365), (1180, 367), (1205, 389), (1234, 438), (1234, 470), (1175, 456), (1165, 428), (1170, 412)], [(1180, 480), (1216, 488), (1239, 560), (1213, 614)], [(1222, 636), (1252, 566), (1246, 494), (1268, 502), (1284, 590), (1284, 628), (1228, 652)])]
    for s in (1, -1):
        for q in ins: p += [bp(ro(q, 2), 1.3, .9, R, s * (HG_ - .2)), rim(ro(inset(q, -.9), 2), HG_ + .02, s, D, .3)] + stip2(q, s, HG_ + 1.1)
        p += [gl(RP(q, HG_ + 1.1), s, HG_ + 1.12, .45, B) for q in ([(1186, 412), (1190, 434)], [(1193, 404), (1197, 426)])] + [gl(RP([(1246, 612), (1260, 600), (1274, 610)], HG_ + 1.1), s, HG_ + 1.12, .3, M['gy2']), gl(RP([(1246, 622), (1260, 610), (1274, 620)], HG_ + 1.1), s, HG_ + 1.12, .3, M['gy2'])]
        c = R_(1148, 470, HG_); p += [bp([(c[0] + 9 * math.cos(a * math.pi / 2), c[1] + 9 * math.sin(a * math.pi / 2)) for a in range(4)], 1.8, .5, M['gy2'], s * (HG_ - 1.6))] + scr(1243, 480, HG_, s, 1.8)
        p.append(bp(RP([(1236, 659), (1270, 641), (1273, 650), (1240, 669)], HG_), 1.0, .5, S, s * (HG_ - 1.4)))
        p.append(bp(ro(RP([(1122, 305), (1206, 300), (1205, 330), (1196, 352), (1184, 362), (1112, 358)], HG_), 4), .7, .4, M['dkp'], s * (HG_ - .1)))
    p.append(cast(RP([(1200, 334), (1212, 324), (1214, 354), (1226, 378), (1208, 364), (1200, 350)], 8), 9.0, 1.4, R, r=2))
    return J('Grip', [o for o in p if o])
def stip2(q, s, y):
    o = []; X_, Y_ = [a for a, _ in q], [b for _, b in q]; d = 1.9 / MMPX; k = 0; b = min(Y_) + d
    while b < max(Y_) - d * .5:
        a = min(X_) + d * (.6 + .5 * (k % 2))
        while a < max(X_) - d * .4:
            if inpoly(inset(q, 4.0), a, b): o.append(yc(a, b, .62, s, y - .5, y + .22, M['rub'], 5))
            a += d
        b += d * .9; k += 1
    return o

def build_sight():
    P, D, B, S, N3 = M['pnt2'], M['dk'], M['blk'], M['stl'], M['gy3']; p = []; H_ = 11.6
    h = cast(RP([(966, 66), (978, 55), (1004, 55), (1018, 70), (1046, 104), (1072, 105), (1072, 131), (962, 133)], H_), H_, 2.8, P, r=1.5); a, b = mmz(970, 64, H_), mmz(966, 119, H_)
    w = gbox('ow', mmx(1060, 90, 0), mmx(900, 90, 0), -9.8, 9.8, b, a - .4); bevel(w, 2.6, 1); cut(h, w); p.append(h)
    x = mmx(968, 100, H_); fr = gbox('fr', x - 1.0, x + 1.6, -11.4, 11.4, b - 2.6, a + 2.0); bevel(fr, 2.4, 1); w = gbox('fw', x - 4, x + 5, -9.7, 9.7, b + .2, a - .6); bevel(w, 2.6, 1); cut(fr, w); mat(fr, D); p.append(fr)
    p += [cast(RP([(1044, 104), (1108, 105), (1112, 110), (1112, 128), (1064, 132), (1044, 132)], H_ - .6), H_ - .6, 1.8, P, r=1), cast(RP([(960, 131), (1070, 129), (1070, 157), (962, 159)], H_ + .6), H_ + .6, 1.6, D, r=1), cast(RP([(904, 162), (922, 138), (966, 136), (966, 166)], 8.6), 8.6, 1.8, M['pnt'], r=1), cast(RP([(1062, 128), (1112, 126), (1112, 142), (1062, 158)], H_ - 1.4), H_ - 1.4, 1.4, B, r=1)]
    e = cast(RP([(1104, 122), (1132, 119), (1134, 158), (1104, 160)], 9.4), 9.4, 1.2, D, r=1); w = gbox('en', mmx(1140, 130, 0) - 6, mmx(1100, 130, 0) + 6, -4.6, 4.6, mmz(1120, 142, 0), 90); cut(e, w); p.append(e)
    for s in (1, -1):
        p += scr(982, 145, H_ + .6, s, 2.7) + scr(1057, 143, H_ + .6, s, 2.7) + scr(1042, 120, H_, s, 2.1)
        p += [bp(RP([(1022, 120), (1036, 120), (1036, 131), (1022, 132)], H_), .5, .1, B, s * (H_ - .1)), yc(*R_(1117, 142, 9.4), 1.3, s, 8.4, 9.6, B, 18), tline((1068, 108), (1108, 109), H_ - .6, s)]
    return J('Sight', [o for o in p if o]), x, a, b

def build_all():
    materials(); W_ = lambda n, a, b, sd, **k: wornH('bd4_' + n, a, b, **{**dict(metal=.85, rough=.42, wear='#b4b6b8', edge=1.6, scratch=.2, dirt=.9, patch=.18, pits=.0, rust=.0), **k}, seed=sd)
    M['pnt'] = W_('pnt', '#566471', '#4d5a66', 78201, metal=.3, rough=.45, wear='#c3cad0', edge=2.4, scratch=.25); M['pnt2'] = W_('pnt2', '#54626f', '#4a5763', 78202, metal=.3, rough=.5, wear='#aeb6bd', edge=2.0); M['dk'] = W_('dk', '#606165', '#535458', 78203, wear='#a6a8ab', scratch=.25); M['dkb'] = W_('dkb', '#676662', '#595854', 78204, wear='#a8a49c', scratch=.2)
    M['dkp'] = W_('dkp', '#6b6a66', '#5d5c58', 78216, wear='#b0aca3'); M['stl'] = W_('stl', '#85868a', '#737478', 78205, metal=1.0, rough=.32, wear='#d6d8da'); M['scp'] = W_('scp', '#5f6065', '#515257', 78217, metal=1.0, rough=.36); M['slat'] = W_('slat', '#4c4d51', '#404145', 78215); M['cyl'] = W_('cyl', '#7b7c82', '#6b6c72', 78206, metal=1.0, rough=.3, wear='#c6c8cc', edge=1.6); M['gy2'] = W_('gy2', '#6c6e72', '#5c5e62', 78207); M['gy3'] = W_('gy3', '#a09c94', '#8a877f', 78208, rough=.34, wear='#dedad2'); M['blk'] = W_('blk', '#17181a', '#111214', 78209, metal=.5, rough=.55, wear='#3c3e42', edge=.5); M['edg'] = W_('edg', '#8e979f', '#7f8890', 78210, metal=.6, edge=.3)
    M['rub'] = W_('rub', '#2b2e33', '#23262a', 78211, metal=0, rough=.62, wear='#4a4e54', edge=.5, scratch=.1); M['cop'] = W_('cop', '#a57764', '#875c4c', 78212, metal=1.0, rough=.34, wear='#e6b39c', edge=1.0, dirt=.6); M['cop2'] = W_('cop2', '#8c5a47', '#6e4436', 78213, metal=1.0, rough=.38, wear='#cf9a84', edge=.8, dirt=.8); M['brs'] = W_('brs', '#a98c5a', '#8e7447', 78214, metal=1.0, rough=.33, wear='#dcc79a', edge=1.0, dirt=.8)
    O = {}
    for n, f in (('Barrel', build_barrel), ('Module', build_module), ('Cables', build_cables), ('Cylinder', build_cylinder), ('Frame', build_frame), ('Grip', build_grip)): O[n] = f(); O[n].name = n
    O['Hammer'] = J('Hammer', [cast(RP([(1120, 166), (1132, 162), (1150, 178), (1160, 228), (1150, 236), (1120, 200)], 5), 5.0, 1.4, M['stl'], r=1)])
    O['Trigger'] = J('Trigger', [cast(RP([(1034, 392), (1062, 390), (1064, 420), (1063, 446), (1057, 470), (1046, 490), (1034, 507), (1016, 502), (1029, 484), (1037, 462), (1041, 436), (1040, 412)], 3.4), 3.4, 1.1, M['gy2'], r=2)])
    O['Sight'], x, a, b = build_sight(); O['Sight'].name = 'Sight'; xl = x - 1.8
    O['OpticLens'] = mat(gbox('OpticLens', xl - .5, xl + .5, -9.9, 9.9, b - .4, a - .2), M['lens']); zc = (a + b) / 2; R = 2.6
    dot = [strk([Vector((xl + .8, R * math.cos(k * math.pi / 6), zc + R * math.sin(k * math.pi / 6))) for k in range(13)], .22, M['vg'])] + [strk([Vector((xl + .8, 2.0 * cy, zc + 2.0 * cz)), Vector((xl + .8, 5.0 * cy, zc + 5.0 * cz))], .32, M['vg']) for cy, cz in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    O['OpticDot'] = join('OpticDot', dot); print('SIGHT z', round(zc, 1), 'x', round(xl, 1))
    tri_report(O); pv = lambda a_, b_: P3(*R_(a_, b_, 0))
    return finish(O, 'BigDady', {'OpticLens': 'Sight', 'OpticDot': 'Sight'}, {'Cylinder': P3(ux(31), vz(CZ)), 'Hammer': pv(1128, 222), 'Trigger': pv(1048, 396)})
