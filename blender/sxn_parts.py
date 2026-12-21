# SIX-NINER parts (exec'd by build_sxn.py; game id vpr). Traced on Common Grade/Six-Niner.jpg through refcam/sxn_vp.py. Bore z = 0, muzzle x = 0, rear = -x, near flank = +y.
# Ref parts: 2-port octagon brake + collars, stepped worn barrel, knurled tension wheel; tan skeleton handguard (3 rhomb windows, claw relief, steel front cap) flowing into a
# slotted foregrip and a lower strut that joins the pistol grip; steel rail block with 2 knurled levers + 2 slotted screws; tan latch block; cyan ammo display; big steel tube with
# charging slot; prism/reflex optic with cyan glass; tan bullpup stock with stripes, mesh pad, truss butt pad, carabiner; long steel magazine. Moving: Magazine, Trigger, Bolt.
_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'refcam', 'sxn_vp.py'), encoding='utf8').read().split('if __name__')[0]); BV_ = PY0
for _k in ('photo_kit', 'cast_kit', 'mould_kit'): exec(open(os.path.join(_d, _k + '.py'), encoding='utf8').read())
def sm(P_, y, d=5): return ro(RP(P_, y), d, 3)
def ann(x0, x1, r0, r1, m, z=0.0, n=44, e=.8): return xtube('an', [(U(x0), r0), (U(x0), r1 - e), (U(x0 - e), r1), (U(x1 + e), r1), (U(x1), r1 - e), (U(x1), r0), (U(x0), r0)], 0, Vz(z), m, n)
def drum(x0, x1, r, m, z=0.0, n=44, e=.8): return xtube('dr', [(U(x0), 0), (U(x0), r - e), (U(x0 - e), r), (U(x1 + e), r), (U(x1), r - e), (U(x1), 0)], 0, Vz(z), m, n)
exec(open(os.path.join(_d, 'photo_kit.py'), encoding='utf8').read().split('def tfit')[1].join(['def tfat', '']).split('\ndef ')[0].replace('.95, .01', '.95, .03'))
def at3(x, y, z): return Vector((X(U(x)), y, Z(Vz(z))))
def snake(cx, cy, k, y, s, m, rot=0.0):                                    # viper head: brow, fang strokes, split lower jaw
    c = R_(cx, cy, y); o = []; ca, sa = math.cos(rot), math.sin(rot)
    for P_ in ([(0, 13), (6, 14), (10.5, 15.5), (7.5, 12), (5, 8), (4.8, 5.5), (6.3, 6), (8, 10), (11.3, 13), (14.6, 13), (12.6, 3), (11.4, 6), (8.4, 1), (6.5, -3), (5, -9), (4, -2), (3.4, 0), (0, 1)], [(13.2, 6), (12.6, 3), (10.5, -4), (7, -10.5), (6.4, -10), (9.4, -3.5), (11.6, 4)], [(5, -12), (3.6, -17), (1, -19.5), (0, -19.6), (0, -17), (1.6, -16.6), (3.2, -13.5), (4.0, -6), (4.8, -6)]):   # traced on the photo
        for q in (1, -1): Q = [(a * q * k, b * k) for a, b in P_]; o.append(plt([(c[0] - (a * ca - b * sa) / MMPX, c[1] - (a * sa + b * ca) / MMPX) for a, b in Q], s, y, m, .14))
    return o
def knurl_bar(p0, p1, y, r, m, m2, n=9):                                   # diamond-knurled bar between two photo points
    A, B = V3(*R_(*p0, y), y), V3(*R_(*p1, y), y); d = B - A; L_ = d.length; t = d.normalized(); e = Vector((0, 1, 0)); f = t.cross(e); o = [mat(tube_path('kc', [A, A + d * .5, B], r, m, 18), m)]
    for sg in (1, -1):
        for j in range(n):
            P_ = []
            for i in range(9): w = i / 8; a = 2 * math.pi * j / n + sg * w * L_ / r * .75; P_.append(A + d * (.05 + .9 * w) + (e * math.cos(a) + f * math.sin(a)) * (r + .15))
            o.append(mat(tube_path('kb', P_, .42, m2, 3), m2))
    return o
def flip(L):                                                               # mirror finished parts to the far flank
    for o in L:
        for v in o.data.vertices: v.co.y *= -1
        o.data.flip_normals()
    return L

