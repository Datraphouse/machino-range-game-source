# ALL-TRUSTED v4 parts (exec'd by build_atx.py). Every number is a px on the original 3/4 photo projected through its solved camera (refcam/atx_vp.py).
# Bore z = 0, muzzle x = 560 mm. Magazine = wide angled cage (rectangular drum) with copper-wound rounds; it sits between the olive clamp and the rear
# yoke, carries its own side handle and slides out sideways. Moving: Mag, Trigger, RecoilSlide. Grenade = spare round (hidden).
_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'refcam', 'atx_vp.py'), encoding='utf8').read()); BV_ = PY0
exec(open(os.path.join(_d, 'photo_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'cast_kit.py'), encoding='utf8').read())
def ux(x): return uv(x, 0)[0]
def vz(z): return uv(0, z)[1]
def mmx(px, py, y): return CAM.at_y(px, py, y)[0]
def mmz(px, py, y): return CAM.at_y(px, py, y)[1]
def rim(pts, y, s, m=None, r=.2): return gl(cl(ro(pts, 3)), s, y, r, m or M['edg'])
def tline(p0, p1, y, s, m=None, r=.2): return gl([R_(*p0, y), R_(*p1, y)], s, y + .02, r, m or M['edg'])
def raw(V, F, m, b=0):
    import bmesh; me = bpy.data.meshes.new('raw'); me.from_pydata(V, [], F); o = bpy.data.objects.new('raw', me); bpy.context.collection.objects.link(o)
    q = bmesh.new(); q.from_mesh(me); bmesh.ops.recalc_face_normals(q, faces=q.faces); q.to_mesh(me); q.free(); mat(o, m)
    if b: bevel(o, b, 1)
    return o
def loop_hull(L, m, b=0): n = len(L[0]); return raw([v for l in L for v in l], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(L) - 1) for i in range(n)] + [tuple(range(n)), tuple(range((len(L) - 1) * n, len(L) * n))], m, b)
# ---- the drum's angled section, (half width, z) from the photo
WTP, WSH = 21.0, 54.0
ZTP, ZSH, ZLO, ZBT = mmz(630, 255, WTP), mmz(663, 345, WSH), mmz(663, 520, WSH), mmz(615, 598, WTP)
def octs(d=0.0, cut_=0.0):                                                # section inset by d mm
    a = [(WTP - d * .4, ZTP - d), (WSH - d, ZSH - d * .35), (WSH - d, ZLO + d * .35), (WTP - d * .4, ZBT + d)]; return a + [(-y, z) for y, z in a[::-1]]
def octa(st, m, b=1.2, sec_=None): return loop_hull([[(x, y, z) for y, z in (sec_ or octs)(d)] for x, d in st], m, b)
# ---- drawing on a tilted facet: plane through (yA, zA), (yB, zB), running along x
class Fac:
    def __init__(s, A, B): s.A, s.B = A, B; dy, dz = B[0] - A[0], B[1] - A[1]; l = math.hypot(dy, dz); s.t = (dy / l, dz / l); n = (-dz / l, dy / l); s.n = n if n[0] > 0 else (-n[0], -n[1])
    def at(s, px, py):
        y = (s.A[0] + s.B[0]) / 2
        for _ in range(50): x, z = CAM.at_y(px, py, y); k = (z - s.A[1]) / (s.B[1] - s.A[1]) if abs(s.B[1] - s.A[1]) > .1 else 0; y = y * .5 + .5 * (s.A[0] + (s.B[0] - s.A[0]) * k)
        return x, (y - s.A[0]) * s.t[0] + (z - s.A[1]) * s.t[1]
    def P(s, a, b, h, sg): return (a, sg * (s.A[0] + s.t[0] * b + s.n[0] * h), s.A[1] + s.t[1] * b + s.n[1] * h)
    def pr(s, Q, h0, h1, sg, m, b=0): return loop_hull([[s.P(a, c, h, sg) for a, c in Q] for h in (h0, h1)], m, b)
    def px(s, pts): return [s.at(*p) for p in pts]
    def rimq(s, Q, h, sg, m, r=.25): return strk([Vector(s.P(a, c, h, sg)) for a, c in list(Q) + [Q[0]]], r, m)
    def grid(s, Q, h, sg, m, d=3.3, r=.42):                               # woven grille clipped to the opening
        o = []; X_, Y_ = [a for a, _ in Q], [b for _, b in Q]; R = 2.3; j = 0; b = min(Y_)
        while b < max(Y_) + R:
            a = min(X_) + (j % 2) * R * .866
            while a < max(X_) + R:
                hx = [(a + R * math.sin(k * math.pi / 3), b + R * math.cos(k * math.pi / 3)) for k in range(6)]
                for k in range(3 if inpoly(Q, a, b) else 0): o.append(strk([Vector(s.P(*hx[k], h, sg)), Vector(s.P(*hx[k + 1], h, sg))], .42, m))
                a += R * 1.732
            b += R * 1.5; j += 1
        return o

def build_brake():
    D, B, S, N2, N3 = M['dk'], M['blk'], M['stl'], M['gy2'], M['gy3']; p = []; f = ux(560); u1 = UX(48, 335, 24)
    p += [xtube('rg', [(f, 19.5), (f, 24.0), (f + 1.6, 26.6), (f + 4, 27.6), (f + 13, 27.6), (f + 15, 25.4), (f + 18, 25.4), (f + 19, 26.4), (u1 + 6, 26.4), (u1 + 6, 0), (f + 30, 0), (f + 30, 19.5), (f, 19.5)], 0, BV_, D, 56),
          xtube('ri', [(f + 5, 19.6), (f + 5, 16.0), (f + 9, 15.0), (f + 28, 15.0), (f + 28, 0), (f + 31, 0), (f + 31, 19.6)], 0, BV_, B, 44), xtube('rl', [(f + 2.5, 19.6), (f + 2.5, 18.0), (f + 5, 17.4), (f + 5, 19.6)], 0, BV_, N3, 44)]
    H_ = 24.0; sl = cast(RP([(44, 299), (56, 292), (148, 287), (158, 320), (158, 352), (152, 378), (60, 384), (46, 374)], H_), H_, 8.0, S, r=5)
    for s in (1, -1):
        for q in ([(88, 312), (96, 308), (110, 308), (117, 318), (117, 352), (110, 360), (98, 361), (90, 354)], [(126, 312), (132, 307), (143, 307), (147, 316), (147, 350), (143, 357), (134, 358), (128, 351)]): sidecut(sl, ro(RP(q, H_), 5, 4), 11, s); p.append(rim(RP(q, H_), H_ - .3, s, r=.3))
    p.append(sl); u0, u2 = UX(82, 335, 14), UX(200, 335, 14); p.append(xtube('br', [(u0, 0), (u0, 11.8), (u2, 11.8), (u2, 0)], 0, BV_, B, 36)); p += [xtube('bk', [(u0 + 6 + 9 * k, 11), (u0 + 6 + 9 * k, 13.6), (u0 + 10 + 9 * k, 13.6), (u0 + 10 + 9 * k, 11)], 0, BV_, N2, 36) for k in range(9)]
    # stepped top block and the lower rail nose
    t = cast(RP([(32, 258), (48, 238), (99, 234), (111, 243), (117, 289), (38, 296)], 17), 17.0, 6.5, D, r=3); w = gbox('ts', X(UX(98, 233, 0)), X(UX(54, 235, 0)), -3.2, 3.2, mmz(75, 234, 0) - 3, 200); cut(t, w); p.append(t)
    p.append(cast(RP([(33, 261), (110, 257), (113, 273), (35, 277)], 21), 20.0, 3.0, D, r=2)); p.append(cast(RP([(36, 380), (62, 387), (119, 380), (119, 399), (42, 404)], 18), 18.0, 4.0, D, r=2))
    for s in (1, -1): p += [tline((56, 311), (86, 309), H_, s), tline((62, 366), (150, 362), H_ - 1, s)] + hexs(*R_(48, 285, 17), s, 17, 1.7)
    return J('Brake', [o for o in p if o])

def build_shroud():
    O_, OD, D, B, N2, N3, S, W, OR = M['ol'], M['od'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['stl'], M['wh'], M['org']; p = []; H_ = 24.0
    h = cast(RP([(150, 285), (545, 264), (540, 352), (300, 369), (153, 379)], H_), H_, 8.0, O_, r=2); dg = RP([(324, 276), (331, 276), (391, 326), (389, 356), (383, 356), (384, 328)], H_); lw = RP([(300, 360), (336, 335), (540, 322), (540, 360), (310, 376)], H_)
    vb = RP([(156, 319), (262, 312), (276, 303), (277, 350), (240, 351), (158, 356)], H_)
    for s in (1, -1): sidecut(h, dg, H_ - 1.7, s); sidecut(h, lw, H_ - 2.2, s); sidecut(h, vb, H_ - 1.8, s)
    p.append(h)
    for s in (1, -1):
        v = bp(vb, 4.6, 1.0, N3, s * (H_ + .4))
        for a, b in ((167, 182), (194, 210), (221, 238)): sidecut(v, RP([(a, 300), (b, 300), (b + 1, 362), (a + 1, 362)], H_), H_ + .4, s); p.append(bp(RP([(a, 311), (b, 310), (b + 1, 357), (a + 1, 358)], H_), .5, .1, B, s * (H_ + .1)))
        c = R_(264, 329, H_ + 4.6); sidecut(v, [(c[0] + 5.2 * math.cos(q * .4488), c[1] + 5.8 * math.sin(q * .4488)) for q in range(14)], H_ + 1.2, s); p += [v, yc(c[0], c[1], 2.0, s, H_ - 2, H_ + 2.6, N2, 16)]
        rp = RP([(280, 304), (328, 300), (374, 332), (334, 336), (306, 356), (281, 357)], H_); p += [bp(rp, 1.1, .6, O_, s * (H_ - .1)), tfit('SN. CT-45 97854', (454, 290), (523, 287), H_, s, W, 9)]
        p += [rim(RP([(515, 295), (504, 315), (527, 314)], H_), H_ + .05, s, OR, .35), gl(RP([(515, 301), (515, 308)], H_), s, H_ + .05, .4, OR), yc(*R_(515, 311, H_), .5, s, H_ - .4, H_ + .3, OR, 6)]
        for q in ((170, 292), (470, 340), (530, 338)): p += hexs(*R_(*q, H_ - 1), s, H_ - 1, 1.6)
    # dark spine: upper rail, long ledge bar, vent teeth; olive step; toothed top rail
    p += [cast(RP([(104, 240), (368, 229), (370, 253), (110, 264)], 14), 14.0, 5.0, D, r=2), cast(RP([(110, 261), (372, 250), (866, 221), (884, 240), (866, 248), (372, 268), (113, 278)], 19), 19.0, 3.4, D, r=2), cast(RP([(364, 241), (386, 225), (545, 217), (556, 232), (556, 240), (364, 250)], 15), 15.0, 4.5, O_, r=3)]
    p.append(bp(RP([(114, 270), (548, 250), (548, 276), (116, 292)], 13), 13.0, .6, B, 0))
    for k in range(11): q = 128 + 23.5 * k; dy = -.055 * (q - 128); p.append(bp(RP([(q, 279 + dy), (q + 11, 278.4 + dy), (q + 11, 288 + dy), (q, 288.6 + dy)], 15), 15.0, .8, D, 0))
    r_ = bp(RP([(548, 219), (562, 206), (1000, 194), (1003, 214), (556, 232)], 11), 11.0, 1.6, D, 0)
    for k in range(20): q = 574 + 19.4 * k; e = -.034 * (q - 574); pcut(r_, RP([(q, 195 + e), (q + 9, 195 + e), (q + 9, 210 + e), (q, 210 + e)], 11), -14, 14)
    p += [r_, bp(RP([(555, 226), (880, 210), (880, 224), (556, 238)], 13), 13.0, .8, B, 0)]
    for s in (1, -1):
        p += [tline((112, 249), (360, 238), 14, s), tline((570, 243), (860, 229), 19, s)]
        for a in (806, 822, 834): p.append(gl(RP([(a, 221), (a + 3, 244)], 19), s, 19.05, .55, B))
    # lower rail under the barrel
    p.append(cast(RP([(118, 380), (300, 366), (560, 346), (560, 366), (240, 391), (119, 399)], 16), 16.0, 4.0, D, r=2))
    return J('Shroud', [o for o in p if o])

def build_frame():
    O_, D, B, N2, N3, S = M['ol'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['stl']; p = []; H_ = 15.5
    f = cast(RP([(230, 386), (562, 360), (562, 640), (455, 654), (418, 645), (400, 627), (310, 442), (290, 431), (230, 433)], H_), H_, 4.6, O_, r=9)
    dish = RP([(371, 405), (388, 382), (520, 370), (532, 384), (533, 566), (520, 584), (476, 594), (452, 580), (374, 430)], H_); win = RP([(394, 408), (408, 397), (514, 389), (523, 398), (525, 560), (515, 573), (470, 577), (460, 566), (393, 426)], H_)
    for s in (1, -1): sidecut(f, ro(dish, 10, 4), H_ - 3.0, s)
    pcut(f, ro(win, 8, 4)); p.append(f); fc = RP([(221, 388), (238, 386), (238, 433), (227, 433), (221, 420)], H_); p.append(cast(fc, 14.2, 3.0, D, r=4))
    for s in (1, -1):
        c = R_(418, 625, H_); sidecut(f, [(c[0] + 7.4 * math.cos(q * .3927), c[1] + 7.4 * math.sin(q * .3927)) for q in range(16)], H_ - 2.4, s); p += [yc(c[0], c[1], 4.6, s, H_ - 3, H_ + .2, N3, 24), yc(c[0], c[1], 2.6, s, H_ - 3, H_ + .5, B, 6), rim(dish, H_ + .02, s), tline((236, 418), (284, 418), H_, s), tline((452, 604), (556, 599), H_, s, B, .4), tline((440, 641), (556, 628), H_, s)]
        for q in ((246, 398), (545, 612)): p += hexs(*R_(*q, H_), s, H_, 1.7)
    # steel bracket, then the olive clamp with its angled shoulders
    x1, x2, x3 = mmx(613, 425, WSH), mmx(664, 425, WSH), mmx(566, 425, WSH - 17); xb = mmx(549, 420, 27)
    p += [cast([(ux(xb), vz(ZTP + 3)), (ux(x3 - 4), vz(ZTP + 3)), (ux(x3 - 4), vz(ZBT + 8)), (ux(xb), vz(ZBT + 8))], 27.0, 4.0, D, r=1), cast([(ux(xb + 3.5), vz(ZTP + 1)), (ux(xb - 7), vz(ZTP + 1)), (ux(xb - 7), vz(ZSH)), (ux(xb + 3.5), vz(ZSH))], 29.0, 3.0, S, r=1), cast([(ux(xb + 1.5), vz(ZSH - 8)), (ux(xb - 5), vz(ZSH - 8)), (ux(xb - 5), vz(ZBT + 11)), (ux(xb + 1.5), vz(ZBT + 11))], 29.0, 3.0, S, r=1)]
    c = octa([(x3, 15), (x1, 1.2), (x1 - 2.5, 0), (x2 + 1.6, 0), (x2, 1.6)], O_, .7); p.append(c)
    for s in (1, -1):
        for q in ((604, 331), (603, 536)): g = CAM.at_y(*q, WSH - 2); w = gbox('cs', g[0] - 5, g[0] + 5, s * (WSH - 7), s * (WSH + 6), g[1] - 5, g[1] + 5) if s > 0 else gbox('cs', g[0] - 5, g[0] + 5, -(WSH + 6), -(WSH - 7), g[1] - 5, g[1] + 5); bevel(w, 1.6, 1); cut(c, w); p.append(gbox('cb', g[0] - 5.4, g[0] + 5.4, min(s * (WSH - 9), s * (WSH - 6.6)), max(s * (WSH - 9), s * (WSH - 6.6)), g[1] - 5.4, g[1] + 5.4)); mat(p[-1], B)
    # rear yoke with the same angled outline, open in the middle so the magazine seats against it
    y1, y2 = mmx(871, 430, WSH), mmx(886, 430, WSH); yk = octa([(y1, 1.4), (y1 - 1.6, 0), (y2 + 1.4, 0), (y2, 1.4)], D, .7); p.append(yk); p.append(octa([(y1 + .6, 3), (y1 - 1, 3), (y2 + 3.4, 1), (y2 + 1.0, 1)], S, 0) if False else None)
    ob = [(WTP + 1.5, ZTP + 1), (WSH + 1.4, ZSH + 1), (WSH + 1.4, ZSH - 34), (WSH - 8, ZSH - 34), (WSH - 8, ZSH - 3), (WTP - 4, ZTP - 6)]                 # olive shoulder caps on the yoke
    for s in (1, -1): p.append(loop_hull([[(x, s * y, z) for y, z in ob] for x in (y1 + 1.0, y2 - 1.0)], O_, 1.0))
    # bottom rail tying clamp, yoke and grip
    p += [cast(RP([(556, 602), (616, 592), (616, 632), (556, 641)], 17), 17.0, 3.4, S, r=1.5), cast(RP([(610, 586), (846, 552), (846, 592), (610, 633)], 14.5), 14.5, 5.0, D, r=1.5), cast(RP([(838, 556), (862, 552), (862, 592), (838, 597)], 16.5), 16.5, 3.4, O_, r=1.5)]
    for s in (1, -1): p += [tline((620, 607), (836, 573), 14.5, s), tline((616, 622), (836, 585), 14.5, s, B, .35)] + [h for q in ((572, 617), (604, 612)) for h in hexs(*R_(*q, 17), s, 17, 1.6)]
    xb1, xb2 = mmx(846, 545, 30), mmx(882, 545, 30); p.append(loop_hull([[(xb1, y, ZBT + 3) for y in (-14, 14)] + [(xb2, y, ZBT + 3) for y in (14, -14)], [(xb1 + 1, y, ZBT - 12) for y in (-13, 13)] + [(xb2 + 14, y, ZBT - 12) for y in (13, -13)]], D, 1.0))
    # spine closing the bay above the magazine
    p.append(bp([(ux(x2 + 4), vz(ZTP + 14)), (ux(y2 - 4), vz(ZTP + 14)), (ux(y2 - 4), vz(ZTP - 1)), (ux(x2 + 4), vz(ZTP - 1))], 17.0, 1.6, D, 0))
    return J('Frame', [o for o in p if o])

def build_mag():
    D, B, S, N2, N3, C, O_, BR = M['cage'], M['blk'], M['stl'], M['gy2'], M['gy3'], M['cop'], M['ol'], M['brs']; p = []
    xa, xb = mmx(664, 425, WSH) - .8, mmx(871, 430, WSH) + .8; q = [(WTP - 2, ZTP - 4), (WSH - 3.4, ZSH - 2), (WSH - 3.4, ZLO + 5), (WTP + 3, mmz(750, 536, 24))]
    full = q + [(-y, z) for y, z in q[::-1]]; T_ = 3.6; cx, cz = 0, (ZTP + ZBT) / 2
    inn = [(y - (T_ + .6) * (1 if y > 0 else -1), z - T_ * (1 if z > cz else -1)) for y, z in full]
    c = loop_hull([[(x, y, z) for y, z in full] for x in (xa, xb)], D, 1.0); hole = loop_hull([[(x, y, z) for y, z in inn] for x in (xa - 5, xb + 5)], D); cut(c, hole)
    F1, F2, F3 = Fac(q[0], q[1]), Fac((q[1][0], q[1][1]), (q[2][0] + .001, q[2][1])), Fac(q[2], q[3])
    W1 = [(677, 295), (757, 288), (754, 278), (805, 275), (826, 303), (820, 322), (808, 331), (781, 335), (769, 321), (692, 325), (675, 311)]; G1 = [(827, 268), (841, 267), (867, 331), (842, 333), (830, 323), (838, 305)]
    W2 = [(668, 362), (720, 357), (710, 372), (704, 378), (668, 380)]; G2 = [[(737, 367), (786, 362), (802, 400), (738, 408)], [(803, 362), (846, 357), (862, 386), (862, 394), (816, 400)]]
    G3 = [[(667, 535), (677, 506), (740, 499), (728, 526), (700, 534)], [(806, 520), (822, 498), (854, 489), (838, 515)]]; W3 = [(742, 527), (767, 490), (806, 484), (816, 488), (800, 515), (788, 521)]
    for s in (1, -1):
        for F, L in ((F1, [[(682, 281), (696, 280), (698, 285), (684, 286)], [(704, 334), (716, 333), (718, 338), (706, 339)], G1, W1]), (F2, [W2] + G2 + [[(866, 354), (882, 352), (882, 361), (868, 362)]]), (F3, G3 + [W3])):
            for w in L:
                for w_ in ([[(677, 295), (775, 287), (775, 321), (692, 325), (675, 311)], [(755, 278), (805, 275), (826, 303), (820, 322), (808, 331), (781, 335), (769, 321), (757, 316)]] if w is W1 else [w]): cut(c, F.pr(ro(F.px(w_), 3, 3), -26 if w in (W1, W2, W3) else -8, 5, s, B))
                p.append(F.rimq(ro(F.px(w), 3, 3), .02, s, M['edg'], .22))
        for F, L in ((F1, [G1]), (F2, G2), (F3, G3)):
            for w in L: Q = F.px(w); p += F.grid(Q, -1.6, s, M['mesh']) + [F.pr(Q, -T_ - .5, -T_ + .3, s, B)]
        for F, L in ((F1, [[(655, 275), (806, 262), (822, 262), (838, 300), (836, 306), (826, 320), (838, 336), (668, 350)]]), (F2, [[(722, 360), (880, 344), (880, 392), (668, 412), (668, 386), (712, 382)]])): p += [F.rimq(ro(F.px(w), 3), .05, s, M['edg'], .2) for w in L]
        p.append(strk([Vector(F2.P(xa, 0, .1, s)), Vector(F2.P(xb, 0, .1, s))], .7, S))
    p.append(c)
    # six copper-wound rounds on a carrier, two of them facing the windows
    R_c = 27.0; r = 13.4; zc = (q[0][1] + q[3][1]) / 2; spools = [(mmx(690, 310, 38), mmx(735, 310, 38)), (mmx(755, 305, 38), mmx(797, 305, 38))]
    fc = lambda F, A_, B_: ((A_[0] + B_[0]) / 2 - F.n[0] * (r + 5.4), (A_[1] + B_[1]) / 2 - F.n[1] * (r + 5.4)); cs = [fc(F1, q[0], q[1]), fc(F2, q[1], q[2]), fc(F3, q[2], q[3])]; u0, u1 = ux(xa - 3), ux(xb + 3)
    for y0, z0 in cs + [(-a, b) for a, b in cs]:
        p.append(xtube('rd', [(u0, 0), (u0, r - 4), (u1, r - 4), (u1, 0)], y0, vz(z0), B, 20))
        for a, b in spools:
            ua, ub = ux(a), ux(b); p += [xtube('cf', [(ua - 3, 0), (ua - 3, r - 1.4), (ua, r - .8), (ua, 0)], y0, vz(z0), S, 22), xtube('cf', [(ub, 0), (ub, r - .8), (ub + 3, r - 1.4), (ub + 3, 0)], y0, vz(z0), S, 22)]
            n = 14 if y0 > 0 else 9; w_ = (ub - ua) / n; pr = [(ua, 0)]
            for j in range(n): pr += [(ua + w_ * j + .02, r - .6), (ua + w_ * (j + .3), r), (ua + w_ * (j + .7), r), (ua + w_ * (j + .97), r - .6)]
            p.append(xtube('cw', pr + [(ub, 0)], y0, vz(z0), C, 22))
    for x in (xa - 2.2, (xa + xb) / 2, xb + 2.2): p.append(loop_hull([[(x + e, y * .93, cz + (z - cz) * .95) for y, z in inn] for e in (-1.4, 1.4)], B, .4))
    p.append(xtube('ax', [(ux(xa), 0), (ux(xa), 9), (ux(xb), 9), (ux(xb), 0)], 0, vz(zc), D, 24))
    # side handle: olive bar standing off the cage
    YH = 74.0; h0, h1 = mmx(701, 440, YH), mmx(926, 420, YH); k0 = mmx(664, 435, WSH + 1); k1 = mmx(936, 415, WSH + 6); zt, zb = mmz(705, 409, YH), mmz(705, 473, YH)
    pl = [(k0, WSH - 5), (h0, YH), (h1, YH), (k1, YH - 9), (k1, YH - 17), (h1 - 1, YH - 17), (xb + 3, WSH - 5), (xb + 10, WSH - 5), (h1 + 6, YH - 19), (h0 - 6, YH - 19), (h0 - 1, WSH - 5)]
    def ring(d): return [(x, y, 0) for x, y in ro([(a, b) for a, b in pl], 1.5, 1)]
    P_ = ro(pl, 2.4, 2); cxh = sum(a for a, _ in P_) / len(P_); lv = [(zb, 2.6), (zb + 2.6, 0), (zt - 2.6, 0), (zt, 2.6)]
    Q_ = lambda d: [(a - d * (1 if a > cxh else -1) * .5, b - (d if b > YH - 4 else 0)) for a, b in P_]
    p.append(loop_hull([[(a, b, z) for a, b in Q_(d)] for z, d in lv], O_, .5))
    for px in (734, 749, 887, 901): x = mmx(px, 440, YH); p.append(raw([(x + e, y, z) for e in (-1.2, 1.2) for y, z in ((YH - 16, zt + .1), (YH - 2.4, zt + .1), (YH + .25, zt - 2.6), (YH + .25, zb + 2.6), (YH - 2.4, zb - .1), (YH - 16, zb - .1))], [(0, 1, 2, 3, 4, 5), (6, 7, 8, 9, 10, 11)] + [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i) for i in range(6)], B))
    return J('Mag', [o for o in p if o])

def build_receiver():
    O_, OD, D, B, S, N2, N3, W, OR, CU = M['ol'], M['od'], M['dk'], M['blk'], M['stl'], M['gy2'], M['gy3'], M['wh'], M['org'], M['cop']; p = []; H_ = 24.0
    r = cast(RP([(882, 258), (1000, 251), (1244, 236), (1252, 332), (882, 350)], H_), H_, 3.4, O_, r=2); rd = RP([(884, 276), (1026, 263), (1040, 273), (1041, 300), (1028, 312), (884, 324)], H_); ca = RP([(1045, 262), (1112, 254), (1119, 260), (1117, 311), (1108, 318), (1046, 321)], H_); bd = RP([(1119, 252), (1141, 244), (1143, 318), (1119, 323)], H_)
    for s in (1, -1): sidecut(r, ro(rd, 6, 4), H_ - 3.4, s); sidecut(r, ca, H_ - 1.7, s); sidecut(r, bd, H_ - 1.7, s)
    p.append(r)
    for s in (1, -1):
        y = H_ - 3.4; p += [bp(ro(RP([(886, 278), (1024, 266), (1036, 274), (1037, 299), (1026, 309), (886, 322)], H_), 5, 3), .5, .2, OD, s * (y + .1)), rim(rd, H_ + .02, s), rim(ca, H_ + .02, s), bp(bd, .9, .3, D, s * (H_ - 1.4))]
        c = R_(975, 289, y); p += [bp(ro(RP([(958, 273), (1020, 268), (1030, 277), (1031, 297), (1020, 306), (958, 314)], y), 5, 3), .8, .3, D, s * (y + .5)), yc(c[0], c[1], 8.6, s, y, y + 2.2, N2, 32), yc(c[0], c[1], 7.0, s, y, y + 2.6, D, 32), yc(c[0], c[1], 4.6, s, y, y + 3.0, N3, 24), yc(c[0], c[1], 3.4, s, y, y + 3.2, D, 24)]
        p += [bp(RP([(932, 281 + k), (951, 279 + k), (951, 288 + k), (932, 290 + k)], y), 1.5, .4, M['btn'], s * (y + .8)) for k in (0, 21)]
        for a in (999, 1012): GL.append(bp(RP([(a - 5, 288), (a + 5, 287), (a + 5, 295), (a - 5, 296)], y + 1.4), .6, .25, M['lens'], s * (y + 1.5)))
        p += [gl(RP([(917 - (4 if k % 4 else 9), 281 + 3.4 * k), (917, 280.7 + 3.4 * k)], y), s, y + .75, .22, W) for k in range(11)] + [gl(RP([(917, 279), (917, 316)], y), s, y + .75, .25, W), tfit('SET', (893, 310), (902, 309), y + .7, s, W, 5)]
        g = R_(1079, 277, H_ - 1.7); em = emblem(g[0], g[1], 13.5, s, H_ - 1.6, W); bpy.data.objects.remove(em.pop()); p += em; p += [tfit('CITY ARMORY', (1055, 302), (1100, 299), H_ - 1.6, s, W, 9), tfit('MODEL 5-GRTL', (1059, 311), (1096, 309), H_ - 1.6, s, W, 5.5)]
        for q in ([(1142, 244), (1233, 236), (1241, 243), (1241, 272), (1148, 278)], [(1148, 284), (1241, 278), (1241, 310), (1229, 321), (1143, 319)]): p.append(bp(ro(RP(q, H_), 3), 2.4, 1.0, O_, s * (H_ + .4)))
        p += [yc(*R_(*q, H_ + 2.8), 1.1, s, H_ + 1, H_ + 2.95, B, 10) for q in ((1154, 271), (1232, 266), (1154, 292), (1232, 286))] + [tfit('MODEL: 8-06110', (1182, 270), (1226, 266), H_ + 2.8, s, W, 7), tfit('PROPERTY OF MILLS CITY', (1251, 313), (1300, 309), H_, s, W, 5.5)]
        for q in ((890, 268), (1110, 330)): p += hexs(*R_(*q, H_), s, H_, 1.6)
    # deck over the drum bay, upper stock arm, comb tube, ledges
    p += [cast(RP([(852, 222), (988, 212), (1030, 250), (1030, 262), (884, 268), (868, 242)], 20), 20.0, 4.0, O_, r=2), cast(RP([(984, 214), (1002, 206), (1002, 172), (1014, 163), (1026, 168), (1040, 204), (1296, 189), (1306, 200), (1294, 224), (1056, 234), (1048, 250), (1026, 252)], 17), 17.0, 3.6, O_, r=4), cast(RP([(1038, 182), (1284, 182), (1298, 192), (1296, 204), (1036, 210)], 11.5), 11.5, 5.0, O_, r=4), bp(RP([(1040, 180), (1064, 181), (1078, 203), (1078, 208), (1044, 208)], 12.4), 12.4, 1.2, D, 0)]
    p += [bp(RP([(1040, 225), (1250, 222), (1250, 246), (1040, 252)], 15), 15.0, .8, B, 0), cast(RP([(1236, 226), (1314, 218), (1310, 300), (1238, 306)], 22), 22.0, 3.0, S, r=2), cast(RP([(884, 326), (1230, 317), (1300, 305), (1300, 332), (1110, 338), (884, 352)], 25.6), 25.6, 2.2, O_, r=1.5), bp(RP([(886, 336), (1294, 318), (1294, 324), (886, 344)], 26), 26.0, .4, D, 0)]
    for s in (1, -1):
        c = R_(1019, 197, 17); p += [yc(c[0], c[1], 5.4, s, 14, 17.8, N3, 24), yc(c[0], c[1], 3.4, s, 14, 18.2, B, 20), yc(c[0], c[1], 2.0, s, 14, 18.5, N3, 6)]
        for q in ((903, 243), (963, 241)): c = R_(*q, 20); p += [yc(c[0], c[1], 4.0, s, 18, 20.6, N3, 20), yc(c[0], c[1], 2.4, s, 18, 21.0, B, 6)]
        p += [gl(RP(q, 20), s, 20.05, .35, OR) for q in ([(893, 233), (908, 232), (909, 236)], [(952, 229), (972, 228)], [(953, 233), (970, 232)], [(975, 235), (976, 250)], [(914, 237), (915, 252)])]
    return J('Receiver', [o for o in p if o])

def build_stock():
    O_, OD, D, B, N2, N3, W, R, S = M['ol'], M['od'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['wh'], M['rub'], M['stl']; p = []; H_ = 22.0
    k = cast(RP([(900, 350), (1300, 328), (1299, 440), (1120, 516), (1000, 574), (858, 594), (858, 560), (992, 538), (978, 490), (948, 468), (946, 432), (952, 376), (900, 378)], H_), H_, 4.4, O_, r=8)
    th = RP([(1007, 378), (1014, 353), (1028, 345), (1092, 341), (1107, 352), (1110, 386), (1098, 412), (1064, 429), (1030, 421), (1012, 403)], H_); ds = RP([(1002, 384), (1009, 346), (1030, 338), (1100, 336), (1117, 352), (1118, 394), (1102, 430), (1066, 450), (1028, 442), (1008, 418)], H_)
    pk = [RP(q, H_) for q in ([(1187, 412), (1205, 393), (1221, 418), (1203, 437)], [(1160, 437), (1178, 418), (1195, 446), (1177, 462)])]; cr = RP([(1300, 386), (1300, 392), (1184, 490), (1178, 492), (1180, 484)], H_)
    for s in (1, -1):
        sidecut(k, ro(ds, 9, 4), H_ - 4.0, s); sidecut(k, cr, H_ - 1.7, s)
        for q in pk: sidecut(k, q, H_ - 8, s)
    pcut(k, ro(th, 9, 4)); p.append(k); st = RP([(958, 382), (984, 380), (1036, 536), (1013, 547), (1008, 545)], H_)
    for s in (1, -1):
        p += [rim(ds, H_ + .02, s), bp(ro(st, 3), 1.8, .7, D, s * (H_ + .1))] + [bp(q, .5, .1, B, s * (H_ - 7.8)) for q in pk] + [rim(q, H_ + .02, s, S, .5) for q in pk]
        c = R_(1190, 428, H_); p += [yc(c[0], c[1], 2.4, s, H_ - 8, H_ + .8, N3, 16), bp(RP([(1180, 418), (1188, 412), (1204, 437), (1196, 445)], H_), 2.4, .6, N2, s * (H_ - 1.4))]
        for q in ((975, 396), (1017, 528)): c = R_(*q, H_ + 1.9); p += [yc(c[0], c[1], 5.2, s, H_, H_ + 2.4, N3, 24), yc(c[0], c[1], 3.6, s, H_, H_ + 2.7, D, 20), yc(c[0], c[1], 2.0, s, H_, H_ + 3.0, N3, 6)]
        c = R_(1281, 402, H_); p += [yc(c[0], c[1], 4.4, s, H_ - 1, H_ + .6, N3, 20), yc(c[0], c[1], 2.4, s, H_ - 1, H_ + .9, B, 6)]
        p += [rim(RP([(1125, 358), (1157, 354), (1157, 376), (1125, 381)], H_), H_ + .05, s, W, .3), plt(RP([(1133, 361), (1140, 375), (1127, 377)], H_), s, H_ + .1, W, .12)] + [gl(RP([(1141, 361 + 4 * j), (1154 - 5 * (j == 2), 359.5 + 4 * j)], H_), s, H_ + .05, .3, W) for j in range(3)] + [tfit('INSPECT BEFORE LOADING', (1249, 341), (1291, 337), H_, s, W, 5), tfit('EXPLOSIVE ROUNDS', (1262, 348), (1291, 346), H_, s, W, 5)]
        p += [tline((1116, 350), (1296, 339), H_, s), tline((862, 578), (995, 557), H_, s)] + [bx(R_(a, 449, H_)[0] - 1, R_(a, 449, H_)[0] + 1, *yb(s, H_ - 2, H_ + 1), R_(a, 445, H_)[1], R_(a, 456, H_)[1], N3, .3) for a in (1068,)]
    # butt: steel shoe + ribbed rubber pad
    bt = cast(RP([(1294, 184), (1326, 181), (1352, 194), (1361, 218), (1337, 446), (1318, 458), (1284, 457), (1276, 446), (1296, 420), (1312, 300), (1314, 214)], 24), 26.0, 5.6, R, r=6); p.append(bt)
    for a in (0, 9, 17): p.append(cast(RP([(1306 + a, 190), (1310 + a, 189), (1320 + a, 220), (1318 + a, 300), (1299 + a, 440), (1296 + a, 452), (1292 + a, 452), (1296 + a, 430), (1314 + a, 300), (1315 + a, 222)], 25), 26.7, 4.6, B if a == 9 else R, r=2))
    return J('Stock', [o for o in p if o])

def build_sights():
    G, D, B, N2, N3 = M['opt'], M['dk'], M['blk'], M['gy2'], M['gy3']; p = []; H_ = 17.0
    o = cast(RP([(922, 106), (930, 100), (978, 100), (988, 109), (986, 132), (993, 158), (993, 204), (884, 204), (888, 182), (920, 146)], H_), H_, 3.6, G, r=5); a, b = mmz(925, 106, H_), mmz(921, 151, H_)
    w = gbox('ow', mmx(1010, 120, 0), mmx(860, 120, 0), -12.4, 12.4, b, a - 3); bevel(w, 3.0, 2); cut(o, w); nt = RP([(924, 208), (926, 184), (945, 181), (948, 208)], H_)
    for s in (1, -1): sidecut(o, ro(nt, 2.5), 11, s)
    p.append(o); x = mmx(926, 125, H_); GL.append(bx(ux(x) + 5, ux(x) + 5.8, -12.6, 12.6, vz(a - 2.8), vz(b - .2), M['lens2'], .1)); fr = bx(ux(x) + 1.6, ux(x) + 5, -14, 14, vz(a - 1.6), vz(b - 1.6), B, .6); w = gbox('of', x + 9, x - 9, -10.4, 10.4, b + 1.6, a - 5); bevel(w, 2.4, 2); cut(fr, w); p.append(fr)
    p += [cast(RP([(827, 166), (837, 158), (908, 152), (908, 204), (827, 205)], 15.5), 15.5, 3.4, G, r=4), bp(RP([(806, 196), (996, 190), (1000, 210), (806, 214)], 13), 13.0, 1.2, D, 0)]
    for s in (1, -1):
        p += [tline((834, 188), (884, 184), 15.5, s, B, .4), bp(RP([(856, 194), (875, 193), (875, 200), (856, 201)], 15.5), .8, .2, B, s * 15.3)]
        for q in ((897, 193), (972, 189)): c = R_(*q, H_); p += [yc(c[0], c[1], 3.4, s, H_ - 1, H_ + .7, N3, 20), yc(c[0], c[1], 1.8, s, H_ - 1, H_ + 1, B, 6)]
        p += [bx(R_(928 + 5 * i, 196, 11)[0], R_(931 + 5 * i, 196, 11)[0], *yb(s, 10.5, 13.4), R_(930, 188, 11)[1], R_(930, 204, 11)[1], N3, .2) for i in range(4)]
    return J('Sights', [o for o in p if o])

def build_all():

    materials(); W_ = lambda n, a, b, sd, **k: wornH('at4_' + n, a, b, **{**dict(metal=.85, rough=.42, wear='#b4b1a8', edge=1.4, scratch=.35, dirt=.8, patch=.15, pits=.0, rust=.0), **k}, seed=sd)
    M['ol'] = W_('ol', '#6c684a', '#605c42', 77201, metal=.25, rough=.5, wear='#c4c0b2', edge=3.4, patch=.25, dirt=1.1, scratch=.3); M['od'] = W_('od', '#4a4834', '#3f3d2c', 77202, metal=.25, rough=.55); M['stl'] = W_('stl', '#8f8d89', '#7b7975', 77203, metal=1.0, rough=.3, wear='#cfccc6', edge=1.8, dirt=1.1); M['cage'] = W_('cage', '#777570', '#65635f', 77204, metal=.7, rough=.38, wear='#b9bcc0', edge=1.8)
    M['dk'] = W_('dk', '#6d6a65', '#595652', 77205, rough=.42, wear='#a19d96'); M['blk'] = W_('blk', '#191817', '#121110', 77206, metal=.5, rough=.55, wear='#4a4843', edge=.6); M['gy2'] = W_('gy2', '#75726c', '#625f5a', 77207); M['gy3'] = W_('gy3', '#87847e', '#74716b', 77208, rough=.34, wear='#d3cfc6'); M['edg'] = W_('edg', '#8a8677', '#7a7668', 77209, metal=.6, edge=.3)
    M['rub'] = W_('rub', '#4a4845', '#3d3b39', 77210, metal=0, rough=.66, wear='#5c5a60', edge=.6, scratch=.1); M['opt'] = W_('opt', '#77736b', '#68645d', 77211, metal=.2, rough=.55, wear='#a9a59b', dirt=.6); M['mesh'] = W_('mesh', '#8a7c6c', '#75685a', 77212, metal=.9, rough=.4); M['cop'] = W_('cop', '#9c6f58', '#74503f', 77213, metal=1.0, rough=.32, wear='#eaa878', edge=1.0, dirt=.8); M['btn'] = W_('btn', '#7a5a42', '#664a36', 77215, metal=.4); M['org'] = wornH('at4_org', '#c89a3a', '#b08430', metal=0, rough=.6, wear='#d8b070', edge=.3, seed=77214)
    energy('lens', '#ffab1c', 3.0); energy('lens2', '#39424a', .15); O = {}

    for n, f in (('Brake', build_brake), ('Shroud', build_shroud), ('Frame', build_frame), ('Receiver', build_receiver), ('Mag', build_mag), ('Stock', build_stock), ('Sights', build_sights)): O[n] = f(); O[n].name = n
    O['Trigger'] = join('Trigger', [bp(ro([(R_(934, 380, 4)[0], R_(944, 334, 22)[1]), (R_(962, 380, 4)[0], R_(944, 334, 22)[1])] + RP([(963, 394), (951, 432), (944, 432), (948, 402), (938, 388)], 4), 3), 4.0, 1.2, M['dk'], 0)])
    O['RecoilSlide'] = join('RecoilSlide', [cast(RP([(988, 170), (1000, 164), (1008, 172), (1008, 206), (988, 206)], 8), 8.0, 2.2, M['dk'], r=2)] + [bp(RP([(990, 176 + 8 * j), (1006, 175 + 8 * j), (1006, 179 + 8 * j), (990, 180 + 8 * j)], 8), .9, .3, M['gy3'], s * 8.2) for j in range(3) for s in (1, -1)])
    xg = mmx(700, 310, 30); O['Grenade'] = join('Grenade', [xtube('gn', [(ux(xg), 0), (ux(xg), 8), (ux(xg) + 10, 17), (ux(xg) + 24, 20), (ux(xg) + 60, 20), (ux(xg) + 60, 0)], 0, vz(-70), M['cop'], 28), xtube('gk', [(ux(xg) + 60, 0), (ux(xg) + 60, 20.6), (ux(xg) + 66, 20.6), (ux(xg) + 66, 0)], 0, vz(-70), M['brs'], 28)])
    if GL: O['Glow'] = join('Glow', GL); GROUPS['attach'].append('Glow')
    tri_report(O); par = {n: 'Frame' for n in O if n != 'Frame'}; pv = lambda a, b, y=0: P3(*R_(a, b, y))
    return finish(O, 'AllTrusted', par, {'Mag': pv(770, 430), 'Trigger': pv(946, 374), 'RecoilSlide': pv(998, 190), 'Grenade': pv(730, 430)})


