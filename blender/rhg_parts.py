# RED HOT GUN parts (exec'd by build_rhg.py after the plt helper header). Grid refs/myth/rhg_grid.png crop 30,180 shear 0.05, 0.72 mm/px,
# bore V 210, muzzle left. Steel muzzle can, red filigree barrel sleeve, gold under-tube with red lens, crimson engraved receiver with a
# glowing sun core, glowing top rail slots, black rear receiver with display/glow window, carbon handguard + grip, red wedge mag well,
# black/red mag, red-dot optic with gold frame, red stock with gold badges.
exec(open(os.path.join(_d, 'rmp_parts.py'), encoding='utf8').read().split('def build_muzzle')[0].replace('BV = 325', 'BV = 210'))

def OL(name, st, m, cr=0.55): return mat(oloft(name, [(X(u), Z(vt), Z(vb), hw, ct, cb) for u, vt, vb, hw, ct, cb in st], crown=cr, sh=0.4), m)

def build_muzzle():
    p = [mat(bevel(lat('Muzzle', [(14, 0), (14, 20.0), (20, 23.5), (118, 23.5), (124, 21.0), (140, 21.0), (140, 0)], 28), 0.4, 1), M['stl'])]
    p.append(mat(plathe('bo', [(X(12), 8.0), (X(12), 11.0), (X(60), 11.0), (X(60), 8.0)], 20, Z(BV)), M['blk']))
    for u in (30, 100): p.append(mat(bevel(lat('mr', [(u, 23.0), (u, 24.8), (u + 5, 24.8), (u + 5, 23.0)], 28), 0.2, 1), M['blk']))
    return J('Muzzle', p)

def build_sleeve():                       # red barrel sleeve, dark collars, gold filigree
    p = [mat(bevel(lat('Sleeve', [(136, 0), (136, 24.0), (142, 27.5), (348, 27.5), (354, 24.0), (354, 0)], 32), 0.4, 1), M['red'])]
    for (a, b, r) in ((132, 168, 29.0), (325, 345, 29.5), (345, 372, 26.0)):
        p.append(mat(bevel(lat('sc', [(a, 0), (a, r - 2), (a + 3, r), (b - 3, r), (b, r - 2), (b, 0)], 32), 0.3, 1), M['blk']))
        p.append(mat(bevel(lat('sg', [(a + 2, r - 0.5), (a + 2, r + 0.9), (a + 5, r + 0.9), (a + 5, r - 0.5)], 32), 0.2, 1), M['gld']))
    for k in range(6):                     # gold filigree: helical vines + lattice diamonds wrapped on the sleeve
        a0 = 2 * math.pi * k / 6
        for sgn in (1, -1):
            pts = [Vector((X(u), 27.9 * math.cos(a0 + sgn * (u - 170) / 55), Z(BV) + 27.9 * math.sin(a0 + sgn * (u - 170) / 55))) for u in range(172, 322, 6)]
            p.append(mat(tube_path('fv', pts, 0.55, M['gld'], 5), M['gld']))
    return J('Sleeve', [q for q in p if q])

def build_under():                        # gold under-barrel tube with red lens on a black mount
    p = [mat(bevel(plathe('Under', [(X(275), 0), (X(275), 13.0), (X(282), 15.0), (X(388), 15.0), (X(392), 12.0), (X(392), 0)], 24, Z(300)), 0.3, 1), M['gld'])]
    for u in range(290, 330, 5): p.append(mat(bevel(plathe('kn', [(X(u), 14.6), (X(u), 15.8), (X(u + 2), 15.8), (X(u + 2), 14.6)], 24, Z(300)), 0.1, 1), M['gld']))
    GP.append(mat(plathe('ln', [(X(272), 0), (X(272), 9.0), (X(277), 9.0), (X(277), 0)], 20, Z(300)), M['vg']))
    p.append(mat(bevel(lat('ur', [(345, 15.4), (345, 17.0), (352, 17.0), (352, 15.4)], 24, 300), 0.2, 1), M['blk']))
    p.append(mat(bevel(cprism('um', cp([(380, 268), (420, 268), (420, 318), (380, 318)], 4), 14.0, 4.0), 0.4, 1), M['blk']))
    return J('Under', p)