def build_barrel():
    S, D, B, N2, N3, E = M['bst'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg']; p = []
    xb = [xat(a, 330, 0) for a in (205, 215, 245, 275, 372, 455)]; R0 = 17.8; x2 = xat(203, 315, 0)
    oc = [(R0 * math.cos(math.pi / 8 + k * math.pi / 4) / math.cos(math.pi / 8) * .97, R0 * math.sin(math.pi / 8 + k * math.pi / 4) / math.cos(math.pi / 8) * .97) for k in range(8)]
    V, F = [], []                                                          # octagon brake as one shell with a real bore and a chamfered crown
    ring = [(0, .80), (-4.5, 1.0), (x2 + 1.2, 1.0), (x2, .95)]
    for x, k in ring: V += [tuple(at3(x, a * k, b * k)) for a, b in oc]
    nb = len(V); br = 7.4
    for x in (x2, 0): V += [tuple(at3(x, br * math.cos(math.pi / 8 + k * math.pi / 4), br * math.sin(math.pi / 8 + k * math.pi / 4))) for k in range(8)]
    rows = [0, 8, 16, 24, nb, nb + 8, 0]
    for a, b in zip(rows, rows[1:]): F += [(a + i, a + (i + 1) % 8, b + (i + 1) % 8, b + i) for i in range(8)]
    me = bpy.data.meshes.new('bk'); me.from_pydata(V, [], F); b = bpy.data.objects.new('bk', me); bpy.context.collection.objects.link(b); bm_ = bmesh.new(); bm_.from_mesh(me); bmesh.ops.recalc_face_normals(bm_, faces=bm_.faces); bm_.to_mesh(me); bm_.free(); mat(b, D)
    pa, pb = (xat(84, 320, 15), xat(128, 320, 15)), (xat(157, 320, 15), xat(183, 320, 15))
    for x0, x1 in (pa, pb): pcut(b, mm([(x0, 12.6), (x1 + 6, 12.6), (x1 - 4, 5), (x1 - 4, -6), (x1 + 5, -12.6), (x0, -12.6)]))
    p.append(b)
    for x in (pa[1] - 5.5, pb[1] - 5.5): p.append(ann(x + 1.5, x - 3, 6.4, 15.2, S, e=.5))
    p += [drum(xb[0] + 1, xb[1] - 1, 16.2, B), drum(xb[1], xb[2], 19.2, S, e=1.8), drum(xb[2], xb[3], 15.6, N2, e=1.2), drum(xb[3], xb[4] - 2, 14.4, S), drum(xb[4], xb[5], 18.6, S, e=1.4), drum(xb[5], xb[5] - 6, 20.2, S, e=1.2), drum(xb[5] - 6, xat(640, 270, 0) - 14, 19.2, S)]
    for s in (1, -1): p += [cast(sm([(264, 305), (269, 313), (273, 318), (272, 330), (265, 330)], 14, 2), .7, .3, B, r=1, y=s * 15.2)]
    xw = xat(506, 255, 0); zc = 7.0; p += [drum(xw + 4.6, xw - 4.6, 23.6, D, zc, 64, 1.0)]
    for sg in (1, -1):
        for k_ in range(52):
            a0 = 2 * math.pi * k_ / 52; p.append(mat(tube_path('kw', [at3(xw - 4 + 4 * i, 23.65 * math.cos(a0 + sg * i * .12), zc + 23.65 * math.sin(a0 + sg * i * .12)) for i in range(3)], .42, N3, 3), N3))
    p += [drum(xw + 6.5, xw + 4.4, 20.8, D, zc), drum(xw - 4.4, xw - 6.5, 20.8, D, zc)]
    return J('Barrel', [o for o in p if o])

def xpr(P_, z0, h, x0, x1):                                                # prism along the bore from (y mm, z fraction) points
    n = len(P_); V = [tuple(at3(x, y, z0 + z * h)) for x in (x0, x1) for y, z in P_]; F = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    me = bpy.data.meshes.new('xp'); me.from_pydata(V, [], F); o = bpy.data.objects.new('xp', me); bpy.context.collection.objects.link(o); b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); return o
WS = [[(476, 332), (497, 322), (504, 324), (519, 344), (513, 357), (505, 363), (497, 358)], [(535, 326), (557, 316), (564, 319), (576, 339), (571, 353), (563, 357), (556, 353)], [(590, 321), (612, 311), (619, 314), (629, 333), (624, 347), (617, 352), (610, 348)]]
def build_handguard():
    T, T2, D, B, E = M['tan'], M['tan2'], M['dk'], M['blk'], M['edg']; Y = 21.5; p = []
    HG = [(364, 466), (383, 388), (443, 312), (462, 304), (612, 291), (627, 300), (706, 384), (704, 392), (686, 402), (674, 432), (560, 470), (537, 452), (500, 434), (455, 430), (420, 436)]
    o = cq(HG, Y, Y, 5.0, T, r=4)
    for W_ in WS: pcut(o, sm(W_, Y, 4))
    assert len(o.data.vertices) > 100, 'handguard body lost in a cut'
    p.append(o); p.append(cq([(466, 316), (632, 303), (648, 358), (480, 371)], 14, 14.5, 1, B, r=2))
    FE = [(xat(u, v, -(Y - 3)), zat(u, v, -(Y - 3))) for u, v in ((350, 343), (331, 365), (317, 445), (326, 477), (344, 490))]
    c = cast(mm(FE + [(x - d, z) for (x, z), d in zip(FE[::-1], (6, 15, 17, 16, 7))]), Y - .8, 2.6, D, r=3)
    zA, zB = Z(Vz(FE[2][1])), Z(Vz(FE[4][1]))
    for v in c.data.vertices:
        if v.co.z < zA: k = min(1, (zA - v.co.z) / (zA - zB)); v.co.y *= 1 - .30 * k
    zl, zh = FE[4][1], FE[0][1]; H_ = zh - zl; xf = FE[2][0]
    MO = [(0, .13), (7, .20), (13.2, .40), (13.2, .62), (9.5, .80), (10.5, 1.6)]; MO = MO + [(-a, b) for a, b in MO[:0:-1]]      # open-topped hexagonal mouth of the fork
    cut(c, xpr(MO, zl, H_, xf - 13, xf + 60)); p.append(c); cut(o, xpr([(a * 1.25, b if b > .15 else -.1) for a, b in MO], zl, H_, xf - 24, xf + 60)); assert len(o.data.vertices) > 100, 'handguard body lost'
    MI = [(a * .99, b if b < 1 else .97) for a, b in MO]; p.append(mat(xpr([(a * 1.2, b) for a, b in MI], zl, H_, xf - 23, xf - 11.6), B))
    CL = ([(391, 423), (426, 384), (451, 381), (428, 409), (404, 420)], [(396, 434), (424, 414), (432, 413), (440, 416), (406, 437), (398, 438)], [(428, 427), (470, 398), (520, 388), (498, 401), (436, 430)], [(425, 408), (458, 380), (478, 379), (440, 406)], [(455, 401), (478, 386), (490, 386), (466, 401)], [(480, 386), (502, 378), (520, 378), (536, 383), (640, 378), (560, 394), (500, 397), (474, 411), (468, 409)])
    CL = [[(max(u, 446 - (v - 314) * .438 - 14), v) for u, v in P_] for P_ in CL]
    for s in (1, -1):
        for W_ in WS: p.append(rim(sm(W_, Y, 4), s, Y - .1, .34))
        p += [ln(RP([(455, 316), (430, 359), (445, 367), (480, 377)], Y), s, Y - .3, E, .34), ln(RP([(462, 316), (620, 302)], Y), s, Y - .1, E, .3)]
        for P_ in CL: p += [cast(sm(P_, Y, 2), 1.5, .8, T, r=1, y=s * (Y - .5)), ln([(u, v + .7) for u, v in cl(sm(P_, Y, 2))], s, Y - .05, B, .42)]      # claw relief blades
        p.append(ln(RP([(506, 426), (552, 398), (562, 397), (640, 411), (668, 425)], Y - 1), s, Y - .6, B, .5))
    return J('Handguard', [o for o in p if o])
