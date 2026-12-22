# BATTERIZER parts (exec'd by build_cgu.py; game id cgu). Traced on Common Grade/Batterizer.jpg through refcam/cgu_vp.py. Bore z = 0 (photo y 360), muzzle x = 0 (photo x 28), rear = -x, near flank = +y.
# Ref parts: copper muzzle (front ring, slotted cage, coil spring inside, rear collar), olive receiver with 4 ribbed black cooling pads + gear badge, top picatinny rail on a thick plate,
# piston tube + stamped handguard strip, open coil chamber (wire hoop, 2 mesh caps, copper coil), cyan light slot, charging lever, dark rear frame, tube stock + rubber butt + lower bar,
# lower arm with MODEL stamp + steel foregrip caps, mag-well column with a warning triangle, tan wrapped grip, battery-pack magazine (LEDs, SN plate, end cells, rollers, braided cables).
# Moving: Magazine (battery + cables), Trigger, Charger.
_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'refcam', 'cgu_vp.py'), encoding='utf8').read().split('if __name__')[0]); BV_ = PY0
for _k in ('photo_kit', 'cast_kit', 'mould_kit'): exec(open(os.path.join(_d, _k + '.py'), encoding='utf8').read())
def sm(P_, y, d=5): return ro(RP(P_, y), d, 3)
def ann(x0, x1, r0, r1, m, z=0.0, n=44, e=.8): return xtube('an', [(U(x0), r0), (U(x0), r1 - e), (U(x0 - e), r1), (U(x1 + e), r1), (U(x1), r1 - e), (U(x1), r0), (U(x0), r0)], 0, Vz(z), m, n)
def drum(x0, x1, r, m, z=0.0, n=44, e=.8): return xtube('dr', [(U(x0), 0), (U(x0), r - e), (U(x0 - e), r), (U(x1 + e), r), (U(x1), r - e), (U(x1), 0)], 0, Vz(z), m, n)
def at3(x, y, z): return Vector((X(U(x)), y, Z(Vz(z))))
def helix(xa, xb, r, zc, pitch, wr, m, ph=0.0, k=12, yc_=0.0):
    n = int(abs(xa - xb) / pitch * k); P_ = [at3(xa + (xb - xa) * i / n, yc_ + r * math.cos(ph + 2 * math.pi * i / k), zc + r * math.sin(ph + 2 * math.pi * i / k)) for i in range(n + 1)]
    return mat(tube_path('hx', P_, wr, m, 5), m)
def scr(px, py, y, s, r=2.6, m=None):                                       # slotted screw head on the flank
    q = R_(px, py, y); m = m or M['st2']; return [yc(q[0], q[1], r, s, y - .8, y + .7, m, 16), yc(q[0], q[1], r * .42, s, y + .2, y + .95, M['blk'], 6)]
def vtun(o, pts, yn):                                                       # tunnel along the photo camera's rays
    import bmesh as _bm
    V = [V3(*R_(a, b, yn), yn) for a, b in pts] + [V3(*R_(a, b, -yn), -yn) for a, b in pts]; n = len(pts)
    F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n))[::-1], tuple(range(n, 2 * n))]
    me = bpy.data.meshes.new('vt'); me.from_pydata(V, [], F); t = bpy.data.objects.new('vt', me); bpy.context.collection.objects.link(t)
    b = _bm.new(); b.from_mesh(me); _bm.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); cut(o, t)

XB = xat(262, 360, 0)                                                       # receiver front face (muzzle collar ends here)

