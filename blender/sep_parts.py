# SIMON'S EARTH PIERCING LAUNCHER parts (exec'd by build_sep.py). Ref is a 3/4 side render, muzzle left; grid refs/myth/sep_grid.png,
# 0.75 mm/px, bore V 360 (lower tube). Worn bronze body with gold geometric engraving, twin front tubes, orange glow strips,
# thumbhole front frame, revolving drum of six crystal-tipped drill rockets between the front shroud and the rear frame,
# top rail with mount, side copper canisters, rear pistol grip, skeleton stock. Moving: Trigger, SpinCore (drum), RecoilBolt.
exec(open(os.path.join(_d, 'rmp_parts.py'), encoding='utf8').read().split('def build_muzzle')[0].replace('BV = 325', 'BV = 360'))
exec(open(os.path.join(_d, 'engrave.py'), encoding='utf8').read())
def OL(name, st, m, cr=0.55): return mat(oloft(name, [(X(u), Z(vt), Z(vb), hw, ct, cb) for u, vt, vb, hw, ct, cb in st], crown=cr, sh=0.4), m)
HW = 38.0
DV = 395                                   # drum axis v
def knot(box, y, per=110.0, m=None):
    u0, v0, u1, v1 = box; vc = (v0 + v1) / 2; A = (v1 - v0) * 0.42; out = []
    for j in range(3):
        ph = j * 2.094
        out.append(line([(u, vc + A * math.sin(ph + (u - u0) / per * 6.283)) for u in [u0 + (u1 - u0) * i / 40 for i in range(41)]], y, m or M['gld'], 0.6))
    return out
def grid_eng(box, y, step=22):
    """geometric engraving: border + diamond lattice"""
    u0, v0, u1, v1 = box; out = [line([(u0, v0), (u1, v0), (u1, v1), (u0, v1), (u0, v0)], y, M['gld'], 0.6)]
    h = v1 - v0
    for u in range(int(u0), int(u1 - h), step * 2):
        out.append(line([(u, v1), (u + h / 2, v0), (u + h, v1)], y, M['gld'], 0.45))
    return out
def glow(pts, y, r=1.3): GP.append(line(pts, y, M['vg'], r))

def build_upper():
    p = [OL('Receiver', [(35, 212, 300, HW - 6, 14.0, 10.0), (60, 210, 300, HW - 2, 16.0, 14.0), (300, 205, 300, HW, 17.0, 15.0), (540, 200, 300, HW - 1, 16.0, 14.0), (565, 198, 300, HW - 4, 14.0, 10.0)], M['brz'])]
    p.append(mat(bevel(plathe('tube', [(X(32), 0), (X(32), 30.0), (X(45), 33.0), (X(270), 33.0), (X(282), 30.0), (X(282), 0)], 28, Z(360)), 0.5, 1), M['brz']))
    p.append(mat(plathe('tbi', [(X(30), 0), (X(30), 24.0), (X(60), 24.0), (X(60), 0)], 24, Z(360)), M['blk']))
    for a, b in ((120, 132), (200, 212)): p.append(mat(bevel(plathe('tc', [(X(a), 0), (X(a), 35.5), (X(b), 35.5), (X(b), 0)], 28, Z(360)), 0.4, 1), M['stl']))
    p.append(mat(bevel(cprism('mz', cp(rrect(30, 214, 48, 298, 4), 2), HW - 6, 3.0), 0.4, 1), M['blk']))
    for sgn in (1, -1):
        y = sgn * (HW + 0.3)
        p.append(PL(rrect(80, 262, 500, 296, 6), sgn, HW, M['stl'], 1.2, 0.5))
        p.append(PL(rrect(265, 285, 500, 322, 8), sgn, HW, M['blk'], 1.6, 0.6))
        for k in range(10): p.append(mat(cyl('hl', P(110 + k * 14, 280), 2.4, sgn * (HW + 0.2), sgn * (HW + 1.6), 'Y', 10), M['blk']))
        p += grid_eng((95, 270, 480, 292), y + sgn * 1.3)
        p.append(mat(bevel(cyl('can', P(440, 304), 9.0, -2.0 if sgn > 0 else 2.0, 0, 'Y', 3), 0.1, 1), M['blk']) if False else None)
        p += dscrews([(70, 288), (530, 288)], sgn, HW + 0.6, 1.8, M['brz'], 1.0)
        p.append(PL([(275, 310), (300, 310), (290, 320), (265, 320)], sgn, HW + 1.6, M['stl'], 0.6, 0.2))
        p.append(PL([(305, 310), (330, 310), (320, 320), (295, 320)], sgn, HW + 1.6, M['stl'], 0.6, 0.2))
    for (a, b, w, t) in ((70, 200, 28.0, 194), (210, 330, 28.0, 188), (340, 460, 28.0, 182), (470, 540, 26.0, 178)):
        p.append(mat(bevel(cprism('tp', cp([(a, t), (b, t), (b + 6, 214), (a - 6, 214)], 3), w, 3.0), 0.4, 1), M['stl'] if t % 4 else M['brz']))
    # side copper canister (rocket feed) in the receiver slot
    p.append(mat(bevel(plathe('cnt', [(X(380), 0), (X(380), 9.0), (X(505), 9.0), (X(505), 0)], 18, Z(304)), 0.3, 1), M['cop']))
    return J('Receiver', snap2([q for q in p if q]))

