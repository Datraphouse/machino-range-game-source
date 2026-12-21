# DEAD CROW HUNTER v2 parts (exec'd by build_dch.py). Traced on the photo (grids dch_g1..g6); every side coordinate is written in photo px
# and levelled by T(): the photo shears the gun up 0.077 px per px, so v' = v + K (u - 40). Own runes, moon chart, thunderbird seal.
# Moving: Trigger, Mag, RecoilBolt (gold fan plate in the port). Glow* purple, Glow2* the eye, Plasma* self-lit tubes.
import textwrap
_gf = open(os.path.join(_d, 'gry_parts.py'), encoding='utf8').read()
exec(_gf.split('\nCS = [')[0])
exec(textwrap.dedent(_gf[_gf.index('    def tiled('):_gf.index("    tiled('ebk'")]))
exec(textwrap.dedent(_gf[_gf.index('    def plasma('):_gf.index("    plasma('pls'")]))
K, BV = .077, 380
def T(*P): return [(p[0], p[1] + K * (p[0] - 40)) + tuple(p[2:]) for p in P]
def T1(u, v): return (u, v + K * (u - 40))
def leaf(a, b, w, s, y, m, h=1.6, prof=((0, .25), (.12, .7), (.35, 1), (.65, .95), (.85, .6), (1, .04)), bend=0.0):      # ridged feather from a to b, w px wide
    a, b = T(a, b); L = math.hypot(b[0] - a[0], b[1] - a[1]); tx, ty = (b[0] - a[0]) / L, (b[1] - a[1]) / L; nx, ny = -ty, tx
    bm = bmesh.new(); R = []
    for t, f in prof:
        o = bend * math.sin(math.pi * t) * w; cu, cv = a[0] + tx * L * t + nx * o, a[1] + ty * L * t + ny * o
        R.append([bm.verts.new((X(cu + nx * w * .5 * f * e), s * (y + g), Z(cv + ny * w * .5 * f * e))) for e, g in ((-1, -.5), (-.8, h * .45 * f), (0, h * f), (.8, h * .45 * f), (1, -.5))])
    for P_, Q_ in zip(R, R[1:]):
        for j in range(4): bm.faces.new((P_[j], P_[j + 1], Q_[j + 1], Q_[j]))
    bm.normal_update()
    for fc in bm.faces:
        if fc.normal.y * s < 0: fc.normal_flip()
    return mat(mk('lf', bm), m)
def limb(P_, m, seg=16, y=0.0, n=0):                                        # organic tube in the side plane: (u, v, r across, half-width y) px
    P_ = T(*P_)
    if n:
        C = [P_[0]] + P_ + [P_[-1]]; Q_ = []
        for i in range(1, len(C) - 2):
            for k in range(n):
                t = k / n; Q_.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(*C[i - 1:i + 3])))
        P_ = Q_ + [P_[-1]]
    bm = bmesh.new(); R = []
    for i, (u, v, rn, ry) in enumerate(P_):
        a, b = P_[max(0, i - 1)], P_[min(len(P_) - 1, i + 1)]; L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
        R.append([bm.verts.new((X(u + nx * rn * math.cos(q)), y + max(.05, ry) * MMPX * math.sin(q), Z(v + ny * rn * math.cos(q)))) for q in [2 * math.pi * j / seg for j in range(seg)]])
    for A, B_ in zip(R, R[1:]):
        for j in range(seg): bm.faces.new((A[j], A[(j + 1) % seg], B_[(j + 1) % seg], B_[j]))
    bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = mk('lb', bm)
    for f in o.data.polygons: f.use_smooth = len(f.vertices) == 4
    return mat(o, m)
def dome(P_, s, y, m, h, n=4):                                              # faceless cabochon over an outline (levelled coords)
    cu, cv = sum(p[0] for p in P_) / len(P_), sum(p[1] for p in P_) / len(P_); bm = bmesh.new(); R = []
    for k in range(n):
        a = math.pi / 2 * k / n; R.append([bm.verts.new((X(cu + (u - cu) * math.cos(a)), s * (y + h * math.sin(a)), Z(cv + (v - cv) * math.cos(a)))) for u, v in P_])
    R.insert(0, [bm.verts.new((X(u), s * (y - 1), Z(v))) for u, v in P_]); t = bm.verts.new((X(cu), s * (y + h), Z(cv))); q = len(P_)
    for A, B_ in zip(R, R[1:]):
        for j in range(q): bm.faces.new((A[j], A[(j + 1) % q], B_[(j + 1) % q], B_[j]))
    for j in range(q): bm.faces.new((R[-1][j], R[-1][(j + 1) % q], t))
    bm.faces.new(R[0]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = mk('dm', bm)
    for g in o.data.polygons: g.use_smooth = len(g.vertices) < 5
    return mat(o, m)
def trim(o, u1=1339.5, v0=301.5, u0=1046):                                  # cut bandage ends flush with the stock
    for x in o:
        bm = bmesh.new(); bm.from_mesh(x.data)
        for co, no in (((X(u1), 0, 0), (-1, 0, 0)), ((X(u0), 0, 0), (1, 0, 0)), ((0, 0, Z(v0)), (0, 0, 1))):
            bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=co, plane_no=no, clear_outer=True)
        bm.to_mesh(x.data); bm.free()
    return [x for x in o if len(x.data.polygons)]
def gemr(u, v, r, s, y, ring=True):                                         # cabochon sapphire in a stepped gold collar
    u, v = T1(u, v); o = [yc(u, v, (r + 3.4) * MMPX, s, y - 1.5, y + 1.2, M['gld'], 26), yc(u, v, (r + 1.2) * MMPX, s, y - 1.5, y + 1.7, M['gdk'], 24)] if ring else []
    return o + [dome(circ2(u, v, r, 22), s, y + 1.5, M['sap'], r * MMPX * .55, 5)]
def offs(P_, d):                                                            # polyline moved sideways by d px
    o = []
    for i, p in enumerate(P_):
        a, b = P_[max(0, i - 1)], P_[min(len(P_) - 1, i + 1)]; L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; o.append((p[0] - (b[1] - a[1]) / L * d, p[1] + (b[0] - a[0]) / L * d))
    return o
