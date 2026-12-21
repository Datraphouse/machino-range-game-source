# FIRST REISSUE v2 parts (exec'd by build_frs.py). px = refs/myth/frs_side.png (ref sheared level), X = (1003 - u) * .7486, Z = (275 - v) * .7486.
# Ref parts traced from frs_z1/z2/z3: olive upper receiver (front lip, metal top clamp, picatinny rail, long side groove, stamped
# MASS-PROD-UTIL, screw, lower rib strip, our gear emblem in place of the maker badge); dark steel handguard with two staggered rows of
# oval vents, square screw, vent grille, side pin; gas block link + upper gas tube + stepped brake; underbody (knurled front drum + cap,
# exposed steel piston tube in a slanted cut, slot + button, collar band); lower receiver with charging cover (Bolt), ejection bar,
# selector + warning tag, serial; diagonal brace bar to the grip; grip; trigger; magwell + magazine with base plate; rear recoil tube,
# stock block + rubber butt pad; holo sight (hood, window, buttons, base); bipod (pivot block, two telescoping legs, feet).
# Moving: Bolt, Magazine, Trigger, Selector, Bipod.
exec(open(os.path.join(_d, 'spd_parts.py'), encoding='utf8').read().split('\ndef cp3')[0])
HR, HH, HU, HL, HG, HS, BV = 37.0, 21.0, 28.0, 40.0, 18.0, 27.0, 300
def rhw(u): return HR - 10 if u < 300 else (HR - 7 + 3 * (u - 300) / 340 if u < 640 else (HR - 4 + 4 * (u - 640) / 260 if u < 900 else HR))
def sl(pts, hw, ch, m, r=4, yc=0.0): return slab('s', pts, hw, ch, m, r, yc)
mir = (1, -1)
def lat(name, prof, v, m, n=28, y=0.0): return mat(plathe(name, [(X(u), r) for u, r in prof], n, Z(v), y), m)
def gear2(u, v, R, s, y, m, teeth=10):
    o = []
    for k in range(teeth):
        a = 2 * math.pi * k / teeth; t = 0.22
        P = [(u + R * .66 * math.cos(a - t), v + R * .66 * math.sin(a - t)), (u + R * math.cos(a - t * .6), v + R * math.sin(a - t * .6)),
             (u + R * math.cos(a + t * .6), v + R * math.sin(a + t * .6)), (u + R * .66 * math.cos(a + t), v + R * .66 * math.sin(a + t))]
        o.append(PL(P, s, y, m, 0.5, 0.1))
    o.append(loopl(circ(u, v, R * .58, 20), s * (y + .3), m, 0.55)); o.append(PL([(u - R * .3, v + R * .25), (u, v - R * .38), (u + R * .3, v + R * .25)], s, y, m, 0.5, 0.1))
    return o

def build_receiver():
    p = []
    R_ = OL('Receiver', [(292, 158, 258, HR - 10, 9, 6), (300, 154, 258, HR - 7, 12, 9), (640, 151, 256, HR - 4, 13, 9), (900, 143, 248, HR, 14, 9), (1005, 141, 246, HR, 14, 9), (1012, 160, 246, HR - 3, 11, 8)], M['pnt'], 0.5)
    for s in mir: dside_slots(R_, s, HR - 2, [(662, 200, 898, 212)], depth=3.0, r=5)
    p.append(R_)
    p.append(sl([(300, 148), (520, 146), (520, 156), (300, 158)], HR - 12, 3.0, M['pnt2'], 3))                     # top spine
    p.append(sl([(520, 146), (612, 146), (618, 176), (515, 176)], rhw(570) + 1.0, 2.0, M['stl'], 3))                         # metal top clamp
    p.append(sl([(612, 136), (905, 130), (905, 146), (612, 152)], 11.0, 1.4, M['dk'], 2)); p.append(sl([(905, 136), (1005, 134), (1008, 142), (905, 144)], 18.0, 2.0, M['pnt2'], 2)); p.append(sl([(300, 152), (400, 150), (400, 154), (300, 156)], 9.0, 1.0, M['stl'], 1))                               # rail base
    for i in range(16):
        u = 620 + 18 * i; p.append(sl([(u, 128 + (i * .4)), (u + 10, 128 + (i * .4)), (u + 10, 138), (u, 138)], 12.0, 1.0, M['dk'], 1))
    for s in mir:
        y = s * HR
        p += dscrews([(330, 227)], s, rhw(330), 2.6, M['stl'], 1.1) 
        for a, b in ((340, 420), (430, 510), (520, 600), (610, 690)): p.append(PL(rrect(a, 252, b - 6, 262, 2), s, rhw(a) - 4, M['dk'], 1.6, 0.3))
        p.append(line([(u, 236 - (u - 300) * .01) for u in range(300, 1001, 50)], 0, M['pnt2'], 0.6)) if False else None
        for k in range(14):
            u0 = 300 + 50 * k; p.append(line([(u0, 238 - k * .5), (u0 + 50, 238 - (k + 1) * .5)], s * (rhw(u0 + 25) - 1.5), M['pnt2'], 0.6))
        p.append(PL(rrect(588, 205, 626, 213, 1), s, rhw(600) - 0.2, M['wh'], 0.4, 0.05)); p.append(PL(rrect(630, 205, 648, 213, 1), s, rhw(640) - 0.2, M['brs'], 0.4, 0.05))
        p += gear2(950, 198, 22, s, HR + .1, M['wh'], 10)
    p.append(text_plate('MASS-PROD-UTIL', 405, 214, 15, 1, rhw(405) - 0.3, M['wh']))
    return J('Receiver', snap2(p))

