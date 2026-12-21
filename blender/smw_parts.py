# SOMETHING WONDERFUL parts (exec'd by build_smw.py). Ref is a clean side view, muzzle left; grid refs/myth/smw_grid.png, 0.36 mm/px, bore V 215.
# Big slotted suppressor with a honeycomb core and cyan cells + knurled collar, vine-engraved slide with a purple plasma tube, eye medallion,
# crystal vents, carbon lower, curved engraved blade fore-grip, leather/glow-vial horn, gold trigger + hammer, stitched leather grip,
# angled magazine, floating holo sight. Own text + emblem replace the ref's wording. Moving: Trigger, Magazine, RecoilBolt (hammer).
exec(open(os.path.join(_d, 'rmp_parts.py'), encoding='utf8').read().split('def build_muzzle')[0].replace('BV = 325', 'BV = 215'))
exec(open(os.path.join(_d, 'engrave.py'), encoding='utf8').read())
def OL(name, st, m, cr=0.55): return mat(oloft(name, [(X(u), Z(vt), Z(vb), hw, ct, cb) for u, vt, vb, hw, ct, cb in st], crown=cr, sh=0.4), m)
def ell(cu, cv, a, b, n=36): return [(cu + a * math.cos(2 * math.pi * k / n), cv + b * math.sin(2 * math.pi * k / n)) for k in range(n)]
def loopl(pts, y, m, r=0.5): return line(list(pts) + [pts[0]], y, m, r)
def slab(n, pts, hw, ch, m, r=6): return mat(bevel(cprism(n, cp(pts, r), hw, ch), 0.4, 1), m)
HU, HL = 23.0, 25.0

def build_supp():
    p = [mat(bevel(lat('Muzzle', [(46, 0), (46, 9.0), (26, 10.0), (26, 27.0), (33, 31.0), (112, 31.6), (120, 29.0), (120, 0)], 40), 0.3, 1), M['gun2'])]
    p.append(mat(lat('core', [(118, 0), (118, 24.5), (655, 24.5), (655, 0)], 32), M['blk']))
    p.append(mat(bevel(lat('col', [(640, 0), (640, 29.0), (650, 31.6), (676, 31.6), (682, 28.5), (682, 0)], 40), 0.3, 1), M['gun2']))
    p.append(mat(bevel(lat('kn', [(680, 0), (680, 29.0), (686, 30.2), (742, 30.2), (750, 28.0), (750, 0)], 40), 0.3, 1), M['gun2']))
    p.append(mat(bevel(lat('nut', [(748, 0), (748, 25.0), (754, 27.5), (776, 27.5), (782, 25.0), (782, 0)], 8), 0.4, 1), M['stl']))
    p.append(mat(bevel(lat('nk', [(778, 0), (778, 21.0), (812, 21.0), (812, 0)], 24), 0.3, 1), M['blk']))
    for k in range(8):                                             # longitudinal ribs between the honeycomb windows
        o = mat(bevel(gbox('rib', X(648), X(112), -5.0, 5.0, 22.0, 31.2), 1.6, 1), M['gun2'])
        o.data.transform(Matrix.Translation((0, 0, Z(BV))) @ Matrix.Rotation((k + 0.5) * math.pi / 4, 4, 'X')); p.append(o)
    b1, b2, b3 = bmesh.new(), bmesh.new(), bmesh.new()             # raised hex cells, cyan ones lit; knurl diamonds
    def stud(bm, a, u, off, R, r0, r1, n, sx=1.0):
        c, s = math.cos(a), math.sin(a); rr = []
        for R_, rad in ((R, r0), (R * 0.72, r1)):
            rr.append([bm.verts.new((X(u) + sx * R_ * math.cos(2 * math.pi * j / n), 0 + (off + R_ * math.sin(2 * math.pi * j / n)) * c - rad * s, Z(BV) + (off + R_ * math.sin(2 * math.pi * j / n)) * s + rad * c)) for j in range(n)])
        bm.faces.new(rr[1])
        for j in range(n): bm.faces.new((rr[0][j], rr[0][(j + 1) % n], rr[1][(j + 1) % n], rr[1][j]))
    P_ = 5.0
    for k in range(8):
        for row in range(3):
            for i in range(37):
                u = 128 + (i + 0.5 * (row % 2)) * P_ / MMPX
                if u > 636: continue
                lit = k in (2, 6) and row > 0 and (490 < u < 548 or 568 < u < 600)
                stud(b2 if lit else b1, k * math.pi / 4, u, (row - 1) * 4.2, 2.35, 24.2, 25.9, 6)
    for r in range(5):
        for i in range(44): stud(b3, (i + 0.5 * (r % 2)) * 2 * math.pi / 44, 692 + r * 11, 0.0, 2.1, 30.0, 31.5, 4)
    for b, m in ((b1, 'hex'), (b2, 'cy'), (b3, 'gun2')):
        bmesh.ops.recalc_face_normals(b, faces=b.faces); o = mat(mk('hx', b), M[m]); (GP if m == 'cy' else p).append(o)
    return join('Muzzle', p)