def braid(P_, amp, s, y, m, n=3, per=26, w=.8, h=.5):                       # plaited strands following a path (levelled coords)
    q = dens(P_, 12); L = [0]
    for a, b in zip(q, q[1:]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    N_ = max(8, int(L[-1] / 2.6)); R_ = []; j = 0
    for k in range(N_ + 1):
        l = L[-1] * k / N_
        while j < len(q) - 2 and L[j + 1] < l: j += 1
        t = (l - L[j]) / max(1e-6, L[j + 1] - L[j]); d = math.hypot(q[j + 1][0] - q[j][0], q[j + 1][1] - q[j][1]) or 1; R_.append((q[j][0] + (q[j + 1][0] - q[j][0]) * t, q[j][1] + (q[j + 1][1] - q[j][1]) * t, -(q[j + 1][1] - q[j][1]) / d, (q[j + 1][0] - q[j][0]) / d, l))
    return [ribbon([(u + nx * amp * math.sin(6.283 * (l / per + i / n)), v + ny * amp * math.sin(6.283 * (l / per + i / n))) for u, v, nx, ny, l in R_], w, s, y + .06 * i, m, h) for i in range(n)]
def strap(P_, w, s, y, base, edge, br=None, n=3, per=26, t=1.4, bw=.8, f=.30):      # bandage strip: body, raised selvedges, plaited middle
    P_ = cr2(T(*P_), 5) if len(P_) > 2 else dens(T(*P_), 8); A, B_ = offs(P_, -w / 2), offs(P_, w / 2); o = [plt(A + B_[::-1], s, y, base, t)]
    for e in (-.40, .40): o.append(ribbon(offs(P_, w * e), w * .17 * MMPX, s, y + t, edge, .5))
    return trim([x for x in o + (braid(P_, w * f * .8, s, y + t, br, n, per, bw) if br else []) if x]) if y > 26.9 else o
RN = {'u': (((0, 1), (0, 0), (.8, .25), (.8, 1)),), 'i': (((.2, 0), (.2, 1)),), 'r': (((.7, 0), (.2, .5), (.8, .7)), ((.1, 0), (.1, 1))), 'd': (((0, 0), (0, 1)), ((1, 0), (1, 1)), ((0, 0), (1, .75)), ((1, 0), (0, .75))), 'h': (((0, 0), (0, 1)), ((.8, 0), (.8, 1)), ((0, .3), (.8, .65))), 'g': (((0, 0), (.9, 1)), ((.9, 0), (0, 1))), 'o': (((0, 1), (.8, .4), (.4, 0), (0, .4), (.8, 1)),), 'a': (((0, 0), (0, 1)), ((0, 0), (.7, .3)), ((0, .3), (.7, .6))), 't': (((.1, 0), (.1, 1)), ((.1, .25), (.75, .5), (.1, .75))), 'f': (((0, 0), (0, 1)), ((0, .4), (.8, 0)), ((0, .7), (.8, .3))), 'y': (((.4, 0), (.4, 1)), ((0, .35), (.4, .15), (.8, .35), (.4, .55), (0, .35)))}
def runes(txt, u0, u1, v, h, s, y, m, w=1.5):
    st = (u1 - u0) / len(txt); return [ribbon([(u0 + st * (k + .12 + .66 * a), v - h / 2 + h * b) for a, b in q], w, s, y, m, .55) for k, c in enumerate(txt) if c in RN for q in RN[c]]
def G_M(): return M['gmo']
def moon(u, v, r, ph, s, y, m):                                             # engraved moon: ring plus lit part (ph -1 thin .. 1 full)
    A = [(u - r * math.sin(t), v - r * math.cos(t)) for t in [math.pi * k / 12 for k in range(13)]]; B_ = [(u + r * ph * math.sin(t), v - r * math.cos(t)) for t in [math.pi * k / 12 for k in range(13)]]
    return [ribbon(cl(circ2(u, v, r, 26)), .5, s, y, m, .3), plt(A + B_[::-1][1:-1], s, y, G_M(), .3)]
def star4(u, v, r, s, y, m, n=4): return [ribbon([(u - r * math.cos(a), v - r * math.sin(a)), (u + r * math.cos(a), v + r * math.sin(a))], .5, s, y, m, .3) for a in [math.pi * k / n + .2 for k in range(n)]]

SH = [(9, 301), (18, 305), (25, 314), (29, 329), (30.5, 346), (30.5, 392)]   # arched shroud half section
CU = [(10.5, 298), (20, 302), (27.2, 312), (31.2, 328), (32.6, 346), (32.6, 358)]
def build_barrel():
    B, G, GD, N3, H, SI = M['blk'], M['gld'], M['gdk'], M['gy3'], M['hot'], M['sil']; p = []
    p += [lathe_('b1', [(48, 0), (48, 19), (170, 19), (170, 0)], BV, M['gy2'], 40), lathe_('b2', [(56, 11), (36, 11), (36, 19), (38, 21), (48, 21), (50, 19), (56, 19), (56, 11)], BV, G, 40), lathe_('b3', [(44, 0), (44, 11.4), (46, 11.4), (46, 0)], BV, M['drk'], 24)]
    for k in range(4):                                                      # glowing plait wound round the barrel between silver lines
        for d in (1, -1):
            f = lambda t, o=0: k * math.pi / 2 + d * (1.35 * math.sin((t + .0) * math.pi * 1.5) + o); U_ = [j / 26 for j in range(27)]
            p.append(skinline([(54 + 106 * t, f(t)) for t in U_], BV, 19.2, H, .62, 6)); p.append(skinline([(54 + 106 * t, f(t, .17)) for t in U_], BV, 19.0, SI, .34))
    p += [lathe_('c1', [(168, 0), (168, 26), (171, 29), (182, 29), (186, 27), (186, 0)], BV, G, 12), lathe_('c2', [(184, 0), (184, 26), (226, 26), (226, 0)], BV, B, 28), lathe_('c3', [(204, 25), (204, 27), (207, 27), (207, 25), (204, 25)], BV, GD, 28)]
    p += [bp(T((216, 302), (270, 298), (300, 330), (300, 436), (242, 440), (222, 428), (208, 400), (216, 394)), 24, 4, B, 0), bp(T((224, 318), (300, 316), (300, 382), (224, 388)), 29, 4, B, 0), bp(T((206, 396), (300, 388), (300, 420), (226, 424)), 27, 5, B, 0), bp(T((198, 398), (206, 397), (212, 414), (232, 436), (230, 442), (218, 438), (200, 412)), 17, 1.6, G, 0)]
    p.append(limb([(201, 283, 3.8, 3.8), (200, 276, 4.4, 4.2), (207, 271, 4.8, 4.4), (218, 270, 5, 4.6), (228, 275, 5, 4.6), (230, 286, 5, 4.6), (224, 295, 5, 4.6), (212, 298, 5, 4.6), (204, 304, 4.6, 4.4), (202, 314, 4.4, 4.4), (207, 326, 4.6, 5), (211, 344, 5, 6)], G, 12, 0, 4))
    for s in (1, -1): p += [ribbon(T((236, 326), (290, 322)), .9, s, 29, G, .5), ribbon(T((236, 376), (290, 372)), .9, s, 29, G, .5)] + hexs(*T1(244, 352), s, 29, 2.6)
    return J('Barrel', [q for q in p if q])

def build_shroud():
    B, G, GD, EB, N2, H = M['blk'], M['gld'], M['gdk'], M['drk'], M['gy2'], M['hot']; p = []
    p.append(bp([(288, 346), (720, 346), (720, 462), (600, 462), (560, 448), (330, 450), (300, 438), (288, 415)], 30, 2, B, 0))
    for a, b in ((264, 374), (458, 562)):                                   # two engraved cuffs with gold hoops
        p.append(xpr(CU, a, b, B, .6)); c = (a + b) / 2; f = lambda u, v: sk(CU, v)
        hoop = lambda u0, u1, d: p.append(xpr([(w + d, v - d * .8) for w, v in CU], u0, u1, G, .5))
        hoop(a, a + 7, 1.6); hoop(a + 16, a + 21, 1.0); hoop(b - 7, b, 1.6); hoop(b - 20, b - 15, 1.0)
        for s in (1, -1):
            D_ = []; m0, m1, V0, V1 = a + 23, b - 22, 305, 357; W_ = (m1 - m0) / 2; c = (m0 + m1) / 2; H_ = V1 - V0; PT = lambda q: [(c + W_ * x_, V0 + H_ * z_) for x_, z_ in q]
            if a < 300: L_ = [[(-1, .0), (0, .58), (1, .0)], [(-1, .22), (-.36, .60), (0, .84), (.36, .60), (1, .22)], [(-1, .44), (-.66, .64), (-.16, .97)], [(1, .44), (.66, .64), (.16, .97)], [(-1, .66), (-.5, 1)], [(1, .66), (.5, 1)], [(-.62, .0), (0, .36), (.62, .0)], [(-.26, .0), (0, .15), (.26, .0)], [(-1, .86), (-.8, 1)], [(1, .86), (.8, 1)]]
            else: L_ = [[(-1, .0), (1, .9)], [(1, .0), (-.1, .5)], [(-.34, .6), (-1, .9)], [(-1, .22), (-.42, .48), (-1, .72)], [(1, .2), (.42, .45), (1, .7)], [(-.6, .0), (0, .27), (.6, .0)], [(-.75, 1), (-.1, .70), (.6, 1)], [(-.35, 1), (-.08, .87), (.2, 1)], [(-.22, .0), (0, .1), (.22, .0)], [(-1, .45), (-.82, .48)], [(1, .42), (.82, .45)]]
            for q in L_: D_.append(ribbon(dens(PT(q), 8), 2.5, s, 5, G, .7))
            p += [drape(x, f, 5) for x in D_ if x]
    IN = [(w - 2.2, v + 3) for w, v in SH]                                   # purple slot window between the cuffs
    p += [xpr(IN, 372, 460, H, .2), xpr(SH, 372, 380, B, .5), xpr(SH, 452, 460, B, .5), xpr([(9, 301), (18, 305), (25, 314), (25, 318)], 376, 456, B, .4), xpr([(30.5, 346), (30.5, 360)], 376, 456, B, .4)]
    for k in range(5): p.append(xpr(SH, 391.5 + 12.2 * k, 397 + 12.2 * k, B, .5))
    p += [xpr([(8, 311), (17, 314), (24, 322), (28, 336), (29, 352)], 560, 664, B, 1.2), xpr([(8, 319), (14, 321), (19, 328), (22, 345), (22, 360)], 660, 760, B, .8)]
    LP = T((286, 380), (640, 352), (630, 380), (622, 420), (600, 415), (560, 409), (520, 411), (420, 420), (334, 431), (312, 428), (296, 415), (287, 398))
    for s in (1, -1):
        p += [ribbon(T((290, 372), (648, 344)), 4.2, s, 30, G, 1.5), ribbon(T((290, 372), (648, 344)), .8, s, 31.4, GD, .5), ribbon(T((376, 296), (376, 328), (478, 320), (478, 296)), 2.2, s, 30.6, G, 1.4), ribbon(T((562, 298), (564, 315), (690, 305)), 2.2, s, 30, G, 1.4), ribbon([(290, 354), (290, 388)], 2.4, s, 30, G, 1.4)]
        p += [plt(LP, s, 30, EB, .9), ribbon(cl(LP), 2.6, s, 30.6, G, 1.5)] + runes('uirdhigoaudoatyfirhagy', 298, 650, 371, 25, s, 30, G)
        y = 30.9; p += star4(*T1(302, 389), 6, s, y, G) + star4(*T1(317, 401), 4, s, y, G, 2) + star4(*T1(312, 414), 4.5, s, y, G, 3) + star4(*T1(393, 375), 3, s, y, G, 2) + star4(*T1(394, 414), 3, s, y, G, 3)
        p += [ribbon(cl(circ2(*T1(359, 399), 20.5, 30)), .6, s, y, G, .35), ribbon(T((312, 414), (317, 401), (331, 382)), .5, s, y, G, .3), ribbon(T((317, 401), (349, 401), (367, 406), (382, 411)), .5, s, y, G, .3), ribbon(T((340, 382), (358, 388), (381, 396)), .5, s, y, G, .3)]
        p += moon(*T1(412, 394), 15, -.45, s, y, G) + moon(*T1(450, 391), 15.5, -.05, s, y, G) + moon(*T1(488, 388), 15.5, .62, s, y, G) + [ribbon(T((511, 367), (511, 407)), 1.1, s, y, G, .3)]
        for u, v in ((331, 382), (349, 401), (358, 388), (367, 406), (333, 423), (430, 393), (432, 371), (470, 374), (479, 367), (470, 409), (484, 408), (505, 372), (505, 406), (435, 408), (450, 411)): p.append(plt(circ2(*T1(u, v), 1.3, 6), s, y, G, .3))
        for t, v, z in (('THUNDERBIRD //', 371, 9.6), ('SACRED ARSENAL', 380.5, 7), ('STORM RIFLE 01', 389, 7), ('COSMIC ALIGNMENT', 397.5, 7)): p.append(btxt(t, 520 + (40 if z > 8 else 34), v + K * 520, z, s, y, G, 0, .86, .03))
        p += runes('y', 616, 628, 406, 13, s, y, G, .6) + runes('g', 606, 618, 425, 14, s, y, G, .6) + runes('d', 599, 611, 448, 12, s, y, G, .6)
    return J('Shroud', [q for q in p if q])

def wrap(q, s, m, e, br=None, t=1.7, n=3, per=24):                           # bandage round the fore-grip: q = top-left, top-right, bottom-right, bottom-left
    q = T(*q); mid = lambda a, b, f=.5: (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); o = [plt(q, s, 25.5, m, t)]
    for f in (.09, .91): o.append(ribbon(dens([mid(q[0], q[1], f), mid(q[3], q[2], f)], 6), 1.7, s, 25.5 + t, e, .5))
    if br: o += braid([mid(q[0], q[1]), mid(q[3], q[2])], abs(q[1][0] - q[0][0]) * .26, s, 25.5 + t, br, n, per, .9)
    return o
def build_under():
    B, G, GD, EB, N2, H, CL, SI, CO, PU = M['blk'], M['gld'], M['gdk'], M['drk'], M['gy2'], M['hot'], M['clo'], M['sil'], M['cop'], M['pud']; p = []
    W0 = T((242, 439), (330, 431), (386, 519), (326, 528), (274, 474)); p += [bp(W0, 24, 5, B, 0), bp(T((284, 437), (330, 431), (384, 518), (362, 521)), 26.5, 1.2, EB, 0)]
    p.append(bp(T((562, 412), (610, 420), (646, 440), (649, 455), (641, 475), (622, 493), (556, 500), (578, 470), (584, 445)), 26, 5, B, 0)); p.append(bp(T((300, 436), (640, 412), (640, 430), (320, 450)), 22, 2, N2, 0))
    for y in (13, -13):                                                     # glowing tubes: plasma body, bright core strips, copper collars
        for v, r, a, b in ((466, 9.5, 320, 574), (500, 12, 350, 574)):
            p += [lathe_('t1', [(a, 0), (a, r), (b, r), (b, 0)], v, M['pls'], 22, y), lathe_('t3', [(b - 34, r + .2), (b - 34, r + 2), (b - 30, r + 2), (b - 30, r + .2), (b - 34, r + .2)], v, CO, 22, y), lathe_('t4', [(b - 14, 0), (b - 14, r + 2.6), (b, r + 2.6), (b, 0)], v, CO, 22, y)]
            for q in (-1, 1): p.append(mat(tube_path('ts', [Vector((X(u), y + (1 if y > 0 else -1) * r * MMPX * .93, Z(v + q * r * .36))) for u in (a + 2, b - 36)], .8, H, 6), H))
    p += [bp([(330, 478), (580, 478), (580, 488), (330, 488)], 8, 1, N2, 0), bp([(330, 516), (575, 516), (575, 534), (360, 534)], 17, 2, N2, 0)]
    WS = (((327, 433), (364, 431), (422, 513), (385, 517), PU, SI, H), ((394, 428), (421, 426), (451, 510), (423, 513), CL, CL, None), ((420, 427), (448, 423), (480, 507), (450, 511), CL, CL, None), ((447, 424), (465, 422), (486, 505), (477, 507), CL, SI, SI), ((479, 420), (503, 418), (508, 504), (483, 508), PU, CL, H), ((510, 417), (540, 414), (560, 498), (522, 501), CL, CL, SI))
    for a, b, c, d, m, e, br in WS:
        for s in (1, -1): p += wrap((a, b, c, d), s, m, e, br)
        c, d = T(c, d); z = (c[1] + d[1]) / 2; p.append(bp([(d[0], z - 8), (c[0], z - 8), (c[0], z + 1), (d[0], z + 1)], 26.6, 1.4, m, 0))
    for s in (1, -1):
        for u0 in (296, 322): p += braid(T((u0, 440), (u0 + 50, 518)), 5, s, 26.5, N2, 3, 22, .9)
        p += area(T((590, 425), (636, 442), (636, 468), (612, 488), (586, 490), (592, 455)), s, 26, N2, 9, .9, 4)
    return J('Under', [q for q in p if q])

WP = ((1008, 240, 1146, 231), (1004, 257, 1128, 260), (998, 273, 1110, 283), (988, 290, 1090, 306), (972, 304, 1066, 330), (954, 318, 1040, 350), (936, 331, 1012, 369), (914, 343, 980, 384), (888, 354, 946, 397), (862, 364, 912, 409))
WS_ = ((842, 372, 871, 419), (822, 377, 848, 424), (806, 380, 829, 429), (790, 383, 808, 432), (775, 386, 786, 435), (760, 388, 763, 437), (745, 390, 741, 438), (729, 392, 719, 440), (714, 394, 699, 441), (699, 396, 677, 441))
SPAR = ((694, 392), (740, 387), (790, 378), (840, 365), (890, 345), (930, 324), (962, 300), (982, 273), (992, 250), (998, 235))
def build_wing():
    B, G, GD, H, EB = M['fth'], M['gld'], M['gdk'], M['hot'], M['drk']; p = []; Y = 33.0
    BS_ = cr2(T((622, 428), (626, 396), (636, 362), (654, 334), (678, 315), (705, 306), (765, 298), (832, 284), (882, 266), (926, 242)), 3) + T((1000, 236), (1120, 228), (1096, 258), (1080, 282), (1060, 304), (1036, 326), (1010, 344), (984, 360), (952, 376), (920, 390), (886, 400), (850, 408), (800, 418), (740, 426), (684, 432), (650, 438))
    def loc(a, b, w, q):                                                     # feather-space (along, across) -> photo px
        L = math.hypot(b[0] - a[0], b[1] - a[1]); tx, ty = (b[0] - a[0]) / L, (b[1] - a[1]) / L; return T(*[(a[0] + tx * L * t - ty * w * c, a[1] + ty * L * t + tx * w * c) for t, c in q])
    for s in (1, -1):
        p.append(plt(BS_, s, Y - 4, M['gpl'], 4))
        for k, (a, b, c, d) in enumerate(WP):                               # long flight feathers: gold frame, black vane, lit slot at the root
            y = Y + .9 * (k % 2) + .06 * k; w = 24.5 - .25 * k; L_ = lambda q: loc((a, b), (c, d), w, q)
            O_ = [(-.06, -.42), (1.0, -.40), (.985, -.22), (.93, .08), (.85, .30), (.72, .46), (.55, .50), (-.06, .44)]; p += [bp(L_(O_), 1.5, .9, G, s * (y + .4))]
            V_ = [(.42, -.33), (.955, -.32), (.92, -.04), (.84, .22), (.71, .38), (.36, .39)]; p += [plt(L_(V_), s, y + 1.9, B, .8), ribbon(L_([(.45, .03), (.68, .02), (.90, -.10)]), .9, s, y + 2.6, M['gy3'], .5, .3)]
            for j in range(9): t = .47 + .042 * j; p.append(ribbon(L_([(t, .05), (t + .06, .30 - max(0, j - 6) * .06)]), .45, s, y + 2.6, EB, .3)); p.append(ribbon(L_([(t + .02, -.02), (t + .06, -.24)]), .45, s, y + 2.6, EB, .3))
            p += [plt(L_([(.04, -.30), (.26, -.30), (.22, -.04), (.04, -.04)]), s, y + 1.9, H, .5), ribbon(L_([(.0, .14), (.36, .12)]), .7, s, y + 1.9, GD, .5), ribbon(L_([(.0, -.36), (.4, -.35)]), .9, s, y + 1.9, G, .5)]
        for k, (a, b, c, d) in enumerate(WS_):                              # short flight feathers with leaf-shaped black tips
            y = Y + .7 * (k % 2); w = 18.5; L_ = lambda q: loc((a, b), (c, d), w, q); O_ = [(-.08, -.42), (.55, -.48), (.80, -.42), (.95, -.2), (1.0, .05), (.95, .25), (.80, .42), (.55, .48), (-.08, .42)]
            p += [bp(L_(O_), 1.5, .8, G, s * (y + .4)), plt(L_([(.30, 0), (.46, -.30), (.62, -.38), (.80, -.33), (.95, 0), (.80, .33), (.62, .38), (.46, .30)]), s, y + 1.9, B, .7), ribbon(L_([(.38, 0), (.9, 0)]), .6, s, y + 2.5, M['gy3'], .4, .4), plt(L_([(.02, -.13), (.22, -.13), (.27, 0), (.22, .13), (.02, .13)]), s, y + 1.9, H, .4)]
            for j in range(5): t = .5 + .07 * j; p += [ribbon(L_([(t, e * .03), (t + .07, e * .24)]), .4, s, y + 2.5, EB, .3) for e in (1, -1)]
        # coverts: sapphire-headed gold plumes sweeping to the spar
        GM = ((752, 328), (769, 324), (787, 321), (804, 317), (820, 313), (837, 309), (853, 304), (870, 299), (887, 291)); TP = ((759, 379), (778, 376), (798, 371), (816, 366), (838, 358), (858, 350), (878, 342), (900, 331), (926, 317))
        for k, ((u, v), (c, d)) in enumerate(zip(GM, TP)):
            p += [leaf((u - 2, v + 1), (c, d), 23, s, Y + .5 + .5 * (k % 2), G, 2.6), ribbon(T((u, v + 8), (c - 1, d - 4)), .7, s, Y + 3.0, GD, .5)]
            L = math.hypot(c - u, d - v); R_ = [(u + 5.6 * math.cos(t) * .85, v + 8.4 * math.sin(t)) for t in [6.283 * j / 14 for j in range(14)]]; R2 = [(u + 4.0 * math.cos(t) * .85, v + 6.4 * math.sin(t)) for t in [6.283 * j / 14 for j in range(14)]]; p += [plt(T(*R_), s, Y + 2.6, G, 1.4), dome(T(*R2), s, Y + 3.9, M['sap'], 1.5, 3)]
        for k in range(6): u = 690 + 10.6 * k; p.append(leaf((u - 2, 352 - k * .6), (u + 3, 388 - k * 1.2), 14.5, s, Y + .5 + .4 * (k % 2), G, 2.2)); p.append(ribbon(T((u - 1, 358), (u + 2, 380 - k)), .5, s, Y + 2.4, GD, .4))
        for a, b, w, e in (((893, 298), (948, 315), 15, .1), ((892, 288), (966, 300), 17, .12), ((892, 277), (978, 282), 19, .14), ((902, 267), (986, 262), 19, .12), ((914, 256), (992, 246), 17, .1), ((930, 246), (990, 237), 13, .05)): p += [leaf(a, b, w, s, Y + 1, G, 3.0, bend=e), ribbon(cr2(T(a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + w * e), b), 4), .7, s, Y + 3.6, GD, .4, .4)]
        LE = T((627, 428), (630, 396), (640, 360), (657, 334), (680, 317), (706, 308), (766, 300), (833, 286), (884, 267), (928, 242))         # rolled leading edge: three nested beads
        for d, r, m in ((0, 3.6, G), (7, 1.9, G), (11.5, 1.2, GD), (-5, 1.5, GD)):
            q = offs(cr2(LE, 5), d); p.append(mat(tube_path('le', [Vector((X(u), s * (Y + .6), Z(v))) for u, v in q], r, m, 9), m))
        SP = cr2(T(*SPAR), 5)
        for d, r, m, h in ((0, 2.4, H, 3.0), (-4.6, 1.2, G, 2.8), (4.6, 1.5, G, 2.8)): p.append(mat(tube_path('sp', [Vector((X(u), s * (Y + h), Z(v))) for u, v in offs(SP, d)], r, m, 8), m))
        p += gemr(692, 349, 6.6, s, Y + 1.4) + gemr(721, 336, 9.6, s, Y + 1.6) + gemr(663, 412, 9.6, s, Y + 1.6)
        for P_ in ([(663, 436), (648, 430), (642, 412), (650, 396), (668, 390), (680, 380), (682, 362)], [(735, 346), (742, 334), (738, 322), (724, 318), (708, 326)], [(680, 432), (692, 424), (690, 408), (682, 396)], [(704, 362), (700, 372), (690, 384), (676, 396)]): p.append(ribbon(cr2(T(*P_), 4), 2.0, s, Y + .2, G, 1.8, .5))
        # upper gold bar running back along the stock top
        p += [bp(T((1000, 231), (1150, 217), (1149, 227), (1010, 238), (1004, 244)), 2.2, 1.0, G, s * (Y + 1)), bp(T((1040, 218), (1104, 212), (1108, 216), (1100, 221), (1040, 226)), 3, .8, G, s * 20)]
    return J('Wing', [q for q in p if q])

