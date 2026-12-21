# ALL-TRUSTED v3 parts (exec'd by build_atx.py). Traced on refs/myth/atx_side.png (ref as-is, muzzle left, 0.64 mm/px, bore V 335).
# Built with the B-11 / Graduation section toolkit (xpr sections clipped to side outlines, bp layered plates, xtube lathes, hexs bolts,
# grv / gl panel lines, sidecut pockets, mesh grilles) - NOT the quick template (memory never-quick-template-guns).
# Ref parts: octagonal muzzle block with twin brake slots; olive shroud with dark top spine, step plate, slotted vent block, diagonal seam,
# serial + hazard triangle; skeleton fore-grip; olive front clamp plate; RECTANGULAR DRUM MAGAZINE (dark box, copper grenade stack in an
# upper and a lower window, hex-mesh grilles, carry handle with red rings) - detaches on reload; railed receiver with boxed reflex sight,
# readout with LEDs, own gear badge + CITY ARMORY; olive stock with round thumbhole, recessed side panel, rubber butt pad; grip + trigger.
# Moving: Mag (drum), Trigger, RecoilSlide (charging latch). Grenade = spare round shown during reload (hidden).
_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
BV_ = 335
SS = [(8, 222), (13, 225), (17.5, 233), (19.5, 246), (20.5, 300), (19.5, 356), (17, 372), (12.5, 383), (8, 388)]          # shroud section
RS = [(9, 190), (15, 194), (19.5, 204), (21.5, 222), (22.5, 290), (21.5, 350), (18.5, 370), (14, 380)]                    # receiver section
DS = [(15, 238), (21, 243), (23.5, 256), (24.5, 400), (23.5, 536), (20.5, 552), (14, 562)]                      # drum magazine section
KS = [(11, 184), (18, 188), (23.5, 200), (26.5, 222), (27.5, 330), (26.5, 420), (23, 460), (17, 560)]           # stock section
FS = [(8, 384), (13, 389), (15.5, 400), (16.5, 520), (15.5, 630), (11, 652)]                                  # fore-grip / frame section

def build_brake():
    D, B, S, N3 = M['dk'], M['blk'], M['stl'], M['gy3']; p = []
    o = clip_(xpr([(12, 232), (19, 238), (22, 252), (22, 384), (19, 396), (12, 400)], 36, 112, D, 0), [(36, 240), (48, 232), (106, 230), (112, 240), (112, 392), (106, 400), (48, 402), (36, 392)], 1.4, D)
    for s in (1, -1):
        for a in (56, 82): sidecut(o, rr(a, 304, a + 16, 362, 5), 12, s)
        sidecut(o, [(40, 262), (104, 262), (104, 268), (40, 268)], 21, s); sidecut(o, [(40, 372), (104, 372), (104, 377), (40, 377)], 21, s)
    xcut(o, BV_, 10.5, 20, 60); p.append(o)
    p += [xtube('mz', [(30, 0), (30, 10.4), (33, 11.4), (42, 11.4), (44, 10.0), (60, 10.0), (60, 0)], 0, BV_, S, 32), xtube('mi', [(28, 0), (28, 7.6), (64, 7.6), (64, 0)], 0, BV_, B, 24)]
    for s in (1, -1):
        p += [bp([(108, 288), (162, 288), (166, 294), (166, 378), (108, 380)], 1.6, .6, N3, s * 17.5)] + hexs(100, 248, s, 22, 2.4) + hexs(100, 386, s, 22, 2.4)
        p += [gl([(40, 300), (106, 300)], s, 22.1, .35, M['edg']), gl([(40, 366), (106, 366)], s, 22.1, .35, M['edg'])]
        p += [yc(64 + 13 * k, 284, 1.2, s, 20, 22.6, B, 8) for k in range(4)]
    return J('Brake', [o for o in p if o])

