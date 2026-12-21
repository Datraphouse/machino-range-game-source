# P.E.B v2 parts (exec'd by build_pbx.py). px = refs/myth/pbx_side.png (ref as-is, muzzle left; the prongs fan apart by design),
# X = (1145 - u) * 0.65, Z = (380 - v) * 0.65 (mm). Old game frame kept (muzzle X = 432). True ref widths (memory true-ref-widths).
# Ref parts: olive upper + lower prongs with dark claw tips, side window slots, perforated steel vent panels (VentU / VentL);
# exposed emitter core: muzzle ring, slotted sleeve, copper-coil drum with steel end caps (Coil, spins), capacitor tubes + coil
# rings; blue braided hoses; olive receiver with serial + calibre stamp, boxed optic with window; rear housing with vent grille,
# top capacitor tube; magazine with warning label; pistol grip + angled thumbhole strut. Our gear emblem replaces the ref's mark.
exec(open(os.path.join(_d, 'spd_parts.py'), encoding='utf8').read().split('\ndef cp3')[0])
BV = 380
HP, HB, HH, HG = 15.0, 21.0, 23.0, 14.0           # prong / body / rear housing / grip half-widths
def sl(pts, hw, ch, m, r=4, yc=0.0): return slab('s', pts, hw, ch, m, r, yc)
def tube(u0, u1, r, v, m, seg=28): return mat(plathe('t', [(X(u0), 0), (X(u0), r), (X(u1), r), (X(u1), 0)], seg, Z(v)), m)
def ring(u0, u1, r0, r1, v, m, seg=28): return mat(plathe('r', [(X(u0), r0), (X(u0), r1), (X(u1), r1), (X(u1), r0)], seg, Z(v)), m)
def gear2(u, v, R, s, y, m, teeth=8):
    o = []
    for k in range(teeth):
        a = 2 * math.pi * k / teeth; t = 0.26
        P = [(u + R * .62 * math.cos(a - t), v + R * .62 * math.sin(a - t)), (u + R * math.cos(a - t * .6), v + R * math.sin(a - t * .6)),
             (u + R * math.cos(a + t * .6), v + R * math.sin(a + t * .6)), (u + R * .62 * math.cos(a + t), v + R * .62 * math.sin(a + t))]
        o.append(PL(P, s, y, m, 0.5, 0.1))
    o.append(loopl(circ(u, v, R * .5, 18), s * (y + .3), m, 0.9))
    return o

def prong(top):
    if top:
        P = OL('pu', [(40, 182, 214, HP - 4, 7, 6), (70, 172, 300, HP - 2, 8, 6), (130, 174, 346, HP, 9, 7), (225, 176, 268, HP, 9, 6),
                      (560, 188, 268, HP, 9, 6), (600, 190, 300, HP, 9, 6)], M['ol'], 0.85)
        slots = [(258, 210, 332, 228), (345, 212, 418, 230), (430, 214, 494, 232)]
    else:
        P = OL('pl', [(42, 600, 632, HP - 4, 6, 7), (70, 540, 640, HP - 2, 7, 8), (150, 460, 636, HP, 8, 9), (240, 520, 626, HP, 8, 9),
                      (560, 520, 590, HP, 8, 9), (700, 510, 560, HP, 8, 9)], M['ol'], 0.85)
        slots = [(262, 566, 334, 584), (346, 562, 418, 580), (430, 556, 494, 574)]
    for s in (1, -1): dside_slots(P, s, HP, slots, depth=3.0, r=6)
    fr_ = []
    for s in (1, -1):
        u0, u1 = slots[0][0] - 14, slots[-1][2] + 14; va, vb = min(q[1] for q in slots) - 10, max(q[3] for q in slots) + 10
        f = sl([(u0, va), (u1, va), (u1, vb), (u0, vb)], 1.1, 0.5, M['ol'], 4, s * (HP + 0.9))
        for q in slots: through(f, rrect(q[0] - 3, q[1] - 3, q[2] + 3, q[3] + 3, 6), ch=0.3, hw=40)
        fr_.append(f)
    return join('pr', [P] + fr_)

