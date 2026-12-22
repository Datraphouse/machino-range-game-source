_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'refcam', 'clw_vp.py'), encoding='utf8').read().split('if __name__')[0]); BV_ = PY0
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

_pc = CAM.proj(-150, 0, 0); _p1 = CAM.proj(-150, 10, 0); _yd = ((_p1[0] - _pc[0]) / 10, (_p1[1] - _pc[1]) / 10); _yn = math.hypot(*_yd); _yd = (_yd[0] / _yn, _yd[1] / _yn)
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

def sloft(st, m, z=0.0, n=32, p=2.6):                                # rounded (superellipse) stations [(x, ry, rz)] -> smooth closed shell; p 2 = oval, higher = squarer
    V = []; S_ = len(st)
    for x, ry, rz in st:
        for i in range(n):
            t = 2 * math.pi * i / n; c, s_ = math.cos(t), math.sin(t)
            V.append(tuple(at3(x, ry * math.copysign(abs(c) ** (2 / p), c), z + rz * math.copysign(abs(s_) ** (2 / p), s_))))
    F = [tuple(range(n))[::-1], tuple(range(n * (S_ - 1), n * S_))] + [(n * s + i, n * s + (i + 1) % n, n * (s + 1) + (i + 1) % n, n * (s + 1) + i) for s in range(S_ - 1) for i in range(n)]
    o = _mesh('sl', V, F, m)
    for f in o.data.polygons: f.use_smooth = len(f.vertices) == 4
    return o
# FOUNDRY UTILITARIAN parts (exec'd by build_clw.py; game id utr, build id clw). Traced from gridded zooms of Common Grade/Clintwood.jpg through refcam/clw_vp.py.
# Bore axis z = 0 at the housing face (x = 0), rear = -x, near flank = +y. Ref parts (front -> back):
#   olive barrel housing (front block with SN / FOUNDRY UTILITARIAN / CAL 12.7mm / caution stamps, seam, front sight with two dots),
#   ramp up to a top rail with 12 teeth, chevron stamp, caution stamp on the ramp, screws; side window with dark mesh + copper wires; small side rail block (3 teeth);
#   steel under-tube: front cap, ribbed section with a small block, step, long sleeve with rings, square block, rings, thin rod into the frame;
#   big fluted steel cylinder in a frame window, top strap, hammer spike, rear frame block with 3 screws; frame lower lobe, steel trigger guard (open loop), trigger;
#   olive grip with an inset panel (engraved runes, gear emblem), grip screw. Moving: Cylinder, Hammer, Trigger.

def xs(px, py=440): return xat(px, py, 0)
def zs(px, py): return zc_(px, py)
def tube_px(pxa, pxb, pyc, rpx, m, n=36):                                # steel tube along the bore traced by photo columns (centre row, radius px)
    return drum(xs(pxa, pyc), xs(pxb, pyc), rpx / 2.35, m, zs((pxa + pxb) / 2, pyc), n)
def ring_px(pxa, pxb, pyc, rpx, m, n=36): return ann(xs(pxa, pyc), xs(pxb, pyc), rpx / 2.35 - 1.2, rpx / 2.35, m, zs((pxa + pxb) / 2, pyc), n)
def chk_(x0, y0, x1, y1, nx, ny, s, y, m, t=.45):
    o = []; dx, dy = (x1 - x0) / nx, (y1 - y0) / ny
    for i in range(nx):
        for j in range(ny):
            a, b = x0 + i * dx, y0 + j * dy; o.append(plt(RP([(a + dx * .18, b + dy * .18), (a + dx * .82, b + dy * .18), (a + dx * .82, b + dy * .82), (a + dx * .18, b + dy * .82)], y), s, y + .05, m, t))
    return o

