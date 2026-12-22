# THE BALBOA railed heavy revolver with a clamped light (game id bal, build id blb). Traced through the solved photo camera (refcam/blb_vp.py) on Uncommon Grade/The Balboa.jpg.
# Moving: Cylinder, Trigger, Hammer.
_h0 = open(os.path.join(_d, 'hbg_parts.py'), encoding='utf8').read().split('\ndef build_shroud()')[0]
exec(_h0.replace('hbg_vp.py', 'blb_vp.py'))
def tooth(u0, u1, v0, v1, Y, hw_top, dz, m, s=1):                                         # one rail tooth: near-face px box, chamfered to the crown
    a, zb = CAM.at_y(u0, v0, Y); b = Xn(u1, v1, Y); return fix_(xprism([(Y, zb), (Y, zb + dz * .45), (hw_top, zb + dz), (-hw_top, zb + dz), (-Y, zb + dz * .45), (-Y, zb), (-Y, zb - 1), (Y, zb - 1)], a, b, m))
Y0 = 16.5
def build_shroud():                                                                      # olive slab: flat crown, long sloped shoulder rising to the rear, vertical flank
    O_, O2, E, K, D, S, W = M['olv'], M['ol2'], M['ole'], M['blk'], M['dk'], M['stl'], M['wht']; p = []; hT = 9.0
    x0, x1 = Xn(118, 216, Y0), Xn(1096, 120, Y0); zr, zb = Zn(500, 194, Y0), Zn(700, 280, Y0); tp = [(112, 183), (225, 170), (340, 160), (500, 141.6), (640, 125), (760, 110), (850, 102), (1095, 88)]; print('SLAB', round(x0, 1), round(x1, 1), 'ridge', round(zr, 1), 'bottom', round(zb, 1), 'crown', [round(Zn(u, v, hT), 1) for u, v in tp])
    sec = lambda t: [(hT, t), (Y0, zr), (Y0, zb + 3.2), (Y0 - 3.2, zb), (-Y0 + 3.2, zb), (-Y0, zb + 3.2), (-Y0, zr), (-hT, t)]; st = [(x0, sec(Zn(112, 183, hT)))] + [(Xn(u, v, hT), sec(Zn(u, v, hT))) for u, v in tp[1:-1]] + [(x1, sec(Zn(1095, 88, hT)))]
    a = rloft(st, O_); cut(a, yprism(mx([(858, 134), (862, 131), (1093, 118.6), (1099, 120), (1110, 144), (1200, 144), (1200, 420), (850, 420), (850, 272), (858, 268), (863, 262), (862, 171)], Y0), -60, 60, O2)); bevel(a, .6, 2); T = tree(a)
    for s in (1, -1): cut(a, skp(T, rsq(813, 227.4, 854, 239.4, 5.6, -.06), -1.6, 3, s, K))
    p.append(a)
    for s in (1, -1):
        p += [skp(T, rsq(815, 229, 852, 237.8, 4, -.06), -1.4, -.5, s, S), lnC(T, [(124, 217), (400, 199), (700, 181), (858, 170.6)], s, E, .14), lnC(T, [(116, 184), (340, 161), (640, 126.4), (846, 103.4)], s, M['edg'], .13)]
        # hexagon monogram, name and numbers
        hx = [(687.6, 192.4), (716, 211), (716, 221), (711.4, 221.4), (711.4, 213.6), (687.6, 198.4), (663.6, 215.6), (663.6, 246.4), (687.6, 260), (711.4, 243), (711.4, 231.6), (716, 231), (716, 246), (687.6, 265), (659, 249), (659, 213)]; q = lambda L: plt(RP(L, Y0), s, Y0, W, .2)
        p += [q([(687.6, 192.4), (716, 211), (711.4, 213.6), (687.6, 198.4), (663.6, 215.6), (659, 213)]), q([(716, 211), (716, 221), (711.4, 221.4), (711.4, 213.6)]), q([(659, 213), (663.6, 215.6), (663.6, 246.4), (659, 249)]), q([(663.6, 246.4), (687.6, 260), (711.4, 243), (716, 246), (687.6, 265), (659, 249)]), q([(716, 231), (716, 246), (711.4, 243), (711.4, 231.6)])]
        p += [q([(668, 217), (672.4, 214), (672.4, 246), (668, 243)]), q([(668, 217), (684.6, 204.6), (684.6, 210), (672.4, 218.6)]), q([(672.4, 227), (684.6, 224.6), (684.6, 229.6), (672.4, 231.4)]), q([(688, 203), (693, 206), (693, 249), (688, 253)]), q([(693, 206), (708, 216.4), (708, 222), (703.4, 222), (703.4, 218.6), (693, 211.6)]), q([(703.4, 233), (708, 232.4), (708, 240), (693, 249), (693, 243.6), (703.4, 237)])]
        F_ = lambda L: p.append(q(L)); F_([(726, 198.4), (751, 196.6), (751, 201.6), (732.6, 203), (732.6, 227.6), (726, 228)]); F_([(732.6, 211), (747, 210), (747, 215), (732.6, 216)]); F_([(753, 211.4), (768, 210.4), (768, 215.4), (753, 216.4)]); F_([(775, 195), (799, 193.2), (799, 199), (779, 200.6), (779, 218.4), (799, 217), (799, 223), (775, 224.6), (772.4, 222), (772.4, 197.6)])
        p += [tx('MODEL: HC-U1', (726, 242), (798.6, 237), Y0, s, W, 11), tx('SN: 114389-G', (726, 256.6), (798.6, 251.6), Y0, s, W, 11)]
        p += chips([(790, 185, 12, 3), (806, 201, 7, 5), (603, 248, 3, 4), (612, 262, 5, 5), (600, 235, 3, 2)], Y0, s, M['chp2'], 3 + s) + [lnC(T, L, s, M['edg'], .1) for L in ([(616, 131), (638, 184)], [(609, 180), (650, 167), (724, 129)], [(180, 196), (206, 178)], [(300, 163), (307, 203), (290, 205)], [(696, 134), (716, 125)], [(770, 122), (796, 123)], [(130, 190), (150, 184)], [(340, 187), (386, 176)])] + [lnC(T, L, s, D, .1) for L in ([(580, 192), (632, 249)], [(626, 258), (651, 276)])]
    p.append(xprism([(10, zb + 4), (10, zr), (-10, zr), (-10, zb + 4)], x0 - 1, Xn(858, 200, Y0), D)); return J('Shroud', p)

