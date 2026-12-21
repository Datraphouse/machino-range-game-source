# SHOOTIN RAWKET v2 parts (exec'd by build_srk.py). Traced on refs/myth/srk_s.png (the sheet's clean left side profile x4, grids srk_g1..g3),
# widths from the sheet's front / rear / top views, surface detail from the 3/4 photo (srk_a/b.png).
# Pronged brake with a loaded rocket, olive front sight, lamp, gunmetal shroud with eight hot coil ports, boat-shaped black fore-end with a
# gold-lined panel, walnut body under an exposed six-rocket cylinder, name bridge, engraved receiver, winged hammer, lever loop, walnut
# stock with a stitched leather pouch, skeleton butt. Own lettering, winged-rocket crest, compass and badge.
# Moving: Trigger, Mag (axle + recoil plate) carrying SpinDrum (six rockets) and GlassDrum, RecoilHammer.
_cf = open(os.path.join(_d, 'clm_parts.py'), encoding='utf8').read()
exec(_cf.split('\nBDS = [')[0])
DV, DR = 272, 40.4                                                         # cylinder axis (px), sleeve radius (mm)
SS = [(15, 163), (24, 167), (31, 186), (33.5, 222), (33.5, 285)]                 # shroud section
FS = [(31, 283), (33.5, 291), (33.5, 372), (28, 399), (19, 419)]                 # fore-end section
BS = [(12, 154), (22, 163), (26.5, 182), (26.5, 272)]                            # rear barrel housing
RS_ = [(11, 184), (18, 190), (24, 208), (25, 225), (25, 282), (22, 306)]         # receiver section
def lerp(P_, u):
    for (a, p), (b, q) in zip(P_, P_[1:]):
        if a <= u <= b: return p + (q - p) * (u - a) / max(1e-6, b - a)
    return P_[0][1] if u < P_[0][0] else P_[-1][1]
def fw(f, v): return sk(f, v) if isinstance(f, list) else f
def volute(cu, cv, r, a0, d, turns=1.3, n=14): return [(cu + r * (1 - .86 * k / n) * math.cos(a0 + d * 2 * math.pi * turns * k / n), cv + r * (1 - .86 * k / n) * math.sin(a0 + d * 2 * math.pi * turns * k / n)) for k in range(n + 1)]
def ribbon(path, w, s, y, m, h=.45, t1=1.0):                               # flat inlaid stroke: w mm wide, tapering to t1 at its end
    q = [p for k, p in enumerate(path) if k == 0 or math.hypot(p[0] - path[k - 1][0], p[1] - path[k - 1][1]) > .3]; n = len(q)
    if n < 2: return None
    bm = bmesh.new(); R = []; shut = math.hypot(q[0][0] - q[-1][0], q[0][1] - q[-1][1]) < .5
    for k, (u, v) in enumerate(q):
        def d_(a, b): l = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; return ((b[0] - a[0]) / l, (b[1] - a[1]) / l)
        A = d_(q[k - 1], q[k]) if k else (d_(q[-2], q[-1]) if shut else d_(q[0], q[1])); B = d_(q[k], q[k + 1]) if k < n - 1 else (d_(q[0], q[1]) if shut else A)
        tx, ty = A[0] + B[0], A[1] + B[1]; l = math.hypot(tx, ty) or 1; tx, ty = tx / l, ty / l; c = max(.45, tx * A[0] + ty * A[1]); e = w / 2 / MMPX / c * (1 + (t1 - 1) * k / (n - 1))
        R.append([bm.verts.new((X(u - ty * e * a), s * (y + b), Z(v + tx * e * a))) for a, b in ((-1, -.1), (-.72, h), (.72, h), (1, -.1))])
    for P_, Q_ in zip(R, R[1:]):
        for j in range(3): bm.faces.new((P_[j], P_[j + 1], Q_[j + 1], Q_[j]))
    bm.normal_update()
    for fc in bm.faces:
        if fc.normal.y * s < 0: fc.normal_flip()
    return mat(mk('rb', bm), m)
def scroll(spine, rad, step, s, f, m, r=.42, Q=None, d0=1):                # running scrollwork: spine with alternating volutes and leaves
    q = cr2([tuple(p) for p in spine], 6); o = [ribbon(q, r * 2.1, s, f, m, .45, .6)]; L = 0; nxt = step * .5; d = d0
    for a, b in zip(q, q[1:]):
        l = math.hypot(b[0] - a[0], b[1] - a[1]); L += l
        if L < nxt or l <= 0: continue
        nxt += step; tx, ty = (b[0] - a[0]) / l, (b[1] - a[1]) / l; nx, ny = -ty * d, tx * d; R_ = rad(b[0]) if callable(rad) else rad
        c = (b[0] + nx * R_, b[1] + ny * R_); w = [p for p in volute(c[0], c[1], R_ * .92, math.atan2(-ny, -nx), -d) if Q is None or inpoly(Q, *p)]
        if len(w) > 4: o += [ribbon(w, r * 1.9, s, f, m, .4, .45), plt(circ2(c[0], c[1], R_ * .2, 6), s, fw(f, c[1]) + .05, m, .4)]
        e = [(b[0] - nx * R_ * t + tx * R_ * .9 * t * t, b[1] - ny * R_ * t + ty * R_ * .9 * t * t) for t in (0, .35, .7, 1.0)]
        if Q is None or all(inpoly(Q, *p) for p in e): o += [ribbon(e, r * 1.9, s, f, m, .35, .35), plt([(e[-1][0] + R_ * .22 * math.cos(k), e[-1][1] + R_ * .22 * math.sin(k)) for k in (0, 1.57, 3.14, 4.71)], s, fw(f, e[-1][1]) + .05, m, .35)]
        d = -d
    return [x for x in o if x]
def drape(o, f, base):                                                    # lay decals built at y = base on a skin given as half-width f(u, v)
    for v in o.data.vertices:
        a = abs(v.co.y)
        if a > 1e-6: v.co.y = math.copysign(f(PX0 - v.co.x / MMPX, PY0 - v.co.z / MMPX) + a - base, v.co.y)
    return o
def rocketm(u0, u1, v, r, y, seg=20):                                       # copper ogive, steel body with crimp rings, brass case
    L = u1 - u0; U = lambda t: u0 + L * t
    return [xtube('rt', [(u0, 0), (U(.03), r * .22), (U(.08), r * .5), (U(.14), r * .78), (U(.20), r * .95), (U(.235), r), (U(.25), r * .97), (U(.25), 0)], y, v, M['cop'], seg),
            xtube('rb', [(U(.245), 0), (U(.245), r * .94), (U(.26), r), (U(.40), r), (U(.405), r * .93), (U(.42), r * .93), (U(.425), r), (U(.45), r), (U(.455), r * .93), (U(.47), r * .93), (U(.475), r), (U(.70), r), (U(.70), 0)], y, v, M['sil'], seg),
            xtube('rc', [(U(.695), 0), (U(.695), r * .97), (U(.71), r * 1.03), (U(.92), r * 1.03), (U(.925), r * .9), (U(.95), r * .9), (U(.955), r * 1.1), (u1, r * 1.1), (u1, 0)], y, v, M['brs'], seg)]
