# DIRTY DAN twin-bore hand cannon (Uncommon Grade). Refs: Uncommon Grade/Dirty Dan red.jpg (turnaround; LEFT SIDE VIEW crop
# 795,95-1075,720 rot 270 + mirror, x2 -> refs/uncommon/ddn_grid.png) + Dirty Dan.jpg (3/4 photo for colours and detail).
# Upper bore muzzle face px 30, bore y 150. Scale: overall 1145 px = 366 mm -> 0.32 mm/px (hand-cannon band).
# Identity: gunmetal top barrel block with a stepped front-sight block, two long dark slots and screws; silver lower shroud
# (second, larger bore) with two olive diagonal stripes and a 2-row 21-hole vent field; olive receiver cover with circuit-line
# engraving, a mesh vent, screws and the JF mark; open-window revolver cylinder (6 flutes); exposed recoil spring; gunmetal lower
# frame with a skeleton trigger guard and hooked trigger; olive back strap, round hammer hub and spur; checkered rubber grip.
# Run: blender -b --python build_ddn.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'ddn', 'assets_uc_ddn', 'ddn.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 30, 150, 0.32
C0 = (-0.17, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(0.55, 0.72, 0.17), C0), 'side': (rel(0.0, 1.1, 0.0), C0), 'rear': (rel(-0.55, 0.66, 0.2), C0),
         'right': (rel(0.55, -0.85, 0.16), C0), 'detail': (rel(0.18, 0.24, 0.05), (-0.25, 0, 0.0))}
GROUPS = {'upper': ['Barrel', 'Shroud', 'Cover', 'Decals'], 'lower': ['Frame', 'Grip', 'Cylinder'], 'attach': ['Hammer', 'Trigger']}
HW = 11.0                                                             # barrel block / frame half width
CW = 14.0                                                             # olive cover half width
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
CYZ = Z(172); CYR = 21.5                                              # cylinder axis + radius
LBZ = Z(265)                                                          # lower bore axis

def chk_custom(nt, c):
    """diamond checkering on the grip"""
    w = nt.mul(nt.math('SINE', nt.mul(nt.add(c['x'], c['z']), 2.2)), nt.math('SINE', nt.mul(nt.sub(c['x'], c['z']), 2.2)))
    f = nt.mr(w, -0.3, 0.3)
    return dict(base=nt.mixc(f, lin('#1e201c'), lin('#2e302a')), bump=nt.mul(f, 0.2))

def materials():
    base_materials()
    M['gm'] = worn('ddn_gm', '#3a3c3e', '#303234', metal=1.0, rough=0.42, wear='#8a8e92', wear_rough=0.25, edge=1.2, patch=0.3, scratch=0.6, dirt=0.7, seed=1401)
    M['silv'] = worn('ddn_silv', '#8e9294', '#7c8082', metal=1.0, rough=0.36, wear='#c0c4c6', wear_rough=0.2, edge=1.0, patch=0.4, scratch=0.7, dirt=0.6, seed=1403)
    M['oliv'] = worn('ddn_oliv', '#4a5038', '#42482f', metal=0.0, rough=0.55, wear='#8a8c84', wear_metal=1.0, wear_rough=0.3, edge=1.3, patch=0.3, scratch=0.6, dirt=0.6, seed=1405)
    M['chk'] = worn('ddn_chk', '#25271f', metal=0.0, rough=0.8, wear='#4a4c44', wear_metal=0.0, wear_rough=0.7, edge=0.6, patch=0.3, scratch=0.2, dirt=0.5, custom=chk_custom, seed=1407)
    M['cyl'] = worn('ddn_cyl', '#2c2e32', '#24262a', metal=1.0, rough=0.38, wear='#7a7e84', wear_rough=0.22, edge=1.2, patch=0.3, scratch=0.5, dirt=0.6, seed=1409)

# ------------------------------------------------------------------ top barrel block (upper bore)
def build_barrel():
    b = prism('Barrel', cp([(40, 112), (188, 104), (192, 115), (520, 100), (540, 150), (540, 200), (40, 206)], 3), 'Y', -HW, HW)
    cs = [cyl('c', (0, 0), 5.0, X(80), X(20), 'X', 28)]
    for sgn in (1, -1):
        for x0, x1 in ((125, 362), (382, 578)):
            cs.append(box('c', X(x1), X(x0), *yy(sgn, HW - 2.2, HW + 2), Z(160), Z(128)))
    cut(b, *cs)
    parts = [mat(bevel(b, 0.7, 2), M['gm'])]
    parts.append(mat(lathe('mz', [(X(42), 4.8), (X(42), 8.2), (X(30), 8.2), (X(28), 6.8), (X(28), 4.8)], 32, (0, 0)), M['gm']))
    for sgn in (1, -1):
        for x0, x1 in ((125, 362), (382, 578)):                       # rods inside the slots
            parts.append(mat(cyl('rod', (sgn * (HW - 1.4), Z(144)), 3.2, X(x1 - 4), X(x0 + 4), 'X', 16), M['dark']))
        for x in (70, 210):
            parts.append(screw('bs', P(x, 128), 2.6, *yy(sgn, HW, HW + 0.8), M['steel']))
        kgroove(b, [(40, 175), (520, 175)], sgn, HW, 0.8, 0.6)
    parts.append(mat(bevel(box('fsb', X(190), X(40), -4, 4, Z(104), Z(96)), 0.4, 1), M['gm']))          # front sight blade
    return join('Barrel', parts)