def build_shroud():
    O_, OD, D, B, N2, E = M['ol'], M['od'], M['dk'], M['blk'], M['gy2'], M['edg']; p = []
    h = clip_(xpr(SS, 108, 600, O_, 0), [(108, 240), (114, 232), (360, 228), (372, 222), (560, 216), (600, 216), (600, 386), (114, 388), (108, 380)], 3.2, O_)
    VS = [(176, 306), (188, 306), (188, 352), (176, 352)]
    for s in (1, -1):
        sidecuts(h, [[(u + a, v) for a, v in VS] for u in (0, 20, 40)], 17.5, s)
        sidecut(h, rr(250, 320, 274, 340, 8), 18.5, s)
        sidecut(h, [(118, 248), (356, 242), (356, 247), (118, 253)], 19.0, s)
        sidecut(h, [(330, 286), (336, 286), (386, 352), (560, 350), (560, 355), (382, 357), (330, 292)], 19.3, s)
    p.append(h)
    # dark top spine with step, notched rail block and front cap
    p += [bp([(110, 230), (360, 224), (372, 216), (600, 210), (600, 226), (372, 232), (360, 240), (110, 246)], 9.5, 1.2, D, 0)]
    t = bp([(376, 206), (590, 200), (594, 206), (590, 214), (376, 220)], 7.5, .8, N2, 0)
    for k in range(9): pcut(t, [(386 + 22 * k, 196), (396 + 22 * k, 196), (396 + 22 * k, 205), (386 + 22 * k, 205)])
    p.append(t)
    for s in (1, -1):
        p += [plt([(u + a, v) for a, v in VS], s, 17.4, B, .1) for u in (0, 20, 40)]
        p += [bx(178 + 20 * k, 186 + 20 * k, *yb(s, 14, 18.6), 312, 346, N2, .4) for k in range(3)]
        p += [grv([(118, 290), (330, 289), (384, 354), (560, 352)], s, SS, .45), grv([(300, 236), (300, 384)], s, SS, .4), grv([(420, 230), (420, 384)], s, SS, .4)]
        p += [gl([(114, 382), (598, 382)], s, SS, .4, E), gl([(116, 246), (358, 240)], s, SS, .35, E)]
        p += [bp([(296, 238), (306, 238), (306, 384), (296, 384)], 1.0, .4, D, s * 20.4), bp([(416, 232), (426, 232), (426, 384), (416, 384)], 1.0, .4, D, s * 20.4)]
        p += [btxt('SN CT-AS-V98S4', 470, 284, 10, s, 20.3, M['wh'], 0, .9, .01)]
        p += [plt([(512, 294), (524, 314), (500, 314)], s, 20.3, M['org'], .12), plt([(512, 300), (519, 311), (505, 311)], s, 20.45, B, .1), plt([(511, 303), (513, 303), (513, 308), (511, 308)], s, 20.55, M['org'], .1)]
        p += hexs(132, 360, s, 20, 2.2) + hexs(540, 260, s, 20, 2.2) + hexs(262, 330, s, 18.6, 3.0) + hexs(132, 262, s, 20, 2.0)
        p += [plt(rr(450, 330, 484, 344, 3, 2), s, 20.2, OD, .2), plt(rr(454, 333, 480, 341, 2, 2), s, 20.35, B, .1)]
    return J('Shroud', [o for o in p if o])