def build_housing():
    O_, B, D, W, E = M['olv'], M['blk'], M['dk'], M['wht'], M['edg']; Y = 14.0; p = []
    HF = [(24, 374, 1), (170, 367), (312, 360), (312, 496), (60, 508), (44, 500)]
    p.append(cS(HF, Y, Y, 5.0, O_, r=3))                                                                                   # front housing block
    HM = [(292, 360), (348, 353), (408, 321), (470, 315), (700, 309), (700, 470), (540, 488), (292, 496)]
    p.append(cS(HM, Y, Y, 5.0, O_, r=3))                                                                                   # mid housing with the ramp
    p.append(cR([(105, 352), (112, 330), (164, 327), (176, 350), (180, 372), (105, 376)], 7.0, 7.0, 2.0, O_, r=2))         # front sight block
    for s in (1, -1):
        p.append(yc(*R_(122, 346, 7.0), 1.4, s, 6.5, 7.6, W, 10)); p.append(yc(*R_(140, 346, 7.0), 1.4, s, 6.5, 7.6, W, 10))   # sight dots
        p.append(ln(RP([(296, 368), (300, 496)], Y), s, Y, B, .5))                                                       # front block seam
        p.append(plt(RP([(70, 400), (296, 392), (296, 452), (70, 458)], Y + .1), s, Y + .2, M['olv2'], .15))                       # stamped label plate
        p.append(ln(RP([(70, 400), (296, 392), (296, 452), (70, 458), (70, 400)], Y + .3), s, Y + .3, E, .2))              # its border
        p += scr(300, 465, Y, s, 3.4); p += scr(462, 450, Y, s, 2.6); p += scr(688, 352, Y, s, 3.0)
        p.append(ln(RP([(348, 360), (470, 352), (690, 346)], Y), s, Y, B, .4))                                           # ramp shoulder line
        for k in range(3): p.append(ln(RP([(372 + 22 * k, 428), (392 + 22 * k, 440), (372 + 22 * k, 454)], Y + .2), s, Y + .2, M['olv2'], .7))   # chevrons
        p.append(plt(RP([(397, 353), (405, 340), (413, 353)], Y + .2), s, Y + .3, W, .2))                                   # caution triangle on the ramp
        p.append(plt(RP([(97, 497), (105, 484), (113, 497)], Y + .2), s, Y + .3, W, .2))                                    # caution triangle, front
    p.append(tfit('SN: UT-89834-B', (80, 424), (186, 421), Y + .3, 1, W, 11))
    p.append(tfit('FOUNDRY UTILITARIAN', (80, 438), (228, 433), Y + .3, 1, W, 11))
    p.append(tfit('CAL: 12.7mm', (85, 474), (170, 472), Y + .3, 1, W, 11))
    p.append(tfit('CAUTION', (117, 489), (160, 488), Y + .3, 1, W, 6))
    p.append(tfit('CAUTION', (418, 347), (462, 345), Y + .3, 1, W, 6))
    p.append(drum(xs(24, 440) + 1.0, xs(24, 440) - 3.0, 6.5, B, 0.0, 24))                                                  # upper bore in the muzzle face
    p.append(drum(xs(24, 440) + .6, xs(24, 440) - .4, 9.0, D, 0.0, 28))                                                    # bore crown ring
    p.append(tfit('COVERED CYLINDER', (117, 497), (190, 495), Y + .3, 1, W, 6))
    p.append(tfit('COVERED CYLINDER', (418, 355), (470, 353), Y + .3, 1, W, 6))
    for s in (1, -1):
        p.append(plt(RP([(128, 342), (152, 341), (152, 350), (128, 351)], 7.1), s, 7.2, B, .3))                             # rear sight notch
        p += scr(200, 384, Y, s, 1.6); p += scr(250, 382, Y, s, 1.6)                                                    # top cover rivets
        p.append(ln(RP([(540, 486), (700, 470)], Y), s, Y, B, .4))                                                       # housing / frame seam
    for s in (1, -1):
        p += scr(150, 368, 7.2, s, 1.3)                                                                                  # front sight base screw
        p.append(ln(RP([(70, 404), (80, 404)], Y + .35), s, Y + .35, E, .25)); p.append(ln(RP([(286, 396), (296, 396)], Y + .35), s, Y + .35, E, .25))   # label corner ticks
    for s in (1, -1):
        p.append(plt(RP([(115, 331), (120, 331), (120, 352), (115, 352)], 7.1), s, 7.2, M['dk'], .3))                       # sight blade face
        p.append(plt(RP([(404, 344), (406, 344), (406, 349), (404, 349)], Y + .35), s, Y + .45, M['blk'], .15))             # ! in the ramp caution sign
        p.append(plt(RP([(104, 488), (106, 488), (106, 493), (104, 493)], Y + .35), s, Y + .45, M['blk'], .15))             # ! in the front caution sign
        p.append(ln(RP([(72, 444), (230, 440)], Y + .3), s, Y + .3, E, .2))                                               # label divider
    return J('Housing', [o for o in p if o])