def build_barrel():
    C, C2, D, B, S = M['cu'], M['cu2'], M['dk'], M['blk'], M['st2']; p = []
    xr, xg, x1 = xat(80, 360, 0), xat(88, 360, 0), XB
    p += [ann(-1.5, xr, 9.0, 22.4, C, 0, 56, 1.6), ann(-1.0, -40, 7.0, 9.2, B, 0, 28, .3), drum(-38, -42, 9.2, B, 0, 28)]           # front ring with a real bore
    p += [ann(-6, -8, 20.0, 22.6, C2, 0, 56, .3), ann(xr - 9, xr - 11, 20.0, 22.6, C2, 0, 56, .3)]                                 # turned grooves
    p += [drum(xr, xg, 19.4, C2, 0, 48, .6)]                                                                                     # neck groove
    cg = ann(xg, x1 + 22, 15.5, 20.8, C, 0, 56, 1.2)
    xw0, xw1 = xat(106, 358, 20), xat(214, 358, 20)
    for zz in (0.0,): cut(cg, gbox('wn', xw0, xw1, -40, 40, -12.5, 12.5))                                                       # slotted cage windows (both flanks)
    p.append(cg)
    p += [helix(xw0 + 2, xw1 - 2, 14.2, 0, 13.0, 2.6, C, 0, 18), drum(xg - 2, x1 + 20, 8.2, M['stl'], 0, 32, .6)]               # coil spring round a steel core
    p += [ann(x1 + 22, x1 + 1, 12.0, 21.6, C, 0, 56, 1.4), ann(x1 + 14, x1 + 12.5, 20.8, 21.9, C2, 0, 56, .3)]                    # rear collar
    for a in range(6):                                                                                                         # face vent holes round the bore
        t = a * math.pi / 3 + .3; p.append(mat(tube_path('vh', [at3(.4, 15.5 * math.cos(t), 15.5 * math.sin(t)), at3(-3, 15.5 * math.cos(t), 15.5 * math.sin(t))], 1.5, B, 8), B))
    for s in (1, -1):
        q = R_(88, 357, 21); p.append(yc(q[0], q[1], 1.6, s, 19.5, 22.6, B, 8))
    return J('Barrel', [o for o in p if o])

def build_rail():
    D, B, G, S, E = M['dk'], M['blk'], M['olv'], M['st2'], M['edg']; p = []
    p.append(cq([(98, 212, 1), (108, 204, 1), (122, 183, 1), (840, 184), (846, 198), (858, 214), (102, 216, 1)], 13, 13, 3.0, D, r=2))           # thick rail plate
    p.append(cq([(212, 186), (842, 183), (842, 190), (212, 193)], 9, 9, 1.0, D, r=1))                                             # rail spine
    x = 214
    while x < 838:
        p.append(cq([(x, 180), (x + 9, 180), (x + 9, 187), (x, 187)], 10.5, 10.5, 1.4, D, r=1)); x += 14.5                         # picatinny teeth
    PL = [(106, 229, 1), (236, 231), (236, 263), (470, 263), (470, 234), (526, 234), (560, 240), (610, 236), (720, 232), (720, 272), (470, 274), (305, 282), (205, 279), (150, 270, 1)]
    p.append(cq([(104, 216, 1), (720, 214), (720, 227), (104, 229, 1)], 11, 11, 1.6, G, r=2))                                      # thin bar under the rail
    o = cR(PL, 15, 15, 4.0, G, r=3); p.append(o)
    zt = zat(350, 247, 15); xt0, xt1 = xat(230, 247, 15), xat(470, 247, 15)
    p += [drum(xt0, xt1, 7.0, S, zt, 36, .8), drum(xt0 + 1, xt0 - 6, 7.6, D, zt, 36, .6), drum(xt1 + 8, xt1, 7.8, D, zt, 36, .6)]  # piston tube + end caps
    for k in range(5): p.append(ann(xt0 - 40 - 32 * k, xt0 - 43 - 32 * k, 6.6, 7.6, D, zt, 32, .3))
    for s in (1, -1):
        p += [tfit('MODEL: C-GUTIL', (472, 252), (545, 249), 15, s, M['ink'], 9), tfit('MASS-PROD MM', (472, 266), (540, 264), 15, s, M['ink'], 9)]
        p += scr(213, 205, 13, s) + scr(820, 202, 13, s) + scr(290, 268, 15, s, 3.0)
        p += [ln(RP([(116, 216), (862, 212)], 13), s, 13, E, .3), ln(RP([(110, 228), (700, 224)], 15), s, 15, B, .35)]
        p.append(plt(RP([(520, 232), (536, 231), (537, 245), (521, 246)], 15), s, 15.05, M['ink'], .3))
    return J('Rail', [o for o in p if o])