def build_bird():
    B, G, GD, EB, SI, F = M['blk'], M['gld'], M['gdk'], M['drk'], M['gy3'], M['fth']; p = []
    p.append(limb([(958, 181, 4, 3.5), (963, 178, 9, 7), (972, 176, 13, 10.5), (984, 175, 16.5, 13.5), (998, 177, 18, 15), (1010, 181, 16, 14), (1020, 187, 11, 10), (1026, 191, 5, 5)], F, 20, 0, 4))
    p.append(limb([(998, 184, 13, 12), (999, 198, 16, 15), (1002, 212, 21, 18), (1006, 226, 29, 22), (1010, 246, 37, 25)], F, 20, 0, 4))
    p += [limb([(974, 181, 10.5, 9.5), (964, 181, 10, 8), (956, 185, 9, 6.6), (951.5, 192, 6.6, 5), (950, 199, 4, 3.2), (951.5, 207, .7, .6)], M['bek'], 16, 0, 5), limb([(990, 196, 3.2, 10.6), (976, 197, 3.6, 8), (964, 197.5, 3, 5.4), (956, 198, 1.6, 3)], M['bek'], 12, 0, 3)]
    for a, b, r, y in (((1000, 162), (1012, 146), 5, 3.4), ((1008, 164), (1019, 151), 4.4, 0), ((1012, 172), (1038, 148), 8, 5.5), ((1020, 182), (1038, 194), 6, 3)):
        for s in ((1, -1) if y else (1,)): m_ = ((a[0] * .5 + b[0] * .5) + 2.5, (a[1] * .5 + b[1] * .5) + 2); p.append(limb([(*a, r, r * .7), (*m_, r * .75, r * .45), (*b, .3, .3)], F, 10, s * y, 4))
    ny = lambda v: MMPX * (12 + (v - 184) * .24)
    for s in (1, -1):
        # brow, socket, ear-wing of gold quills, jewels
        p += [limb([(962, 174, 2, 1.5), (974, 169.5, 3.4, 3), (990, 168, 3.6, 3.4), (1006, 170, 3, 3), (1018, 166, .8, .8)], F, 10, s * 6.4, 4), yc(*T1(990, 181), 7.8 * MMPX, s, 5, 8.6, EB, 22), yc(*T1(990, 181), 6.6 * MMPX, s, 5, 9.0, G, 22), yc(*T1(990, 181), 5.4 * MMPX, s, 5, 9.3, EB, 20)]
        p += [yc(*T1(1008, 178.5), r * MMPX, s, 5, h, m, 18) for r, h, m in ((6.6, 8.7, G), (5.2, 9.5, M['sap']), (3.6, 10.3, M['sap']))]
        for k, (u, v) in enumerate(((1037, 162), (1035.5, 168), (1032.5, 174), (1029, 180), (1024, 186))): p.append(leaf((1013 + k * .2, 182 + 2.4 * k), (u, v), 7.5, s, 7.2 + .25 * k, G, 1.6))
        p += [ribbon(T((961, 178), (968, 184), (976, 190), (988, 194)), .9, s, 5.4, GD, .7)]
        for k in range(5): p.append(ribbon(cr2(T((968 + 5 * k, 169 - 1.0 * k), (984 + 5 * k, 163 + .9 * k), (1002 + 4 * k, 164 + 1.8 * k)), 4), .5, s, 5.0 + .45 * k, SI, .5, .3))
        n = 0                                                               # layered neck plumage
        for r_, (v, a, b, st) in enumerate(((198, 984, 1018, 8), (207, 982, 1024, 8.4), (216, 979, 1034, 9), (225, 976, 1042, 9.5), (234, 972, 1050, 10))):
            u = a + (r_ % 2) * 4
            while u < b:
                q = (u - a) / (b - a); e = ny(v) * (math.sin(math.pi * (.13 + .74 * q)) ** .55); p.append(leaf((u, v - 6), (u + 5 + 6 * q, v + 13), 10.5, s, e, F, 2.2)); p.append(ribbon(T((u + .5, v - 3), (u + 4 + 6 * q, v + 10)), .4, s, e + 2.0, G if n % 4 == 0 else SI, .45, .3)); n += 1; u += st
        p += gemr(1041, 222, 8.4, s, 15.0) + [leaf((1000, 214), (1012, 240), 10, s, 14.8, G, 1.6), leaf((1006, 218), (1022, 238), 7, s, 14.6, G, 1.4)]
    p += [bp(T((968, 232), (1056, 224), (1056, 262), (968, 262)), 17, 3, B, 0)]
    p += [lathe_('dm', [(900, 0)] + [(911 - 13 * math.cos(a), 13 * math.sin(a)) for a in (.1, .5, .9, 1.3, 1.57, 1.9, 2.3, 2.7, 3.04)] + [(922, 0)], T1(911, 242)[1], M['sap'], 24), bp(T((894, 242), (928, 240), (926, 252), (898, 254)), 9.5, 1.5, M['cop'], 0)]
    return J('Bird', [q for q in p if q])