def build_rail():
    S, B, D = M['stl'], M['blk'], M['dk']; p = []
    p.append(cR([(470, 315), (770, 302), (772, 314), (470, 328)], 8.0, 8.0, 1.5, D, r=1))                                    # rail base
    for k in range(12):
        a = 478 + 24.5 * k; p.append(cR([(a, 311 - .4 * k), (a + 14, 310 - .4 * k), (a + 14, 319 - .4 * k), (a, 320 - .4 * k)], 9.0, 9.0, 1.2, S, r=1))   # teeth
    p.append(cR([(605, 380), (712, 376), (712, 424), (605, 428)], 15.0, 15.0, 1.5, D, r=1))                                  # side rail block base
    for k in range(3):
        a = 615 + 32 * k
        for s in (1, -1): p.append(cq([(a, 378), (a + 20, 377), (a + 20, 426), (a, 427)], 16.4, 16.4, 1.0, S, r=1))           # its 3 teeth
    for s in (1, -1): p += scr(625, 410, 15.2, s, 1.8)
    p.append(cR([(462, 312), (476, 311), (476, 330), (462, 331)], 9.5, 9.5, 1.0, M['dk'], r=1))                              # front rail stop
    p.append(cR([(764, 300), (778, 300), (778, 316), (764, 317)], 9.5, 9.5, 1.0, M['dk'], r=1))                              # rear rail stop
    for s in (1, -1): p += scr(690, 410, 15.2, s, 1.8)
    for s in (1, -1): p.append(ln(RP([(470, 326), (770, 312)], 8.1), s, 8.1, M['blk'], .3))                                 # rail base groove
    for s in (1, -1): p += scr(771, 309, 9.6, s, 1.0)                                                                  # rear stop screw
    return J('Rail', [o for o in p if o])

def build_window():
    B, D, C, M_ = M['blk'], M['dk'], M['cop'], M['msh']; Y = 14.0; p = []
    WN = [(478, 445), (520, 410), (575, 398), (600, 405), (600, 450), (478, 455)]
    for s in (1, -1):
        p.append(plt(RP(WN, Y + .05), s, Y + .1, B, .3))                                                                 # window recess
        p += chk_(492, 408, 598, 452, 14, 6, s, Y + .2, M_, .3)                                                          # mesh
        p.append(ln(RP([(480, 448), (510, 430), (540, 420), (566, 425), (590, 445)], Y + .5), s, Y + .5, C, .8))         # copper wires
        p.append(ln(RP([(480, 452), (512, 438), (545, 428), (570, 432), (596, 452)], Y + .5), s, Y + .5, C, .8))
        p.append(ln(RP([(530, 450), (545, 432), (570, 415)], Y + .5), s, Y + .5, C, .7))
        p.append(ln(RP(WN + [WN[0]], Y + .25), s, Y + .25, M['edg'], .3))                                                 # bright rim
    for s in (1, -1):
        p.append(ln(RP([(488, 448), (520, 418), (574, 404), (598, 410)], Y + .3), s, Y + .3, M['stl'], .6))               # mesh frame top
        p.append(ln(RP([(598, 410), (598, 452)], Y + .3), s, Y + .3, M['stl'], .6))                                        # mesh frame side
        p.append(yc(*R_(548, 440, Y + .4), 2.0, s, Y, Y + .9, M['cop'], 12))                                               # copper terminal
        p.append(plt(RP([(482, 452), (596, 448), (596, 456), (482, 458)], Y + .12), s, Y + .18, M['dk'], .2))           # window floor shadow
        p.append(ln(RP([(500, 432), (540, 446), (580, 436)], Y + .55), s, Y + .55, M['cop'], .5))                       # copper clip lead
    for s in (1, -1):
        p += chk_(496, 412, 596, 450, 7, 3, s, Y + .32, M['msh'], .25)                                                    # coarse outer mesh layer
    return J('Window', [o for o in p if o])