def build_body():
    G, D, B, E, P_ = M['olv'], M['dk'], M['blk'], M['edg'], M['pad']; Y = 21.0; p = []
    BD = [(262, 298, 1), (274, 285), (410, 283), (700, 281), (705, 300), (705, 414), (600, 415), (560, 415), (262, 414, 1)]
    o = cR(BD, Y, Y, 6.0, G, r=4); p.append(o)
    p.append(cR([(222, 290), (262, 286), (262, 305), (232, 310)], 10, 10, 2.5, G, r=3)); p.append(cR([(222, 395), (262, 392), (262, 410), (232, 412)], 10, 10, 2.5, G, r=3))   # front ears
    PX = [(272, 350), (352, 430), (432, 500), (502, 565)]
    for a, b in PX:
        pd = cq([(a, 296), (b, 294), (b + 2, 300), (b + 2, 396), (b, 402), (a, 404), (a - 2, 398), (a - 2, 302)], Y + 3.5, Y + 3.5, 3.2, P_, r=6)
        p.append(pd)
        for s in (1, -1):
            for k in range(11):
                yy = 306 + k * 8.6
                for xa, xb in ((a + 2, a + 13), (b - 13, b - 2)): p.append(plt(RP([(xa, yy), (xb, yy), (xb, yy + 3.4), (xa, yy + 3.4)], Y + 3.5), s, Y + 3.55, B, .4))
            p.append(ln(RP([(a + 16, 300), (b - 16, 300)], Y + 3.5), s, Y + 3.5, E, .25))
    for s in (1, -1):
        p += pock(o, [(574, 292), (700, 290), (700, 404), (574, 406)], Y, 1.2, s, G)
        q = R_(634, 336, Y); p += [yc(q[0], q[1], 11.5, s, Y - .5, Y + .25, M['wht'], 8), yc(q[0], q[1], 7.0, s, Y - .2, Y + .4, G, 24), yc(q[0], q[1], 3.2, s, Y, Y + .5, M['wht'], 16)]   # gear badge
        for t in range(8):
            aa = t * math.pi / 4; p.append(plt([(q[0] + 10.5 * math.cos(aa) + 2.2 * math.sin(aa), q[1] + 10.5 * math.sin(aa) - 2.2 * math.cos(aa)), (q[0] + 14 * math.cos(aa) + 2.2 * math.sin(aa), q[1] + 14 * math.sin(aa) - 2.2 * math.cos(aa)), (q[0] + 14 * math.cos(aa) - 2.2 * math.sin(aa), q[1] + 14 * math.sin(aa) + 2.2 * math.cos(aa)), (q[0] + 10.5 * math.cos(aa) - 2.2 * math.sin(aa), q[1] + 10.5 * math.sin(aa) + 2.2 * math.cos(aa))], s, Y + .3, M['wht'], .25))
        p += [ln(RP([(270, 288), (700, 286)], Y), s, Y, B, .4), ln(RP([(270, 408), (700, 406)], Y), s, Y, B, .4), ln(RP([(568, 290), (568, 406)], Y), s, Y, B, .35)]
        p += scr(240, 298, 10, s, 3.2) + scr(240, 401, 10, s, 3.2) + scr(585, 300, Y, s) + scr(690, 398, Y, s) + scr(585, 398, Y, s)
        p.append(plt(RP([(660, 380), (690, 378), (691, 384), (661, 386)], Y - 1.2), s, Y - 1.15, M['org'], .3))
    return J('Body', [o for o in p if o])

def build_coil():
    C, C2, D, B, S, G = M['cu'], M['cu2'], M['dk'], M['blk'], M['st2'], M['olv']; p = []
    zc = zat(878, 250, 0); xa, xb = xat(850, 250, 0), xat(905, 250, 0)
    p += [helix(xa, xb, 11.0, zc, 3.4, 1.6, C, 0, 14), drum(xa + 2, xb - 2, 8.6, C2, zc, 32), drum(xat(680, 250, 0), xb, 6.0, D, zc, 28)]   # copper coil on a core
    for s in (1, -1):
        P_ = [at3(*q) for q in [(xat(560, 216, 14), 14 * s, zat(560, 216, 14)), (xat(700, 206, 14), 14 * s, zat(700, 206, 14)), (xat(880, 210, 14), 14 * s, zat(880, 210, 14)), (xat(902, 228, 14), 14 * s, zat(902, 228, 14)), (xat(908, 262, 14), 14 * s, zat(908, 262, 14))]]
        p.append(mat(tube_path('hp', P_, 2.4, S, 10), S))                                                                                      # wire hoop over the chamber
    for CP in ([(680, 206), (742, 200), (754, 214), (754, 266), (692, 270), (680, 254)], [(783, 216), (842, 212), (854, 226), (852, 274), (792, 274), (783, 262)]):
        o = cR(CP, 16, 16, 3.0, S, r=4); p.append(o)
        a0, b0 = min(q[0] for q in CP) + 6, max(q[0] for q in CP) - 6; c0, d0 = min(q[1] for q in CP) + 6, max(q[1] for q in CP) - 6
        for s in (1, -1):
            p += pock(o, [(a0, c0), (b0, c0), (b0, d0), (a0, d0)], 16, 2.0, s, B)
            for k in range(-6, 7):                                                                                                         # woven mesh
                t0, t1 = (a0 + (b0 - a0) * max(0, k) / 6, c0 + (d0 - c0) * max(0, -k) / 6), (a0 + (b0 - a0) * min(6, 6 + k) / 6, d0 - (d0 - c0) * max(0, k) / 6)
                p.append(ln(RP([t0, (t1[0], d0 - (d0 - c0) * max(0, k) / 6 if False else t1[1])], 14.5), s, 14.5, S, .45))
                u0, u1 = (b0 - (b0 - a0) * max(0, k) / 6, c0 + (d0 - c0) * max(0, -k) / 6), (b0 - (b0 - a0) * min(6, 6 + k) / 6, t1[1])
                p.append(ln(RP([u0, u1], 14.5), s, 14.5, S, .45))
    for xp in (668, 770, 862):
        p.append(cq([(xp - 5, 214), (xp + 5, 214), (xp + 5, 280), (xp - 5, 280)], 15, 15, 1.5, G, r=2))                                        # chamber posts
    p.append(cq([(660, 262), (905, 258), (905, 282), (660, 284)], 17, 17, 2.5, G, r=3))                                                     # chamber floor
    return J('Coil', [o for o in p if o])