# ------------------------------------------------------------------ lower shroud (second bore, vents, olive stripes)
SHR = [(58, 205), (165, 195), (520, 192), (520, 300), (200, 306), (195, 318), (58, 318), (40, 300), (40, 228)]
def build_shroud():
    s = prism('Shroud', cp(SHR, 4), 'Y', -HW - 1.5, HW + 1.5)
    cs = [cyl('c', (0, LBZ), 8.5, X(80), X(20), 'X', 32)]
    for sgn in (1, -1):
        for k in range(11):
            cs.append(cyl('c', P(222 + 18.5 * k, 220), 2.3, *yy(sgn, HW - 2, HW + 4), 'Y', 14))
        for k in range(10):
            cs.append(cyl('c', P(213 + 18.5 * k, 240), 2.3, *yy(sgn, HW - 2, HW + 4), 'Y', 14))
    cut(s, *cs)
    parts = [mat(bevel(s, 0.8, 2), M['silv'])]
    parts.append(mat(lathe('lmz', [(X(48), 8.4), (X(48), 13.5), (X(34), 13.5), (X(32), 11.5), (X(32), 8.4)], 36, (0, LBZ)), M['gm']))
    for sgn in (1, -1):
        for a, b2 in (((118, 205), (152, 202)), ((165, 200), (196, 198))):   # olive diagonal stripes
            parts.append(kplate([a, b2, (b2[0] - 70, 306), (a[0] - 70, 310)], sgn, HW + 1.5, 0.5, M['oliv'], ch=1))
        parts.append(kplate([(200, 290), (520, 286), (520, 300), (200, 304)], sgn, HW + 1.5, 0.6, M['gm'], ch=1))
        parts.append(kplate([(420, 262), (500, 260), (500, 276), (420, 278)], sgn, HW + 1.5, 0.6, M['gm'], ch=1))
    parts.append(mat(bevel(box('rail', X(520), X(195), -6, 6, Z(322), Z(306)), 0.5, 1), M['gm']))       # under rod
    return join('Shroud', parts)

# ------------------------------------------------------------------ olive receiver cover (window for the cylinder)
COVER = [(515, 74), (600, 56), (930, 40), (935, 70), (920, 100), (905, 100), (905, 245), (720, 250), (612, 255), (540, 255), (520, 225), (480, 185), (515, 150)]
def build_cover():
    c = prism('Cover', cp(COVER, 5), 'Y', -CW, CW)
    cut(c, box('c', X(905), X(718), -CW - 2, CW + 2, Z(246), Z(100)),
        cyl('c', (0, CYZ), CYR + 1.5, X(910), X(712), 'X', 48))
    parts = [mat(bevel(c, 1.0, 2), M['oliv'])]
    for sgn in (1, -1):
        parts.append(kplate([(608, 112), (700, 112), (700, 124), (608, 124)], sgn, CW, 0.4, M['dark'], ch=2))      # mesh vent
        for k in range(10):
            parts.append(mat(box('mv', X(612 + 9 * k + 4), X(612 + 9 * k), *yy(sgn, CW - 0.2, CW + 0.6), Z(122), Z(114)), M['gm']))
        for x, y in ((540, 210), (680, 145), (620, 210), (690, 190), (540, 100)):
            parts.append(screw('cs', P(x, y), 3.2, *yy(sgn, CW, CW + 1.0), M['steel']))
        for ln in ([(560, 175), (600, 140), (660, 140), (700, 100)], [(600, 230), (640, 190), (700, 190)], [(640, 160), (680, 220)]):
            kgroove(c, ln, sgn, CW, 0.7, 0.5)
        parts.append(mat(cyl('ring', P(620, 160), 7.0, *yy(sgn, CW - 0.1, CW + 0.4), 'Y', 28), M['dark']))
        parts.append(mat(cyl('ringi', P(620, 160), 5.6, *yy(sgn, CW - 0.1, CW + 0.5), 'Y', 28), M['oliv']))
        parts.append(kplate([(520, 70), (930, 42), (930, 50), (520, 80)], sgn, CW, 0.3, M['gm'], ch=0.5))
    parts.append(mat(bevel(box('rs', X(935), X(905), -6, 6, Z(40), Z(30)), 0.4, 1), M['gm']))           # rear sight
    cut(parts[-1], box('c', X(940), X(900), -1.6, 1.6, Z(36), Z(28)))
    return join('Cover', parts)

