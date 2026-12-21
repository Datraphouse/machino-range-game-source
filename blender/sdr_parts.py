# SOULDRAINER parts (exec'd by build_sdr.py). 3/4 ref, so heights are levelled to a true side view; muzzle left.
# Violet faceted top rail; brass nose frame with triangular window + diagonal strut; low brass barrel; brass bracket + slotted fore-post with
# a glowing soul tube; layered violet side armour round a glowing medallion panel + lower soul filigree; leather side plate with lightning
# channel, slotted screws, keyholes and drip studs; stepped brass strap; soul-fire cylinder (windows cut into a round glowing core, so a spin
# stays correct); brass frame + round guard; hammer; leather grip with brass seal + butt cap; micro sight. Moving: Trigger, SpinCore, RecoilBolt.
exec(open(os.path.join(_d, 'rmp_parts.py'), encoding='utf8').read().split('def build_muzzle')[0].replace('BV = 325', 'BV = 372'))
exec(open(os.path.join(_d, 'engrave.py'), encoding='utf8').read())
def OL(name, st, m, cr=0.55): return mat(oloft(name, [(X(u), Z(vt), Z(vb), hw, ct, cb) for u, vt, vb, hw, ct, cb in st], crown=cr, sh=0.4), m)
def ell(cu, cv, a, b, n=36): return [(cu + a * math.cos(2 * math.pi * k / n), cv + b * math.sin(2 * math.pi * k / n)) for k in range(n)]
def loopl(pts, y, m, r=0.5): return line(list(pts) + [pts[0]], y, m, r)
def slab(n, pts, hw, ch, m, r=6, yc=0.0): return mat(bevel(cprism(n, cp(pts, r), hw, ch, yc), 0.4, 1), m)
def cr2(P, n=8):                                                   # smooth px curve through control points
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for k in range(n):
            t = k / n; out.append(tuple(0.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    return out + [P[-1]]
def curl(cu, cv, r, a0, d, turns=1.35, n=13):                      # volute that starts on its rim at angle a0 and winds in
    return [(cu + r * (1 - 0.8 * i / (turns * n)) * math.cos(a0 + d * 6.2832 * i / n), cv + r * (1 - 0.8 * i / (turns * n)) * math.sin(a0 + d * 6.2832 * i / n)) for i in range(int(turns * n) + 1)]
def tube(pts, y, m, r): return mat(tube_path('tb', [V3(u, v, y) for u, v in pts], r, m, 8), m)
BH = 25.0                                                          # body half-width
CV, CR = 248, 29.0                                                 # cylinder axis / radius

def build_muzzle():
    p = [mat(bevel(lat('Muzzle', [(62, 9.2), (58, 11.0), (58, 14.0), (66, 16.4), (98, 16.4), (104, 14.6), (112, 14.6), (112, 9.2)], 32), 0.3, 1), M['gld'])]
    p.append(mat(bevel(lat('mb', [(108, 0), (108, 13.2), (222, 13.2), (222, 15.0), (262, 15.0), (262, 0)], 32), 0.3, 1), M['gld']))
    p.append(mat(lat('mi', [(84, 0), (84, 9.6), (110, 9.6), (110, 0)], 24), M['drk']))
    for k in range(8):
        o = mat(bevel(gbox('fl', X(212), X(126), -3.4, 3.4, 12.2, 14.9), 0.9, 1), M['gld']); o.data.transform(Matrix.Translation((0, 0, Z(BV))) @ Matrix.Rotation(k * math.pi / 4 + 0.2, 4, 'X')); p.append(o)
    return J('Muzzle', p)

def filig(s):
    """soul-fire engraving: mirrored volutes either side of the medallion, then the winged lower filigree"""
    y = s * (BH + 1); g = M['vg']; out = []
    cu, cv = 462, 203
    for d in (1, -1):
        f = lambda P: [(cu + d * a, cv + b) for a, b in P]
        out.append(line(f([(38, -12), (58, -30), (84, -30), (100, -14), (128, -6), (150, -6)]), y, g, 0.5)); out.append(line(f([(38, 12), (58, 30), (84, 30), (100, 14), (128, 6), (150, 6)]), y, g, 0.5))
        out.append(line(f([(40, 0), (56, 0), (76, -16), (92, 0), (76, 16), (56, 0)]), y, g, 0.45)); out.append(line(f([(92, 0), (146, 0)]), y, g, 0.7))
        out.append(loopl(f(ell(158, 0, 9, 7, 12)), y, g, 0.45))
        for q in (1, -1):
            out.append(line(f(cr2([(88, q * 24), (120, q * 14), (150, q * 22), (176, q * 30)], 6) + [(a, q * b) for a, b in curl(178, 19, 11, 1.57, -1)]), y, g, 0.5))
            out.append(line(f(cr2([(112, q * 18), (122, q * 30), (140, q * 32)], 5)), y, g, 0.4))
    u0 = 468
    for d in (1, -1):
        f = lambda P: [(u0 + d * a, b) for a, b in P]
        out.append(line(f(cr2([(14, 352), (44, 350), (78, 318), (124, 308), (176, 316), (196, 326)], 7)), y, g, 0.5))        # wing spar
        out.append(line(f(cr2([(196, 326), (176, 328), (164, 342), (152, 330), (138, 340), (126, 326), (108, 330)], 6)), y, g, 0.45))  # scalloped trailing edge
        out.append(line(f(curl(62, 340, 17, -2.2, 1)), y, g, 0.5)); out.append(line(f(curl(112, 344, 12, -1.6, 1)), y, g, 0.45))
        out.append(line(f(cr2([(0, 312), (15, 316), (18, 332), (4, 344), (16, 362), (30, 374)], 6)), y, g, 0.6))
        out.append(line(f(cr2([(34, 356), (52, 368), (70, 362), (84, 376)], 5)), y, g, 0.45)); out.append(line(f([(40, 372), (48, 392)]), y, g, 0.4)); out.append(line(f([(66, 372), (62, 388)]), y, g, 0.4))
    return out

def build_body():
    body = slab('Receiver', [(186, 112), (800, 118), (842, 146), (836, 232), (818, 296), (764, 312), (742, 424), (300, 468)], BH, 8.0, M['lac'], 5)
    p = [body, OL('rail', [(158, 92, 138, 14.0, 5.0, 3.0), (176, 80, 140, 21.0, 9.0, 3.0), (700, 72, 138, 21.5, 9.5, 3.0), (1010, 68, 134, 21.5, 9.5, 3.0), (1112, 80, 130, 21.0, 8.0, 3.0), (1134, 90, 128, 18.0, 6.0, 3.0)], M['vio'])]
    p.append(mat(bevel(cprism('rt', cp([(600, 66), (968, 62), (978, 78), (600, 78)], 2), 9.0, 2.0), 0.3, 1), M['vi2']))
    p.append(mat(bevel(cprism('st', cp([(660, 124), (1126, 116), (1126, 140), (1058, 140), (1040, 146), (660, 150)], 2), 17.5, 2.0), 0.3, 1), M['gld']))      # brass top strap
    nose = slab('nf', [(66, 128), (104, 98), (180, 98), (258, 336), (104, 336), (76, 312)], 20.0, 7.5, M['gld'], 14)
    through(nose, [(152, 138), (206, 306), (136, 306), (136, 210)], ch=1.5, hw=60); p.append(nose)
    p.append(slab('di', [(160, 104), (196, 104), (310, 474), (268, 474)], BH + 3.0, 5.0, M['gld'], 5))                                                          # diagonal strut
    p.append(slab('strap', [(842, 142), (876, 142), (876, 236), (850, 316), (780, 324), (766, 428), (732, 428), (752, 302), (816, 290), (828, 226)], BH + 2.6, 4.0, M['gld'], 3))
    for s in (1, -1):
        y = s * BH
        p.append(PL([(120, 128), (150, 124), (130, 190), (124, 310), (98, 300), (92, 140)], s, 20.0, M['brd'], 0.8, 0.3))
        for pts in ([(238, 122), (318, 120), (332, 164), (252, 166)], [(324, 120), (566, 115), (576, 160), (338, 164)], [(572, 115), (648, 113), (660, 160), (582, 160)],
                    [(258, 246), (348, 244), (350, 288), (270, 290)], [(354, 244), (578, 239), (580, 284), (356, 288)], [(584, 239), (662, 237), (664, 282), (586, 284)]):
            p.append(PL(pts, s, BH, M['vi2'], 4.6, 1.8))
        for u, v in ((272, 146), (630, 136), (292, 268), (640, 260)): p.append(PL(rrect(u - 10, v - 8, u + 10, v + 8, 2), s, BH + 4.2, M['drk'], 0.9, 0.2))
        p.append(PL([(254, 168), (664, 161), (664, 237), (262, 244)], s, BH, M['lac'], 1.6, 0.5))
        p.append(PL(circ(462, 203, 41, 32), s, BH + 1.4, M['drk'], 1.4, 0.5))
        GP.extend(filig(s)); yy = s * (BH + 3)
        GP.append(loopl(circ(462, 203, 37, 32), yy, M['vg'], 0.8)); GP.append(loopl(circ(462, 203, 25, 24), yy, M['vg'], 0.35)); GP.append(blob('co', 462, 203, s * (BH + 2.6), 2.8, 1.8, 2.8, M['tp'], 12))
        for k in range(6):
            a = k * math.pi / 3 + 0.5; GP.append(rune(462 + 31 * math.cos(a), 203 + 31 * math.sin(a), yy, 70 + k, 5))
        p.append(PL([(676, 156), (826, 150), (818, 288), (752, 300), (736, 416), (706, 420), (672, 250)], s, BH, M['vio'], 1.6, 0.6))
        p.append(PL(rrect(698, 186, 806, 214, 13), s, BH + 1.4, M['vi2'], 1.6, 0.6)); p.append(PL(rrect(706, 192, 798, 208, 7), s, BH + 2.8, M['drk'], 0.7, 0.2))
        p += dscrews([(232, 176)], s, BH, 2.2, M['gld'], 1.8); p += dscrews([(1090, 108), (1110, 108)], s, 21.0, 2.2, M['gld'], 1.2)
    p = snap2(p); t = _tree([o for o in p if o.data.materials[0] not in (M['vg'], M['tp'])]); g0 = list(GP); GP.clear()
    for o in g0: GP.extend(conform(o, t) if 'eng' in o else [o])
    return J('Receiver', p)

def build_fore():                                                  # brass bracket + slotted post with soul tube
    br = slab('Fore', [(122, 522), (236, 412), (300, 462), (384, 466), (352, 548), (318, 580), (226, 566), (152, 562)], 18.0, 4.5, M['gld'], 8)
    post = slab('post', [(226, 540), (322, 540), (314, 716), (300, 740), (260, 742), (234, 712)], 12.5, 3.5, M['gld'], 8)
    through(post, rrect(254, 556, 292, 716, 16), ch=1.2, hw=40); p = [br, post]
    GP.append(tube([(272, 556), (274, 640), (278, 694), (266, 706)], 0.0, M['vg'], 3.2)); GP.append(tube([(268, 552), (269, 600), (271, 660)], 0.0, M['tp'], 3.6) if False else blob('jt', 266, 704, 0, 3.4, 3.4, 3.4, M['vg'], 10))
    p.append(slab('toe', [(112, 500), (160, 455), (186, 470), (150, 540), (126, 530)], 14.0, 4.0, M['gld'], 6))
    for s in (1, -1):
        for P_, w in (([(166, 502), (206, 452), (222, 436), (256, 430)], 2.0), ([(190, 540), (222, 534), (246, 500), (268, 488), (366, 480)], 2.2), ([(252, 532), (276, 506), (300, 500), (350, 494)], 1.2)):
            q = cr2(P_, 4); p.append(line(q, s * 18.0, M['brd'], w + 0.9)); GP.append(line(q, s * 18.5, M['vg'], w))
        p.append(PL(circ(304, 528, 14, 20), s, 18.0, M['brd'], 1.2, 0.4)); GP.append(blob('ey', 304, 528, s * 18.8, 2.9, 1.6, 2.9, M['vg'], 12))
        p.append(PL([(214, 472), (238, 452), (262, 462), (246, 486), (228, 500), (206, 508)], s, 18.0, M['brd'], 0.8, 0.3)); p += dscrews([(157, 528)], s, 18.0, 4.0, M['stl'], 2.0)
        p.append(PL(circ(194, 518, 6, 12), s, 18.0, M['gld'], 1.2, 0.4))
    return J('Fore', snap2(p))

def build_plate():                                                 # leather saddle plate wrapped under the fore-body
    sp = [(384, 412), (412, 388), (560, 344), (602, 334), (636, 348), (650, 384), (648, 478), (632, 514), (604, 524), (352, 566), (334, 560), (364, 500)]
    ch = [(352, 556), (372, 524), (398, 508), (462, 496), (484, 478), (492, 452), (486, 432), (494, 410), (496, 384), (520, 374), (588, 350), (612, 352), (630, 372), (633, 392)]
    core = slab('SidePlate', [(400, 420), (640, 400), (640, 500), (604, 518), (360, 558), (372, 500)], 24.0, 5.0, M['lea'], 8); p = [core]
    for s in (1, -1):
        pl = slab('sp', sp, 3.6, 1.6, M['lea'], 12, s * (BH + 3.6))
        for u, v in ((462, 468), (592, 452)): through(pl, circ(u, v, 9, 14) , ch=0.2, hw=60); p.append(PL(rrect(u - 5, v - 24, u + 5, v - 4, 4), s, BH + 7.0, M['drk'], 0.5, 0.1))
        p.append(pl); y = s * (BH + 7.2)
        p.append(line(ch, y, M['drk'], 2.7)); GP.append(line(ch, y, M['vg'], 1.7)); GP.append(line(ch[3:11], s * (BH + 8.6), M['tp'], 0.6))
        for o in (11, -11):                                        # thin brass borders following the channel
            q = []
            for i, (u, v) in enumerate(ch):
                a, b = ch[max(i - 1, 0)], ch[min(i + 1, len(ch) - 1)]; L = math.hypot(b[0] - a[0], b[1] - a[1]); q.append((u - (b[1] - a[1]) / L * o, v + (b[0] - a[0]) / L * o))
            p.append(line(q, y, M['gld'], 0.35))
        p += dscrews([(458, 416), (594, 398)], s, BH + 7.0, 6.0, M['gld'], 2.2)
        for i in range(4):                                         # drip studs
            u = 396 + i * 60; v = 553 - i * 10
            for (du, yy, r, L) in ((0, s * 15.0, 4.6, 40), (-24, s * 6.0, 3.6, 28)):
                o = mat(bevel(cyl('ds', (X(u + du), yy), 1.0, Z(v + L), Z(v - 12), 'Z', 12), 0.05, 1), M['brd'])
                for w in o.data.vertices:
                    t = (w.co.z - Z(v + L)) / (Z(v - 12) - Z(v + L)); k = r * (0.62 + 0.38 * t); w.co.x = X(u + du) + (w.co.x - X(u + du)) * k; w.co.y = yy + (w.co.y - yy) * k
                p.append(o)
            GP.append(tube([(u, v + 8), (u + 1, v + 36)], s * 18.4, M['vg'], 0.8))
    return J('SidePlate', snap2(p))

def rotd(o, a):                                                    # copy of a conformed object turned about the cylinder axis
    c = o.copy(); c.data = o.data.copy(); bpy.context.scene.collection.objects.link(c)
    c.data.transform(Matrix.Translation((0, 0, Z(CV))) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, 0, -Z(CV)))); return c