RW = 36.0
def build_receiver():                     # crimson engraved front receiver with the sun core
    p = [OL('Receiver', [(382, 132, 262, 30.0, 9.0, 8.0), (400, 128, 262, RW, 12.0, 10.0), (740, 124, 262, RW, 12.0, 10.0)], M['red'])]
    p.append(mat(bevel(cprism('fc', cp([(372, 128), (400, 128), (400, 330), (372, 330)], 4), 30.0, 6.0), 0.4, 1), M['blk']))   # black front face plate
    p.append(mat(bevel(cprism('lf', cp([(398, 262), (740, 262), (740, 276), (398, 276)], 2), 31.0, 4.0), 0.3, 1), M['blk']))
    through(p[0], rrect(468, 198, 582, 216, 6), ch=0.8, hw=60)
    GP.append(mat(bevel(gbox('sw', X(580), X(470), -30, 30, Z(214), Z(200)), 0.3, 1), M['cy']))
    for sgn in (1, -1):
        y = sgn * RW
        p.append(PL(rrect(408, 140, 735, 255, 8), sgn, RW, M['red2'], 1.2, 0.5))
        p.append(line([(410, 142), (733, 142), (733, 253), (410, 253), (410, 142)], y + sgn * 1.4, M['gld'], 0.6))
        for pts in ([(420, 150), (470, 190), (420, 240)], [(440, 150), (500, 195), (600, 160)], [(520, 245), (580, 225), (620, 245)], [(740, 150), (720, 195), (740, 240)],
                    [(600, 230), (560, 250), (480, 250)], [(430, 160), (460, 195), (430, 230)]):
            p.append(line(pts, y + sgn * 1.4, M['gld'], 0.55))
        p += scrolls((604, 148, 732, 176), sgn, y + sgn * 1.4, 801 + sgn, 4, 6)
        p += scrolls((420, 150, 610, 196), sgn, y + sgn * 1.4, 811 + sgn, 5, 7)
        p += scrolls((470, 220, 620, 250), sgn, y + sgn * 1.4, 831 + sgn, 4, 6)
        cu, cv = 670, 192                                           # sun core bezel
        p.append(mat(bevel(cprism('bz', cp(circ(cu, cv, 52, 32), 0.0), 3.0, 1.2, y + sgn * 1.0), 0.3, 1), M['gld']))
        p.append(ring(cu, cv, 46, y + sgn * 4.2, M['blk'], 0.9)); p.append(ring(cu, cv, 40, y + sgn * 4.2, M['gld'], 0.6))
        for k in range(16):
            a = 2 * math.pi * k / 16; p.append(line([(cu + 44 * math.cos(a), cv + 44 * math.sin(a)), (cu + 50 * math.cos(a), cv + 50 * math.sin(a))], y + sgn * 4.2, M['gld'], 0.5))
        GP.append(blob('sun', cu, cv, y + sgn * 3.0, 24.0, 6.0, 24.0, M['tp'], 16))
        for k in range(8):
            a = 2 * math.pi * k / 8 + 0.2; GP.append(line([(cu + 22 * math.cos(a), cv + 22 * math.sin(a)), (cu + 33 * math.cos(a + 0.15), cv + 33 * math.sin(a + 0.15))], y + sgn * 5.0, M['vg'], 0.9))
        p += dscrews([(415, 150), (415, 245), (728, 150), (728, 245)], sgn, RW + 1.4, 1.5, M['gld'], 0.8)
    return J('Receiver', snap2(p))

def build_rail():                         # black top deck with glowing slots
    p = [mat(bevel(cprism('Rail', cp([(395, 120), (560, 120), (590, 108), (1060, 108), (1060, 128), (395, 132)], 4), 22.0, 6.0), 0.5, 1), M['blk'])]
    for u in range(560, 1050, 34):
        for sgn in (1, -1): GP.append(PL(rrect(u, 113, u + 18, 123, 2), sgn, 22.0, M['vg'], 0.5, 0.2))
    for u in (420, 470): p.append(mat(bevel(cyl('pn', P(u, 117), 4.0, -4.0, 4.0, 'Y', 12), 0.2, 1), M['gld']))
    p.append(mat(bevel(cprism('rr', cp([(400, 106), (450, 106), (450, 120), (400, 120)], 2), 14.0, 3.0), 0.3, 1), M['blk']))
    return J('Rail', p)

