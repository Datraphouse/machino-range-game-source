# LET THERE BE LIGHT v2 parts (exec'd by build_ltl.py). Levelled trace of the angled art (refs/myth/ltl_side.png, grids ltl_h0..h4). The art's front faces (u < 77) are perspective, so the true side starts at u 77.
# Widths are inferred. Moving: Pump (walnut fore-end), SpinCore (cage round the fire core), Trigger. Plasma* = painted self-lit flame. Seal, plaque and display wording are our own.
_kf = open(os.path.join(_d, 'cpk_parts.py'), encoding='utf8').read()
exec(_kf.split("\ndef build_barrel")[0]); exec(_kf[_kf.index("def cr3("):])
K, BV = 0.0, 137
CV, CR = 247, 31.0
US = [(11, 87), (15, 89.5), (16, 103), (22.5, 105), (33.4, 169), (35.4, 172.5), (35.4, 193), (32.5, 199)]          # upper shroud half section
fU = lambda u, v: sk(US, v) + .2
CY = 33.0                                                                   # carbon flank
LR = [(31, 305), (34, 310), (34, 360), (29, 378)]                           # lower rail half section
fL = lambda u, v: sk(LR, v) + .2
WN = [[(156 + d, 118), (162 + d, 112), (249 + e, 112), (257 + e, 118), (271 + e, 148), (269 + e, 155), (263 + e, 158.5), (171 + d, 158.5), (164 + d, 152)] for d, e in ((0, 0), (128, 127), (255, 249), (377, 371))]
def band(L, R, vs, f, m, h, s):                                             # plate between two slanted edges L, R = ((u0, v0), (u1, v1)), laid on skin f
    e = lambda E, v: E[0][0] + (E[1][0] - E[0][0]) * (v - E[0][1]) / (E[1][1] - E[0][1]); bm = bmesh.new(); A, B = [], []
    for v in vs:
        n = 2; us = [e(L, v) + (e(R, v) - e(L, v)) * k / n for k in range(n + 1)]; A.append([bm.verts.new((X(u), s * (f(u, v) + h), Z(v))) for u in us]); B.append([bm.verts.new((X(u), s * (f(u, v) - 1.0), Z(v))) for u in us])
    for G_ in (A, B):
        for P_, Q_ in zip(G_, G_[1:]):
            for k in range(len(P_) - 1): bm.faces.new((P_[k], P_[k + 1], Q_[k + 1], Q_[k]))
    for P_, Q_ in ((A[0], B[0]), (A[-1], B[-1]), ([r[0] for r in A], [r[0] for r in B]), ([r[-1] for r in A], [r[-1] for r in B])):
        for k in range(len(P_) - 1): bm.faces.new((P_[k], P_[k + 1], Q_[k + 1], Q_[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return mat(mk('bd', bm), m)
def panel(Q, s, y, G, seed, R=6.5, w=.85, g2=None):                         # brass filigree panel: dark field, raised border, scroll fill
    return [plt(Q, s, y, M['ink'], .5), ribbon(cl(Q), 1.3, s, y + .3, G, .7)] + area(Q, s, y + .5, g2 or G, R, w, seed)
def sun(u, v, r, s, y, m, f=None, n=16, rays=1):                            # compass sun
    o = ring(u, v, r, .7, s, y, m, None, f) + ring(u, v, r * .82, .5, s, y, m, None, f) + ring(u, v, r * .42, .6, s, y, m, None, f, None, 26)
    for k in range(n): t = 6.2832 * k / n; o += ln([(u + r * .42 * math.cos(t), v + r * .42 * math.sin(t)), (u + r * (.80 if k % 2 == 0 else .62) * math.cos(t), v + r * (.80 if k % 2 == 0 else .62) * math.sin(t))], .6, s, y, m, .4, None, f)
    for k in range(36): t = 6.2832 * k / 36; o += ln([(u + r * .84 * math.cos(t), v + r * .84 * math.sin(t)), (u + r * .97 * math.cos(t), v + r * .97 * math.sin(t))], .45, s, y, m, .35, None, f)
    for k in range(4): t = .7854 * k; o += ln([(u - r * .36 * math.cos(t), v - r * .36 * math.sin(t)), (u + r * .36 * math.cos(t), v + r * .36 * math.sin(t))], .6, s, y, m, .4, None, f)
    return o
def fire(P_, s, y, seed, n=9):                                              # flame tongues painted inside a window polygon
    g = random.Random(seed); us = [p[0] for p in P_]; vs = [p[1] for p in P_]; a, b, t, z = min(us), max(us), min(vs), max(vs); o = [plt(P_, s, y, M['fdk'], .3)]
    top = [(a, z - (z - t) * .35)]; u = a + 4; m_ = 5
    while u < b - 24:                                                        # leaning tongues: slow rise, curled tip, quick fall
        w_ = g.uniform(15, 27); h_ = (z - t) * g.uniform(.50, .92); q_ = (z - t) * g.uniform(.26, .40); top += [(u + w_ * .30, z - h_ * .62), (u + w_ * .62, z - h_ * .90), (u + w_ * .98, z - h_), (u + w_ * .86, z - h_ * .72), (u + w_ * .98, z - q_)]; u += w_
    top += [(b, z - (z - t) * .3)]; c = cr2(top, 4); Q = [p for p in c] + [(b, z + 4), (a, z + 4)]
    q = plt(Q, s, y + .5, M['fir'], .3); k_ = _flat_prism('k', PP(offs(cl(P_), 0)[:-1]), 'Y', -90, 90); md = q.modifiers.new('i', 'BOOLEAN'); md.operation = 'INTERSECT'; md.object = k_; md.solver = 'EXACT'; me = bpy.data.meshes.new_from_object(q.evaluated_get(bpy.context.evaluated_depsgraph_get())); q.modifiers.clear(); q.data = me; bpy.data.objects.remove(k_); o.append(mat(q, M['fir']))
    for j in range(3):
        u = g.uniform(a + 20, b - 24); v = g.uniform(t + 18, z - 8); w = ribbon(cr2([(u - 16, v + 5), (u - 6, v - 3), (u + 6, v + 2), (u + 17, v - 5)], 5), 2.6, s, y + .8, M['fhi'], .2, .3); o.append(w)
    return [q for q in o if q]

def build_body():
    S_, SD, G, GD, C, E, IN = M['stl'], M['gy2'], M['gld'], M['gdm'], M['cfb'], M['drk'], M['ink']; p = []
    b = xpr(US, 77, 872, S_, 0); b = clip_(b, [(77, 85), (873, 85), (873, 200), (80, 200), (77, 196)], 1.0, S_); [pcut(b, q) for q in WN]; p.append(b)
    p.append(xpr([(9, 108), (16, 112), (16, 190), (9, 196)], 150, 866, E, 0))             # inner duct behind the windows
    # muzzle block with capped bore, sight notch, amber foot
    f_ = xpr([(13, 89), (17, 92), (26, 100), (33, 112), (36.5, 172), (36.5, 190), (33, 195)], 66, 81, SD, 1.6); cut(f_, lathe_('mc', [(50, 0), (50, 25), (90, 25), (90, 0)], BV, E, 40), bp([(60, 84), (73, 84), (73, 101), (60, 101)], 6, .5, E, 0)); p.append(f_)
    p += [lathe_('m1', [(64, 17), (63, 21), (64, 27), (67, 28.5), (72, 28.5), (84, 28.5), (84, 17), (64, 17)], BV, S_, 44), lathe_('m2', [(80, 0), (80, 17.5), (84, 17.5), (84, 0)], BV, E, 36), xpr([(27, 183), (27, 193), (20, 195)], 64, 70, G, .8)]
    for a, c, t, h_, m_ in ((92, 300, 85.6, 8, S_), (306, 520, 85.0, 7, SD), (526, 790, 84.4, 8.5, S_)):
        p += [bp([(a, t), (c, t), (c, 90), (a, 90)], h_, 1.4, m_, 0), bp([(a + 14, t - .9), (c - 14, t - .9), (c - 14, t + 2), (a + 14, t + 2)], 3.4, .6, M['gy3'], 0)] + [bp([(u, t - 1.5), (u + 7, t - 1.5), (u + 7, t + 1), (u, t + 1)], 5.4, .5, G, 0) for u in (a + 5, c - 12)]
    for k in range(8): p.append(skinline([(66 + 14 * t / 6, k * .7854 + t / 6 * .5) for t in range(7)], BV, 17.2, GD, .5))
    for s in (1, -1):
        for v, y in ((108, 23), (180, 31)): o = lathe_('sw', [(64.5, 0), (64.5, 3.2), (67, 3.2), (67, 0)], v, M['gy3'], 12); o.data.transform(Matrix.Translation((0, s * y, 0))); p.append(o)
        # slanted steel cheek at the nose, dark chart field, brass borders
        vs = [105.2, 118, 130, 144, 157, 168.8]; pn = band(((82, 105), (124, 169)), ((800, 105), (815, 169)), vs, fU, IN, .25, s); [pcut(pn, q) for q in WN]; p.append(pn)
        hi = [105.0, 118, 130, 144, 157, 169, 172.5, 193, 198.6]
        for a, c in ((403, 476), (489, 563)): q = band(((a, 105), (a + 84, 198)), ((c, 105), (c + 84, 198)), hi, fU, G, .55, s); [pcut(q, z) for z in WN]; p.append(q)
        for P_, w in (([(79, 104.6), (125, 170)], 1.8), ([(125, 170), (864, 170)], 1.4), ([(79, 104.6), (864, 104.6)], 1.2)): p.append(drape(ribbon(dens(P_, 14), w, s, 5, G, .6), fU, 5))
        for q in WN: p.append(drape(ribbon(cl(q), 1.5, s, 5, G, .9), fU, 5))
        # sun and star charts
        Q1 = [(84, 107), (800, 107), (812, 168), (124, 168)]; hole = lambda u, v: any(inpoly(z, u, v) for z in WN)
        def keep(L):
            for o in L:
                c = [(PX0 - v.co.x / MMPX, PY0 - v.co.z / MMPX) for v in o.data.vertices]; c = (sum(a for a, _ in c) / len(c), sum(b for _, b in c) / len(c))
                if not hole(*c) and inpoly(Q1, *c) and not (403 + (c[1] - 105) * .9 < c[0] < 563 + (c[1] - 105) * .9): p.append(o)
                else: bpy.data.objects.remove(o)
        keep(sun(128, 137, 22, s, 5, G, fU)); cu, cv = 128, 137
        for k in range(22): t = -1.1 + 2.5 * k / 21; keep(ln([(cu + 23.5 * math.cos(t), cv + 23.5 * math.sin(t)), (cu + (31 if k % 2 else 27) * math.cos(t), cv + (31 if k % 2 else 27) * math.sin(t))], .5, s, 5, G, .4, None, fU))
        for P_ in ([(272, 136), (286, 139)], [(272, 143), (292, 158), (306, 166)], [(196, 168), (210, 160), (222, 167)], [(316, 168), (326, 160), (340, 168)], [(398, 118), (412, 134), (414, 146)], [(352, 160), (356, 168)]): keep(ln(cr2(P_, 4), .6, s, 5, G, .4, None, fU))
        keep(stars([(206, 110, .7), (238, 160, .8), (250, 162, .7), (262, 164, .7), (246, 160, .6), (394, 113, .7), (396, 128, .8), (418, 164, 1), (444, 163, .9), (436, 160, .6), (300, 162, .7), (374, 161, .7)], [(1, 2), (2, 3), (7, 8)], s, 5, G, fU, 4, .55)); keep(dust(Q1, 120, 31, s, 5, G, fU, (.6, 1.4)))
        for r, w in ((97, .7), (92, .5)): keep(ln([(570 + r * math.cos(t), 150 + r * .9 * math.sin(t)) for t in [-.6 + .9 * k / 14 for k in range(15)]], w, s, 5, G, .4, None, fU))
        keep(ln([(730 + 66 * math.cos(t), 106 + 52 * math.sin(t)) for t in [3.1416 * k / 24 for k in range(25)]], .7, s, 5, G, .4, None, fU)); keep(ln([(730 + 112 * math.cos(t), 80 + 84 * math.sin(t)) for t in [.3 + 2.5 * k / 24 for k in range(25)]], .5, s, 5, G, .4, None, fU)); keep(ln(dens([(660, 116), (770, 116)], 8), .6, s, 5, G, .4, None, fU))
        keep(stars([(674, 118, .7), (680, 131, .7), (720, 131, 1), (724, 141, 1.2), (712, 166, 1.2), (746, 118, 1), (730, 138, .7), (742, 165, 1.1), (772, 155, 1), (800, 166, 1), (758, 136, .8), (700, 152, .8), (690, 112, .7), (784, 130, .7), (664, 160, .7)], [(2, 3), (3, 4), (3, 5), (6, 7), (5, 8), (8, 9)], s, 5, G, fU, 4.6, .6))
        # rivet, rune strip, vent plate with five flame slots
        p += [yc(140, 184, 6 * MMPX, s, 33, 36.6, G, 20)] + ring(140, 184, 3.6, .5, s, 36.6, E, None, None, None, 16) + [plt([(646, 182), (822, 182), (822, 196), (656, 196)], s, 35.4, E, .4), ribbon(cl([(646, 182), (822, 182), (822, 196), (656, 196)]), .7, s, 35.5, G, .5)]
        for k, c in enumerate('SOLWARDENFIRE'): p += glyph(c if c in 'SOLWARDENFI' else 'r', 669 + 11.7 * k, 189, 9, 0, .8, s, 35.8, G)
        for u in (838, 856): p += ring(u, 189, 5, .7, s, 35.5, GD, None, None, None, 16) + [plt(circ2(u, 189, 2.2, 8), s, 35.5, GD, .5)]
        VP = [(203, 199), (343, 199), (349, 204), (349, 288), (353, 303), (204, 303), (198, 288), (198, 204)]; v_ = plt(VP, s, CY + .6, SD, 2.6); SL_ = [[(229 + 23 * k, 229), (245 + 23 * k, 233), (245 + 23 * k, 274), (230 + 23 * k, 278)] for k in range(5)]; [pcut(v_, q) for q in SL_]; p.append(v_)
        p += [plt([(199, 288), (350, 288), (353, 303), (204, 303)], s, CY + 3.0, S_, 1.0), plt([(204, 200), (343, 200), (348, 206), (348, 220), (199, 220), (199, 206)], s, CY + 3.0, M['gy3'], .6)] + [ribbon(cl(q), .7, s, CY + 3.2, M['gy3'], .5) for q in SL_]
        for u, v in ((208, 207), (339, 207), (211, 295), (341, 296)): p += screw(u, v, 4, s, CY + 3.9, S_)
        # chevrons: brass rims, oxblood and brass enamel
        CH = []
        for d, r in ((0, 1), (40, 0), (87, 1), (128, 0)): CH += [([(488 + d, 202), (523 + d, 202), (555 + d, 249), (522 + d, 249)], r), ([(491 + d, 309), (525 + d, 309), (556 + d, 266), (523 + d, 266)], r)]
        CH.append(([(475, 223), (491, 223), (515, 258), (491, 289), (475, 289)], 1))
        for q, r in CH:
            c = (sum(a for a, _ in q) / len(q), sum(b for _, b in q) / len(q)); i_ = [(c[0] + (a - c[0]) * .70, c[1] + (b_ - c[1]) * .80) for a, b_ in q]
            p += [plt(q, s, CY, G, 1.6), plt(i_, s, CY + 1.6, M['red'] if r else GD, .35), ribbon(cl(i_), .7, s, CY + 1.7, M['gdl'], .5)]
        for u, v in ((737, 214), (809, 214), (737, 293), (809, 293)):
            d = 1 if v < 250 else -1; q = [(u - 9, v - 10 * d), (u, v - 11 * d), (u + 9, v + 1 * d), (u + 9, v + 6 * d), (u + 2, v + 11 * d), (u - 8, v - 1 * d)]; p.append(bp(q, 2.4, 1.2, M['sil'], s * (CY + .8)))
        p.append(ribbon([(662, 310), (862, 310)], .6, s, CY, M['gy3'], .4))
    # carbon core, flame box at the nose
    p += [xpr([(26, 197), (CY, 204), (CY, 303), (25, 313)], 152, 868, C, 1.0), xpr([(24, 197), (27, 201), (27, 276), (24, 280)], 128, 156, E, 0), xpr([(CY + 2, 196), (CY + 2, 312), (30, 312), (30, 196)], 860, 872, S_, 1.0)]
    for s in (1, -1):
        for u0, u1, y in ((112, 124, 27), (150, 158, 31)): p.append(bp([(u0, 197), (u1, 197), (u1, 262), (u1 + 4, 284), (u0 + 4, 284), (u0, 262)], 4, 1.2, M['gy2'], s * y))
    p.append(bp([(112, 196), (124, 196), (124, 204), (112, 204)], 27, .8, M['gy2'], 0))
    return J('Body', [q for q in p if q])

def build_rail():
    S_, SD, G, E, IN = M['stl'], M['gy2'], M['gld'], M['drk'], M['ink']; p = []
    OUT = [(62, 414), (100, 416), (160, 374), (428, 378), (446, 330), (460, 326), (664, 326), (664, 324), (766, 326), (766, 380), (782, 388), (848, 388), (868, 372), (906, 368), (906, 306), (132, 306), (100, 320), (84, 344)]
    WR_ = [(26, 304), (34, 313), (34, 370), (27, 388), (21, 418)]; b = xpr(WR_, 60, 908, S_, 0); p.append(clip_(b, OUT, 1.0, S_))
    # prow: steel ramp, engraved nose plate
    p += [bp([(62, 320), (78, 302), (112, 284), (158, 284), (158, 308), (130, 308), (98, 322), (84, 346), (62, 342)], 35.5, 2.0, S_, 0), bp([(54, 322), (64, 318), (66, 346), (62, 412), (54, 404)], 34, 2.5, SD, 0), bp([(52.6, 334), (54, 334), (54, 400), (52.6, 398)], 28, .3, IN, 0)] + [bp([(52, v), (54, v), (54, v + 1.8), (52, v + 1.8)], 26, .2, G, 0) for v in (337, 394)] + [bp([(52, 337), (54, 337), (54, 396), (52, 396)], .8, .2, G, y) for y in (-25.4, 25.4)] + [lathe_('ns', [(51.6, a), (51.6, b_), (54, b_), (54, a), (51.6, a)], 366, G, 40) for a, b_ in ((11, 12.2), (4, 5.4))]
    for k in range(16): t = .3927 * k; p.append(mat(tube_path('nr', [Vector((X(52.2), q * math.sin(t), Z(366) + q * math.cos(t))) for q in (5.4, 17 if k % 2 else 11)], .45, G, 5), G))
    for y in (-21, 21): p += [bp([(52, v), (54, v), (54, v + 1.6), (52, v + 1.6)], 2.6 + j % 2, .2, G, y) for j, v in enumerate((346, 352, 358, 372, 378, 384))]
    for s in (1, -1):
        fr = lambda u, v: sk(WR_, v) + .2
        Q = [(71, 408), (98, 411), (158, 369), (420, 372), (436, 334), (442, 326), (446, 312), (134, 312), (104, 325), (91, 346)]
        o = plt(Q, s, 5, IN, .25); bm = bmesh.new(); bm.from_mesh(o.data)
        for z in (369.9, 387.9): bmesh.ops.bisect_plane(bm, geom=list(bm.verts) + list(bm.edges) + list(bm.faces), plane_co=(0, 0, Z(z)), plane_no=(0, 0, 1))
        bm.to_mesh(o.data); p.append(drape(o, fr, 5)); A = lambda P_, w=.6, q=None: p.extend(ln(P_, w, s, 5, G, .4, q, fr)); p.append(drape(ribbon(dens(cl(Q), 6), 1.2, s, 5, G, .7), fr, 5))
        cu, cv = 108, 310
        for r, w in ((21, .7), (44, .5), (58, .5), (64, .6), (80, .6), (84, .5)): p.extend(ring(cu, cv, r, w, s, 5, G, Q, fr, None, 72))
        for k in range(26): t = 3.1416 * (k + .5) / 26; A([(cu + r * math.cos(t), cv + r * math.sin(t)) for r in (22, 40 if k % 2 else 31)], .6, Q)
        for k in range(9): t = .22 + 2.5 * k / 8; a = (cu + 72 * math.cos(t), cv + 72 * math.sin(t)); p.extend(glyph('solwarden'[k], *a, 9, t - 1.571, .6, s, 5, G, fr)) if inpoly(Q, *a) else None
        for t in (.5, 1.571, 2.2): A([(cu + 22 * math.cos(t), cv + 22 * math.sin(t)), (cu + 64 * math.cos(t), cv + 64 * math.sin(t))], .45, Q)
        cu, cv = 276, 408
        for r, w in ((90, .7), (86, .5)): p.extend(ring(cu, cv, r, w, s, 5, G, Q, fr, None, 72))
        for k in range(26): t = -3.1416 * (k + .5) / 26; A([(cu + 86.5 * math.cos(t), cv + 86.5 * math.sin(t)), (cu + 89.5 * math.cos(t), cv + 89.5 * math.sin(t))], .45, Q)
        for P_ in ([(214, 313), (240, 368)], [(284, 313), (272, 368)], [(344, 320), (304, 368)], [(364, 360), (420, 342)]): A(dens(P_, 8), .45, Q)
        for N_, L_ in (([(204, 312, .7), (212, 322, .8), (208, 330, 1), (196, 330, .9)], [(0, 1), (1, 2), (2, 3)]), ([(244, 343, 1), (256, 350, .8), (270, 349, .8), (262, 356, .7), (270, 363, .8), (254, 362, .7)], [(0, 1), (1, 2), (1, 3), (3, 4), (4, 5)]), ([(302, 336, .9), (306, 347, 1.1), (322, 343, 1)], [(0, 1), (1, 2)]), ([(370, 340, 1.1), (394, 338, .9), (366, 333, .7), (414, 320, 1.1), (430, 325, .9), (406, 347, 1.1), (394, 366, 1), (412, 358, .9), (414, 348, .7)], [(0, 1), (2, 3), (3, 4), (3, 5), (5, 6), (5, 7), (5, 8)]), ([(72, 406, .9), (98, 399, 1), (85, 390, .9), (104, 390, .8)], [(0, 1), (1, 2), (1, 3)]), ([(234, 316, .7), (263, 330, .8), (350, 331, .8), (352, 323, .7), (382, 320, .6), (222, 342, .6), (138, 345, .7), (154, 342, .8), (155, 328, .7), (164, 318, .7)], [(6, 7), (7, 8), (8, 9)])): p.extend(stars(N_, L_, s, 5, G, fr, 4.4, .6, Q))
        p.extend(dust(Q, 70, 41, s, 5, G, fr, (.6, 1.3)))
        # plaque block and filigree under the chamber
        p += [plt(rr(778, 852, 333, 369, 3), s, 34, IN, .9), ribbon(cl(rr(778, 852, 333, 369, 3)), 1.0, s, 34.7, G, .6)] + [btxt(t, 815, 341.5 + 9.6 * k, 7.6, s, 34.9, G, 0, .86, .02) for k, t in enumerate(('ETERNAL DAWN', 'SOLAR FORGE', 'No. 061'))]
        for u, v in ((783, 337), (848, 365)): p.append(yc(u, v, 1.6, s, 34, 35.6, G, 10))
        p.append(ribbon([(446, 318), (764, 320)], 1.0, s, 34, G, .5))
    # light tube under the barrel
    p += [lathe_('lt', [(655, 0), (655, 11), (770, 11), (770, 0)], 366, M['gy2'], 24), bp([(655, 326), (768, 326), (768, 334), (655, 334)], 28, 1, M['gy2'], 0), bp([(756, 326), (768, 326), (768, 372), (756, 372)], 26, 1.2, SD, 0), bp([(652, 328), (662, 328), (662, 374), (652, 374)], 22, 1.0, SD, 0)]
    return J('Frame', [q for q in p if q])

def build_receiver():
    S_, SD, G, GD, E, IN, GL = M['stl'], M['gy2'], M['gld'], M['gdm'], M['drk'], M['ink'], M['gdl']; p = []
    TC = [(11, 86), (19, 88.5), (27, 99), (35.5, 120), (36.5, 126), (36.5, 172), (34, 178)]; b = xpr(TC, 800, 1200, S_, 0)
    p.append(clip_(b, [(800, 130), (850, 100), (880, 86), (1020, 88), (1166, 126), (1176, 140), (1176, 178), (866, 178), (800, 172)], 1.2, S_)); ft = lambda u, v: sk(TC, v) + .2
    for s in (1, -1):
        Q = [(806, 119), (868, 101), (1030, 101), (1112, 119)]; o = plt(Q, s, 5, IN, .3); p.append(drape(o, ft, 5)); p.append(drape(ribbon(dens(cl(Q), 8), 1.2, s, 5, G, .6), ft, 5)); p += [drape(q, ft, 5) for q in area(Q, s, 5.3, G, 5.2, .8, 5)]
        p += [bp([(803, 122), (930, 122), (930, 143), (814, 143)], 3, 1.0, E, s * 35), bp([(812, 143), (940, 143), (940, 166), (850, 166), (824, 162)], 4, 1.6, S_, s * 36.5), ribbon([(806, 124), (926, 124)], 1.6, s, 38, M['gy3'], .5)]
        # three shell caps in steel cups, brass rims, engraved faces, extractor lugs
        for c in (967, 1023, 1078):
            p += [yc(c - 5, 155, 28 * MMPX, s, 26, 39, S_, 32), yc(c, 157, 29 * MMPX, s, 38, 41.5, G, 36), yc(c, 157, 26.5 * MMPX, s, 41, 44.0, GL, 36), yc(c, 157, 20 * MMPX, s, 43, 43.2, E, 30), yc(c, 157, 19.4 * MMPX, s, 43, 44.6, GD, 30)]
            p += ring(c, 157, 15.5, .7, s, 44.6, GL, None, None, None, 26) + ring(c, 157, 8.5, .6, s, 44.6, GL, None, None, None, 20) + [bp([(c - 2.6, 150), (c + 2.6, 150), (c + 2.6, 166), (c - 2.6, 166)], 1.2, .4, GL, s * 45), ribbon([(c - 18, 160), (c - 9, 160)], .6, s, 44.6, E, .3), ribbon([(c + 9, 160), (c + 18, 160)], .6, s, 44.6, E, .3)]
            p += [ribbon([(c + 10 * math.cos(t), 157 + 10 * math.sin(t)), (c + 14.5 * math.cos(t), 157 + 14.5 * math.sin(t))], .8, s, 44.6, GL, .4) for t in [.5236 * k for k in range(12)]] + [bp([(c + 12, 181), (c + 20, 175), (c + 32, 190), (c + 26, 198)], 3.2, .8, G, s * 38)]
        # rear frame: display, brass filigree inlay
        p += [plt(rr(1126, 1174, 152, 168, 3), s, 37.4, E, .8), ribbon(cl(rr(1126, 1174, 152, 168, 3)), .9, s, 38, M['gy3'], .6), btxt('SOLARIS', 1155, 160, 8.5, s, 38.2, M['sil'], 0, .9, .02)]
        PN = [(1117, 234), (1171, 234), (1166, 311), (1119, 311)]; p += [plt(PN, s, 37.4, IN, .6), ribbon(cl(PN), 1.2, s, 37.8, G, .7)] + area(PN, s, 38, G, 5.0, .8, 8, ((1143, 272, 26),)) + ring(1143, 272, 23, .8, s, 38, GL, None, None, 31, 40) + ring(1143, 272, 19.5, .6, s, 38, GL, None, None, 27, 36) + area([(1143 + 18 * math.cos(t), 272 + 25 * math.sin(t)) for t in [.3927 * k for k in range(16)]], s, 38, GL, 4.2, .75, 12)
        p += [bp([(868, 296), (1114, 296), (1114, 315), (868, 315)], 3.5, 1.0, G, s * 34.5), ribbon([(876, 310), (1106, 310)], .7, s, 38, GD, .4)] + [g_ for k, c in enumerate('solwarden') for g_ in glyph(c, 945 + 12 * k, 303, 7, 0, .7, s, 37.8, GD)]
        LP = [(908, 334), (984, 334), (992, 352), (986, 364), (914, 364)]; p += [drape(q, lambda u, v: 24.2, 5) for q in panel(LP, s, 5, G, 14, 5.5, .8)]
        p += screw(1136, 216, 4, s, 37.4, M['sil'])
    RF = [(1092, 124), (1122, 118), (1152, 132), (1176, 154), (1183, 176), (1179, 230), (1169, 331), (1161, 335), (1110, 335), (1110, 194), (1092, 186)]; p.append(bp(RF, 37.4, 2.6, S_, 0))
    p += [bp([(1150, 130), (1168, 134), (1196, 139), (1203, 153), (1176, 153)], 14, 1.6, GD, 0), bp([(866, 312), (1112, 312), (1112, 326), (1100, 332), (880, 332), (866, 326)], 31, 1.6, E, 0), xpr([(20, 176), (27, 180), (27, 196), (20, 196)], 866, 1112, E, 0)]
    p.append(bp([(864, 174), (1114, 174), (1114, 298), (864, 298)], 12, 0, E, 0))
    for a in (866, 1106): p.append(lathe_('cw', [(a, 0), (a, 53), (a + 7, 53), (a + 7, 0)], CV, SD, 40))
    # lower receiver, guard, grip tang
    p += [bp([(866, 328), (1130, 328), (1130, 346), (1112, 352), (1000, 340), (992, 352), (988, 368), (900, 370), (868, 366)], 24, 1.6, S_, 0)]
    g = bp([(984, 334), (1120, 334), (1118, 392), (1066, 392), (1030, 388), (1000, 368)], 11, 1.8, S_, 0); pcut(g, [(1004, 341), (1066, 341), (1072, 352), (1072, 378), (1034, 376), (1012, 360)]); p.append(g)
    p.append(bp([(1056, 372), (1110, 372), (1112, 400), (1100, 424), (1086, 430), (1074, 426), (1062, 400)], 16, 2.2, S_, 0))
    return J('Receiver', [q for q in p if q])

def build_core():                                                           # cage that turns round the fire: end collars, bars, rings
    G, S_, GL, SD = M['gld'], M['gy3'], M['gdl'], M['gy2']; p = [lathe_('c1', [(u0, r0), (u0, r1), (u1, r1), (u1, r0), (u0, r0)], CV, m, 44) for u0, u1, r0, r1, m in ((872, 880, 29, 47, SD), (898, 918, 40, 48, SD), (918, 922, 42, 49.5, G), (1030, 1042, 43, 49.5, SD), (1042, 1045, 43, 50, GL), (1064, 1076, 42, 48.5, SD), (1086, 1092, 36, 47, G), (1094, 1106, 18, 34, M['sil']))]
    for k in range(8):
        t = .7854 * k; o = bp([(898, -5), (1034, -5), (1040, 0), (1034, 5), (898, 5)], 2.0, .6, S_, 0); o.data.transform(Matrix.Translation((0, 0, -Z(0)))); o.data.transform(Matrix.Rotation(math.pi / 2, 4, 'X')); o.data.transform(Matrix.Translation((0, 0, 31.2))); o.data.transform(Matrix.Rotation(t, 4, 'X')); o.data.transform(Matrix.Translation((0, 0, Z(CV)))); p.append(o)
        p.append(mat(tube_path('cg', [Vector((X(u), 30.6 * math.sin(t + .39), Z(CV) + 30.6 * math.cos(t + .39))) for u in (1040, 1090)], 1.5, G, 6), G))
    return J('SpinCore', p)

def build_optic():
    D, S_, G, E = M['gy2'], M['gy3'], M['gld'], M['drk']; p = [bp([(858, 70), (966, 70), (972, 82), (968, 96), (872, 96), (858, 86)], 17, 1.8, D, 0), bp([(862, 52), (998, 41), (1000, 78), (862, 80)], 19.5, 1.8, D, 0), bp([(978, 76), (996, 76), (1000, 92), (984, 92)], 12, 1, S_, 0), bp([(1000, 56), (1009, 56), (1023, 96), (1008, 96)], 9, 1.2, S_, 0)]
    H_ = [(884, 60), (890, 6), (898, -11), (934, -11), (942, 6), (952, 44), (952, 66), (884, 66)]; h = xpr([(11, -11), (17, -7), (20.5, 4), (21.5, 24), (21.5, 66)], 882, 956, D, 0); cut(h, xpr([(8, -6), (13, -3), (16.6, 8), (17.2, 24), (17.2, 49)], 870, 970, E, 0)); p.append(clip_(h, H_, 1.0, D))
    for s in (1, -1):
        p += [plt(rr(895, 922, 44, 53, 2), s, 21.5, E, .4), ribbon(cl(rr(895, 922, 44, 53, 2)), .7, s, 21.6, S_, .5), plt(circ2(900, 48.5, 2.6, 10), s, 21.8, M['sil'], .4), ribbon([(888, 60), (950, 60)], 1.0, s, 21.5, G, .5), ribbon([(956, 54), (994, 50)], .8, s, 19.5, S_, .4)]
        for u in (892, 966): p += [yc(u, 81, 5.5 * MMPX, s, 14, 19, S_, 20), yc(u, 81, 3.2 * MMPX, s, 14, 19.4, E, 6)]
        p += [yc(965, 60, 3.0, s, 18, 20.6, S_, 16), yc(965, 60, 1.7, s, 18, 20.9, E, 6)]
    p.append(yc(976, 50, 4.5, 1, 18, 24, S_, 24)); return J('Optic', [q for q in p if q])

ST_T = [(140, 1160), (137, 1168), (139, 1192), (142, 1290), (146, 1400), (150, 1436), (158, 1454), (172, 1465)]; ST_B = [(333, 1160), (333, 1192), (350, 1230), (377, 1296), (396, 1362), (408, 1408), (413, 1434), (410, 1448), (398, 1456), (380, 1459)]
def build_stock():
    W, G, GD, GL, E = M['wod'], M['gld'], M['gdm'], M['gdl'], M['drk']; p = []; R = []; HW = [(27, 1160), (27, 1190), (23, 1230), (21, 1300), (22, 1400), (22, 1440), (19, 1458), (15, 1466)]
    def sec(u):
        t, b, w = sk(ST_T, u), sk(ST_B, u), sk(HW, u); h = (b - t) / 2; c = (b + t) / 2; return [Vector((X(u), w * math.copysign(abs(math.sin(a)) ** .74, math.sin(a)), Z(c - h * math.copysign(abs(math.cos(a)) ** .74, math.cos(a))))) for a in [2 * math.pi * k / 28 for k in range(28)]]
    for u in (1160, 1168, 1180, 1192, 1210, 1230, 1260, 1296, 1330, 1362, 1400, 1420, 1436, 1448, 1456, 1463): R.append(sec(u))
    p.append(lf(R, W))
    def fw(u, v):
        t, b, w = sk(ST_T, u), sk(ST_B, u), sk(HW, u); h = (b - t) / 2; q = min(.995, abs(v - (b + t) / 2) / h); ca = q ** (1 / .74); return w * max(.02, 1 - ca * ca) ** .37 + .15
    BP_ = [(1404, 214), (1410, 206), (1440, 206), (1462, 206), (1461, 240), (1460, 275), (1458, 310), (1456, 345), (1430, 344), (1402, 342), (1396, 330), (1398, 314), (1408, 308), (1420, 307), (1428, 290), (1431, 262), (1428, 246), (1418, 240), (1407, 232)]
    for s in (1, -1):
        o = plt(BP_, s, 5, G, 2.6); p.append(drape(o, fw, 5)); p.append(drape(ribbon(cl(dens(BP_, 2)), .9, s, 7.6, GL, .5), fw, 5))
        for u, v in ((1416, 222), (1406, 327)): p += [drape(q, fw, 5) for q in (plt(circ2(u, v, 7.5, 16), s, 7.6, M['sil'], .8), ribbon([(u - 4, v + 2), (u + 4, v - 2)], .9, s, 8.4, E, .3))]
        for u, v in ((1453, 221), (1450, 330)): p.append(drape(plt(circ2(u, v, 3.4, 10), s, 7.6, E, .4), fw, 5))
        for k in range(8): p += [drape(q, fw, 5) for q in (plt(oval(1443 - .6 * k, 232 + 11.2 * k, 5.2, 4.2, 0, 12), s, 7.6, GL, .7), plt(oval(1443 - .6 * k, 232 + 11.2 * k, 3.0, 2.2, 0, 10), s, 8.3, GD, .2))]
        # own seal: rayed sun over a rising flame, lettered ring
        cu, cv = 1338, 261; OV_ = lambda f: [(cu + 37 * f * math.cos(t), cv + 57 * f * math.sin(t)) for t in [6.2832 * k / 48 for k in range(48)]]; D = lambda o: p.append(drape(o, fw, 5)) if o else None
        D(plt(OV_(1), s, 5, G, 1.8)); D(plt(OV_(.92), s, 6.8, GD, .2)); D(ribbon(cl(OV_(.97)), 1.0, s, 6.8, GL, .7)); D(ribbon(cl(OV_(.66)), .7, s, 6.9, GL, .6))
        for tx, t0, dr in (('LET THERE BE LIGHT', -1.571, 1), ('SOLAR FORGE', 1.571, -1)):
            for k, c in enumerate(tx):
                if c != ' ': t = t0 + dr * .205 * (k - (len(tx) - 1) / 2); D(btxt(c, cu + s * 37 * .79 * math.cos(t), cv + 57 * .79 * math.sin(t), 7.6, s, 6.9, GL, 0, .9, .02))
        for k in range(16): t = 6.2832 * k / 16; e = .56 if k % 2 == 0 else .44; D(ribbon([(cu + 37 * .27 * math.cos(t), cv - 8 + 57 * .20 * math.sin(t)), (cu + 37 * e * math.cos(t), cv - 8 + 57 * e * .78 * math.sin(t))], 1.1, s, 6.9, GL, .7, .2))
        D(plt(circ2(cu, cv - 8, 8, 20), s, 6.9, GL, .9)); D(plt(circ2(cu, cv - 8, 5, 16), s, 7.8, GD, .2))
        for e in (-1, 1): D(ribbon(cr2([(cu + e * 3, cv + 33), (cu + e * 12, cv + 24), (cu + e * 10, cv + 14), (cu + e * 17, cv + 8)], 4), 1.5, s, 6.9, GL, .8, .2))
        D(ribbon([(cu, cv + 35), (cu, cv + 8)], 1.4, s, 6.9, GL, .8, .3)); D(ribbon(cr2([(1182, 231), (1196, 230), (1214, 226), (1224, 220)], 4), 1.0, s, 5, E, .3, .3))
    p.append(bp([(1461, 168), (1467, 172), (1470, 196), (1459, 398), (1452, 404)], 15, 2, M['rub'], 0)); return J('Stock', [q for q in p if q])

def build_grip():
    W, G, GL = M['wod'], M['gld'], M['gdl']; F = [(1076, 384), (1070, 410), (1074, 430), (1082, 448), (1084, 462), (1098, 474), (1098, 490), (1096, 506)]; B = [(1126, 384), (1140, 410), (1148, 430), (1156, 448), (1161, 462), (1168, 474), (1176, 490), (1184, 506)]; R = []
    F = [(1092, 344)] + F; B = [(1130, 344)] + B
    for (a, v), (b, _) in zip(F, B): R.append([Vector((X((a + b) / 2 - (b - a) / 2 * math.copysign(abs(math.cos(t)) ** .8, math.cos(t))), 15.5 * math.copysign(abs(math.sin(t)) ** .7, math.sin(t)), Z(v))) for t in [6.2832 * k / 20 for k in range(20)]])
    p = [lf(R, W), bp([(1092, 503), (1184, 497), (1189, 508), (1168, 530), (1122, 536), (1096, 530)], 17, 3, G, 0), bp([(1094, 499), (1183, 492), (1185, 499), (1094, 506)], 17.8, 1.0, GL, 0)]
    for s in (1, -1): p += screw(1118, 400, 6, s, 15, M['sil']) + ring(1140, 516, 8, .8, s, 17, GL, None, None, None, 18)
    return J('Grip', [q for q in p if q])

def build_pump():
    W, E = M['wod'], M['drk']; PS = [(24, 328), (32, 332), (37, 342), (38.5, 356), (37, 372), (31, 386), (20, 393)]; b = xpr(PS, 420, 664, W, 0); b = clip_(b, [(438, 341), (452, 330), (648, 330), (657, 336), (663, 366), (661, 394), (436, 390), (426, 382)], 1.6, W); p = [b]; f = lambda u, v: sk(PS, v) + .1
    for s in (1, -1):
        for k in range(4):                                                  # carved finger scoops: dark rim, sunken face
            u = 474 + 42.5 * k; q = rr(u, u + 25, 346, 384, 5); o = plt(q, s, 5, M['wdk'], .15); bm = bmesh.new(); bm.from_mesh(o.data)
            for z in (355.9, 371.9): bmesh.ops.bisect_plane(bm, geom=list(bm.verts) + list(bm.edges) + list(bm.faces), plane_co=(0, 0, Z(z)), plane_no=(0, 0, 1))
            bm.to_mesh(o.data); p += [drape(o, f, 5), drape(ribbon(dens(cl(q), 2), 1.6, s, 5, W, .9), f, 5)]
        p.append(drape(ribbon(dens([(446, 338), (648, 338)], 8), .9, s, 5, M['wdk'], .4), f, 5))
    p.append(xpr([(16, 326), (24, 328), (24, 336), (16, 336)], 440, 650, E, .5)); return J('Pump', [q for q in p if q])

def build_all():
    materials(); O = {}; _w = open(os.path.join(_d, 'old_parts.py'), encoding='utf8').read(); i = _w.index("    tiled('wod'"); j = _w.index("    tiled('clo'", i); exec(textwrap.dedent(_w[i:j]).replace('(.009, .0042, .0026), (.060, .0215, .0090)', '(.011, .0024, .0015), (.036, .0072, .0038)'), globals(), dict(locals()))
    tiled('cfb', 'tile_carbon.png', (.0012, .0012, .0015), (.0085, .0085, .0095), .12, 30, (.40, .28))
    for n_ in M['cfb'].node_tree.nodes:
        if n_.type == 'BSDF_PRINCIPLED': n_.inputs['Specular IOR Level'].default_value = .18
    plasma('fir', ((.28, (.62, .13, .004)), (.44, (1.0, .36, .018)), (.58, (1.0, .62, .09)), (.74, (1.0, .88, .42))), 34); plasma('fdk', ((.30, (.045, .006, .0008)), (.48, (.20, .032, .002)), (.62, (.52, .11, .006)), (.76, (.85, .26, .02))), 30); plasma('fhi', ((.3, (1.0, .74, .20)), (.7, (1.0, .95, .62))), 40)
    for n, f in (('Body', build_body), ('Frame', build_rail), ('Receiver', build_receiver), ('SpinCore', build_core), ('Optic', build_optic), ('Stock', build_stock), ('Grip', build_grip), ('Pump', build_pump)): O[n] = f(); O[n].name = n; print('BUILT', n, len(O[n].data.polygons), flush=True)
    F_, FD, FH = M['fir'], M['fdk'], M['fhi']; c = []
    for s in (1, -1):
        for k, q in enumerate(WN): c += fire(q, s, 19.5, 50 + k)
        for k in range(5): c.append(plt([(228 + 23 * k, 227), (247 + 23 * k, 231), (247 + 23 * k, 276), (228 + 23 * k, 280)], s, CY + .2, F_, .3)); c.append(ribbon([(240 + 23 * k, 234), (241 + 23 * k, 273)], 3.6, s, CY + .6, FH, .25))
        c += [plt([(124, 199), (150, 199), (150, 276), (128, 276)], s, 27.6, F_, .3), ribbon(cr2([(140, 204), (136, 226), (142, 250), (138, 272)], 4), 4.5, s, 28, FH, .25)]
    c += [xpr([(22, 203), (22, 262)], 122, 127, F_, 0), lathe_('lg', [(660, 0), (660, 10.6), (760, 10.6), (760, 0)], 347, F_, 20)]
    for s in (1, -1): c.append(ribbon([(662, 347), (756, 347)], 3.2, s, 10.2, FH, .6))
    O['PlasmaFire'] = join('PlasmaFire', [q for q in c if q])
    # fire core: dim heart with brighter swirling tongues on it
    c = [lathe_('fc', [(874, 0), (874, 30), (890, 37), (905, 40), (1060, 40), (1080, 37), (1094, 30), (1094, 0)], CV, F_, 44)]
    def arm(P_, w, m, a0, h):
        bm = bmesh.new(); L_ = []; q = cr2(P_, 7); n = len(q); R0 = 40 * MMPX
        for k, (u, t) in enumerate(q): e = w * math.sin(math.pi * (k + .4) / (n - .2)) ** .6; L_.append([bm.verts.new((X(u + d * e), (R0 + hh) * math.sin(t + a0), Z(CV) + (R0 + hh) * math.cos(t + a0))) for d, hh in ((-1, .05), (-.4, h), (.4, h), (1, .05))])
        for A, B in zip(L_, L_[1:]):
            for j in range(3): bm.faces.new((A[j], A[j + 1], B[j + 1], B[j]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return mat(mk('am', bm), m)
    for a0 in [1.2566 * k for k in range(5)]: c += [arm([(912, .1), (940, .5), (972, .7), (1000, 1.1), (1030, 1.3), (1056, 1.2)], 7, FD, a0, .5), arm([(920, .75), (950, 1.0), (984, .95), (1016, 1.4)], 7, FH, a0, .9), arm([(1040, .2), (1052, .6), (1060, 1.0)], 5, FD, a0, .4)]
    for u in (886, 1082): c.append(lathe_('fr', [(u, 38), (u, 41.5), (u + 5, 41.5), (u + 5, 38), (u, 38)], CV, FH, 40))
    O['PlasmaCore'] = join('PlasmaCore', c)
    O['OpticLens'] = xpr([(12, -6), (16.4, 8), (17, 24), (17, 49)], 892, 894, M['lens'], 0); H = M['hot']; g = []
    for P_ in ([(-12, 20), (-7, 20)], [(7, 20), (12, 20)], [(0, 3), (0, 10)], [(0, 30), (0, 38)], [(-6.5, 20), (0, 8), (6.5, 20), (0, 33), (-6.5, 20)]): g.append(mat(tube_path('rt', [Vector((X(891), y, Z(v))) for y, v in P_], .28, H, 5), H))
    g.append(blob('rd', 891, 20, 0, .5, .5, .5, H, 8)); O['GlowReticle'] = join('GlowReticle', g)
    O['Glow2Led'] = join('Glow2Led', [plt(circ2(1132.5, 160, 4.2, 12), s, 38.2, M['cyn'], .5) for s in (1, -1)])
    O['Trigger'] = limb([(1044, 342, 12, 9), (1038, 350, 10, 9), (1032, 360, 7.5, 8), (1026, 369, 5, 7), (1022, 372, 2.4, 5)], M['gld'], 14, 0, 3)
    O['OpticLens'].visible_camera = O['OpticLens'].visible_shadow = O['OpticLens'].visible_diffuse = O['OpticLens'].visible_glossy = False
    tri_report(O); par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(1044, 342), 'SpinCore': P3(990, CV), 'Pump': P3(545, 360)})
