# V1KT0R parts (exec'd by build_vkt.py; game id fam). Traced on Common Grade/V1kT0r.jpg through refcam/vkt_vp.py. Upper bore z = 0, lower bore z = -46, muzzle x = 0, rear = -x, near flank = +y.
# Ref parts: twin stepped muzzles + collars, hexagonal end plates, two finned heat-sink stacks (top over the upper coil, bottom under the lower coil), glowing copper coils with
# twisted leads into two terminal pipes, worn steel shroud with 2 vent slots, grey receiver with orange trim, charging slot + CORP TECH badge, stencil "FUSION-ACCEL / CORP-PATENT / MARK V",
# lower housing with finger scallops, mag well + orange-banded magazine, D-loop pistol grip, holo optic with an amber triangle, skeleton stock on a buffer tube. Moving: Magazine, Trigger, Charger.
_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'refcam', 'vkt_vp.py'), encoding='utf8').read().split('if __name__')[0]); BV_ = PY0
for _k in ('photo_kit', 'cast_kit', 'mould_kit'): exec(open(os.path.join(_d, _k + '.py'), encoding='utf8').read())
def sm(P_, y, d=5): return ro(RP(P_, y), d, 3)
def ann(x0, x1, r0, r1, m, z=0.0, n=44, e=.8): return xtube('an', [(U(x0), r0), (U(x0), r1 - e), (U(x0 - e), r1), (U(x1 + e), r1), (U(x1), r1 - e), (U(x1), r0), (U(x0), r0)], 0, Vz(z), m, n)
def drum(x0, x1, r, m, z=0.0, n=44, e=.8): return xtube('dr', [(U(x0), 0), (U(x0), r - e), (U(x0 - e), r), (U(x1 + e), r), (U(x1), r - e), (U(x1), 0)], 0, Vz(z), m, n)
exec(open(os.path.join(_d, 'photo_kit.py'), encoding='utf8').read().split('def tfit')[1].join(['def tfat', '']).split('\ndef ')[0].replace('.95, .01', '.95, .03'))
def at3(x, y, z): return Vector((X(U(x)), y, Z(Vz(z))))
def xpr(P_, z0, h, x0, x1):                                                # prism along the bore from (y mm, z fraction) points
    n = len(P_); V = [tuple(at3(x, y, z0 + z * h)) for x in (x0, x1) for y, z in P_]; F = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    me = bpy.data.meshes.new('xp'); me.from_pydata(V, [], F); o = bpy.data.objects.new('xp', me); bpy.context.collection.objects.link(o); b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); return o
def hexs(hw, c0, c1, c=4.5):                                               # plate section with two-facet chamfered corners
    k = .35; return [(-hw, c0), (-hw, 1 - c1), (-hw + c * k, 1 - c1 * .35), (-hw + c, 1), (hw - c, 1), (hw - c * k, 1 - c1 * .35), (hw, 1 - c1), (hw, c0), (hw - c * k, c0 * .35), (hw - c, 0), (-hw + c, 0), (-hw + c * k, c0 * .35)]   # chamfered plate section (y mm, z fraction)

ZLB = -46.0                                                                 # lower bore
XW = xat(712, 330, 18)                                                     # receiver front wall (coils end here)
UT = [136, 165, 192, 219, 246, 271, 296, 321, 344, 367, 390, 413, 436, 457, 482, 507, 532]   # photo x of the upper fin tops
FX = [xat(px, 150, 0) for px in UT]

def build_barrels():
    S, S2, D, B, E = M['stl'], M['st2'], M['dk'], M['blk'], M['edg']; p = []
    for zc in (0.0, ZLB):
        lo = zc < 0
        p += [ann(0, -13, 8.2, 17.0, S, zc, 48, 1.2), ann(-1.5, -60, 6.4, 8.4, B, zc, 24, .3), drum(-58, -62, 8.4, B, zc, 24)]          # stepped muzzle ring with a real bore
        p += [ann(-4, -5.2, 16.2, 17.2, D, zc, 48, .3)]                                                                                    # cut ring on the muzzle
        p += [drum(-13, -22, 15.2, S2, zc, 44, 1.0), drum(-22, -36 if not lo else -44, 18.6 if not lo else 19.0, S, zc, 48, 1.4)]        # collar + big collar
        p += [ann(-27, -28.4, 17.0, 18.9 if not lo else 19.3, B, zc, 48, .3)]
        p += [drum(-36 if not lo else -44, XW - 2, 9.6, D, zc, 32)]                                                                         # core under the coil
        p += [drum(XW + 18, XW - 4, 13.4, S2, zc, 40, 1.0), ann(XW + 24, XW + 18, 9.6, 12.2, B, zc, 32, .4)]                               # rear coil seat
    return J('Barrels', [o for o in p if o])

