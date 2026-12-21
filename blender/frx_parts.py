# FIRST RESPONSE v2 parts (exec'd by build_frx.py). px = refs/myth/frx_side.png (ref as-is, muzzle left),
# X = (40 - u) * 0.22, Z = (170 - v) * 0.22 (mm). Widths are the ref's own (no width-rule fattening, see memory true-ref-widths).
# Ref parts: olive upper housing with 3 dimples, cylinder window, twin front bores; perforated lower barrel tube ending in a
# perforated cone; steel cell cylinder with knurled front ring; lower housing with chevron notch, twin cyan LEDs, gears;
# copper cables under the cylinder; rear frame + squared guard, trigger, slider latch, cyan "A-30/120" counter, grip with
# flared base; front + rear sights. Moving: Cylinder, Trigger, Latch.
exec(open(os.path.join(_d, 'spd_parts.py'), encoding='utf8').read().split('\ndef cp3')[0])
BV = 305                                   # lower (firing) barrel axis
HU, HL, HG, RC = 18.0, 15.5, 15.0, 20.0
CV = 265
def sl(pts, hw, ch, m, r=4, yc=0.0): return slab('s', pts, hw, ch, m, r, yc)
def gear2(u, v, R, s, y, m, teeth=8):
    o = []
    for k in range(teeth):
        a = 2 * math.pi * k / teeth; t = 0.26
        P = [(u + R * .62 * math.cos(a - t), v + R * .62 * math.sin(a - t)), (u + R * math.cos(a - t * .6), v + R * math.sin(a - t * .6)),
             (u + R * math.cos(a + t * .6), v + R * math.sin(a + t * .6)), (u + R * .62 * math.cos(a + t), v + R * .62 * math.sin(a + t))]
        o.append(PL(P, s, y, m, 0.5, 0.1))
    o.append(loopl(circ(u, v, R * .5, 18), s * (y + .3), m, 0.9))
    return o

def build_slide():
    p = []
    U = OL('Slide', [(60, 84, 296, HU - 3, 5, 3), (70, 76, 300, HU - 2.5, 6, 3), (686, 76, 300, HU - 1.5, 6, 3), (696, 76, 398, HU + 0.5, 6, 4),
                     (1150, 78, 398, HU + 1, 6, 4), (1240, 80, 300, HU, 6, 4), (1252, 86, 210, HU - 3, 5, 4)], M['ol'], 0.5)
    through(U, rrect(690, 158, 1040, 388, 14), ch=1.0, hw=60)                       # cylinder window
    for s in (1, -1):
        for u in (205, 340, 470): pocket(U, circ(u, 190, 31, 20), HU, depth=1.6, sides=(s,), ch=1.0)
        dside_slots(U, s, HU, [(118, 111, 132, 125), (1076, 113, 1088, 125), (1066, 149, 1078, 161), (1096, 149, 1108, 161)], depth=3, r=3)
    p.append(U)
    p.append(sl([(58, 82), (92, 76), (92, 298), (58, 298)], HU - 1.2, 2.0, M['ol'], 3))                         # front cap
    p.append(sl([(700, 74), (1150, 74), (1150, 120), (780, 120), (700, 100)], HU + 1.8, 1.4, M['ol'], 3))           # raised rear top plate
    for s in (1, -1):
        y = s * HU
        p.append(loopl(rrect(689, 157, 1041, 389, 14), s * (HU + 0.4), M['dk'], 0.6))
        p.append(line([(780, 120), (1150, 120)], y, M['dk'], 0.35))
        p += gear2(130, 247, 15, s, HU, M['wh']); p += gear2(597, 228, 17, s, HU, M['wh']); p += gear2(1035, 124, 15, s, HU, M['wh'])
        for k in range(5): p.append(PL([(560 + 20 * k, 108), (574 + 20 * k, 108), (566 + 20 * k, 120), (552 + 20 * k, 120)], s, HU, M['wh'], 0.4, 0.1))
        p.append(text_plate('D2-H1-UTIL-19842', 180, 271, 15, s, HU + 0.3, M['wh']))
        p.append(text_plate('SERVICE MODEL', 565, 258, 11, s, HU + 0.3, M['wh']))
        p.append(text_plate('SERVICE MODEL', 930, 143, 11, s, HU + 0.3, M['wh']))
        p.append(sl(rrect(1110, 172, 1230, 222, 8), 1.2, 0.4, M['dk'], 2, s * (HU + 0.6)))   # counter bezel
    p.append(mat(plathe('ub', [(X(38), 0), (X(38), 5.0), (X(70), 5.0), (X(70), 0)], 24, Z(160)), M['stl']))   # upper bore sleeve
    p.append(mat(plathe('uo', [(X(36), 0), (X(36), 3.0), (X(60), 3.0), (X(60), 0)], 18, Z(160)), M['blk']))
    return J('Slide', snap2(p))