def build_handguard():
    H = OL('Handguard', [(300, 262, 336, HH - 3, 6, 8), (320, 260, 338, HH, 7, 10), (720, 260, 330, HH, 7, 10), (728, 262, 326, HH - 3, 6, 8)], M['dk'], 0.4)
    for s in mir:
        dside_slots(H, s, HH, [(c - 17, 284, c + 17, 296) for c in (385, 437, 489, 541, 591, 641)], depth=5.0, r=5)
        dside_slots(H, s, HH, [(c - 17, 310, c + 17, 322) for c in (360, 411, 463, 512, 562, 612)], depth=5.0, r=5)
    p = [H]
    for s in mir:
        p.append(PL(rrect(328, 282, 346, 300, 2), s, HH - 2.8, M['stl'], 1.0, 0.3))
        p.append(PL(rrect(672, 272, 712, 288, 2), s, HH + .2, M['stl'], 1.0, 0.3))
        for k in range(5): p.append(line([(676, 275 + 3 * k), (708, 275 + 3 * k)], s * (HH + 1.3), M['dk'], 0.35))
        p.append(mat(bevel(cyl('pn', (X(737), Z(278)), 6.0, s * (HH - 2), s * (HH + 2.0), 'Y', 22), 0.6, 1), M['stl']))
        p.append(mat(bevel(cyl('pc', (X(737), Z(278)), 2.6, s * (HH + 1.8), s * (HH + 2.6), 'Y', 12), 0.3, 1), M['dk']))
    p.append(sl([(720, 262), (770, 262), (770, 340), (720, 340)], HH - 1, 2.0, M['pnt'], 4))                          # handguard nut
    return J('Handguard', snap2(p))

def build_barrel():
    S, D, B = M['stl'], M['dk'], M['blk']; p = []
    p.append(lat('br', [(300, 0), (300, 14), (130, 14), (130, 0)], BV, S))
    p.append(lat('mb', [(125, 10), (125, 20), (130, 22), (186, 22), (190, 18), (194, 22), (198, 18), (202, 22), (206, 18), (212, 24), (232, 24), (236, 28),
                         (252, 28), (256, 22), (300, 22), (300, 10), (125, 10)], BV, S, 36))
    p.append(lat('bo', [(122, 0), (122, 8), (150, 8), (150, 0)], BV, B, 20))
    for k in range(4):                                                   # brake side ports
        p.append(mat(bevel(cyl('pt', (X(140 + 12 * k), Z(BV)), 3.0, -23, 23, 'Y', 12), 0, 1), B))
    L_ = sl([(240, 186), (282, 186), (300, 200), (300, 330), (282, 336), (240, 336), (226, 320), (226, 200)], 26.0, 6.0, D, 18)       # gas block link
    p.append(L_)
    p.append(lat('gt', [(212, 14), (212, 26), (220, 30), (300, 30), (300, 14), (212, 14)], 222, S, 32))
    p.append(lat('gi', [(208, 0), (208, 15), (230, 15), (230, 0)], 222, B, 20))
    for s in mir: p.append(PL(rrect(268, 240, 276, 252, 1), s, 26.2, M['blk'], 0.5, 0.1))
    return J('Barrel', snap2(p))