def build_receiver():
    G, D, B, E = M['olv'], M['dk'], M['blk'], M['edg']; Y = 22.0; p = []
    LR = [(700, 282), (905, 268), (908, 398), (860, 398), (834, 398), (777, 398), (770, 414), (700, 414)]
    o = cR(LR, Y, Y, 6.5, G, r=4); p.append(o)
    p.append(cR([(905, 212), (964, 212), (968, 388), (950, 398), (905, 398)], 20, 20, 5.0, D, r=4))                            # rear frame
    p.append(cR([(938, 216), (1012, 214), (1014, 300), (962, 304), (940, 300)], 17, 17, 4.0, G, r=3))                                          # rear block
    p.append(cq([(690, 328), (760, 326), (770, 348), (760, 370), (690, 372)], Y + 2, Y + 2, 3.0, G, r=8))                                  # pivot housing
    p.append(cq([(860, 392), (936, 390), (950, 408), (870, 412)], 16, 16, 3.0, D, r=3))                                                     # grip seat
    p.append(cq([(772, 442), (884, 438), (886, 460), (776, 462)], 6, 6, 1.6, D, r=2))                                                       # trigger guard bar
    for s in (1, -1):
        p += pock(o, [(764, 300), (848, 298), (848, 318), (764, 320)], Y, 1.4, s, M['cyn'])                                                    # cyan light slot
        p.append(rim(sm([(764, 300), (848, 298), (848, 318), (764, 320)], Y, 4), s, Y - .1, .3))
        p += pock(o, [(778, 330), (848, 328), (850, 372), (780, 374)], Y, 1.0, s, G)                                                           # side panel
        p += [ln(RP([(808, 340), (808, 362)], Y - 1), s, Y - 1, B, .4), ln(RP([(818, 350), (838, 350)], Y - 1), s, Y - 1, B, .4), ln(RP([(828, 342), (828, 360)], Y - 1), s, Y - 1, B, .4)]
        q = R_(799, 357, Y); p += [yc(q[0], q[1], 7.8, s, Y - 1, Y + 1.8, D, 26), yc(q[0], q[1], 5.4, s, Y + 1, Y + 2.4, M['st2'], 26), yc(q[0], q[1], 1.6, s, Y + 2, Y + 2.8, B, 8)]   # selector knob
        q = R_(722, 349, Y + 2); p += [yc(q[0], q[1], 6.5, s, Y + 1, Y + 4.6, D, 24), yc(q[0], q[1], 3.0, s, Y + 3, Y + 5, M['st2'], 16)]
        p += [tfit('SRG 30 CTMN 48', (840, 290), (910, 286), Y, s, M['ink'], 8), plt(RP([(790, 322), (836, 320), (836, 326), (790, 328)], Y), s, Y + .05, M['org'], .3)]
        p += scr(892, 284, Y, s) + scr(892, 380, Y, s) + scr(918, 230, 20, s) + scr(983, 290, 17, s)
        p += [ln(RP([(712, 300), (900, 290)], Y), s, Y, B, .4), ln(RP([(712, 395), (760, 380)], Y), s, Y, B, .4)]
        p.append(plt(RP([(1000, 260), (1008, 258), (1008, 286), (1000, 288)], 17), s, 17.05, D, .3))
    return J('Receiver', [o for o in p if o])