def helix(xa, xb, r, zc, pitch, wr, m, ph=0.0, k=12):
    n = int(abs(xa - xb) / pitch * k); P_ = [at3(xa + (xb - xa) * i / n, r * math.cos(ph + 2 * math.pi * i / k), zc + r * math.sin(ph + 2 * math.pi * i / k)) for i in range(n + 1)]
    return mat(tube_path('hx', P_, wr, m, 5), m)
def build_coils():
    C, C2, G, B = M['cu'], M['cu2'], M['glo'], M['blk']; p = []
    for zc, xa in ((0.0, -40.0), (ZLB, -48.0)):
        p += [helix(xa, XW + 18, 16.0, zc, 9.0, 2.7, C, 0, 16), drum(xa, XW + 18, 12.6, G, zc, 40, .6), drum(xa + 2, XW + 16, 13.4, B, zc, 40, .4) if False else None]     # outer + inner winding round a glowing core
    # terminal pipes into the receiver wall + twisted leads off both coils
    T1, T2 = (CAM.at_y(640, 304, 6)[1], CAM.at_y(640, 338, 6)[1]); x0 = xat(640, 304, 6)
    for zt in (T1, T2):
        p += [mat(tube_path('tp', [at3(x0, 6, zt), at3(XW - 2, 6, zt)], 3.6, C, 12), C)]
        p += [mat(tube_path('tc', [at3(XW + 9, 6, zt), at3(XW + 1.5, 6, zt)], 4.8, M['st2'], 14), M['st2']), mat(tube_path('tc', [at3(XW + 4, 6, zt), at3(XW - 9, 6, zt)], 5.6, M['dk'], 14), M['dk'])]
    LD = [[(-150, 16, 8), (-205, 16, 15), (-240, 10, 12), (x0 + 6, 6, T1)], [(-170, 14, -6), (-215, 18, 4), (x0 + 6, 6, T1 - 1)], [(-120, 16, 10), (-180, 19, 18), (-235, 16, 8), (x0 + 6, 6, T1 + 1)],
          [(-160, 15, ZLB + 8), (-205, 17, ZLB + 18), (-240, 9, T2 - 6), (x0 + 6, 6, T2)], [(-120, 16, ZLB - 2), (-190, 19, ZLB + 9), (-230, 13, T2), (x0 + 6, 6, T2 + 1)], [(-100, 15, ZLB + 12), (-150, 19, ZLB + 20), (-210, 17, T2 + 4), (x0 + 6, 6, T2 - 1)],
          [(-150, 12, -20), (-200, 15, -26), (-250, 12, -22), (x0 + 6, 6, T2 + 2)], [(-130, 10, -26), (-190, 13, -18), (-245, 12, -14), (x0 + 6, 6, T1 - 2)], [(-170, 14, -30), (-230, 16, -24), (x0 + 4, 8, -20)],
          [(-90, 16, ZLB - 10), (-160, 19, ZLB - 16), (-260, 18, ZLB - 17), (XW + 4, 17, ZLB - 17)]]
    for L in LD:
        if L[0][0] > -150: continue                                                                                     # front-starting leads crossed the coils like scribbles
        P_ = [at3(*q) for q in L]; p.append(mat(tube_path('ld', P_, 2.0, C, 8), C))
    xg0, xg1 = xat(236, 372, 14), xat(672, 318, 14)                                                                    # gap leads, photo x 236 -> 672
    for yy, z0_, ph_ in ((15.5, -19, 0), (11.5, -20, 0), (15.5, -25.5, 0), (11.5, -26.5, 0), (-11.5, -20, 0), (-15.5, -19, 0), (-11.5, -26.5, 0), (-15.5, -25.5, 0)):
        n_ = 10; P_ = [at3(xg0 + (xg1 - xg0) * k / n_, yy, z0_ + 2.4 * math.sin(math.pi * k / n_)) for k in range(n_ + 1)]
        p.append(mat(tube_path('lg', P_, 2.1, C if yy > 0 else C2, 6), C if yy > 0 else C2))
    for xk in (.25, .55, .85):                                                                                          # tie clamps holding the bus
        xc_ = xg0 + (xg1 - xg0) * xk; p.append(mat(tube_path('tie', [at3(xc_, -17, -22.5), at3(xc_, 17, -22.5)], 3.0, M['dk'], 8), M['dk']))
    for zt in (T1 + 3, T2 - 3): q = at3(x0 - 18, 9, zt); p += [mat(tube_path('cl', [at3(x0 - 14 - 1.4 * k, 6 + .2 * k, zt + 2.6 * math.sin(k)) for k in range(7)], .9, M['st2'], 5), M['st2'])]   # crimp springs
    return J('Coils', [o for o in p if o])

