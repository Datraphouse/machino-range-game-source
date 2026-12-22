_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'refcam', 'aen_vp.py'), encoding='utf8').read().split('if __name__')[0]); BV_ = PY0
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

# AETHER-9 parts (exec'd by build_aen.py; game id ae9). Traced on Common Grade/Journey Starter.jpg through refcam/aen_vp.py. Bore (front pin) z = 0, x = 0, rear = -x, near flank = +y.
# Ref parts: two brushed hollow front loops, slate top cover + receiver, brushed steel slide with rounded nose, red-dot optic (hood, glass, cyan reticle, pill button, rear riser),
# brushed side plate with screw, round slate barrel shroud with 7 holes + hex nose cap + pin, brushed lower rail with 4 windows, cyan light strips,
# frame with ledge, slide-stop button in a notch, angular trigger guard, steel trigger, textured grip panels, mag release, flared mag base with steel insert. Moving: Slide, Trigger, Mag.

def circ_px(cx, cy, r, n=16): return [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)]

def loop8(x0, x1, ry, rz, iy, iz, m, zc, k=.3):                 # hollow loop facing forward: outer octagon shell with the inner opening cut through
    o = loft8([(x0, ry - 1.5, rz - 1.5), (x0 - 1.5, ry, rz), (x1 + 1.5, ry, rz), (x1, ry - 1.5, rz - 1.5)], m, zc, k)
    cut(o, loft8([(x0 + 4, iy, iz), (x1 - 4, iy, iz)], m, zc, k)); return o

def build_loops():
    S, S2 = M['brs'], M['st2']; p = []
    p.append(loop8(14.0, 5.0, 20.0, 33.0, 13.0, 26.0, S, 11.0))
    p.append(loop8(6.0, -7.0, 22.0, 38.0, 15.0, 30.0, S, 18.0))
    for z in (44.5, -22.5): p.append(octo(5.5, 4.5, 18.0, 1.5, 18.0, 1.5, M['dk'], z))          # seam shim between the loops
    p.append(octo(4.0, -8.0, 6.0, 3.0, 6.0, 3.0, S2, 52.0))                                     # top tie into the cover
    return J('Loops', [o for o in p if o])

def build_receiver():
    S, B, D, C, E = M['slt'], M['blk'], M['dk'], M['cyn'], M['edg']; Y = 17.0; p = []
    RC = [(120, 192, 1), (200, 184), (470, 182), (620, 186), (760, 194), (830, 205), (1062, 204), (1088, 216), (1097, 240), (1095, 300), (1090, 345), (1080, 404),
          (1055, 416), (900, 432), (760, 448), (722, 450), (722, 300), (480, 272), (470, 345), (120, 350)]
    o = cS(RC, Y, Y, 5.0, S, r=4); p.append(o)
    for s in (1, -1):
        p.append(ln(RP([(470, 184), (488, 230), (505, 262), (480, 272)], Y), s, Y, B, .45))                                   # cover / receiver seam
        p.append(ln(RP([(722, 450), (900, 434), (1055, 418)], Y), s, Y, B, .5))                                                # receiver / frame ledge
        p.append(plt(RP([(459, 325), (466, 322), (488, 286), (481, 284)], Y + .6), s, Y + .7, C, .5))                           # cyan strips
        p.append(plt(RP([(1084, 271), (1098, 271), (1098, 322), (1084, 322), (1086, 314), (1092, 314), (1092, 279), (1086, 279)], Y + .3), s, Y + .4, C, .5))
        p.append(plt(RP([(738, 392), (791, 391), (791, 399), (738, 400)], Y + .6), s, Y + .7, C, .5))
        p.append(plt(RP([(730, 386), (800, 384), (800, 404), (730, 406)], Y + .2), s, Y + .3, B, .3))                          # strip bezel
        p.append(plt(RP([(866, 368), (941, 366), (941, 428), (866, 430)], Y + .2), s, Y + .3, B, .3))                          # slide-stop notch
        for a, b in ((140, 205), (300, 196), (440, 196)): p += scr(a, b + 20, Y, s, 1.8)
        p.append(ln(RP([(140, 330), (470, 326)], Y), s, Y, B, .35))                                                            # cover lower lip
        p.append(ln(RP([(480, 276), (722, 304)], Y + .4), s, Y + .4, E, .3))
    p.append(tfit('AETHER-9', (813, 326), (976, 318), Y + .2, 1, M['wht'], 26))                                              # stamped name
    for q in ([(775, 300), (790, 322), (783, 344), (772, 322)], [(790, 322), (808, 304), (796, 330)], [(760, 304), (774, 322), (764, 330)]):
        p.append(plt(RP(q, Y + .2), 1, Y + .3, M['wht'], .3))                                                                 # wing emblem
    return J('Receiver', [o for o in p if o])