def build_prongs():
    p = [prong(True), prong(False)]
    for s in (1, -1):
        p += dscrews([(548, 242), (548, 528)], s, HP, 2.4, M['stl'], 1.0)
        p.append(line([(150, 200), (540, 206)], s * HP, M['dk'], 0.5)); p.append(line([(240, 540), (540, 534)], s * HP, M['dk'], 0.5))
        p.append(sl([(42, 182), (130, 176), (140, 346), (110, 346), (60, 260)], 2.0, 0.6, M['dk'], 4, s * (HP - 1.2)))    # claw tips
        p.append(sl([(44, 600), (150, 462), (190, 462), (190, 530), (100, 640)], 2.0, 0.6, M['dk'], 4, s * (HP - 1.2)))
    p.append(sl([(150, 166), (540, 176), (540, 186), (150, 178)], 5.0, 1.2, M['ol'], 2))
    for u0, u1 in ((180, 260), (280, 360), (380, 460), (480, 530)): p.append(sl([(u0, 162 + (u0 - 150) * .026), (u1, 162 + (u1 - 150) * .026), (u1, 176 + (u1 - 150) * .026), (u0, 176 + (u0 - 150) * .026)], 3.0, 0.8, M['dk'], 2))
    for u0, u1 in ((260, 330), (350, 420), (440, 520)): p.append(sl([(u0, 514), (u1, 512), (u1, 524), (u0, 526)], 3.0, 0.8, M['dk'], 2))
    p.append(sl([(240, 518), (540, 512), (540, 524), (240, 530)], 5.0, 1.2, M['ol'], 2))
    for a, b in ((180, 270), (520, 590)): p.append(sl([(538, a), (578, a), (578, b), (538, b)], HP + 1.6, 1.6, M['ol'], 3))
    return J('Prongs', snap2(p))

def vent(name, v0, v1, slope):
    b = sl([(230, v0), (535, v0 + slope), (535, v1 + slope), (230, v1)], HP - 3, 1.0, M['stl'], 2)
    b = join(name + 'j', [b, sl([(392, v0 + 2), (404, v0 + 2), (404, v1), (392, v1)], HP - 1.6, 0.6, M['dk'], 1), sl([(230, v0 + 2), (240, v0 + 2), (240, v1), (230, v1)], HP - 1.6, 0.6, M['dk'], 1)])
    for s in (1, -1):
        for row in range(3):
            for k in range(26):
                u = 242 + k * 11.4; v = v0 + 14 + row * (v1 - v0 - 22) / 2 + slope * (u - 230) / 305
                cut(b, cyl('vh', (X(u), Z(v)), 1.5, s * (HP - 5), s * (HP + 1), 'Y', 8))
    return J(name, [b])

def build_body():
    B = OL('Body', [(590, 190, 330, HB - 3, 6, 4), (620, 188, 300, HB, 8, 4), (980, 200, 300, HB, 8, 4), (1000, 212, 300, HB - 2, 6, 4)], M['ol'], 0.85)
    p = [B]
    for s in (1, -1):
        p += gear2(614, 242, 17, s, HB, M['wh'])
        p.append(text_plate('SRL-HG-7734-F', 930, 235, 15, s, HB + 0.3, M['wh']))
        p.append(text_plate('CAL: 12 Prms E:196', 930, 256, 12, s, HB + 0.3, M['wh']))
        p.append(line([(620, 286), (990, 290)], s * HB, M['dk'], 0.5))
    p.append(sl([(620, 180), (830, 184), (830, 196), (620, 192)], 8.0, 1.4, M['dk'], 2))
    for k in range(8): p.append(sl(rrect(630 + 25 * k, 176, 642 + 25 * k, 184, 1), 8.0, 0.4, M['dk'], 1))
    return J('Body', snap2(p))