def build_front():                                                                       # steel nose block, olive face, muzzle boss, barrel
    O_, O2, S, S2, D, K, E = M['olv'], M['ol2'], M['stl'], M['sil'], M['dk'], M['blk'], M['edg']; p = []; x0 = -7.5
    zs = lambda i: [(4.3 - i, 23.6 - i * .5), (13.9 - i, 6.4), (13.9 - i, -20), (11.8 - i, -26 + i * .5), (-11.8 + i, -26 + i * .5), (-13.9 + i, -20), (-13.9 + i, 6.4), (-4.3 + i, 23.6 - i * .5)]
    bk = rloft([(x0, zs(.7)), (x0 - .7, zs(0)), (Xn(112, 220, 14) - 1.5, zs(0))], S); p.append(bk); p.append(xprism([(3, 22), (12, 5.4), (12, -20), (9.6, -25), (-9.6, -25), (-12, -20), (-12, 5.4), (-3, 22)], x0 + .5, x0 - 3, O_)); xb = Xn(112, 220, 14) - 1.6; p.append(xprism([(4, 21), (12.6, 5), (12.6, -20), (-12.6, -20), (-12.6, 5), (-4, 21)], xb + 1, xb - 3, D))
    hb = lambda i, zt, z1: [(3.5 - i, zt - i), (9.6 - i, zt - 6.5), (9.6 - i, z1 + 2.6), (7.4 - i, z1 + i), (-7.4 + i, z1 + i), (-9.6 + i, z1 + 2.6), (-9.6 + i, zt - 6.5), (-3.5 + i, zt - i)]
    p.append(rloft([(-2.6, hb(1.9, 14, -14.6)), (-4.6, hb(0, 14, -14.6)), (x0 - 1, hb(0, 14, -14.6))], S)); lo = lambda i: [(7.6 - i, -15.2 - i * .3), (7.6 - i, -25), (5.4 - i, -31.6 + i), (-5.4 + i, -31.6 + i), (-7.6 + i, -25), (-7.6 + i, -15.2 - i * .3)]; q = rloft([(-2.8, lo(1.7)), (-4.8, lo(0)), (x0 - 2, lo(0))], O_); cut(q, lathe3(at3(0, 0, -22.6), at3(-4.6, 0, -22.6), [(0, 3.4), (1, 3.4)], K, 28)); p.append(q); p.append(lx(0, -22.6, [(-2.6, 3.3), (-2.6, 4.2), (-3.4, 4.2), (-3.4, 3.3)], S, 28)); p.append(lx(0, -22.6, [(-4.4, 3.5), (-4.4, 0)], K, 20))
    p.append(lx(0, 0, [(-3, 5.0), (-.7, 5.4), (0, 6.1), (0, 7.1), (-.8, 7.8), (-8, 7.8), (-8, 5.0)], S2, 64)); p.append(lx(0, 0, [(-1.6, 5.3), (-40, 5.3), (-40, 0)], K, 40)); n = 6
    for k in range(n): a = 2 * math.pi * k / n; p.append(strk([at3(-1.4 - 1.2 * j, 5.2 * math.cos(a + j * .12), 5.2 * math.sin(a + j * .12)) for j in range(9)], .5, D))
    T = tree(bk)
    for s in (1, -1): p += [lnC(T, [(63, 128), (80, 219)], s, E, .12), lnC(T, [(82, 220.6), (114, 219)], s, E, .1), lnC(T, [(81, 226), (88, 334)], s, E, .1), Lz([(88, 333), (124, 331)], 13.9, s, K, .35)]
    # lower mount: hooked steel lip, dark inner block, sling swivel
    Yh = 8.6; hk = cq([(86, 400), (124, 398), (124, 487), (63, 495.6), (58, 492), (64, 484), (83, 481), (92, 468), (90, 440)], Yh, Yh, 1.0, S, r=1.5); p.append(hk); p.append(cq([(118, 400), (176, 392), (176, 452), (120, 470)], 7.6, 7.6, 1, D, r=1)); [p.append(Lz([(66, 484), (83, 481.6), (92.6, 468), (90.6, 412)], Yh - .1, s, E, .22)) for s in (1, -1)]
    p.append(cq([(132, 452), (172, 446), (173, 488), (169, 494), (134, 497)], 5.4, 5.4, .8, D, r=1)); [p.append(yc(*R_(126, 477, 5), 1.6, s, 3, 5.4, M['brs'], 16)) for s in (1, -1)]
    c = CAM.at_y(147, 502, 2); c2 = CAM.at_y(149, 542, 2); a, b = at3(c[0], 0, c[1]), at3(c[0], 0, c2[1]); p.append(lathe3(a, b, [(0, 5.0), (.04, 5.9), (.8, 5.9), (.82, 5.5), (.86, 5.5), (.88, 5.9), (.97, 5.9), (1, 5.4)], M['pol'], 36)); xc, zc = c[0], c2[1]
    lp = [at3(xc - 1.2 - y * .36, y * .62, z) for y, z in [(5.0 * math.cos(t), zc - 1.2 + 7.6 * (math.sin(t) if math.sin(t) < 0 else math.sin(t) * .55)) for t in [2 * math.pi * k / 28 for k in range(29)]]]; p.append(strk(lp, 1.15, M['blg'])); return J('Front', [q for q in p if q])

def build_rail():
    S, S2, D, K, E = M['stl'], M['sil'], M['dk'], M['blk'], M['edg']; p = []; Yr = 5.6
    zg = Zn(400, 118, Yr); zb = Zn(400, 127, Yr); xa, xb = Xn(103, 135, Yr), Xn(1083, 85, Yr); print('RAIL', round(zg, 1), round(zb, 1), round(xa, 1), round(xb, 1)); p.append(bevel(xprism([(Yr, zg), (Yr, zg - 1.4), (4.2, zb), (-4.2, zb), (-Yr, zg - 1.4), (-Yr, zg)], xa, xb, S), .2, 1))
    web = cq([(100, 134), (860, 96), (860, 112), (640, 128), (500, 146), (340, 166), (225, 175), (105, 186)], 4.0, 4.0, .3, S, r=.5)
    for u0, u1, v0, v1 in ((113, 240, 137.6, 157), (271, 383, 133, 150), (410, 515, 125, 142), (542, 640, 118.6, 131)): cut(web, yprism(mx(rsq(u0, v0, u1, v1, 8, -.06), 4), -40, 40, K))
    p.append(web)
    for s in (1, -1): p += [Lz([(100, 186), (226, 176), (330, 166)], 7.6, s, S, .5)]
    p.append(xprism([(8.6, zb - 5.4), (8.6, zb - 9), (-8.6, zb - 9), (-8.6, zb - 5.4)], Xn(108, 180, 8), Xn(420, 150, 8), D))
    N_ = [(222, 241), (263, 282), (304, 323), (343.6, 362.4), (383, 400.6), (423.4, 440.6), (461, 477), (498, 515), (535.4, 551), (570.6, 587), (605.6, 622), (641.6, 657), (676.4, 691.4), (711, 725.6), (744.6, 759), (777.4, 791.4), (809.6, 823), (841, 854.4), (871.4, 885), (902, 915), (931.6, 945), (961, 973)]
    V_ = lambda u: 125 - (u - 230) * (125 - 90) / (961 - 230) if u < 700 else 102.4 - (u - 700) * .0465
    for a, b in N_:
        xm = Xn(a, 110, Yr); xn = Xn(b, 110, Yr); t = fix_(xprism([(Yr, zg - .2), (Yr, zg + 1.3), (3.5, zg + 3.0), (-3.5, zg + 3.0), (-Yr, zg + 1.3), (-Yr, zg - .2)], xm, xn, S)); bevel(t, .22, 1); p.append(t)
    # front sight: base block and ramp blade
    p.append(cq([(97, 119), (107, 115), (196, 113), (200, 122), (198, 127), (104, 132), (98, 126)], 5.8, 5.8, 1.0, S, r=1)); p.append(cq([(95.6, 113), (96, 104), (108, 88), (164, 85), (176, 106.6), (189, 105), (193, 110), (193, 114), (100, 119)], 3.0, 3.0, .7, S, r=1.2)); [p.append(Lz([(97, 104.6), (109, 88.8), (163, 85.8)], 2.8, s, E, .16)) for s in (1, -1)]
    # rear sight: ramped base, notched leaf, drum
    zs = Zn(1000, 86, 8); bs = cq([(972, 90), (977, 76), (988, 68), (1018, 66), (1066, 64), (1066, 84.6), (985, 91.6)], 8.0, 8.0, 1.6, S, r=1.5); p.append(bs); p.append(cq([(988, 72), (1000, 46), (1010, 45), (1027, 52), (1027, 66), (990, 74)], 4.6, 1.5, .4, S, r=1, y=3.6)); p.append(cq([(988, 72), (1000, 46), (1010, 45), (1027, 52), (1027, 66), (990, 74)], -2.4, 1.5, .4, S, r=1, y=-3.6))
    lf = cq([(1031, 66), (1031, 53), (1038, 45), (1058, 43), (1061, 47), (1061, 66)], 6.6, 6.6, .9, S, r=1); zt = Zn(1045, 44, 6.6); cut(lf, xprism([(1.5, zt - 3.4), (1.5, zt + 6), (-1.5, zt + 6), (-1.5, zt - 3.4)], Xn(1000, 50, 0), Xn(1100, 50, 0), K)); p.append(lf); print('REAR SIGHT', round(zt, 1), 'x', round(Xn(1034, 50, 0), 1), 'FRONT', round(Zn(136, 86.4, 3), 1))
    for k in range(8): a = at_px(1037 + 3.0 * k, 44.6 - .1 * k, 6.4); p.append(strk([a, a + Vector((0, -4.4, 0))], .24, D)); p.append(strk([Vector((a.x, -a.y, a.z)), Vector((a.x, -a.y + 4.4, a.z))], .24, D))
    for s in (1, -1): q = R_(1043, 75, 8.0); p += [yc(q[0], q[1], 2.0, s, 7, 8.2, K, 28), yc(q[0], q[1], 1.65, s, 7, 9.0, S2, 28), yc(q[0], q[1], 1.2, s, 7, 9.2, S, 24), plt(RP([(998, 81), (1005, 80.6), (1004, 84), (1000, 84.4)], 8), s, 8, K, .15), Lz([(986, 77), (1018, 75.4), (1066, 73)], 7.9, s, E, .16)]
    p.append(cq([(1066, 74), (1078, 75), (1084, 80), (1084, 86), (1064, 88)], 7, 7, .8, S, r=1)); return J('Rail', [q for q in p if q])