def build_arm():
    G, D, B, E, S = M['olv'], M['dk'], M['blk'], M['edg'], M['st2']; Y = 19.0; p = []
    AR = [(300, 414), (560, 414), (772, 414), (778, 445), (792, 452), (790, 465), (775, 478), (778, 520), (764, 540), (753, 560), (748, 600), (725, 608), (605, 610), (600, 580), (587, 560), (567, 540), (536, 520), (504, 500), (473, 480), (450, 470), (440, 466), (410, 465), (300, 463)]
    o = cR(AR, Y, Y, 6.0, G, r=4); p.append(o)
    p.append(cR([(118, 416, 1), (302, 414), (412, 465), (407, 481), (250, 492), (226, 500), (215, 512), (124, 512, 1)], 16, 16, 4.5, D, r=3))                      # dark lower block
    p.append(cq([(380, 405), (478, 404), (480, 440), (382, 442)], 12, 12, 2.5, S, r=3))                                                     # steel tab
    for zp, rr in ((440, 8.0), (488, 6.4)):
        zz = zat(185, zp, 0); p += [drum(xat(150, zp, 0), xat(225, zp, 0), rr, S, zz, 36, 1.0), ann(xat(170, zp, 0), xat(176, zp, 0), rr - 1, rr + .4, D, zz, 36, .3)]   # foregrip caps
    for s in (1, -1):
        p += [tfit('MODEL: C-GUTIL', (318, 446), (402, 443), Y - .3, s, M['ink'], 9), tfit('MASS-PROD DM', (568, 488), (652, 512), Y, s, M['ink'], 9)]
        p += [plt(RP([(520, 430), (560, 430), (560, 436), (520, 436)], Y), s, Y + .05, M['org'], .3)]
        T_ = [(665, 548), (680, 572), (650, 572), (665, 548)]; p.append(ln(RP(T_, Y), s, Y + .1, M['ink'], .45)); p.append(tfit('HIT DANGER', (650, 582), (680, 582), Y, s, M['ink'], 5))   # warning triangle
        p += [ln(RP([(560, 432), (766, 432)], Y), s, Y, B, .35)]
        p += scr(660, 470, Y, s, 3.4) + scr(700, 470, Y, s, 3.4) + scr(712, 530, Y, s, 2.6) + scr(624, 596, Y, s) + scr(712, 596, Y, s)
        p += pock(o, [(612, 535), (718, 535), (716, 602), (614, 602)], Y, 1.2, s, G)
    return J('Arm', [o for o in p if o])

def build_grip():
    D, T, B = M['dk'], M['tan'], M['blk']; Y = 15.0; p = []
    GR = [(860, 396), (936, 394), (956, 414), (962, 440), (978, 480), (990, 530), (996, 556), (896, 556), (886, 500), (876, 462), (862, 450)]
    o = cR(GR, Y, Y, 5.5, D, r=5); p.append(o)
    WR = [(870, 444), (962, 440), (994, 554), (898, 556)]
    w = cq(WR, Y + 1.6, Y + 1.6, 4.5, T, r=6); p.append(w)
    for s in (1, -1):
        def bl(u, v): return (WR[0][0] * (1 - u) * (1 - v) + WR[1][0] * u * (1 - v) + WR[2][0] * u * v + WR[3][0] * (1 - u) * v, WR[0][1] * (1 - u) * (1 - v) + WR[1][1] * u * (1 - v) + WR[2][1] * u * v + WR[3][1] * (1 - u) * v)
        for k in range(1, 12):                                                                                                     # diamond wrap pattern inside the wrap
            c = k / 6.0
            for sg in (1, -1):
                pts = [(u, (c - u) if sg > 0 else (u - c + 1)) for u in [i / 20 for i in range(21)]]
                pts = [bl(u, v) for u, v in pts if 0.04 <= v <= 0.96 and 0.04 <= u <= 0.96]
                if len(pts) > 1: p.append(ln(RP(pts, Y + 1.6), s, Y + 1.65, M['tn2'], .5))
    p.append(cq([(888, 554), (1006, 549), (1010, 592), (880, 594)], 17, 17, 3.0, D, r=3))                                         # grip base
    return J('Grip', [o for o in p if o])