def build_sinks():
    F_, F2, D, B, E = M['fin'], M['fn2'], M['dk'], M['blk'], M['edg']; p = []
    # upper stack: 2 thick hexagonal end plates round the muzzle, then thin fins over the coil, two tie rods into the shroud
    for xc, t in ((-5.5, 6.4), (-33.0, 7.0)):
        o = xpr(hexs(15.8, .14, .28, 11.0), -6, 52, xc + t / 2, xc - t / 2); cut(o, drum(xc + 8, xc - 8, 15.4, D, 0, 40)); p.append(mat(o, F_))
    for xc in FX[2:]:
        o = xpr(hexs(13.0, .18, .16), 13, 32, xc + 2.3, xc - 2.3); cut(o, drum(xc + 6, xc - 6, 15.2, D, 0, 40)); p.append(mat(o, F_ if FX.index(xc) % 2 else F2))
    p.append(mat(xpr(hexs(6.0, .2, .2), 11, 27, -2, XW + 70), D))                    # dark spine under the upper fins
    for y in (-9.0, 9.0): p.append(mat(tube_path('tr', [at3(-1, y, 33), at3(XW + 60, y, 33)], 2.2, M['st2'], 10), M['st2']))
    # lower stack: deeper plates under the lower coil, running back to the lower housing face
    LF = [xat(px, 600, 0) for px in (110, 162)] ; XH = xat(501, 500, 20)
    for xc, t, zb in zip(LF, (6.4, 7.0), (-80, -88)):
        o = xpr(hexs(14.0, .22, .10, 8.0), zb, -36 - zb, xc + t / 2, xc - t / 2); cut(o, drum(xc + 8, xc - 8, 15.4, D, ZLB, 40)); p.append(mat(o, F_))
    k = 0; xc = LF[1] - 10.6
    while xc > XH + 3:
        o = xpr(hexs(16.0, .16, .18), -90, 30, xc + 2.3, xc - 2.3); cut(o, drum(xc + 6, xc - 6, 15.2, D, ZLB, 40)); p.append(mat(o, F_ if k % 2 else F2)); xc -= 10.6; k += 1
    p.append(mat(xpr(hexs(7.0, .2, .2), -90, 32, LF[0], XH - 10), D))                 # dark spine under the lower fins
    for y in (-11.0, 11.0): p.append(mat(tube_path('tr', [at3(LF[0] + 2, y, -80), at3(XH - 20, y, -80)], 2.2, M['st2'], 10), M['st2']))
    return J('Sinks', [o for o in p if o])