def build_tube():
    S, S2, D, B = M['stl'], M['st2'], M['dk'], M['blk']; p = []
    p.append(tube_px(73, 110, 536, 32, S2)); p.append(tube_px(69, 84, 536, 18, B, 24))                                       # front cap + bore
    p.append(tube_px(110, 212, 535, 33, S))                                                                                # ribbed front sleeve
    for k in range(4): p.append(ring_px(120 + 22 * k, 126 + 22 * k, 535, 34, D))
    p.append(cR([(150, 505), (178, 504), (178, 516), (150, 517)], 16.0, 16.0, 1.0, D, r=1))                                  # small block
    p.append(tube_px(212, 225, 528, 28, D))                                                                                # step neck
    sl = tube_px(225, 335, 528, 34, S); p.append(sl); p.append(tube_px(335, 445, 519, 32, S))                                                                                # long sleeve
    for a in (268, 332, 395, 440): p.append(ring_px(a, a + 6, 528 if a < 335 else 519, 35 if a < 335 else 33, D))
    p.append(tube_px(445, 535, 514, 29, S2))                                                                               # rear sleeve
    p.append(cR([(462, 485), (488, 484), (488, 506), (462, 507)], 16.4, 16.4, 1.2, M['brz'], r=1))                            # square block
    for a in (500, 528): p.append(ring_px(a, a + 7, 514, 30, D))
    p.append(tube_px(535, 690, 458, 18, S))                                                                                # thin rod into the frame
    p.append(ring_px(655, 690, 458, 20, S2))
    for s in (1, -1):
        p.append(plt(RP([(154, 508), (174, 507), (174, 513), (154, 514)], 16.2), s, 16.3, B, .2))                         # slot in the small block
        p.append(yc(*R_(468, 495, 16.6), 1.6, s, 16.2, 17.2, M['st2'], 10)); p.append(yc(*R_(482, 495, 16.6), 1.6, s, 16.2, 17.2, M['st2'], 10))   # bronze block bolts
    p.append(ring_px(96, 102, 536, 33, D))                                                                                 # front cap groove
    p.append(ring_px(612, 620, 462, 20, D))                                                                                # rod clamp ring
    p.append(tube_px(67, 71, 536, 24, M['st2'], 28))                                                                       # muzzle crown
    for s in (1, -1):
        p.append(lnS(sl, [(240, 512), (330, 510)], 16, s, D, .45))                                                       # recessed panel on the sleeve, top line
        p.append(lnS(sl, [(240, 530), (330, 528)], 16, s, D, .45))                                                       # bottom line
        p += scr(190, 528, 15.8, s, 1.2)                                                                                 # sleeve set screw
    p.append(ring_px(210, 214, 534, 34, D)); p.append(ring_px(224, 228, 528, 35, D))                                       # step rings
    p.append(ring_px(544, 550, 462, 20, M['st2']))                                                                         # rod collar
    return J('Tube', [o for o in p if o])