def vines(u0, u1, vt, vb, y, n):                                   # running vine: alternating volutes off a wave stem
    out = []; w = (u1 - u0) / n
    for k in range(n):
        u = u0 + (k + 0.5) * w; a, b = vt(u), vb(u); c = (a + b) / 2; h = (b - a) / 2; up = k % 2; r = min(h * 0.86, w * 0.6)
        cv = c + (-1 if up else 1) * (h - r) * 0.8
        out.append(spiral(u, cv, r, 1.9, 1, y, M['ant'], 0.55, 1 if up else -1))
        out.append(line([(u - w * 0.5, c), (u - w * 0.2, cv + (r if up else -r)), (u + w * 0.2, cv + (r if up else -r) * 0.97), (u + w * 0.5, c)], y, M['ant'], 0.55))
        out.append(spiral(u + w * 0.42, c + (1 if up else -1) * h * 0.55, h * 0.3, 1.3, 1, y, M['ant'], 0.45, -1 if up else 1))
    return out

def build_slide():
    p = [OL('Receiver', [(800, 148, 224, HU - 5, 7.0, 4.0), (826, 143, 224, HU, 7.5, 4.0), (1080, 110, 224, HU, 7.5, 4.0), (1110, 104, 224, HU + 0.5, 7.5, 4.0), (1296, 86, 224, HU + 0.5, 7.5, 4.0), (1324, 106, 216, HU - 3, 7.0, 4.0)], M['stl'])]
    for a, b, t, w in ((840, 960, 133, 10.0), (975, 1085, 115, 9.0), (1100, 1150, 101, 12.0), (1215, 1300, 84, 12.0)):
        p.append(slab('rb', [(a, t + (b - a) * 0.06), (b, t - (b - a) * 0.06), (b + 5, t + 20), (a - 5, t + 26)], w, 2.5, M['blk'], 2))
    for s in (1, -1):
        y = s * (HU + 1)
        p.append(PL([(828, 163), (1084, 130), (1096, 130), (1078, 180), (1044, 199), (828, 203)], s, HU, M['drk'], 1.2, 0.5))
        top = lambda u: 165 - (u - 836) * 0.129
        bot = lambda u: 200 if u < 1010 else 200 - (u - 1010) * 0.45
        mid = lambda u: (top(u) + bot(u)) / 2
        p += vines(836, 1080, top, mid, y, 13) + vines(836, 1064, mid, bot, y, 12)
        p.append(loopl([(831, 166), (1082, 133), (1092, 133), (1075, 178), (1042, 196), (831, 200)], y, M['ant'], 0.5))
        p.append(PL([(1232, 112), (1300, 104), (1312, 138), (1232, 142)], s, HU, M['drk'], 1.2, 0.5)); p += vines(1236, 1308, lambda u: 112, lambda u: 137, y, 3)
        GP.append(line([(814, 211), (1040, 208), (1066, 200), (1086, 182), (1098, 158), (1106, 118)], y, M['vg'], 1.9))
        GP.append(line([(852, 157), (950, 144), (1060, 130)], y, M['vg'], 0.8))
        cu, cv = 1178, 176                                         # eye medallion
        p.append(PL(ell(cu, cv, 54, 64), s, HU + 1.2, M['gld'], 2.2, 0.8)); p.append(PL(ell(cu, cv, 46, 56), s, HU + 3.0, M['enm'], 0.9, 0.2))
        yy = s * (HU + 4.2); p.append(loopl(ell(cu, cv, 34, 42), yy, M['gld'], 0.5))
        eye = [(cu - 42 + 84 * i / 12, cv - 24 * math.sin(math.pi * i / 12)) for i in range(13)] + [(cu + 42 - 84 * i / 12, cv + 24 * math.sin(math.pi * i / 12)) for i in range(1, 12)]
        p.append(loopl(eye, yy, M['gld'], 0.9)); p.append(loopl(ell(cu, cv, 13, 13, 18), yy, M['gld'], 0.7))
        p.append(mat(blob('pu', cu, cv, yy, 2.6, 1.6, 2.6, M['gld'], 10), M['gld']))
        for a, b in (((cu, cv - 54), (cu, cv - 27)), ((cu, cv + 27), (cu, cv + 54)), ((cu - 7, cv - 46), (cu + 7, cv - 46)), ((cu - 7, cv + 46), (cu + 7, cv + 46))): p.append(line([a, b], yy, M['gld'], 0.7))
        p.append(PL(rrect(1238, 148, 1304, 204, 5), s, HU + 0.4, M['blk'], 1.0, 0.4))
        for i, (du, dv, r) in enumerate(((0, 0, 2.6), (12, -8, 2.0), (14, 8, 2.3), (-10, 9, 1.7), (-9, -9, 1.6), (28, 1, 1.8))): GP.append(blob('gc', 1258 + du, 176 + dv, s * (HU + 1.4), r, 1.6, r, M['vg'], 8))
        p.append(loopl(rrect(1240, 150, 1302, 202, 5), y, M['gld'], 0.6))
        p.append(PL(rrect(1242, 212, 1280, 232, 3), s, HL - 0.4, M['gld'], 1.6, 0.5))
        for k in range(3): p.append(PL([(1249 + k * 9, 215), (1252 + k * 9, 215), (1252 + k * 9, 229), (1249 + k * 9, 229)], s, HL + 1.4, M['blk'], 0.5, 0.1))
    return J('Receiver', snap2(p))