def build_slide():
    S, B, E = M['brs'], M['blk'], M['edg']; Y = 17.6; p = []
    SL = [(762, 197, 1), (830, 205), (1062, 202), (1086, 214), (1098, 238), (1095, 268), (1000, 272), (900, 262), (852, 250), (822, 228)]
    o = cS(SL, Y, Y, 4.0, S, r=5); p.append(o)
    for s in (1, -1):
        for k in range(7): p.append(ln(RP([(1000 + 12 * k, 232), (1000 + 12 * k, 262)], Y), s, Y, B, .45))                     # rear serrations
        p.append(ln(RP([(860, 250), (1000, 266), (1094, 264)], Y), s, Y, E, .25))
    p.append(octo(-202, -296, 3.0, 1.0, 3.0, 1.0, M['dk'], 61.5))                                                            # top rib
    return J('Slide', [o for o in p if o])

def build_optic():
    S, B, D, C, G = M['slt'], M['blk'], M['dk'], M['cyn'], M['gls']; Y = 13.0; p = []
    p.append(cS([(822, 212), (830, 120), (845, 100), (895, 98), (913, 110), (913, 214)], Y, Y, 3.0, D, r=4))                   # hood
    hx0, hx1 = xat(830, 150, 0), xat(905, 150, 0)
    p.append(cR([(822, 200), (1060, 190), (1062, 216), (822, 220)], Y - 2, Y - 2, 3.0, D, r=3))                                # base plate
    p.append(cS([(1010, 168), (1048, 166), (1063, 180), (1063, 214), (1010, 214)], Y - 1, Y - 1, 3.0, D, r=3))                   # rear riser
    p.append(cR([(913, 182), (1010, 178), (1010, 210), (913, 212)], Y - 1, Y - 1, 2.5, S, r=3))                                # emitter housing
    for s in (1, -1):
        p.append(plt(RP([(831, 112), (902, 110), (902, 182), (831, 184)], Y + .1), s, Y + .2, G, .4))                         # glass
        p.append(cq([(919, 179), (976, 177), (976, 206), (919, 207)], Y + 1, Y + 1, .8, B, r=8))                               # pill button
        p.append(ln(RP([(947, 180), (947, 204)], Y + 1.6), s, Y + 1.6, M['edg'], .3))
        p += scr(990, 196, Y - .5, s, 1.6) + scr(1030, 200, Y - 1, s, 1.6)
    p.append(plt(RP([(880, 128), (893, 158), (867, 158)], Y + .5), 1, Y + .6, C, .5))                                        # cyan reticle
    return J('Optic', [o for o in p if o])

def build_plate():
    S, B = M['brs'], M['blk']; Y = 17.8; p = []
    BP = [(478, 272), (722, 300), (722, 345), (700, 420), (650, 470), (610, 500), (570, 530), (520, 545), (470, 545)]
    p.append(cR(BP, Y, Y, 2.5, S, r=4))
    for s in (1, -1):
        p.append(yc(*R_(605, 490, Y + .3), 7.5, s, Y - .5, Y + 1.4, M['st2'], 24)); p.append(yc(*R_(605, 490, Y + 1.2), 4.2, s, Y + 1.0, Y + 2.0, M['edg'], 18))
        p.append(yc(*R_(605, 490, Y + 1.8), 1.5, s, Y + 1.6, Y + 2.4, B, 6))
        p.append(yc(*R_(729, 433, Y), 2.6, s, Y - .5, Y + .8, B, 16)); p.append(yc(*R_(1010, 432, Y - 1), 2.0, s, Y - 1.5, Y - .2, B, 14))
    return J('Plate', [o for o in p if o])