def build_foregrip():
    T, T2, D, B, E, N2 = M['tan'], M['tan2'], M['dk'], M['blk'], M['edg'], M['gy2']; p = []
    ST = [((528, 446), (670, 412), 17), ((546, 484), (677, 450), 16.5), ((562, 528), (692, 495), 15.5), ((580, 572), (708, 540), 15.2), ((597, 612), (724, 585), 15.5), ((612, 646), (740, 632), 16), ((620, 674), (752, 664), 16.5)]
    SL = [[(498, 456), (548, 472), (632, 498), (638, 503), (635, 509), (628, 508), (545, 486), (496, 469)], [(530, 536), (584, 551), (668, 574), (673, 580), (670, 586), (662, 586), (580, 566), (528, 550)], [(560, 610), (616, 626), (702, 648), (707, 653), (704, 659), (696, 659), (612, 640), (558, 624)]]
    S2 = [[(590, 539), (592, 533), (618, 516), (624, 516), (626, 521), (598, 541)], [(630, 617), (632, 611), (654, 594), (661, 593), (662, 599), (638, 619)]]
    o = gloft(ST, T)
    for W_ in SL + S2: pcut(o, sm(W_, 13, 3))                              # slots run round the front, dark core inside
    p += [o, gloft(ST, B, sc=.80)]
    ft = gloft([((617, 664), (746, 656), 16.8), ((616, 690), (749, 680), 17.2), ((604, 708), (746, 697), 17.2), ((593, 723), (738, 708), 17), ((595, 731), (734, 714), 15.5)], T, n=3); p.append(ft)
    Y = 15.0; p += [cq([(700, 690), (745, 662, 1), (806, 650, 1), (822, 642, 1), (868, 640), (873, 679), (742, 706), (706, 706)], Y, Y, 4.0, T, r=3), cq([(852, 646), (900, 612), (972, 545), (978, 590), (972, 604), (872, 680), (852, 678)], Y, Y + .4, 4.4, T, r=4)]      # strut + heel to the pistol grip
    for s in (1, -1):
        p += [lnS(o, [(672, 460), (662, 492), (668, 508), (706, 612), (712, 619), (727, 620)], 13, s, B, .5), lnS(ft, [(640, 674), (690, 669), (706, 675), (724, 690), (742, 698)], 16, s, B, .5), ln(RP([(770, 676), (840, 668)], Y), s, Y - .2, E, .4)]
        for x_, y_, r_ in ((666, 687, 3.2), (699, 694, 6.2)): q = R_(x_, y_, 16); p += [yc(q[0], q[1], r_, s, 12, 17.9, N2, 28), yc(q[0], q[1], r_ * .72, s, 14, 18.4, D, 24), yc(q[0], q[1], r_ * .34, s, 14, 18.8, B, 6)]
    return J('Foregrip', [o_ for o_ in p if o_])

def build_receiver():
    T, T2, D, B, E, N2, N3, S = M['tan'], M['tan2'], M['dk'], M['blk'], M['edg'], M['gy2'], M['gy3'], M['stl']; Y = 20.0; p = []
    RC = [(645, 330), (812, 268), (960, 250), (1000, 252), (1034, 249), (1060, 262), (1062, 300), (1030, 306), (1004, 340), (980, 356), (940, 352), (890, 358), (812, 384), (720, 396), (700, 384), (672, 350)]
    o = cq(RC, Y, Y, 5.2, T, r=4); p.append(o); p.append(cq([(655, 215), (812, 205), (815, 268), (815, 345), (700, 356), (652, 330)], 14, 14.5, 2.5, D, r=2))
    PN = [(812, 280), (842, 279), (965, 265), (975, 270), (976, 285), (972, 312), (962, 324), (850, 338), (812, 342)]; SC = [(838, 284), (962, 270), (967, 275), (962, 310), (850, 323), (842, 316), (834, 306)]
    LB = [(711, 258), (812, 250), (814, 334), (770, 330), (716, 346), (706, 330)]
    for s in (1, -1):
        p += pock(o, PN, Y, 2.0, s, D); p += [plt(sm(SC, Y - 2, 3), s, Y - 1.9, M['scr'], .3), rim(sm(SC, Y - 2, 3), s, Y - 1.6, .3)]                      # sunk ammo panel + lit screen
        p += [tfat('32/96', (853, 299), (923, 292), Y - 1.5, s, M['cyn'], 25)] + snake(945, 289, .49, Y - 1.5, s, M['cyn']) + [plt(sm([(848, 326), (874, 323), (876, 330), (856, 333)], Y - 2, 2), s, Y - 1.8, M['cyn'], .3), ln(RP([(833, 309), (842, 312), (848, 324)], Y - 2), s, Y - 1.7, M['cyn'], .35)]
        p += [cast(sm([(819, 312), (832, 310), (834, 336), (820, 338)], Y - 1, 2), 2.2, .7, N2, r=1, y=s * (Y - 1.4)), ln(RP([(825, 314), (826, 333)], Y), s, Y + .8, B, .5)] + [yc(*R_(a, b, Y), 1.1, s, Y - 2.4, Y - 1.4, N3, 12) for a, b in ((933, 322), (957, 319))]
        p += [tfit('C-CAL 9mm AP', (862, 350), (938, 340), Y, s, M['ink'], 12), ln(RP([(720, 362), (812, 350)], Y), s, Y - .1, B, .5)]
        for x_, y_, r_ in ((1011, 269, 5.0), (1052, 279, 3.9)): q = R_(x_, y_, Y); p += [yc(q[0], q[1], r_, s, Y - 1, Y + .5, N2, 26), yc(q[0], q[1], r_ * .64, s, Y, Y + .9, D, 22), yc(q[0], q[1], r_ * .32, s, Y, Y + 1.2, B, 6)]
        # tan latch block with its stepped steel wedge
        p.append(cast(RP(LB, Y + 3), 3.4, 2.4, T, r=3, y=s * (Y + 1.6)))
        p += [cast(RP([(716, 264), (750, 259), (751, 272), (744, 282), (724, 284)], Y + 5), .8, .5, S, r=1, y=s * (Y + 5)), cast(RP([(724, 286), (744, 284), (762, 270), (782, 268), (784, 290), (748, 294), (740, 291), (724, 292)], Y + 5), .7, .4, D, r=1, y=s * (Y + 4.9)), ln(RP([(752, 278), (764, 271), (800, 267)], Y + 5), s, Y + 5.0, E, .34), ln(RP([(724, 292), (740, 291), (748, 295), (782, 291), (785, 284)], Y + 5), s, Y + 5.0, B, .34)]
        q = R_(729, 302, Y + 5); p.append(yc(q[0], q[1], 3.0, s, Y + 3, Y + 5.6, D, 16))
    return J('Receiver', [o for o in p if o])