def build_side():                                                                        # bolted side rails (both flanks)
    S, D, K, E, G = M['stl'], M['dk'], M['blk'], M['edg'], M['gun']; p = []; Ys = 20.2
    r1 = cq([(143, 235), (147, 233), (342, 220), (349, 228), (351, 302), (346, 306), (152, 318), (146, 306)], Ys, 2.4, 1.3, S, r=1, y=Ys - 2.4); r2 = cq([(505, 208), (551, 204.6), (557, 210), (558.6, 276), (553, 279.6), (508, 283)], Ys, 2.4, 1.3, S, r=1, y=Ys - 2.4)
    for a, b in ((166, 187.4), (210, 235.6), (259, 283), (306, 330)): cut(r1, yprism(mx([(a, 200), (b, 200), (b + 4.6, 330), (a + 5, 330)], Ys), Ys - 2.4, 60, S))
    cut(r2, yprism(mx([(518, 190), (537, 190), (540, 300), (522, 300)], Ys), Ys - 2.4, 60, S)); 
    for o, u, v in ((r1, 177, 271.4), (r2, 527.6, 245)):
        q = R_(u, v, Ys); cut(o, lathe3(at_px(u, v, Ys + 3), at_px(u, v, Ys + 3) - Vector((0, 5.9, 0)), [(0, 4.75), (1, 4.75)], K, 40)); p += [ring for ring in (yc(q[0], q[1], 4.6, 1, Y0, Ys - 1.9, K, 36), yc(q[0], q[1], 3.7, 1, Y0, Ys - 1.6, S, 36), yc(q[0], q[1], 1.9, 1, Y0, Ys - 1.5, K, 24), strk([at3(CAM.at_y(u, v, Ys - 1.7)[0] + 4.25 * math.cos(t), Ys - 1.7, CAM.at_y(u, v, Ys - 1.7)[1] + 4.25 * math.sin(t)) for t in [2 * math.pi * k / 32 for k in range(33)]], .42, K), ann2_(CAM.at_y(u, v, Ys - 1.9), Ys))]
    bevel(r1, .35, 1); bevel(r2, .35, 1); p += [r1, r2]; return twin(J('SideRail', [q for q in p if q]))
def ann2_(q, Ys): return strk([at3(q[0] + 1.95 * math.cos(t), Ys - 1.56, q[1] + 1.95 * math.sin(t)) for t in [2 * math.pi * k / 24 for k in range(25)]], .1, M['sil'])

def ang_(u, v, Y, z, r):                                                                  # angle on a round body (r) where photo row v lands
    x = Xn(u, v, Y + r * .9); return min((math.radians(k * .5) for k in range(-160, 161)), key=lambda a: abs(CAM.proj(x, Y + r * math.cos(a), z + r * math.sin(a))[1] - v))