def build_receiver():
    B, G, GD, EB, N2 = M['blk'], M['gld'], M['gdk'], M['drk'], M['gy2']; p = []
    p.append(bp(T((610, 340), (660, 312), (745, 306), (900, 270), (1000, 246), (1130, 232), (1122, 300), (1064, 350), (1046, 364), (1018, 388), (960, 404), (905, 417), (880, 426), (862, 441), (853, 456), (752, 458), (662, 463), (648, 452), (622, 430)), 29, 3, B, 0))
    p.append(xtube('cy', [(u, r * MMPX) for u, r in ((742, 0), (742, 40), (748, 45), (940, 45), (946, 40), (946, 0))], 0, 357, B, 40)); p.append(xtube('cr', [(u, r * MMPX) for u, r in ((741, 36), (741, 41), (744, 43), (752, 46), (752, 36), (741, 36))], 0, 357, GD, 40))
    p.append(bp(T((660, 276), (756, 270), (756, 290), (690, 296), (686, 290), (664, 291)), 14, 2.2, B, 0)); p.append(bp(T((900, 246), (1140, 222), (1140, 250), (900, 270)), 19, 2.5, B, 0))
    GU = cr2(T((752, 452), (852, 444), (852, 458), (857, 476), (868, 485), (925, 510), (940, 508), (950, 516), (974, 541), (976, 552), (962, 553), (945, 553), (930, 551), (762, 490), (752, 478)), 2); p.append(bp(T((752, 452), (853, 444), (853, 462), (857, 476), (868, 485), (925, 510), (934, 507), (943, 509), (952, 518), (974, 541), (968, 553), (945, 553), (930, 551), (764, 491), (754, 480)), 12, 2.4, B, 0))
    p += [bp(T((752, 446), (856, 438), (856, 472), (766, 480), (754, 476)), 20, 2.5, B, 0), bp(T((680, 458), (752, 452), (758, 474), (700, 480), (686, 474)), 18, 3, N2, 0), ribbon(T((690, 462), (752, 455)), .9, 1, 18, GD, .5), ribbon(T((690, 462), (752, 455)), .9, -1, 18, GD, .5)]
    for s in (1, -1):
        p += [ribbon(T((757, 449), (851, 442)), .8, s, 20, G, .4), ribbon(T((768, 488), (768, 476), (852, 466)), .9, s, 20, G, .5), btxt('CORVUS TEMPEST', 824, 446 + K * 784, 5.2, s, 20, G, 0, .9, .03), btxt('CAL 9.1 STORMCORE', 824, 453 + K * 784, 4.6, s, 20, G, 0, .9, .03), btxt('SERIAL 0013', 824, 460 + K * 784, 4.6, s, 20, G, 0, .9, .03)] + runes('y', 783, 795, 510, 13, s, 20, G, .7) + runes('dgt', 768, 786, 521, 8, s, 20, G, .6)
        FN = [(848, 468)] + [(848 - 38 * math.cos(a) * 1.0, 468 + 24 * math.sin(a)) for a in [math.pi / 2 * k / 8 for k in range(9)]]; p += [plt(T(*FN), s, 11.6, G, 1.2)] + [ribbon(T((846, 470), (848 - 36 * math.cos(a), 468 + 22 * math.sin(a))), .6, s, 12.7, GD, .5) for a in (.2, .5, .8, 1.1, 1.4)] + [ribbon(T(*[(848 - 20 * math.cos(a), 468 + 13 * math.sin(a)) for a in (0, .4, .8, 1.2, 1.57)]), .8, s, 12.7, GD, .5)]
        p += [ribbon(cr2(T((862, 480), (900, 499), (930, 513), (942, 515)), 4), 2.4, s, 11.8, N2, .9)] + area(T((866, 486), (900, 500), (926, 512), (940, 516), (936, 530), (900, 518), (866, 500)), s, 12, N2, 5, .7, 8)
        p += [ribbon(cr2(T((1062, 352), (1010, 380), (960, 398), (900, 412), (860, 424)), 4), 1.4, s, 29, GD, .6), ribbon(cr2(T((660, 452), (760, 446), (850, 430)), 4), .8, s, 29, GD, .5)] + hexs(*T1(700, 455), s, 29, 2.6)
    return J('Receiver', [q for q in p if q])