def build_frame():
    O_, B, D, E = M['olv'], M['blk'], M['dk'], M['edg']; Y = 15.0; p = []
    TS = [(690, 312), (770, 305), (850, 310), (875, 317), (880, 360), (858, 372), (690, 372)]
    p.append(cS(TS, Y, Y, 6.0, O_, r=3))                                                                                   # top strap over the cylinder
    RB = [(856, 400), (858, 372), (866, 334), (920, 361), (964, 365), (972, 440), (950, 455), (870, 470), (855, 470)]
    p.append(cS(RB, Y, Y, 6.0, O_, r=3))                                                                                   # rear frame block
    FL = [(534, 488), (700, 470), (860, 470), (862, 534), (800, 534), (770, 528), (765, 520), (760, 548), (740, 568), (712, 578), (690, 560), (655, 596), (622, 600), (585, 586), (544, 536), (534, 520)]
    p.append(cS(FL, Y - 1, Y - 1, 4.0, O_, r=3))                                                                           # lower frame lobe
    p.append(cR([(696, 330), (716, 330), (716, 490), (696, 490)], Y - .3, Y - .3, 1.5, O_, r=2))                              # window post beside the cylinder
    for s in (1, -1):
        for a, b in ((917, 406), (938, 405), (924, 425)):
            p.append(yc(*R_(a, b, Y), 4.4, s, Y - .5, Y + .8, M['st2'], 18)); p.append(yc(*R_(a, b, Y), 2.6, s, Y - .4, Y + 1.1, B, 12))   # 3 rear screws
        p += scr(862, 350, Y, s, 3.0); p += scr(720, 552, Y - 1, s, 3.0)
        p.append(ln(RP([(870, 470), (930, 460)], Y), s, Y, B, .35))
        p.append(cR([(600, 545), (700, 540), (700, 556), (600, 560)], Y - .2, Y - .2, 1.0, D, r=1))                       # recessed side slot
    p.append(cR([(706, 472), (862, 470), (862, 504), (790, 506), (775, 492), (750, 492), (740, 506), (706, 506)], Y - .8, Y - .8, 1.2, M['stl'], r=1))   # steel crane under the cylinder
    p.append(cR([(540, 490), (700, 474), (700, 486), (540, 500)], Y - .6, Y - .6, 1.0, M['stl'], r=1))                       # steel strip under the housing
    for s in (1, -1):
        p.append(ln(RP([(866, 336), (868, 400)], Y), s, Y, B, .35))                                                        # rear block front seam
        p.append(ln(RP([(880, 462), (950, 448)], Y), s, Y, B, .3))
        p += scr(600, 515, Y - 1, s, 1.6)
    for s in (1, -1):
        p.append(yc(*R_(885, 365, Y + .2), 2.6, s, Y - .2, Y + .9, M['st2'], 14))                                          # hammer pivot
        p.append(yc(*R_(805, 524, Y - .6), 2.2, s, Y - 1.0, Y + .1, M['st2'], 12))                                         # trigger pivot
        p += scr(705, 388, Y + .6, s, 1.6)                                                                               # cylinder latch screw
        p.append(cR([(698, 378), (714, 377), (714, 398), (698, 399)], Y + .9, Y + .9, .6, M['stl'], r=1))                 # cylinder latch plate
        p.append(plt(RP([(882, 362), (898, 358), (898, 368), (882, 371)], Y + .1), s, Y + .2, B, .25))                     # hammer slot
        p += scr(790, 340, Y, s, 2.0)                                                                                    # strap screw
    for s in (1, -1):
        for a, b in ((917, 406), (938, 405), (924, 425)): p.append(yc(*R_(a, b, Y), 5.6, s, Y - .6, Y + .3, M['dk'], 20))   # screw counterbores
        p.append(yc(*R_(862, 350, Y), 4.4, s, Y - .5, Y + .2, M['dk'], 18))                                                # strap screw counterbore
    for s in (1, -1): p.append(ln(RP([(864, 405), (866, 462)], Y), s, Y, B, .35))                                       # cylinder window rear edge
    for s in (1, -1): p += scr(840, 328, Y, s, 1.8)                                                                  # strap rear screw
    return J('Frame', [o for o in p if o])

def build_hammer():
    S, B = M['stl'], M['blk']; p = []
    p.append(cR([(875, 360), (888, 340), (912, 332), (918, 338), (900, 350), (898, 368), (878, 370)], 4.0, 4.0, 1.2, S, r=1))   # hammer spike
    for s in (1, -1):
        for k in range(3): p.append(ln(RP([(895 + 5 * k, 338 + 2 * k), (899 + 5 * k, 342 + 2 * k)], 4.1), s, 4.1, B, .25))
    for s in (1, -1): p.append(yc(*R_(884, 362, 4.2), 1.2, s, 3.8, 4.8, M['st2'], 10))                                     # firing pin head
    return J('Hammer', [o for o in p if o])

