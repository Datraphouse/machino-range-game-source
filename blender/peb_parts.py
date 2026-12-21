# P.E.B. rebuilt shells (lofted volumes traced from refs/weapons2/peb.jpg px space). exec'd by build_peb.py
def build_prongs():
    # upper prong: lofted beam, slanted dark front cap, open vent bay under it, thin lower rail
    u = plof('Prongs', [(40, 172), (560, 188)], [(40, 262), (560, 268)], [(40, 20), (560, 23)], 40, 565)
    cut(u, *[prism('c', stadium(X(300 + 70 * i), Z(214), 46, 10), 'Y', 15, 40) for i in range(3)],
        *[prism('c', stadium(X(300 + 70 * i), Z(214), 46, 10), 'Y', -40, -15) for i in range(3)])
    parts = [mat(bevel(u, 1.2, 3), M['olive'])]
    rail = plof('urail', [(140, 328), (548, 328)], [(140, 346), (548, 342)], 16, 140, 548, 12, 24, 0.4)
    parts.append(mat(bevel(rail, 0.8, 2), M['olive2']))
    for (x0, x1) in ((232, 238), (539, 545)):
        parts.append(mat(bevel(box('post', X(x1), X(x0), -17, 17, Z(330), Z(262)), 0.8, 2), M['dark']))
    win = PP([(60, 200), (96, 198), (150, 320), (120, 322)])
    capU = prism('capU', smooth(PP([(32, 170), (110, 170), (190, 348), (150, 352), (96, 300), (32, 206)]), 1), 'Y', -25, 25)
    cut(capU, prism('c', smooth(win, 1), 'Y', 18, 40), prism('c', smooth(win, 1), 'Y', -40, -18))
    parts.append(mat(bevel(capU, 1.4, 3), M['dark']))
    # lower prong + lower receiver: one continuous lofted beam that rises under the core and meets the stock
    l = plof('lw', [(150, 520), (560, 518), (610, 482), (1040, 470)], [(40, 634), (560, 598), (820, 562), (1040, 520)],
             [(40, 20), (560, 23), (1040, 24)], 40, 1040, 40)
    slab_cut(l, [(0, 400), (140, 400), (40, 640), (0, 640)])
    cut(l, *[prism('c', stadium(X(300 + 70 * i), Z(570), 46, 10), 'Y', 15, 40) for i in range(3)],
        *[prism('c', stadium(X(300 + 70 * i), Z(570), 46, 10), 'Y', -40, -15) for i in range(3)])
    parts.append(mat(bevel(l, 1.2, 3), M['olive']))
    win2 = PP([(150, 470), (210, 470), (210, 505), (110, 580), (80, 590)])
    capL = prism('capL', smooth(PP([(150, 446), (232, 446), (232, 520), (120, 600), (44, 636), (40, 600)]), 1), 'Y', -25, 25)
    cut(capL, prism('c', smooth(win2, 1), 'Y', 18, 40), prism('c', smooth(win2, 1), 'Y', -40, -18))
    parts.append(mat(bevel(capL, 1.4, 3), M['dark']))
    for sgn in (1, -1):
        for (pts, zc) in (([(250, 182), (548, 190), (548, 254), (250, 254)], 214), ([(250, 548), (548, 545), (548, 596), (250, 612)], 570)):
            sp = prism('sp', smooth(PP(pts), 1), 'Y', *yy(sgn, 20.5, 23.6))
            cut(sp, *[prism('c', stadium(X(300 + 70 * i), Z(zc), 46, 10), 'Y', -40, 40) for i in range(3)])
            parts.append(mat(bevel(sp, 0.8, 2), M['olive2']))
        parts.append(mat(bevel(prism('lp', smooth(PP([(600, 500), (1020, 488), (1020, 512), (820, 550), (600, 584)]), 1), 'Y', *yy(sgn, 22.0, 25.0)), 0.8, 2), M['olive2']))
        for c in ((548, 240), (548, 528), (140, 230), (215, 600), (1010, 500)):
            parts.append(screw('pin', P(*c), 2.4, *yy(sgn, 23.2, 25.2), M['dark']))
    return join('Prongs', parts)