def build_underbody():
    p = []
    U_ = sl([(345, 345), (738, 340), (750, 352), (750, 436), (700, 455), (560, 470), (420, 462), (366, 440), (345, 410)], HU, 12.0, M['pnt'], 8)
    pocket(U_, [(440, 344), (620, 344), (660, 380), (650, 398), (468, 398)], HU, depth=12.0, ch=1.0)
    pocket(U_, rrect(632, 424, 690, 444, 8), HU, depth=4.0, ch=0.6)
    p.append(U_)
    p.append(lat('pi', [(450, 0), (450, 18), (600, 18), (606, 14), (640, 14), (640, 0)], 368, M['stl'], 28))                          # exposed piston tube
    p.append(lat('kn', [(318, 0), (318, 30), (324, 33), (372, 33), (378, 30), (378, 0)], 400, M['dk'], 40))                           # knurled drum
    for u in range(326, 372, 4): p.append(lat('kr', [(u, 32.6), (u, 34.0), (u + 2, 34.0), (u + 2, 32.6)], 400, M['stl'], 40))
    p.append(lat('cp', [(300, 0), (300, 12), (304, 14), (320, 14), (320, 0)], 400, M['stl'], 24))
    p.append(lat('cb', [(296, 0), (296, 7), (302, 7), (302, 0)], 400, M['blk'], 16))
    p.append(sl([(736, 336), (752, 336), (756, 442), (740, 446)], HU + 1.5, 1.2, M['stl'], 2))                                       # collar band
    for s in mir:
        y = s * HU
        p += dscrews([(400, 392), (722, 418)], s, HU, 2.6, M['stl'], 1.1)
        p.append(PL([(530, 430), (600, 426), (610, 436), (590, 448), (540, 450)], s, HU + .2, M['pnt2'], 1.2, 0.4))
        p.append(line([(612, 400), (616, 456)], y, M['pnt2'], 0.5)); p.append(line([(372, 402), (612, 402)], y, M['pnt2'], 0.45))
        p.append(PL(rrect(654, 428, 672, 440, 2), s, HU - 3.5, M['dk'], 2.0, 0.4))
    p.append(text_plate('S0626ACE5', 450, 410, 8, 1, HU + .05, M['wh'])); p.append(text_plate('UTIL 2 RND', 650, 408, 7, 1, HU + .05, M['wh']))
    return J('Underbody', snap2(p))

def build_lower():
    p = []
    LW = sl([(722, 332), (742, 300), (880, 282), (1000, 262), (1100, 250), (1265, 244), (1282, 258), (1282, 352), (1252, 400), (1088, 402), (1076, 326),
             (1040, 302), (990, 328), (880, 352), (790, 372), (756, 384)], HL, 13.0, M['pnt'], 8)
    p.append(LW)
    BR = sl([(750, 404), (790, 392), (930, 344), (1000, 330), (1004, 350), (950, 376), (880, 420), (930, 470), (975, 496), (1060, 506), (1062, 526),
             (985, 528), (940, 508), (860, 472), (752, 444)], HL - 8, 5.0, M['pnt'], 8)
    p.append(BR)
    p.append(sl([(1080, 312), (1252, 312), (1262, 330), (1250, 404), (1086, 404), (1074, 330)], HL - 2, 10.0, M['pnt2'], 6))           # magwell flare
    p.append(sl([(880, 244), (1050, 242), (1052, 262), (882, 266)], HL + 1.0, 1.4, M['stl'], 2))                                       # ejection bar
    p.append(lat('rt', [(1080, 0), (1080, 26), (1090, 30), (1250, 30), (1256, 26), (1256, 0)], 198, M['pnt'], 32))                      # rear recoil tube
    for u in (1140, 1200): p.append(lat('rr', [(u, 29.5), (u, 31.4), (u + 6, 31.4), (u + 6, 29.5)], 198, M['dk'], 32))
    p.append(sl([(1050, 150), (1132, 150), (1136, 168), (1046, 168)], 16.0, 3.0, M['pnt2'], 3)); p.append(sl([(1140, 158), (1250, 156), (1252, 170), (1140, 172)], 12.0, 2.4, M['dk'], 3))
    for s in mir:
        y = s * HL
        p += dscrews([(1118, 348), (1200, 330), (850, 300), (1200, 268)], s, HL, 2.4, M['stl'], 1.0)
        p.append(PL([(1120, 280), (1250, 274), (1250, 290), (1120, 296)], s, HL + .2, M['pnt2'], 1.0, 0.3))
        p.append(PL([(1176, 335), (1192, 330), (1196, 356), (1180, 360)], s, HL + 1.6, M['dk'], 1.0, 0.3))
        p.append(line([(760, 396), (930, 350), (1000, 336)], s * (HL - 4), M['pnt2'], 0.5))
        p.append(PL(rrect(1000, 202, 1060, 222, 2), s, HL + 3.0, M['stl'], 1.2, 0.3)) if False else None
    p.append(PL(rrect(980, 296, 1020, 304, 1), 1, HL + .1, M['brs'], 0.6, 0.1))                                                     # warning tag
    p.append(text_plate('SN 00-CA-SAW-443.8', 1210, 268, 9, 1, HL + 1.25, M['wh']))
    return J('Lower', snap2(p))