def build_rear():                         # black rear receiver: display, text plate, glow window, knob
    p = [OL('Rear', [(736, 120, 250, 33.0, 11.0, 9.0), (1000, 118, 250, 33.0, 11.0, 9.0), (1150, 122, 240, 28.0, 10.0, 9.0)], M['blk'])]
    through(p[0], rrect(1040, 178, 1132, 202, 8), ch=0.8, hw=60)
    GP.append(mat(bevel(gbox('gw', X(1130), X(1042), -26, 26, Z(200), Z(180)), 0.3, 1), M['cy']))
    for sgn in (1, -1):
        y = sgn * 33.0
        p.append(PL(rrect(748, 162, 860, 208, 6), sgn, 33.0, M['stl'], 1.2, 0.4))
        p.append(PL(rrect(754, 168, 854, 202, 4), sgn, 34.4, M['blk'], 0.6, 0.2))
        for u in (770, 790): GP.append(PL(rrect(u, 182, u + 12, 190, 2), sgn, 35.2, M['vg'], 0.4, 0.1))
        GP.append(PL(rrect(836, 178, 852, 194, 2), sgn, 35.2, M['vg'], 0.4, 0.1))
        p.append(mat(bevel(cyl('kb', P(812, 186), 5.0, *sorted((y, y + sgn * 4.0)), 'Y', 14), 0.3, 1), M['stl']))
        p.append(mat(textw('EMBERWORKS', 60.0, 915, Z(170), sgn, lambda x, z: 33.2, 0.35), M['gld']))
        p.append(mat(textw('CORE FORGED', 60.0, 915, Z(184), sgn, lambda x, z: 33.2, 0.3), M['gld']))
        p.append(line([(865, 160), (1150, 150)], y + sgn * 0.6, M['gld'], 0.6)); p.append(line([(940, 232), (1000, 210), (1150, 210)], y + sgn * 0.6, M['gld'], 0.6))
        p.append(mat(bevel(cyl('kn', P(1053, 210), 11.0, *sorted((y, y + sgn * 7.0)), 'Y', 20), 0.4, 1), M['blk']))
        p += dscrews([(760, 230), (1140, 228)], sgn, 33.4, 1.4, M['gld'], 0.8)
    return J('Rear', snap2(p))

def build_optic():                        # red-dot box with gold side frame
    p = [mat(bevel(cprism('Optic', cp([(942, 108), (946, 66), (968, 58), (1028, 58), (1036, 66), (1036, 108)], 6), 18.0, 5.0), 0.5, 1), M['blk'])]
    through(p[0], rrect(950, 70, 1022, 102, 10), ch=0.6, hw=30)
    GL.append(mat(gbox('gl', X(1022), X(950), -0.8, 0.8, Z(102), Z(70)), M['lens']))
    GP.extend([line([(974, 86), (998, 86)], 0.0, M['vg'], 0.5), line([(986, 74), (986, 98)], 0.0, M['vg'], 0.5), ring(986, 86, 8, 0.0, M['vg'], 0.5)])
    for sgn in (1, -1):
        p.append(PL([(1006, 60), (1030, 60), (1036, 70), (1036, 108), (1018, 108)], sgn, 18.0, M['gld'], 1.2, 0.5))
        p.append(line([(950, 104), (990, 80), (1020, 104)], sgn * 19.2, M['gld'], 0.5))
    p.append(mat(bevel(cprism('om', cp([(950, 106), (1030, 106), (1030, 118), (950, 118)], 2), 15.0, 3.0), 0.3, 1), M['stl']))
    return J('Optic', [q for q in p if q])

def build_fore():                         # carbon handguard
    p = [OL('Fore', [(462, 268, 334, 25.0, 6.0, 9.0), (720, 268, 334, 25.0, 6.0, 9.0)], M['grp'], 0.7)]
    p.append(mat(bevel(cprism('lf', cp([(400, 262), (462, 262), (462, 336), (400, 330)], 6), 26.0, 6.0), 0.5, 1), M['red']))
    for sgn in (1, -1):
        for k in range(9): p.append(line([(475 + k * 27, 280), (492 + k * 27, 322)], sgn * 25.6, M['blk'], 0.5))
    return J('Fore', snap2(p))

def build_frame():                        # red engraved wedge lower + carbon trigger frame / strut
    p = [mat(bevel(cprism('Frame', cp([(720, 258), (930, 258), (1000, 250), (1000, 300), (945, 440), (905, 445), (760, 300), (720, 300)], 8), 28.0, 9.0), 0.5, 1), M['red'])]
    through(p[0], rrect(850, 300, 885, 335, 6), ch=0.8, hw=40)
    for sgn in (1, -1):
        p.append(PL([(735, 262), (925, 262), (940, 290), (930, 420), (912, 425), (780, 300)], sgn, 28.0, M['red2'], 1.2, 0.5))
        p.append(line([(738, 265), (922, 265), (935, 290), (926, 418), (914, 421), (782, 298), (738, 265)], sgn * 29.6, M['gld'], 0.6))
        p.append(ring(880, 330, 34, sgn * 29.6, M['gld'], 0.5)); p.append(line([(800, 280), (880, 330), (920, 400)], sgn * 29.6, M['gld'], 0.5))
        p += scrolls((790, 268, 900, 292), sgn, sgn * 29.6, 821 + sgn, 3, 6)
    strut = mat(bevel(cprism('st', cp([(930, 420), (1100, 365), (1112, 380), (980, 450), (935, 455)], 6), 20.0, 6.0), 0.5, 1), M['grp']); p.append(strut)
    g = mat(bevel(cprism('tg', cp([(960, 250), (1010, 250), (1010, 300), (975, 310), (960, 290)], 4), 10.0, 3.0), 0.4, 1), M['blk'])
    through(g, rrect(968, 256, 1004, 296, 8), ch=0.5, hw=20); p.append(g)
    return J('Frame', snap2(p))