def build_body():
    b = plof('Body', [(552, 190), (1000, 204), (1018, 214), (1036, 240)], [(552, 282), (1036, 284)], [(552, 23), (1036, 25)], 552, 1036)
    parts = [mat(bevel(b, 1.2, 3), M['olive'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('pl', smooth(PP([(600, 212), (860, 212), (860, 272), (600, 276)]), 1), 'Y', *yy(sgn, 22.5, 26.0)), 0.8, 2), M['olive2']))
        parts.append(mat(bevel(prism('pl2', smooth(PP([(900, 214), (1010, 216), (1028, 244), (1028, 272), (900, 274)]), 1), 'Y', *yy(sgn, 22.5, 26.0)), 0.8, 2), M['olive2']))
        parts.append(mat(bevel(box('seam', X(566), X(556), *yy(sgn, 22.0, 26.4), Z(282), Z(190)), 0.5, 2), M['dark']))
        for c in ((585, 200), (585, 270), (1020, 262), (940, 272)):
            parts.append(screw('pin', P(*c), 2.2, *yy(sgn, 25.4, 27.0), M['dark']))
    rx0, rx1 = X(1000), X(600); rz = Z(190)
    rail = box('rail', rx0, rx1, -11, 11, rz - 2, rz + 7)
    cut(rail, *[box('c', rx0 + 4 + 9 * i, rx0 + 8 + 9 * i, -13, 13, rz + 3, rz + 9) for i in range(int((rx1 - rx0 - 8) / 9))])
    parts.append(mat(bevel(rail, 0.4, 1), M['dark']))
    return join('Body', parts)

def build_housing():
    # rear stock: lofted block with a raised rounded hump at the back and a side window onto the capacitor stack
    h = plof('Housing', [(1030, 278), (1180, 266), (1220, 244), (1260, 232), (1320, 234), (1345, 250)],
             [(1030, 432), (1300, 440), (1345, 420)], [(1030, 24), (1200, 26), (1345, 27)], 1030, 1345, 32)
    win = smooth(PP([(1060, 300), (1170, 296), (1176, 400), (1060, 404)]), 1)
    cut(h, prism('c', win, 'Y', 14, 40), prism('c', win, 'Y', -40, -14))
    cut(h, *[box('c', X(1338), X(1280), -40, 40, Z(366 + 9 * i), Z(362 + 9 * i)) for i in range(4)])
    parts = [mat(bevel(h, 1.4, 3), M['olive'])]
    parts.append(mat(lathe('tc', [(X(1215), 0), (X(1215), 11), (X(1100), 11), (X(1092), 8), (X(1092), 0)], 28, (0, Z(262))), M['steel']))
    parts.append(mat(bevel(box('tcb', X(1200), X(1110), -9, 9, Z(278), Z(266)), 0.8, 2), M['gun']))
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('hp', smooth(PP([(1196, 300), (1300, 290), (1330, 300), (1330, 420), (1196, 424)]), 1), 'Y', *yy(sgn, 25.5, 29.0)), 0.8, 2), M['olive2']))
        for c in ((1205, 305), (1320, 305), (1205, 414), (1320, 414)):
            parts.append(screw('hs', P(*c), 2.4, *yy(sgn, 28.4, 30.2), M['dark']))
    for k in range(5):
        parts.append(mat(lathe('ic', [(X(1170), 0), (X(1170), 8), (X(1066), 8), (X(1066), 0)], 18, (-6 + 12 * (k % 2), Z(312 + 20 * k))), M['copper' if k % 2 else 'steel']))
    return join('Housing', parts)

def strut_parts():
    S0 = P3(1120, 612); S1 = P3(1300, 436); ds = S1 - S0
    st2 = loft('strut', [(ds.length * i / 12, 13, -13, 11) for i in range(13)], 24, 0.4)
    ang = atan2(ds.z, ds.x)
    for v in st2.data.vertices:
        t, s_ = v.co.x, v.co.z
        v.co.x = S0.x + t * cos(ang) - s_ * sin(ang); v.co.z = S0.z + t * sin(ang) + s_ * cos(ang)
    return [mat(st2, M['olive']),
            mat(bevel(prism('heel', smooth(PP([(1080, 600), (1150, 596), (1150, 640), (1086, 642)]), 2), 'Y', -16, 16), 2.0, 3), M['olive'])]

# ================= reference-style detail pass (layers, rims, collars, pins, internals) =================
def _tube(name, px0, px1, py, r, m, y=0.0, n=20):
    t = lathe(name, [(X(px0), 0), (X(px0), r), (X(px1), r), (X(px1), 0)], n, (y, Z(py)))
    return mat(t, m)

_bp0, _bb0, _bh0 = build_prongs, build_body, build_housing