def build_grip():
    B, G, GD, EB, NB, H = M['blk'], M['gld'], M['gdk'], M['drk'], M['neb'], M['hot']; p = []
    GO = T((948, 400), (1015, 386), (1024, 406), (1037, 432), (1048, 465), (1055, 500), (1054, 524), (1043, 530), (1043, 546), (1036, 550), (972, 561), (958, 552), (970, 541), (980, 526), (982, 504), (974, 477), (960, 453), (946, 450), (943, 438)); p.append(bp(GO, 15, 4.5, B, 0)); p.append(bp(T((956, 520), (1054, 520), (1054, 526), (1044, 532), (1043, 546), (1036, 551), (972, 562), (957, 552), (972, 540)), 17, 3, B, 0))
    p.append(bp(T((955, 448), (966, 452), (982, 478), (990, 505), (986, 524), (978, 530), (981, 505), (973, 478), (960, 455)), 12, 2, G, 0))
    for s in (1, -1):
        p += [plt(T((984, 448), (1014, 402), (1030, 430), (984, 462)), s, 15, NB, .7), plt(T((992, 477), (1038, 446), (1046, 470), (1000, 484)), s, 15, NB, .7), plt(T((996, 496), (1052, 494), (1052, 514), (1000, 508)), s, 15, NB, .7), plt(T((996, 470), (1032, 441), (1036, 446), (996, 474)), s, 15, EB, .7)]
        for q in (((978, 446), (1010, 398), (1016, 406), (984, 452)), ((980, 464), (1029, 426), (1034, 437), (986, 471)), ((990, 482), (1040, 449), (1044, 459), (1000, 487)), ((994, 487), (1051, 484), (1053, 494), (996, 496)), ((986, 508), (1000, 506), (1054, 513), (1054, 523), (988, 516))): p.append(bp(T(*q), 1.5, .8, G, s * 16))
        for q in (((990, 456), (1000, 444), (1006, 428), (1014, 410)), ((1000, 446), (1012, 440), (1022, 428)), ((998, 480), (1012, 470), (1020, 472), (1034, 455)), ((1012, 470), (1018, 460), (1032, 452)), ((998, 498), (1014, 508), (1030, 500), (1050, 508)), ((1014, 508), (1024, 498), (1050, 498)), ((1030, 500), (1040, 510), (1050, 512))): p.append(ribbon(cr2(T(*q), 4), .8, s, 15.7, G, .5, .5))
        p += [ribbon(volute(*T1(1010, 432), 6, 0, s, 1.5, 16), .9, s, 15.7, H, .5), ribbon(volute(*T1(1043, 504), 5, 0, s, 1.4, 14), .8, s, 15.7, H, .5)] + area(T((952, 408), (1008, 394), (976, 442), (950, 444)), s, 15, M['gy2'], 10, 1.2, 6, h=.9) + [ribbon(cr2(T((990, 534), (1012, 538), (1036, 532)), 4), .8, s, 17, M['gy2'], .5)]
    return J('Grip', [q for q in p if q])