def cwin(xa, xb, a0, a1, r, Y, z, m, k):                                                 # rounded window laid on a round body
    n = 14; rc = abs(xb - xa) * .3; V = []; F = []; top = lambda t: a0 - (rc - math.sqrt(max(0, rc * rc - max(0, rc - t * abs(xb - xa), t * abs(xb - xa) - abs(xb - xa) + rc) ** 2))) / r
    for i in range(n + 1):
        t = i / n; x = xa + (xb - xa) * t; b0 = top(t)
        for j in range(9): a = b0 + (a1 - b0) * j / 8; V.append(tuple(at3(x, Y + r * math.cos(a), z + r * math.sin(a))))
    for i in range(n):
        for j in range(8): q = 9 * i + j; F.append((q, q + 1, q + 10, q + 9))
    o = _mesh('cw', V, F, m); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces)
    if sum((f.normal.dot(f.calc_center_median() - at3((xa + xb) / 2, Y, z)) for f in b.faces)) < 0: bmesh.ops.reverse_faces(b, faces=b.faces)
    g = bmesh.ops.extrude_face_region(b, geom=b.faces[:]); [setattr(v, 'co', v.co - (v.co - at3(v.co.x, Y, z)).normalized() * .6) for v in g['geom'] if isinstance(v, bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free()
    L = [Vector(V[9 * i + 8]) for i in range(0)] + [Vector(V[j]) for j in range(8, -1, -1)] + [Vector(V[9 * i]) for i in range(1, n)] + [Vector(V[9 * n + j]) for j in range(9)]; return join('cw', [o, strk(L, .32, k)])
def build_light():                                                                       # clamped tactical light on the near flank
    S, S2, O_, O2, D, K, E = M['stl'], M['sil'], M['olv'], M['ol2'], M['dk'], M['blk'], M['edg']; p = []; Yl = 23.0; zl = Zn(122, 395, Yl); z2 = Zn(612, 344, Yl); print('LIGHT z', round(zl, 1), round(z2, 1)); zl = (zl + z2) / 2; Rt = 10.6; X_ = lambda u, r=Rt: Xn(u, 395 - (u - 120) * .095, Yl + r * .92)
    oc = lambda r, k=0: [(Yl + r / math.cos(math.pi / 8) * math.cos(math.pi / 8 + k * 0 + math.pi / 4 * i), zl + r / math.cos(math.pi / 8) * math.sin(math.pi / 8 + math.pi / 4 * i)) for i in range(8)]
    xf, xe = X_(130, 11), X_(246, 11); bz = rloft([(xf + 1.2, oc(10.1)), (xf, oc(11.0)), (xe, oc(11.0)), (xe - .9, oc(10.2))], S); cut(bz, lathe3(at3(xf + 3, Yl, zl), at3(xf - 7, Yl, zl), [(0, 9.4), (.25, 9.3), (1, 7.6)], K, 40)); p.append(bz)
    p += [lx(Yl, zl, [(xf + 1.3, 8.9), (xf + 1.3, 9.9), (xf + .4, 9.9), (xf + .4, 8.9)], S2, 48), lx(Yl, zl, [(xf - 1.6, 9.2), (xf - 3, 6.8), (xf - 6.6, 2.4)], S2, 40)]; ln = [lx(Yl, zl, [(xf - .8, 9.0), (xf - .5, 5), (xf - .3, 0)], M['blu'], 40)]
    for k in range(8): a = math.pi / 8 + math.pi / 4 * k; p.append(strk([at3(xf - .3, Yl + 11.9 * math.cos(a), zl + 11.9 * math.sin(a)), at3(xe + 3.6, Yl + 11.9 * math.cos(a), zl + 11.9 * math.sin(a))], .14, E))
    x1, x2 = X_(266, 12), X_(296, 13); p.append(lx(Yl, zl, [(xe + 5.2, 10.2), (xe + 4.6, 11.15), (xe - 1, 11.95), (xe - 4.6, 11.95), (xe - 4.6, 10.2)], M['olr'], 72)); p.append(lx(Yl, zl, [(xe + 1, 0), (xe + 1, 10.4), (X_(380), 10.4), (X_(560), 10.2), (X_(560), 0)], O_, 64))
    wv = lambda k_: [(Yl + (13.1 + .95 * max(-.7, min(.7, 1.6 * math.cos(8 * t))) - k_) * math.cos(t), zl + (13.1 + .95 * max(-.7, min(.7, 1.6 * math.cos(8 * t))) - k_) * math.sin(t)) for t in [2 * math.pi * i / 96 for i in range(96)]]; p.append(rloft([(x1 + .6, wv(1.2)), (x1 - .5, wv(0)), (x2 + .5, wv(0)), (x2 - .6, wv(1.2))], S))
    c = X_(306, 13); p.append(lx(Yl, zl, [(c + 2.3 * math.cos(t), 11.8 + 2.3 * math.sin(t)) for t in [math.pi * k / 20 for k in range(21)]], M['olr'], 96)); p.append(lx(Yl, zl, [(c - 2.4, 10), (c - 2.4, 10.9), (c - 4, 10.9), (c - 4, 10)], D, 56))
    # recessed grip windows on the tube
    for k in range(8):
        a = math.pi / 4 * k + .1; xa, xb = X_(350), X_(374); w = .2; P4 = [(xa, a - w), (xa, a + w), (xb - 4, a + w), (xb - 4, a - w)]; p.append(strk([at3(x, Yl + 10.42 * math.cos(t), zl + 10.42 * math.sin(t)) for x, t in P4 + P4[:1]], .22, D)); p.append(fix_(_mesh('gw', [tuple(at3(x, Yl + r * math.cos(t), zl + r * math.sin(t))) for r in (10.0, 10.5) for x, t in P4], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], O2)))
    # clamp: split ring + two-storey block bolted to the side rail
    c0, c1 = X_(384, 12.4), X_(519, 12.4); cl = lx(Yl, zl, [(c0, 10.2), (c0, 12.0), (c0 - .6, 12.6), (c1 + .6, 12.6), (c1, 12.0), (c1, 10.2)], S, 96); T = tree(cl)
    for u0, u1, v0, v1 in ((402, 436, 382, 425), (471, 508, 374, 418)): P_ = [(u0 + 1, v1), (u0 - 1, v0 + 12), (u0 + 3, v0 + 4), (u0 + 11, v0 + 1), (u1 - 8, v0 - 1), (u1 - 1, v0 + 3), (u1, v0 + 10), (u1 - 3, v1 - 3)]; p.append(cwin(X_((u0 + u1) / 2 - 17, 12.6), X_((u0 + u1) / 2 + 17, 12.6), ang_(u0 + 17, v0, Yl, zl, 12.6), ang_(u0 + 17, v0, Yl, zl, 12.6) - 1.15, 12.82, Yl, zl, D, K))
    p.append(cl); Yb = 29.5; b1 = cq([(367, 205), (503, 196), (504, 229), (368, 240)], Yb, (Yb - Y0 + 2) / 2, 1.0, S, r=1, y=(Yb + Y0 - 2) / 2); b2 = cq([(368, 247), (504, 238), (505, 262), (508, 271), (508, 312), (374, 322), (372, 280), (369, 274)], Yb, (Yb - Y0 + 2) / 2, .8, S, r=1, y=(Yb + Y0 - 2) / 2); b3 = cq([(371, 238), (502, 228), (502, 240), (371, 250)], Yb - 1.4, (Yb - Y0) / 2, .3, K, r=.5, y=(Yb - 1.4 + Y0 - 1) / 2); p += [b1, b2, b3]
    p += [Lz([(368, 205.4), (502, 196.6)], Yb - .3, 1, E, .22), Lz([(369, 247.4), (503, 238.4)], Yb - .2, 1, E, .18), Lz([(372, 281), (440, 275), (508, 270.4)], Yb, 1, E, .22)]; zt = CAM.at_y(367, 205, Yb)[1]
    for u, v in ((386, 190.6), (459, 185.6)):
        g = CAM.at_z(u, v, zt) if hasattr(CAM, 'at_z') else None
        if g: p.append(strk([at3(g[0] + 3.6 * math.cos(t), g[1] + 3.6 * math.sin(t), zt + .02) for t in [2 * math.pi * k / 24 for k in range(25)]], .22, K))
    for u, v in ((386, 299.6), (495.6, 291)): q = R_(u, v, Yb); p += [yc(q[0], q[1], 3.0, 1, Yb - 1, Yb + .15, K, 32), yc(q[0], q[1], 2.6, 1, Yb - 1, Yb + .8, S, 32), yc(q[0], q[1], 1.9, 1, Yb, Yb + 1.3, S2, 28), yc(q[0], q[1], .85, 1, Yb, Yb + 1.36, K, 6)]
    for u0, v0, v1 in ((409, 281, 324), (472, 276, 317)): a, b = at_px(u0, v0, Yb - .3), at_px(u0 + 5, v1, Yb - .2); p.append(lathe3(a, b, [(0, 1.7), (.85, 1.7), (1, .5)], D, 16))
    # rear rings and fluted tail cap
    for u0, u1, r in ((521, 543, 12.2), (547, 556, 11.0)): xa, xb = X_(u0, r), X_(u1, r); p.append(lx(Yl, zl, [(xa, 10), (xa, r - .8), (xa - .8, r), (xb + .8, r), (xb, r - .8), (xb, 10)], O_ if r > 12 else O2, 64))
    xa, xb = X_(561, 11.8), X_(664, 11.2); tc = lx(Yl, zl, [(xa + 1.4, 0), (xa + 1.4, 10.6), (xa, 11.8), (xa - 6, 11.7), (xb + 2.2, 11.3), (xb + .4, 10.4), (xb, 9), (xb, 0)], S, 72); TC = tree(tc)
    for k in range(9): a = 2 * math.pi * k / 9 + .16; d = lambda x, r: at3(x, Yl + r * math.cos(a), zl + r * math.sin(a)); cut(tc, lathe3(d(xb - 3, 12.5), d(X_(592, 11.6), 12.5), [(0, 2.0), (.9, 2.0), (1, 1.0)], D, 16))
    p.append(tc); return J('Light', [q for q in p if q]), J('OpticGlass', ln) if False else join('Lens', ln)

def build_lower():
    O_, O2, E, S, S2, D, K, W, G = M['olv'], M['ol2'], M['ole'], M['stl'], M['sil'], M['dk'], M['blk'], M['wht'], M['gun']; p = []; Y = 14.6; Yf = 13.4
    lo = cq([(125, 300), (850, 262), (850, 308), (784, 315.6), (783.6, 333), (776, 336), (560, 356), (126, 336)], Y, Y, 2.0, O_, r=1); p.append(lo)
    fr = cq([(592, 398), (594, 392), (742, 377), (742, 340), (838, 325), (838, 312), (842, 362), (842, 399), (806, 403), (800, 402), (745, 408), (600, 423), (593, 419)], Yf, Yf, 1.6, S, r=1); p.append(cq([(836, 363), (873, 359), (880, 368), (888, 379), (888, 393), (836, 400)], Yf, Yf, .5, S, r=1)); p.append(cq([(872, 366), (885, 370.6), (1078, 350), (1080, 356), (890, 379), (876, 380)], Yf, Yf, .5, S, r=1)); p.append(cq([(884, 348), (1090, 326), (1090, 356), (886, 378)], Yf - 3, Yf - 3, .5, D, r=1)); p.append(fr); p.append(cq([(560, 345), (745, 330), (745, 380), (600, 396), (560, 400)], Yf - 3.4, Yf - 3.4, .5, K, r=1)); p.append(cq([(744, 300), (840, 296), (840, 365), (744, 380)], Yf - 1, Yf - 1, .5, S, r=1))
    for s in (1, -1):
        q = R_(757.6, 317.6, Y); p += [yc(q[0], q[1], 2.5, s, Y - 1, Y + .15, K, 32), yc(q[0], q[1], 2.1, s, Y - 1, Y + .6, G, 32), yc(q[0], q[1], 1.2, s, Y, Y + .75, S2, 24), yc(q[0], q[1], .6, s, Y, Y + .85, K, 6)]; q = R_(712, 352, Yf - 3.4); p += [yc(q[0], q[1], 2.7, s, 8, Yf - 2.8, G, 32), yc(q[0], q[1], 1.7, s, 8, Yf - 2.7, K, 24)]
        p += [plt(RP([(785, 318), (811, 314.6), (811, 326), (785, 329)], Yf), s, Yf - .6, K, .25), Lz([(786, 330), (809, 327.4)], Yf - .2, s, M['edg'], .25), Lz([(746, 341), (745.6, 408)], Yf, s, K, .35), Lz([(662, 377.6), (742, 368)], Yf - 3, s, M['edg'], .3), Lz([(594, 394.6), (742, 378.6)], Yf - .3, s, M['edg'], .16), Lz([(842, 363), (872, 360)], Yf - .2, s, M['edg'], .2), Lz([(886, 371.4), (1076, 351)], Yf - .3, s, M['edg'], .26)]
        w = lambda L: plt(RP(L, Yf), s, Yf, W, .2); p += [w([(780.4, 358.6), (796, 370.6), (796, 379), (780.4, 366), (765, 382), (765, 374)])] + [w(ov(u, v, 3.3, 3.6, 14)) for u, v in ((769, 392.4), (780.4, 391), (791.6, 389.8))]
        p += [plt(RP([(846, 371), (852, 370), (852, 397), (846, 398)], Yf), s, Yf - .3, O2, .4), Lz([(845, 398), (845, 370.6), (853, 369.6)], Yf, s, K, .25)]
        # crane blocks in front of the cylinder
        p.append(cq([(861, 219), (889, 216), (897, 223), (898, 285), (859, 291)], 16.0, 3, 1.0, S, r=1, y=s * 13)); p.append(cq([(857, 293), (893, 288.6), (893, 350), (847, 357), (849, 336), (856, 322)], 16.0, 3, 1.0, S, r=1, y=s * 13)); p += [Lz([(863, 233.4), (894, 230)], 15.9, s, M['edg'], .3), Lz([(880.6, 293), (881, 349)], 16, s, K, .28)]
        # guard body: front leg with flared toe, screw
        q = R_(922.6, 398.6, 8); p += [yc(q[0], q[1], 2.3, s, 7, 8.15, K, 28), yc(q[0], q[1], 1.9, s, 7, 8.6, G, 28), yc(q[0], q[1], 1.1, s, 8, 8.8, S2, 20), yc(q[0], q[1], .5, s, 8, 8.9, K, 6)]
    # bottom rail
    zt = Zn(300, 443, 5); zu = Zn(240, 462.6, 5); xa, xb = Xn(122, 460, 5), Xn(584, 415, 5); p.append(xprism([(6.4, zt + 6), (6.4, zt - 1), (3.8, zu), (-3.8, zu), (-6.4, zt - 1), (-6.4, zt + 6)], xa, xb, D)); print('BOTRAIL', round(zt, 1), round(zu, 1))
    for a, b in ((174, 206), (233, 251), (271, 290.6), (309, 328.6), (347, 366), (384, 403), (421.6, 440), (459, 476.6), (495, 512), (530, 547), (564, 581)): t = fix_(xprism([(5.4, zu + .2), (5.4, zu - 2.0), (3.6, zu - 3.0), (-3.6, zu - 3.0), (-5.4, zu - 2.0), (-5.4, zu + .2)], Xn(a, 460, 5.4), Xn(b, 460, 5.4), M['pol'])); bevel(t, .2, 1); p.append(t)
    p.append(cq([(560, 395), (590, 392), (592, 420), (578, 416), (560, 420)], 9, 9, 1, D, r=1)); return J('Lower', [q for q in p if q])

def build_guard():
    O_, O2, D, K, E = M['olv'], M['ol2'], M['dk'], M['blk'], M['edg']; p = []; Y = 8.0; yg = 5.6
    p.append(cq([(890, 380), (1078, 356), (1090, 366), (1090, 420), (1082, 404), (1067, 391), (960, 404.6), (944, 412), (934, 434), (931.6, 482), (922, 495), (874, 502.4), (884, 471), (886, 440)], Y, Y, 1.2, O_, r=1)); ft = vprism([(888, 380), (900, 378), (898, 498), (875, 502.4), (871, 499), (882, 472), (886, 440)], lambda u, v: 7.8, O_, .8); p.append(ft)
    g = cq(sm([(900, 420), (900, 494), (924, 494.6), (985, 523), (990, 523.4), (1048, 516), (1070, 508), (1083, 492), (1086, 474), (1090, 430), (1090, 372), (1040, 372)], 4, 8, 4), yg, yg, 1.3, O_, r=1.5); ho = sm([(931, 484), (934, 434), (944, 412), (960, 404.6), (1062, 391.6), (1074, 403), (1074.6, 482), (1063, 497), (1047, 505), (985, 515), (955, 499.6)], 5, 9, 4); cut(g, yprism(mx([q[:2] for q in ho], yg), -40, 40, O2)); bevel(g, .5, 2); p.append(g); T = tree(g)
    for s in (1, -1): p += [lnC(T, [(955, 503), (987, 518), (1050, 508.6), (1070, 499), (1082, 484)], s, E, .16), Lz([(895.6, 382), (894.6, 498)], Y, s, K, .28), Lz([(884.6, 470), (875, 490)], 7.7, s, E, .24)] + chips([(985, 402, 5, 2), (1032, 382, 3, 1.6), (906, 412, 2, 4), (912, 446, 3, 3), (983, 388, 3, 3)], Y, s, M['chp2'], 9 + s)
    return J('Guard', [q for q in p if q])

ZC, Rc = -13.8, 23.0
def build_cylinder():
    S, S2, D, K, E = M['cyl'], M['sil'], M['dk'], M['blk'], M['edg']; p = []; xf = -195.6; X_ = lambda u, r=Rc: Xn(u, 247, r); x3, x4, x5 = X_(1054), X_(1094), X_(1116); print('CYL', round(X_(922), 1), round(x3, 1), round(x4, 1), round(x5, 1)); xf = X_(921)
    sec = lambda R: [(R * math.cos(t), ZC + R * math.sin(t)) for t in [2 * math.pi * i / 96 for i in range(96)]]
    dr = rloft([(xf + 1.4, sec(Rc - 1.5)), (xf, sec(Rc)), (x3 + .6, sec(Rc)), (x3, sec(Rc - .7))], S)
    ch = [math.radians(90 + 60 * i) for i in range(6)]; ph = math.radians(-10.5); ch = [a + ph for a in ch]; xw = X_(996)
    for a in ch:
        b = a + math.radians(30); c, s_ = math.cos(b), math.sin(b); f = lambda x, r, w: tuple(at3(x, r * c - w * s_, ZC + r * s_ + w * c)); cut(dr, lathe3(at3(xw, (Rc + .6) * c, ZC + (Rc + .6) * s_), at3(xf + 6, (Rc + .6) * c, ZC + (Rc + .6) * s_), [(0, 5.9), (1, 5.9)], S, 40)); y, z = 13.8 * math.cos(a), ZC + 13.8 * math.sin(a); cut(dr, lathe3(at3(xf + 4, y, z), at3(xf - 16, y, z), [(0, 3.4), (1, 3.4)], K, 28)); p.append(lx(y, z, [(xf - 15, 3.45), (xf - 15, 0)], K, 20))
    bevel(dr, .3, 1); p.append(dr); p.append(lx(0, ZC, [(x3 + .2, 17), (x3 + .2, Rc - .9), (x3 - .9, Rc - .9), (x3 - .9, 17)], K, 72))
    bd = rloft([(x3 - .8, sec(Rc - .2)), (x3 - 1.6, sec(Rc + .6)), (x4 + .6, sec(Rc + .6)), (x4, sec(Rc - .2))], S)
    for i in range(6):
        b = math.radians(60 * i) + ph; w = math.radians(15); xa, xb = x3 - 3.6, x4 + 2.6; R_i = lambda r, n=9: [(r * math.cos(b + t), ZC + r * math.sin(b + t)) for t in [-w + 2 * w * k / (n - 1) for k in range(n)]]; q = R_i(Rc - 1.5) + R_i(Rc + 6)[::-1]; cut(bd, fix_(xprism(q, xa, xb, D)))
        for t in (-w, w): p.append(strk([at3(xa, (Rc + .62) * math.cos(b + t), ZC + (Rc + .62) * math.sin(b + t)), at3(xb, (Rc + .62) * math.cos(b + t), ZC + (Rc + .62) * math.sin(b + t))], .16, E))
    bevel(bd, .2, 1); p.append(bd); p.append(lx(0, ZC, [(x4 + .2, 17), (x4 + .2, Rc - .5), (x4 - .9, Rc - .5), (x4 - .9, 17)], K, 72)); p.append(lx(0, ZC, [(x4 - .8, 0), (x4 - .8, Rc - .3), (x4 - 1.8, Rc + .5), (x5 + 1, Rc + .5), (x5, Rc - .6), (x5, 0)], S, 84)); p.append(lx(0, ZC, [(xf + 2.6, 0), (xf + 2.6, 2.6), (xf, 4)], S2, 28))
    global CX; CX = (xf + x5) / 2; return J('Cylinder', p)

def build_receiver():
    O_, O2, E, S, S2, D, K, W, G = M['olv'], M['ol2'], M['ole'], M['stl'], M['sil'], M['dk'], M['blk'], M['wht'], M['gun']; p = []; Y = 16.5
    # steel top strap + frame ring round the window
    p.append(cq([(856, 128), (1100, 114), (1104, 136), (1000, 139.4), (884, 147), (879, 156), (879, 214), (862, 222), (852, 222)], 12.6, 12.6, .8, S, r=1)); [p.append(plt(RP([(910, 137), (972, 132.6), (972, 139), (910, 144)], 12.6), s, 12.6, K, .15)) for s in (1, -1)]
    # rear wedge: ramps down from the crown to the hammer
    a, b, d = CAM.at_y(1108, 109, 9.4), CAM.at_y(1124, 153, Y), CAM.at_y(1224, 169, Y - 1); zl = CAM.at_y(1114, 200, Y)[1]
    hv = [(a[0], 9.4, a[1]), (b[0], Y, b[1]), (b[0], Y, zl), (d[0], Y - 1, zl), (d[0], Y - 1, d[1]), (a[0], 9.4, zl)]; V = [tuple(at3(x, y, z)) for x, y, z in hv] + [tuple(at3(x, -y, z)) for x, y, z in hv]
    wd = fix_(_mesh('wd', V, [(0, 1, 4), (1, 2, 3, 4), (0, 5, 2, 1), (6, 7, 10), (7, 8, 9, 10), (6, 11, 8, 7), (0, 4, 10, 6), (0, 6, 11, 5), (3, 9, 10, 4), (5, 11, 8, 9, 3, 2)], O_)); cut(wd, fix_(xprism([(3.9, a[1] + 9), (3.9, d[1] - 5), (-3.9, d[1] - 5), (-3.9, a[1] + 9)], Xn(1150, 120, 0), d[0] - 6, O2))); p.append(bevel(wd, .5, 1)); p.append(vprism([(1078, 89), (1095, 88), (1110, 111), (1126, 152), (1117, 182), (1112, 182), (1113, 152), (1097, 118), (1078, 119)], lambda u, v: 9 + (Y - 9) * max(0, min(1, (v - 89) / 58)), O_, .7))
    pt = cq([(1093, 117), (1099, 119), (1113, 152), (1114, 181), (1118, 204), (1118, 288), (1100, 332), (1080, 366), (1086, 330), (1096, 270), (1096, 150)], 13.4, 13.4, .5, D, r=1); p.append(pt)
    rc = cq([(1115, 182), (1119, 181), (1214, 172.4), (1230, 172), (1262, 171.6), (1276, 172), (1274, 250), (1262, 268), (1240, 283), (1228, 296), (1205, 336), (1198, 349), (1186, 354.6), (1080, 367), (1100, 330), (1117, 290), (1120, 208)], Y, Y, 3.0, O_, r=1.5); T0 = tree(rc)
    for s in (1, -1): cut(rc, skp(T0, [(1138, 247), (1161, 244), (1161, 272), (1138, 275)], -2.4, 3, s, K))
    p.append(rc); T = tree(rc); bpv = cq([(1272, 171), (1281, 176), (1284, 181), (1279, 257), (1268, 275), (1258, 276), (1270, 250)], 14.4, 14.4, 1.0, S, r=1); p.append(bpv)
    pl = [(1121, 209), (1232, 199.6), (1233, 202), (1229, 270), (1226, 275.4), (1118, 288)]
    for s in (1, -1):
        p.append(plt(RP(pl, Y), s, Y, O_, .7)); p += [Lz(pl + pl[:1], Y + .05, s, K, .4), Lz([(1123, 210.6), (1230, 201.6)], Y + .7, s, M['edg'], .16), Lz([(1120, 288.8), (1225, 276.6)], Y + .1, s, M['edg'], .16)]; Yp = Y + .7
        for u, v in ((1221, 215.4), (1217, 262)): q = R_(u, v, Yp); p += [yc(q[0], q[1], 1.6, s, Y, Yp + .1, K, 24), yc(q[0], q[1], 1.3, s, Y, Yp + .3, G, 24)]; q = CAM.at_y(u, v, Yp); p += [strk([mir(at3(q[0] + 1.0 * math.cos(t), Yp + .32, q[1] + 1.0 * math.sin(t)), s), mir(at3(q[0] - 1.0 * math.cos(t), Yp + .32, q[1] - 1.0 * math.sin(t)), s)], .16, K) for t in (.6, 2.17)]
        w = lambda L, h=0: plt(RP(L, Yp), s, Yp + h, W, .2); p += [Lz([(1195, 212), (1211, 249), (1174.6, 252.4), (1193.6, 212)], Yp + .1, s, W, .34), w([(1191.6, 222.6), (1196.4, 222), (1195, 237), (1192.4, 237.6)]), w(ov(1193.6, 244.4, 2.4, 2.6, 12)), tx('SN: 114389-G', (1165, 268), (1212, 262.4), Yp, s, W, 9)]
        p.append(plt(RP([(1138, 246.6), (1161, 244), (1161, 272), (1138, 275)], Yp), s, Yp, K, .12))
        p.append(cq([(1139, 258), (1163, 255), (1161, 249), (1141, 251)], Yp + 1.4, 1.4, .5, S, r=.8, y=s * Yp)); p.append(cq([(1140, 262), (1160, 260), (1160, 268), (1140, 270)], Yp - .2, 1.0, .4, S, r=.8, y=s * (Yp - 1.2))); p.append(Lz([(1138, 275), (1161, 272)], Yp, s, M['edg'], .24))
        p.append(plt(RP([(1108, 343), (1112, 330), (1118, 325), (1153, 322.6), (1157, 327), (1154, 336), (1148, 339), (1114, 344)], Y), s, Y, K, .25)); p.append(cq([(1111, 341), (1115, 331), (1119, 327), (1151, 324.6), (1155, 328), (1152, 335), (1146, 338)], Y + 1.9, 1.6, .8, S, r=1, y=s * (Y + .3)))
        p += [lnC(T, [(1122, 199), (1160, 196.4), (1236, 189)], s, M['edg'], .13), lnC(T, [(1119, 292), (1101, 332), (1083, 364)], s, E, .18)] + chips([(1132, 218, 8, 6), (1140, 230, 6, 9), (1128, 240, 3, 5), (1175, 305, 5, 1.6)], Yp, s, M['chp2'], 15 + s)
        p.append(cq([(1080, 366), (1090, 340), (1097, 340), (1092, 366)], 12, 2, .4, D, r=1, y=s * 10))
    return J('Receiver', [q for q in p if q])

def build_grip():
    G, P2, K, S, D = M['grp'], M['gpn'], M['blk'], M['stl'], M['dk']; p = []; Y = 14.6
    gv = [(1093, 374, 10.4), (1112, 364, 10.4), (1190, 353, 10.4), (1205, 334, 10.4), (1226, 297, 10.4), (1240, 284, 10.2), (1256, 284, 10.0), (1265, 292, 10.0), (1266, 306, 10.2), (1243, 337, 10.4), (1235, 358, 10.4), (1235, 378, 10.4), (1245, 400, 11.2), (1268, 416, 12.4), (1284, 434, 14.0), (1292, 450, Y), (1348, 628, Y), (1351, 640, Y), (1346, 656, Y), (1219, 719, Y), (1217, 705, Y), (1220, 692, Y), (1227, 679, Y), (1172, 496, Y), (1160, 474, 13.4), (1126, 464, 11.4), (1092, 448, 10.4)]
    N = len(gv); I1, I2 = 2 * N, 2 * N + 1; f1, f2, f3, f4 = list(range(0, 13)) + [I1, 26], [12, 13, 14, I2, I1], list(range(14, 24)) + [I2], [I1, I2, 23, 24, 25, 26]; gi = [(1126, 412, 10.6), (1172, 460, 14.3)]; far = lambda f: tuple(i + N if i < N else i + 2 for i in f); Q = [(CAM.at_y(u, v, h), h) for u, v, h in gv]
    g = fix_(_mesh('gr', [tuple(at3(q[0], h, q[1])) for q, h in Q] + [tuple(at3(q[0], -h, q[1])) for q, h in Q] + [tuple(at3(CAM.at_y(u, v, h)[0], sg * h, CAM.at_y(u, v, h)[1])) for sg in (1, -1) for u, v, h in gi], [tuple(f) for f in (f1, f2, f3, f4)] + [far(f) for f in (f1, f2, f3, f4)] + [(i, (i + 1) % N, N + (i + 1) % N, N + i) for i in range(N)], G)); b_ = bmesh.new(); b_.from_mesh(g.data); bmesh.ops.triangulate(b_, faces=[f for f in b_.faces if len(f.verts) > 4], ngon_method='EAR_CLIP'); b_.to_mesh(g.data); b_.free(); p.append(bevel(g, 3.0, 3, 24)); T = tree(g)
    pn = sm([(1180, 484), (1188, 473), (1200, 468), (1262, 458.6), (1268, 461), (1272, 470), (1322, 620), (1323, 632), (1314, 645), (1246, 679), (1236, 679), (1230, 670), (1181, 500)], 0, 4, 3); st = [[(1183, 489), (1187, 481), (1194, 475), (1205, 472.6), (1193, 503), (1185, 497)], [(1208, 472), (1244.6, 465.6), (1245, 486), (1266, 507), (1265, 523), (1241, 527), (1236, 514), (1216, 517.6), (1197.6, 506)], [(1249, 464), (1262, 462), (1267, 467), (1270, 479), (1268, 494), (1248, 482)], [(1272.6, 485), (1284.6, 518), (1271, 521)], [(1186, 512.6), (1210, 528), (1201, 555)], [(1221, 526), (1234.6, 523), (1235, 531), (1213, 601), (1205, 567)], [(1239, 530), (1265, 527), (1262, 585), (1247.6, 593), (1235, 550)], [(1270.6, 527), (1286, 523.6), (1294, 547), (1291, 585), (1266.6, 587)], [(1231, 560), (1241, 595), (1226, 633), (1217, 611)], [(1297, 562), (1308, 586), (1300, 589.6), (1295, 585)], [(1246, 599), (1254, 595), (1290.6, 599), (1286, 618), (1278, 625), (1257, 619)], [(1298, 597), (1310.6, 594), (1320, 622), (1318, 633), (1303, 644.6), (1289, 631)], [(1242.6, 608), (1260, 640), (1240, 676), (1236, 675), (1228, 643)], [(1266, 641), (1278, 630.6), (1295, 648.6), (1280, 657)], [(1264, 646), (1272.6, 662), (1247, 674)]]
    rn = random.Random(12)
    for s in (1, -1):
        P0 = [q[:2] for q in pn]; p.append(plt(RP(P0, Y), s, Y, P2, .12)); p.append(Lz(P0 + P0[:1], Y, s, K, .4))
        for q in st:
            c = (sum(a for a, b in q) / len(q), sum(b for a, b in q) / len(q)); L = [(c[0] + (a - c[0]) * .97, c[1] + (b - c[1]) * .97) for a, b in q]; p.append(cq(L, Y + 1.2, .9, .35, M['pad'], r=.6, y=s * (Y + .3)))
            x0, x1, y0, y1 = min(a for a, b in q), max(a for a, b in q), min(b for a, b in q), max(b for a, b in q); ins = lambda u, v: sum(((q[i][1] > v) != (q[i - 1][1] > v)) and (u < (q[i - 1][0] - q[i][0]) * (v - q[i][1]) / (q[i - 1][1] - q[i][1] + 1e-9) + q[i][0]) for i in range(len(q))) % 2; k = 0
            while k < (x1 - x0) * (y1 - y0) / 17:
                k += 1; u, v = rn.uniform(x0, x1), rn.uniform(y0, y1); u2, v2 = c[0] + (u - c[0]) * 1.14, c[1] + (v - c[1]) * 1.14
                if ins(u2, v2): a = CAM.at_y(u, v, Y + 1.2); p.append(pip_(mir(at3(a[0], Y + 1.16, a[1]), s), rn.uniform(.3, .46), M['pip'] if k % 3 else M['pad']))
        # front strap ribs and backstrap ticks cut as dark inlays that follow the surface
        for k in range(12): u, v = 1284 + 4.3 * k, 446 + 13.4 * k; p.append(Lz([(u, v), (u - 1.6, v + 10)], Y - .4, s, D, .3))
        if s == 1:
            for k in range(15): v = 508 + 11.6 * k; e = CAM.at_y(1172 + (v - 496) * 56 / 186, v, Y); w = 4.8; p.append(strk([at3(e[0] + .1, w, e[1] + 1.2), at3(e[0] + .1, 0, e[1]), at3(e[0] + .1, -w, e[1] - 1.2)], .95, M['blk2']))
        p.append(plt(RP([(1249, 692), (1308, 662), (1310, 671), (1250, 702)], Y), s, Y, D, .3)); p.append(Lz([(1249, 692), (1308, 662), (1310, 671)], Y + .1, s, K, .35)); p.append(Lz([(1118, 366), (1158, 360.6), (1159, 364.6), (1119, 369.6)], 10.4, s, D, .3))
    return J('Grip', [q for q in p if q])

def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('blb_' + n, a, b, **{**dict(metal=.55, rough=.5, wear='#cfccc4', edge=1.3, scratch=.7, dirt=1.0, patch=.4, pits=.3, rust=.1), **k}, seed=sd)
    M['olv'] = W_('olv', '#6f6d57', '#62604b', 89901, metal=.1, rough=.58, wear='#e0ddd2', edge=2.2, scratch=.9, dirt=1.2, patch=.6); M['ol2'] = W_('ol2', '#54523f', '#484635', 89902, metal=.1, rough=.66, edge=.5); M['ole'] = W_('ole', '#8a8770', '#7a7762', 89903, metal=.1, rough=.5, edge=.2, dirt=.3)
    M['stl'] = W_('stl', '#6e6d69', '#605f5b', 89904, metal=.55, rough=.46, wear='#cfccc6', edge=1.6, scratch=.7); M['st2'] = M['stl']; M['sil'] = W_('sil', '#8a8883', '#787671', 89905, metal=.7, rough=.36, wear='#e8e4dd', edge=1.6, scratch=.7); M['cyl'] = W_('cyl', '#827f79', '#726f69', 89906, metal=.65, rough=.42, wear='#d6d2ca', edge=1.7, scratch=.7, dirt=1.1); M['gun'] = W_('gun', '#4c4b49', '#403f3d', 89907, metal=.5, rough=.5, edge=1.0); M['blg'] = M['gun']
    M['dk'] = W_('dk', '#343332', '#2a2928', 89908, metal=.4, rough=.6, wear='#7c776f', edge=.8); M['pol'] = W_('pol', '#3a3a39', '#2f2f2e', 89909, metal=.35, rough=.5, wear='#8b867e', edge=1.2); M['blk'] = W_('blk', '#111110', '#0c0c0b', 89910, metal=.1, rough=.75, edge=.2, dirt=.3); M['blk2'] = simple('blb_blk2', '#050506', rough=.8)
    M['grp'] = W_('grp', '#46535a', '#3b474e', 89911, metal=.0, rough=.7, wear='#7f8c92', edge=.7, scratch=.2, dirt=.9); M['gpn'] = W_('gpn', '#34363a', '#2b2d30', 89912, metal=.0, rough=.75, edge=.3); M['pad'] = W_('pad', '#3f4347', '#34373b', 89913, metal=.0, rough=.82, wear='#5b5f64', edge=.7, pits=.6); M['pip'] = W_('pip', '#474b50', '#3c4044', 89918, metal=.0, rough=.7, edge=.2, scratch=0, dirt=.5); M['olr'] = W_('olr', '#6b6953', '#5e5c48', 89919, metal=.1, rough=.55, edge=.35); M['brs'] = W_('brs', '#7a653a', '#66532e', 89914, metal=.7, rough=.4)
    M['edg'] = W_('edg', '#a8a59b', '#98958b', 89915, metal=.4, rough=.4, edge=.2, scratch=.2, dirt=.3); M['gye'] = M['edg']; M['wht'] = W_('wht', '#c6c3b4', '#b4b1a2', 89916, metal=.0, rough=.6, edge=0, scratch=.6, dirt=.4, patch=0); M['chp'] = M['edg']; M['chp2'] = W_('chp2', '#3a3830', '#302e27', 89917, metal=.1, rough=.7, edge=0); M['gd2'] = M['stl']; M['pin'] = M['dk']; M['gy2'] = M['stl']; M['lens'] = simple('blb_lens', '#0a1512', rough=.05); M['blu'] = simple('blb_blu', '#1c2a55', rough=.12)
    O = {}
    for n, f in (('Shroud', build_shroud), ('Front', build_front), ('Rail', build_rail), ('SideRail', build_side), ('Lower', build_lower), ('Guard', build_guard), ('Cylinder', build_cylinder), ('Receiver', build_receiver), ('Grip', build_grip)): O[n] = f(); O[n].name = n; print('PART', n, len(O[n].data.polygons), flush=True)
    O['Light'], O['Lens'] = build_light(); O['Light'].name = 'Light'; O['Lens'].name = 'Lens'; S, E = M['stl'], M['edg']
    tr = cq(sm([(a_ + 5, b_) for a_, b_ in [(1008, 388), (1052, 384), (1055, 410), (1052, 440), (1046, 464), (1030, 486), (1020, 491), (1012, 492), (1001, 487), (1000, 482), (1018, 458), (1024, 432), (1021, 414), (1010, 400)]], 2, 12, 4), 3.3, 3.3, 1.2, S, r=1); O['Trigger'] = J('Trigger', [tr]); O['Trigger'].name = 'Trigger'
    hm = [cq(sm([(1133, 121), (1144, 116), (1148, 108), (1162, 99), (1184, 94), (1200, 94.6), (1208, 100), (1207, 108), (1194, 112), (1182, 120), (1172, 134), (1168, 150), (1165, 165), (1130, 165)], 2, 11, 4), 3.4, 3.4, .8, S, r=1)]
    for k in range(9): a = at_px(1152 + 5.0 * k, 105.4 - 2.4 * k + .15 * k * k, 0); hm.append(strk([a + Vector((0, 3.2, .1)), a + Vector((0, -3.2, .1))], .36, E if k % 2 else M['dk']))
    O['Hammer'] = J('Hammer', hm); O['Hammer'].name = 'Hammer'
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(xat(px, py, y), 1), round(zp(px, py, y), 1)); pr('GRIP', 1190, 520); pr('TRIG', 1030, 440); pr('FORE', 600, 380); tri_report(O)
    return finish(O, 'BALBOA', {}, {'Cylinder': P3(*R_(*CAM.proj(CX, 0, ZC), 0)), 'Trigger': P3(*R_(1034, 388, 0)), 'Hammer': P3(*R_(1150, 165, 0))})
_nrm0 = normals
def normals(o, *a, **k): n = o.name.split('.')[0]; return _nrm0(o, 40) if n in ('Front', 'Grip', 'Guard') else _nrm0(o, 30) if n in ('Light', 'Cylinder', 'Receiver') else _nrm0(o, 12) if n == 'Shroud' else _nrm0(o, *a, **k)