def build_cylinder():
    S, S2, B, D = M['stl'], M['st2'], M['blk'], M['dk']; p = []
    x0, x1 = xs(716, 420), xs(852, 420); zc = zs(785, 420); r = 22.5
    p.append(drum(x0, x1, r, S, zc, 48))                                                                                    # cylinder drum
    p.append(drum(x0 + .6, x0 - 2.0, r + .4, S2, zc, 48)); p.append(drum(x1 + 2.0, x1 - .6, r + .4, S2, zc, 48))            # chamfered end bands
    for k in range(6):                                                                                                     # 6 long flutes round the drum
        t = 2 * math.pi * k / 6 + .3; cy, cz = math.cos(t) * (r - 1.0), math.sin(t) * (r - 1.0)
        fl = sloft([(x0 - 5, 4.0, 2.2), (x0 - 8, 4.6, 2.6), (x1 + 8, 4.6, 2.6), (x1 + 5, 4.0, 2.2)], D, zc + cz, 16, 2.0)
        for v in fl.data.vertices: v.co.y += cy
        p.append(fl)
    for k in range(6):                                                                                                     # cylinder stop notches
        t = 2 * math.pi * k / 6; p.append(sloft([(x1 + 3.5, 1.4, 1.2), (x1 + 1.0, 1.4, 1.2)], B, zc + math.sin(t) * (r + .1), 10, 2.0))
        p[-1].location.y = math.cos(t) * (r + .1)
    p.append(drum(x0 + 4, x0, 6.0, S2, zc, 24)); p.append(drum(x0 + 4.5, x0 + 3.5, 3.0, B, zc, 16))                          # ejector star + pin
    o = p[0]
    for s in (1, -1):
        p.append(lnS(o, [(724, 380), (724, 462)], 22, s, D, .4)); p.append(lnS(o, [(844, 380), (844, 462)], 22, s, D, .4))   # end grooves on the drum skin
        p.append(lnS(o, [(740, 400), (830, 398)], 22, s, M['edg'], .25))                                                   # polished glint along the drum
    return J('Cylinder', [o for o in p if o])

def build_guard():
    S, B = M['stl'], M['blk']; p = []
    GD = [(670, 585), (700, 545), (712, 550), (690, 584), (705, 597), (780, 592), (838, 580), (850, 556), (842, 520), (856, 520), (864, 556), (850, 592), (785, 606), (700, 609), (680, 600)]
    p.append(cR(GD, 5.0, 5.0, 1.6, S, r=2))                                                                                 # open steel trigger guard
    for s in (1, -1): p.append(ln(RP([(705, 608), (782, 605), (845, 592)], 5.1), s, 5.1, B, .3))
    for s in (1, -1): p.append(yc(*R_(700, 552, 5.0), 2.2, s, 4.6, 5.8, M['st2'], 12))                                      # guard front pin
    for s in (1, -1): p.append(yc(*R_(850, 525, 5.0), 2.0, s, 4.6, 5.8, M['st2'], 12))                                      # guard rear foot pin
    return J('Guard', [o for o in p if o])