def build_barrel():
    p = [mat(plathe('bt', [(X(44), 0), (X(44), 7.6), (X(50), 8.4), (X(690), 8.4), (X(770), 5.2), (X(800), 5.2), (X(800), 0)], 28, Z(BV)), M['stl'])]
    for u in (66, 690): p.append(mat(plathe('cl', [(X(u), 7.0), (X(u), 9.6), (X(u + 14), 9.6), (X(u + 14), 7.0)], 28, Z(BV)), M['dk']))
    p.append(mat(plathe('bo', [(X(42), 0), (X(42), 5.2), (X(50), 5.2), (X(50), 0)], 20, Z(BV)), M['blk']))
    for s in (1, -1):
        for row, dv in ((0, -20), (1, 0), (2, 20)):
            for k in range(17):
                u = 90 + k * 38 + (19 if row == 1 else 0)
                if u > 740: continue
                rr = 8.4 if u < 690 else 8.4 - (u - 690) / 80 * 3.2
                yy = math.sqrt(max(rr * rr - (dv * MMPX) ** 2, 1))
                p.append(mat(cyl('h', (X(u), Z(BV + dv)), 1.4, s * (yy - 0.6), s * (yy + 0.3), 'Y', 10), M['blk']))
    return J('Barrel', p)

def build_cyl():
    p = [mat(plathe('cy', [(X(760), 0), (X(760), RC - 2), (X(766), RC), (X(1010), RC), (X(1018), RC - 2), (X(1018), 0)], 40, Z(CV)), M['stl'])]
    for k in range(14): p.append(mat(plathe('kn', [(X(768 + 3 * k), RC), (X(768 + 3 * k), RC + 0.6), (X(769.5 + 3 * k), RC + 0.6), (X(769.5 + 3 * k), RC)], 40, Z(CV)), M['dk']))
    for a in range(6):
        ang = a * math.pi / 3
        p.append(mat(gbox('fl', X(1000), X(830), math.sin(ang) * RC - 1.4, math.sin(ang) * RC + 1.4, Z(CV) + math.cos(ang) * RC - 1.0, Z(CV) + math.cos(ang) * RC + 0.4), M['dk']))
    return J('Cylinder', p)

def build_frame():
    p = []
    F = OL('fr', [(95, 356, 556, HL - 3, 3, 6), (122, 350, 584, HL - 1.5, 3, 7), (650, 350, 580, HL + 0.5, 3, 7), (718, 352, 572, HL - 1, 3, 6),
                  (726, 390, 526, HL, 3, 4), (1150, 390, 526, HL, 3, 4)], M['ol'], 0.3)
    through(F, [(664, 540), (700, 540), (722, 566), (664, 566)], ch=0.5, hw=40)        # chevron notch
    through(F, [(1040, 406), (1146, 406), (1146, 540), (984, 540), (1000, 470), (1018, 424)], ch=0.6, hw=40)   # trigger opening
    for s in (1, -1):
        dside_slots(F, s, HL, [(782, 444, 910, 518)], depth=1.6, r=3)
        dside_slots(F, s, HL, [(150, 426, 166, 442), (592, 506, 608, 522), (856, 470, 868, 482)], depth=3, r=3)
        p.append(line([(130, 520), (700, 520)], s * HL, M['dk'], 0.4))
        p.append(sl(rrect(414, 428, 546, 486, 18), 1.0, 0.3, M['dk'], 2, s * (HL + 0.4)))      # LED bezel
        p += gear2(200, 435, 17, s, HL, M['wh'])
        p.append(text_plate('FOUNDRY UTILITARIAN', 880, 402, 12, s, HL + 0.3, M['wh']))
    p.append(F)
    p.append(sl([(95, 354), (136, 350), (136, 584), (118, 584), (95, 556)], HL, 2.0, M['ol'], 3))                      # front end cap
    tg = sl([(905, 520), (1150, 520), (1160, 580), (918, 582), (905, 556)], 7.0, 1.6, M['ol'], 5)
    through(tg, [(930, 528), (1140, 528), (1145, 546), (934, 546)], ch=0.4, hw=30); p.append(tg)
    p.append(sl([(1040, 280), (1252, 210), (1296, 250), (1300, 320), (1180, 400), (1040, 400)], HG, 2.4, M['ol'], 5))   # grip top / backstrap hump
    GS = [((1156, 400), (1300, 320), HG), ((1160, 500), (1320, 470), HG), ((1160, 590), (1342, 580), HG), ((1176, 680), (1360, 668), HG + .5), ((1132, 742), (1352, 742), HG + 1)]
    p.append(gloft('Grip', GS, M['ol'], 24, .82, 4))
    for s in (1, -1):
        GP_ = [(1150, 300), (1250, 290), (1292, 340), (1310, 450), (1330, 560), (1338, 640), (1272, 682), (1238, 600), (1212, 520), (1178, 420), (1150, 380)]
        p.append(PL(GP_, s, HG + .3, M['grp'], 1.2, 0.4)); p.append(loopl(inset(GP_, -1.5), s * (HG + 0.8), M['dk'], 0.5))
        p.append(sl([(1134, 696), (1356, 690), (1350, 742), (1136, 744)], 1.0, 0.4, M['dk'], 2, s * (HG + 0.8)))
    return J('Frame', snap2(p))