def build_shroud():
    S, D, B, E = M['shr'], M['dk'], M['blk'], M['edg']; Y = 18.0; p = []
    SH = [(540, 152, 1), (745, 140), (775, 150), (775, 236), (760, 238), (600, 256), (540, 262, 1)]
    o = cR(SH, Y, Y, 6.5, S, r=3)
    for W_ in ([(698, 152), (708, 148), (736, 173), (726, 177)], [(724, 148), (733, 145), (756, 163), (747, 167)]): pcut(o, sm(W_, Y, 2))
    assert len(o.data.vertices) > 60, 'shroud lost'
    p.append(o)
    for s in (1, -1):
        p += [ln(RP([(560, 246), (760, 228)], Y - 1.6), s, Y - 1.6, E, .3), rim(sm([(698, 152), (708, 148), (736, 173), (726, 177)], Y, 2), s, Y - .1, .3), rim(sm([(724, 148), (733, 145), (756, 163), (747, 167)], Y, 2), s, Y - .1, .3)]
        q = R_(727, 285, 16); p += [yc(q[0], q[1], 2.8, s, 14, 16.8, M['st2'], 18), yc(q[0], q[1], 1.2, s, 15, 17.2, B, 6)]
    return J('Shroud', [o for o in p if o])

def build_receiver():
    G, O_, D, B, E, I = M['gry'], M['org'], M['dk'], M['blk'], M['edg'], M['ink']; Y = 20.0; p = []
    RC = [(735, 150), (1045, 147), (1075, 158), (1100, 170), (1118, 185), (1123, 292), (1100, 300), (1062, 340), (1034, 388), (988, 394), (988, 585), (828, 552), (782, 498), (730, 470), (712, 410), (712, 258), (736, 240)]
    o = cR([(q_[0], max(q_[1], 284)) + tuple(q_[2:]) for q_ in RC], Y, Y, 7.0, G, r=4); p.append(cR([(735, 150), (1045, 147), (1075, 158), (1100, 170), (1118, 185), (1121, 292), (736, 292), (736, 240)], 17.0, 17.0, 6.0, G, r=4))
    pcut(o, sm([(974, 342), (1024, 340), (1027, 384), (980, 387)], Y, 6))                     # trigger guard opening
    assert len(o.data.vertices) > 100, 'receiver lost'
    p.append(o)
    PN = [(843, 192), (1060, 180), (1062, 262), (845, 270)]; SL = [(853, 220), (960, 214), (961, 252), (855, 256)]
    for s in (1, -1):
        p += pock(p[0], PN, 17.0, 2.2, s, D) + pock(p[0], SL, 15.0, 2.6, s, B)                                               # charging panel + slot
        for P_ in ([(745, 280), (1090, 247), (1092, 255), (745, 289)], [(1086, 252), (1097, 186), (1106, 188), (1095, 256)], [(972, 371), (990, 373), (990, 380), (972, 378)]):
            p.append(plt(RP(P_, Y), s, Y + .05, O_, .35))
        p += [tfit('FUSION-ACCEL', (804, 328), (932, 312), Y, s, I, 20), tfit('CORP-PATENT', (804, 357), (927, 343), Y, s, I, 20), tfit('MARK V', (804, 394), (866, 387), Y, s, I, 20)]
        p += [tfit('CORP', (1013, 218), (1053, 214), 15.0, s, M['wht'], 12), tfit('TECH', (1013, 236), (1053, 232), 15.0, s, M['wht'], 12)] + [plt(RP(P_, 17.0), s, 17.05, O_, .35) for P_ in ([(776, 150), (786, 150), (802, 196), (792, 198)], [(1086, 254), (1097, 186), (1106, 188), (1095, 256)])]
        q = R_(996, 222, 15.0); p += [yc(q[0], q[1], 6.0, s, 14.0, 15.3, M['wht'], 6), yc(q[0], q[1], 3.2, s, 15.0, 15.6, D, 6)]          # gear badge
        p += [ln(RP([(780, 300), (1080, 268)], Y), s, Y, B, .45), ln(RP([(745, 505), (790, 470), (980, 470)], Y), s, Y, B, .45), ln(RP([(1062, 300), (1118, 296)], Y), s, Y, B, .45)]
        for x_, y_ in ((1037, 318), (958, 556)): q = R_(x_, y_, Y); p += [yc(q[0], q[1], 3.0, s, Y - 1, Y + .5, M['st2'], 18), yc(q[0], q[1], 1.4, s, Y, Y + .8, B, 6)]
        p.append(cast(sm([(1035, 300), (1062, 296), (1064, 304), (1037, 308)], Y + 1, 2), 1.6, .6, M['st2'], r=1, y=s * (Y + .8)))               # safety lever
    p += [plt(RP([(834, 555), (985, 576), (985, 586), (834, 564)], Y - 4.1), s_, Y - 4.05, O_, .35) for s_ in (1, -1)]
    p.append(cq([(905, 572), (985, 580), (990, 640), (978, 645), (930, 600)], 15, 15, 2.0, G, r=2))                                                   # mag catch boss
    return J('Receiver', [o for o in p if o])