def seal(u, v, s, y):                                                       # own thunderbird seal, lit
    u, v = T1(u, v); H = M['hot']; E = lambda f: [(u + 22 * f * math.cos(a), v + 28 * f * math.sin(a)) for a in [6.283 * k / 32 for k in range(32)]]; o = [plt(E(1), s, y, M['sil'], 2.6), plt(E(.84), s, y + 2.5, M['pud'], .5)]; y += 3.0
    for e in (1, -1):
        for k in range(5): o.append(ribbon(cr2([(u + e * 2.5, v - 5 + 1.6 * k), (u + e * (9.5 - 1.0 * k), v - 11 + 3.2 * k), (u + e * (14.0 - 1.9 * k), v - 4 + 4.0 * k), (u + e * (14.0 - 2.1 * k), v + 8 + 1.6 * k)], 4), 1.0, s, y, H, .5, .5))
        o.append(ribbon([(u + e * 1.4, v + 8), (u + e * 5.5, v + 21)], 1.1, s, y, H, .5))
    return o + [ribbon([(u, v - 8), (u, v + 22)], 2.0, s, y, H, .5), ribbon(cr2([(u - 4.5, v - 11), (u - 3.6, v - 16), (u + .5, v - 17.5), (u + 2.4, v - 13), (u, v - 7)], 4), 1.6, s, y, H, .5), ribbon([(u - 9, v + 1), (u + 9, v + 1)], .7, s, y, M['pud'], .6)]
