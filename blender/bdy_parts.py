# BIG DADY v2 parts (exec'd by build_bdy.py). px = refs/myth/bdy_side.png (rectified 3/4 photo), X = (1187 - u) * .2786, Z = (292 - v) * .2786.
# Ref parts traced from bdy_z1/z2/z3: blue-grey upper barrel housing (top rail, recessed lower-left panel with swept edge, cable window
# with connector block + brass ferrules), front muzzle block with chevron through-cut and bore ring; lower front module (end cap with
# screws, slanted twin slots, proud rounded side plate, screw); copper braided cables in the bay; thin copper line from front ferrule to
# the optic; steel cylinder with chamber mouths, flute window and ammo-counter window; frame with our hex emblem + stamped mark;
# hammer; trigger guard with pivot boss; hooked trigger; grip with black rubber inserts and base plate; red-dot with cyan window.
exec(open(os.path.join(_d, 'spd_parts.py'), encoding='utf8').read().split('\ndef cp3')[0])
HB, HM, HF, HG, RC, CV = 20.5, 23.0, 27.0, 17.0, 27.0, 312
def sl(pts, hw, ch, m, r=4, yc=0.0): return slab('s', pts, hw, ch, m, r, yc)
mir = (1, -1)
def hexo(u, v, R, s, y, m, r=0.45):
    return loopl([(u + R * math.cos(math.pi / 6 + k * math.pi / 3), v + R * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)], s * y, m, r)

def build_barrel():
    p = []
    B = OL('Barrel', [(262, 162, 298, HB - 3, 5, 3), (300, 160, 298, HB, 6, 3), (640, 160, 298, HB, 6, 3), (700, 160, 300, HB, 6, 3),
                      (980, 160, 300, HB + 1, 6, 3), (1000, 162, 230, HB + 1, 5, 3)], M['pnt'], 0.5)
    pocket(B, [(300, 200), (520, 212), (585, 228), (612, 252), (628, 296), (300, 296)], HB, depth=2.2, ch=0.8)
    through(B, rrect(705, 228, 840, 292, 4), ch=0.8, hw=60)            # cable window
    p.append(B)
    p.append(sl([(244, 150), (466, 150), (474, 162), (240, 162)], HB - 4, 1.2, M['dk'], 2))                  # top rib (front)
    p.append(sl([(466, 154), (975, 154), (980, 162), (466, 162)], HB - 6, 0.8, M['pnt2'], 2))                # top rail
    MB = sl([(232, 168), (240, 158), (300, 158), (306, 168), (306, 300), (232, 300)], HB + 1, 3.0, M['dk'], 4)  # muzzle block
    through(MB, [(272, 180), (300, 196), (300, 210), (282, 230), (300, 252), (300, 266), (272, 284), (264, 278), (288, 246), (288, 214), (264, 186)], ch=0.6, hw=40)
    p.append(MB)
    p.append(mat(plathe('mz', [(X(228), 4.8), (X(228), 7.2), (X(236), 7.6), (X(246), 7.6), (X(246), 4.8), (X(228), 4.8)], 28, Z(245)), M['stl']))
    p.append(mat(plathe('bo', [(X(226), 0), (X(226), 4.9), (X(260), 4.9), (X(260), 0)], 20, Z(245)), M['blk']))
    for s in mir:
        y = s * HB
        p += dscrews([(445, 192), (300, 270)], s, HB, 1.5, M['stl'], 0.7)
        p.append(line([(300, 206), (520, 216), (585, 232), (612, 256), (628, 296)], y, M['pnt2'], 0.45))       # swept panel edge
        p.append(loopl(rrect(701, 224, 844, 296, 5), y, M['pnt2'], 0.5))
        p.append(line([(306, 168), (975, 168)], y, M['pnt2'], 0.35))
        p += dscrews([(280, 280)], s, HB + 1, 1.3, M['stl'], 0.6)
    p.append(text_plate('BD-06 HEAVY', 830, 186, 9, 1, HB + .05, M['wh']))
    return J('Barrel', snap2(p))