def build_housing():
    G, D, B, E = M['gry'], M['dk'], M['blk'], M['edg']; Y = 20.0; p = []
    HS = [(501, 445, 1), (701, 416), (745, 370), (760, 375), (772, 500)] + [(760 - 260 * t_, 495 + 73 * t_ + 6.0 * abs(math.sin(math.pi * 4 * t_))) for t_ in [k / 40 for k in range(41)]] + [(494, 570)]
    o = cR(HS, 22, 22, 8.0, M['gry'], r=4); p.append(o)
    LP = [(512, 500), (690, 452), (740, 448), (740, 488), (680, 492), (626, 499), (567, 518), (512, 540)]
    for s in (1, -1):
        p += pock(o, LP, Y, 1.6, s, G) + [ln(RP([(520, 498), (690, 450), (760, 440)], Y), s, Y, B, .5)]
        for xs in (609, 652, 696, 735): p += pock(o, [(xs - 10, 488 + (735 - xs) * .05), (xs + 4, 480 + (735 - xs) * .05), (xs + 10, 492 + (735 - xs) * .05), (xs - 2, 506 + (735 - xs) * .05)], Y, 1.4, s, D)
    return J('Housing', [o for o in p if o])

def vtun(o, pts, yn):                                                       # cut a tunnel along the photo camera's rays (a hole that sees through like the photo)
    import bmesh as _bm
    V = [V3(*R_(a, b, yn), yn) for a, b in pts] + [V3(*R_(a, b, -yn), -yn) for a, b in pts]; n = len(pts)
    F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n))[::-1], tuple(range(n, 2 * n))]
    me = bpy.data.meshes.new('vt'); me.from_pydata(V, [], F); t = bpy.data.objects.new('vt', me); bpy.context.collection.objects.link(t)
    b = _bm.new(); b.from_mesh(me); _bm.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free()
    cut(o, t)

def build_grip():
    G, R2, B, O_ = M['gry'], M['grp'], M['blk'], M['org']; Y = 15.0; p = []
    GR = [(988, 395), (1034, 390), (1062, 342), (1100, 302), (1121, 294), (1118, 332), (1106, 400), (1104, 452), (1114, 492), (1128, 514), (1090, 548), (1050, 582), (1010, 615), (990, 630), (978, 612), (975, 560), (982, 450)]
    o = cR(GR, Y, Y, 6.0, G, r=5); vtun(o, [(990, 405), (1026, 404), (1036, 470), (1032, 522), (1014, 530), (996, 494), (994, 470)], 30); assert len(o.data.vertices) > 60, 'grip lost'; p.append(o)
    o2 = cq([(1022, 404), (1070, 400), (1095, 420), (1100, 500), (1085, 532), (1045, 540), (1030, 470)], Y + 1.2, Y + 1.2, 3.2, R2, r=4); vtun(o2, [(990, 405), (1026, 404), (1036, 470), (1032, 522), (1014, 530), (996, 494), (994, 470)], 30); p.append(o2)   # rubber handle panel
    for s in (1, -1):
        p += [plt(RP([(1112, 505), (1128, 488), (1131, 495), (1116, 512)], Y), s, Y + .05, O_, .35)] + ([ln(RP([(1044, 430 + 26 * k), (1092, 424 + 26 * k)], Y + 1.2), s, Y + 1.25, B, .35) for k in range(4)] if s > 0 else [])
        q = R_(1066, 581, Y); p += [yc(q[0], q[1], 4.2, s, Y - 1, Y + .6, M['st2'], 22), yc(q[0], q[1], 2.2, s, Y, Y + .9, B, 12)]
    return J('Grip', [o for o in p if o])

