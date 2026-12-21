# P.E.B v3 parts (exec'd by build_pbx.py). Traced on refs/myth/pbx_side.png (ref as-is, muzzle left, 0.65 mm/px, bore V 380).
# Built with the B-11 / Graduation section toolkit (memory never-quick-template-guns), not the v2 quick template.
# Ref parts: upper + lower olive prong bars (chamfered, three window slots each) with dark claw tips; perforated rusty steel vent panels
# under / over the bars (VentU / VentL slide); exposed emitter: ringed muzzle, slotted sleeve, big steel coil drum with copper windows and
# end bosses (Coil spins); four capacitor tubes; braided blue hoses; olive upper receiver with own gear badge + stamps; boxed sight;
# lower receiver with own XX mark and label; rear housing with coil window, slot, top capacitor, silver trim, grille; mag with warning
# label; textured pistol grip; triangular strut stock. Moving: Coil, Magazine, Trigger, VentU, VentL.
_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
BV_ = 380; WK_ = 1.22                                             # WK_: user asked for a wider gun (2026-12-21)
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
PU = [(5, 168), (11, 172), (15.5, 181), (15.5, 205), (17.5, 208), (17.5, 240), (15, 250), (11, 259), (6, 264)]       # upper prong section
PD = [(6, 500), (11, 505), (15, 511), (17.5, 520), (17.5, 588), (15.5, 592), (15.5, 626), (11, 636), (5, 642)]       # lower prong section
BU = [(7, 184), (14, 188), (20, 200), (21.5, 228), (24.5, 233), (24.5, 270), (20, 286), (14, 298), (8, 302)]   # upper receiver section
BL = [(8, 448), (15, 452), (21, 462), (24.5, 476), (24.5, 520), (21.5, 525), (21.5, 588), (15, 600), (8, 608)]     # lower receiver section
HS_ = [(8, 228), (15, 232), (22, 245), (24, 300), (27, 306), (27, 400), (21, 428), (14, 440), (8, 444)]  # rear housing section

SPU = [(96, 170, 262), (330, 178, 263), (562, 186, 264)]                          # loft stations: upper / lower prong, receivers, housing
SPD = [(80, 530, 642), (330, 514, 621), (562, 504, 600)]
SBU = [(552, 186, 302), (664, 189, 300), (694, 190, 282), (1000, 200, 270), (1024, 224, 262, 17)]
SBL = [(552, 452, 605), (664, 452, 586), (692, 470, 581), (800, 470, 563), (900, 470, 562), (1006, 446, 556, 20)]
SHO = [(1000, 270, 440, 24), (1040, 262, 440), (1180, 262, 439), (1194, 238, 438), (1250, 230, 437), (1320, 236, 434), (1346, 260, 420, 22)]