GRIP = [(1005, 250), (1075, 245), (1110, 370), (1085, 385), (1040, 300)]
TRG = [(988, 262), (998, 262), (1000, 292), (992, 300), (986, 294), (992, 282)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 10), 21.0, 8.0), 0.6, 1), M['grp'])]
    for sgn in (1, -1):
        p.append(PL([(1030, 262), (1068, 258), (1096, 360), (1080, 368)], sgn, 21.5, M['blk'], 1.2, 0.5))
        for k in range(6): p.append(line([(1040 + k * 8, 280 + k * 15), (1068 + k * 7, 276 + k * 15)], sgn * 23.0, M['red'], 0.5))
    return J('Grip', snap2(p))

def build_mag():
    p = [mat(bevel(cprism('Magazine', cp([(745, 300), (900, 300), (900, 462), (745, 462)], 6), 20.0, 6.0), 0.4, 1), M['blk'])]
    for sgn in (1, -1):
        p.append(PL(rrect(752, 305, 800, 455, 5), sgn, 20.0, M['red'], 1.2, 0.5))
        for k in range(7): p.append(line([(850, 420 + k * 5), (866, 420 + k * 5)], sgn * 21.2, M['stl'], 0.5))
    p.append(mat(bevel(cprism('mb', cp([(740, 455), (905, 455), (905, 470), (740, 470)], 3), 22.0, 3.0), 0.3, 1), M['stl']))
    return J('Magazine', snap2(p))

def build_stock():
    p = [OL('Stock', [(1145, 128, 238, 26.0, 9.0, 8.0), (1240, 116, 280, 24.0, 9.0, 8.0), (1300, 104, 298, 25.0, 8.0, 8.0), (1318, 104, 298, 24.0, 7.0, 7.0)], M['red'])]
    p.append(mat(bevel(cprism('bp', cp([(1305, 100), (1322, 102), (1322, 300), (1305, 302)], 4), 25.0, 5.0), 0.4, 1), M['grp']))
    p.append(mat(bevel(lat('tb', [(1140, 0), (1140, 14.0), (1250, 14.0), (1250, 0)], 20, 175), 0.3, 1), M['blk']))
    for sgn in (1, -1):
        y = sgn * 25.0
        p.append(PL(rrect(1165, 140, 1215, 178, 4), sgn, 25.2, M['gld'], 1.0, 0.4))
        p.append(PL(rrect(1172, 146, 1192, 172, 3), sgn, 26.4, M['blk'], 0.5, 0.2))
        p.append(PL([(1250, 205), (1290, 205), (1290, 240), (1270, 250), (1250, 240)], sgn, 25.4, M['gld'], 1.0, 0.4))
        p.append(line([(1262, 215), (1270, 235), (1278, 215)], y + sgn * 1.8, M['blk'], 0.6))
        for k in range(5): p.append(line([(1250 + k * 8, 255), (1262 + k * 8, 285)], y + sgn * 0.6, M['blk'], 0.6))
    return J('Stock', snap2(p))

def build_all():
    materials()
    O = {}
    for n, f in (('Muzzle', build_muzzle), ('Sleeve', build_sleeve), ('Under', build_under), ('Receiver', build_receiver), ('Rail', build_rail),
                 ('Rear', build_rear), ('Optic', build_optic), ('Fore', build_fore), ('Frame', build_frame), ('Grip', build_grip),
                 ('Magazine', build_mag), ('Stock', build_stock)): O[n] = f()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 4.0, 1.0), 0.2, 1), M['gld'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp([(1000, 120), (1036, 120), (1040, 112), (1000, 112)], 1), 24.0, 2.0), 0.3, 1), M['gld'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(992, 266), 'RecoilBolt': P3(1018, 116), 'Magazine': P3(822, 300)})