def build_mag():
    K, O_, D, B = M['mag'], M['org'], M['dk'], M['blk']; Y = 13.0; p = []
    o = cR([(801, 552, 1), (985, 578), (984, 690), (972, 702), (860, 726), (815, 729, 1), (810, 718, 1)], Y, Y, 4.2, K, r=3); p.append(o)
    p.append(cq([(810, 706, 1), (978, 686), (982, 704), (870, 734), (817, 737, 1), (810, 728, 1)], Y + 1, Y + 1, 2.0, D, r=2))
    for s in (1, -1):
        p += [plt(RP([(940, 592), (968, 588), (972, 682), (946, 684)], Y), s, Y + .05, O_, .3), ln(RP([(870, 572), (872, 668), (940, 664)], Y), s, Y + .05, B, .35), ln(RP([(905, 600), (906, 660)], Y), s, Y + .05, B, .3)]
    p.append(cq([(808, 684, 1), (982, 664), (984, 690), (810, 707, 1)], Y + .7, Y + .7, 1.8, O_, r=2))                                     # orange wrap band above the base
    return J('Magazine', [o for o in p if o])

def build_optic():
    G, D, B, E, S = M['gry'], M['dk'], M['blk'], M['edg'], M['st2']; Y = 18.0; p = []
    h = cR([(800, 120, 1), (807, 80, 1), (815, 44, 1), (832, 26, 1), (965, 28), (984, 46), (1012, 104), (1017, 140), (803, 140, 1)], 13.5, 13.5, 3.2, G, r=4); cut(h, gbox('ow', -369.0, xat(830, 60, Y) + 30, -10.5, 10.5, zat(860, 88, Y), zat(860, 40, Y)))
    p.append(h)
    xg, z0, z1 = -366.0, zat(860, 88, Y), zat(860, 40, Y); zm = (z0 + z1) / 2
    p.append(cast(mm([(xg, z0), (xg, z1), (xg - 1.2, z1), (xg - 1.2, z0)]), 13.4, .2, M['gls'], r=.1))
    T_ = [(0, 7.0), (6.2, -4.6), (-6.2, -4.6), (0, 7.0)]; p.append(strk([at3(xg + .4, a, zm + b) for a, b in T_], .6, M['amb']))          # amber triangle reticle
    p.append(cq([(812, 110, 1), (888, 106), (890, 138), (812, 140, 1)], 14.5, 14.5, 1.2, D, r=2))
    p.append(cq([(820, 132, 1), (1012, 128), (1014, 156), (818, 160, 1)], 14, 14, 1.6, D, r=2))                                                       # mount
    zk, xk = zat(976, 108, Y), xat(976, 108, Y)
    for s in (1, -1):
        for x_, y_ in ((904, 143), (986, 139)): q = R_(x_, y_, 14); p += [yc(q[0], q[1], 3.4, s, 13, 15, S, 20), yc(q[0], q[1], 1.6, s, 14, 15.3, B, 6)]
        q = R_(976, 108, Y); p += [yc(q[0], q[1], 6.0, s, Y - 1, Y + 4, D, 24), yc(q[0], q[1], 6.4, s, Y + 3.2, Y + 4.4, S, 24)]
        p += [ln(RP([(905, 30), (930, 60), (1004, 100)], 13.5), s, 13.5, E, .3), ln(RP([(892, 140), (898, 106), (960, 100)], 13.5), s, 13.5, B, .4)]
    return J('Optic', [o for o in p if o]), (xg, zm)