# ------------------------------------------------------------------ cylinder (own node, axis origin)
def build_cylinder():
    c = lathe('Cylinder', [(X(902), 0), (X(902), CYR - 2), (X(896), CYR), (X(730), CYR), (X(724), CYR - 2.5), (X(724), 0)], 48, (0, CYZ))
    cs = []
    for k in range(6):
        a = 2 * pi * k / 6 + pi / 6
        cy, cz = CYR * 0.98 * cos(a), CYZ + CYR * 0.98 * sin(a)
        cs.append(cyl('c', (cy, cz), 3.4, X(880), X(752), 'X', 16))
        cs.append(cyl('c', (CYR * 0.52 * cos(a), CYZ + CYR * 0.52 * sin(a)), 4.6, X(735), X(715), 'X', 20))
    cut(c, *cs)
    return mat(bevel(c, 0.6, 2), M['cyl'])

# ------------------------------------------------------------------ lower frame, guard, spring, back strap, hammer, grip
def build_frame():
    f = prism('Frame', cp([(540, 255), (905, 245), (945, 250), (945, 300), (900, 300), (720, 305), (700, 340), (660, 370), (630, 368), (610, 330), (560, 310), (540, 290)], 3), 'Y', -HW + 1, HW - 1)
    parts = [mat(bevel(f, 0.8, 2), M['gm'])]
    outer = [(705, 345), (720, 330), (760, 300), (900, 300), (915, 320), (912, 360), (888, 385), (720, 388), (705, 372)]
    inner = [(728, 362), (752, 342), (785, 322), (880, 318), (895, 335), (892, 358), (878, 372), (740, 375)]
    gd = prism('gd', cp(outer, 4), 'Y', -4, 4); cut(gd, prism('c', cp(inner, 3), 'Y', -6, 6))
    parts.append(mat(bevel(gd, 0.6, 2), M['gm']))
    parts.append(mat(cyl('spr', (0, Z(232)), 6.5, X(718), X(650), 'X', 20), M['steel']))
    for k in range(9):
        parts.append(mat(lathe('coil', [(X(652 + 7 * k + 4), 5.5), (X(652 + 7 * k + 4), 7.6), (X(652 + 7 * k), 7.6), (X(652 + 7 * k), 5.5)], 20, (0, Z(232))), M['steel']))
    for sgn in (1, -1):
        for x, y in ((655, 300), (690, 330), (770, 275), (860, 270)):
            parts.append(kpin((x, y), sgn, HW - 1, 2.0, M['steel']))
        parts.append(kplate([(770, 258), (900, 256), (900, 290), (770, 292)], sgn, HW - 1, 0.8, M['gm'], ch=2))
    bs = prism('bstrap', cp([(905, 100), (935, 70), (985, 100), (1085, 160), (1085, 195), (1040, 195), (960, 245), (945, 300), (905, 300)], 4), 'Y', -HW, HW)
    parts.append(mat(bevel(bs, 1.0, 2), M['oliv']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('hub', P(960, 106), 9.0, *yy(sgn, HW - 1, HW + 2.5), 'Y', 32), 0.6, 2), M['gm']))
        parts.append(screw('hs', P(960, 106), 3.0, *yy(sgn, HW + 2.5, HW + 3.2), M['steel']))
        parts.append(screw('gs', P(1040, 290), 3.4, *yy(sgn, 15.5, 16.4), M['steel']))
    return join('Frame', parts)

GRIP = [(945, 205), (1040, 195), (1075, 200), (1100, 255), (1130, 330), (1170, 430), (1165, 480), (1120, 515), (1005, 520), (995, 470), (998, 420), (968, 380), (950, 330), (940, 260)]
def build_grip():
    g = prism('Grip', smooth(PP(GRIP), 1), 'Y', -15, 15)
    parts = [mat(bevel(g, 3.0, 3), M['chk'])]
    for sgn in (1, -1):
        parts.append(kplate([(1000, 220), (1060, 215), (1080, 260), (1000, 265)], sgn, 15, 0.6, M['chk'], ch=3))
    return join('Grip', parts)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Shroud'] = build_shroud(); O['Cover'] = build_cover(); log('upper')
    O['Cylinder'] = build_cylinder()
    O['Frame'] = build_frame(); O['Grip'] = build_grip(); log('lower')
    O['Hammer'] = mat(bevel(prism('Hammer', smooth(PP([(950, 92), (985, 70), (1005, 72), (1012, 84), (995, 95), (970, 115)]), 1), 'Y', -3.5, 3.5), 0.5, 2), M['gm'])
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(850, 300), (866, 300), (870, 330), (862, 352), (848, 358), (842, 352), (854, 330)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['gm'])
    yS = CW + 0.15
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JF', 9), lambda u, v, s=sgn: (X(855) - s * u, s * yS, Z(62) + v)))
        d.append(place(text_mesh('.50 TWIN', 22), lambda u, v, s=sgn: (X(820) - s * u, s * (HW - 1 + 0.15), Z(268) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(920), 1), round(Z(30), 1))
    return finish(O, 'DirtyDan', dict(Decals='Cover'),
                  {'Trigger': P3(856, 300), 'Hammer': P3(965, 108), 'Cylinder': (X(813), 0, CYZ)})

run(build_all, 'ddn')