def build_frame():
    O_, OD, D, B, N, N2, N3, E = M['ol'], M['od'], M['dk'], M['blk'], M['gy'], M['gy2'], M['gy3'], M['edg']; p = []
    FO = [(210, 388), (560, 380), (580, 384), (580, 640), (470, 652), (436, 646), (418, 630), (392, 604), (292, 426), (226, 426), (210, 410)]
    f = clip_(xpr(FS, 200, 590, O_, 0), FO, 3.4, O_)
    pcut(f, cr2([(372, 404), (500, 402), (500, 570), (480, 586), (456, 588), (440, 574)], 3) + [(372, 404)])
    for s in (1, -1): sidecut(f, cr2([(290, 432), (380, 600), (420, 628), (468, 638), (560, 630)], 3) + [(560, 618), (470, 626), (426, 616), (390, 590), (306, 432)], 14.2, s)
    p.append(f)
    for s in (1, -1):
        p += [gl(dens([(226, 418), (292, 418), (388, 596)], 3), s, FS, .45, E), gl(dens([(510, 404), (510, 576)], 3), s, FS, .45, E)] + hexs(416, 618, s, 16, 3.0) + hexs(540, 398, s, 16, 2.2) + hexs(236, 404, s, 16, 2.0)
        p += [bp([(504, 400), (570, 398), (570, 630), (504, 630)], 1.2, .5, OD, s * 15.8)]
    # slanted under-bar from the fore-grip to the stock, ribbed clamps
    ub = bp([(540, 606), (1004, 522), (1010, 530), (1006, 550), (560, 642), (546, 636)], 12.0, 2.0, D, 0)
    for k in range(9): pcut(ub, [(610 + 44 * k, 600 - 18.4 * k), (626 + 44 * k, 597 - 18.4 * k), (626 + 44 * k, 607 - 18.4 * k), (610 + 44 * k, 610 - 18.4 * k)])
    p.append(ub)
    for k in range(10):
        u = 600 + 42 * k; v = 597 - 17.6 * k
        p.append(bp([(u, v - 6), (u + 12, v - 8), (u + 12, v + 28), (u, v + 30)], 14.0, 1.0, N2, 0))
    for s in (1, -1): p += [gl([(552, 612), (1000, 530)], s, 12.2, .35, E), gl([(560, 634), (1002, 548)], s, 12.2, .35, E)] + [yc(620 + 84 * k, 606 - 35 * k, 1.6, s, 10, 14.6, B, 8) for k in range(5)]
    # olive front clamp plate in front of the drum
    cp_ = clip_(xpr([(20, 250), (27, 258), (28, 270), (28, 590), (24, 604)], 516, 604, O_, 0), [(520, 252), (598, 252), (602, 266), (602, 600), (562, 606), (520, 568)], 3.6, O_)
    for s in (1, -1): sidecut(cp_, rr(532, 300, 588, 548, 8, 3), 26.4, s)
    p.append(cp_)
    for s in (1, -1):
        p += hexs(546, 272, s, 28, 2.6) + hexs(586, 272, s, 28, 2.6) + hexs(546, 580, s, 28, 2.6) + hexs(586, 580, s, 28, 2.6)
        p += [plt(rr(548, 318, 576, 338, 4, 2), s, 26.6, D, .2), yc(560, 328, 2.2, s, 24, 28.2, B, 6)]
        p += [bx(540, 580, *yb(s, 24, 27.8), 420, 444, N2, .8), gl([(536, 296), (536, 552)], s, 26.5, .35, E), gl([(584, 296), (584, 552)], s, 26.5, .35, E)]
    # magazine well rails the drum slides along
    for s in (1, -1): p += [bp([(604, 238), (912, 238), (912, 246), (604, 246)], 2.0, .5, N3, s * 23.5)]
    return J('Frame', [o for o in p if o])