def build_cables():
    p = []
    for k, dy in enumerate((-6, -2, 2, 6)):
        P = [(560, 355 + k * 3), (640, 348 + k * 4), (740, 362 + k * 3), (800, 372 + k * 2), (860, 368 + k * 3), (900, 360 + k * 2)]
        p.append(line(P, dy, M['cop'] if k % 2 == 0 else M['org'], 1.1))
    p.append(mat(plathe('cl', [(X(590), 0), (X(590), 7), (X(620), 7), (X(620), 0)], 16, Z(358)), M['dk']))
    return J('Cables', p)

def build_sights():
    p = [sl([(106, 36), (158, 36), (170, 78), (100, 78)], 4.0, 1.0, M['dk'], 3),
         sl([(1056, 30), (1162, 30), (1168, 80), (1050, 80)], 9.0, 1.4, M['dk'], 3)]
    p.append(sl(rrect(1110, 46, 1136, 60, 6), 1.0, 0.3, M['stl'], 2, 9.6))
    return J('Sights', p)
def build_trigger():
    return J('Trigger', [sl([(1050, 392), (1074, 392), (1090, 462), (1086, 510), (1072, 516), (1070, 470), (1056, 440)], 3.4, 0.9, M['dk'], 3)])
def build_latch():
    return J('Latch', [sl(rrect(1120, 236, 1244, 274, 16), 2.2, 0.8, M['stl'], 3, HU + 1.0), sl(rrect(1120, 236, 1244, 274, 16), 2.2, 0.8, M['stl'], 3, -(HU + 1.0))])

def build_all():
    materials(); brushed(M['stl']); O = {}
    for n, f in (('Slide', build_slide), ('Barrel', build_barrel), ('Cylinder', build_cyl), ('Frame', build_frame), ('Cables', build_cables),
                 ('Sights', build_sights), ('Trigger', build_trigger), ('Latch', build_latch)):
        O[n] = f(); O[n].name = n
    gl = []
    for s in (1, -1):
        gl.append(mat(cprism('cn', [(X(1116), Z(178)), (X(1224), Z(178)), (X(1224), Z(216)), (X(1116), Z(216))], 0.3, 0.1, s * (HU + 1.0)), M['lens']))
        for a, b in ((424, 470), (480, 532)): gl.append(mat(cprism('ld', cp(rrect(a, 444, b, 462, 8), 2), 0.6, 0.15, s * (HL + 0.7)), M['lens']))
    O['Glow'] = join('Glow', gl)
    for s in (1, -1): O['Slide'] = join('Slide', [O['Slide'], text_plate('A-30/120', 1170, 197, 22, s, HU + 1.35, M['dk'])])
    tri_report(O)
    return finish(O, 'FirstResponse', {'Glow': 'Slide'}, {'Cylinder': P3(890, CV), 'Trigger': P3(1062, 418), 'Latch': P3(1182, 255)})