def build_bolt():
    p = [sl([(790, 232), (900, 230), (900, 262), (870, 280), (800, 280), (790, 268)], HL + 3.0, 2.0, M['stl'], 6)]
    for s in mir: p.append(PL(rrect(820, 252, 852, 262, 4), s, HL + 3.0, M['blk'], 0.8, 0.2))
    p.append(sl([(900, 236), (930, 236), (934, 246), (900, 248)], HL + 6, 1.0, M['dk'], 2))
    return J('Bolt', p)

def build_grip():
    GS = [((990, 340), (1042, 336), HG - .5), ((980, 400), (1058, 408), HG), ((976, 460), (1068, 468), HG), ((990, 504), (1066, 508), HG - 1), ((1000, 522), (1060, 524), HG - 2)]
    p = [gloft('Grip', GS, M['pnt'], 26, .8, 4)]
    for s in mir:
        p.append(PL([(990, 380), (1040, 378), (1052, 470), (1000, 482)], s, HG + .2, M['pnt2'], 1.2, 0.4))
        p.append(mat(bevel(cyl('gs', (X(1040), Z(478)), 2.4, s * HG, s * (HG + 1.4), 'Y', 12), 0.3, 1), M['stl']))
    return J('Grip', snap2(p))

def build_trigger():
    return J('Trigger', [sl([(952, 352), (964, 352), (964, 384), (952, 404), (940, 412), (936, 404), (948, 388), (950, 368)], 3.0, 0.9, M['stl'], 3)])
def build_selector():
    return J('Selector', [sl([(930, 288), (980, 290), (986, 298), (936, 302), (928, 296)], HL + 1.6, 0.6, M['stl'], 3),
                          mat(bevel(cyl('sp', (X(940), Z(295)), 5.0, -(HL + 2.2), HL + 2.2, 'Y', 18), 0.5, 1), M['dk'])])

def build_magazine():
    p = [sl([(1095, 395), (1188, 395), (1182, 515), (1092, 512)], 18.0, 4.0, M['dk'], 4)]
    p.append(sl([(1080, 506), (1196, 512), (1196, 536), (1186, 545), (1082, 534)], 20.5, 4.0, M['stl'], 3))
    for s in mir:
        for k in range(3): p.append(PL(rrect(1112, 420 + 30 * k, 1124, 440 + 30 * k, 3), s, 18.0, M['stl'], 0.6, 0.2))
        p.append(line([(1150, 400), (1146, 508)], s * 18.0, M['stl'], 0.5))
    return J('Magazine', snap2(p))

def build_stock():
    p = [sl([(1252, 150), (1286, 150), (1290, 380), (1252, 360)], HS, 7.0, M['pnt'], 5)]
    p.append(sl([(1286, 146), (1338, 146), (1352, 162), (1354, 362), (1340, 380), (1292, 380), (1284, 362)], HS - 3.0, 7.0, M['rub'], 10))
    p.append(sl([(1176, 152), (1250, 150), (1252, 160), (1176, 162)], 18.0, 2.0, M['pnt2'], 3)); p.append(sl([(1296, 140), (1334, 140), (1336, 148), (1296, 148)], 14.0, 1.6, M['dk'], 2))
    for s in mir:
        for k in range(6): p.append(line([(1300, 172 + 34 * k), (1340, 172 + 34 * k)], s * (HS - 3.0), M['blk'], 0.6))
        p += dscrews([(1268, 200), (1268, 320)], s, HS, 2.4, M['stl'], 1.0)
    return J('Stock', snap2(p))