def build_shroud():
    S, S2, B, C, E = M['slt'], M['brs'], M['blk'], M['cyn'], M['edg']; p = []
    zc = 7.0
    o = loft8([(-12.5, 18.0, 18.5), (-14.5, 21.0, 20.5), (-98.0, 21.0, 20.5), (-112.0, 18.5, 17.0), (-120.0, 12.0, 10.0)], S, zc, .36); p.append(o)
    for cx, cy in ((325, 417), (370, 407), (412, 403), (305, 466), (351, 458), (394, 452), (436, 446)):
        cut(o, yprism(Qy(circ_px(cx, cy, 14.5), 18.0), 6.0, 30.0, B))
        p.append(drum(xat(cx, cy, 10) + 2, xat(cx, cy, 10) - 2, 1.0, B, zc, 6) if False else None)
    p.append(octo(0.0, -13.0, 16.0, 17.5, 19.0, 20.5, S2, zc, .45))                                                           # hex nose cap
    p.append(drum(4.0, -1.0, 4.2, M['st2'], 0.0, 20)); p.append(drum(5.0, 3.5, 2.4, B, 0.0, 12))                               # front pin
    for s in (1, -1):
        p.append(plt(RP([(184, 372), (192, 370), (204, 410), (196, 413)], 19.5), s, 19.6, C, .5))                              # cyan strips on the nose
        p.append(plt(RP([(200, 500), (207, 498), (210, 518), (203, 520)], 19.0), s, 19.1, C, .5))
    p.append(ann(-14.0, -16.5, 18.0, 21.6, M['dk'], zc, 8, .4))                                                               # cap seam ring
    return J('Shroud', [o for o in p if o])

def build_rail():
    S, B, D = M['brs'], M['blk'], M['dk']; Y = 16.0; p = []
    RL = [(150, 528, 1), (250, 518), (470, 478), (540, 470), (580, 480), (585, 520), (565, 552), (350, 588), (200, 592), (150, 575)]
    o = cS(RL, Y, Y, 3.0, S, r=4); p.append(o)
    for W in ([(225, 532), (318, 520), (318, 560), (232, 568), (222, 550)], [(334, 517), (394, 507), (394, 551), (334, 561)],
              [(406, 504), (462, 494), (462, 541), (406, 551)], [(478, 490), (528, 482), (528, 526), (478, 535)]):
        cut(o, yprism(holeQ(W, Y), -40, 40, B))
        for s in (1, -1): p.append(ln(RP(W + [W[0]], Y), s, Y, M['edg'], .3))
    return J('Rail', [o for o in p if o])

def build_frame():
    S, B, D, E = M['slt'], M['blk'], M['dk'], M['edg']; Y = 15.5; p = []
    FR = [(600, 522), (650, 482), (700, 462), (722, 452), (900, 436), (1050, 420), (1094, 346), (1091, 367), (1054, 411), (1035, 455), (1026, 486),
          (900, 520), (860, 560), (838, 520), (820, 500), (700, 505), (640, 508)]
    p.append(cS(FR, Y, Y, 4.0, S, r=4))
    GD = [(572, 532), (605, 590), (646, 654), (720, 650), (862, 614), (858, 594), (820, 600), (665, 624), (616, 540), (600, 525)]
    p.append(cS(GD, 12.0, 12.0, 3.0, S, r=4))
    for s in (1, -1):
        p.append(ln(RP([(650, 486), (700, 470), (722, 460), (840, 446)], Y), s, Y, B, .35))
        p.append(cq([(875, 374), (935, 372), (935, 414), (875, 416)], 15.0, 15.0, 1.2, M['brs'], r=4))                          # slide stop (mirrored)
        for k in range(5): p.append(ln(RP([(886 + 10 * k, 380), (886 + 10 * k, 408)], 16.4), s, 16.4, B, .3))
        p.append(pock(None, [(700, 486), (840, 470), (845, 492), (705, 500)], Y, .6, s, D) if False else None)
    return J('Frame', [o for o in p if o])

def build_grip():
    G, R, B, D, S = M['slt'], M['rub'], M['blk'], M['dk'], M['brs']; Y = 15.0; p = []
    GP = [(860, 560), (900, 520), (1026, 486), (1040, 500), (1079, 580), (1090, 690), (1094, 780), (1080, 790), (880, 808), (870, 760), (862, 690), (855, 615)]
    p.append(cS(GP, Y, Y, 5.0, G, r=6))
    for s in (1, -1):
        GA = [(870, 632), (940, 604), (988, 640), (998, 700), (990, 782), (882, 796), (874, 720)]
        GB = [(1000, 540), (1040, 522), (1080, 584), (1088, 700), (1085, 760), (1050, 768), (1040, 700), (1004, 600)]
        for P_ in (GA, GB):
            p.append(cR(P_, Y + 1.2, Y + 1.2, .8, R, r=5))
            for k in range(6):
                a = P_[0][1] + (P_[-1][1] - P_[0][1]) * 0 + 24 * k
                p.append(ln(RP([(min(q[0] for q in P_) + 8, min(q[1] for q in P_) + 20 + 26 * k), (max(q[0] for q in P_) - 10, min(q[1] for q in P_) + 14 + 26 * k)], Y + 2.1), s, Y + 2.1, B, .25))
        p.append(cq([(885, 563), (932, 561), (935, 606), (888, 608)], 16.0, 16.0, 1.0, S, r=4))                                # mag release
        for k in range(5): p.append(ln(RP([(892 + 8 * k, 568), (892 + 8 * k, 602)], 17.2), s, 17.2, B, .25))
        p.append(ln(RP([(1050, 740), (1072, 726), (1080, 736)], Y + 2.2), s, Y + 2.2, M['edg'], .3))
    return J('Grip', [o for o in p if o])