def build_spin():
    cy_ = mat(bevel(plathe('SpinCore', [(X(u), r) for u, r in ((872, 0), (872, 25.0), (884, CR), (1094, CR), (1112, 26.0), (1112, 0))], 36, Z(CV)), 0.4, 1), M['gld'])
    bore = mat(plathe('bc', [(X(882), 0), (X(882), 22.8), (X(1078), 22.8), (X(1078), 0)], 24, Z(CV)), M['drk']); cut(cy_, bore)
    cs = []
    for k in range(6):                                             # flats with long windows, chamber mouths between them on the front face
        a = k * math.pi / 3
        w = _flat_prism('w', PP(rrect(908, CV - 33, 1046, CV + 33, 32)), 'Y', 18.0, 40.0); w.data.transform(Matrix.Translation((0, 0, Z(CV))) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, 0, -Z(CV)))); cs.append(w)
        cs.append(plathe('ch', [(X(860), 0), (X(860), 6.6), (X(890), 6.6), (X(890), 0)], 18, Z(CV) + 15.5 * math.sin(a), 15.5 * math.cos(a)))
    cut(cy_, *cs); p = [cy_]
    GP.append(mat(plathe('fire', [(X(884), 0), (X(884), 21.6), (X(1076), 21.6), (X(1076), 0)], 36, Z(CV)), M['cy']))
    random.seed(31)
    for k in range(6):                                             # wisps of soul fire lying on the round core
        for j in range(7):
            a = k * math.pi / 3 + random.uniform(-0.42, 0.42); u = random.uniform(912, 975); pts = []
            for i in range(9): pts.append(Vector((X(u + i * random.uniform(6, 9)), 21.7 * math.cos(a), Z(CV) + 21.7 * math.sin(a)))); a += random.uniform(-0.13, 0.13)
            GP.append(mat(tube_path('ws', pts, random.uniform(0.5, 1.5), M['tp' if j % 4 == 0 else 'vg'], 5), M['tp' if j % 4 == 0 else 'vg']))
        a = k * math.pi / 3
        for q in range(3): GP.append(blob('cf', 884, CV, 0, 1.0, 2.6 - q * 0.6, 2.2, M['tp' if q == 2 else 'vg'], 8)); GP[-1].data.transform(Matrix.Translation((0, 15.5 * math.cos(a) + q * 1.5 - 1.5, 15.5 * math.sin(a) + (q % 2) * 2.4 - 1)))
    dec = []; y = CR; m = M['brd']                                  # one 60-degree sector of engraving, conformed, then copied round
    dec.append(loopl(rrect(902, CV - 39, 1052, CV + 39, 37), y, m, 0.55))
    for q in (1, -1):
        f = lambda P: [(a, CV + q * b) for a, b in P]
        dec.append(line(f(cr2([(1104, 4), (1088, 20), (1064, 40), (1030, 46), (990, 47), (940, 46), (905, 49)], 6)), y, m, 0.5))
        dec.append(line(f(curl(1080, 16, 12, 0.6, 1)), y, m, 0.5)); dec.append(line(f(curl(1074, 38, 10, -0.8, -1)), y, m, 0.45)); dec.append(line(f(curl(1096, 36, 8, 2.0, 1)), y, m, 0.45))
    for u, v in ((892, CV - 34), (892, CV + 34)): dec.append(PL(rrect(u - 5, v - 10, u + 5, v + 10, 2), 1, CR - 1, M['drk'], 1.0, 0.2))
    t = _tree([cy_]); lay = []
    for o in dec: lay += conform(o, t) if 'eng' in o else _snap_old([cy_, o])[1:]
    bpy.context.view_layer.update()
    for o in lay:
        o.data.transform(o.matrix_world); o.matrix_world = Matrix.Identity(4); p.append(o)
        for k in range(1, 6): p.append(rotd(o, k * math.pi / 3))
    return join('SpinCore', p)

