# SHARPSHOOTER parts (exec'd by build_shp.py; game id omn). Traced on Common Grade/Sharpshooter.jpg through refcam/shp_vp.py (long edges level to ~2 mm).
# Bore z = 0, crown x = 0, rear = -x. Ref parts: slotted crown brake + collars; bare steel slide block and lower block, flip front sight, sling loop; grey-green skeleton
# shroud (2 windows, 2 inset panels); black rail; gear nut + red spring in an open window; olive receiver / grip with counter, emblem, stamps; tan canted foregrip;
# holo sight; rear block; square tube + skeleton stock with ribbed pad. Moving: Magazine, Trigger, Bolt (gear nut + spring follower).
_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'refcam', 'shp_vp.py'), encoding='utf8').read().split('if __name__')[0]); BV_ = PY0
exec(open(os.path.join(_d, 'photo_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'cast_kit.py'), encoding='utf8').read())
def U(x): return PX0 - x / MMPX
def Vz(z): return PY0 - z / MMPX
def mm(P_): return [uv(a, b) for a, b in P_]
def zat(px, py, y=0): return CAM.at_y(px, py, y)[1]
def xat(px, py, y=0): return CAM.at_y(px, py, y)[0]
def cq(P_, yp, hw, ch, m, r=4.0, y=0.0): return cast(RP(P_, yp - 1.14 * min(ch, hw * .8)), hw, ch, m, r=r, y=y)
def cR(P_, yp, hw, ch, m, r=4.0):                                          # cast with a two-step rounded edge (the soft moulded bodies of the photo)
    ol = RP(P_, yp - 1.6 * ch); pf = [(1.9, 0), (1.2, .18), (.55, .55), (.18, 1.2), (0, 1.9)]; pr = [(a * ch, -hw + b * ch) for a, b in pf]; pr += [(a, -b) for a, b in pr[::-1]]
    L = [[(X(q[0]), yy, Z(q[1])) for q in ro(inset(ol, i_ / MMPX), max(1.0, r - i_ * .2), 3)] for i_, yy in pr]; n = len(L[0]); V = [q for l in L for q in l]
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(L) - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(range((len(L) - 1) * n, len(L) * n))]
    me = bpy.data.meshes.new('cR'); me.from_pydata(V, [], F); o = bpy.data.objects.new('cR', me); bpy.context.collection.objects.link(o)
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); return mat(o, m)
def ln(P_, s, y, m, r=.4): return strk([V3(u, v, s * (y + .05)) for u, v in dens(P_, 1)], r, m)
def rim(P_, s, y, r=.22): return ln(cl(P_), s, y, M['edg'], r)
def pock(o, P_, y, d, s, m=None):                                         # sunk panel with a dark or coloured floor and a worn rim
    q = RP(P_, y); sidecut(o, q, y - d, s); return [rim(q, s, y)] + ([plt(q, s, y - d - .1, m, .25)] if m else [])
def scr(px, py, y, s, r=2.6): q = R_(px, py, y); return [yc(q[0], q[1], r, s, y - 1, y + .5, M['gy2'], 18), yc(q[0], q[1], r * .45, s, y, y + .65, M['blk'], 6)]

def build_barrel():
    S, D, B, N2, N3, E, ST = M['bst'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg'], M['stl']; p = []
    R0 = 14.2; b = xtube('br', [(U(1.2), 9.6), (U(1.2), 12.4), (U(-.6), R0), (U(-36), R0), (U(-39), 11.6), (U(-39), 0), (U(-34), 0), (U(-34), 9.6), (U(1.2), 9.6)], 0, BV_, S, 48)
    for k in range(4): a = k * math.pi / 2 + math.pi / 4; c = gbox('cr', -8.5, 3, -4.6, 4.6, 7, 17); c.data.transform(Matrix.Rotation(a, 4, 'X')); cut(b, c)
    for a in (0, math.pi):                                                 # raked gas slots, both flanks, upper and lower rows
        for sg in (1, -1):
            for x in (-15, -23):
                c = gbox('sl', -6.6, 6.6, -1.5, 1.5, 8, 18); c.data.transform(Matrix.Translation((x, 0, 0)) @ Matrix.Rotation(a - math.pi / 2 + sg * .62, 4, 'X') @ Matrix.Rotation(sg * .62, 4, 'Z')); cut(b, c)
    p.append(b)
    p += [xtube('bi', [(U(-9), 9.55), (U(-9), 5.2), (U(-33), 5.2), (U(-33), 9.55), (U(-9), 9.55)], 0, BV_, B, 32), xtube('bh', [(U(-14), 5.3), (U(-14), 0), (U(-16), 0), (U(-16), 5.3)], 0, BV_, B, 24)]
    for x, r, w, m in ((-41, 12.6, 3, N2), (-45, 14.2, 3.4, S), (-50, 14.6, 4, D), (-56, 12.4, 10, D)): p.append(xtube('co', [(U(x + w / 2), 0), (U(x + w / 2), r - .8), (U(x + w / 2 - .8), r), (U(x - w / 2 + .8), r), (U(x - w / 2), r - .8), (U(x - w / 2), 0)], 0, BV_, m, 44))
    p.append(xtube('bb', [(U(-50), 0), (U(-50), 8.2), (U(-420), 8.2), (U(-420), 0)], 0, BV_, D, 32))
    for s in (1, -1):                                                      # engraved diamonds / chevrons on the brake flank
        for P_ in ([(-24, 0), (-28, 3.4), (-32, 0), (-28, -3.4), (-24, 0)], [(-36.5, 4.6), (-33, 0), (-36.5, -4.6)], [(-12, 0), (-15, 2.8), (-18, 0), (-15, -2.8), (-12, 0)]):
            p.append(strk([V3(U(x), Vz(z), s * (math.sqrt(R0 * R0 - z * z) + .05)) for x, z in P_], .38, B))
    # slide block: bare steel, wide top chamfer, front bulge with a fitted plate
    Y = 14.0; SU = [(334, 129), (452, 123), (457, 161), (409, 167), (409, 251), (312, 259), (291, 231), (289, 200), (300, 190), (338, 190)]; o = cq(SU, Y, Y, 3.6, ST, r=2); xcut(o, BV_, 8.4, U(-40), U(-230)); p.append(o)
    p.append(cq([(292, 250), (408, 243), (410, 268), (318, 274), (300, 268)], 10, 4.4, 1.2, B, r=2))   # dark gap floor between the two steel blocks
    PL = [(303, 203), (310, 202), (324, 222), (343, 214), (341, 191)]
    for s in (1, -1):
        p += [ln(RP(PL, Y), s, Y, B, .5), ln([(u, v + 1.4) for u, v in RP(PL, Y)], s, Y, E, .24)] + scr(330, 204, Y, s, 2.2) + scr(364, 201, Y, s, 3.0)
        p += pock(o, [(401, 221), (408, 220), (408, 241), (401, 242)], Y, 1.6, s, B)
        p += [ln(RP([(313, 257), (407, 249)], Y), s, Y - .5, E, .3)]
    # lower steel block + bayonet-style front lug, seam, slot
    LB = [(306, 278), (318, 274), (414, 267), (417, 310), (396, 334), (371, 349), (340, 360), (322, 390), (300, 395), (288, 384), (302, 330)]; q = cq(LB, Y, Y, 3.4, ST, r=2); p.append(q)
    for s in (1, -1):
        p += pock(q, [(308, 316), (342, 313), (347, 317), (346, 324), (341, 327), (308, 330)], Y, 1.5, s, M['ol3']) + scr(399, 285, Y, s, 3.0)
        p += [ln(RP([(318, 275), (320, 314)], Y), s, Y, B, .45), ln(RP([(320, 329), (317, 352), (313, 392)], Y), s, Y, B, .45), ln(RP([(320, 275.5), (412, 268.5)], Y), s, Y - .4, E, .34)]
    f = RP([(264, 299), (300, 296), (302, 380), (287, 381), (270, 345)], 7); p.append(cast(f, 8, 2, D, r=3))
    for z0 in (306, 320, 336, 352): p.append(bx(*sorted((R_(268, z0, 7)[0], R_(292, z0, 7)[0])), -9, 9, R_(280, z0, 7)[1], R_(280, z0 + 7, 7)[1], N2, .8))
    p.append(cq([(252, 303), (268, 302), (268, 326), (253, 320)], 5, 4.5, 1, D, r=2))
    # sling loop: stud + bent wire
    p.append(cq([(253, 352), (270, 348), (278, 356), (276, 370), (256, 372)], 3, 4, 1.2, N2, r=3)); p.append(strk([V3(u, v, 0) for u, v in cl(RP([(254, 358), (268, 352), (277, 368), (279, 386), (274, 398), (258, 394), (251, 384), (249, 368)], 0))], 1.7, D))
    return J('Barrel', [o for o in p if o])

def build_fsight():                                                        # flip-up front sight on its own lamp-style block
    ST, D, B, N2, N3, E = M['stl'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg']; Y = 10.5; p = []
    BL = RP([(279, 134), (290, 130), (334, 130), (338, 189), (284, 190)], Y); p.append(cast(BL, Y, 2.2, ST, r=2)); xf = max(a for a, _ in BL) if BL[0][0] > BL[2][0] else min(a for a, _ in BL); zc = (zat(279, 160, Y)); X0 = xat(279, 160, Y)
    p += [cast([(U(X0 + 1.6), Vz(zc + 8.6)), (U(X0 - 3), Vz(zc + 8.6)), (U(X0 - 3), Vz(zc - 8.6)), (U(X0 + 1.6), Vz(zc - 8.6))], 8.8, 1.4, D, r=1)]
    for r0, r1, m, e in ((6.4, 4.6, N2, 2.6), (3.4, 2.2, N3, 2.4)): p.append(xtube('ln', [(U(X0 + e), r1), (U(X0 + e), r0), (U(X0), r0), (U(X0), r1), (U(X0 + e), r1)], 0, Vz(zc), m, 32))
    p.append(xtube('lb', [(U(X0 + 1.9), 0), (U(X0 + 1.9), 6.2), (U(X0), 6.2), (U(X0), 0)], 0, Vz(zc), B, 28))
    EAR = [(297, 172), (293, 142), (293, 124), (302, 108), (320, 107.5), (332, 122), (334, 182), (326, 187), (299, 186)]
    for s in (1, -1): p += [cast(RP(EAR, Y + 1.4), 1.6, .7, N2, r=3, y=s * (Y + .2)), ln(RP(EAR[1:6], Y + 1.8), s, Y + 1.8, E, .3)] + scr(326, 175, Y + 1.8, s, 2.4)
    PO = RP([(300, 132), (303, 114), (308, 112), (313, 114), (316, 132)], 0); p += [cast(PO, 1.5, .4, D, r=1), cq([(296, 134), (298, 124), (322, 123), (326, 134)], 0, 7.5, 1.2, D, r=1)]
    return J('FrontSight', [o for o in p if o])

def build_shroud():
    G_, G2, D, B, E, N3 = M['grn'], M['grn2'], M['dk'], M['blk'], M['edg'], M['gy3']; Y = 17.0; p = []
    OL = [(409, 168), (526, 160), (550, 137), (700, 128.5), (985, 112), (996, 148), (991, 205), (926, 207), (951, 176), (948, 158), (902, 127.5), (722, 139), (707, 150), (672, 199), (660, 201), (616, 247), (424, 263), (415, 262), (416, 200)]
    WA = [(602, 143), (652, 139.5), (657, 148), (629, 175), (579, 178.5), (573, 171)]; WB = [(558, 213), (631, 206), (632, 213), (612, 232), (577, 238), (558, 220)]
    PC = [(425, 176), (519, 168), (528, 173), (514, 185), (432, 192)]; PD = [(446, 226), (521, 218), (543, 238), (540, 242), (464, 250)]
    for s in (1, -1):
        o = cq(OL, Y, 3.6, 2.8, G_, r=2, y=s * (Y - 3.6)); p.append(o)
        for W_ in (WA, WB): pcut(o, ro(RP(W_, Y), 3, 2), *yb(s, 7, 24)); p.append(rim(ro(RP(W_, Y), 3, 2), s, Y - .2, .4))
        p += pock(o, PC, Y, 2.2, s, G2) + pock(o, PD, Y, 2.2, s, G2) + scr(437, 251, Y, s, 2.4)
        # raised cross-bracing facets over the plate (the folded look of the photo)
        for P_ in ([(521, 191), (581, 136.5), (600, 136), (533, 200)], [(632, 194), (686, 137), (702, 136), (640, 195)], [(424, 199), (520, 191), (533, 200), (640, 193), (634, 200), (533, 209), (424, 216)], [(521, 208), (533, 209), (571, 247), (560, 248)]):
            p.append(cast(RP(P_, Y), 2.0, 1.4, G_, r=1, y=s * (Y - .2)))
        for P_ in ([(521, 190), (581, 136)], [(533, 200), (632, 193), (686, 137)], [(424, 215), (522, 207.5), (571, 246)]): p.append(ln(RP(P_, Y), s, Y + 1.0, E, .22))
        p += [ln(RP([(951, 151), (992, 147.5)], Y), s, Y, E, .4), ln(RP([(951, 153), (992, 149.5)], Y), s, Y, B, .4)]
        for k in range(3): x = 955 + 11 * k; p.append(cast(ro(RP([(x, 142), (x + 6, 126 - k), (x + 9, 126 - k), (x + 3, 143)], Y), 2, 2), .9, .4, N3, r=1, y=s * (Y + .1)))
        p += pock(o, [(953, 183), (982, 180), (979, 194), (947, 197)], Y, 1.2, s, G2)
    p.append(cq([(414, 176), (460, 128), (720, 132), (700, 200), (612, 246), (418, 262)], 9, 4.3, 1, B, r=2)); p.append(cq([(710, 168), (724, 134), (905, 124), (945, 150), (940, 160), (900, 147), (790, 148), (722, 160)], 12, 13.2, 1.5, B, r=1))
    # roof bridging both plates under the rail + solid front frame
    p.append(cq([(552, 138), (985, 113), (990, 124), (900, 128), (724, 137), (560, 146)], 14.6, 14.6, 2.4, G_, r=2)); p.append(cq([(409, 168), (424, 167), (426, 262), (415, 263)], 14.6, 14.8, 1.5, D, r=1))
    p.append(cq([(984, 114), (1014, 125), (1012, 131), (985, 150)], 14.6, 14.8, 3, G_, r=2))
    return J('Shroud', [o for o in p if o])

def build_rail():
    D, B, N2, E = M['dk'], M['blk'], M['gy2'], M['edg']; p = []; Y = 9.5
    p += [cq([(452, 122), (957, 100), (958, 107), (456, 127.5)], Y, Y, 1.4, D, r=1), cq([(456, 127), (957, 107), (957, 112), (550, 137), (462, 140)], 6.5, 6.5, 1, D, r=1)]
    x0, x1 = xat(430, 116, Y), xat(960, 91, Y); zt = zat(500, 114, Y); zb = zat(500, 121, Y); n = 13; P_ = (x0 - x1) / n
    for k in range(n):
        a = x0 - P_ * k; zt += .14; p.append(cast(mm([(a, zb), (a - 1.6, zt), (a - P_ * .56, zt), (a - P_ * .72, zb), (a - P_ * .72, zb - 3), (a, zb - 3)]), 10.6, 1.6, D, r=.6))
        for s in (1, -1): p.append(ln(mm([(a - 2.4, zt - .5), (a - P_ * .54, zt - .5)]), s, 9.3, E, .24))
    return J('Rail', [o for o in p if o])

def ring_teeth(xc, w, r, n, zc, m, e):
    q = [xtube('gr', [(U(xc + w / 2), 0), (U(xc + w / 2), r - 2.4), (U(xc - w / 2), r - 2.4), (U(xc - w / 2), 0)], 0, Vz(zc), m, 44)]
    for k in range(n): o = gbox('t', -w / 2, w / 2, -.95, .95, r - 3, r); o.data.transform(Matrix.Translation((xc, 0, zc)) @ Matrix.Rotation(2 * math.pi * k / n, 4, 'X')); q.append(mat(bevel(o, .3, 1), e))
    return q
ZC_, XG1, XG2 = zat(735, 184), xat(728, 184), xat(782, 182)
RG = 16.0
def build_bolt():                                                         # gear nut: two toothed rings on a steel drum
    D, S, N2, N3, B = M['dk'], M['bst'], M['gy2'], M['gy3'], M['blk']; p = ring_teeth(XG1, 8, RG, 26, ZC_, D, N3) + ring_teeth(XG2, 7.5, RG, 26, ZC_, D, N3)
    p.append(xtube('dr', [(U(XG1 - 3), 0), (U(XG1 - 3), 12.2), (U(XG1 - 5.5), 12.8), (U(XG2 + 5), 12.8), (U(XG2 + 3), 12.0), (U(XG2 + 3), 0)], 0, Vz(ZC_), S, 40)); p.append(xtube('dn', [(U(XG1 + 16), 0), (U(XG1 + 16), 8.8), (U(XG1 + 3), 11), (U(XG1 + 3), 0)], 0, Vz(ZC_), S, 36)); p.append(xtube('dq', [(U(XG2 - 3), 0), (U(XG2 - 3), 11.4), (U(XG2 - 10), 10.4), (U(XG2 - 10), 0)], 0, Vz(ZC_), S, 36))
    for s in (1, -1): xm = (XG1 + XG2) / 2; p += [yc(U(xm), Vz(ZC_ - 2), 3.0, s, 10, 13.2, N2, 18), yc(U(xm), Vz(ZC_ - 2), 1.4, s, 12, 13.5, B, 12)]
    return J('Bolt', [o for o in p if o])
def build_spring():
    R_d, D = M['red'], M['dk']; p = []; xa, xb = XG2 - 9, xat(935, 172); L_ = xa - xb; T_ = 7.2; r = 13.0
    p.append(strk([V3(U(xa - L_ * i / 260), Vz(ZC_ + r * math.cos(2 * math.pi * T_ * i / 260)), r * math.sin(2 * math.pi * T_ * i / 260)) for i in range(261)], 2.15, R_d))
    p += [xtube('rd', [(U(xa), 0), (U(xa), 8.6), (U(xb - 8), 8.6), (U(xb - 8), 0)], 0, Vz(ZC_), D, 28), xtube('re', [(U(xb + 1), 0), (U(xb + 1), 14.2), (U(xb - 9), 14.2), (U(xb - 9), 0)], 0, Vz(ZC_), D, 36)]
    return J('Spring', [o for o in p if o])

def build_receiver():
    O_, O2, D, B, N2, N3, E, W = M['ol'], M['ol3'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg'], M['wh']; Y = 15.5; p = []
    RB = [(415, 268), (616, 249), (662, 202), (699, 200), (711, 231), (925, 205), (991, 203), (988, 251), (938, 254), (886, 262), (868, 276), (858, 300), (790, 303), (722, 303), (540, 325), (424, 338), (398, 335), (417, 310)]
    o = cR(RB, Y, Y, 4.2, O_, r=3); p.append(o)
    for s in (1, -1):
        p += pock(o, [(446, 262), (558, 251), (560, 282), (552, 296), (460, 308), (449, 300)], Y, 1.1, s, O2) + scr(460, 290, Y - .4, s, 3.4) + scr(535, 281, Y - .4, s, 3.4)
        p += pock(o, ro([(694, 243), (762, 236), (763, 268), (694, 276)], 3, 2), Y, 1.0, s, O2) + [tfit('SN: OX-987664', (697, 258), (756, 251), Y - .8, s, W, 8)]
        p += [ln(RP([(713, 231.5), (924, 206)], Y), s, Y - .6, E, .4), ln(RP([(616, 250), (662, 203), (697, 201), (710, 229)], Y), s, Y - .5, E, .34), ln(RP([(634, 250), (640, 282)], Y), s, Y, B, .28)]
        # selector: sunk diagonal track + ribbed lever, long thumb groove
        TK = [(778, 304), (775, 310), (783, 313), (790, 308), (812, 262), (880, 252), (886, 243), (874, 238), (816, 246), (804, 254)]; sidecut(o, ro(RP(TK, Y), 3, 2), Y - 1.4, s); p += [plt(ro(RP(TK, Y), 3, 2), s, Y - 1.5, O2, .2), rim(ro(RP(TK, Y), 3, 2), s, Y, .3)]
        p.append(cast(ro(RP([(784, 288), (801, 258), (811, 260), (810, 268), (795, 294), (786, 296)], Y), 3, 2), 1.7, .6, N2, r=1, y=s * (Y - .1)))
        for k in range(8): a = k / 7; p.append(ln([R_(789 + 13 * a, 286 - 22 * a, Y + 1.6), R_(796 + 13 * a, 288.5 - 22 * a, Y + 1.6)], s, Y + 1.6, B, .32))
        # bolt catch behind the window, sunk rail
        p += pock(o, [(930, 213), (985, 206), (983, 231), (934, 238)], Y, 1.3, s, O2) + [cq([(938, 214), (962, 211), (962, 229), (938, 232)], Y, 1.8, .5, N2, r=1, y=s * Y), cq([(970, 210), (978, 209), (978, 217), (970, 218)], Y, 1.5, .4, N3, r=1, y=s * Y)]
        for k in range(4): p.append(ln([R_(951 + 3 * k, 212.5, Y + 1.8), R_(951 + 3 * k, 230, Y + 1.8)], s, Y + 1.8, N3, .28))
        p.append(ln(RP([(712, 232.5), (712, 226), (700, 202)], Y), s, Y - .4, E, .3))
    # rear block
    Y2 = 17.0; p.append(cq([(943, 254), (1000, 247), (1000, 276), (987, 278), (946, 272)], Y2, Y2 - .6, 3.4, O_, r=2)); RR = [(987, 148), (1012, 130), (1030, 131), (1043, 145), (1051, 168), (1050, 262), (1044, 271), (984, 278)]; q = cR(RR, Y2, Y2, 4.6, O_, r=3); p.append(q)
    for s in (1, -1):
        SH_ = [(1006, 206), (1029, 204), (1028, 238), (1016.5, 249), (1005, 240)]; p += [ln(cl(RP(SH_, Y2)), s, Y2, W, .42), tfit('07', (1009, 222), (1025, 220), Y2, s, W, 13), plt(RP([(1006, 206), (1029, 204), (1029, 210), (1006, 212)], Y2), s, Y2 + .02, W, .12)]
        for k in range(2): p.append(ln(RP([(1007, 230 + 4 * k), (1016.5, 239 + 4 * k), (1027, 228 + 4 * k)], Y2), s, Y2, W, .3))
        p += [ln(RP([(1024, 139), (1032, 152), (1033, 172), (1041, 174)], Y2 - 2), s, Y2 - 1.6, B, .4), ln(RP([(988, 250), (996, 268)], Y2), s, Y2, E, .35), ln(RP([(991, 204), (988, 250)], Y2), s, Y2, B, .45)]
    # trigger guard
    go = [(576, 326), (586, 345), (606, 380), (632, 399), (650, 401), (700, 399), (722, 390), (742, 378), (742, 330), (716, 304), (600, 316)]; gi = [(625, 325), (616, 340), (614, 352), (618, 370), (632, 386), (645, 388), (695, 386), (712, 372), (720, 345), (712, 318), (690, 310), (672, 309), (640, 315)]
    g = cq(go, 5.6, 5.6, 2, O_, r=6); pcut(g, ro(RP(gi, 7), 6, 3)); p.append(g)
    return J('Receiver', [o for o in p if o])

def build_grip():                                                         # pistol grip = magazine well
    O_, O2, D, B, N2, N3, E, W, AM = M['ol'], M['ol3'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg'], M['wh'], M['amb']; Y = 15.65; p = []
    GR = [(742, 302), (774, 318), (794, 314), (818, 270), (862, 262), (858, 296), (856, 326), (861, 380), (865, 440), (864, 477), (871, 481), (870, 494), (846, 505), (790, 519), (762, 523), (748, 514), (753, 490), (760, 455), (760, 392), (748, 372)]
    o = cR(GR, Y, Y, 4.2, O_, r=5); cut(o, gbox('mw', xat(847, 500, 10) - 1, xat(774, 510, 10) + 1, -10.4, 10.4, zat(800, 540, 10), zat(800, 440, 10))); p.append(o)
    p.append(cq([(728, 292), (806, 286), (806, 340), (728, 336)], 10, 10.6, 3, O_, r=2))
    for s in (1, -1):
        PN = [(795, 392), (800, 384), (842, 379), (854, 388), (857, 486), (796, 499)]; p += [ln(cl(RP(PN, Y)), s, Y, B, .4), ln(RP([(801, 385), (842, 380.5), (853, 389)], Y), s, Y, E, .3)]
        p += pock(o, [(799, 442), (834, 436), (835, 458), (799, 465)], Y, 1.2, s, B) + [tfit('29', (809, 452.5), (824, 449.5), Y - 1.0, s, AM, 15), tfit('SN: OX-S87664', (798, 472), (850, 463), Y, s, W, 8)] + scr(847, 443, Y, s, 3.0)
        q = R_(757, 365, Y); p += [yc(q[0], q[1], 7.6, s, Y - 3, Y - .3, D, 30), yc(q[0], q[1], 5.4, s, Y - 1, Y + 1.4, N2, 28), yc(q[0], q[1], 4.6, s, Y, Y + 1.7, D, 28)]
        # emblem: winged spike in a broken gear + wordmark
        c = R_(824, 307, Y); K = lambda P_: plt([(c[0] - a / MMPX, c[1] - z / MMPX) for a, z in P_], s, Y, W, .14); n = 40
        for i in range(n):
            a, e = 2 * math.pi * i / n + .02, 2 * math.pi * (i + 1) / n; md = (a + e) / 2
            if abs(math.sin(md)) > .82: continue
            r_ = 11.4 if (md * 8 / (2 * math.pi)) % 1 < .5 else 9.4; p.append(K([(6.6 * math.cos(a), 6.6 * math.sin(a)), (r_ * math.cos(a), r_ * math.sin(a)), (r_ * math.cos(e), r_ * math.sin(e)), (6.6 * math.cos(e), 6.6 * math.sin(e))]))
        for q_ in (1, -1): p += [K([(.5 * q_, 17), (3 * q_, 5), (4.6 * q_, 0), (2.6 * q_, -5), (2.4 * q_, 0), (.5 * q_, 4)]), K([(.0, -5), (3 * q_, -6), (2.2 * q_, -12), (0, -13)]), K([(4 * q_, -8), (10 * q_, -6), (9 * q_, -9), (4 * q_, -11)])]
        p += [tfit('OMNIS', (806, 344), (843, 339), Y, s, W, 14), tfit('FOUNDRY', (806, 356), (843, 350.5), Y, s, W, 10)]
        for k in range(5): p.append(ln([R_(843, 402 + 9 * k, Y), R_(850, 399 + 9 * k, Y)], s, Y, B, .3))
        p.append(ln(RP([(832, 495), (856, 488)], Y), s, Y - .2, E, .4))
    return J('Grip', [o for o in p if o])
def build_mag():
    K, D, B, N2, E = M['mag'], M['dk'], M['blk'], M['gy2'], M['edg']; Y = 11.4; p = []
    MG = [(772, 440), (848, 430), (847, 671), (771, 690)]; o = cR(MG, Y, Y, 2.5, K, r=2); p.append(o)
    for s in (1, -1):
        for x0, x1 in ((781, 786), (838, 841)): P_ = RP([(x0, 530), (x1, 529), (x1, 672), (x0, 673)], Y); sidecut(o, P_, Y - 1.8, s); p.append(ln([P_[1], P_[2]], s, Y, E, .24))
        for P_ in ([(790, 641), (811, 634), (811, 668)], [(822, 632), (842, 625), (842, 656)]): p += pock(o, P_, Y, 4.6, s, B)
        p.append(ln(RP([(789, 516), (789, 684)], Y), s, Y, B, .35))
    BP = [(764, 688), (843, 675), (845, 683), (836, 688), (802, 698), (787, 717), (762, 726), (760, 700)]; b = cq(BP, 9.4, 9.4, 1.8, D, r=2); pcut(b, ro(RP([(772, 703), (794, 700), (783, 712), (768, 716)], 9.4), 2, 2)); p.append(b)
    for s in (1, -1): p += [ln(RP([(788, 697), (842, 680)], 9.4), s, 9.4, E, .4)]
    return J('Magazine', [o for o in p if o])
def build_fgrip():
    T, T2, D, B, E, W = M['tan'], M['tan2'], M['dk'], M['blk'], M['edg'], M['wh']; Y = 11.2; p = []
    F = [(381, 353), (538, 336), (537, 345), (515, 363), (521, 382), (562, 432), (586, 478), (600, 511), (574, 525), (509, 578), (495, 575), (490, 547), (474, 522), (428, 420), (405, 386), (384, 378)]
    o = cR(F, Y, Y, 3.6, T, r=5); p += [o, cq([(398, 336), (539, 323), (538, 336), (381, 353)], Y, Y + .3, 1.6, D, r=2)]
    PN = [(446, 400), (500, 387), (508, 390), (560, 462), (572, 488), (566, 497), (520, 530), (508, 538), (494, 528)]; P2 = [(454, 411), (500, 402), (549, 467), (537, 480), (536, 501), (512, 526), (498, 520)]
    for s in (1, -1):
        p += [ln(cl(RP(PN, Y)), s, Y, B, .5), cast(RP(P2, Y), 1.3, .8, T2, r=3, y=s * (Y - .5)), ln(cl(RP(P2, Y)), s, Y, B, .4), ln(RP([(448, 399), (500, 386), (508, 389)], Y), s, Y, E, .3), ln(RP([(578, 482), (565, 504), (562, 518)], Y), s, Y, B, .4), ln(RP([(506, 556), (512, 558), (584, 506)], Y), s, Y, B, .4)]
        SH_ = [(500, 458), (531, 453), (531, 487), (516, 502), (501, 491)]; p += [ln(cl(RP(SH_, Y)), s, Y + .8, W, .45), tfit('07', (505, 474), (526, 471), Y + .7, s, W, 15), plt(RP([(500, 458), (531, 453), (531, 459), (500, 464)], Y), s, Y + .75, W, .14)]
        for k in range(2): p.append(ln(RP([(503, 482 + 5 * k), (516, 493 + 5 * k), (530, 478 + 5 * k)], Y), s, Y + .8, W, .3))
        p += scr(553, 487, Y, s, 3.6) + pock(o, [(530, 412), (535, 411), (553, 438), (549, 442)], Y, 1.6, s, B) + pock(o, [(457, 351), (480, 349), (479, 365), (458, 368)], Y, 1.5, s, D)
    return J('Foregrip', [o for o in p if o])

def build_optic():
    O_, D, B, N2, N3, E, W = M['grn'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg'], M['wh']; Y = 15.0; p = []
    H = [(772, 119), (771, 85), (777, 62), (778, 50), (784, 24), (790, 20), (838, 20), (846, 27), (847, 46), (851, 54), (859, 60), (862, 74), (861, 112)]; h = cq(H, Y, Y, 5.2, O_, r=3)
    a, b = RP([(786, 28), (846, 66)], 0); zt, zb = zat(800, 26, Y) - 1.0, zat(800, 72, Y); xf, xr = xat(774, 70, 9) - 1, xat(862, 70, 9); cut(h, gbox('ow', xr - 4, xf + 4, -11.2, 11.2, zb, zt - 2.2)); p.append(h)
    # hood lip in front, glass, reticle dot
    lipo = [(xf + 3.4, zt + 1), (xf - 3, zt + 1.4), (xf - 3, zb - 2), (xf + 6, zb - 2)]
    lipw = lipo[:1] + [(xf - 14, zt + 1.4), (xf - 14, zb - 2)] + lipo[3:]
    for q in (1, -1): p.append(cast(mm(lipw), 1.5, .9, O_, r=2, y=q * 12.6))                # hood lip as real walls, roof and sill, so the window stays open
    p += [cast(mm([(xf + 3.6, zt + 1.2), (xf - 3, zt + 1.6), (xf - 3, zt - 1.8), (xf + 4, zt - 1.8)]), 13.6, 1.4, O_, r=1), cast(mm([(xf + 5.6, zb + .8), (xf - 3, zb + .8), (xf - 3, zb - 2.4), (xf + 6, zb - 2.4)]), 13.6, 1.2, D, r=1)]
    for x in (xf - 4, xr + 14): p.append(bx(U(x + .5), U(x - .5), -11.4, 11.4, Vz(zt - 2), Vz(zb - .5), M['gls'], 0))
    # battery tube across the front + base clamp, buttons, marks
    zc = zat(750, 92, 8); xc = xat(750, 92, 8); r = 8.6; t = xtube('bt', [(0, 0), (0, r - 1), (1.6, r), (52, r), (54, r - 1), (54, 0)], 0, 0, D, 36)
    xs = [q.co.x for q in t.data.vertices]; cx = (min(xs) + max(xs)) / 2; zz = [q.co.z for q in t.data.vertices]; cz = (min(zz) + max(zz)) / 2; k = 31.0 / max(1e-6, max(xs) - min(xs))
    for q in t.data.vertices: x, y, z = q.co; q.co = (xc + y, (x - cx) * k, zc + z - cz)
    t.data.update(); bmN = bmesh.new(); bmN.from_mesh(t.data); bmesh.ops.recalc_face_normals(bmN, faces=bmN.faces); bmN.to_mesh(t.data); bmN.free(); p.append(t)
    for s in (1, -1): p += [yc(U(xc), Vz(zc), 7.4, s, 15, 16.2, O_, 32), yc(U(xc), Vz(zc), 2.6, s, 15.8, 16.6, D, 6)]
    p.append(cq([(735, 104), (772, 100), (772, 118), (742, 116)], 11, 11, 1.6, D, r=2))
    for s in (1, -1):
        p += [ln(RP([(772, 104), (860, 101)], Y), s, Y - .2, B, .5), ln(RP([(780, 63), (857, 60)], Y), s, Y - .4, E, .34)] + scr(782, 112, Y - .3, s, 2.6) + scr(840, 109, Y - .3, s, 2.6)
        p += [cq([(794, 98), (812, 97), (813, 117), (794, 118)], Y, 1.8, .7, D, r=1.5, y=s * (Y - .2)), ln(RP([(799, 111), (809, 110.4)], Y + 1.6), s, Y + 1.6, N3, .3)]
        p += pock(h, [(828, 74), (856, 72), (857, 88), (828, 91)], Y, 1.3, s, B) + [cq([(x, 77), (x + 10, 76), (x + 10, 87), (x, 88)], Y, 1.2, .4, N2, r=1, y=s * (Y - .5)) for x in (831, 844)]
        p += [ln(RP([(790, 85), (814, 84)], Y), s, Y, W, .22), ln(RP([(792, 87), (812, 86)], Y), s, Y, W, .2)] + [ln(cl(ro(RP([(a_, b_), (a_ + 5, b_ - .3), (a_ + 5, b_ + 7), (a_, b_ + 7.4)], Y), 2, 2)), s, Y, W, .22) for a_, b_ in ((776, 95), (818, 89))]
    p.append(cast(mm([(xf - 1, zat(800, 114, 10)), (xr + 1, zat(800, 114, 10)), (xr + 1, zat(800, 121, 10)), (xf - 1, zat(800, 121, 10))]), 11.4, 1.4, D, r=1))
    return J('Optic', [o for o in p if o]), (xf, xr, (zt + zb) / 2)
OPT_Z = None

def build_stock():
    O_, O2, D, B, N2, N3, E = M['grn'], M['ol3'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg']; p = []; Y = 12.6
    p += [cq([(1040, 233), (1190, 214), (1190, 238), (1040, 257)], 7, 7, 3.0, D, r=1), cq([(1040, 218), (1110, 210), (1110, 217), (1040, 226)], 4.5, 4.5, 1, D, r=1)]
    for s in (1, -1): p.append(ln(RP([(1054, 232.6), (1116, 224.6)], 7), s, 5.2, E, .22))
    CK = [(1108, 180), (1122, 175), (1222, 164), (1262, 166), (1269, 170), (1271, 205), (1267, 243), (1198, 241), (1180, 206), (1122, 211)]
    LG = [(1176, 248), (1196, 234), (1269, 226), (1268, 252), (1258, 340), (1250, 362), (1236, 371), (1216, 369), (1203, 340), (1208, 316), (1214, 300), (1208, 288), (1178, 260)]
    o = cR(CK, Y, Y, 2.6, O_, r=4); lg = cq(LG, Y, Y - .3, 3.0, O_, r=3); p += [o, lg]
    pcut(lg, ro(RP([(1201, 250), (1228, 245), (1230, 249), (1214, 270), (1209, 270), (1200, 259)], Y), 3, 2))
    pcut(o, ro(RP([(1201, 250), (1228, 245), (1230, 249), (1214, 270), (1209, 270), (1200, 259)], Y), 3, 2)); pcut(lg, ro(RP([(1216, 315), (1219, 311), (1223, 313), (1230, 356), (1227, 361), (1222, 358)], Y), 3, 2))
    # sleeve on the tube with its release lever
    SL = [(1106, 212), (1128, 209), (1178, 203), (1194, 236), (1178, 246), (1172, 257), (1138, 263), (1108, 258), (1103, 250)]; q = cq(SL, Y - 1.5, Y - 1.5, 2.6, O_, r=3); p.append(q)
    for s in (1, -1):
        p += [ln(RP([(1122, 210), (1180, 204), (1194, 236)], Y), s, Y - 1.6, B, .7), ln(RP([(1130, 220), (1152, 217)], Y - 1.5), s, Y - 1.5, E, .3), ln(RP([(1154, 214), (1156, 248)], Y - 1.5), s, Y - 1.5, B, .6)]
        p += [cq([(1152, 213), (1164, 211), (1170, 214), (1185, 240), (1182, 246), (1177, 240), (1166, 220), (1160, 219)], Y, 1.9, .7, N3, r=1.5, y=s * (Y - .8)), cq([(1159, 222), (1168, 222), (1176, 238), (1174, 244), (1160, 248)], Y, 1.4, .5, O2, r=1, y=s * (Y - 1.2))]
        a = R_(1143, 230, Y - 1.5); p.append(yc(a[0], a[1], 1.7, s, Y - 3, Y - 1.3, B, 14))
        p += pock(o, [(1194, 214), (1227, 210), (1220, 226), (1199, 229)], Y, 1.4, s, O2)
        a = R_(1256, 216, Y); p += [yc(a[0], a[1], 6.6, s, Y - 1, Y + 1.0, O_, 30), yc(a[0], a[1], 5.0, s, Y, Y + 1.5, N2, 28), yc(a[0], a[1], 3.4, s, Y, Y + 1.8, B, 24)]
        CH = [(1240, 252), (1246, 244), (1258, 250), (1252, 330), (1244, 362), (1233, 366), (1236, 330)]; p += pock(lg, CH, Y - .3, 6.0, s, B)
        p += [cq([(1210, 288), (1229, 250), (1236, 252), (1239, 262), (1216, 298)], Y, 1.3, .6, O_, r=1.5, y=s * (Y - .4)), ln(RP([(1211, 287), (1230, 250)], Y), s, Y + .9, E, .4)]
        a = R_(1233, 258, Y); p.append(yc(a[0], a[1], 1.6, s, Y, Y + 1.0, B, 14)); p += [ln(RP([(1244, 166), (1246, 182), (1238, 200), (1233, 214), (1232, 230)], Y), s, Y - .8, B, .4)]
        p += [cq([(1164, 260), (1176, 257), (1213, 292), (1214, 302), (1206, 316), (1201, 304), (1192, 294), (1183, 282)], Y - 1, 1.4, .8, D, r=2, y=s * 6.0)]
    p.append(cq([(1168, 262), (1176, 258), (1210, 290), (1212, 303), (1206, 316), (1212, 362), (1203, 366), (1196, 350), (1190, 314), (1192, 302), (1182, 284)], Y - 3, 5.5, 2.0, O2, r=3))
    # ribbed rubber pad
    top = [(1262, 166), (1276, 168), (1284, 174), (1287, 186)]; rib = []
    for k in range(17): y0 = 196 + 9.2 * k; x = 1286.5 - 14 * ((y0 - 186) / 164); rib += [(x - 2.2, y0), (x + .6, y0 + 4.6)]
    P_ = top + rib + [(1272, 352), (1259, 368), (1249, 371), (1258, 342), (1268, 252), (1271, 205)]; p.append(cast(RP(P_, Y - 3), Y - .3, 3.4, M['pad'], r=.8))
    for s in (1, -1): p.append(ln(RP([(1263, 168), (1271, 190), (1271, 205), (1268, 252), (1258, 341), (1250, 366)], Y), s, Y - .3, B, .5))
    return J('Stock', [o for o in p if o])

def _st(a, b, v): t = max(0.0, min(1.0, (v - a) / (b - a))); return t
def taper(o, kind):                                                        # upper / lower faces lean inwards; every detail on the skin moves with it
    X0_, Z0_ = X(PX0), Z(BV_)
    for v in o.data.vertices:
        x, z = v.co.x - X0_, v.co.z - Z0_; f = 1.0
        if kind == 'body': f = 1 - .30 * _st(12, 46, z); f *= 1 - .30 * _st(-24, -44, z) * _st(-395, -412, x)
        elif kind == 'grip': f = 1 - .25 * _st(-48, -140, z)
        elif kind == 'mag': f = 1 - .10 * _st(-120, -150, z) - .14 * _st(-150, -250, z)
        elif kind == 'stock': f = (1 - .36 * _st(-26, 2, z) * _st(-470, -490, x)) * (1 - .34 * _st(-48, -128, z))
        elif kind == 'optic': f = 1 - .34 * _st(56, 80, z)
        elif kind == 'fg': f = 1 - .20 * _st(-62, -150, z)
        elif kind == 'front': f = 1 - .26 * _st(24, 44, z); f *= 1 - .28 * _st(-20, -46, z)
        v.co.y *= f
    o.data.update()
def build_all():
    global OPT_Z
    materials()
    W_ = lambda n, a, b, sd, **k: wornH('shp_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#a9a69c', edge=1.1, scratch=.3, dirt=.45, patch=.3, pits=.0, rust=.0), **k}, seed=sd)
    M['ol'] = W_('ol', '#5e5a44', '#4f4c39', 76301, metal=.25, rough=.52, wear='#b9b59f', edge=1.3, dirt=.7, patch=.3); M['ol3'] = W_('ol3', '#524f3c', '#454232', 76302, metal=.2, rough=.56, wear='#8f8b76', edge=.8, dirt=.8)
    M['grn'] = W_('grn', '#7b796a', '#6d6b5c', 76303, metal=.4, rough=.44, wear='#c0bcaa', edge=1.4, dirt=.5); M['grn2'] = W_('grn2', '#666351', '#5a5746', 76304, metal=.35, rough=.5, wear='#a19d8b', edge=.8, dirt=.6)
    M['stl'] = W_('stl', '#b8b5ad', '#8b8881', 76305, metal=.95, rough=.27, wear='#d8d5cc', edge=1.5, scratch=1.0, dirt=.6, patch=.4); M['bst'] = W_('bst', '#6d6b68', '#565452', 76306, metal=.9, rough=.32, wear='#c4c1b8', edge=1.4, dirt=.6)
    M['dk'] = W_('dk', '#363532', '#2a2927', 76307, rough=.45, wear='#8a877f', edge=1.0); M['blk'] = W_('blk', '#121211', '#0d0d0c', 76308, metal=.3, rough=.6, wear='#3a3936', edge=.4); M['mag'] = W_('mag', '#45443f', '#3a3935', 76309, metal=.5, rough=.48, wear='#85827a', edge=.9)
    M['gy2'] = W_('gy2', '#57554f', '#474540', 76310, rough=.42); M['gy3'] = W_('gy3', '#8f8c84', '#7a776f', 76311, rough=.32, wear='#d6d3ca'); M['edg'] = W_('edg', '#8a8674', '#767262', 76312, metal=.4, rough=.45, edge=.3, scratch=.1)
    M['tan'] = W_('tan', '#8d765a', '#7a654c', 76313, metal=.05, rough=.6, wear='#b7a387', edge=1.0, dirt=.9, patch=.3); M['tan2'] = W_('tan2', '#836c52', '#735e47', 76314, metal=.05, rough=.62, wear='#a08c70', edge=.7, dirt=.9)
    M['red'] = W_('red', '#7e2f2a', '#652722', 76315, metal=.5, rough=.36, wear='#d08a80', edge=.8, dirt=.6); M['pad'] = W_('pad', '#4a4943', '#3e3d38', 76316, metal=0, rough=.7, wear='#75736a', edge=.7)
    M['wh'] = W_('wh', '#d2d0c6', '#c0beb3', 76317, metal=0, rough=.55, wear='#8a897f', edge=.3, scratch=.5, dirt=.3, patch=.15); M['amb'] = W_('amb', '#ffb347', '#ffa62e', 76318, metal=0, rough=.4, edge=0, scratch=0, dirt=0, patch=0); M['gls'] = W_('gls', '#20343a', '#182a30', 76319, metal=.2, rough=.08, edge=0, scratch=0, dirt=0, patch=0)
    O = {}
    for n, f in (('Barrel', build_barrel), ('FrontSight', build_fsight), ('Shroud', build_shroud), ('Rail', build_rail), ('Bolt', build_bolt), ('Spring', build_spring), ('Receiver', build_receiver), ('Grip', build_grip), ('Magazine', build_mag), ('Foregrip', build_fgrip), ('Stock', build_stock)): O[n] = f(); O[n].name = n
    O['Optic'], OPT_Z = build_optic(); O['Optic'].name = 'Optic'; print('OPTIC xf xr zmid', [round(v, 1) for v in OPT_Z])
    tg = ro(RP([(684, 306), (712, 304), (708, 335), (700, 362), (703, 376), (694, 381), (686, 374), (692, 355), (695, 338), (690, 318)], 0), 6, 3)
    O['Trigger'] = join('Trigger', [cast(tg, 3.4, 1.0, M['dk'], r=1.6)] + [ln(tg[6:16], s, 2.9, M['edg'], .28) for s in (1, -1)]); O['Trigger'].name = 'Trigger'
    for n, k in (('Shroud', 'body'), ('Receiver', 'body'), ('Grip', 'grip'), ('Magazine', 'mag'), ('Stock', 'stock'), ('Optic', 'optic'), ('Foregrip', 'fg'), ('Barrel', 'front')): taper(O[n], k)
    print('TAPER z range', [round(min(v.co.z for v in O['Magazine'].data.vertices) - Z(BV_)), round(max(v.co.z for v in O['Optic'].data.vertices) - Z(BV_))], 'x', round(min(v.co.x for v in O['Stock'].data.vertices) - X(PX0)))
    tri_report(O)
    return finish(O, 'Sharpshooter', {}, {'Magazine': P3(*R_(810, 510, 0)), 'Trigger': P3(*R_(700, 308, 0)), 'Bolt': P3(U((XG1 + XG2) / 2), Vz(ZC_))})