def build_receiver():
    O_, OD, D, B, N, N2, N3, E = M['ol'], M['od'], M['dk'], M['blk'], M['gy'], M['gy2'], M['gy3'], M['edg']; p = []
    RO = [(600, 222), (900, 214), (980, 204), (1240, 188), (1240, 330), (1004, 330), (980, 380), (910, 380), (906, 246), (600, 246)]
    r = clip_(xpr(RS, 596, 1246, O_, 0), RO, 3.2, O_)
    for s in (1, -1):
        sidecut(r, rr(926, 252, 1106, 336, 10, 3), 20.6, s)
        sidecut(r, rr(1114, 252, 1236, 274, 4, 2), 21.0, s); sidecut(r, rr(1150, 284, 1236, 300, 4, 2), 21.0, s)
        sidecut(r, [(912, 224), (1000, 218), (1000, 224), (912, 230)], 20.8, s)
    p.append(r)
    # toothed top rail with end stops
    t = bp([(600, 200), (1004, 194), (1008, 200), (1004, 224), (600, 226)], 11.0, 1.0, D, 0)
    for k in range(17): pcut(t, [(608 + 23.4 * k, 188), (620 + 23.4 * k, 188), (620 + 23.4 * k, 200), (608 + 23.4 * k, 200)])
    p += [t, bp([(596, 194), (606, 194), (606, 228), (596, 228)], 12.5, .8, N2, 0), bp([(1000, 190), (1012, 190), (1012, 226), (1000, 226)], 12.5, .8, N2, 0)]
    for s in (1, -1): p += [gl([(604, 212), (1000, 206)], s, 11.1, .35, E)] + [yc(620 + 64 * k, 214, 1.4, s, 9, 11.6, B, 8) for k in range(6)]
    # readout panel: dark bezel, LED bar, buttons, scale ticks, own gear badge and lettering
    for s in (1, -1):
        p += [bp(rr(930, 256, 1102, 332, 8, 3), .9, .4, D, s * 20.8), bp(rr(938, 262, 1000, 326, 5, 2), .7, .3, B, s * 21.5)]
        p += [yc(966, 292, 9.0, s, 20.6, 22.4, N2, 28), yc(966, 292, 7.0, s, 20.6, 22.8, B, 24), yc(966, 292, 3.0, s, 20.6, 23.0, N3, 16)]
        p += [bp(rr(944, 268 + 12 * k, 954, 276 + 12 * k, 1.5, 1), .6, .2, N3, s * 22.0) for k in range(4)]
        p += [plt([(990, 270 + 6 * k), (996 - (k % 2) * 3, 270 + 6 * k), (996 - (k % 2) * 3, 271.6 + 6 * k), (990, 271.6 + 6 * k)], s, 21.9, M['wh'], .1) for k in range(9)]
        p += emblem(1052, 276, 14, s, 21.6, M['wh']) + [btxt('CITY ARMORY', 1056, 302, 9, s, 21.6, M['wh'], 0, .9, .01), btxt('MODEL 8-06110', 1180, 263, 7, s, 21.3, M['wh'], 0, .9, .01), btxt('PROPERTY OF THE CITY', 1176, 316, 5.5, s, 22.2, M['wh'], 0, .9, .01)]
        p += [bp(rr(1116, 254, 1234, 272, 3, 2), .6, .2, D, s * 21.4), bp(rr(1152, 286, 1234, 298, 3, 2), .6, .2, D, s * 21.4)]
        p += hexs(918, 232, s, 22, 2.0) + hexs(962, 228, s, 22, 2.0) + hexs(1226, 206, s, 22, 2.0) + hexs(1120, 320, s, 22, 2.0)
        p += [grv([(908, 246), (908, 376)], s, RS, .45), grv([(1108, 214), (1110, 330)], s, RS, .4), gl([(912, 344), (1004, 344)], s, RS, .4, E), gl([(1004, 208), (1236, 194)], s, RS, .35, E)]
    # LED pips (glow)
    for s in (1, -1): p += [bp(rr(1008 + 14 * k, 286, 1018 + 14 * k, 296, 2, 1), .5, .15, M['lens'], s * 22.0) for k in range(2)]
    # receiver underside: trigger housing block behind the drum
    p += [bp([(906, 330), (1004, 330), (1004, 384), (980, 384), (906, 384)], 17.0, 1.6, OD, 0)]
    for s in (1, -1): p += hexs(930, 360, s, 17, 2.2) + [gl([(910, 336), (1000, 336)], s, 17.1, .35, E)]
    return J('Receiver', [o for o in p if o])

