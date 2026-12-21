# WOODCOCKA battle rifle (Uncommon Grade). Ref: Uncommon Grade/Woodcocka.jpg (front-left 3/4; sheared y' = y + 0.036 x, columns
# squashed about y 385 by 1.0 -> 1.15 over x/1300, crop 0,150 -> refs/uncommon/wdc_grid.png). Muzzle px 15, bore y 250, 1335 px -> 908 mm.
# Identity: twin-slot muzzle brake; slate M-lok handguard with three slot rows; slate front armour with a short side rail and a
# diagonal rear edge; olive receiver with a recessed display/button panel, a long side slot and round charging knob; under-barrel
# secondary tube; olive lower handguard with a dark grip pad and bottom rail; holographic optic with a blue lens; dark box mag;
# lower frame loop with a triangular hole running into a raked pistol grip; olive stock with ribbed underside and a dark butt pad.
# Original marks (third-party text/emblem replaced): gear badge, "JF FOUNDRY ARMS // SER 778124", "WOODCOCKA JF-WDC-5".
import os
GID, ASSETS, GLB = 'wdc', 'assets_uc_wdc', 'wdc.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'gun2_common.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'form3d.py'), encoding='utf8').read())

PX0, PY0, MMPX = 15, 250, 0.68
C0 = (-0.45, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.6, 0.0), C0), 'hero': (rel(1.25, 1.6, 0.42), C0),
         'q_front_hi': (rel(1.35, 1.2, 0.95), C0), 'q_rear_hi': (rel(-1.4, 1.1, 1.05), C0),
         'q_front_low': (rel(1.3, -1.4, -0.55), C0), 'q_rear_right': (rel(-1.3, -1.55, 0.45), C0),
         'front': (rel(2.8, 0.0, 0.0), C0), 'rear': (rel(-2.8, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.8), C0), 'under': (rel(0.0, 0.002, -2.8), C0)}
GROUPS = {'upper': ['Brake', 'Guard', 'Front', 'Receiver', 'Rail', 'Optic', 'Decals'], 'lower': ['Sub', 'Lower', 'Frame', 'Grip', 'Stock', 'Pad'],
          'attach': ['Mag', 'Trigger', 'Knob']}
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
OZ = Z(150)
HR = 26.0