def build_housing():
    H = OL('Housing', [(560, 446, 552, HB - 3, 5, 5), (600, 446, 560, HB, 6, 6), (1000, 470, 520, HB, 6, 6), (1010, 260, 470, HH, 7, 6),
                       (1210, 236, 470, HH, 9, 6), (1270, 236, 450, HH, 9, 6), (1292, 250, 430, HH - 3, 7, 5)], M['ol'], 0.85)
    p = [H]
    for s in (1, -1):
        dside_slots(H, s, HH, [(1220, 362 + 9 * k, 1280, 366 + 9 * k) for k in range(4)], depth=2.4, r=1.5)
        p.append(sl(rrect(1022, 326, 1150, 342, 6), 2.4, 0.3, M['dk'], 2, s * (HH - 1.6)))
        p.append(sl(rrect(1048, 296, 1086, 312, 5), 4.0, 0.4, M['dk'], 2, s * (HH - 3.0)))
        p += gear2(870, 492, 15, s, HB, M['wh']); p += gear2(1170, 345, 18, s, HH, M['wh'])
        p.append(text_plate('DANGER - EXPOSED CONDUCTORS', 1120, 418, 10, s, HH + 0.3, M['wh']))
        p += dscrews([(1040, 300), (1270, 420)], s, HH, 2.0, M['stl'], 0.9); p += dscrews([(640, 500)], s, HB, 2.0, M['stl'], 0.9)
    p.append(sl([(1016, 256), (1206, 232), (1206, 244), (1016, 268)], HH - 7, 1.4, M['ol'], 2))
    p.append(sl([(1214, 236), (1272, 236), (1272, 248), (1214, 248)], HH - 4, 1.4, M['ol'], 2))
    p.append(sl([(1230, 228), (1262, 228), (1262, 240), (1230, 240)], 6.0, 1.0, M['dk'], 2))
    p.append(tube(1050, 1200, 11.0, 262, M['stl'])); p.append(ring(1060, 1074, 10.6, 12.2, 262, M['dk'])); p.append(ring(1176, 1190, 10.6, 12.2, 262, M['dk']))
    # pistol grip + angled thumbhole strut
    GS = [((1044, 470), (1110, 470), HG), ((1058, 540), (1124, 540), HG), ((1070, 600), (1136, 604), HG), ((1076, 634), (1150, 636), HG)]
    p.append(gloft('Grip', GS, M['ol'], 22, .82, 4))
    st = sl([(1220, 450), (1286, 444), (1150, 630), (1110, 640), (1108, 600)], HG - 1, 3.0, M['ol'], 6); p.append(st)
    tg = sl([(990, 500), (1050, 500), (1050, 520), (1000, 540), (990, 530)], 5.0, 1.0, M['ol'], 4); p.append(tg)
    return J('Housing', snap2(p))

def build_coil():
    p = [mat(plathe('cd', [(X(680), 0), (X(680), 32), (X(690), 37), (X(820), 37), (X(830), 32), (X(830), 0)], 40, Z(372)), M['stl'])]
    for k in range(11): p.append(ring(700 + 11 * k, 706 + 11 * k, 36, 37.8, 372, M['cop'] if 3 <= k <= 7 else M['dk'], 40))
    for k in range(4): p.append(ring(696 + 34 * k, 704 + 34 * k, 36, 39.5, 372, M['stl'], 40))
    p.append(mat(plathe('ec', [(X(672), 0), (X(672), 22), (X(684), 26), (X(684), 0)], 32, Z(372)), M['dk']))
    return J('Coil', p)

def build_core():
    p = [mat(plathe('mz', [(X(474), 0), (X(474), 26), (X(480), 32), (X(540), 32), (X(546), 28), (X(546), 0)], 32, Z(BV)), M['stl'])]
    p.append(tube(470, 482, 18, BV, M['blk'], 24)); p.append(ring(470, 476, 18, 24, BV, M['dk'], 24))
    sv = mat(plathe('sv', [(X(546), 0), (X(546), 34), (X(660), 34), (X(670), 28), (X(670), 0)], 32, Z(BV)), M['stl'])
    for k in range(3):
        for sg in (1, -1): cut(sv, gbox('sw', X(600 + 22 * k + 9), X(600 + 22 * k), sg * 16, sg * 40, Z(BV) - 22, Z(BV) + 22))
    p.append(sv); p.append(tube(546, 670, 20, BV, M['dk'], 24))
    for u0, u1 in ((540, 552), (664, 676), (488, 496)): p.append(ring(u0, u1, 26, 36.5, BV, M['dk'], 32))
    for u0 in (840, 920, 990): p.append(ring(u0, u0 + 8, 20, 30, 380, M['stl'], 28))
    for i, v in enumerate((318, 350, 410, 442)):                                             # capacitor tubes behind the drum
        p.append(tube(830, 1000, 11.0, v, M['stl'], 20)); p.append(ring(840, 852, 10.6, 12.4, v, M['dk'], 20))
    for k in range(6): p.append(ring(880 + 18 * k, 888 + 18 * k, 14, 28, 380, M['cop'] if k % 2 else M['dk'], 28))
    return J('Barrel', p)