def build_prongs():
    o = _bp0(); ex = []
    ex.append(mat(bevel(plof('spine', [(60, 165), (548, 181)], [(60, 177), (548, 192)], 11, 60, 548, 16, 24, 0.5), 0.6, 2), M['olive2']))
    ex.append(mat(bevel(plof('lspine', [(200, 603), (560, 594), (820, 558), (1000, 522)], [(200, 614), (560, 606), (820, 570), (1000, 534)], 16, 200, 1000, 24, 24, 0.45), 0.6, 2), M['dark']))
    ex.append(mat(bevel(box('collar', X(570), X(545), -26.5, 26.5, Z(294), Z(178)), 1.0, 2), M['dark']))
    ex.append(mat(bevel(box('collarL', X(570), X(545), -26.5, 26.5, Z(600), Z(512)), 1.0, 2), M['dark']))
    # mechanism behind the perforated bays: guide rod + spring pack + cross bolts
    for (py, a, b) in ((296, 238, 540), (480, 238, 552)):
        ex.append(_tube('rod', a, b, py, 5.0, M['steel']))
        for k in range(14):
            px = a + 12 + k * (b - a - 24) / 13
            ex.append(_tube('spr', px - 3, px + 3, py, 7.0, M['gun']))
    for sgn in (1, -1):
        ex.append(kplate([(410, 196), (540, 198), (540, 244), (410, 244)], sgn, 23.1, 1.8, M['olive'], ch=3, rim=2.2))
        ex.append(kplate([(256, 560), (400, 556), (400, 596), (256, 606)], sgn, 23.1, 1.8, M['olive'], ch=3, rim=2.2))
        ex.append(kslot((300, 250), 44, 7, sgn, 21.0, 2.2, M['dark']))
        for c in ((270, 250), (400, 252), (530, 254), (270, 610), (420, 600), (700, 560), (900, 540)):
            ex.append(kpin(c, sgn, 22.5, 2.3, M['steel']))
        for c in ((557, 192), (557, 280), (557, 524), (557, 588)):
            ex.append(kpin(c, sgn, 26.5, 3.0, M['steel']))
        ex.append(kplate([(640, 506), (820, 498), (820, 526), (640, 546)], sgn, 25.0, 1.6, M['olive2'], ch=3, rim=2.0))
        ex.append(kplate([(840, 494), (1000, 488), (1000, 500), (840, 520)], sgn, 25.0, 1.2, M['dark'], ch=2))
        ex.append(kslot((730, 522), 46, 8, sgn, 26.6, 1.4, M['dark']))
    return join('Prongs', [o] + ex)

def build_body():
    o = _bb0(); ex = []
    ex.append(mat(bevel(plof('blip', [(560, 280), (1032, 280)], [(560, 293), (1032, 293)], 21, 560, 1032, 8, 24, 0.4), 0.6, 2), M['dark']))
    ex.append(_tube('gas', 600, 1000, 300, 6.0, M['steel'], 0.0))
    for sgn in (1, -1):
        ex.append(kplate([(622, 222), (840, 222), (840, 262), (622, 266)], sgn, 26.0, 1.6, M['olive'], ch=3, rim=2.5))
        ex.append(kplate([(1000, 214), (1030, 238), (1030, 278), (1000, 278)], sgn, 26.0, 1.4, M['dark'], ch=0))
        ex.append(kplate([(870, 200), (890, 200), (890, 282), (870, 282)], sgn, 25.0, 1.2, M['dark'], ch=0))
        for px in range(620, 1000, 76):
            ex.append(kpin((px, 276), sgn, 25.2, 1.8, M['steel']))
        ex.append(kslot((950, 246), 60, 9, sgn, 26.0, 1.6, M['dark']))
    return join('Body', [o] + ex)

def build_housing():
    o = _bh0(); ex = []
    pad = _flat_prism('pad', chamfer_poly(PP([(1336, 236), (1356, 240), (1358, 440), (1336, 444)]), 3), 'Y', -29, 29)
    cut(pad, *[box('c', X(1362), X(1350), -32, 32, Z(258 + 18 * i), Z(254 + 18 * i)) for i in range(10)])
    ex.append(mat(bevel(pad, 1.2, 2), M['rubber']))
    ex.append(_tube('tcr', 1120, 1128, 262, 12.5, M['dark'])); ex.append(_tube('tcr', 1180, 1188, 262, 12.5, M['dark']))
    for sgn in (1, -1):
        ex.append(kplate([(1210, 312), (1318, 306), (1318, 352), (1210, 356)], sgn, 28.1, 1.6, M['olive'], ch=3, rim=2.0))
        ex.append(kslot((1262, 392), 60, 9, sgn, 28.1, 1.4, M['dark']))
        ex.append(kplate([(1040, 284), (1186, 280), (1190, 294), (1040, 298)], sgn, 26.5, 1.6, M['dark'], ch=0))
        ex.append(kplate([(1040, 406), (1186, 404), (1190, 418), (1040, 420)], sgn, 26.5, 1.6, M['dark'], ch=0))
        for c in ((1050, 290), (1180, 288), (1050, 412), (1180, 410)):
            ex.append(kpin(c, sgn, 28.0, 2.2, M['steel']))
    return join('Housing', [o] + ex)