def build_stock():
    G, D, B, S, R2 = M['olv'], M['dk'], M['blk'], M['st2'], M['grp']; p = []
    zt = zat(1030, 247, 0); x0, x1 = xat(1004, 247, 0), xat(1068, 247, 0)
    p += [drum(x0, x1, 15.0, G, zt, 44, 1.6), ann(x0 - 6, x0 - 9, 13.4, 14.6, D, zt, 44, .3), ann(x1 + 10, x1 + 7, 13.4, 14.6, D, zt, 44, .3)]
    p.append(cR([(1072, 212), (1102, 209), (1114, 224), (1114, 366), (1104, 374), (1072, 372)], 18, 18, 5.0, R2, r=5))                       # rubber butt
    p.append(cq([(1070, 222), (1100, 220), (1102, 362), (1072, 364)], 18.6, 18.6, 3.0, D, r=4))
    p.append(cR([(962, 320), (1068, 318), (1068, 368), (1030, 366), (1000, 358), (968, 362)], 10, 10, 3.0, G, r=3))                                     # lower bar
    p.append(cq([(1032, 330), (1080, 334), (1080, 346), (1034, 348)], 8, 8, 2.0, S, r=2))
    for s in (1, -1):
        p += [ln(RP([(1068, 236), (1098, 234)], 18.6), s, 18.6, B, .4) for _ in (0,)] + [ln(RP([(1068, 236 + 14 * k), (1098, 234 + 14 * k)], 18.6), s, 18.6, B, .4) for k in range(1, 6)]
        p += scr(1040, 324, 10, s, 2.4) + scr(960, 330, 10, s, 2.4)
    return J('Stock', [o for o in p if o])