def build_frame():
    p = [OL('Frame', [(756, 246, 300, HL - 8, 4.0, 6.0), (800, 218, 318, HL - 1, 5.0, 8.0), (860, 216, 326, HL, 5.0, 8.0), (1080, 216, 326, HL, 5.0, 8.0)], M['crb'])]
    p.append(slab('fr', [(1066, 216), (1318, 214), (1326, 280), (1292, 300), (1244, 334), (1166, 414), (1128, 408), (1114, 330), (1066, 326)], HL, 7.0, M['gun2'], 6))
    g = slab('tg', [(990, 308), (1140, 308), (1140, 408), (1112, 432), (1040, 438), (1004, 412)], 8.0, 2.5, M['gun2'], 10); through(g, ell(1053, 362, 50, 47, 24), ch=1.0, hw=20); p.append(g)
    for s in (1, -1):
        y = s * HL
        for k in range(3):                                         # crystal vents
            u = 826 + k * 42; p.append(PL([(u + 10, 228), (u + 34, 228), (u + 22, 264), (u - 2, 264)], s, HL, M['slv'], 2.2, 1.2)); p.append(PL([(u + 35, 228), (u + 40, 228), (u + 27, 264), (u + 23, 264)], s, HL, M['blk'], 1.2, 0.3))
        for j in range(5): p.append(line([(830 + j * 4, 278 + j * 9), (1060, 278 + j * 9)], y, M['blk'], 0.45))
        p.append(text_plate('WONDERFUL', 1192, 256, 24, s, HL + 0.2, M['gld'], 0.3)); p.append(text_plate('CONTRACT UNIT // SW-7', 1192, 274, 11, s, HL + 0.2, M['gld'], 0.25))
        p.append(PL([(1126, 300), (1250, 290), (1236, 326), (1164, 400), (1136, 396)], s, HL, M['blk'], 1.4, 0.6))
        p.append(mat(bevel(cprism('mb', cp(circ(1172, 372, 12, 16), 0.0), 1.6, 0.5, s * (HL + 1.4)), 0.1, 1), M['gld'])); p.append(loopl(circ(1172, 372, 7, 10), s * (HL + 3), M['blk'], 0.5))
        p.append(ring(780, 265, 15, s * (HL - 5), M['gld'], 1.6, 20)); p += dscrews([(793, 290), (1272, 284), (1080, 236)], s, HL, 1.9, M['stl'], 1.0)
    return J('Frame', snap2(p))

def taper(o, tip=657.0, full=860.0, mn=0.16):
    for v in o.data.vertices: v.co.y *= mn + (1 - mn) * max(0.0, min(1.0, (-v.co.x / MMPX - tip) / (full - tip))) ** 0.8
    return o