def build_mag():
    S, B, D, E = M['slt'], M['blk'], M['dk'], M['brs']; Y = 16.0; p = []
    MB = [(866, 800), (1084, 786), (1088, 820), (1080, 848), (966, 866), (872, 858), (864, 832)]
    p.append(cS(MB, Y, Y, 3.0, D, r=4))
    p.append(cS([(880, 790), (1070, 778), (1072, 792), (882, 804)], 12.0, 12.0, 1.5, D, r=2))                                  # mag body lip
    for s in (1, -1):
        p.append(plt(RP([(1000, 800), (1068, 790), (1070, 806), (1002, 816)], Y + .2), s, Y + .3, E, .8))                       # steel insert
        for k in range(14): p.append(ln(RP([(876 + 8 * k, 836), (880 + 8 * k, 852)], Y), s, Y, B, .3))                           # knurl
    return J('Mag', [o for o in p if o])

def build_all():
    materials()
    W_ = lambda n, a, b, sd, **k: wornH('aen_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#a9a69c', edge=1.1, scratch=.3, dirt=.45, patch=.3, pits=.0, rust=.0), **k}, seed=sd)
    G_ = dict(edge=0, scratch=0, dirt=0, patch=0)
    M['slt'] = W_('slt', '#46525c', '#3c4750', 82401, metal=.3, rough=.5, wear='#9aa3ab', edge=1.2, scratch=.5, dirt=.5)
    M['brs'] = W_('brs', '#a3a7aa', '#8d9194', 82402, metal=1.0, rough=.28, wear='#d0d2d4', edge=.8, scratch=1.0, dirt=.3)
    M['st2'] = W_('st2', '#8a8e92', '#74787c', 82403, metal=.95, rough=.32, wear='#c8c9ca', edge=1.0, scratch=.6)
    M['dk'] = W_('dk', '#2c3238', '#252a30', 82404, metal=.4, rough=.5, wear='#5e666e', edge=.8, dirt=.5)
    M['blk'] = W_('blk', '#111316', '#0c0e10', 82405, metal=.3, rough=.6, wear='#33363a', edge=.3)
    M['rub'] = W_('rub', '#1e2125', '#181b1e', 82406, metal=.05, rough=.82, wear='#4a4e54', edge=.5, dirt=.5)
    M['edg'] = W_('edg', '#b8bcc0', '#a6aaae', 82407, metal=.9, rough=.3, edge=.3, scratch=.1)
    M['wht'] = W_('wht', '#d8dadc', '#c8cacc', 82408, metal=.6, rough=.35, **G_); M['cyn'] = W_('cyn', '#40f0ff', '#30e0f0', 82409, metal=.1, rough=.2, **G_)
    M['gls'] = W_('gls', '#1a2a2e', '#14222a', 82410, metal=.6, rough=.06, **G_)
    O = {}
    for n, f in (('Loops', build_loops), ('Receiver', build_receiver), ('Slide', build_slide), ('Optic', build_optic), ('Plate', build_plate), ('Shroud', build_shroud),
                 ('Rail', build_rail), ('Frame', build_frame), ('Grip', build_grip), ('Mag', build_mag)): O[n] = f(); O[n].name = n
    tg = sm([(778, 482), (812, 478), (818, 500), (800, 530), (782, 565), (770, 590), (752, 588), (758, 560), (772, 525), (780, 500)], 0, 3)
    O['Trigger'] = join('Trigger', [cast(tg, 3.2, 1.2, M['brs'], r=1.4)]); O['Trigger'].name = 'Trigger'
    print('SIGHT', round(xat(880, 145, 0), 1), round(zc_(880, 145), 1))
    tri_report(O)
    return finish(O, 'Aether', {}, {'Mag': P3(*R_(975, 800, 0)), 'Trigger': P3(*R_(790, 480, 0)), 'Slide': P3(*R_(950, 230, 0))})