def build_stock():
    B, G, GD, EB, N2, CL, SI, CO, PU, H, SW = M['blk'], M['gld'], M['gdk'], M['drk'], M['gy2'], M['clo'], M['sil'], M['cop'], M['pud'], M['hot'], M['siw']; p = []; Y = 27
    ST = bp(T((1100, 240), (1146, 224), (1200, 216), (1300, 214), (1318, 218), (1330, 232), (1338, 246), (1338, 358), (1331, 376), (1326, 396), (1317, 402), (1316, 416), (1231, 447), (1200, 443), (1108, 434), (1072, 424), (1060, 404), (1050, 374), (1062, 350)), Y, 4.5, B, 0); pcut(ST, T((1242, 292), (1302, 290), (1318, 336), (1258, 340), (1240, 308))); p.append(ST)
    p += [bp(T((1298, 214), (1320, 216), (1334, 232), (1341, 246), (1341, 360), (1332, 378), (1327, 400), (1318, 404), (1318, 380), (1326, 350), (1326, 250), (1312, 232)), 24, 3, SI, 0), bp(T((1046, 360), (1060, 356), (1064, 372), (1070, 392), (1078, 424), (1068, 424), (1058, 404)), 25, 2.5, CL, 0), bp(T((1194, 209), (1256, 209), (1262, 222), (1194, 222)), 23, 2.5, SI, 0)]
    for k, u in enumerate((1146, 1158, 1170, 1182, 1194)): p.append(limb([(u - 6, 256, 5, 22), (u, 238, 6, 27), (u + 1, 226, 5, 24), (u - 5, 217, 3, 14)], EB, 12, 0, 3))
    for s in (1, -1):
        Q1 = T((1068, 338), (1082, 298), (1150, 294), (1120, 338), (1098, 350), (1074, 350)); Q2 = T((1234, 396), (1314, 389), (1315, 413), (1233, 443)); Q3 = T((1256, 218), (1308, 217), (1290, 236), (1276, 240))
        for q, r, sd in ((Q1, 15, 3), (Q2, 15, 5), (Q3, 10, 9)): p += area(q, s, Y, EB, r, 2.2, sd, h=1.5) + [ribbon(cl(q), 1.2, s, Y, CO, .8)]
        st = lambda *a, **k: p.extend(strap(a[0], a[1], s, Y + a[2], *a[3:], **k))
        p += [plt(T((1058, 404), (1100, 401), (1229, 399), (1229, 441), (1198, 440), (1106, 432), (1070, 424)), s, Y, CL, 1.6), plt(T((1096, 398), (1190, 343), (1214, 372), (1200, 384)), s, Y, CL, 1.4), plt(T((1190, 342), (1336, 338), (1337, 369), (1212, 375)), s, Y + .7, CL, 1.6)]
        st([(1062, 416), (1106, 420), (1229, 427)], 15, 1.5, SW, CL, SI, n=3, per=16, bw=.7)
        st([(1238, 222), (1206, 254), (1172, 298), (1130, 336), (1098, 357), (1070, 368), (1048, 366)], 15, .8, SW, CL, SI, n=3, per=17, bw=.6)
        st([(1268, 284), (1240, 304), (1196, 332), (1140, 362), (1094, 387), (1068, 392), (1050, 382)], 22, 1.8, PU, CL, H, n=4, per=34, bw=.75)
        st([(1088, 401), (1140, 395), (1210, 388), (1336, 377)], 17, 2.2, PU, CL, H, n=4, per=34, bw=.75)
        st([(1112, 274), (1340, 257)], 31, 1.6, SW, SI, SI, n=2, per=48, bw=1.3)
        p.append(ribbon(T((1120, 256), (1339, 240)), 4.2, s, Y + 1.4, SI, 1.8)); p += area(T((1104, 244), (1146, 228), (1196, 222), (1200, 246), (1120, 254)), s, Y, B, 11, 2.0, 12, h=1.5) + area(T((1130, 300), (1170, 296), (1190, 322), (1140, 350), (1110, 356)), s, Y, B, 10, 1.8, 14, h=1.2)
        st([(1186, 219), (1232, 229), (1272, 262), (1306, 302), (1342, 344)], 36, 3.4, SW, SI, SI, n=4, per=50, bw=1.5)
        p += seal(1204, 313, s, Y + 4)
    return J('Stock', [q for q in p if q])