def build_frame():                          # thumbhole front frame + grip
    o = [(228, 300), (560, 300), (565, 600), (400, 622), (355, 600), (290, 440), (228, 420)]
    f = mat(bevel(cprism('Frame', cp(o, 10), HW - 4, 16.0), 0.6, 1), M['brz'])
    through(f, [(425, 405), (492, 405), (498, 530), (470, 545), (440, 530), (425, 470)], ch=1.5, hw=60)
    p = [f]
    for sgn in (1, -1):
        y = sgn * (HW - 3.5)
        glow([(232, 302), (315, 432)], y + sgn * 0.4); glow([(470, 302), (355, 440)], y + sgn * 0.4); glow([(518, 355), (492, 388)], y + sgn * 0.4)
        p += knot((300, 335, 420, 395), y + sgn * 1.0, 60.0)
        p.append(PL(rrect(372, 560, 540, 600, 8), sgn, HW - 4, M['blk'], 1.2, 0.5))
        p.append(PL([(500, 330), (550, 330), (550, 540), (505, 540)], sgn, HW - 4, M['stl'], 1.6, 0.6))
        p.append(PL([(240, 335), (290, 335), (330, 430), (290, 430)], sgn, HW - 4, M['stl'], 1.6, 0.6))
        p += dscrews([(240, 315), (545, 315), (545, 585), (380, 600)], sgn, HW - 3.4, 1.7, M['brz'], 0.9)
    return J('Frame', snap2(p))

