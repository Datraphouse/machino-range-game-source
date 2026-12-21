# CHEAP BUT ACCEPTABLE v2 parts (exec'd by build_cbx.py). px = refs/myth/cbx_side.png (right profile x3, muzzle left),
# X = (68 - u) * 0.138, Z = (150 - v) * 0.138 (mm). Ref parts: orange-painted slide with worn khaki front, 6 deep rear serrations,
# open top window over the barrel, stencil "CHEAP BUT ACCEPTABLE", boxed serial plate, front + rear sights; olive frame with
# rail groove, wide accessory/dust-cover block, squared trigger guard, slide-stop lever, knurled mag-release button, vent slot,
# our gear emblem (ref maker badge not copied); dark checkered grip panels with two slotted screws; flared mag base pad.
# Moving: Slide, Trigger, Mag, Lever, MagRelease.
exec(open(os.path.join(_d, 'spd_parts.py'), encoding='utf8').read().split('\ndef cp3')[0])
BV = 150
HS, HF, HG = 12.5, 14.0, 15.0
def sl(pts, hw, ch, m, r=4, yc=0.0): return slab('s', pts, hw, ch, m, r, yc)
def gear2(u, v, R, s, y, m, teeth=10):
    o = []
    for k in range(teeth):
        a = 2 * math.pi * k / teeth; t = 0.22
        P = [(u + R * .66 * math.cos(a - t), v + R * .66 * math.sin(a - t)), (u + R * math.cos(a - t * .6), v + R * math.sin(a - t * .6)),
             (u + R * math.cos(a + t * .6), v + R * math.sin(a + t * .6)), (u + R * .66 * math.cos(a + t), v + R * .66 * math.sin(a + t))]
        o.append(PL(P, s, y, m, 0.5, 0.1))
    o.append(loopl(circ(u, v, R * .58, 20), s * (y + .3), m, 0.55)); o.append(PL([(u - R * .3, v + R * .25), (u, v - R * .38), (u + R * .3, v + R * .25)], s, y, m, 0.5, 0.1))
    return o
def inpoly(u, v, P):
    c = False; n = len(P)
    for i in range(n):
        (a, b), (c2, d) = P[i], P[(i + 1) % n]
        if (b > v) != (d > v) and u < (c2 - a) * (v - b) / (d - b + 1e-9) + a: c = not c
    return c

def build_slide():
    p = []
    S = OL('Slide', [(68, 100, 240, HS - 4, 6, 3), (74, 78, 244, HS - 1.5, 8, 3), (95, 64, 245, HS, 9, 3), (1400, 64, 250, HS, 9, 3),
                     (1412, 68, 255, HS - 1, 8, 3), (1420, 80, 255, HS - 3, 6, 3)], M['org'], 0.5)
    cut(S, gbox('tw', X(790), X(290), -HS * 0.56, HS * 0.56, Z(64) - 6.2, Z(64) + 6))            # open top window over the barrel
    for s in (1, -1):
        dside_slots(S, s, HS, [(1030 + 52.5 * i, 80, 1046 + 52.5 * i, 242) for i in range(6)], depth=2.4, r=2)
    p.append(S)
    for s in (1, -1):                                                                                 # worn khaki front paint (proud layer)
        P_ = [(96, 98), (380, 96), (640, 100), (900, 98), (1000, 104), (1010, 160), (996, 236), (600, 238), (96, 236)]
        p.append(PL(P_, s, HS - 0.1, M['ol'], 0.6, 0.25))
        p.append(line([(70, 252), (1418, 252)], s * (HS - 0.6), M['dk'], 0.45))
        p.append(loopl(rrect(840, 140, 1012, 195, 3), s * (HS + 0.6), M['ink'], 0.35))
        p.append(text_plate('CHEAP BUT ACCEPTABLE', 488, 172, 46, s, HS + 0.75, M['ink']))
        p.append(text_plate('SER. NO. CBA-901', 926, 157, 13, s, HS + 0.75, M['ink']))
        p.append(text_plate('LOT 72F', 900, 180, 13, s, HS + 0.75, M['ink']))
        p += dscrews([(1395, 160)], s, HS, 1.2, M['stl'], 0.6)
    p.append(sl([(120, 40), (172, 40), (180, 66), (114, 66)], 2.6, 0.6, M['dk'], 2))                  # front sight
    p.append(sl([(1326, 32), (1374, 32), (1380, 66), (1320, 66)], 8.5, 1.2, M['dk'], 2))               # rear sight
    p.append(mat(plathe('bo', [(X(66), 0), (X(66), 3.4), (X(72), 3.4), (X(72), 0)], 16, Z(BV)), M['blk']))  # bore
    p.append(mat(plathe('bc', [(X(67), 3.4), (X(67), 5.2), (X(70), 5.2), (X(70), 3.4)], 16, Z(BV)), M['stl']))
    return J('Slide', snap2(p))

def build_barrel():
    return J('Barrel', [mat(plathe('br', [(X(72), 0), (X(72), 6.6), (X(820), 6.6), (X(820), 0)], 24, Z(BV)), M['stl'])])