def build_module():
    p = []
    LM = [(296, 318), (640, 318), (660, 330), (656, 430), (656, 488), (640, 504), (560, 508), (500, 535), (345, 535), (330, 525), (305, 450), (296, 440)]
    Mo = sl(LM, HM, 3.4, M['pnt'], 6)
    for q in ([(440, 452), (458, 444), (508, 518), (490, 526)], [(508, 438), (526, 430), (566, 494), (548, 502)]):
        pocket(Mo, q, HM, depth=5.0, ch=0.6)
    p.append(Mo)
    PLT = [(385, 382), (392, 366), (410, 356), (612, 350), (654, 414), (654, 488), (640, 500), (398, 500), (385, 488)]
    for s in mir:
        p.append(PL(PLT, s, HM + .2, M['pnt2'], 1.6, 0.6)); p.append(loopl(inset(PLT, 2), s * (HM + 1.9), M['pnt'], 0.4))
        p += dscrews([(592, 368)], s, HM + 1.8, 2.0, M['stl'], 0.8)
        p.append(PL([(350, 364), (356, 360), (368, 376), (362, 380)], s, HM - .5, M['blk'], 0.6, 0.2))
        p.append(line([(320, 318), (330, 330), (330, 520)], s * HM, M['pnt2'], 0.4))
        p.append(line([(400, 345), (940, 345)], s * (HM - 3), M['pnt2'], 0.35))
    p.append(sl([(268, 312), (300, 312), (304, 420), (268, 420)], HM - 1.5, 2.0, M['dk'], 3))              # end cap
    p.append(sl([(290, 420), (305, 450), (330, 525), (312, 525), (290, 470)], HM - 3, 1.4, M['dk'], 3))
    for s in mir: p += dscrews([(276, 328), (276, 404)], s, HM - 1.5, 1.6, M['stl'], 0.7)
    p.append(text_plate('L1', 284, 368, 10, 1, HM - 1.45, M['wh']))
    p.append(sl([(640, 318), (880, 318), (880, 345), (640, 345)], HB - 2, 2.0, M['pnt'], 3))                  # lower rail
    p.append(sl([(600, 300), (900, 300), (900, 425), (600, 425)], 9.0, 1.0, M['dk'], 2))                      # cable bay floor
    S_ = sl([(660, 330), (700, 330), (880, 410), (880, 428), (850, 428), (660, 360)], HM - 3, 2.0, M['pnt'], 4)  # diagonal strut
    p.append(S_)
    p.append(sl([(640, 410), (905, 410), (905, 428), (640, 428)], HM - 4, 1.6, M['pnt'], 3))
    for s in mir:
        p.append(PL(rrect(870, 380, 905, 396, 2), s, HM - 2.6, M['blk'], 0.6, 0.2))
        for k in range(5): p.append(line([(874 + 6 * k, 382), (874 + 6 * k, 394)], s * (HM - 1.9), M['stl'], 0.35))
        p.append(mat(bevel(cyl('pv', (X(822), Z(372)), 3.6, s * 8.5, s * (HM - 1.5), 'Y', 18), 0.4, 1), M['blk']))
    return J('Module', snap2(p))

def braid(path, y, m, r=1.3, ph=0.0):
    out = []
    for k in range(3):
        a = ph + k * 2 * math.pi / 3
        out.append(line([(u, v + 1.6 * math.sin(i * 1.3 + a)) for i, (u, v) in enumerate(path)], y + 1.1 * math.cos(a), m, r * .55))
    return out
def build_cables():
    p = []
    for s in mir:
        y0 = s * 10.5
        for j, (v0, v1) in enumerate(((250, 250), (266, 268), (280, 282))):           # upper bay: looping braids into the connector
            P_ = [(838, v1), (790, v1), (760, v1 + 4), (735, v1 + 22), (726, 300 + 6 * j), (716, 340 + 8 * j), (700, 360 + 10 * j), (660, 372 + 8 * j), (610, 380 + 6 * j)]
            p += braid(P_, y0 + s * 1.5 * j, M['cop'], 1.4, j)
        for v in (356, 378, 400):
            P_ = [(790, v), (740, v - 2), (690, v + 4), (640, v - 4), (600, v)]
            p += braid(P_, y0 + s * 2.5, M['cop'], 1.4, v)
            p.append(mat(bevel(cyl('fr', (X(792), Z(v)), 2.4, 0, 0, 'X', 14), 0.2, 1), M['brs'])) if False else None
            p.append(mat(plathe('fr', [(X(800), 0), (X(800), 2.6), (X(784), 2.6), (X(784), 0)], 14, Z(v), y0 + s * 2.5), M['brs']))
        for v in (250, 266):
            p.append(mat(plathe('fr', [(X(838), 0), (X(838), 2.4), (X(818), 2.4), (X(818), 0)], 14, Z(v), y0 + s * 1.5), M['brs']))
    p.append(sl([(700, 222), (846, 222), (846, 300), (700, 300)], 8.0, 1.0, M['dk'], 2))
    CB = sl([(838, 232), (900, 232), (904, 296), (838, 296)], HB - 3, 1.4, M['pnt'], 3)                    # connector block
    p.append(CB)
    for s in mir:
        p.append(mat(plathe('fe', [(X(902), 0), (X(902), 2.6), (X(920), 2.6), (X(920), 0)], 14, Z(244), s * (HB - 3)), M['brs']))
        p.append(mat(plathe('ff', [(X(746), 0), (X(746), 2.4), (X(764), 2.4), (X(764), 0)], 14, Z(205), s * (HB + 0.3)), M['brs']))
        p.append(line([(764, 206), (820, 210), (900, 208), (960, 202), (1000, 196), (1100, 192), (1150, 190), (1166, 176), (1166, 166)], s * (HB + 1.2), M['cop'], 0.7))
        p.append(line([(924, 244), (960, 244), (990, 222), (1010, 206), (1100, 200), (1160, 198), (1176, 184), (1176, 166)], s * (HB + 1.0), M['dk'], 0.6))
        p.append(PL(rrect(1000, 188, 1012, 204, 1), s, HB + 1.9, M['stl'], 0.8, 0.2))
    return J('Cables', p)