def build_grip():
    O_, G, B, W, E = M['olv'], M['olv2'], M['blk'], M['wht'], M['edg']; Y = 17.0; p = []
    GP = [(868, 454), (956, 432), (982, 470), (1004, 552), (1022, 632), (1024, 674), (1010, 700), (934, 708), (918, 706), (914, 672), (902, 632), (888, 602), (878, 588), (874, 562), (870, 512)]
    p.append(cR(GP, Y, Y, 6.0, O_, r=5))                                                                                    # grip body
    PN = [(903, 480), (960, 464), (988, 552), (1013, 642), (1016, 682), (933, 692), (918, 632), (903, 552)]
    p.append(cR(PN, Y + 1.0, Y + 1.0, 1.0, G, r=4))                                                                         # inset panel
    for s in (1, -1):
        p.append(ln(RP(PN + [PN[0]], Y + .6), s, Y + .6, B, .4))                                                         # panel lip gap
        p.append(yc(*R_(946, 532, Y + 1), 5.5, s, Y + .5, Y + 1.8, M['st2'], 20)); p.append(yc(*R_(946, 532, Y + 1), 3.0, s, Y + 1.4, Y + 2.2, B, 6))   # grip screw
        for q in ([(906, 512), (918, 497), (930, 512), (918, 527)], [(973, 492), (983, 507), (973, 522)], [(948, 592), (960, 582), (972, 592)],
                  [(918, 632), (938, 632), (928, 652)], [(963, 647), (983, 637), (988, 662), (968, 667)], [(978, 592), (993, 622)], [(903, 572), (918, 592)]):
            p.append(ln(RP(q + ([q[0]] if len(q) > 2 else []), Y + 1.05), s, Y + 1.05, B, .3))                           # engraved runes
    for k in range(8):                                                                                                     # gear emblem
        t = 2 * math.pi * k / 8; cx, cy = 970, 567
        p.append(plt(RP([(cx + 10 * math.cos(t - .2), cy + 10 * math.sin(t - .2)), (cx + 14 * math.cos(t - .15), cy + 14 * math.sin(t - .15)),
                         (cx + 14 * math.cos(t + .15), cy + 14 * math.sin(t + .15)), (cx + 10 * math.cos(t + .2), cy + 10 * math.sin(t + .2))], Y + 2.0), 1, Y + 2.1, W, .25))
    p.append(ann_ring(970, 567, 6.0, 10.5, Y + 2.05, W))
    p.append(plt(RP([(954, 562), (978, 552), (982, 558), (958, 570)], Y + 2.1), 1, Y + 2.2, W, .25))                         # wrench through the gear
    for s in (1, -1):
        for q in ([(905, 470), (915, 462), (925, 470)], [(950, 480), (962, 474), (968, 488)], [(905, 600), (915, 610), (905, 620)], [(940, 610), (950, 600), (960, 612)],
                  [(985, 620), (995, 612), (1002, 625), (990, 632)], [(925, 670), (940, 664), (950, 680)], [(990, 680), (1000, 670), (1008, 688)], [(960, 650), (970, 640)]):
            p.append(ln(RP(q, Y + 1.05), s, Y + 1.05, B, .3))                                                            # more runes
        p.append(ln(RP([(900, 476), (956, 462)], Y + 1.05), s, Y + 1.05, B, .3))                                          # panel arc line
    for s in (1, -1):
        p.append(yc(*R_(946, 532, Y + 1), 7.0, s, Y + .7, Y + 1.3, M['olv2'], 20))                                         # screw washer
    p.append(plt(RP([(966, 563), (974, 563), (974, 571), (966, 571)], Y + 2.15), 1, Y + 2.25, B, .2))                       # gear hub hole
    p.append(plt(RP([(988, 552), (996, 550), (998, 558), (990, 560)], Y + 2.15), 1, Y + 2.25, W, .25))                      # wrench jaw
    for s in (1, -1):
        for q in ([(915, 545), (925, 555), (915, 565)], [(988, 575), (994, 590)], [(950, 690), (965, 682), (975, 694)]): p.append(ln(RP(q, Y + 1.05), s, Y + 1.05, B, .3))   # last runes
    p.append(ann_ring(970, 567, 3.0, 5.0, Y + 2.1, M['wht']))                                                              # gear hub ring
    return J('Grip', [o for o in p if o])