def build_housing():                        # front shroud ring, top/bottom bars, rear frame
    zc = Z(DV)
    p = [mat(bevel(plathe('Housing', [(X(545), 0), (X(545), 122.0), (X(552), 134.0), (X(598), 134.0), (X(605), 124.0), (X(605), 0)], 40, zc), 0.6, 1), M['brz'])]
    p.append(mat(bevel(plathe('hb', [(X(605), 0), (X(605), 40.0), (X(625), 40.0), (X(625), 0)], 24, zc), 0.4, 1), M['stl']))
    p.append(mat(bevel(cprism('bot', cp([(560, 548), (900, 548), (905, 600), (560, 610)], 6), 26.0, 5.0), 0.5, 1), M['brz']))
    p.append(mat(bevel(cprism('top', cp([(540, 178), (1060, 175), (1062, 205), (540, 212)], 5), 22.0, 5.0), 0.5, 1), M['brz']))
    rail = mat(bevel(cprism('rail', cp([(860, 152), (1000, 152), (1000, 176), (860, 176)], 2), 12.0, 2.5), 0.3, 1), M['blk'])
    for k in range(6): through(rail, rrect(870 + k * 22, 154, 880 + k * 22, 162, 1), ch=0.3, hw=20)
    p.append(rail); p.append(mat(bevel(cprism('rb2', cp([(850, 168), (1010, 168), (1012, 180), (848, 180)], 2), 17.0, 2.5), 0.3, 1), M['stl'])); p.append(mat(bevel(cprism('mnt', cp(rrect(820, 205, 860, 245, 4), 2), 8.0, 2.0), 0.3, 1), M['blk']))
    r = [(890, 205), (1060, 190), (1072, 420), (1000, 432), (930, 425), (890, 330)]
    rf = mat(bevel(cprism('rear', cp(r, 10), HW - 2, 16.0), 0.6, 1), M['brz']); through(rf, rrect(950, 240, 1020, 300, 12), ch=1.0, hw=60); p.append(rf)
    p.append(mat(bevel(plathe('hs', [(X(905), 0), (X(905), 40.0), (X(925), 40.0), (X(925), 0)], 24, zc), 0.4, 1), M['stl']))
    p.append(mat(bevel(plathe('ax', [(X(560), 0), (X(560), 14.0), (X(915), 14.0), (X(915), 0)], 16, zc), 0.3, 1), M['stl']))
    p.append(mat(bevel(plathe('cr', [(X(1068), 0), (X(1068), 15.0), (X(1160), 15.0), (X(1160), 0)], 20, Z(272)), 0.4, 1), M['cop']))
    for a in (1085, 1140): p.append(mat(bevel(plathe('crb', [(X(a), 0), (X(a), 16.5), (X(a + 8), 16.5), (X(a + 8), 0)], 20, Z(272)), 0.3, 1), M['stl']))
    for sgn in (1, -1):
        y = sgn * (HW - 1.5)
        glow([(585, 207), (885, 202)], sgn * 21.0, 1.6)
        glow([(955, 380), (985, 378)], y + sgn * 0.4)
        p += grid_eng((900, 330, 1050, 410), y + sgn * 1.0, 18)
        p += dscrews([(900, 215), (1050, 205), (1060, 405), (940, 410)], sgn, HW - 1.4, 1.8, M['brz'], 0.9)
        p += dscrews([(580, 590), (880, 590)], sgn, 26.4, 1.6, M['brz'], 0.8)
    return J('Housing', snap2(p))