_be0, _bg0, _bm0, _bho0 = build_emitter, build_grip, build_magazine, build_hoses

def _radial(ob, a, r0):
    for v in ob.data.vertices:
        y, z = v.co.y, v.co.z + r0
        v.co.y = z * cos(a) - y * sin(a); v.co.z = z * sin(a) + y * cos(a)
    return ob

def build_emitter():
    o = _be0()
    # separate vented outer sleeve (oval slots 3 x 8 around, ref) over a dark inner tube
    sl = lathe('sleeve', [(X(606), 0), (X(606), 44), (X(482), 44), (X(482), 0)], 48)
    ex = [o, mat(sl, M['steel'])]
    for k in range(8):
        for px in (512, 548, 584):
            rim = _flat_prism('vr', stadium(X(px), 0, 24, 11), 'Z', 43.0, 45.4)
            cut(rim, _flat_prism('c', stadium(X(px), 0, 19, 6.5), 'Z', 42, 47))
            ex.append(mat(bevel(_radial(rim, k * pi / 4 + pi / 8, 0), 0.3, 1), M['gun']))
            ex.append(mat(_radial(_flat_prism('vh', stadium(X(px), 0, 19.5, 7), 'Z', 43.0, 43.9), k * pi / 4 + pi / 8, 0), M['dark']))
    # domed rear cap, extra flange rings, coil window frame, front crown ring
    ex.append(mat(lathe('dome', [(X(860), 0), (X(860), 46), (X(872), 44), (X(884), 36), (X(892), 22), (X(896), 0)], 40), M['steel']))
    for px in (660, 700, 740, 780):
        ex.append(mat(lathe('rib', [(X(px) - 2, 0), (X(px) - 2, 57.5), (X(px) + 2, 57.5), (X(px) + 2, 0)], 48), M['gun']))
    ex.append(mat(lathe('crown', [(X(478), 0), (X(478), 42), (X(470), 42), (X(466), 36), (X(466), 24), (X(474), 22), (X(474), 0)], 40), M['gun']))
    for k in range(4):                                        # longitudinal straps between flanges
        s = bevel(box('strap', X(826), X(648), -4, 4, -1.5, 1.5), 0.5, 1)
        ex.append(mat(_radial(s, k * pi / 2 + pi / 4, 57.5), M['dark']))
    return join('Emitter', ex)

def build_hoses():
    o = _bho0(); y = HW - 2
    ex = [o, hose('h5', [(X(830), 0, Z(318)), (X(880), 8, Z(296)), (X(960), 10, Z(300)), (X(1030), 0, Z(322))], 7.5, M['hose']),
          hose('h6', [(X(830), -10, Z(456)), (X(900), -14, Z(470)), (X(1000), -8, Z(462)), (X(1036), 0, Z(440))], 7.5, M['hoseb'])]
    for (px, py) in ((830, 318), (1030, 322), (830, 456), (1036, 440)):
        ex.append(mat(lathe('fer', [(X(px) - 7, 0), (X(px) - 7, 9.5), (X(px) + 7, 9.5), (X(px) + 7, 0)], 16, (0, Z(py))), M['steel']))
    return join('Hoses', ex)

def build_grip():
    o = _bg0(); ex = [o]
    ex.append(mat(bevel(box('gtop', X(1112), X(1068), -18, 18, Z(486), Z(466)), 1.2, 2), M['dark']))
    return join('Grip', ex)

def build_magazine():
    o = _bm0(); ex = [o]
    for sgn in (1, -1):
        ex.append(kplate([(872, 540), (962, 540), (962, 556), (872, 556)], sgn, 16.0, 1.6, M['steel'], ch=2))
        for i in range(5):
            ex.append(kplate([(876, 630 + 10 * i), (958, 630 + 10 * i), (958, 634 + 10 * i), (876, 634 + 10 * i)], sgn, 16.0, 1.0, M['dark'], ch=0))
        ex.append(kpin((870, 548), sgn, 16.0, 2.0, M['steel'])); ex.append(kpin((964, 548), sgn, 16.0, 2.0, M['steel']))
    return join('Magazine', ex)