def build_stock():
    G, D, B, E, S = M['gry'], M['dk'], M['blk'], M['edg'], M['st2']; p = []
    zt = (zat(1135, 176, 0) + zat(1135, 282, 0)) / 2; rt = abs(zat(1135, 176, 0) - zat(1135, 282, 0)) / 2 * .62; x0, x1 = xat(1112, 230, 0), xat(1170, 230, 0)
    p += [drum(x0 + 6, x1, rt, D, zt, 40, 1.2), drum(x0, x0 - 12, rt + 3.4, S, zt, 40, 1.0)] + [ann(x0 - 16 - 7 * k, x0 - 19 - 7 * k, rt - 1, rt + 1.4, S, zt, 40, .4) for k in range(3)]
    p.append(cR([(1145, 180), (1310, 168), (1336, 172), (1338, 248), (1286, 250), (1222, 256), (1172, 264), (1146, 244)], 12, 12, 6.5, G, r=4))                         # top beam
    p.append(cR([(1160, 258), (1219, 262), (1294, 366), (1298, 404), (1262, 404), (1200, 318), (1160, 316)], 8.5, 8.5, 4.0, G, r=4))                        # diagonal strut
    p.append(cR([(1300, 176), (1334, 168), (1343, 192), (1337, 232), (1333, 392), (1328, 402), (1298, 401), (1306, 300)], 16, 16, 8.5, G, r=5))          # butt
    p.append(cq([(1324, 176), (1334, 186), (1334, 390), (1326, 401)], 16.6, 16.6, 7.5, M['grp'], r=3))                                       # rubber pad
    for s in (1, -1):
        p += [ln(RP([(1180, 196), (1300, 190)], 12), s, 12, B, .45), ln(RP([(1310, 210), (1318, 380)], 16), s, 16, B, .45)] + [f(q_) for q_ in ([(1203, 221), (1232, 219), (1233, 228), (1204, 230)], [(1240, 219), (1271, 217), (1272, 226), (1241, 228)], [(1310, 232), (1318, 231), (1318, 246), (1310, 247)]) for f in (lambda q_: plt(RP(q_, 12), s, 12.05, D, .3), lambda q_: rim(RP(q_, 12), s, 12.1))]
        p += [ln(RP([(1172, 300 - 7 * k), (1210, 300 - 7 * k)], 8.5), s, 8.5, B, .35) for k in range(4)]
        p += [ln(RP([(1306, 222), (1320, 220), (1320, 366), (1306, 368), (1306, 222)], 16), s, 16, B, .4)]
        q = R_(1318, 380, 16); p += [yc(q[0], q[1], 3.0, s, 15, 16.6, S, 18)]
    p.append(cq([(1222, 250), (1262, 246), (1288, 270), (1283, 281), (1242, 264), (1224, 264)], 5.0, 5.0, 1.4, M['dk'], r=2))                     # latch lever in the opening
    return J('Stock', [o for o in p if o])