TB = 18.0; TZ = zat(890, 214, 0); XBL = xat(826, 222, 15)
def build_tube():                                                         # upper steel tube with the charging slot, plus the rail under it
    S, D, B, N2, E = M['stl2'], M['dk'], M['blk'], M['gy2'], M['edg']; p = []; x0, x1 = xat(640, 220, 0), xat(1032, 190, 0)
    o = drum(x0, x1, TB, S, TZ, 48, 1.4); cut(o, gbox('sl', xat(952, 214, 15), xat(812, 224, 15) + 6, -30, 30, TZ - 2.6, TZ + 2.0)); p.append(o)
    p += [drum(x0 - 3, x1 + 3, 11, B, TZ, 24), ann(xat(978, 200, 0), xat(978, 200, 0) - 2, 10, TB + .35, D, TZ), cq([(790, 236), (1000, 218), (1006, 236), (800, 262)], 17, 17.5, 2.2, D, r=2)]
    for s in (1, -1): p += [ln(RP([(814, 241), (996, 224)], 17), s, 17.4, E, .3), ln(RP([(814, 247), (996, 229)], 17), s, 17.4, B, .5)]
    return J('Tube', [o for o in p if o])
def build_bolt():
    N2, N3 = M['gy2'], M['gy3']; x = XBL; p = [bx(U(x + 5), U(x - 5), -20.5, 20.5, Vz(TZ + 1.6), Vz(TZ - 2.2), N2, .5)]
    for s in (1, -1): p += [cast(mm([(x + 6, TZ + 3), (x - 6, TZ + 3), (x - 6, TZ - 3.6), (x + 6, TZ - 3.6)]), 2.0, .9, N3, r=1, y=s * 21.5)] + [bx(U(x + d + .5), U(x + d - .5), *yb(s, 22, 24), Vz(TZ + 2), Vz(TZ - 2.6), N2, 0) for d in (-3, 0, 3)]
    return J('Bolt', p)