def build_frame():
    f = slab('Frame', [(782, 396), (868, 388), (1086, 362), (1112, 334), (1150, 318), (1196, 254), (1236, 222), (1252, 238), (1232, 306), (1186, 362), (1128, 410), (1104, 440), (880, 436), (800, 424)], 15.5, 2.0, M['gld'], 6); p = [f]
    g = slab('tg', [(872, 400), (1116, 396), (1112, 460), (1090, 506), (1046, 534), (990, 538), (934, 526), (890, 504), (878, 440)], 8.5, 3.0, M['gld'], 10); through(g, ell(1000, 458, 84, 58, 32), ch=1.2, hw=30); p.append(g)
    cutter = _flat_prism('c', PP(ell(1000, 458, 84, 58, 32)), 'Y', -40, 40); cut(f, cutter)
    p.append(slab('rr', [(1108, 124), (1136, 124), (1146, 168), (1184, 182), (1216, 186), (1238, 226), (1200, 296), (1156, 336), (1112, 342)], 20.5, 5.0, M['vio'], 5))
    p.append(mat(bevel(plathe('rs', [(X(1114), 0), (X(1114), 26.5), (X(1124), 27.5), (X(1140), 24.0), (X(1140), 0)], 32, Z(CV)), 0.4, 1), M['lac']))
    p.append(slab('yk', [(780, 330), (868, 318), (876, 392), (800, 404), (778, 392)], 17.0, 4.0, M['gld'], 5)); p.append(mat(bevel(plathe('cr', [(X(834), 0), (X(834), 19.0), (X(866), 19.0), (X(866), 0)], 24, Z(CV)), 0.4, 1), M['gld']))
    p.append(mat(bevel(plathe('cx', [(X(800), 0), (X(800), 7.0), (X(1130), 7.0), (X(1130), 0)], 16, Z(CV)), 0.3, 1), M['stl']))
    for s in (1, -1):
        p.append(PL(circ(1182, 230, 17, 24), s, 20.5, M['gld'], 1.6, 0.6)); yy = s * 22.4
        p.append(loopl(circ(1182, 230, 12, 18), yy, M['brd'], 0.4)); p.append(line([(1167, 230), (1197, 230)], yy, M['brd'], 0.5)); p.append(line([(1182, 215), (1182, 245)], yy, M['brd'], 0.5))
        p.append(PL(rrect(1126, 300, 1152, 320, 4), s, 20.5, M['drk'], 2.0, 0.6))
        for k in range(4): p.append(line([(1129 + k * 6, 303), (1129 + k * 6, 317)], s * 22.6, M['stl'], 0.4))
        p += dscrews([(1204, 280)], s, 15.5, 2.0, M['gld'], 1.0); p.append(line([(884, 412), (1060, 396)], s * 15.5, M['brd'], 0.5)); p.append(PL(circ(856, 384, 8, 14), s, 17.0, M['drk'], 0.8, 0.2))
        p.append(slab('cl', [(786, 342), (832, 336), (832, 382), (786, 388)], 2.4, 0.9, M['drk'], 3, s * 18.2))
    return J('Frame', snap2(p))