def build_blade():
    up = taper(slab('Blade', [(834, 318), (1004, 318), (1010, 400), (1034, 412), (1030, 436), (900, 492), (760, 552), (658, 628), (700, 528), (757, 428)], 14.0, 2.6, M['blk'], 5))
    p = [up, taper(slab('rid', [(842, 324), (880, 324), (868, 372), (820, 440), (752, 512), (702, 560), (716, 520), (768, 432)], 16.0, 2.2, M['crb'], 3))]
    hk = taper(slab('hook', [(724, 562), (800, 520), (900, 480), (1034, 428), (1060, 476), (1086, 560), (1112, 636), (1204, 622), (1210, 650), (1120, 662), (1046, 671), (990, 663), (962, 634), (936, 600), (908, 572), (876, 553), (838, 544), (790, 547), (742, 568)], 15.0, 2.6, M['gun2'], 3)); p.append(hk)
    for s in (1, -1):
        y = s * 14.0
        p.append(PL([(888, 330), (996, 330), (1002, 398), (940, 428), (862, 462)], s, 14.0, M['drk'], 1.0, 0.4)); yy = s * 15.0
        p.append(loopl([(892, 334), (992, 334), (998, 396), (940, 423), (868, 456)], yy, M['gld'], 0.6))
        for r in (27, 19, 8): p.append(loopl(circ(954, 385, r, 24), yy, M['gld'], 0.6))
        for a, b in (((954, 350), (954, 372)), ((954, 398), (954, 418)), ((919, 385), (941, 385)), ((967, 385), (990, 385))): p.append(line([a, b], yy, M['gld'], 0.7))
        for k in range(5): p.append(line([(898 + k * 2, 346 + k * 14), (914 - k * 6, 346 + k * 14), (906 - k * 7, 356 + k * 14), (890 - k * 3, 356 + k * 14)], yy, M['gld'], 0.5))
        for k in range(10):                                        # maze keys down the blade
            f = k / 10; u = 862 - f * 150; v = 478 + f * 98; h = 20 * (1 - f * 0.6)
            p.append(line([(u, v), (u - 11, v + 6), (u - 11 + h * 0.3, v + 6 - h), (u - 3 + h * 0.3, v + 1 - h), (u - 3, v - h * 0.3)], y, M['gld'], 0.5))
        for k in range(8):
            f = k / 8; u = 826 - f * 96; v = 340 + f * 150; p.append(line([(u, v), (u - 9, v + 13), (u + 1, v + 17), (u - 5, v + 26)], y, M['gld'], 0.5))
        p.append(line([(836, 322), (759, 430), (703, 530), (664, 618)], y, M['gld'], 0.5)); p.append(line([(1006, 430), (900, 484), (760, 544), (676, 606)], y, M['gld'], 0.5))
        p.append(PL([(846, 516), (918, 510), (968, 560), (990, 644), (958, 618), (908, 560)], s, 14.6, M['lea'], 1.8, 0.8))
        p.append(PL([(926, 516), (1002, 476), (992, 582)], s, 15.0, M['drk'], 1.2, 0.5)); p.append(loopl([(932, 517), (998, 482), (989, 573)], s * 16.0, M['gld'], 0.6)); p.append(loopl(circ(972, 522, 15, 18), s * 16.0, M['gld'], 0.6)); p.append(loopl(circ(972, 522, 6, 12), s * 16.0, M['gld'], 0.6))
        p.append(PL(rrect(1014, 490, 1056, 630, 10), s, 15.0, M['blk'], 1.6, 0.7))
        p.append(loopl(rrect(1017, 493, 1053, 627, 10), s * 16.5, M['gun2'], 0.7))
        for i in range(7): GP.append(blob('vl', 1035 + (i % 2) * 5 - 2, 508 + i * 17, s * 16.2, 3.6 - (i % 3) * 0.5, 1.7, 2.8, M['vg' if i < 4 else 'tp'], 8))
        p.append(PL([(1066, 488), (1076, 500), (1106, 620), (1084, 640)], s, 13.6, M['crb'], 1.8, 0.6))
        p.append(PL([(1024, 438), (1048, 438), (1060, 474), (1050, 486)], s, 14.6, M['gld'], 2.0, 0.7)); p += dscrews([(932, 488), (972, 468)], s, 15.2, 2.6, M['gld'], 1.2)
        GP.append(line([(945, 482), (958, 475)], s * 15.0, M['vg'], 0.9))
    return J('Blade', snap2(p))