def build_sight():
    p = [sl([(742, 116), (900, 114), (904, 140), (738, 142)], 15.0, 2.0, M['pnt2'], 3)]
    H = sl([(740, 102), (752, 90), (798, 92), (800, 56), (814, 44), (872, 44), (888, 60), (890, 116), (742, 118)], 17.0, 3.4, M['pnt'], 6)
    through(H, rrect(804, 56, 842, 112, 6), ch=1.0, hw=60); p.append(H)
    p.append(sl([(736, 96), (800, 98), (800, 122), (736, 120)], 12.0, 2.0, M['pnt2'], 6))
    for s in mir:
        for u in (852, 872): p.append(PL(rrect(u - 8, 120, u + 8, 134, 2), s, 15.1, M['blk'], 1.0, 0.3))
        p += dscrews([(878, 96), (760, 132), (880, 134)], s, 15.0, 2.0, M['stl'], 0.9)
    return J('Sight', snap2(p))

def leg(a, b, w, m):
    (u0, v0), (u1, v1) = a, b; L = math.hypot(u1 - u0, v1 - v0); nx, ny = -(v1 - v0) / L * w / 2, (u1 - u0) / L * w / 2
    return [(u0 + nx, v0 + ny), (u1 + nx, v1 + ny), (u1 - nx, v1 - ny), (u0 - nx, v0 - ny)]
def build_bipod():
    p = [sl([(330, 446), (400, 442), (404, 470), (340, 478)], 12.0, 2.0, M['dk'], 4)]
    p.append(mat(bevel(cyl('bp', (X(362), Z(468)), 8.0, -13.5, 13.5, 'Y', 22), 0.6, 1), M['stl']))
    for (pv, mid, ft, fp_), yy in ((((350, 462), (205, 510), (30, 568), [(4, 548), (34, 536), (62, 598), (40, 614)]), 7.5), (((372, 470), (265, 545), (90, 630), [(84, 600), (108, 592), (128, 688), (106, 696)]), -7.5)):
        p.append(sl(leg(pv, mid, 16, None), 4.0, 1.0, M['dk'], 2, yy))
        p.append(sl(leg((mid[0] + 10, mid[1] - 4), ft, 24, None), 5.5, 1.6, M['pnt'], 3, yy))
        p.append(sl(fp_, 8.0, 1.6, M['dk'], 3, yy))
        q = leg(pv, mid, 6, None); c = ((pv[0] + mid[0]) / 2, (pv[1] + mid[1]) / 2)
        for s in (1, -1): p.append(PL(leg((c[0] + 14, c[1] - 5), (c[0] - 14, c[1] + 5), 7, None), s, abs(yy) * (s * (1 if yy > 0 else -1)) + 4.0 * s if False else s * 1, M['blk'], 0.5, 0.1)) if False else None
    return J('Bipod', p)

def build_all():
    materials(); brushed(M['stl']); brushed(M['dk'], 0.6); O = {}
    for n, f in (('Receiver', build_receiver), ('Handguard', build_handguard), ('Barrel', build_barrel), ('Underbody', build_underbody), ('Lower', build_lower),
                 ('Bolt', build_bolt), ('Grip', build_grip), ('Trigger', build_trigger), ('Selector', build_selector), ('Magazine', build_magazine),
                 ('Stock', build_stock), ('Sight', build_sight), ('Bipod', build_bipod)):
        O[n] = f(); O[n].name = n
    O['OpticLens'] = mat(gbox('OpticLens', X(824), X(820), -16.6, 16.6, Z(114), Z(54)), M['lens'])
    O['OpticDot'] = join('OpticDot', [blob('od', 822, 84, 0, 1.2, 1.2, 1.2, M['vg'], 8)])
    tri_report(O)
    return finish(O, 'FirstReissue', {'OpticLens': 'Sight', 'OpticDot': 'Sight'},
                  {'Bolt': P3(845, 255), 'Magazine': P3(1140, 398), 'Trigger': P3(958, 354), 'Selector': P3(940, 295), 'Bipod': P3(362, 468)})