def build_mag():
    B, G, GD, EB, N2, H, CO = M['blk'], M['gld'], M['gdk'], M['drk'], M['gy2'], M['hot'], M['cop']; p = []
    p.append(bp(T((1080, 420), (1200, 430), (1181, 548), (1108, 556), (1058, 541)), 15, 3, B, 0)); p += [bp(T((1053, 537), (1108, 553), (1182, 545), (1181, 550), (1108, 560), (1052, 544)), 18, 1.2, G, 0), bp(T((1054, 545), (1108, 560), (1180, 551), (1178, 557), (1108, 567), (1056, 551)), 16.6, 1.2, G, 0)]
    for k in range(13):                                                     # wrap-round ribs on the front half
        t = k / 12.6; v = 440 + 90 * t; u = 1079 - 21 * t; p.append(bp(T((u - 2, v), (u + 42, v + 9), (u + 42, v + 13), (u - 2, v + 4.5)), 16.4, .8, N2, 0))
    for s in (1, -1):
        W_ = T((1134, 436), (1180, 440), (1162, 530), (1152, 538), (1132, 540), (1122, 520)); p += [plt(W_, s, 15, EB, .4), ribbon(cl(W_), 1.0, s, 15.2, N2, .8)]
        for q, r in (((( 1147, 436), (1142, 470), (1137, 482), (1126, 488)), 2.0), (((1163, 438), (1154, 486), (1146, 504), (1134, 510), (1122, 511)), 2.7)): p.append(mat(tube_path('mt', [Vector((X(u), s * 16.2, Z(v))) for u, v in cr2(T(*q), 5)], r, H, 9), H))
        p += [bp(T((1133, 466), (1148, 467), (1148, 471), (1133, 470)), 2.6, .5, CO, s * 17), bp(T((1150, 467), (1166, 468), (1165, 473), (1150, 471)), 3.2, .5, CO, s * 17), plt(T((1136, 516), (1152, 514), (1148, 532), (1136, 534)), s, 15.4, GD, 1.0)]
        GP = T((1180, 478), (1193, 479), (1179, 539), (1165, 539), (1174, 486)); p += [bp(GP, 1.2, .6, G, s * 15.6), ribbon(T((1181, 488), (1171, 533)), .9, s, 16.8, EB, .4)]
        for k in range(8): p.append(ribbon(T((1185 - 1.6 * k, 490 + 5.6 * k), (1190 - 1.6 * k, 490.5 + 5.6 * k)), .8, s, 16.8, EB, .4))
    return J('Mag', [q for q in p if q])

def build_star():                                                           # compass-star sight projected in front of the beak, facing the shooter
    H = M['hot']; u, v = T1(911, 181); p = []; q = lambda a, r: Vector((X(u), r * math.sin(a) * MMPX, Z(v) + r * math.cos(a) * MMPX)); W_ = lambda P_, r: p.append(mat(tube_path('st', P_, r, H, 5), H))
    W_([q(6.2832 * k / 48, 40) for k in range(49)], .32); W_([q(math.pi * k / 4, (44 if k % 8 == 0 else 38) if k % 2 == 0 else 9) for k in range(9)], .34)
    for k in range(4): a = math.pi / 4 + math.pi / 2 * k; W_([q(a - .22, 12), q(a, 24), q(a + .22, 12)], .28); W_([q(a, 37.5), q(a, 43)], .3)
    W_([q(math.pi, 40), q(math.pi, 53)], .4)
    return J('GlowStar', p)

def build_all():
    materials(); O = {}
    tiled('gdk', 'tile_fine.png', (.040, .024, .007), (.56, .35, .10), .4, 40); tiled('clo', 'tile_carbon.png', (.20, .175, .145), (.40, .355, .30), .12, 15, (.95, .85)); tiled('gmo', 'tile_fine.png', (.20, .12, .035), (.60, .39, .13), .2, 20); tiled('siw', 'tile_fine.png', (.10, .095, .085), (.42, .40, .36), .25, 34, (.7, .42))
    plasma('pls', ((.32, (.020, .004, .10)), (.46, (.10, .025, .45)), (.56, (.30, .10, .95)), (.66, (.80, .55, 1))), 30); plasma('pud', ((.40, (.014, .005, .05)), (.60, (.06, .02, .22)), (.74, (.22, .08, .62))), 60); plasma('neb', ((.38, (.010, .005, .025)), (.54, (.05, .018, .16)), (.68, (.25, .10, .60)), (.78, (.6, .45, 1))), 40)
    for n, f in (('Barrel', build_barrel), ('Shroud', build_shroud), ('Under', build_under), ('Wing', build_wing), ('Bird', build_bird), ('Receiver', build_receiver), ('Grip', build_grip), ('Stock', build_stock), ('Mag', build_mag), ('GlowStar', build_star)): O[n] = f(); O[n].name = n; print('BUILT', n, len(O[n].data.polygons), flush=True)
    G, GD = M['gld'], M['gdk']; R_ = [bp(T((684, 284), (752, 278), (752, 306), (690, 312)), 25.6, 1.4, G, 0)]
    for s in (1, -1): R_ += [ribbon(T((690 + 2 * k, 308 - 4.0 * k), (748, 303 - 4.6 * k)), .9, s, 25.6, GD, .5) for k in range(6)]
    O['RecoilBolt'] = join('RecoilBolt', [q for q in R_ if q])
    O['Trigger'] = limb([(934, 404, 5, 6), (940, 414, 4, 5.6), (942, 427, 3.6, 5.2), (939, 437, 2.6, 4.6), (932, 443, 1.2, 3.4)], G, 10, 0, 4)
    O['Glow2Eye'] = join('Glow2Eye', [blob('ey', *T1(990, 181), s * 9.0, 4.4 * MMPX, 1.5, 4.4 * MMPX, M['eye'], 14) for s in (1, -1)])
    H = M['hot']
    def split_hot(src, ms=None):
        ms = ms or (H,); o = O[src]; idx = {i for i, q in enumerate(o.material_slots) if q.material in ms}
        if not any(q.material_index in idx for q in o.data.polygons): return None
        c = o.copy(); c.data = o.data.copy(); bpy.context.collection.objects.link(c); c.name = 'hs' + src
        for ob, keep in ((o, False), (c, True)):
            bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.delete(bm, geom=[q for q in bm.faces if (q.material_index in idx) != keep], context='FACES'); bm.to_mesh(ob.data); bm.free()
        return c
    O['PlasmaTubes'] = split_hot('Under', (M['pls'],)); O['PlasmaTubes'].name = 'PlasmaTubes'; O['GlowMag'] = split_hot('Mag'); O['GlowMag'].name = 'GlowMag'
    O['GlowHot'] = join('GlowHot', [x for x in (split_hot(n) for n in ('Barrel', 'Shroud', 'Under', 'Wing', 'Grip', 'Stock')) if x])
    tri_report(O); par = {n: 'Receiver' for n in O if n != 'Receiver'}; mc = P3(*T1(1140, 440)); par['GlowMag'] = 'Mag'; O['GlowMag'].data.transform(Matrix.Translation(-Vector(mc)))
    return finish(O, 'Rifle', par, {'Trigger': P3(*T1(936, 406)), 'Mag': mc, 'RecoilBolt': P3(*T1(718, 294))})