GS = [((1226, 238), (1251, 242), 11.5), ((1206, 300), (1254, 290), 14.5), ((1166, 362), (1272, 350), 18.0), ((1128, 406), (1304, 410), 20.0), ((1113, 458), (1319, 466), 20.0), ((1124, 500), (1324, 520), 20.5),
      ((1139, 545), (1323, 572), 21.0), ((1144, 600), (1321, 612), 21.0), ((1148, 655), (1318, 628), 20.0), ((1162, 684), (1304, 648), 19.0)]
def build_grip():                                                  # moulded leather: one continuous skin through finger-swelled oval sections
    n = 22; ev = []
    for i in range(len(GS) - 1):
        a, b, c, d = GS[max(i - 1, 0)], GS[i], GS[i + 1], GS[min(i + 2, len(GS) - 1)]; F = lambda s: list(s[0]) + list(s[1]) + [s[2]]; a, b, c, d = F(a), F(b), F(c), F(d)
        for k in range(4):
            t = k / 4; ev.append([0.5 * (2 * b[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * t * t + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * t ** 3) for q in range(5)])
    ev.append(list(GS[-1][0]) + list(GS[-1][1]) + [GS[-1][2]]); bm = bmesh.new(); R = []
    for fu, fv, bu, bv, w in ev:
        rg = []
        for k in range(n):
            a = 2 * math.pi * k / n; c_, s_ = math.cos(a), math.sin(a); e = 0.82; c1 = math.copysign(abs(c_) ** e, c_); s1 = math.copysign(abs(s_) ** e, s_); w1 = w * (1 - 0.10 * max(0, -c1))
            m0, m1 = (fu + bu) / 2, (fv + bv) / 2; rg.append(bm.verts.new((X(m0 + (bu - fu) / 2 * c1), w1 * s1, Z(m1 + (bv - fv) / 2 * c1))))
        R.append(rg)
    for A, B in zip(R, R[1:]):
        for k in range(n): bm.faces.new((A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]))
    bm.faces.new(R[0]); bm.faces.new(R[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); g = mat(mk('Grip', bm), M['lea'])
    for f in g.data.polygons: f.use_smooth = len(f.vertices) == 4
    p = [g]
    p.append(slab('bc', [(1142, 668), (1176, 684), (1290, 648), (1318, 614), (1328, 580), (1330, 640), (1292, 674), (1178, 718), (1142, 700)], 20.5, 1.8, M['gld'], 3))
    for s in (1, -1):
        p.append(PL(ell(1250, 498, 21, 28), s, 18.6, M['gld'], 2.6, 0.7)); yy = s * 21.4; p.append(loopl(ell(1250, 498, 15, 21, 24), yy, M['brd'], 0.4)); p.append(loopl(ell(1250, 498, 8, 11, 16), yy, M['brd'], 0.4))
        for a, b in (((1250, 474), (1250, 522)), ((1232, 498), (1268, 498)), ((1238, 482), (1262, 514)), ((1262, 482), (1238, 514))): p.append(line([a, b], yy, M['brd'], 0.4))
        p.append(line(cr2([(1216, 320), (1180, 372), (1146, 420), (1140, 470)], 6), s * 18.0, M['drk'], 0.5))
    return J('Grip', snap2(p))

def build_optic():
    p = [slab('Optic', [(1024, 58), (1116, 58), (1120, 80), (1020, 80)], 12.5, 2.5, M['drk'], 2)]
    for s in (1, -1): p.append(slab('ow', [(1030, 62), (1030, 16), (1040, 8), (1084, 8), (1096, 18), (1116, 62)], 1.6, 0.7, M['blk'], 4, s * 11.6)); p.append(PL(rrect(1076, 48, 1100, 58, 2), s, 13.0, M['vi2'], 0.8, 0.3))
    p.append(slab('ot', [(1030, 18), (1040, 6), (1084, 6), (1090, 16)], 12.6, 2.0, M['blk'], 2))
    GP.append(mat(gbox('oe', X(1040), X(1036), -10.0, 10.0, Z(59), Z(56.5)), M['vg']))
    return J('Optic', snap2(p))

def build_all():
    materials(); O = {}
    for n, f in (('Receiver', build_body), ('Muzzle', build_muzzle), ('Fore', build_fore), ('SidePlate', build_plate), ('Frame', build_frame), ('SpinCore', build_spin), ('Grip', build_grip), ('Optic', build_optic)): O[n] = f()
    O['Trigger'] = slab('Trigger', [(1014, 396), (1054, 396), (1058, 440), (1048, 484), (1026, 508), (1010, 504), (1030, 466), (1030, 430)], 4.0, 1.2, M['gld'], 3)
    hm = slab('RecoilBolt', [(1132, 106), (1148, 88), (1172, 82), (1187, 96), (1184, 116), (1166, 146), (1170, 168), (1198, 174), (1212, 196), (1176, 204), (1142, 188), (1136, 140)], 6.5, 1.6, M['gld'], 4)
    through(hm, circ(1170, 101, 8, 14), ch=0.4, hw=20); O['RecoilBolt'] = hm
    conform_glow(O)
    O['OpticLens'] = mat(gbox('OpticLens', X(1048), X(1046), -10.2, 10.2, Z(58), Z(17)), M['lens'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    tri_report(O)
    return finish(O, 'Rifle', {n: 'Receiver' for n in O if n != 'Receiver'}, {'Trigger': P3(1034, 400), 'RecoilBolt': P3(1172, 180), 'SpinCore': P3(992, CV)})