def build_mount():
    S, D, B, N2, N3, E, S2 = M['bst'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg'], M['stl']; Y = 20.5; p = []
    p.append(cq([(539, 205, 1), (553, 194, 1), (572, 188, 1), (590, 170, 1), (640, 180), (760, 183), (820, 180), (822, 192), (810, 208), (600, 216)], 17, 17, 3.2, D, r=2))
    p.append(cq([(538, 212, 1), (600, 219), (812, 208), (814, 249), (712, 256), (655, 246), (605, 246), (540, 236, 1)], Y, Y, 4.2, S, r=2))
    LV = [(661, 222), (680, 203), (690, 205), (706, 219), (696, 226), (696, 244), (700, 262), (706, 270), (704, 286), (694, 295), (680, 292), (664, 284), (660, 258)]
    for s in (1, -1):
        p += [ln(RP([(604, 226), (808, 214)], Y), s, Y - .1, E, .34)]
        for x_, y_ in ((738, 236), (786, 233)): q = R_(x_, y_, Y); p += [yc(q[0], q[1], 7.4, s, Y - 1, Y + 1.0, S2, 30), yc(q[0], q[1], 5.4, s, Y, Y + 1.6, S, 28), bx(q[0] - 5 / MMPX, q[0] + 5 / MMPX, *yb(s, Y + 1, Y + 1.75), q[1] - .9 / MMPX, q[1] + .9 / MMPX, B, .1)]
        p.append(cast(sm(LV, Y + 3, 4), 2.8, 1.5, D, r=2, y=s * (Y + 2.4))); q0 = knurl_bar((690, 212), (737, 207), Y + 5.5, 4.6, S, B) + knurl_bar((674, 268), (700, 264), Y + 5.5, 4.0, S, B); p += q0 if s > 0 else flip(q0)      # throw lever + 2 knurled rollers
        q = R_(697, 279, Y + 5); p += [yc(q[0], q[1], 7.0, s, Y + 3, Y + 5.6, S, 28), yc(q[0], q[1], 3.8, s, Y + 5, Y + 6.8, S2, 22)]
    return J('Mount', [o for o in p if o])

def build_optic():
    T, T2, D, B, E, N2, N3, S = M['tan'], M['tan2'], M['dk'], M['blk'], M['edg'], M['gy2'], M['gy3'], M['bst']; p = []; Y = 15.5
    # emitter box in front: rounded steel housing, front collar, side knob
    p.append(cR([(630, 122), (780, 113), (782, 130), (766, 152), (768, 182), (652, 186), (640, 178), (628, 160)], Y, Y, 2.8, S, r=4)); p.append(cq([(592, 122, 1), (600, 119, 1), (640, 118), (640, 178), (606, 172, 1), (594, 160, 1)], Y - 2, Y - 2.4, 2.6, D, r=3))
    zk, xk = zat(577, 149, 0), xat(577, 149, 0); p += [drum(xk, xk - 5, 8.6, D, zk, 30, 1.4), drum(xk - 5, xk - 12, 9.6, N2, zk, 30, .8), drum(xk - 12, xk - 26, 7.5, D, zk, 24), drum(xk + 1, xk - 1, 1.6, N3, zk, 14, .3)]
    for k in range(26): a = 2 * math.pi * k / 26; p.append(strk([at3(xk - 5.6, 9.7 * math.cos(a), zk + 9.7 * math.sin(a)), at3(xk - 11.4, 9.7 * math.cos(a), zk + 9.7 * math.sin(a))], .45, B))
    for s in (1, -1):
        p += [ln(cl(sm([(619, 134), (627, 132), (628, 154), (620, 152)], Y - 2, 3)), s, Y - 2.4, B, .4), ln(RP([(667, 178), (669, 166), (674, 164), (756, 159)], Y), s, Y, B, .4), plt(sm([(706, 180), (712, 172), (740, 170), (748, 179)], Y, 2), s, Y, B, .15), ln(RP([(706, 180), (712, 171), (740, 169)], Y), s, Y + .1, E, .3)]
        for k in range(8): p.append(ln([R_(712 + 3.4 * k, 149 - .2 * k, Y), R_(713.5 + 3.4 * k, 149 - .2 * k, Y)], s, Y, E, .24))
    # reflex hood: tan shell with a steel window frame leaning forward, cyan glass + reticle
    Y = 17.5; h = cR([(764, 158), (816, 112), (836, 60), (838, 44), (846, 37), (896, 38), (906, 46), (909, 62), (909, 82), (916, 94), (927, 103), (931, 172), (766, 184)], Y, Y, 2.6, T, r=4)
    xa, xb, zt, zb = xat(800, 80, Y), xat(925, 80, Y), zat(860, 44, 10), zat(860, 104, 10); cut(h, gbox('hw', xb - 8, xa + 40, -12.4, 12.4, zb, zt - 3.6)); p.append(h)
    for q_ in (1, -1): p.append(cast(RP([(816, 116), (836, 64), (834, 48), (828, 41), (816, 42), (812, 60), (796, 100), (788, 116)], Y - 2), 1.9, 1.0, D, r=2, y=q_ * (Y - 3.4)))
    xf0, zf0, xf1, zf1 = xat(800, 112, 14), zat(800, 112, 14), xat(822, 43, 14), zat(822, 43, 14); nx = (xf1 - xf0) / (zf1 - zf0)
    def fz(z, d=0): return xf0 + (z - zf0) * nx + d
    for z0, z1 in ((zf1 - 3.4, zf1), (zf0 - 1, zf0 + 2.4)): p.append(cast(mm([(fz(z0, 4), z0), (fz(z1, 4), z1), (fz(z1, -5), z1), (fz(z0, -5), z0)]), Y - 2.2, 1.2, D, r=1))
    def gl(P_, d, m, r): return strk([at3(fz(z, d), y, z) for y, z in P_], r, m)
    z0, z1 = zf0 + 2, zf1 - 2.6; zm = (z0 + z1) / 2; p.append(cast(mm([(fz(z0, -.6), z0), (fz(z1, -.6), z1), (fz(z1, -1.6), z1), (fz(z0, -1.6), z0)]), 12.8, .2, M['gls'], r=.1))
    p += [gl(q, .1, M['cyn'], .36) for q in ([(4.0 * math.cos(2 * math.pi * k / 24), zm + 5.0 * math.sin(2 * math.pi * k / 24)) for k in range(25)], [(-9, zm), (-3, zm)], [(3, zm), (9, zm)], [(0, zm + 3.4), (0, zm + 10)], [(0, zm - 3.4), (0, zm - 10)], [(-10.4, z0 + 7), (-10.4, z0 + 3), (-8.6, z0 + 1.6), (10.4, z0 + 1.6), (10.4, z0 + 5)], [(-10.4, z1 - 6), (-10.4, z1 - 2.6), (-8.6, z1 - 1.4), (10.4, z1 - 1.4), (10.4, z1 - 5)])]
    for s in (1, -1):
        for P_ in ([(805, 136), (832, 112), (843, 112), (822, 136)], [(834, 135), (847, 112), (857, 112), (845, 135)], [(848, 135), (862, 112), (870, 112), (858, 134)]): p += pock(h, P_, Y, 1.6, s, T2)
        p += pock(h, [(889, 120), (896, 114), (916, 113), (920, 118), (920, 144), (916, 147), (890, 148)], Y, 1.4, s, T2) + [cast(sm([(x, 125), (x + 12, 124), (x + 12, 142), (x, 143)], Y, 2), 1.6, .7, N2, r=1, y=s * (Y - .4)) for x in (892, 906)]
        p += pock(h, [(811, 180), (813, 160), (827, 158), (833, 149), (862, 148), (872, 156), (882, 156), (881, 175)], Y, 1.8, s, T2) + [ln(RP([(806, 176), (809, 155), (823, 154), (831, 143), (870, 139), (880, 146)], Y), s, Y, E, .3)]
        p += [cast(sm([(832, 152), (860, 150), (862, 172), (856, 180), (838, 181), (832, 174)], Y + 1, 3), 3.0, 1.2, N2, r=2, y=s * (Y - .6))] + [ln(RP([(836, a), (858, a - 1)], Y + 2), s, Y + 2.3, B, .4) for a in (158, 164, 170)]
        for x_, y_ in ((786, 169), (902, 163)): q = R_(x_, y_, Y); p += [yc(q[0], q[1], 4.6, s, Y - 1, Y + .8, N2, 26), yc(q[0], q[1], 3.2, s, Y, Y + 1.1, D, 22), yc(q[0], q[1], 1.7, s, Y, Y + 1.5, B, 6)]
    p.append(cq([(640, 184), (930, 170), (948, 158), (950, 178), (930, 184), (642, 192)], 11, 11.5, 1.6, D, r=1))
    return J('Optic', [o for o in p if o]), (xb, (zt + zb) / 2 - 1)

def build_grip():
    T, T2, B = M['tan'], M['tan2'], M['blk']; p = []
    o = gloft([((852, 372), (985, 344), 15), ((848, 398), (962, 368), 14.5), ((842, 424), (943, 396), 14), ((830, 444), (948, 420), 14.5), ((825, 466), (954, 441), 15), ((824, 495), (950, 475), 15), ((837, 517), (951, 498), 15.4), ((848, 542), (966, 517), 16.2), ((854, 575), (979, 541), 16.6), ((851, 606), (976, 566), 16), ((847, 630), (945, 600), 15)], T, n=2.4); p.append(o)
    p.append(cast(RP([(803, 450), (823, 440), (850, 430), (862, 446), (850, 462), (832, 458)], 0), 7, 4.5, T, r=3))                                # tang under the trigger
    for s in (1, -1): p += [lnS(o, [(838, 446), (866, 440), (890, 431), (914, 419), (942, 392)], 12, s, B, .42), lnS(o, [(862, 632), (886, 626), (910, 612), (974, 557)], 13, s, B, .42)]
    return J('Grip', [o_ for o_ in p if o_])

def clipseg(a, b, P_):                                                     # parts of segment a-b inside polygon P_
    dx, dy = b[0] - a[0], b[1] - a[1]; T_ = []
    for (x0, y0), (x1, y1) in zip(P_, P_[1:] + P_[:1]):
        ex, ey = x1 - x0, y1 - y0; d = dx * ey - dy * ex
        if abs(d) < 1e-9: continue
        t = ((x0 - a[0]) * ey - (y0 - a[1]) * ex) / d; u = ((x0 - a[0]) * dy - (y0 - a[1]) * dx) / d
        if 0 <= u < 1 and 0 <= t <= 1: T_.append(t)
    T_.sort(); return [[(a[0] + dx * t, a[1] + dy * t) for t in q] for q in zip(T_[::2], T_[1::2])]
def build_stock():
    T, T2, D, B, E, N2 = M['tan'], M['tan2'], M['dk'], M['blk'], M['edg'], M['gy2']; Y = 19.0; p = []
    UP = [(1000, 252), (1024, 200), (1030, 186), (1042, 182), (1270, 171), (1296, 164), (1310, 162), (1322, 188), (1322, 240), (1316, 300), (1306, 380), (1230, 440), (1148, 450), (1136, 418), (1102, 404), (1106, 388), (1138, 386), (1146, 356), (1138, 330), (1120, 324), (1004, 340), (1030, 308)]
    p.append(cq(UP, Y, Y, 6.0, T, r=6)); o = p[-1]
    LW = [(1098, 410), (1110, 414), (1138, 428), (1146, 452), (1160, 452), (1232, 440), (1306, 378), (1300, 508), (1286, 518), (1250, 523), (1236, 518), (1198, 492), (1132, 503), (1104, 512), (1098, 510)]; l = cq(LW, Y - .6, Y - .6, 6.0, T, r=6); p.append(l)
    p.append(cR([(1025, 184), (1030, 172), (1040, 166), (1272, 155), (1286, 166), (1288, 190), (1276, 206), (1046, 215), (1030, 206)], Y, Y + 1.7, 3.9, T, r=6))   # raised cheek saddle
    # truss butt pad: rounded shell, dark core, zig-zag web
    PD = [(1286, 160), (1318, 160), (1338, 172), (1348, 190), (1347, 230), (1335, 300), (1327, 380), (1317, 470), (1310, 502), (1300, 514), (1286, 516), (1290, 480), (1296, 380), (1300, 300), (1306, 240), (1306, 190), (1296, 172)]; p.append(cq(PD, Y - .3, Y - .3, 5.6, T, r=5))
    LL, RR_ = [(1319, 174), (1326, 194), (1325, 236), (1316, 300), (1306, 380), (1297, 486)], [(1332, 182), (1339, 195), (1336, 233), (1325, 300), (1316, 380), (1303, 488)]
    def along(P_, t): n = (len(P_) - 1) * t; i = min(len(P_) - 2, int(n)); f = n - i; return (P_[i][0] + (P_[i + 1][0] - P_[i][0]) * f, P_[i][1] + (P_[i + 1][1] - P_[i][1]) * f)
    ME = [(1130, 500), (1141, 473), (1156, 465), (1232, 453), (1248, 457), (1258, 474), (1261, 514), (1250, 519), (1239, 514), (1201, 488)]; G_ = sm(ME, Y, 5); u0, v0, u1, v1 = min(a for a, b in G_), min(b for a, b in G_), max(a for a, b in G_), max(b for a, b in G_)
    for s in (1, -1):
        p += [plt(RP(LL + RR_[::-1], Y), s, Y - .3, B, .3), ln(cl(RP(LL + RR_[::-1], Y)), s, Y, E, .4)]
        N_ = 30; p += [ln(RP([along(LL if (k + a) % 2 else RR_, k / N_) for k in range(N_ + 1)], Y), s, Y + .1, T, .78) for a in (0, 1)]
        p += [ln(RP([(1024, 203), (1034, 206), (1046, 214), (1270, 206), (1284, 196), (1288, 178), (1280, 162)], Y), s, Y + .02, B, .45)]
        for d, m_, r_ in ((0, B, .8), (2.4, E, .3)): p += [ln(RP([(1012, 262 + d), (1034, 256 + d), (1050, 260 + d), (1084, 274 + d), (1096, 275 + d), (1270, 261 + d)], Y), s, Y, m_, r_), ln(RP([(1122, 412 + d), (1138, 426 + d), (1148, 444 + d), (1158, 446 + d), (1226, 433 + d), (1290, 382 + d)], Y), s, Y, m_, r_)]
        CH = [(1042, 315), (1120, 306), (1124, 309), (1122, 315), (1046, 324), (1041, 322)]; p += pock(o, CH, Y, 2.4, s, B) + [cast(sm([(1104, 308), (1121, 306), (1121, 312), (1104, 314)], Y - 1, 2), .9, .3, M['lit'], r=.6, y=s * (Y - 1.8)), cast(RP([(1053, 316), (1070, 314), (1070, 319), (1055, 321)], Y - 1), 1.2, .4, N2, r=.6, y=s * (Y - 1.6))]
        p += [ln(RP([(1050, 300), (1160, 291), (1188, 295), (1200, 301)], Y), s, Y, B, .7), ln(RP([(1150, 318), (1162, 316), (1170, 322), (1177, 336)], Y), s, Y, B, .4)]
        p += snake(1103, 246, .80, Y, s, M['ink']) + [tfat('VIPER-9X', (1122, 239), (1238, 231), Y, s, M['ink'], 20), tfat('FANG', (1122, 257), (1164, 254), Y, s, M['ink'], 12)]
        q = R_(1160, 430, Y); p += [yc(q[0], q[1], 2.6, s, Y - 1, Y + .4, N2, 20), yc(q[0], q[1], 1.5, s, Y, Y + .7, B, 6)]
        sidecut(l, sm(ME, Y, 5), Y - 2.6, s); p.append(plt(sm(ME, Y, 5), s, Y - 2.5, B, .2))                                                     # recoil mesh on the toe
        for sl in (1, -1):
            k = u0 - (v1 - v0) * 1.3
            while k < u1 + (v1 - v0) * .1 + 4:
                for q_ in clipseg((k, v0 if sl > 0 else v1), (k + (v1 - v0) * 1.25, v1 if sl > 0 else v0), G_):
                    if math.dist(*q_) > 1.5 / MMPX: p.append(ln(q_, s, Y - 2.1, T2, .42))
                k += 5 / MMPX
    # magazine well shoe + rubber hook of the thumb hole
    p.append(cq([(1004, 338), (1112, 326), (1116, 372), (1104, 392), (1036, 356), (1006, 348)], 14.5, 14.5, 2.4, D, r=2))
    for k in range(7): y_ = 330 + 7.2 * k; p.append(cq([(1106, y_), (1116, y_ - 1), (1117, y_ + 4), (1106, y_ + 5)], 9, 9.5, .8, N2, r=.6))
    for s in (1, -1): p.append(ln(RP([(1042, 354), (1100, 383)], 14.5), s, 14.4, E, .4))
    p.append(cq([(1096, 412), (1110, 414), (1123, 428), (1121, 502), (1106, 513), (1095, 510)], 15, 15.4, 4, M['rub'], r=4))
    return J('Stock', [o for o in p if o])
def build_carabiner():
    N2, S, D = M['gy2'], M['bst'], M['dk']; p = []; Y = 19.0; yy = Y + 4.4
    p.append(mat(tube_path('cb', [V3(u, v, yy) for u, v in cl(sm([(1278, 262), (1284, 247), (1294, 242), (1305, 250), (1311, 268), (1307, 300), (1300, 346), (1290, 361), (1278, 362), (1271, 350), (1271, 320), (1274, 285)], Y + 4, 9))], 2.9, S, 10), S))
    p.append(mat(tube_path('cr', [V3(*R_(a, b, Y), y) for a, b, y in ((1281, 230, Y - 2), (1282, 226, Y + 3), (1290, 222, yy + 1.8), (1304, 226, yy + 2), (1311, 244, yy), (1310, 260, Y + 2), (1309, 262, Y - 2))], 3.0, N2, 12), N2))
    p += knurl_bar((1276, 286), (1275, 307), yy, 3.5, N2, D, 8); q = R_(1282, 230, Y); p.append(yc(q[0], q[1], 5, 1, Y - 1, Y + .7, D, 26))
    return J('Carabiner', [o for o in p if o])
def build_mag():
    K, D, B, E, T = M['mag'], M['dk'], M['blk'], M['edg'], M['tan']; Y = 11.8; p = []
    o = cq([(1031, 330), (1104, 330), (1098, 520), (1089, 664), (1019, 678), (1024, 520)], Y, Y, 2.6, K, r=2); p.append(o)
    for s in (1, -1):
        q = RP([(1041, 340), (1050, 340), (1046, 520), (1040, 608), (1033, 611), (1037, 520)], Y); sidecut(o, ro(q, 3, 2), Y - 2.4, s); p += [plt(ro(q, 3, 2), s, Y - 2.3, D, .2), ln([q[1], q[2], q[3]], s, Y, E, .3), ln(RP([(1090, 384), (1082, 572)], Y), s, Y, B, .6)]
        c0, c1 = R_(1078, 397, Y), R_(1074, 458, Y); t = btxt('X6-', (c0[0] + c1[0]) / 2, (c0[1] + c1[1]) / 2, 24, s, Y + .1, T, 0, .95, .01); cx, cz = X((c0[0] + c1[0]) / 2), Z((c0[1] + c1[1]) / 2)
        xs, zs = [v.co.x for v in t.data.vertices], [v.co.z for v in t.data.vertices]; k = abs(c1[1] - c0[1]) * MMPX / max(1e-6, max(xs) - min(xs)); mx, mz = (max(xs) + min(xs)) / 2, (max(zs) + min(zs)) / 2
        for v in t.data.vertices: a, b_ = (v.co.x - mx) * k * s, (v.co.z - mz) * k; v.co.x, v.co.z = cx - b_ * s, cz + a
        t.data.update(); p.append(t); p += snake(1067, 590, 1.0, Y, s, T, rot=-s * math.pi / 2) + [tfit('V-9X', (1050, 641), (1084, 634), Y, s, T, 11), tfit('MAG', (1052, 656), (1080, 650), Y, s, T, 11)]
    p.append(cq([(1034, 672), (1088, 660), (1090, 672), (1042, 685), (1020, 684), (1018, 676)], Y + .8, Y + .8, 1.4, D, r=1.5))
    return J('Magazine', [o for o in p if o])

def build_all():
    materials()
    W_ = lambda n, a, b, sd, **k: wornH('sxn_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#a9a69c', edge=1.1, scratch=.3, dirt=.45, patch=.3, pits=.0, rust=.0), **k}, seed=sd)
    G_ = dict(edge=0, scratch=0, dirt=0, patch=0)
    M['tan'] = W_('tan', '#b89c70', '#ae9267', 76401, metal=.05, rough=.5, wear='#d9cdb4', edge=1.5, scratch=.35, dirt=.4, patch=.08, pits=.5); M['tan2'] = W_('tan2', '#a48c67', '#927b59', 76402, metal=.05, rough=.58, wear='#cbb68f', edge=.7, dirt=.8, patch=.2)
    M['bst'] = W_('bst', '#8f8c88', '#7f7c78', 76404, metal=.9, rough=.33, wear='#b9b6b0', edge=1.7, scratch=.8, dirt=.4, patch=.12); M['stl'] = W_('stl', '#b5b2ad', '#98958e', 76405, metal=.95, rough=.28, wear='#d2cfc8', edge=1.4, scratch=.8, dirt=.5); M['stl2'] = W_('stl2', '#7f7f82', '#727276', 76406, metal=.95, rough=.28, wear='#adadb0', edge=1.3, dirt=.3, patch=.1)
    M['dk'] = W_('dk', '#5a5856', '#484644', 76407, rough=.42, wear='#8e8b86', edge=1.1); M['blk'] = W_('blk', '#111110', '#0c0c0b', 76408, metal=.3, rough=.6, wear='#35342f', edge=.3); M['mag'] = W_('mag', '#5c5956', '#524f4b', 76409, patch=.12, metal=.7, rough=.42, wear='#96928b', edge=1.2, scratch=.6)
    M['gy2'] = W_('gy2', '#62605d', '#504e4b', 76410, rough=.38); M['gy3'] = W_('gy3', '#9a9791', '#84817b', 76411, rough=.3, wear='#dad7d0'); M['edg'] = W_('edg', '#d3c19c', '#bba985', 76412, metal=.1, rough=.45, edge=.3, scratch=.1); M['ink'] = W_('ink', '#3a3227', '#30291f', 76413, metal=0, rough=.6, wear='#8a7a5e', edge=.2, dirt=.3, patch=.2)
    M['rub'] = W_('rub', '#3b3024', '#30271d', 76418, metal=0, rough=.62, wear='#6a5a44', edge=.9, dirt=.5)
    M['gls'] = W_('gls', '#04262c', '#031d22', 76414, metal=0, rough=.85, **G_); M['scr'] = W_('scr', '#0c262b', '#091d21', 76415, metal=.2, rough=.16, **G_); M['cyn'] = W_('cyn', '#56f0f4', '#48e2e8', 76416, metal=0, rough=.35, **G_); M['lit'] = W_('lit', '#d8f2a8', '#c8e694', 76417, metal=0, rough=.35, **G_)
    O = {}
    for n, f in (('Barrel', build_barrel), ('Handguard', build_handguard), ('Foregrip', build_foregrip), ('Receiver', build_receiver), ('Tube', build_tube), ('Bolt', build_bolt), ('Mount', build_mount), ('Grip', build_grip), ('Stock', build_stock), ('Carabiner', build_carabiner), ('Magazine', build_mag)): O[n] = f(); O[n].name = n; print('PART', n)
    O['Optic'], OZ = build_optic(); O['Optic'].name = 'Optic'; print('OPTIC sight', [round(v, 1) for v in OZ])
    tg = sm([(816, 376), (846, 372), (848, 400), (842, 424), (832, 438), (818, 440), (822, 420), (822, 404)], 0, 5); O['Trigger'] = join('Trigger', [cast(tg, 4.2, 1.4, M['dk'], r=1.6)] + [ln(RP([(832, 392), (838, 402), (836, 424)], 0), s, 4.1, M['gy3'], .34) for s in (1, -1)]); O['Trigger'].name = 'Trigger'
    taper_z(O['Stock'], lambda x, z: (1 - .30 * _st(18, 52, z)) * (1 - .38 * _st(-60, -178, z))); taper_z(O['Optic'], lambda x, z: 1 - .12 * _st(70, 78, z)); taper_z(O['Receiver'], lambda x, z: 1 - .20 * _st(-12, -42, z)); taper_z(O['Handguard'], lambda x, z: (1 - .22 * _st(-40, -82, z)) * (1 - .14 * _st(-150, -95, x)))
    tri_report(O)
    return finish(O, 'SixNiner', {}, {'Magazine': P3(*R_(1062, 400, 0)), 'Trigger': P3(*R_(834, 382, 0)), 'Bolt': P3(U(XBL), Vz(TZ))})