def build_mag():
    K, D, B, S, G = M['olv2'], M['dk'], M['blk'], M['st2'], M['olv']; Y = 28.0; p = []
    BX = [(570, 614, 1), (600, 600), (1000, 600), (1006, 612), (1006, 748), (950, 756), (900, 760), (780, 762), (740, 772), (700, 779), (660, 786), (584, 790), (570, 778, 1)]
    o = cR(BX, Y, Y, 6.0, K, r=4); p.append(o)
    p.append(cq([(598, 584), (1000, 580), (1004, 602), (598, 606)], 26, 26, 3.0, D, r=3))                                         # top rail
    LM = cR([(576, 616), (718, 614), (720, 775), (660, 784), (588, 788), (576, 776)], Y + 2, Y + 2, 5.0, K, r=4); p.append(LM)                     # left module
    p.append(cq([(720, 642), (760, 642), (760, 762), (720, 762)], Y + 1, Y + 1, 2.0, B, r=3))                                       # dark recess
    RM = cR([(760, 612), (990, 610), (996, 618), (996, 748), (950, 756), (900, 762), (760, 762)], Y + 3, Y + 3, 5.0, K, r=4); p.append(RM)                     # right module
    for zz in (622, 688):                                                                                                       # end cells
        zc = zat(1020, zz, 0); p += [drum(xat(994, zz, 0), xat(1046, zz, 0), 15.5, S, zc, 40, 4.0), ann(xat(1004, zz, 0), xat(1008, zz, 0), 14.9, 16.1, D, zc, 40, .3)]
    for xr, yr in ((836, 766), (878, 764), (922, 755), (962, 743)):
        q = R_(xr, yr, 0); p += [yc(q[0], q[1], 10.0, s, 0, Y + 2, S, 30) for s in (1, -1)] + [yc(q[0], q[1], 6.0, s, Y + 1.5, Y + 3, D, 24) for s in (1, -1)]   # rollers
    for s in (1, -1):
        Ys = Y + 3
        p += [plt(RP([(884, 660), (1000, 656), (1000, 722), (886, 724)], Ys), s, Ys + .05, M['dk'], .5), rim(RP([(884, 660), (1000, 656), (1000, 722), (886, 724)], Ys), s, Ys + .6)]
        p += [tfit('SN: GX-6784-8', (898, 684), (992, 680), Ys + .6, s, M['ink'], 12), tfit('CAUTION: EXCESSIVE VOLTAGE', (896, 704), (994, 701), Ys + .6, s, M['ink'], 6)]
        for (lx, ly), lm in (((940, 644), 'grn'), ((972, 638), 'amb'), ((882, 682), 'grn'), ((882, 697), 'grn'), ((882, 714), 'amb')):
            p += [plt(RP([(lx - 9, ly - 3), (lx + 9, ly - 3), (lx + 9, ly + 3), (lx - 9, ly + 3)], Ys), s, Ys + .3, M[lm], .6), rim(RP([(lx - 10, ly - 4), (lx + 10, ly - 4), (lx + 10, ly + 4), (lx - 10, ly + 4)], Ys), s, Ys + .2)]
        for TP in ([(868, 606), (912, 606), (914, 640), (870, 642)], [(966, 604), (1008, 604), (1008, 640), (968, 640)]):
            p.append(cast(sm(TP, Ys, 3), 1.6, .6, S, r=1, y=s * (Ys + .8)))                                                     # steel arrow tabs
        p += [plt(RP([(624, 657), (636, 657), (636, 663), (624, 663)], Y + 2), s, Y + 2.3, M['blu'], .5), plt(RP([(656, 767), (672, 767), (672, 773), (656, 773)], Y + 2), s, Y + 2.3, M['blu'], .5)]
        p.append(plt(RP([(584, 714), (716, 712), (716, 752), (586, 754)], Y + 2), s, Y + 2.6, M['stl'], .6))                          # knurled band
        for k in range(16):
            xa = 586 + 8.2 * k; xb = xa + 8
            if xb <= 716: p.append(ln(RP([(xa, 716), (xb, 750)], Y + 2.6), s, Y + 2.62, B, .22)); p.append(ln(RP([(xb, 716), (xa, 750)], Y + 2.6), s, Y + 2.62, B, .22))
        p.append(ln(RP([(600, 630), (602, 700), (700, 700)], Y + 2), s, Y + 2, B, .35))
        p += scr(588, 628, Y + 2, s) + scr(706, 628, Y + 2, s) + scr(776, 626, Ys, s) + scr(980, 744, Ys, s) + scr(776, 744, Ys, s) + scr(868, 744, Ys, s)
        p.append(ln(RP([(770, 650), (850, 648)], Ys), s, Ys, B, .35))
    # terminals + braided cables from the mag well into the pack (near side, as in the photo)
    for ty in (633, 667, 708):
        q = R_(846, ty, Y + 3); p += [yc(q[0], q[1], 7.0, 1, Y + 2, Y + 7, D, 24), yc(q[0], q[1], 4.6, 1, Y + 6, Y + 8.5, S, 20)]
    CB = [([(752, 574, 24), (770, 590, 34), (800, 615, 36), (830, 630, 36), (846, 633, 36)], 'cu'),
          ([(746, 578, 22), (758, 615, 36), (780, 660, 40), (820, 668, 38), (846, 667, 36)], 'brd'),
          ([(740, 584, 20), (716, 640, 38), (700, 708, 42), (728, 738, 40), (790, 722, 38), (846, 708, 36)], 'brd')]
    for pts, mm_ in CB:
        P0 = [at3(xat(a, b, y_), y_, zat(a, b, y_)) for a, b, y_ in pts]; P_ = []
        for i in range(len(P0) - 1):
            for k in range(8): P_.append(P0[i].lerp(P0[i + 1], k / 8))
        P_.append(P0[-1])
        for ph in (0, math.pi):                                                                                                 # two twisted strands per braid
            Q = []
            for i, v in enumerate(P_):
                t_ = i * .9 + ph; Q.append(Vector((v.x + 1.2 * math.cos(t_), v.y + 1.2 * math.sin(t_), v.z + 1.2 * math.sin(t_))))
            p.append(mat(tube_path('cb', Q, 2.0, M[mm_], 6), M[mm_]))
    return J('Magazine', [o for o in p if o])