def build_hoses():
    p = []
    for k, (a, b) in enumerate(((298, 300), (316, 320), (440, 448), (458, 466))):
        P = [(700, a), (790, a - 40), (900, 270 + k * 4), (980, 278 + k * 8), (1010, 300 + k * 10)] if k < 2 else [(700, a), (800, a + 30), (900, b + 12), (980, b - 30), (1010, b - 60)]
        p.append(line(P, (-1) ** k * 16, M['blu'] if k % 2 == 0 else M['grp'], 4.2))
    return J('Hoses', p)

def build_optic():
    O_ = sl([(830, 150), (850, 94), (990, 94), (1000, 150), (1000, 196), (830, 196)], 17.0, 3.0, M['dk'], 8)
    through(O_, [(860, 104), (940, 104), (948, 150), (860, 150)], ch=1.0, hw=40)
    return J('Optic', [O_, sl([(840, 184), (1000, 184), (1000, 200), (840, 200)], 12.0, 1.0, M['dk'], 2), sl(rrect(950, 150, 990, 176, 4), 18.4, 0.6, M['stl'], 2)])

def build_mag():
    m_ = sl([(816, 512), (972, 512), (972, 694), (962, 704), (826, 704), (816, 694)], 15.0, 2.0, M['dk'], 4)
    p = [m_]
    for s in (1, -1):
        p.append(sl(rrect(880, 620, 948, 650, 2), 0.8, 0.2, M['brs'], 1, s * 15.4))
        p.append(line([(820, 680), (968, 680)], s * 15.0, M['stl'], 0.5))
    return J('Magazine', snap2(p))
def build_trigger():
    return J('Trigger', [sl([(1010, 500), (1026, 500), (1034, 528), (1026, 556), (1016, 552), (1020, 528)], 3.0, 0.8, M['dk'], 3)])

def build_all():
    materials(); M['cop'] = wornH('pbx_cop', '#9a5a32', '#7a4426', metal=1.0, rough=0.38, wear='#d89060', edge=1.0, dirt=0.8, seed=73111); M['blu'] = wornH('pbx_blu', '#2e4a78', '#243c62', metal=0.2, rough=0.6, wear='#6a86b0', edge=0.8, seed=73110); brushed(M['stl']); O = {}
    for n, f in (('Prongs', build_prongs), ('Body', build_body), ('Housing', build_housing), ('Coil', build_coil), ('Barrel', build_core),
                 ('Hoses', build_hoses), ('Optic', build_optic), ('Magazine', build_mag), ('Trigger', build_trigger)):
        O[n] = f(); O[n].name = n
    O['VentU'] = vent('VentU', 262, 330, 0); O['VentU'].name = 'VentU'
    O['VentL'] = vent('VentL', 452, 516, 4); O['VentL'].name = 'VentL'
    O['Body'] = join('Body', [O['Body'], O.pop('Barrel')])
    gl = [mat(gbox('ol', X(940), X(864), -14, 14, Z(148), Z(106)), M['lens'])]
    O['Glow'] = join('Glow', gl)
    tri_report(O)
    return finish(O, 'PEB', {'Glow': 'Body'}, {'Coil': P3(755, 372), 'Magazine': P3(894, 552), 'Trigger': P3(1018, 500), 'VentU': P3(230, 268), 'VentL': P3(230, 452)})