def build_cylinder():
    p = [mat(plathe('cy', [(X(985), 0), (X(985), RC - 3), (X(992), RC), (X(1158), RC), (X(1165), RC - 3), (X(1165), 0)], 48, Z(CV)), M['stl'])]
    for k in range(6):                                              # chamber mouths on the front face
        a = math.pi / 6 + k * math.pi / 3; yy, zz = 16.5 * math.cos(a), 16.5 * math.sin(a)
        c = mat(plathe('ch', [(X(990), 0), (X(990), 5.6), (X(983), 5.6), (X(983), 0)], 16, Z(CV) + zz, yy), M['blk']); p.append(c)
    for k in range(6):                                              # flutes all round
        a = k * math.pi / 3
        f = mat(gbox('fl', X(1110), X(1020), -2.6, 2.6, RC - 2.2, RC + .6), M['dk'])
        f.data.transform(Matrix.Rotation(a, 4, 'X')); f.data.transform(Matrix.Translation((0, 0, Z(CV)))); p.append(f)
    return J('Cylinder', p)

def build_frame():
    p = []
    F = sl([(978, 162), (1215, 162), (1250, 180), (1262, 282), (1250, 330), (1220, 402), (1180, 430), (905, 430), (905, 412), (980, 404)], HF, 3.6, M['dk'], 6)
    through(F, [(990, 214), (1162, 214), (1168, 236), (1168, 392), (1158, 402), (996, 402), (988, 390)], ch=0.8, hw=60)   # cylinder bay (open both sides like the ref)
    p.append(F)
    TG = sl([(885, 424), (1000, 430), (1185, 428), (1192, 470), (1172, 540), (1130, 576), (1060, 582), (1010, 556), (940, 478)], 9.0, 2.6, M['dk'], 8)
    through(TG, [(1022, 440), (1140, 440), (1160, 470), (1150, 520), (1128, 552), (1042, 556), (1032, 500)], ch=0.8, hw=30)
    p.append(TG)
    for s in mir:
        y = s * HF
        p.append(PL([(1020, 232), (1112, 232), (1120, 268), (1028, 268)], s, RC - 1, M['blk'], 0.3, 0.1)) if False else None
        p.append(mat(bevel(cyl('bs', (X(1002), Z(452)), 5.0, s * 9.0, s * 12.5, 'Y', 22), 0.6, 1), M['stl']))
        p.append(mat(bevel(cyl('bc', (X(1002), Z(452)), 2.2, s * 12.0, s * 13.2, 'Y', 12), 0.3, 1), M['blk']))
        p.append(hexo(1226, 270, 22, s, HF + .2, M['wh'], 0.6)); p.append(hexo(1226, 270, 14, s, HF + .2, M['wh'], 0.45))
        p.append(PL([(1218, 260), (1236, 260), (1236, 266), (1224, 266), (1224, 274), (1234, 274), (1234, 280), (1218, 280)], s, HF + .1, M['wh'], 0.4, 0.1))
        p += dscrews([(1198, 205), (1150, 412), (920, 418)], s, HF, 1.5, M['stl'], 0.7)
        p.append(line([(990, 412), (1170, 412)], s * (HF - 4), M['stl'], 0.35))
        p.append(PL(rrect(1060, 298, 1158, 334, 3), s, RC - 0.8, M['dk'], 2.2, 0.4))                                # ammo counter housing
        for k in range(5):
            p.append(PL(rrect(1064 + 19 * k, 302, 1080 + 19 * k, 330, 1), s, RC + 1.2, M['stl'], 0.6, 0.15))
            p.append(line([(1070 + 19 * k, 312), (1074 + 19 * k, 320)], s * (RC + 1.9), M['blk'], 0.35))
    p.append(text_plate('BD-06 II', 1240, 300, 9, 1, HF + .05, M['wh'])); p.append(text_plate('MK 6-RND', 1240, 312, 6, 1, HF + .05, M['wh']))
    return J('Frame', snap2(p))