def build_all():
    materials()
    W_ = lambda n, a, b, sd, **k: wornH('cgu_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#a9a69c', edge=1.1, scratch=.3, dirt=.45, patch=.3, pits=.0, rust=.0), **k}, seed=sd)
    G_ = dict(edge=0, scratch=0, dirt=0, patch=0)
    M['olv'] = W_('olv', '#4c4b36', '#42412e', 78401, metal=.35, rough=.52, wear='#9a9880', edge=1.7, scratch=.8, dirt=.8, patch=.4)
    M['olv2'] = W_('olv2', '#545440', '#484834', 78402, metal=.35, rough=.5, wear='#a2a088', edge=1.6, scratch=.7, dirt=.9, patch=.5)
    M['pad'] = W_('pad', '#232325', '#1c1c1e', 78403, metal=.2, rough=.62, wear='#58585c', edge=.8, scratch=.3, dirt=.5)
    M['stl'] = W_('stl', '#6a6c70', '#55575b', 78404, metal=.95, rough=.38, wear='#b4b6ba', edge=1.6, scratch=.9, dirt=1.0, patch=.5, pits=.6)
    M['st2'] = W_('st2', '#7a7c80', '#67696d', 78405, metal=.95, rough=.34, wear='#c4c6ca', edge=1.4, scratch=.7, dirt=.6)
    M['cu'] = W_('cu', '#9a5a36', '#7e4628', 78406, metal=1.0, rough=.34, wear='#e0a070', edge=1.5, scratch=.7, dirt=.9, patch=.5, pits=.4)
    M['cu2'] = W_('cu2', '#6e3c22', '#5a3018', 78407, metal=1.0, rough=.4, wear='#b07040', edge=1.0, dirt=1.0)
    M['dk'] = W_('dk', '#2a2b2c', '#222324', 78408, metal=.5, rough=.48, wear='#6a6c6e', edge=1.0, scratch=.4)
    M['blk'] = W_('blk', '#101011', '#0c0c0d', 78409, metal=.3, rough=.6, wear='#35353a', edge=.3)
    M['grp'] = W_('grp', '#1e1e20', '#18181a', 78410, metal=.1, rough=.7, wear='#4a4a4e', edge=.6, dirt=.5)
    M['tan'] = W_('tan', '#8a7650', '#76643e', 78411, metal=0, rough=.75, wear='#b8a478', edge=1.0, scratch=.2, dirt=.8, patch=.4)
    M['tn2'] = W_('tn2', '#5e4e30', '#4e4024', 78412, metal=0, rough=.8, **G_)
    M['brd'] = W_('brd', '#8a8a86', '#6a6a66', 78413, metal=.9, rough=.45, wear='#c0c0bc', edge=.5, dirt=.6)
    M['edg'] = W_('edg', '#9a9da2', '#878a8f', 78414, metal=.6, rough=.4, edge=.3, scratch=.1)
    M['ink'] = W_('ink', '#d6d4c8', '#c4c2b6', 78415, metal=0, rough=.6, wear='#8a8b88', edge=.2, dirt=.5, patch=.5)
    M['wht'] = W_('wht', '#d4d2c6', '#c2c0b4', 78416, metal=0, rough=.55, wear='#8a8a80', edge=.4, dirt=.6, patch=.6)
    M['org'] = W_('org', '#b85a1e', '#a04c18', 78417, metal=.2, rough=.45, **G_)
    M['cyn'] = W_('cyn', '#60e8ff', '#40d8f0', 78418, metal=0, rough=.3, **G_); M['grn'] = W_('grn', '#50ff60', '#30e040', 78419, metal=0, rough=.3, **G_)
    M['amb'] = W_('amb', '#ffa030', '#ff9020', 78420, metal=0, rough=.3, **G_); M['blu'] = W_('blu', '#3a6aff', '#2a5aee', 78421, metal=0, rough=.3, **G_)
    O = {}
    for n, f in (('Barrel', build_barrel), ('Rail', build_rail), ('Body', build_body), ('Coil', build_coil), ('Receiver', build_receiver), ('Arm', build_arm), ('Grip', build_grip), ('Stock', build_stock), ('Magazine', build_mag)): O[n] = f(); O[n].name = n
    tg = sm([(832, 398), (846, 398), (852, 420), (846, 440), (836, 438), (840, 420)], 0, 3); O['Trigger'] = join('Trigger', [cast(tg, 4.0, 1.4, M['dk'], r=1.6)]); O['Trigger'].name = 'Trigger'
    O['Charger'] = join('Charger', [cq([(692, 276), (752, 273), (760, 290), (752, 306), (694, 308)], 24.5, 24.5, 1.6, M['dk'], r=6)] + sum([[yc(*R_(735, 291, 24.5), 4.4, s, 24, 26.4, M['st2'], 20), yc(*R_(735, 291, 24.5), 2.0, s, 25.5, 26.8, M['blk'], 8)] for s in (1, -1)], [])); O['Charger'].name = 'Charger'
    taper_z(O['Body'], lambda x, z: 1 - .12 * _st(10, 34, z)); taper_z(O['Receiver'], lambda x, z: 1 - .12 * _st(20, 40, z)); taper_z(O['Grip'], lambda x, z: 1 - .16 * _st(-120, -170, z))
    taper_z(O['Arm'], lambda x, z: 1 - .1 * _st(-80, -115, z)); taper_z(O['Magazine'], lambda x, z: 1 - .08 * _st(-150, -205, z))
    zr = zat(500, 180, 0); print('RAIL sight', round(xat(500, 180, 0), 1), round(zr + 2, 1))
    tri_report(O)
    return finish(O, 'Batterizer', {}, {'Magazine': P3(*R_(780, 600, 0)), 'Trigger': P3(*R_(838, 398, 0)), 'Charger': P3(*R_(722, 290, 0))})