def build_all():
    materials()
    W_ = lambda n, a, b, sd, **k: wornH('vkt_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#a9a69c', edge=1.1, scratch=.3, dirt=.45, patch=.3, pits=.0, rust=.0), **k}, seed=sd)
    G_ = dict(edge=0, scratch=0, dirt=0, patch=0)
    M['gry'] = W_('gry', '#4b4d51', '#43454a', 77401, metal=.35, rough=.5, wear='#8c8f94', edge=1.4, scratch=.5, dirt=.5, patch=.1)
    M['org'] = W_('org', '#b0561e', '#9a4a18', 77402, metal=.2, rough=.45, wear='#d8925a', edge=.9, scratch=.4, dirt=.4)
    M['stl'] = W_('stl', '#6a6c70', '#55575b', 77403, metal=.95, rough=.38, wear='#b4b6ba', edge=1.8, scratch=.9, dirt=1.1, patch=.6, pits=.9, rust=.2)
    M['st2'] = W_('st2', '#7c7e82', '#696b6f', 77404, metal=.95, rough=.32, wear='#c4c6ca', edge=1.4, scratch=.7, dirt=.6)
    M['shr'] = W_('shr', '#77797c', '#5e6064', 77405, metal=.9, rough=.42, wear='#c8cacc', edge=1.9, scratch=1.0, dirt=1.3, patch=.9, pits=.8, rust=.15)
    M['fin'] = W_('fin', '#4a4c50', '#3c3e42', 77406, metal=.9, rough=.42, wear='#a2a4a8', edge=2.0, scratch=.8, dirt=1.0, patch=.5, pits=.7)
    M['fn2'] = W_('fn2', '#44464a', '#36383c', 77407, metal=.9, rough=.45, wear='#9a9ca0', edge=2.0, scratch=.7, dirt=1.1, patch=.6, pits=.8)
    M['cu'] = W_('cu', '#c0703e', '#a65a2c', 77408, metal=1.0, rough=.26, wear='#f0b080', edge=.8, scratch=.3, dirt=.3)
    M['cu2'] = W_('cu2', '#8e4a24', '#7a3c1c', 77409, metal=1.0, rough=.32, wear='#c88050', edge=.6, dirt=.5)
    M['glo'] = W_('glo', '#ffb060', '#ff9a40', 77410, metal=0, rough=.4, **G_)
    M['dk'] = W_('dk', '#2c2d30', '#242528', 77411, metal=.6, rough=.45, wear='#6a6c70', edge=.8)
    M['blk'] = W_('blk', '#101011', '#0c0c0d', 77412, metal=.3, rough=.6, wear='#35353a', edge=.3)
    M['mag'] = W_('mag', '#46484c', '#3e4044', 77413, metal=.4, rough=.48, wear='#8a8d92', edge=1.2, scratch=.5)
    M['grp'] = W_('grp', '#2a2b2e', '#232427', 77414, metal=.1, rough=.7, wear='#55575c', edge=.6, dirt=.5)
    M['edg'] = W_('edg', '#9a9da2', '#878a8f', 77415, metal=.6, rough=.4, edge=.3, scratch=.1)
    M['ink'] = W_('ink', '#cfd0cc', '#bdbeba', 77416, metal=0, rough=.6, wear='#8a8b88', edge=.2, dirt=.5, patch=.5)
    M['wht'] = W_('wht', '#d8d9d6', '#c8c9c6', 77417, metal=0, rough=.5, **G_)
    M['gls'] = W_('gls', '#0b0d10', '#090a0c', 77418, metal=0, rough=.85, **G_); M['amb'] = W_('amb', '#ffb24a', '#ffa030', 77419, metal=0, rough=.35, **G_)
    O = {}
    for n, f in (('Barrels', build_barrels), ('Coils', build_coils), ('Sinks', build_sinks), ('Shroud', build_shroud), ('Receiver', build_receiver), ('Housing', build_housing), ('Grip', build_grip), ('Magazine', build_mag), ('Stock', build_stock)): O[n] = f(); O[n].name = n
    O['Optic'], OZ = build_optic(); O['Optic'].name = 'Optic'; print('OPTIC sight', [round(v, 1) for v in OZ])
    tg = sm([(985, 352), (996, 350), (1001, 374), (996, 393), (988, 391), (990, 372)], 0, 3); O['Trigger'] = join('Trigger', [cast(tg, 4.2, 1.4, M['dk'], r=1.6)]); O['Trigger'].name = 'Trigger'
    O['Charger'] = join('Charger', [cq([(856, 224), (904, 220), (906, 250), (858, 253)], 16.5, 16.5, 1.0, M['dk'], r=2), ln(RP([(864, 230), (898, 227)], 16.5), 1, 16.6, M['edg'], .3)]); O['Charger'].name = 'Charger'
    taper_z(O['Receiver'], lambda x, z: (1 - .14 * _st(20, 32, z)) * (1 - .12 * _st(-60, -110, z))); taper_z(O['Housing'], lambda x, z: 1 - .22 * _st(-75, -100, z)); taper_z(O['Grip'], lambda x, z: 1 - .2 * _st(-120, -170, z)); taper_z(O['Magazine'], lambda x, z: 1 - .15 * _st(-120, -190, z)); taper_z(O['Shroud'], lambda x, z: 1 - .14 * _st(36, 46, z)); taper_z(O['Stock'], lambda x, z: (1 - .32 * _st(-10, -100, z)) * (1 - .18 * _st(14, 30, z)))
    tri_report(O)
    return finish(O, 'V1kT0r', {}, {'Magazine': P3(*R_(890, 600, 0)), 'Trigger': P3(*R_(990, 352, 0)), 'Charger': P3(*R_(880, 236, 0))})