def build_frame():
    p = []
    F = OL('fr', [(68, 262, 398, HF - 3, 3, 7), (80, 260, 404, HF - 1, 3, 8), (350, 260, 404, HF, 3, 8), (354, 260, 466, HF, 3, 8),
                  (1000, 260, 466, HF, 3, 6), (1040, 262, 440, HF, 3, 6), (1300, 262, 300, HF, 3, 4), (1420, 262, 290, HF - 2, 3, 4)], M['fr'], 0.3)
    for s in (1, -1):
        dside_slots(F, s, HF, [(84, 336, 352, 352)], depth=2.2, r=2)
        dside_slots(F, s, HF, [(648, 320, 668, 380)], depth=2.5, r=2)
    p.append(F)
    tg = sl([(600, 462), (1034, 462), (1040, 642), (1000, 690), (760, 692), (736, 660), (705, 478)], 7.0, 1.6, M['fr'], 6)
    through(tg, [(768, 486), (984, 486), (994, 520), (990, 640), (800, 654), (776, 560)], ch=0.6, hw=30); p.append(tg)
    p.append(sl([(1300, 262), (1420, 262), (1422, 300), (1395, 375), (1355, 435), (1180, 444), (1040, 444)], HG - 0.6, 2.5, M['fr'], 4))  # tang
    GS = [((1030, 440), (1350, 432), HG - 2), ((1060, 540), (1385, 560), HG), ((1090, 650), (1428, 700), HG), ((1110, 760), (1458, 790), HG),
          ((1125, 870), (1488, 880), HG), ((1136, 985), (1505, 928), HG - 1)]
    p.append(gloft('Grip', GS, M['fr'], 26, .84, 4))
    GP_ = [(1128, 294), (1300, 292), (1340, 302), (1350, 340), (1385, 562), (1440, 720), (1478, 878), (1486, 912), (1190, 984), (1164, 880), (1128, 700), (1080, 520), (1062, 455), (1092, 362)]
    for s in (1, -1):
        y = s * HF
        p.append(PL(GP_, s, HG + .2, M['grp'], 1.4, 0.5)); p.append(loopl(inset(GP_, -1.5), s * (HG + 0.9), M['fr'], 0.5))
        for v in range(320, 960, 24):
            for u in range(1070 + (12 if (v // 24) % 2 else 0), 1480, 24):
                if inpoly(u - 9, v, GP_) and inpoly(u + 9, v, GP_) and inpoly(u, v - 9, GP_) and inpoly(u, v + 9, GP_):
                    p.append(mat(cprism('dm', [(X(u - 10), Z(v)), (X(u), Z(v - 10)), (X(u + 10), Z(v)), (X(u), Z(v + 10))], 0.9, 0.45, s * (HG + 1.5)), M['grp']))
        p += dscrews([(1196, 492), (1332, 892)], s, HG + 1.7, 2.3, M['stl'], 1.0)
        p.append(line([(70, 258), (1418, 258)], y, M['dk'], 0.4))
        p += gear2(735, 350, 36, s, HF + 0.2, M['ink'])
        p += dscrews([(940, 405)], s, HF, 1.3, M['stl'], 0.7)
        for k in range(3): p.append(sl(rrect(652, 326 + 18 * k, 664, 336 + 18 * k, 1), HF - 0.8, 0.3, M['dk'], 1))   # vent bars
    return J('Frame', snap2(p))

def build_block():
    p = [sl([(355, 258), (598, 258), (604, 266), (604, 470), (592, 478), (362, 478), (355, 468)], 17.0, 2.4, M['fr'], 4)]
    for s in (1, -1):
        p.append(line([(362, 440), (598, 440)], s * 17.0, M['dk'], 0.4))
        p += dscrews([(380, 290), (580, 290)], s, 17.0, 1.3, M['stl'], 0.7)
    return J('Block', snap2(p))

def build_trigger():
    return J('Trigger', [sl([(952, 460), (974, 460), (990, 530), (990, 580), (978, 612), (966, 606), (972, 560), (962, 516)], 3.4, 0.9, M['dk'], 3)])
def build_lever():
    p = [sl([(825, 284), (1050, 290), (1060, 306), (1050, 326), (836, 322), (820, 304)], 1.5, 0.5, M['dk'], 8, HF + 1.2)]
    p.append(mat(bevel(cyl('pin', (X(850), Z(304)), 2.0, HF - 1, HF + 3.0, 'Y', 14), 0.3, 1), M['stl']))
    return J('Lever', p)
def build_magrel():
    p = [mat(bevel(cyl('mr', (X(1045), Z(386)), 3.4, HF - 1, HF + 2.6, 'Y', 24), 0.4, 1), M['dk'])]
    for k in range(5): p.append(line([(1032, 376 + 5 * k), (1058, 376 + 5 * k)], HF + 2.7, M['stl'], 0.25))
    return J('MagRelease', p)
def build_mag():
    p = [sl([(1062, 470), (1340, 470), (1470, 920), (1156, 980)], HG - 5, 1.5, M['dk'], 4)]
    p.append(sl([(1128, 982), (1500, 922), (1516, 940), (1520, 958), (1152, 1086), (1130, 1074)], HG + 1.2, 2.6, M['dk'], 3))
    for s in (1, -1): p.append(line([(1140, 1030), (1508, 944)], s * (HG + 1.2), M['stl'], 0.4))
    return J('Mag', snap2(p))

def build_all():
    materials(); brushed(M['stl']); O = {}
    for n, f in (('Slide', build_slide), ('Barrel', build_barrel), ('Frame', build_frame), ('Block', build_block), ('Trigger', build_trigger),
                 ('Lever', build_lever), ('MagRelease', build_magrel), ('Mag', build_mag)):
        O[n] = f(); O[n].name = n
    tri_report(O)
    return finish(O, 'CheapButAcceptable', {}, {'Trigger': P3(962, 486), 'Lever': P3(850, 304), 'MagRelease': P3(1045, 386), 'Mag': P3(1200, 480), 'Slide': P3(68, BV)})