def crest(u, v, w, s, y, m):                                                # own crest: a finned rocket between two feathered wings
    o = [plt([(u, v - w * .30), (u + w * .055, v - w * .2), (u + w * .065, v + w * .12), (u + w * .12, v + w * .24), (u + w * .04, v + w * .18), (u, v + w * .22), (u - w * .04, v + w * .18), (u - w * .12, v + w * .24), (u - w * .065, v + w * .12), (u - w * .055, v - w * .2)], s, y, m, .5)]
    for d in (1, -1):
        for k in range(6):
            t = k / 5; L_ = w * (1.0 - .62 * t); a = -.42 + .72 * t; b = (u + d * w * .085, v - w * .13 + w * .052 * k); c, e = math.cos(a), math.sin(a); tk = w * .036
            o.append(plt([(b[0], b[1] - tk), (b[0] + d * L_ * .6 * c, b[1] + L_ * .55 * e - tk * 1.25), (b[0] + d * L_ * c, b[1] + L_ * .82 * e), (b[0] + d * L_ * .62 * c, b[1] + L_ * .60 * e + tk * .9), (b[0], b[1] + tk * .8)], s, y, m, .4))
    for k, q in ((-1, .05), (0, 0), (1, .05)): o.append(plt([(u + k * w * .07 - w * .022, v + w * (.25 + q)), (u + k * w * .07 + w * .022, v + w * (.25 + q)), (u + k * w * .085, v + w * (.43 - q))], s, y, m, .4))
    return o + [plt(circ2(u, v - w * .09, w * .032, 10), s, y + .45, M['blk'], .15)]