def ann_ring(cx, cy, r0, r1, y, m):
    a = [R_(cx + r1 * math.cos(2 * math.pi * k / 20), cy + r1 * math.sin(2 * math.pi * k / 20), y) for k in range(20)]
    b = [R_(cx + r0 * math.cos(2 * math.pi * k / 20), cy + r0 * math.sin(2 * math.pi * k / 20), y) for k in range(20)]
    V = [(X(q[0]), y + .4, Z(q[1])) for q in a] + [(X(q[0]), y + .4, Z(q[1])) for q in b]
    o = _mesh('ar', V, [(i, (i + 1) % 20, 20 + (i + 1) % 20, 20 + i) for i in range(20)], m)
    sol = o.modifiers.new('s', 'SOLIDIFY'); sol.thickness = .0004; return o

def build_all():
    materials()
    W_ = lambda n, a, b, sd, **k: wornH('clw_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b0ad9e', edge=1.6, scratch=.9, dirt=.8, patch=.6, pits=.3, rust=.1), **k}, seed=sd)
    G_ = dict(edge=0, scratch=0, dirt=0, patch=0)
    M['olv'] = W_('olv', '#5a5f3e', '#4b5034', 83401, metal=.25, rough=.55, wear='#c2c2b0', edge=1.8, scratch=1.2, dirt=.9, patch=.8)
    M['olv2'] = W_('olv2', '#555a3a', '#474b31', 83402, metal=.2, rough=.6, wear='#a8a894', edge=1.2, dirt=1.0)
    M['stl'] = W_('stl', '#7a7c7e', '#5e6062', 83403, metal=.95, rough=.34, wear='#cfd0d0', edge=1.6, scratch=1.0, dirt=.9, pits=.6)
    M['st2'] = W_('st2', '#8c8e90', '#6c6e70', 83404, metal=.95, rough=.3, wear='#dcdcdc', edge=1.4, scratch=.8)
    M['dk'] = W_('dk', '#2c2e2c', '#222422', 83405, metal=.6, rough=.5, wear='#5c5e5a', edge=.8)
    M['blk'] = W_('blk', '#121312', '#0c0d0c', 83406, metal=.4, rough=.6, wear='#333432', edge=.3)
    M['edg'] = W_('edg', '#c8c8be', '#b4b4aa', 83407, metal=.6, rough=.35, edge=.3, scratch=.2)
    M['brz'] = W_('brz', '#6e5a40', '#56462f', 83408, metal=.9, rough=.4, wear='#b09a70', edge=1.2)
    M['wht'] = W_('wht', '#d8d8cc', '#c8c8bc', 83409, metal=.1, rough=.5, **G_)
    M['cop'] = W_('cop', '#b8683a', '#9a522a', 83410, metal=1.0, rough=.3, wear='#e8a070', edge=.8)
    M['msh'] = W_('msh', '#3a3c3a', '#2a2c2a', 83411, metal=.7, rough=.45, **G_)
    O = {}
    for n, f in (('Housing', build_housing), ('Rail', build_rail), ('Window', build_window), ('Tube', build_tube), ('Frame', build_frame), ('Hammer', build_hammer),
                 ('Cylinder', build_cylinder), ('Guard', build_guard), ('Grip', build_grip)): O[n] = f(); O[n].name = n
    tg = sm([(795, 522), (815, 520), (822, 540), (808, 565), (790, 582), (775, 584), (790, 560), (800, 540)], 0, 3)
    tp = [cast(tg, 3.2, 1.2, M['stl'], r=1.4)]
    for s in (1, -1):
        for k in range(3): tp.append(ln(RP([(800 + 3 * k, 545 + 9 * k), (808 + 3 * k, 548 + 9 * k)], 3.3), s, 3.3, M['blk'], .25))
    O['Trigger'] = join('Trigger', [o for o in tp if o]); O['Trigger'].name = 'Trigger'
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    print('SIGHT', round(xs(140, 340), 1), round(zs(140, 340), 1), 'REAR', round(xs(900, 345), 1), round(zs(900, 345), 1), 'GRIP', round(xs(930, 520), 1), round(zs(930, 520), 1))
    tri_report(O)
    return finish(O, 'Utilitarian', {}, {'Cylinder': P3(*R_(785, 420, 0)), 'Trigger': P3(*R_(805, 522, 0)), 'Hammer': P3(*R_(885, 365, 0))})