def prong(up):
    O_, OD, D, B, N2, N3, E = M['ol'], M['od'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg']; p = []
    if up:
        prof, outl = PU, [(100, 170), (560, 186), (562, 262), (160, 264), (150, 255), (112, 186)]
        sl_ = [(255, 208, 330, 222), (345, 208, 412, 222), (428, 208, 496, 222)]; claw = [(30, 176), (98, 170), (150, 252), (186, 340), (148, 346), (96, 268), (52, 266), (32, 214)]
        rim = [(150, 255), (560, 262)]; lip = [(112, 186), (560, 190)]
    else:
        prof, outl = PD, [(176, 520), (560, 504), (562, 600), (100, 640), (86, 630), (180, 528)]
        sl_ = [(262, 568, 332, 582), (346, 566, 416, 580), (430, 564, 506, 578)]; claw = [(42, 610), (110, 520), (176, 520), (190, 455), (228, 455), (200, 540), (106, 640), (66, 642)]
        rim = [(180, 528), (560, 512)]; lip = [(100, 636), (560, 598)]
    if up: b = hull_loft(SPU, 17.5, O_, 13, [(100, 150), (580, 150), (580, 290), (160, 290), (150, 255), (112, 186)])
    else: b = hull_loft(SPD, 17.5, O_, 13, [(176, 480), (580, 480), (580, 680), (60, 680), (86, 630), (180, 528)])
    for s in (1, -1):
        for u0, v0, u1, v1 in sl_: sidecut(b, rr(u0, v0, u1, v1, 6, 3), 8, s)
    for s in (1, -1): p += recess(b, [(158, 192), (536, 200), (534, 238), (176, 236)] if up else [(176, 562), (536, 540), (534, 584), (150, 616)], 17.4, s)
    p.append(b)
    for s in (1, -1):
        p += [plt(rr(u0 - 2, v0 - 2, u1 + 2, v1 + 2, 7, 3), s, 8.2, B, .1) for u0, v0, u1, v1 in sl_]
        p += edges(SPU if up else SPD, 17.5, s, 13, E, 170 if up else 190, 552)
        p += hexs(548, (outl[1][1] + outl[2][1]) / 2, s, 17.5, 2.6) + hexs(200, (outl[1][1] + outl[2][1]) / 2 + (4 if up else 0), s, 17.5, 2.0)
    # dark claw tip: wrapped block with an inner rib and a pad
    CS = [(5, 166), (11, 170), (17, 184), (18, 330), (13, 342), (7, 348)] if up else [(7, 450), (13, 456), (18, 468), (18, 630), (12, 642), (6, 646)]
    c = clip_(xpr(CS, 20, 236, D, 0), claw, 3.6, D)
    for s in (1, -1): sidecut(c, [(u + (8 if up else 6), v + (6 if up else -4)) for u, v in claw[1:5]], 16.0, s)
    for s in (1, -1):
        sidecut(c, [(48, 196), (88, 188), (100, 214), (110, 250), (78, 250), (60, 236)] if up else [(66, 600), (96, 560), (126, 560), (110, 604), (88, 628), (72, 624)], 12.5, s)
        sidecut(c, [(112, 268), (134, 268), (158, 322), (142, 326)] if up else [(140, 540), (176, 480), (196, 472), (184, 520), (160, 546)], 11.0, s)
    p.append(c)
    for s in (1, -1):
        p += hexs(*((122, 226) if up else (150, 604)), s, 18.0, 2.0) + [bp([(54, 200), (84, 194), (94, 214), (62, 222)] if up else [(76, 596), (98, 566), (118, 566), (104, 596)], 1.2, .5, N3, s * 12.2), plt(rr(66, 206, 86, 212, 2, 1) if up else rr(78, 600, 98, 606, 2, 1), s, 13.4, B, .1)]
    # wrap bands + top steps along the bar (surface rhythm)
    v0, v1 = (outl[1][1], outl[2][1]) if up else (outl[0][1], outl[2][1])
    for u in (232, 338, 424, 530):
        va, vb = (172 + (u - 100) * 16 / 460, 264) if up else (522 - (u - 176) * 16 / 384, 640 - (u - 100) * 40 / 460)
        p.append(belt(SPU if up else SPD, 17.5, u, u + 9, OD, 1.0))
    p.append(bp([(150, (170 if up else 634)), (560, (184 if up else 599)), (560, (189 if up else 603)), (150, (175 if up else 638))], 4.5, .8, D, 0))
    return p

def vent(up):                                                      # perforated rusty steel panel sliding over the prong
    S, R, B, N3, E = M['stl'], M['vst'], M['blk'], M['gy3'], M['edg']; p = []
    v0, v1 = (268, 334) if up else (446, 520)
    for u0, u1 in ((228, 396), (400, 538)):
        o = bp([(u0, v0), (u1, v0), (u1 + 4, v0 + 6), (u1 + 4, v1 - 4), (u1, v1), (u0, v1), (u0 - 4, v1 - 6), (u0 - 4, v0 + 6)], 15.0, 1.4, R, 0)
        rows = (302, 318) if up else (472, 488)
        for s in (1, -1):
            for j, v in enumerate(rows):
                for k in range(int((u1 - u0 - 16) / 10)): cut(o, cyl('vh', P(u0 + 10 + 10 * k + (5 if j else 0), v), 2.4, s * 11, s * 17, 'Y', 8))
        p.append(o)
        for s in (1, -1): p += [gl([(u0, v0 + 10), (u1, v0 + 10)], s, 15.1, .35, E), plt([(u0 + 6, v0 + 3), (u0 + 26, v0 + 3), (u0 + 26, v0 + 7), (u0 + 6, v0 + 7)], s, 15.1, N3, .12)]
    p.append(bp([(222, v0 + 4), (544, v0 + 4), (544, v1 - 4), (222, v1 - 4)], 10.5, .4, B, 0))    # dark backing behind the holes
    return p

def build_prongs():
    return J('Prongs', [o for o in prong(True) + prong(False) if o])

def build_body():
    O_, OD, D, B, N2, N3, E = M['ol'], M['od'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg']; p = []
    u = hull_loft(SBU, 24.5, O_, 14)
    for s in (1, -1):
        sidecut(u, [(580, 274), (660, 274), (694, 282), (680, 290), (580, 290)], 21.5, s); sidecut(u, rr(838, 218, 990, 252, 6, 3), 23.4, s)
    p.append(u)
    l = hull_loft(SBL, 24.5, O_, 14)
    for s in (1, -1): sidecut(l, [(694, 472), (900, 472), (900, 478), (694, 478)], 22.5, s); sidecut(l, rr(946, 466, 996, 556, 6, 3), 21.0, s)
    p.append(l)
    for s in (1, -1):
        p += emblem(600, 240, 17, s, 24.6, M['wh']) + [btxt('SRL-HG-7754-F', 912, 226, 11, s, 24.4, M['wh'], 0, .9, .01), btxt('CAL. 12 Fmm E-19S', 912, 244, 8.5, s, 24.4, M['wh'], 0, .9, .01)]
        p += [bp(rr(840, 220, 988, 250, 5, 3), .7, .3, OD, s * 23.6)] + edges(SBU, 24.5, s, 14, E, 556, 1016)
        p += hexs(570, 270, s, 24, 2.4) + hexs(1008, 228, s, 23, 2.2) + hexs(570, 590, s, 24, 2.4) + hexs(990, 548, s, 23, 2.0)
        p += [plt(stroke([(862 + 22 * k, 496), (884 + 22 * k, 532)], 6), s, 24.5, M['wh'], .15) for k in (0, 1)] + [plt(stroke([(884 + 22 * k, 496), (862 + 22 * k, 532)], 6), s, 24.55, M['wh'], .15) for k in (0, 1)]
        p += [plt(rr(612, 556, 690, 578, 2, 1), s, 24.4, M['wh'], .1), plt(rr(615, 559, 687, 575, 1, 1), s, 24.55, OD, .1)]
        p += edges(SBL, 24.5, s, 14, E, 556, 1002)
        p += [yc(952 + 8 * (j % 5) + (j // 5 % 2) * 4, 474 + 8 * (j // 5), 1.2, s, 20, 21.6, B, 6) for j in range(50) if 474 + 8 * (j // 5) < 552]
    # top rail under the sight
    t = bp([(800, 186), (1002, 192), (1002, 204), (800, 200)], 12.0, .8, N2, 0)
    for k in range(8): pcut(t, [(808 + 24 * k, 178), (820 + 24 * k, 178), (820 + 24 * k, 191), (808 + 24 * k, 191)])
    p.append(t)
    # magwell lip and saddle bands round the core
    p += [bp([(804, 556), (980, 556), (980, 570), (804, 570)], 20.0, 1.0, N2, 0)]
    return J('Body', [wide(o, WK_) for o in p if o] + build_chassis())

def build_coil():                                                  # exposed emitter core (spins)
    S, S2, C, B, D, N3, BR = M['cst'], M['cst'], M['cop'], M['blk'], M['dk'], M['sil'], M['brs']; p = []
    p += [xtube('mz', [(470, 0), (470, 22), (472, 30), (480, 33), (500, 33), (502, 30), (512, 30), (514, 33), (540, 33), (544, 30), (560, 30), (560, 0)], 0, BV_, S, 40)]
    p += [xtube('mb', [(462, 0), (462, 14), (476, 14), (476, 0)], 0, BV_, B, 24), xtube('mr', [(466, 20), (466, 25), (470, 25), (470, 20)], 0, BV_, N3, 32)]
    sv = xtube('sv', [(556, 0), (556, 36), (560, 39), (650, 39), (654, 36), (654, 0)], 0, BV_, S, 40)
    for k in range(4):
        for a in (0, 1): pcut(sv, rr(574 + 20 * k, 348 + 40 * a, 586 + 20 * k, 372 + 40 * a, 5, 2))
    p += [sv, xtube('si', [(556, 0), (556, 28), (654, 28), (654, 0)], 0, BV_, B, 24)]
    # big drum: steel shell, copper winding windows, end bosses
    dr = xtube('dr', [(654, 0), (654, 44), (660, 50), (668, 52), (826, 52), (834, 50), (840, 44), (840, 0)], 0, BV_, S, 48)
    for a in range(6):
        t = a * math.pi / 3
        o = gbox('dw', X(820), X(730), -14, 14, 40, 56); o.data.transform(Matrix.Translation((0, 0, Z(BV_))) @ Matrix.Rotation(t, 4, 'X')); cut(dr, o)
    p.append(dr)
    p += [xtube('dc', [(730 + 2.4 * q, 0), (730 + 2.4 * q, 47.5), (731.2 + 2.4 * q, 48.6), (732.4 + 2.4 * q, 47.5), (732.4 + 2.4 * q, 0)], 0, BV_, C, 32) for q in range(37)]
    p += [xtube('de', [(668, 51.6), (668, 54.0), (684, 54.0), (684, 51.6)], 0, BV_, N3, 48), xtube('de', [(810, 51.6), (810, 54.0), (826, 54.0), (826, 51.6)], 0, BV_, N3, 48)]
    for a in range(12): o = gbox('rb', X(700), X(690), -2.4, 2.4, 50, 54.6); o.data.transform(Matrix.Translation((0, 0, Z(BV_))) @ Matrix.Rotation(a * math.pi / 6, 4, 'X')); p.append(mat(bevel(o, .4, 1), N3))
    for s in (1, -1):
        p += [yc(705, 378, 9.0, s, 40, 53.6, N3, 28), yc(705, 378, 5.6, s, 40, 54.4, S, 24), yc(705, 378, 2.0, s, 40, 54.8, B, 6)]
        p += [yc(790, 372, 12.0, s, 40, 53.6, N3, 28), yc(790, 372, 8.0, s, 40, 54.4, S, 24), yc(790, 372, 3.0, s, 40, 54.8, B, 6)] + [plt(stroke([(790 + 15 * math.cos(q), 372 + 15 * math.sin(q)) for q in (a, a + .7)], 1.2), s, 53.4, B, .12) for a in (0, 1.6, 3.2, 4.8)]
    return J('Coil', [o for o in p if o])

def build_chassis():                                               # what holds the gun together: spine, core clamps, vent rails, grip bridge
    S, C, B, D, N2, N3, BR, E = M['cst'], M['cop'], M['blk'], M['dk'], M['gy2'], M['sil'], M['brs'], M['edg']; p = []
    # capacitor tubes into the receiver, with collars
    for v, y in ((306, 16), (344, -18), (398, 18), (432, -14)):
        p += [xtube('ct', [(836, 0), (836, 11), (840, 12.4), (900, 12.4), (902, 11.6), (1000, 11.6), (1000, 0)], y, v, S, 28)]
        p += [xtube('cc', [(u, 11.4), (u, 13.6), (u + 6, 13.6), (u + 6, 11.4)], y, v, N3, 28) for u in (850, 880)] + [xtube('ck', [(900, 11.4), (900, 13.0), (912, 13.0), (912, 11.4)], y, v, BR, 28)]
    # rear coil stack seen through the housing window
    p += [xtube('rc', [(930, 0), (930, 22), (1090, 22), (1090, 0)], 0, 362, D, 32)]
    for k in range(10):
        u = 940 + 15 * k
        p += [xtube('rr', [(u, 21.6), (u, 26), (u + 4, 26), (u + 4, 21.6)], 0, 362, N3, 32), xtube('rw', [(u + 4, 21.6), (u + 4, 24.6), (u + 11, 24.6), (u + 11, 21.6)], 0, 362, C if k % 3 else BR, 28)]
    # bulkhead behind the core: ties upper receiver, lower receiver and rear housing into one frame
    p += [bp([(842, 262), (930, 262), (930, 480), (842, 480), (836, 470), (836, 272)], 25.0, 2.0, D, 0), bp([(926, 262), (1060, 262), (1060, 322), (926, 322)], 20.0, 1.6, D, 0), bp([(926, 402), (1064, 402), (1064, 480), (926, 480)], 20.0, 1.6, D, 0)]
    for s in (1, -1):
        for v in (282, 460): p += hexs(858, v, s, 25, 2.6)
        p += [gl([(842, 270), (842, 472)], s, 25, .4, E)]
    # yokes: upper and lower jaws gripping the drum and the slotted sleeve
    for u0, u1, r in ((664, 686, 53.0), (812, 834, 52.0), (560, 574, 38.5), (640, 652, 38.5)):
        rp = r / MMPX
        for a, b in ((268, BV_ - rp + 9), (BV_ + rp - 9, 486)):
            o = bp([(u0, a), (u1, a), (u1, b), (u0, b)], 19.0 if r > 45 else 15.0, 1.4, N3, 0); xcut(o, BV_, r + .4, u0 - 4, u1 + 4, 0, 40); p.append(o)
            p += [q for s in (1, -1) for q in hexs((u0 + u1) / 2, a + 14 if a < 300 else b - 14, s, 19.0 if r > 45 else 15.0, 2.2)]
        p.append(xtube('yk', [(u0 + 2, r + .4), (u0 + 2, r + 3.4), (u1 - 2, r + 3.4), (u1 - 2, r + .4), (u0 + 2, r + .4)], 0, BV_, N3, 48))
    # steel deck rails closing the gap between receivers and core
    p += [bp([(556, 276), (846, 270), (846, 302), (690, 302), (664, 318), (556, 318)], 18.0, 1.6, N3, 0), bp([(556, 442), (664, 442), (690, 458), (846, 458), (846, 484), (556, 484)], 18.0, 1.6, N3, 0)]
    for o in p[-2:]: xcut(o, BV_, 40 , 550, 658, 0, 40); xcut(o, BV_, 55, 652, 850, 0, 40)
    # rails the vent panels slide on, bolted under / over the prongs and run back into the receivers
    p += [bp([(150, 254), (600, 258), (600, 276), (150, 276)], 11.0, 1.2, D, 0), bp([(180, 512), (600, 498), (600, 522), (180, 540)], 11.0, 1.2, D, 0)]
    for u in (206, 316, 430, 540): p += [bp([(u, 256), (u + 12, 256), (u + 12, 290), (u, 290)], 9.0, .8, N2, 0), bp([(u, 498), (u + 12, 498), (u + 12, 532), (u, 532)], 9.0, .8, N2, 0)]
    # bridge from the lower receiver under the housing to the grip, and the trigger guard bow
    p += [bp([(980, 424), (1170, 424), (1170, 452), (1060, 460), (1010, 500), (980, 500)], 15.0, 1.8, M['ol'], 0)]
    g = bp([(992, 440), (1080, 440), (1086, 524), (1010, 524), (992, 506)], 6.5, 1.2, M['ol'], 0); pcut(g, [(1014, 462), (1058, 462), (1064, 512), (1018, 512), (1012, 502)]); p.append(g)
    return [o for o in p if o]

def build_housing():
    O_, OD, D, B, N2, N3, E = M['ol'], M['od'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg']; p = []
    HO = [(1000, 270), (1040, 262), (1180, 262), (1192, 238), (1250, 230), (1320, 236), (1342, 258), (1344, 420), (1330, 434), (1060, 440), (1000, 440)]
    h = hull_loft(SHO, 27, O_, 15)
    for s in (1, -1):
        sidecut(h, rr(930, 326, 1092, 398, 12, 3), 12, s)                   # coil window
        sidecut(h, rr(1110, 326, 1226, 346, 6, 3), 23, s); sidecut(h, rr(1172, 374, 1226, 388, 5, 2), 24, s)
        sidecut(h, rr(1270, 358, 1342, 396, 6, 3), 23.5, s)                   # grille pocket
        sidecut(h, rr(1050, 288, 1092, 300, 4, 2), 25, s)
    p.append(h)
    p += [xtube('tc', [(1094, 0), (1094, 10), (1098, 12.6), (1196, 12.6), (1200, 10), (1200, 0)], 0, 262, M['stl'], 32), xtube('tk', [(1088, 0), (1088, 8), (1096, 8), (1096, 0)], 0, 262, N3, 20)]
    for s in (1, -1):
        p += [bp(cr2([(1192, 238), (1210, 236), (1232, 300), (1236, 430), (1218, 432), (1214, 300)], 3), 1.6, .6, M['stl'], s * 26.5)]   # silver trim band
        p += mesh(1276, 1336, 364, 392, 5.0, 4.4, s, 23.7, 1.5) + [plt(rr(1272, 360, 1340, 394, 4, 2), s, 23.6, M['sil'], .12)]
        p += [btxt('DANGER - EXPOSED CONDUCTORS', 1100, 412, 6.5, s, 26.8, M['wh'], 0, .9, .01), plt([(1022, 420), (1030, 404), (1038, 420)], s, 26.8, M['wh'], .12)]
        p += [btxt('CHARGE BANK 4 A', 1150, 362, 5.5, s, 26.8, M['wh'], 0, .9, .01), btxt('SRL-CPU 2', 1290, 296, 5.5, s, 26.4, M['wh'], 0, .9, .01)] + emblem(1268, 316, 16, s, 26.6, M['wh'])
        p += [yc(1070 + 9 * k, 294, 1.5, s, 24, 27.2, B, 8) for k in range(3)] + hexs(1312, 252, s, 26, 2.2) + hexs(1330, 420, s, 26, 2.2) + hexs(1020, 430, s, 26, 2.0)
        p += [bx(1150, 1176, *yb(s, 22, 28.4), 374, 388, N3, .8)] + edges(SHO, 27, s, 15, E, 1040, 1340)
    p.append(clip_(xpr([(w + 1, v) for w, v in HS_], 1336, 1352, D, 0), [(1336, 250), (1352, 262), (1352, 420), (1336, 432)], 1.0, D))
    # triangular strut stock
    st = bp([(1136, 596), (1250, 500), (1264, 436), (1322, 430), (1326, 474), (1170, 646), (1140, 648)], 12.0, 2.6, O_, 0)
    p.append(st)
    for s in (1, -1): p += [grv(dens([(1170, 600), (1306, 466)], 3), s, 12, .6), grv(dens([(1186, 622), (1316, 478)], 3), s, 12, .5)] + hexs(1176, 628, s, 12, 2.2) + hexs(1300, 462, s, 12, 2.2)
    p.append(bp([(1220, 430), (1330, 430), (1330, 462), (1250, 462)], 14.0, 1.4, D, 0))
    return J('Housing', [o for o in p if o])

def build_grip():
    O_, B, D, E = M['ol'], M['blk'], M['dk'], M['edg']; p = []
    GO = cr2([(1056, 432), (1150, 432), (1150, 560), (1186, 624), (1176, 648), (1130, 650), (1100, 590), (1070, 520)], 3)
    g = clip_(xpr([(10, 428), (14, 438), (15, 470), (15, 630), (12, 650)], 1050, 1196, O_, 0), GO, 3.0, O_)
    for s in (1, -1): sidecut(g, cr2([(1090, 480), (1128, 480), (1132, 560), (1160, 626), (1134, 630), (1106, 568)], 3), 13.4, s)
    p.append(g)
    for s in (1, -1):
        p += [yc(1098 + 6 * (j % 5) + (j // 5 % 2) * 3 + 0.4 * (j // 5) * 2.2, 490 + 7 * (j // 5), .95, s, 13, 14.5, B, 6) for j in range(90) if 490 + 7 * (j // 5) < 620]
        p += [gl(dens([(1064, 452), (1070, 520), (1100, 590), (1130, 648)], 3), s, 15.1, .35, E)] + hexs(1138, 466, s, 15, 1.8)
    return J('Grip', [o for o in p if o])

def build_mag():
    D, B, N2, N3, E = M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg']; p = []
    m = clip_(xpr([(13, 556), (17, 562), (18, 580), (18, 690), (15, 702)], 812, 974, D, 0), [(814, 556), (970, 556), (970, 692), (958, 706), (826, 706), (814, 694)], 2.0, D)
    for s in (1, -1): sidecut(m, rr(830, 574, 952, 684, 6, 3), 17.0, s)
    p.append(m)
    for s in (1, -1):
        p += [plt(rr(860, 610, 940, 640, 2, 1), s, 17.2, M['org'], .12), btxt('CAUTION', 900, 618, 7, s, 17.4, B, 0, .9, .02), plt(rr(866, 626, 934, 636, 1, 1), s, 17.35, M['wh'], .1)]
        p += [grv([(834, 590 + 22 * k), (948, 590 + 22 * k)], s, 17, .4) for k in range(4) if k != 1] + hexs(826, 694, s, 18, 1.6) + hexs(958, 694, s, 18, 1.6)
    p += [bp([(822, 694), (966, 694), (970, 708), (818, 708)], 19.5, 4.0, N2, 0)]
    return J('Magazine', [o for o in p if o])

def build_optic():
    D, B, N2, N3, O_, E = M['dk'], M['blk'], M['gy2'], M['gy3'], M['ol'], M['edg']; p = []
    o = clip_(xpr([(6, 92), (11, 95), (16, 104), (17, 112), (17, 180), (14, 190)], 808, 976, O_, 0), [(810, 190), (812, 150), (860, 146), (872, 96), (950, 94), (972, 120), (974, 190)], 2.4, O_)
    pcut(o, cr2([(882, 106), (944, 106), (950, 146), (882, 146)], 2) + [(882, 106)]); p.append(o)
    p += [bp([(878, 104), (886, 104), (886, 150), (878, 150)], 11.0, .3, M['lens'], 0), bp([(812, 180), (976, 180), (976, 194), (812, 194)], 12.0, .8, N2, 0)]
    for s in (1, -1):
        p += hexs(826, 186, s, 12, 2.2) + hexs(962, 186, s, 12, 2.2) + [yc(944, 166, 5.0, s, 15, 19.6, N3, 22), yc(944, 166, 3.6, s, 15, 20.2, N2, 6), bx(900, 930, *yb(s, 15, 18.4), 158, 172, D, .6)]
        p += [gl([(812, 152), (860, 148)], s, 17.1, .35, E)] + [bx(826 + 9 * k, 830 + 9 * k, *yb(s, 12, 17.6), 160, 176, N3, .4) for k in range(3)]
    return J('Optic', [o for o in p if o])

def build_hoses():
    H, BL, N3 = M['rub'], M['blu'] if 'blu' in M else M['rub'], M['gy3']; p = []
    for a, b, k in (((896, 306, 16), (1034, 306, 31), 1), ((896, 344, -18), (1034, 312, -31), 1), ((896, 398, 18), (1034, 424, 31), -1), ((896, 432, -14), (1034, 420, -31), -1)):
        s = 1 if a[2] > 0 else -1
        q = [a, (930, a[1], a[2] + 4 * s), (975, a[1] - 6 * k, s * 40), (1018, b[1] - 12 * k, s * 47), (1042, b[1] - 4 * k, s * 44), b]
        p += braid(q, 0, 7.6, H, BL if s > 0 else N3, .09, 4)
        p += [xtube('hf', [(884, 0), (884, 13.4), (904, 13.4), (908, 10), (908, 0)], a[2], a[1], M['cst'], 24), yc(b[0], b[1], 10.5, s, 24, 36, M['cst'], 24)]
    return J('Hoses', [o for o in p if o])

def build_all():
    materials(); M['vst'] = wornH('pbx_vst', '#85807a', '#6a5a4c', metal=0.9, rough=0.4, wear='#cfcac2', edge=1.4, scratch=1.0, dirt=1.0, patch=0.8, rust=0.7, seed=74204); M['cst'] = wornH('pbx_cst', '#8a8c8e', '#6e7072', metal=1.0, rough=0.3, wear='#d4d6d8', edge=1.6, scratch=1.2, dirt=1.0, patch=0.5, pits=0.8, rust=0.25, seed=74203); M['blu'] = wornH('pbx_blu', '#24324a', '#1a2436', metal=0.5, rough=0.45, wear='#5a76a0', edge=1.0, scratch=0.6, dirt=0.6, seed=74201)
    M['rub'] = wornH('pbx_hose', '#22262e', '#2a3450', metal=0.4, rough=0.5, wear='#5a6a8a', edge=0.8, scratch=0.4, dirt=0.6, seed=74202)
    O = {}
    for n, f in (('Prongs', build_prongs), ('Body', build_body), ('Coil', build_coil), ('Housing', build_housing), ('Grip', build_grip), ('Magazine', build_mag), ('Optic', build_optic), ('Hoses', build_hoses)): O[n] = f(); O[n].name = n
    for n, k in (('Prongs', WK_), ('Housing', WK_), ('Magazine', WK_), ('Optic', 1.15), ('Grip', 1.12)): wide(O[n], k)
    O['VentU'] = J('VentU', vent(True)); O['VentL'] = J('VentL', vent(False)); wide(O['VentU'], WK_); wide(O['VentL'], WK_)
    O['Trigger'] = join('Trigger', [bp(cr2([(1030, 466), (1040, 470), (1046, 490), (1040, 512)], 2) + [(1032, 512), (1036, 490), (1028, 474)], 3.0, .8, M['gy3'], 0)])
    if GL: O['Glow'] = join('Glow', GL)
    else: O['Glow'] = join('Glow', [bp(rr(1070, 286, 1078, 294, 2, 1), 25.6, .1, M['lens'], 0)])
    tri_report(O)
    return finish(O, 'PEB', {'Glow': 'Body'}, {'Coil': P3(755, 380), 'Magazine': P3(894, 556), 'Trigger': P3(1036, 468), 'VentU': P3(230, 300), 'VentL': P3(230, 482)})