def build_mag():                                                   # rectangular grenade drum: detaches downward on reload
    D, B, N2, N3, E, C, BR, O_ = M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg'], M['cop'], M['brs'], M['ol']; p = []
    MO = [(606, 248), (900, 248), (908, 258), (908, 552), (898, 562), (612, 562), (606, 552)]
    d = clip_(xpr(DS, 600, 912, D, 0), MO, 3.6, D)
    for s in (1, -1):
        sidecut(d, rr(644, 266, 792, 334, 8, 3), 12, s)                                                   # upper grenade window
        sidecut(d, rr(644, 482, 862, 544, 8, 3), 12, s)                                                   # lower grenade window
        sidecut(d, [(806, 262), (834, 262), (852, 340), (824, 340)], 18, s)                               # slanted mesh grille
        sidecut(d, rr(672, 358, 760, 398, 7, 3), 20, s); sidecut(d, rr(770, 358, 852, 398, 7, 3), 20, s)  # twin mesh grilles
        sidecut(d, [(612, 344), (900, 344), (900, 350), (612, 350)], 23.0, s)
    p.append(d)
    # copper grenade stack seen through both windows: shells with brass caps + dark separators
    for v, r in ((300, 15.0), (513, 13.5)):
        p.append(xtube('gc', [(640, 0), (640, r - 4), (870, r - 4), (870, 0)], 0, v, B, 20))
        for u0, u1 in ((654, 712), (726, 790), (800, 862)):                         # wire-wound coil spools between steel flanges
            p += [xtube('cf', [(u0 - 4, 0), (u0 - 4, r + 1.6), (u0, r + 1.6), (u0, 0)], 0, v, M['stl'], 28), xtube('cf', [(u1, 0), (u1, r + 1.6), (u1 + 4, r + 1.6), (u1 + 4, 0)], 0, v, M['stl'], 28)]
            n = int((u1 - u0) / 2.2)
            p += [xtube('cw', [(u0 + 2.2 * q, 0), (u0 + 2.2 * q, r - .3), (u0 + 2.2 * q + 1.1, r + .45), (u0 + 2.2 * q + 2.2, r - .3), (u0 + 2.2 * q + 2.2, 0)], 0, v, C, 20) for q in range(n)]
    for s in (1, -1):
        p += mesh(812, 846, 268, 336, 4.6, 4.2, s, 18.4, 1.5) + mesh(678, 754, 362, 394, 4.6, 4.2, s, 20.4, 1.5) + mesh(776, 846, 362, 394, 4.6, 4.2, s, 20.4, 1.5)
        p += [plt(rr(808, 264, 850, 340, 2, 1), s, 18.05, M['sil'], .15), plt(rr(672, 358, 760, 398, 6, 2), s, 20.05, M['sil'], .15), plt(rr(770, 358, 852, 398, 6, 2), s, 20.05, M['sil'], .15), gl(cl(rr(644, 266, 792, 334, 8, 3)), s, 24.1, .45, E), gl(cl(rr(644, 482, 862, 544, 8, 3)), s, 24.1, .45, E)]
        p += [bp([(800, 256), (900, 256), (900, 344), (860, 344)], 1.2, .5, N2, s * 24.2), gl([(612, 252), (902, 252)], s, DS, .4, E)]
        p += hexs(620, 262, s, 24, 2.2) + hexs(892, 548, s, 24, 2.2) + hexs(620, 548, s, 24, 2.2) + hexs(892, 360, s, 24, 2.0)
        p += [btxt('40MM x6', 712, 464, 7, s, 24.3, M['wh'], 0, .9, .01), plt([(620, 456), (630, 456), (630, 470), (620, 470)], s, 24.3, M['org'], .12)]
        p += [bx(612, 640, *yb(s, 20, 25.4), 356, 400, N2, .8), yc(626, 378, 3.2, s, 22, 26.2, N3, 16), yc(626, 378, 1.6, s, 22, 26.6, B, 6)]   # release latch
    # carry handle on the drum: olive tube, red rings, knurl, end blocks
    for s in (1, -1):
        y = s * 26.0
        p.append(xtube('hd', [(616, 0), (616, 13), (624, 17.0), (896, 17.0), (904, 13), (904, 0)], y, 432, O_, 32))
        for u in (700, 712, 860, 872): p.append(xtube('hr', [(u, 16.6), (u, 17.8), (u + 5, 17.8), (u + 5, 16.6)], y, 432, M['red'], 32))
        p += [xtube('hk', [(u, 16.4), (u, 17.5), (u + 3, 17.5), (u + 3, 16.4)], y, 432, N3, 32) for u in range(740, 840, 6)]
        p += [bx(628, 650, *yb(s, 18, 30), 420, 444, D, 1.0), bx(870, 892, *yb(s, 18, 30), 420, 444, D, 1.0)]
    # base plate + top lip that seats in the well
    p += [bp([(604, 556), (910, 556), (910, 570), (896, 576), (618, 576), (604, 570)], 25.0, 1.4, N2, 0), bp([(610, 238), (904, 238), (904, 250), (610, 250)], 20.0, .6, N3, 0)]
    for s in (1, -1): p += [yc(640 + 45 * k, 566, 1.6, s, 23, 25.6, B, 8) for k in range(6)]
    return J('Mag', [o for o in p if o])