def materials():
    base_materials()
    M['ol'] = worn('wdc_ol', '#5a5e47', '#52563f', metal=0.3, rough=0.5, wear='#b6b8a8', wear_rough=0.3, edge=1.5, patch=0.5, scratch=0.8, dirt=0.5, seed=3701)
    M['sl'] = worn('wdc_sl', '#59626c', '#525a64', metal=0.45, rough=0.44, wear='#b4bcc4', wear_rough=0.28, edge=1.5, patch=0.4, scratch=0.8, dirt=0.5, seed=3703)
    M['gm'] = worn('wdc_gm', '#45474a', '#3c3e41', metal=1.0, rough=0.4, wear='#a8aaae', wear_rough=0.22, edge=1.3, patch=0.5, scratch=0.6, dirt=0.6, seed=3705)
    M['pol'] = worn('wdc_pol', '#2a2c2e', '#25272a', metal=0.0, rough=0.62, wear='#5a5e62', wear_metal=0.0, wear_rough=0.5, edge=0.9, patch=0.3, scratch=0.4, dirt=0.6, seed=3707)
    M['stip'] = worn('wdc_stip', '#25282a', metal=0.0, rough=0.86, wear='#5a5f63', wear_metal=0.0, wear_rough=0.7, edge=0.6, patch=0.3, scratch=0.2, dirt=0.5, seed=3709)
    M['blue'] = simple('wdc_blue', '#2a5cc8', 0.05, emit='#1838a0')
    M['blue'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0.6
    M['wh'] = simple('wdc_white', '#e0e2e2', 0.5)
    M['led'] = simple('wdc_led', '#60ff70', 0.3, emit='#40ff50')

# ------------------------------------------------------------------ muzzle, handguard, front armour, sub tube
def build_brake():
    b = tprism('Brake', cp([(15, 222), (140, 222), (140, 280), (15, 280)], 3), 13.0, top=5, bot=5, ends=2)
    for sgn in (1, -1):
        for x0 in (40, 82):
            pocket(b, [(x0, 232), (x0 + 26, 232), (x0 + 26, 268), (x0, 268)], 13.0, depth=6.0, sides=(sgn,), ch=9)
    cut(b, cyl('c', (0, 0), 5.5, X(150), X(5), 'X', 24))
    for x0 in (22, 30):
        cut(b, box('c', X(x0 + 4), X(x0), -16, 16, Z(234), Z(228)))
    parts = [mat(bevel(b, 0.6, 2), M['gm'])]
    parts.append(mat(cyl('brl', (0, 0), 9.0, X(150), X(130), 'X', 24), M['gm']))
    return join('Brake', parts)

def build_guard():
    g = tprism('Guard', cp([(140, 205), (162, 185), (370, 185), (370, 303), (150, 303), (140, 290)], 5), 23.0, top=16, bot=12, ends=8)
    for row, (y0, y1) in enumerate(((198, 214), (227, 244), (258, 274), (286, 298))):
        n = (4, 4, 4, 3)[row]
        for k in range(n):
            x0 = 178 + 48 * k + (24 if row % 2 else 0)
            if x0 + 36 > 360: continue
            cut(g, _flat_prism('c', cp([(x0, y0), (x0 + 36, y0), (x0 + 36, y1), (x0, y1)], 7), 'Y', -40, 40))
    cut(g, cyl('c', (0, 0), 11.0, X(380), X(130), 'X', 24))
    parts = [mat(bevel(g, 0.8, 2), M['sl'])]
    parts.append(mat(cyl('brl2', (0, 0), 9.0, X(370), X(140), 'X', 24), M['gm']))
    t = tprism('gtop', cp([(165, 178), (365, 178), (365, 188), (165, 188)], 2), 10.0, top=2, bot=0, ends=1)
    for k in range(10):
        cut(t, box('c', X(172 + 19 * k + 8), X(172 + 19 * k), -12, 12, Z(184), Z(170)))
    parts.append(mat(bevel(t, 0.4, 1), M['gm']))
    return join('Guard', parts)

def build_front():
    f = tprism('Front', cp([(355, 180), (552, 180), (625, 300), (355, 300)], 5), 28.0, top=20, bot=10, ends=9)
    pocket(f, [(380, 232), (540, 232), (556, 256), (380, 256)], 28.0, depth=2.5, ch=4)
    parts = [mat(bevel(f, 1.0, 2), M['sl'])]
    for sgn in (1, -1):
        r = _flat_prism('sr', cp([(365, 252), (465, 252), (465, 274), (365, 274)], 3), 'Y', *yy(sgn, 27.5, 33.0))
        for k in range(5):
            cut(r, box('c', X(378 + 18 * k + 8), X(378 + 18 * k), *yy(sgn, 31, 36), Z(276), Z(250)))
        parts.append(mat(bevel(r, 0.4, 1), M['gm']))
        for x in (372, 458):
            parts.append(kpin((x, 263), sgn, 33.0, 2.2, M['steel']))
        for x, y in ((380, 192), (540, 192)):
            parts.append(kpin((x, y), sgn, 28.0, 1.8, M['steel']))
    return join('Front', parts)

def build_sub():
    s = lathe('Sub', [(X(250), 0), (X(250), 8.5), (X(256), 10.5), (X(368), 10.5), (X(368), 0)], 24, (0, Z(335)))
    cut(s, cyl('c', (0, Z(335)), 4.5, X(370), X(240), 'X', 20))
    for k in range(4):
        cut(s, box('c', X(262 + 12 * k + 5), X(262 + 12 * k), -14, 14, Z(339), Z(331)))
    parts = [mat(bevel(s, 0.4, 1), M['gm'])]
    parts.append(mat(lathe('col', [(X(300), 0), (X(300), 12.5), (X(312), 12.5), (X(312), 0)], 24, (0, Z(335))), M['gm']))
    return join('Sub', parts)

# ------------------------------------------------------------------ receiver, rail, optic
REC = [(540, 184), (1150, 186), (1150, 300), (625, 300)]
def build_receiver():
    r = tprism('Receiver', cp([(540, 184), (1150, 186), (1150, 304), (560, 304)], 5), HR, top=20, bot=11, ends=9)
    pocket(r, [(725, 234), (866, 234), (866, 262), (725, 262)], HR, depth=4.0, ch=7)
    pocket(r, [(994, 245), (1122, 245), (1122, 256), (994, 256)], HR, depth=4.5, ch=4)
    parts = [mat(bevel(r, 1.0, 2), M['ol'])]
    for sgn in (1, -1):
        parts.append(kplate([(625, 300), (640, 214), (700, 196), (1000, 196), (1000, 214), (720, 218), (676, 300)], sgn, HR, 1.6, M['ol'], ch=3))
        for i, x in enumerate((740, 760, 780)):
            parts.append(mat(bevel(cyl('bt', P(x, 248), 4.0, *yy(sgn, HR - 4, HR - 1.5), 'Y', 16), 0.3, 1), M['gm']))
        parts.append(mat(_flat_prism('scr', cp([(800, 240), (850, 240), (850, 256), (800, 256)], 1), 'Y', *yy(sgn, HR - 4, HR - 3.4)), M['glass']))
        for x, y in ((680, 284), (900, 284), (1130, 206), (1130, 290)):
            parts.append(kpin((x, y), sgn, HR, 2.0, M['steel']))
        parts.append(kplate([(1110, 206), (1140, 206), (1140, 236), (1110, 236)], sgn, HR, 3.0, M['gm'], ch=2))
    return join('Receiver', parts)

def build_rail():
    r = tprism('Rail', cp([(365, 168), (1060, 170), (1060, 186), (365, 184)], 2), 11.0, top=3, bot=0, ends=1.5)
    for k in range(34):
        cut(r, box('c', X(378 + 20 * k + 9), X(378 + 20 * k), -13, 13, Z(176), Z(160)))
    parts = [mat(bevel(r, 0.4, 1), M['gm'])]
    rs = tprism('rsight', cp([(1022, 176), (1046, 160), (1064, 160), (1066, 186), (1022, 186)], 2), 9.0, top=2, bot=0, ends=1)
    parts.append(mat(bevel(rs, 0.4, 1), M['gm']))
    return join('Rail', parts)

def build_optic():
    o = tprism('Optic', cp([(866, 176), (876, 124), (892, 104), (974, 104), (992, 118), (1012, 148), (1012, 176)], 4), 19.0, top=7, bot=0, ends=5)
    cut(o, box('c', X(1020), X(860), -13, 13, OZ - 14, OZ + 16))
    parts = [mat(bevel(o, 0.6, 1), M['ol'])]
    parts.append(mat(bevel(tprism('base', cp([(862, 174), (1016, 174), (1016, 186), (862, 186)], 2), 15.0, top=2, bot=0, ends=2), 0.5, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('kn', P(992, 160), 5.0, *yy(sgn, 17, 22), 'Y', 18), 0.4, 1), M['gm']))
        parts.append(kplate([(900, 112), (970, 112), (970, 132), (900, 132)], sgn, 19.0, 1.4, M['ol'], ch=3))
    parts.append(mat(box('chev', X(944), X(932), -0.6, 0.6, OZ + 18, OZ + 22), M['led']))
    return join('Optic', parts)

# ------------------------------------------------------------------ lower, frame, grip, mag, stock
def build_lower():
    l = tprism('Lower', cp([(362, 300), (720, 300), (720, 372), (430, 376), (362, 352)], 5), 25.0, top=2, bot=14, ends=8)
    parts = [mat(bevel(l, 1.0, 2), M['ol'])]
    for sgn in (1, -1):
        parts.append(kplate([(432, 322), (590, 322), (602, 334), (602, 368), (432, 370)], sgn, 25.0, 2.6, M['pol'], ch=5))
    r = tprism('lr', cp([(432, 372), (600, 372), (600, 384), (432, 384)], 2), 9.0, top=0, bot=2, ends=1)
    for k in range(8):
        cut(r, box('c', X(442 + 19 * k + 8), X(442 + 19 * k), -11, 11, Z(390), Z(378)))
    parts.append(mat(bevel(r, 0.4, 1), M['gm']))
    return join('Lower', parts)

FRAME = [(700, 300), (992, 300), (1020, 398), (1112, 396), (1114, 424), (944, 464), (896, 464), (722, 336), (700, 336)]
def build_frame():
    f = tprism('Frame', cp(FRAME, 6), 15.0, top=1, bot=8, ends=8)
    through(f, [(908, 316), (980, 316), (1006, 402), (952, 408)], ch=6)
    parts = [mat(bevel(f, 0.8, 2), M['ol'])]
    for sgn in (1, -1):
        parts.append(kplate([(880, 420), (930, 420), (936, 456), (900, 456)], sgn, 15.0, 1.2, M['stip'], ch=3))
        parts.append(kplate([(760, 330), (790, 330), (850, 380), (850, 400), (820, 400), (760, 352)], sgn, 15.0, 1.6, M['ol'], ch=3))
        for x, y in ((720, 316), (880, 320)):
            parts.append(kpin((x, y), sgn, 15.0, 2.0, M['steel']))
    return join('Frame', parts)

def build_grip():
    g = tprism('Grip', smooth(PP([(990, 302), (1072, 302), (1094, 360), (1108, 400), (1030, 402), (1006, 352)]), 2), 15.5, top=1, bot=4, ends=8)
    parts = [mat(bevel(g, 1.0, 2), M['pol'])]
    for sgn in (1, -1):
        parts.append(kplate([(1040, 316), (1072, 316), (1092, 380), (1060, 392)], sgn, 15.5, 1.2, M['stip'], ch=4))
    return join('Grip', parts)

def build_mag():
    m = tprism('Mag', cp([(718, 330), (862, 330), (862, 480), (718, 480)], 5), 14.0, top=0, bot=6, ends=7)
    for sgn in (1, -1):
        for k in range(3):
            kgroove(m, [(730 + 40 * k, 360), (730 + 40 * k, 460)], sgn, 14.0, 2.0, 1.0)
    parts = [mat(bevel(m, 0.8, 2), M['pol'])]
    parts.append(mat(bevel(box('mb', X(866), X(714), -16, 16, Z(486), Z(474)), 0.8, 1), M['gm']))
    return join('Mag', parts)

def build_stock():
    s = tprism('Stock', cp([(1148, 188), (1290, 186), (1290, 330), (1222, 300), (1205, 268), (1148, 300)], 6), 21.0, top=16, bot=12, ends=10)
    parts = [mat(bevel(s, 1.0, 2), M['ol'])]
    for sgn in (1, -1):
        pocket(s, [(1180, 214), (1270, 214), (1270, 236), (1180, 236)], 21.0, depth=3.0, sides=(sgn,), ch=4)
        for k in range(7):
            parts.append(kplate([(1220 + 10 * k, 290 + 4 * k), (1226 + 10 * k, 292 + 4 * k), (1226 + 10 * k, 300 + 4 * k), (1220 + 10 * k, 298 + 4 * k)], sgn, 21.0, 1.6, M['ol'], ch=0.5))
        parts.append(kplate([(1166, 248), (1208, 248), (1208, 262), (1166, 262)], sgn, 21.0, 1.2, M['gm'], ch=2))
    parts.append(mat(bevel(tprism('lever', cp([(1170, 214), (1188, 206), (1194, 236), (1176, 240)], 2), 23.5, top=1, bot=1, ends=1), 0.4, 1), M['gm']))
    parts.append(mat(bevel(tprism('qd', cp([(1150, 172), (1172, 172), (1172, 188), (1150, 188)], 2), 6.0, top=1, bot=0, ends=1), 0.4, 1), M['gm']))
    return join('Stock', parts)

def build_pad():
    p = tprism('Pad', smooth(PP([(1288, 176), (1330, 172), (1346, 184), (1346, 336), (1334, 346), (1288, 340)]), 2), 22.0, top=10, bot=10, ends=9)
    parts = [mat(bevel(p, 1.0, 2), M['pol'])]
    for sgn in (1, -1):
        for k in range(6):
            kgroove(p, [(1300, 200 + 24 * k), (1340, 200 + 24 * k)], sgn, 22.0, 1.6, 1.0)
    parts.append(mat(bevel(tprism('sp', cp([(1280, 184), (1292, 184), (1292, 332), (1280, 332)], 2), 22.6, top=4, bot=4, ends=1), 0.4, 1), M['gm']))
    return join('Pad', parts)

def build_all():
    materials()
    O = {}
    O['Brake'] = build_brake(); O['Guard'] = build_guard(); O['Front'] = build_front(); O['Sub'] = build_sub(); log('front')
    O['Receiver'] = build_receiver(); O['Rail'] = build_rail(); O['Optic'] = build_optic(); log('upper')
    O['OpticLens'] = mat(box('OpticLens', X(904), X(902), -13, 13, OZ - 14, OZ + 16), M['blue'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.5, X(960.2), X(959.8), 'X', 12), M['dot'])])
    O['Lower'] = build_lower(); O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['Stock'] = build_stock(); O['Pad'] = build_pad(); log('lower')
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(976, 310), (990, 310), (994, 330), (986, 348), (978, 346), (982, 330)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['gm'])
    k = cyl('Knob', P(1007, 251), 8.0, HR - 2, HR + 6, 'Y', 24)
    k2 = cyl('Knob', P(1007, 251), 8.0, -HR - 6, -HR + 2, 'Y', 24)
    O['Knob'] = join('Knob', [mat(bevel(k, 0.6, 1), M['gm']), mat(bevel(k2, 0.6, 1), M['gm'])])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JF FOUNDRY ARMS // SER 778124', 70), lambda u, v, s=sgn: (X(728) - s * u, s * (HR + 0.15), Z(278) + v)))
        d.append(place(text_mesh('WOODCOCKA JF-WDC-5', 56), lambda u, v, s=sgn: (X(1010) - s * u, s * (HR + 0.15), Z(232) + v)))
        d.extend(gear_badge(645, 250, sgn, HR + 1.7, 15.0, M['decal']))
    for o in d:
        if not o.data.materials: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(960), 1), round(OZ, 1))
    return finish(O, 'Woodcocka', dict(Decals='Receiver', OpticLens='Optic', OpticDot='Optic'), {'Trigger': P3(980, 310), 'Mag': P3(790, 330), 'Knob': P3(1007, 251)})

run(build_all, 'wdc')