def build_grip():
    GS = [((1180, 330), (1300, 322), HG - 1.5), ((1195, 400), (1322, 380), HG), ((1205, 480), (1346, 460), HG), ((1214, 560), (1372, 540), HG),
          ((1224, 640), (1395, 620), HG - .5), ((1238, 700), (1408, 690), HG - 1), ((1252, 742), (1405, 742), HG - 2)]
    p = [gloft('Grip', GS, M['dk'], 26, .8, 4)]
    for s in mir:
        for P_ in ([(1238, 392), (1292, 396), (1312, 470), (1276, 492), (1236, 470)], [(1252, 522), (1300, 512), (1342, 600), (1334, 702), (1274, 722), (1258, 640)],
                   [(1318, 478), (1340, 470), (1376, 560), (1380, 670), (1352, 600)]):
            p.append(PL(P_, s, HG - .4 if P_[0][0] == 1318 else HG + .6, M['rub'], 1.6, 0.5)); p.append(loopl(inset(P_, -1.5), s * (HG + 1.4), M['dk'], 0.45))
        p.append(PL([(1300, 690), (1372, 676), (1378, 700), (1306, 712)], s, HG, M['dk'], 1.2, 0.4))
        p.append(line([(1268, 420), (1276, 436)], s * (HG + 2.3), M['wh'], 0.4)); p.append(line([(1276, 418), (1284, 434)], s * (HG + 2.3), M['wh'], 0.4))
        p += dscrews([(1314, 560)], s, HG + 1.8, 1.8, M['stl'], 0.8)
    p.append(sl([(1340, 728), (1390, 722), (1394, 738), (1344, 744)], HG - 4, 1.2, M['stl'], 2))
    return J('Grip', snap2(p))

def build_hammer():
    return J('Hammer', [sl([(1250, 282), (1330, 278), (1356, 294), (1304, 322), (1252, 330)], 5.0, 1.6, M['stl'], 3),
                        sl([(1300, 286), (1340, 286), (1350, 294), (1306, 302)], 5.6, 0.6, M['dk'], 2)])
def build_trigger():
    return J('Trigger', [sl([(1118, 430), (1134, 430), (1140, 470), (1126, 506), (1104, 530), (1096, 522), (1112, 492), (1120, 460)], 2.8, 0.9, M['stl'], 3)])

def build_sight():
    p = []
    p.append(sl([(958, 162), (1205, 162), (1210, 168), (954, 168)], HB - 3, 1.0, M['dk'], 2))
    p.append(sl([(960, 132), (1205, 132), (1208, 162), (956, 162)], 13.0, 2.4, M['pnt2'], 3))
    H = sl([(978, 136), (978, 76), (992, 62), (1042, 62), (1062, 78), (1062, 104), (1120, 112), (1198, 118), (1204, 136)], 12.0, 2.6, M['dk'], 4)
    through(H, rrect(986, 72, 1050, 130, 6), ch=0.8, hw=40); p.append(H)
    for s in mir:
        p += dscrews([(1010, 150), (1092, 150), (1150, 122)], s, 13.0, 2.4, M['stl'], 1.0)
        p.append(line([(1062, 108), (1198, 122)], s * 12.0, M['pnt2'], 0.35))
    return J('Sight', snap2(p))

def build_all():
    materials(); brushed(M['stl']); brushed(M['dk'], 0.6); O = {}
    for n, f in (('Barrel', build_barrel), ('Module', build_module), ('Cables', build_cables), ('Cylinder', build_cylinder), ('Frame', build_frame),
                 ('Grip', build_grip), ('Hammer', build_hammer), ('Trigger', build_trigger), ('Sight', build_sight)):
        O[n] = f(); O[n].name = n
    O['OpticLens'] = mat(gbox('OpticLens', X(1020), X(1016), -9.5, 9.5, Z(128), Z(74)), M['lens'])
    O['OpticDot'] = join('OpticDot', [blob('od', 1018, 100, 0, .9, .9, .9, M['vg'], 8)])
    tri_report(O)
    return finish(O, 'BigDady', {'OpticLens': 'Sight', 'OpticDot': 'Sight'},
                  {'Cylinder': P3(1075, CV), 'Hammer': P3(1262, 326), 'Trigger': P3(1126, 432)})