def build_grip():
    g = [(1130, 404), (1166, 408), (1244, 330), (1296, 314), (1290, 350), (1312, 428), (1342, 540), (1330, 594), (1232, 632), (1204, 628), (1192, 600), (1156, 540), (1142, 476)]
    p = [slab('Grip', g, 18.5, 9.0, M['lea'], 8)]
    p.append(slab('gb', [(1152, 546), (1200, 538), (1258, 526), (1330, 534), (1344, 546), (1333, 594), (1232, 634), (1202, 630), (1186, 606)], 20.5, 7.0, M['blk'], 6))
    for s in (1, -1):
        y = s * 18.5
        for base in ([(1142, 418), (1180, 420), (1240, 372), (1284, 326)], [(1146, 486), (1200, 492), (1262, 452), (1314, 420)], [(1160, 534), (1204, 530), (1262, 518), (1330, 528)]):
            p.append(line(base, y, M['sem'], 0.7))
            for (a, b) in zip(base, base[1:]):                     # real stitches: short dashes
                n = int(math.hypot(b[0] - a[0], b[1] - a[1]) / 9)
                for k in range(n): f, f2 = (k + 0.15) / n, (k + 0.75) / n; p.append(line([(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f + 6), (a[0] + (b[0] - a[0]) * f2, a[1] + (b[1] - a[1]) * f2 + 6)], y, M['gld'], 0.55))
        p.append(mat(bevel(cprism('md', cp(circ(1288, 576, 15, 18), 0.0), 1.6, 0.5, s * 20.8), 0.1, 1), M['slv'])); p.append(loopl(circ(1288, 576, 10, 14), s * 22.5, M['blk'], 0.5)); p.append(line([(1288, 568), (1288, 584)], s * 22.5, M['blk'], 0.7))
        p += dscrews([(1240, 556)], s, 20.5, 3.0, M['stl'], 1.2)
    return J('Grip', snap2(p))

def build_mag():
    p = [slab('Magazine', [(1206, 560), (1300, 530), (1322, 596), (1350, 656), (1262, 712), (1218, 690), (1228, 640)], 14.5, 5.0, M['blk'], 5)]
    p.append(slab('mf', [(1214, 678), (1262, 700), (1350, 646), (1352, 662), (1263, 716), (1215, 694)], 17.0, 4.0, M['gun2'], 3))
    for s in (1, -1):
        for u, v in ((1280, 630), (1306, 618), (1266, 656), (1292, 648), (1282, 674)): p.append(mat(bevel(cprism('dm', cp(circ(u, v, 7, 12), 0.0), 0.8, 0.3, s * 14.6), 0.1, 1), M['gun2']))
        p.append(mat(bevel(cprism('gs', cp(circ(1330, 640, 8, 14), 0.0), 1.4, 0.4, s * 14.8), 0.1, 1), M['gld']))
    return J('Magazine', snap2(p))

def build_optic():                                                 # holo pane faces the shooter; ref draws it turned to camera
    p = [slab('Optic', [(1152, 88), (1206, 84), (1208, 104), (1150, 108)], 13.0, 2.5, M['gun2'], 2)]
    for s in (1, -1): p.append(mat(bevel(gbox('op', X(1186), X(1172), *sorted((s * 12.0, s * 13.4)), Z(96), Z(30)), 0.3, 1), M['slv']))
    p.append(mat(bevel(gbox('ot', X(1186), X(1172), -13.4, 13.4, Z(32), Z(27)), 0.3, 1), M['slv']))
    GP.append(mat(gbox('oe', X(1181), X(1177), -12.2, 12.2, Z(34), Z(32)), M['vg']))
    return J('Optic', p)

TRG = [(1084, 312), (1106, 312), (1107, 350), (1100, 384), (1084, 380), (1092, 350)]
def build_all():
    materials(); O = {}
    for n, f in (('Receiver', build_slide), ('Muzzle', build_supp), ('Frame', build_frame), ('Blade', build_blade), ('Grip', build_grip), ('Magazine', build_mag), ('Optic', build_optic)): O[n] = f()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 2), 4.0, 1.2), 0.2, 1), M['gld'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp([(1296, 140), (1316, 140), (1318, 151), (1344, 153), (1343, 160), (1320, 161), (1314, 180), (1296, 180)], 1), 5.0, 1.2), 0.2, 1), M['gld'])
    conform_glow(O)
    O['OpticLens'] = mat(gbox('OpticLens', X(1180), X(1178), -12.1, 12.1, Z(92), Z(31)), M['lens'])
    O['GlowVents'] = join('GlowVents', GP)
    tri_report(O)
    return finish(O, 'Rifle', {n: 'Receiver' for n in O if n != 'Receiver'}, {'Trigger': P3(1096, 314), 'RecoilBolt': P3(1306, 172), 'Magazine': P3(1270, 620)})