def compass(u, v, r, s, y, m):
    C = lambda q, n=28: [(u + r * q * math.cos(2 * math.pi * k / n), v + r * q * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]
    o = [ribbon(C(1.0), 1.1, s, y, m), ribbon(C(.84), .6, s, y, m), ribbon(C(.2, 12), .8, s, y, m)]
    for k in range(16):
        a = math.pi * k / 8; L_ = (1.18, .5, .8, .5)[k % 4]; w = .085 if k % 2 == 0 else .045; c, d = math.cos(a), math.sin(a)
        o.append(plt([(u + r * (p * c - q * d), v + r * (p * d + q * c)) for p, q in ((.2, -w), (L_, 0), (.2, w))], s, y, m, .35))
    return o
def ytaper(o, P_):                                                          # scale widths along the gun
    for v in o.data.vertices: v.co.y *= lerp(P_, PX0 - v.co.x / MMPX)
    return o

def hexs(u, v, s, y, r=3.7): return [yc(u, v, r, s, y - 1.5, y + .3, M['blk'], 12), yc(u, v, r * .8, s, y - 1.5, y + .9, M['pin'], 12), yc(u, v, r * .42, s, y - 1.5, y + 1.02, M['blk'], 6)]

def build_barrel():
    N, N2, N3, B, SI, OD = M['gm'], M['gy2'], M['gy3'], M['blk'], M['sil'], M['od']; p = []
    # pronged brake: thick tube, side slots open at the muzzle, loaded rocket inside
    b = xtube('br', [(46, 13.4), (44, 15.2), (48, 18.2), (56, 18.9), (262, 18.9), (264, 18.3), (270, 18.3), (272, 18.9), (312, 18.9), (322, 17.2), (322, 13.4), (46, 13.4)], 0, 250, N, 40)
    pcut(b, [(20, 233), (100, 234), (112, 237), (243, 237), (250, 243), (250, 259), (243, 265), (112, 266), (98, 270), (20, 271)])
    for k in range(5):
        for s in (1, -1): a = 282 + 6.4 * k; pcut(b, [(a, 228), (a + 3, 228), (a + 3, 252), (a, 252)], *yb(s, 12, 40))
    p.append(b); p += [xtube('bi', [(252, 0), (252, 13.6), (316, 13.6), (316, 0)], 0, 250, B, 32)] + rocketm(74, 254, 251, 8.0, 0, 24)
    p += [bp([(270, 206), (274, 198), (304, 197), (310, 206), (310, 212), (270, 212)], 7.5, 1.4, N2, 0)]
    # polished neck and collar
    p += [xtube('nk', [(314, 0), (314, 16), (324, 16.4), (330, 14.4), (336, 12.4), (340, 10.6), (352, 10.6), (352, 0)], 0, 250, SI, 36), xtube('cl', [(350, 0), (350, 14), (354, 16.4), (360, 17), (392, 17), (397, 15.6), (397, 10), (520, 10), (520, 0)], 0, 250, N3, 36)]
    for s in (1, -1): p += [gl([(60, 224), (256, 224)], s, 15.4, .3, SI)]
    # olive front sight tower
    p.append(bp([(412, 190), (424, 176), (468, 172), (488, 180), (500, 190), (504, 268), (412, 268)], 12.5, 2.4, OD, 0))
    p += [bp([(408, 250), (506, 250), (506, 274), (408, 274)], 14.0, 2.0, N2, 0), bp([(420, 212), (500, 209), (500, 246), (414, 246)], 14.2, 1.6, OD, 0)]
    fs = bp([(416, 88), (447, 88), (449, 118), (458, 128), (466, 178), (416, 190)], 5.2, 1.0, OD, 0); cut(fs, gbox('fn', X(470), X(400), -1.7, 1.7, Z(118), Z(60))); pcut(fs, [(425, 70), (439, 70), (439, 96), (425, 96)]); p.append(fs)
    for s in (1, -1):
        p += [plt([(422, 124), (442, 124), (446, 160), (422, 168)], s, 5.2, B, .12), gl([(414, 196), (440, 184), (498, 186)], s, 12.5, .4, N3), plt(caps((428, 226), (444, 226), 8), s, 14.2, B, .15)] + hexs(482, 236, s, 14.2, 2.6) + hexs(426, 203, s, 12.6, 2.0)
    # lamp with a knurled collar on the left; bracket blocks on both sides
    L_, YL = 293, 17
    p += [xtube('lp', [(308, 0), (308, 8.4), (312, 9.6), (346, 9.6), (348, 8.6), (352, 8.6), (354, 10.6), (404, 10.6), (407, 8.8), (420, 8.8), (424, 9.6), (436, 9.6), (440, 8), (470, 8), (470, 0)], YL, L_, N2, 32), xtube('ll', [(306.5, 5.2), (306.5, 7.6), (309, 7.6), (309, 5.2), (306.5, 5.2)], YL, L_, SI, 28), xtube('lq', [(307.4, 0), (307.4, 5.4), (309, 5.4), (309, 0)], YL, L_, B, 20)]
    for k in range(26): a = 2 * math.pi * k / 26; p.append(xtube('kn', [(357, 0), (357, .85), (401, .85), (401, 0)], YL + 10.5 * math.cos(a), L_ + 10.5 / MMPX * math.sin(a), M['odk'], 4))
    p.append(bp([(430, 276), (504, 276), (504, 300), (430, 300)], 22, 2.0, N2, 0)); p.append(bp([(452, 298), (500, 298), (500, 322), (452, 322)], 29.0, 1.0, N2, 0))
    for s in (1, -1): p += [bp([(448, 296), (453, 290), (496, 290), (501, 296), (501, 322), (496, 328), (453, 328), (448, 322)], 4.0, 1.6, N3, s * 31.5)] + ring(475, 309, s, 35.4, 4.6, N2)
    # under-tube
    p += [xtube('ut', [(363, 0), (363, 10.4), (366, 11.6), (377, 11.6), (379, 10.8), (382, 10.8), (384, 11.5), (560, 11.5), (560, 0)], 0, 362, N2, 40), xtube('uc', [(362, 3.6), (362, 5.2), (364, 5.2), (364, 3.6), (362, 3.6)], 0, 362, N3, 24)]
    return J('Barrel', [q for q in p if q])

def vent(a): return [(a + 3, 154), (a + 30, 154), (a + 32, 178), (a + 36, 194), (a + 47, 200), (a + 52, 208), (a + 51, 217), (a + 45, 223), (a + 22, 224), (a + 10, 217), (a + 4, 200)]
def coil(a, y): return [(a + 13, 156, y - 8), (a + 17, 168, y - 2.5), (a + 21, 182, y), (a + 22, 196, y + .5), (a + 28, 207, y + .8), (a + 44, 212, y + .8)]
GC = []
def build_shroud():
    N, N2, N3, B, EG = M['gm'], M['gy2'], M['gy3'], M['blk'], M['eng']; p = []
    OUT = [(491, 290), (495, 245), (503, 190), (515, 160), (1094, 160), (1114, 182), (1114, 190), (1070, 236), (1068, 262), (1078, 290)]
    b = clip_(xpr(SS, 480, 1120, N, 0), OUT, 1.0, N); cut(b, gbox('mouth', X(548), X(470), -28.5, 28.5, Z(300), Z(176)))
    AS = [632 + 54.6 * k for k in range(8)]; ROD = caps((838, 251), (1054, 251), 32)
    for s in (1, -1): sidecuts(b, [vent(a) for a in AS], 21, s); sidecut(b, ROD, 29.5, s)
    p.append(b)
    for s in (1, -1):
        for a in AS:
            p.append(plt(vent(a), s, 20.6, B, .5)); GC.append(mat(tube_path('hc', [Vector((p_.x, p_.y * s, p_.z)) for p_ in rs(coil(a, 25.5), 13)], 1.45, M['hot'], 6), M['hot'])); GC.append(wire([(a + 12, 188, 24.5), (a + 32, 184, 24.5)], s, .9, M['hot'], 4))
            p.append(gl(dens([(a + 1, 190), (a + 2, 205), (a + 9, 222), (a + 22, 229), (a + 46, 228), (a + 55, 219)], 3), s, SS, .28, EG))
        # engraved line work
        Lns = [[(514, 184), (546, 212), (508, 262)], [(520, 178), (556, 211), (516, 272)], [(540, 178), (564, 200), (590, 181), (634, 181)], [(548, 176), (566, 192), (586, 175), (634, 175)], [(528, 196), (552, 176)], [(536, 203), (562, 182)], [(502, 278), (1064, 278)], [(566, 226), (640, 226), (664, 240)], [(1070, 168), (1100, 186), (1066, 222)], [(1060, 168), (1090, 186), (1060, 214)], [(508, 268), (540, 268), (550, 274)]]
        for q in Lns: p.append(gl(dens(q, 6), s, SS, .3, EG))
        for k in range(3):
            a = 706 + 34 * k; p += [gl(dens([(a, 234), (a + 34, 270)], 4), s, SS, .28, EG), gl(dens([(a + 34, 234), (a, 270)], 4), s, SS, .28, EG), gl(dens([(a + 8, 234), (a + 42, 270)], 4), s, SS, .22, EG)]
        p += [gl(dens([(700, 231), (822, 231)], 6), s, SS, .3, EG), gl(dens([(700, 273), (822, 273)], 6), s, SS, .3, EG)]
        # side rail pad
        p.append(bp([(556, 238), (562, 232), (684, 230), (690, 236), (690, 262), (684, 268), (562, 270), (556, 264)], 2.2, .9, N2, s * 35.0))
        for k in range(5): a = 560 + 26 * k; p.append(bp([(a, 231), (a + 17, 231), (a + 17, 269), (a, 269)], 2.0, .8, N2, s * 38.4))
        p += hexs(583, 250, s, 37.3, 2.6) + hexs(661, 250, s, 37.3, 2.6) + hexs(541, 254, s, 33.5, 2.2)
        # gas rod in its channel
        p += [plt(ROD, s, 29.4, B, .2), xtube('rd', [(826, 0), (826, 4.4), (830, 5.4), (850, 5.4), (852, 4.5), (1050, 4.5), (1052, 5.4), (1064, 5.4), (1068, 4.2), (1068, 0)], s * 32.4, 251, N3, 20), xtube('re', [(825, 1.6), (825, 3.2), (828, 3.2), (828, 1.6), (825, 1.6)], s * 32.4, 251, B, 14)]
    # top rail with underside teeth
    p += [bp([(564, 142), (1184, 130), (1190, 136), (1190, 150), (1186, 154), (566, 160)], 10.5, 2.0, N2, 0), bp([(570, 152), (1180, 146), (1180, 166), (570, 168)], 15.5, 2.0, N2, 0), bp([(584, 138.8), (1172, 127.6), (1172, 134), (584, 146)], 7.0, .8, N3, 0)]
    for k in range(9): a = 618 + 54.6 * k; p.append(bp([(a, 148), (a + 18, 148), (a + 18, 164), (a, 164)], 18.0, 1.2, B, 0))
    p += [bp([(590, 158), (604, 154), (632, 154), (640, 162), (590, 165)], 17, 1.2, N2, 0), bp([(492, 281), (1076, 281), (1086, 289), (492, 289)], 32.0, .8, B, 0)]
    return J('Shroud', [q for q in p if q])

def build_fore():
    N2, N3, B, G_ = M['pol'], M['gy3'], M['blk'], M['gln']; p = []
    FE = [(452, 286), (1068, 284), (1086, 286), (1134, 326), (1147, 342), (1147, 391), (1138, 399), (680, 418), (604, 413), (545, 402), (506, 386), (474, 360), (452, 336)]
    f = clip_(xpr(FS, 440, 1160, N2, 0), FE, 2.0, N2); PN = [(642, 303), (1064, 298), (1119, 352), (1116, 362), (728, 373), (702, 367), (642, 337)]
    for s in (1, -1): sidecut(f, PN, 31.2, s)
    slit(f, ((520, 270), (520, 430)), ((600, 270), (600, 430))); p.append(ytaper(f, [(440, .76), (520, .93), (600, 1.0), (1160, 1.0)]))
    IN = [(654, 309), (1060, 304), (1104, 348), (1102, 353), (730, 364), (706, 358), (654, 331)]
    for s in (1, -1):
        y = 31.2; p += [ribbon(cl(PN), s, 33.4, .4, N3), gl(cl(IN), 0.84, s, y, G_, .3)]
        for k in range(6):
            c = 728 + 58 * k; w = 18; p.append(ribbon(cl([(c - w, 323), (c - w * .5, 311), (c + w * .5, 311), (c + w, 323), (c + w * .5, 335), (c - w * .5, 335)]), 1.10, s, y, G_, .3))
            if k < 5: e = c + 29; p += [ribbon([(e - 17, 309), (e + 13, 337)], 0.90, s, y, G_, .3), ribbon([(e + 17, 309), (e - 13, 337)], 0.90, s, y, G_, .3), ribbon([(e - 11, 309), (e + 19, 337)], 0.72, s, y, G_, .3), ribbon([(e + 11, 309), (e - 19, 337)], 0.72, s, y, G_, .3)]
        p += [ribbon([(666, 309), (690, 338), (700, 348)], 0.90, s, y, G_, .3), ribbon([(676, 309), (700, 338), (712, 346)], 0.90, s, y, G_, .3), ribbon([(1046, 308), (1084, 347)], 0.90, s, y, G_, .3), ribbon([(1036, 308), (1074, 348)], 0.90, s, y, G_, .3), btxt('RAWKET WORKS', 1014, 347, 8, s, y, G_, 0, .9, .01)]
        for k in range(5): a = 736 + 45 * k; C_ = caps((a, 351 - k * .3), (a + 24, 350.5 - k * .3), 11); p += [plt(C_, s, y, B, .25), gl(cl(C_), s, y, .3, N3)]
        p += [gl([(1086, 290), (1130, 328), (1142, 344), (1142, 390)], s, 33.4, .4, N3), gl(dens([(620, 384), (1136, 378)], 3), s, FS, .35, M['gm'])] + hexs(1106, 377, s, 32.6, 2.2) + hexs(620, 330, s, 33.5, 2.6)
        p.append(bp([(1066, 276), (1082, 266), (1094, 272), (1122, 300), (1122, 316), (1108, 304)], 1.8, .8, N3, s * 31.0))
    return J('Fore', [q for q in p if q])

def build_body():
    N, N2, B, W, BR, SI, BD = M['gm'], M['gy2'], M['blk'], M['wal'], M['brs'], M['sil'], M['bdk']; p = []
    p.append(clip_(xpr(BS, 1056, 1334, N, 0), [(1060, 154), (1330, 150), (1330, 272), (1060, 272)], .8, N))
    for s in (1, -1):
        p += [grv([(1094, 190), (1264, 190)], s, BS, .6), grv([(1080, 208), (1264, 208)], s, BS, .9), grv([(1080, 232), (1264, 232)], s, BS, .7), grv([(1080, 254), (1264, 254)], s, BS, .9)]
        p += [gl(dens([(1116, 172), (1222, 172)], 4), s, BS, .3, M['eng']), btxt('MICRO-ROCKET  .84', 1186, 220, 11, s, 26.5, BR, 0, .95, .015), btxt('SIX SHOTS / STAND WELL BACK', 1180, 243, 8.5, s, 26.5, BR, 0, .95, .01)]
    # strap clamp and brass rail foot
    p.append(clip_(xpr([(15, 144), (26, 152), (31, 172), (31, 224), (27, 230)], 1262, 1306, N2, 0), [(1264, 146), (1304, 142), (1306, 226), (1264, 226)], 1.2, N2))
    p += [bp([(1228, 146), (1236, 141), (1262, 141), (1268, 148), (1268, 164), (1228, 164)], 17, 1.6, BR, 0), bp([(1236, 139), (1256, 138), (1256, 144), (1236, 144)], 8, 1.0, BR, 0)]
    for s in (1, -1): p += hexs(1284, 186, s, 31, 2.8) + hexs(1284, 214, s, 30.8, 2.4) + hexs(1316, 170, s, 25.4, 2.8) + [yc(1318, 238, 4.6, s, 20, 28.4, N2, 20), yc(1318, 238, 2.6, s, 20, 28.8, B, 6)]
    # forcing cone and front bulkhead
    p += [xtube('fb', [(1300, 0), (1300, 30), (1306, 33), (1330, 33), (1334, 31), (1334, 0)], 0, 250, N2, 40), xtube('fc', [(1330, 0), (1330, 11), (1341, 9.6), (1341, 0)], 0, 207, SI, 24)]
    # walnut body under the cylinder
    WB = [(1078, 268), (1338, 268), (1338, 344), (1345, 357), (1362, 363), (1512, 361), (1536, 350), (1530, 400), (1520, 436), (1482, 435), (1440, 424), (1342, 399), (1250, 386), (1146, 384), (1146, 342), (1130, 322)]
    w = pil(WB, 31.5, 6.0, W, 0); cut(w, xtube('dc', [(1337, 0), (1337, 41.8), (1545, 41.8), (1545, 0)], 0, DV, W, 56)); p.append(w)
    Q = [(1302, 296), (1322, 296), (1324, 350), (1336, 370), (1358, 378), (1510, 378), (1504, 423), (1440, 411), (1344, 387), (1318, 377), (1302, 358)]
    for s in (1, -1):
        y = 31.6; p += crest(1236, 318, 66, s, y, BR) + [ribbon([(1152, 279), (1306, 279)], 1.3, s, y, BR), ribbon(cl([(1300, 300), (1306, 292), (1318, 292), (1324, 300), (1324, 350), (1336, 369), (1358, 377), (1504, 377), (1513, 386), (1506, 422), (1482, 424), (1440, 412), (1344, 388), (1318, 378), (1300, 358)]), 1.4, s, y, BR)]
        p += scroll([(1312, 298), (1312, 345), (1330, 375), (1366, 388), (1430, 396), (1500, 402)], lambda u: lerp([(1300, 5.5), (1360, 6), (1420, 9), (1500, 12)], u), 11, s, y + .15, BR, .75, Q)
        p += [plt(circ2(1480, 400, 5, 14), s, y, BR, .6), ribbon([(1152, 292), (1168, 334), (1204, 366), (1290, 374)], .9, s, y, BR)]
    # brass heel band and the hinge with its thumb latch
    hb = bp([(1534, 300), (1550, 300), (1560, 332), (1552, 362), (1530, 437), (1514, 437), (1530, 378), (1536, 334)], 33.0, 1.6, BR, 0); cut(hb, gbox('hg', X(1570), X(1500), -24, 24, Z(352), Z(290))); p.append(hb)
    for s in (1, -1):
        p += [yc(1543, 309, 5.4, s, 23, 36.5, BR, 24), yc(1543, 309, 3.0, s, 28, 37.2, BR, 18), gl([(1541, 324), (1545, 350), (1526, 428)], s, 33.0, .4, BD)]
        p += [mat(tube_path('lt', [Vector((X(u), s * y_, Z(v))) for u, v, y_ in ((1548, 300, 31), (1562, 288, 30), (1576, 300, 28), (1584, 320, 25))], 2.0, BR, 8), BR), ribbon(volute(1612, 324, 13, 2.6, 1, 1.3), 2.4, s, 13.0, BR, 1.2, .5), yc(1584, 320, 3.2, s, 12, 27, BR, 16)]
    return J('Body', [q for q in p if q])

def build_top():
    N2, N3, BR = M['gy2'], M['gy3'], M['brs']; p = []
    p.append(bp([(1300, 148), (1545, 141), (1554, 150), (1551, 186), (1542, 197), (1506, 197), (1494, 180), (1394, 180), (1383, 194), (1300, 198)], 21.0, 3.4, N2, 0))
    p.append(bp([(1268, 154), (1276, 143), (1330, 127), (1332, 120), (1402, 113), (1405, 105), (1452, 102), (1456, 98.5), (1550, 98.5), (1584, 112), (1584, 148), (1574, 156), (1550, 146), (1300, 154)], 13.5, 2.2, N2, 0))
    p += [bp([(1342, 117), (1398, 111.5), (1398, 118), (1342, 124)], 9, .8, M['gm'], 0), bp([(1460, 96.4), (1514, 96.4), (1514, 102), (1460, 102)], 9, .8, M['gm'], 0), xtube('pv', [(1556, 0), (1556, 6), (1590, 6), (1592, 5), (1592, 0)], 0, 134, N2, 20)]
    # rear sight: dark U
    r = bp([(1521, 112), (1521, 61), (1541, 59), (1549, 70), (1561, 92), (1588, 98), (1586, 112)], 11.5, 1.6, N2, 0); cut(r, gbox('nt', X(1600), X(1500), -4.2, 4.2, Z(96), Z(40))); cut(r, gbox('nt2', X(1600), X(1549), -7.5, 7.5, Z(103), Z(40))); p.append(r)
    for s in (1, -1):
        p += ring(1556, 98, s, 11.4, 4.2, N2) + [btxt('SHOOTIN RAWKET', 1430, 161, 22, s, 21.0, BR, 0, .80, .02), gl([(1312, 148), (1544, 144)], s, 20.0, .35, N3)] + hexs(1330, 186, s, 21, 2.6) + hexs(1530, 182, s, 21, 2.6) + [grv([(1300, 141), (1544, 130)], s, 13.5, .5), gl([(1470, 108), (1544, 108)], s, 13.2, .35, N3)]
    p.append(bp([(1508, 176), (1580, 176), (1588, 186), (1588, 214), (1508, 214)], 17.0, 5.0, N3, 0))
    return J('Bridge', [q for q in p if q])

def build_receiver():
    N, N2, N3, B, BR, BD, SI = M['gm'], M['gy2'], M['rcv'], M['blk'], M['brs'], M['bdk'], M['sil']; p = []
    RO = [(1514, 200), (1560, 196), (1600, 188), (1728, 186), (1746, 194), (1812, 190), (1880, 228), (1888, 242), (1888, 284), (1872, 292), (1842, 279), (1738, 285), (1732, 304), (1534, 304), (1516, 288)]
    r = clip_(xpr(RS_, 1500, 1900, N3, 0), RO, 1.4, N3); PT = caps((1618, 219), (1722, 218), 30); SL = caps((1560, 251), (1640, 250), 10); TP = [(1500, 1.0), (1760, 1.0), (1890, .80)]
    for s in (1, -1): sidecut(r, PT, 15.5, s); sidecut(r, SL, 18, s)
    slit(r, ((1760, 150), (1760, 330))); p.append(ytaper(r, TP))
    FP = [(1530, 224), (1598, 222), (1606, 238), (1646, 240), (1744, 238), (1762, 250), (1756, 280), (1736, 283), (1730, 301), (1538, 301), (1530, 288)]; RT = lambda u, v: sk(RS_, v) * lerp(TP, u)
    for s in (1, -1):
        p += [plt(PT, s, 15.5, B, .3), gl(cl(caps((1618, 219), (1722, 218), 34)), s, RS_, .6, N2)] + rocketm(1612, 1726, 219, 5.6, s * 17.6, 18)
        # brass scrollwork panel running into a tail
        e = [ribbon(cl(FP), 1.5, s, 25.1, BR)] + scroll([(1538, 292), (1590, 268), (1640, 282), (1690, 262), (1742, 268)], 13, 16, s, 25.2, BR, .95, FP) + scroll([(1536, 262), (1552, 236), (1592, 230)], 8, 11, s, 25.2, BR, .85, FP) + scroll([(1540, 278), (1600, 296), (1660, 294), (1724, 290)], 8, 12, s, 25.2, BR, .8, FP, -1)
        e += scroll([(1752, 264), (1790, 258), (1830, 270), (1862, 274)], lambda u: lerp([(1750, 8), (1860, 3.5)], u), 14, s, 25.0, BR, .85) + [plt(circ2(1700, 262, 4, 12), s, 25.2, BR, .5)]
        bk = plt(FP, s, 25.0, BD, .3); slit(bk, ((1500, 282), (1800, 282))); p.append(drape(bk, RT, 25.0)); p += [drape(q, RT, 25.0) for q in e if q]
        p += [drape(grv([(1752, 198), (1758, 220), (1772, 246), (1848, 246)], s, 25, .5), RT, 25), yc(1872, 262, 3.4, s, 14, 21.6, N2, 18), yc(1872, 262, 1.8, s, 14, 22.0, B, 6)]
    for s in (1, -1): p += [plt(SL, s, 25.0, B, .7), gl(cl(SL), s, 25.6, .4, N3)]
    # top rail
    p += [bp([(1556, 160), (1566, 155), (1742, 152), (1752, 160), (1770, 160), (1776, 152), (1790, 152), (1796, 160), (1796, 186), (1556, 190)], 9.0, 2.0, N2, 0), bp([(1556, 172), (1800, 168), (1806, 178), (1812, 190), (1812, 200), (1556, 200)], 13.5, 2.2, N, 0)]
    for s in (1, -1): p += [grv([(1566, 164), (1744, 161)], s, 9, .5)] + hexs(1783, 162, s, 9, 2.0)
    # hammer cheeks, under-rail and accessory block
    p += [bp([(1842, 208), (1880, 228), (1886, 246), (1850, 246)], 12.0, 2.0, N2, 0), bp([(1594, 302), (1752, 302), (1752, 330), (1650, 330), (1640, 338), (1600, 338)], 13.0, 2.0, N2, 0), bp([(1640, 328), (1752, 328), (1756, 336), (1752, 356), (1742, 362), (1656, 362), (1646, 352)], 16.0, 3.4, N2, 0)]
    p += [bp([(1696, 360), (1718, 360), (1716, 380), (1710, 385), (1702, 385), (1696, 378)], 6.0, 1.4, N2, 0), bp([(1726, 360), (1738, 360), (1736, 368), (1728, 368)], 5, 1, N3, 0)]
    for k in range(4): p.append(bp([(1664 + 22 * k, 324), (1676 + 22 * k, 324), (1676 + 22 * k, 331), (1664 + 22 * k, 331)], 16.8, .6, N2, 0))
    for s in (1, -1): p += [yc(1727, 308, 2.6, s, 12, 13.6, SI, 14), plt([(1704, 336), (1711, 336), (1711, 354), (1704, 354)], s, 16, B, .2), grv([(1654, 346), (1748, 346)], s, 16, .5)] + hexs(1672, 340, s, 16, 1.8)
    # angular trigger guard
    g = bp([(1738, 276), (1880, 276), (1894, 292), (1952, 372), (1940, 380), (1902, 396), (1880, 405), (1800, 413), (1778, 411), (1766, 398), (1746, 346), (1738, 306)], 9.5, 2.4, N2, 0)
    pcut(g, [(1756, 312), (1763, 306), (1816, 305), (1868, 308), (1899, 352), (1898, 360), (1882, 384), (1870, 390), (1794, 392), (1785, 386)]); p += [g, bp([(1742, 278), (1878, 278), (1888, 300), (1742, 303)], 15.5, 2.6, N2, 0)]
    for s in (1, -1): p += [yc(1828, 290, 3.0, s, 12, 16.2, SI, 18), yc(1828, 290, 1.5, s, 12, 16.6, B, 6), gl([(1748, 340), (1772, 400), (1800, 405), (1878, 398)], s, 9.1, .35, N3)]
    return J('Receiver', [q for q in p if q])

def build_loop():                                                        # lever loop: yoke, sleeved front post with its spring, forged lower arm
    N, N2, N3, P_ = M['gm'], M['gy2'], M['gy3'], M['pol']; p = []
    p += [bp([(1576, 338), (1586, 330), (1636, 330), (1652, 356), (1676, 398), (1624, 420), (1604, 396)], 9.0, 2.4, N2, 0), bp([(1545, 356), (1580, 336), (1588, 356), (1580, 376), (1566, 383), (1548, 380)], 10.0, 2.0, N2, 0)]
    p += [bp([(1608, 416), (1618, 406), (1664, 382), (1676, 392), (1702, 458), (1709, 478), (1705, 500), (1692, 514), (1660, 530), (1648, 526)], 15.5, 5.0, P_, 0), bp([(1620, 400), (1662, 380), (1672, 396), (1630, 418)], 16.6, 4.0, N3, 0)]
    p.append(bp([(1654, 526), (1704, 498), (1718, 520), (1736, 534), (1776, 534), (1830, 523), (1880, 498), (1900, 500), (1900, 543), (1870, 556), (1836, 580), (1800, 600), (1744, 614), (1720, 618), (1700, 604), (1676, 580), (1657, 561)], 12.5, 4.6, P_, 0))
    p += [bp([(1876, 498), (1938, 470), (1955, 472), (1968, 484), (1983, 526), (1979, 546), (1966, 551), (1944, 543), (1900, 546), (1872, 552)], 15.0, 4.6, P_, 0), bp([(1712, 562), (1786, 560), (1862, 528), (1866, 540), (1796, 582), (1726, 592)], 14.2, 2.0, N, 0)]
    for s in (1, -1):
        p += [gl([(1706, 522), (1732, 546), (1780, 546), (1834, 534), (1938, 484)], s, 10.4, .5, N3), grv([(1612, 428), (1672, 396)], s, 15.4, .5), gl(cl([(1640, 440), (1670, 426), (1686, 470), (1682, 486), (1666, 498)]), s, 15.4, .4, N3)] + hexs(1612, 346, s, 9, 2.8) + hexs(1960, 524, s, 14.8, 2.6)
    for k in range(17): t = k / 16; a, v = 1607 + 43 * t, 414 + 118 * t; p.append(bp([(a - 5, v - 2), (a + 5, v - 5.4), (a + 6, v - 1.6), (a - 4, v + 1.8)], 5.0, .5, N2 if k % 2 else N3, 0))
    p.append(xtube('pk', [(1640, 0), (1640, 4), (1643, 5), (1668, 5), (1668, 0)], 0, 548, N2, 18))
    for s in (1, -1): p += [yc(1664, 546, 5.6, s, 10, 15.4, N2, 22), yc(1664, 546, 3.4, s, 10, 15.9, N3, 18)]
    return J('Loop', [q for q in p if q])

TOPC = [(1874, 222), (1905, 231), (1940, 251), (1975, 285), (2000, 306), (2035, 323), (2060, 317), (2080, 300), (2100, 268), (2130, 240), (2180, 222), (2352, 222)]
BOTC = [(1874, 288), (1900, 306), (1925, 342), (1945, 374), (1953, 388), (1958, 420), (1962, 472), (1966, 478), (1985, 462), (2010, 449), (2050, 434), (2100, 426), (2150, 429), (2220, 441), (2290, 460), (2352, 487)]
HWC = [(1874, 18.5), (1940, 18.5), (2035, 17.5), (2100, 20.5), (2200, 24.0), (2352, 23.0)]
TOPC = cr2(TOPC[:-1], 5) + [TOPC[-1]]
def wsec(u, n=12):
    a, b, w = lerp(TOPC, u), lerp(BOTC, u), lerp(HWC, u); h = (b - a) / 2; C = lambda k: math.cos(math.pi * k / n)
    return [(max(.05, w * max(0, math.sin(math.pi * k / n)) ** .72), a + h - h * math.copysign(abs(C(k)) ** .86, C(k))) for k in range(n + 1)]
FLT = [(2093, 264), (2110, 246), (2135, 227), (2170, 206), (2200, 196), (2235, 190), (2280, 191), (2320, 197), (2350, 203)]
FLB = [(2093, 268), (2102, 283), (2118, 303), (2140, 324), (2168, 336), (2215, 341), (2262, 334), (2300, 316), (2328, 288), (2342, 256), (2350, 220)]
def lsec(u):
    a, b = lerp(FLT, u), lerp(FLB, u); w = lerp([(2093, 20.2), (2130, 25.6), (2200, 28.4), (2350, 27.0)], u); k = min(1.0, max(3, b - a) / 100)
    return [(.05, a), (w * .38, a + 1.5 * k), (w * .66, a + 8 * k), (w * .85, a + 20 * k), (w * .95, a + 38 * k), (w, a + 62 * k), (w, a + 80 * k), (w * .995, max(b, a + 90 * k))]
def build_stock():
    N2, N3, B, W, BR, LE, LD, BD = M['gy2'], M['gy3'], M['blk'], M['wal'], M['brs'], M['lea'], M['led'], M['bdk']; p = []
    us = [1874, 1888, 1905, 1925, 1940, 1950, 1956, 1960, 1964, 1968, 1980, 1995, 2012, 2022, 2032, 2042, 2052, 2062, 2072, 2082, 2092, 2105, 2125, 2160, 2200, 2240, 2290, 2352]
    p.append(xloft('wd', [(u, wsec(u)) for u in us], W, 1)); SW = lambda u, v: sk(wsec(u), v)
    lu = [2093, 2100, 2110, 2122, 2136, 2152, 2172, 2200, 2235, 2270, 2300, 2320, 2334, 2344, 2350]; p.append(xloft('lf', [(u, lsec(u)) for u in lu], LE, 1)); SL = lambda u, v: sk(lsec(u), v)
    ED = [(u, lerp(FLB, u)) for u in (2094, 2098, 2104, 2112, 2122, 2134, 2148, 2166, 2190, 2215, 2240, 2262, 2284, 2304, 2320, 2332, 2340, 2346, 2349)]
    for s in (1, -1):
        # compass and curl on the wrist
        p += [drape(q, SW, 17.55) for q in compass(1998, 376, 34, s, 18.0, BR) + [ribbon(volute(1962, 344, 11, .6, 1, 1.4), 1.0, s, 18.0, BR, .4, .5)] if q]
        # rolled edge and stitching round the flap
        p.append(mat(tube_path('ed', [Vector((X(u), s * (lsec(u)[-1][0] - .4), Z(v))) for u, v in ED], 1.5, LD, 6), LD))
        dn = dens([(u, v - 8 - 3 * (u > 2300)) for u, v in ED[2:-2]], 10); acc = 0
        for a, b in zip(dn, dn[1:]):
            acc += math.hypot(b[0] - a[0], b[1] - a[1])
            if acc > 8.5:
                acc = 0; t = math.atan2(b[1] - a[1], b[0] - a[0]); c, d = math.cos(t), math.sin(t)
                p.append(drape(plt([(b[0] + x * c - z * d, b[1] + x * d + z * c) for x, z in ((-2.7, -.9), (2.7, -.9), (2.7, .9), (-2.7, .9))], s, 27, M['thr'], .4), SL, 27))
        p += [drape(q, SL, 27) for q in badge(2262, 274, 29, s, 27, M['gln'])]
        # straps, medallions
        for a, c, vt, vb, mv in ((2142, 2173, 322, 436, 378), (2266, 2301, 318, 466, 399)):
            m_ = (a + c) / 2 + 1; p.append(bp([(a, vt), (c, vt), (c - 2, vb), (a + 4, vb)], 1.3, .6, LD, s * (SW(m_, mv) + .6))); y = SW(m_, mv) + 1.9
            p += [yc(m_, mv, 6.8, s, y - 2, y + 1.0, BR, 28), yc(m_, mv, 5.6, s, y - 2, y + 1.2, BD, 26), gl(cl(circ2(m_, mv, 14.6, 20)), s, y + .9, .5, BR)] + [plt([(m_ + r_ * math.cos(math.pi * k / 4), mv + r_ * math.sin(math.pi * k / 4)) for r_, k in ((3, q_), (11.5, q_ + .5), (3, q_ + 1))], s, y + 1.2, BR, .4) for q_ in range(8)]
    # brass buckles underneath
    for P__, hw in (([(2106, 431), (2112, 424), (2168, 434), (2176, 441), (2172, 448), (2110, 440)], 21), ([(2250, 458), (2258, 446), (2300, 456), (2298, 470), (2290, 482), (2250, 472)], 22), ([(2310, 466), (2342, 476), (2340, 486), (2310, 476)], 15)): p.append(bp(P__, hw, 1.4, BR, 0))
    for s in (1, -1): p += [plt([(2260, 460), (2290, 467), (2286, 474), (2260, 468)], s, 22, B, .15), plt([(2118, 431), (2160, 438), (2160, 442), (2118, 436)], s, 21, B, .15)]
    # steel butt with a horn heel, and the swept lower strut
    t = bp([(2348, 194), (2404, 194), (2412, 200), (2470, 200), (2475, 209), (2452, 222), (2438, 246), (2424, 290), (2410, 346), (2398, 405), (2390, 460), (2386, 498), (2390, 526), (2402, 552), (2403, 570), (2391, 580), (2360, 572), (2344, 520), (2352, 500), (2352, 470), (2338, 330)], 23.0, 5.5, N2, 0)
    slit(t, ((2300, 300), (2500, 300)), ((2300, 420), (2500, 420)))
    for v in t.data.vertices: v.co.y *= lerp([(190, 1.0), (300, 1.02), (420, .9), (580, .62)], PY0 - v.co.z / MMPX)
    p += [t, bp([(2346, 200), (2360, 198), (2364, 204), (2352, 330), (2350, 400), (2340, 400), (2338, 330)], 26.4, 3.0, LD, 0), bp([(2410, 198), (2470, 198.5), (2474, 208), (2450, 218), (2412, 216)], 20.0, 2.4, N3, 0)]
    p.append(bp([(1974, 492), (2002, 472), (2042, 460), (2090, 457), (2132, 461), (2330, 514), (2356, 516), (2392, 570), (2388, 579), (2330, 562), (2130, 508), (2092, 495), (2062, 494), (2022, 502), (1984, 518), (1972, 512)], 10.5, 2.8, N2, 0))
    for s in (1, -1): p += [grv([(2406, 226), (2392, 300)], s, 22.8, .5), gl([(1992, 492), (2046, 470), (2092, 467), (2330, 526)], s, 9.9, .4, N3), btxt('R.W. No 06', 2232, 513, 9, s, 10.5, N3, -15, .95, .01)]
    return J('Stock', [q for q in p if q])

def build_all():
    materials(); O = {}
    m = M['wal']; nt = m.node_tree; b = nt.nodes['Principled BSDF']                                            # walnut figure: long wandering grain
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (9, 60, 95); mp.inputs['Rotation'].default_value = (0, .12, 0); ns = nt.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 1.6; ns.inputs['Detail'].default_value = 7; ns.inputs['Distortion'].default_value = .9; rp = nt.nodes.new('ShaderNodeValToRGB')
    el = rp.color_ramp.elements; el[0].position = .30; el[0].color = (.013, .004, .002, 1); el[1].position = .74; el[1].color = (.105, .032, .012, 1); e = el.new(.5); e.color = (.050, .0145, .006, 1)
    nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], ns.inputs['Vector']); nt.links.new(ns.outputs[0], rp.inputs[0]); nt.links.new(rp.outputs[0], b.inputs['Base Color']); BAKE[m.name]['color'] = rp.outputs[0]
    for n, f in (('Barrel', build_barrel), ('Shroud', build_shroud), ('Fore', build_fore), ('Body', build_body), ('Bridge', build_top), ('Receiver', build_receiver), ('Loop', build_loop), ('Stock', build_stock)): O[n] = f(); O[n].name = n
    # cylinder: axle + recoil plate (Mag), six rockets on spiders (SpinDrum), clear sleeve (GlassDrum)
    SI, N3, N2, BR, BD = M['sil'], M['gy3'], M['gy2'], M['brs'], M['bdk']
    O['Mag'] = join('Mag', [xtube('ax', [(1338, 0), (1338, 4), (1342, 5), (1346, 8), (1486, 8), (1486, DR), (1489, DR + 1.0), (1500, DR + 1.0), (1503, DR - .4), (1512, DR - 3.5), (1516, 24), (1516, 0)], 0, DV, SI, 64), xtube('rg', [(1491, DR + .9), (1492, DR + 1.5), (1497, DR + 1.5), (1498, DR + .9), (1491, DR + .9)], 0, DV, N3, 64)])
    d = []
    for k in range(6):
        a = math.pi / 3 * k; y, v = 29.6 * math.cos(a), DV + 29.6 / MMPX * math.sin(a); c = a + math.pi / 6
        d += rocketm(1343, 1484, v, 8.7, y, 22) + [xtube('cr', [(1380, 8.6), (1380, 9.5), (1385, 9.5), (1385, 8.6), (1380, 8.6)], y, v, BR, 20), xtube('sp', [(1352, 0), (1352, 1.7), (1484, 1.7), (1484, 0)], 18 * math.cos(c), DV + 18 / MMPX * math.sin(c), N3, 8)]
    d += [xtube('hb', [(1344, 4), (1344, 12), (1350, 20), (1356, 20), (1356, 9)], 0, DV, N3, 12), xtube('h2', [(1452, 8), (1452, 20.4), (1458, 20.4), (1458, 8), (1452, 8)], 0, DV, N2, 36)]
    for u in (1341, 1362): d.append(xtube('hp', [(u, DR - 2.2), (u, DR + .3), (u + 3, DR + .3), (u + 3, DR - 2.2), (u, DR - 2.2)], 0, DV, SI, 64))
    O['SpinDrum'] = join('SpinDrum', d); O['GlassDrum'] = join('GlassDrum', [xtube('gs', [(1342, DR - .5), (1342, DR), (1487, DR), (1487, DR - .5), (1342, DR - .5)], 0, DV, M['lens'], 64)])
    g = O['GlassDrum']; g.visible_camera = g.visible_shadow = g.visible_diffuse = g.visible_glossy = False              # the game draws it clear; keep stills readable
    # winged hammer
    H = [bp([(1836, 170), (1844, 163), (1918, 161), (1917, 165), (1892, 184), (1880, 214), (1876, 236), (1858, 236), (1858, 212), (1836, 192)], 6.2, 1.4, BR, 0), bp([(1840, 163), (1916, 160.5), (1916, 164), (1840, 169)], 8.6, .8, BR, 0)]
    for s in (1, -1): H += [plt([(1846, 172), (1896, 168), (1880, 182), (1870, 206), (1848, 188)], s, 6.2, BD, .12)] + scroll([(1848, 178), (1866, 184), (1890, 170)], 5, 8, s, 6.3, BR, .4)
    O['RecoilHammer'] = join('RecoilHammer', H)
    T = [bp(cr2([(1815, 296), (1832, 296), (1846, 314), (1848, 336), (1838, 354), (1822, 363), (1813, 363), (1812, 358), (1824, 350), (1832, 334), (1830, 318)], 2), 4.0, 1.0, BR, 0)]
    for s in (1, -1): T.append(gl([(1832, 306), (1840, 324), (1836, 344), (1822, 357)], s, 4, .4, BD))
    O['Trigger'] = join('Trigger', T); O['GlowPorts'] = join('GlowPorts', GC)
    R_ = [xtube('fd', [(418, 0), (418, 1.5), (446, 1.5), (446, 0)], 0, 92, M['rdt'], 12)]
    for s in (1, -1): R_ += [bp([(416.5, 85), (425, 85), (425, 93), (416.5, 93)], 1.6, .3, M['rdt'], s * 3.5), bp([(439, 85), (446.5, 85), (446.5, 93), (439, 93)], 1.6, .3, M['rdt'], s * 3.5), xtube('rr', [(1548, 0), (1548, 1.2), (1551, 1.2), (1551, 0)], s * 7.0, 82, M['rdt'], 12)]
    O['GlowFiber'] = join('GlowFiber', R_)
    for n, k in (('Shroud', 5.6), ('GlowPorts', 5.6), ('Fore', 5.6), ('Body', 5.2), ('Bridge', 5), ('Receiver', 8.5), ('Loop', 6), ('Stock', 6.5)): widen(O[n], k)     # game width rule: flanks move out, profile unchanged
    tri_report(O); par = {n: 'Receiver' for n in O if n != 'Receiver'}; par['SpinDrum'] = 'Mag'; par['GlassDrum'] = 'SpinDrum'; c = P3(1415, DV)
    for n in ('SpinDrum', 'GlassDrum'): O[n].data.transform(Matrix.Translation(-Vector(c)))                        # children of the cylinder pivot on its axis
    return finish(O, 'Rifle', par, {'Trigger': P3(1826, 296), 'Mag': c, 'RecoilHammer': P3(1868, 234)})