def build_spin():                           # revolving drum: 6 chambers + crystal drill rockets
    zc = Z(DV); p = [mat(bevel(plathe('SpinCore', [(X(615), 0), (X(615), 108.0), (X(625), 114.0), (X(760), 114.0), (X(770), 108.0), (X(770), 0)], 48, zc), 0.6, 1), M['stl'])]
    for k in range(6):
        a = 2 * math.pi * k / 6 + 0.3
        T = Matrix.Translation((0, 0, zc)) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, 0, -zc))
        def add(o, m): o.data.transform(T @ Matrix.Translation((0, 0, 80.0))); p.append(mat(o, m))
        add(bevel(plathe('ch', [(X(605), 0), (X(605), 26.0), (X(780), 26.0), (X(780), 0)], 20, zc), 0.4, 1), M['blk'])
        add(bevel(plathe('rb', [(X(780), 0), (X(780), 17.0), (X(790), 19.0), (X(800), 17.0), (X(810), 19.0), (X(820), 17.0), (X(820), 0)], 18, zc), 0.3, 1), M['cop'])
        add(plathe('dr', [(X(820), 0), (X(820), 17.0), (X(835), 15.0), (X(850), 10.0), (X(862), 5.0), (X(872), 0.5), (X(872), 0)], 14, zc), M['cry'])
        for j in range(3):
            add(plathe('dg', [(X(824 + j * 14), 0), (X(824 + j * 14), 17.5 - j * 4.5), (X(828 + j * 14), 17.5 - j * 4.5), (X(828 + j * 14), 0)], 14, zc), M['cop'])
    for sgn in (1, -1):
        for k in range(8):
            a = 2 * math.pi * k / 8
            p.append(mat(cyl('dp', (X(700) , 0), 2.0, 0, 0, 'Y', 3), M['blk']) if False else None)
    p.append(mat(bevel(plathe('rg', [(X(690), 0), (X(690), 115.5), (X(700), 115.5), (X(700), 0)], 48, zc), 0.3, 1), M['gld']))
    o = join('SpinCore', [q for q in p if q])
    # drum flipped front-to-back (user): mirror about u 750 so the drill tips point forward to the muzzle
    xm = X(750); o.data.transform(Matrix.Translation((xm, 0, 0)) @ Matrix.Scale(-1, 4, (1, 0, 0)) @ Matrix.Translation((-xm, 0, 0)))
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.reverse_faces(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.update()
    return o

def build_grip2():                           # rear pistol grip
    g = [(975, 420), (1045, 420), (1100, 600), (1088, 636), (1010, 632), (985, 560)]
    p = [mat(bevel(cprism('Grip', cp(g, 14), 24.0, 12.0), 0.6, 1), M['brz'])]
    for sgn in (1, -1):
        p.append(PL([(992, 440), (1035, 440), (1080, 600), (1020, 610)], sgn, 24.0, M['blk'], 1.2, 0.5))
        glow([(985, 455), (1030, 470), (1050, 560), (1055, 600)], sgn * 25.6)
    return J('Grip', snap2(p))

def build_stock():
    o = [(1055, 205), (1300, 232), (1352, 242), (1352, 440), (1320, 452), (1095, 635), (1075, 600)]
    s = mat(bevel(cprism('Stock', cp(o, 12), 28.0, 15.0), 0.6, 1), M['brz'])
    through(s, [(1100, 305), (1290, 305), (1290, 420), (1105, 560), (1095, 520)], ch=1.5, hw=60)
    p = [s, mat(bevel(cprism('bp', cp([(1335, 240), (1365, 246), (1365, 445), (1335, 450)], 6), 30.0, 4.0), 0.4, 1), M['blk'])]
    for sgn in (1, -1):
        p += grid_eng((1110, 250, 1280, 290), sgn * 29.0, 16)
        p += [line([(1112, 598), (1318, 437)], sgn * 29.0, M['gld'], 0.6), line([(1104, 586), (1300, 433)], sgn * 29.0, M['gld'], 0.6)] + [line([(1122 + k * 24, 583 - k * 18.8), (1128 + k * 24, 566 - k * 18.8 + 12)], sgn * 29.0, M['gld'], 0.5) for k in range(8)]
        p.append(PL([(1300, 300), (1340, 300), (1340, 430), (1300, 440)], sgn, 28.0, M['stl'], 1.4, 0.5))
        p += dscrews([(1070, 230), (1320, 260), (1320, 430)], sgn, 28.4, 1.7, M['brz'], 0.9)
    for (a, b, t, w, m) in ((1065, 1185, 212, 26.0, 'stl'), (1190, 1290, 220, 26.0, 'brz'), (1295, 1345, 228, 28.0, 'stl'),
                            (600, 720, 170, 22.0, 'stl'), (730, 850, 164, 22.0, 'brz'), (900, 1050, 190, 22.0, 'blk')):
        p.append(mat(bevel(cprism('ts', cp([(a, t), (b, t), (b + 4, t + 14), (a - 4, t + 14)], 2), w, 2.5), 0.3, 1), M[m]))
    return J('Stock', snap2(p))

TRG = [(445, 398), (460, 398), (462, 440), (452, 470), (440, 470), (448, 440)]
def build_all():
    materials()
    O = {}
    for n, f in (('Receiver', build_upper), ('Frame', build_frame), ('Housing', build_housing), ('Grip', build_grip2), ('Stock', build_stock)): O[n] = f()
    O['SpinCore'] = build_spin()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.5), 4.0, 1.0), 0.2, 1), M['stl'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp(rrect(880, 228, 930, 244, 3), 1), 8.0, 1.5), 0.3, 1), M['stl'])
    conform_glow(O)
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(452, 414), 'RecoilBolt': P3(905, 236), 'SpinCore': P3(810, DV)})