def build_stock():
    O_, OD, D, B, N2, N3, E, R = M['ol'], M['od'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg'], M['rub']; p = []
    SO = [(1004, 330), (1240, 330), (1240, 456), (1004, 548), (994, 540), (994, 400)]
    k = clip_(xpr(KS, 990, 1246, O_, 0), SO + [(1004, 330)], 0, O_)
    k = clip_(k, SO, 3.6, O_)
    xh = [(1043 + 34 * math.cos(2 * math.pi * i / 28), 382 + 34 * math.sin(2 * math.pi * i / 28)) for i in range(28)]; pcut(k, xh)
    for s in (1, -1):
        sidecut(k, [(1092, 352), (1222, 352), (1222, 446), (1102, 488)], 24.8, s)
        sidecut(k, rr(1100, 404, 1144, 456, 4, 2), 23.0, s)
    p.append(k)
    for s in (1, -1):
        p += [gl(cl(xh[::2]), s, 26.9, .5, E), gl(dens([(1010, 336), (1236, 336)], 3), s, KS, .4, E), grv(dens([(1004, 420), (1004, 540)], 3), s, KS, .5)]
        p += [bp([(1108, 410), (1136, 410), (1136, 450), (1108, 450)], 1.0, .4, D, s * 23.4), yc(1122, 430, 4.4, s, 22.4, 24.6, N3, 20), yc(1122, 430, 2.4, s, 22.4, 25.0, B, 6)]   # sling socket
        p += hexs(1218, 404, s, 27, 2.4) + hexs(1040, 452, s, 27, 2.4) + hexs(1216, 344, s, 27, 2.0) + [plt([(1172, 366), (1190, 366), (1181, 352)], s, 25.0, M['wh'], .12)]
    for k_ in range(5): p.append(bp([(1012 + 46 * k_, 326), (1032 + 46 * k_, 326), (1032 + 46 * k_, 336), (1012 + 46 * k_, 336)], 20.0, .6, D, 0))
    # receiver-to-stock rear cap and rubber butt pad with ribs
    p.append(clip_(xpr([(18, 188), (24, 196), (27, 212), (27, 430), (23, 456)], 1226, 1240, D, 0), [(1226, 186), (1240, 186), (1240, 460), (1226, 460)], .8, D))
    bt = clip_(xpr([(18, 186), (25, 194), (28, 210), (28, 420), (24, 452), (16, 460)], 1240, 1296, R, 0), [(1240, 186), (1272, 186), (1294, 210), (1296, 430), (1276, 458), (1240, 460)], 2.4, R)
    p.append(bt)
    for s in (1, -1): p += [grv([(1250 + 10 * j, 196), (1250 + 10 * j, 450)], s, 28, .6) for j in range(4)] + [yc(1262, 220, 2.6, s, 24, 28.8, N3, 16), yc(1262, 430, 2.6, s, 24, 28.8, N3, 16)]
    return J('Stock', [o for o in p if o])

def build_grip():
    O_, B, N3, E = M['ol'], M['blk'], M['gy3'], M['edg']; p = []
    GO = cr2([(928, 378), (992, 376), (1004, 440), (1012, 508), (1004, 520), (958, 522), (950, 470), (936, 420)], 3)
    g = clip_(xpr([(10, 370), (14, 380), (14.5, 400), (14.5, 512), (11, 524)], 920, 1016, O_, 0), GO, 3.4, O_)
    for s in (1, -1): sidecut(g, cr2([(954, 398), (988, 396), (996, 470), (1000, 504), (970, 506), (962, 460)], 3), 13.0, s)
    p.append(g)
    for s in (1, -1):
        p += [bp(cr2([(958, 402), (986, 400), (994, 470), (997, 500), (972, 502), (964, 460)], 3), .9, .3, M['rub'], s * 13.6)]
        p += [yc(966 + 6 * (j % 5) + (j // 5 % 2) * 3, 410 + 7 * (j // 5), .9, s, 13, 14.9, B, 6) for j in range(60) if 410 + 7 * (j // 5) < 498]
        p += hexs(990, 388, s, 14.5, 1.8) + [gl(dens([(936, 420), (950, 470), (958, 520)], 3), s, 14.6, .35, E)]
    p.append(bp([(952, 516), (1012, 512), (1016, 524), (1006, 532), (956, 532), (948, 526)], 16.0, 1.4, M['dk'], 0))    # flared heel
    # trigger guard loop (open window behind the trigger)
    tg = bp([(906, 384), (930, 384), (938, 420), (948, 470), (944, 476), (906, 476), (900, 466), (900, 392)], 7.0, 1.2, M['dk'], 0)
    pcut(tg, cr2([(912, 392), (928, 392), (936, 440), (940, 466), (912, 466)], 3)); p.append(tg)
    return J('Grip', [o for o in p if o])

def build_sights():
    D, B, N2, N3, E = M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg']; p = []
    o = clip_(xpr([(11, 100), (15, 106), (16, 118), (16, 186), (13, 194)], 808, 1004, D, 0), [(810, 196), (814, 156), (884, 150), (892, 102), (976, 100), (998, 128), (1000, 196)], 2.6, D)
    pcut(o, cr2([(902, 112), (966, 112), (972, 158), (902, 158)], 2) + [(902, 112)])
    for s in (1, -1): sidecut(o, rr(820, 164, 878, 186, 4, 2), 14.6, s)
    p.append(o)
    p += [bp([(898, 108), (906, 108), (906, 162), (898, 162)], 10.0, .3, M['lens'], 0)]              # amber lens pane
    p += [bp([(818, 186), (1002, 186), (1002, 200), (818, 200)], 12.5, .8, N2, 0)]
    for s in (1, -1):
        p += hexs(836, 192, s, 12.5, 2.4) + hexs(986, 192, s, 12.5, 2.4) + hexs(860, 175, s, 15, 2.0) + hexs(988, 140, s, 16, 2.0)
        p += [yc(944, 172, 5.4, s, 14, 19.4, N3, 22), yc(944, 172, 4.0, s, 14, 20.0, N2, 6)] + [gl([(892, 104), (976, 102)], s, 15.6, .4, E), gl([(814, 158), (884, 152)], s, 16.1, .35, E)]
        p += [bx(852 + 9 * k, 856 + 9 * k, *yb(s, 12, 16.4), 166, 184, N3, .4) for k in range(3)]
    return J('Sights', [o for o in p if o])

def build_all():
    materials(); O = {}
    for n, f in (('Brake', build_brake), ('Shroud', build_shroud), ('Frame', build_frame), ('Receiver', build_receiver), ('Mag', build_mag),
                 ('Stock', build_stock), ('Grip', build_grip), ('Sights', build_sights)): O[n] = f(); O[n].name = n
    O['Trigger'] = join('Trigger', [bp(cr2([(918, 392), (930, 396), (936, 420), (930, 446)], 2) + [(922, 446), (926, 420), (916, 400)], 3.0, .8, M['gy3'], 0)])
    sl = [bp([(1180, 176), (1216, 176), (1220, 186), (1180, 186)], 6.0, 1.0, M['gy3'], 0)]
    for s in (1, -1): sl += [yc(1206, 181, 3.0, s, 5, 9.6, M['dk'], 16)]
    O['RecoilSlide'] = join('RecoilSlide', sl)
    O['Grenade'] = join('Grenade', [xtube('gn', [(700, 0), (700, 13), (702, 14), (750, 14), (752, 12), (752, 0)], 0, 300, M['cop'], 24), xtube('gk', [(752, 0), (752, 11), (762, 11), (762, 0)], 0, 300, M['brs'], 20)])
    if GL: O['Glow'] = join('Glow', GL); GROUPS['attach'].append('Glow')
    tri_report(O); par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'AllTrusted', par, {'Mag': P3(756, 405), 'Trigger': P3(926, 392), 'RecoilSlide': P3(1200, 181), 'Grenade': P3(730, 300)})
