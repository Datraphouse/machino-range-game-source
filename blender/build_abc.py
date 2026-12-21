# ABSOLUTE COLD - Mythic cryo marksman/sniper (frosted silver, cyan cryo cores, orange/blue stripes, wrapped leather).
# Ref: "Absolute Cold ref.jpg" left profile, flipped so the muzzle is on the left (refs/myth/abc_grid.png, x1.6).
# Part analysis (grid px):
#  barrel shroud: long tapered blade shroud 40-600 (py 150-215), front tube + wire muzzle loop 15-45, wire rod under it
#    40-160 down to py 235, truss under-rail 160-500 with triangle cut-outs, nameplate 470-600 ("SIGNAL FIRE" -> own name).
#  front block 590-720 with a wire hand-guard loop; wrapped leather foregrip 680-745 down to py 335.
#  white front receiver 700-830 (orange + blue diagonal stripes, engraved panels, cryo window 740-800).
#  main receiver 820-1180 (py 120-290): glowing cryo tube 830-950 with rings, chevron badge, side bolt knob 1010,200,
#    engraved panels; picatinny 940-1090; round optic 920-1115 (py 15-100) with cyan lenses, mount 990-1040.
#  trigger group 980-1060 (round guard hole), mag 830-960 down to py 375 with a cyan cell window.
#  skeleton stock 1180-1395: top beam with leather cheek pad, slanted leather pistol grip 1090-1180, butt plate 1350-1395.
# Mythic extras: frost crystal clusters (GlowIce*) on the shroud and stock, cryo vents, cold-glow muzzle ring.
# 1395 px ~ 1250 mm -> 0.9 mm/px.
import os, math, random
from mathutils import Vector
GID, ASSETS, GLB = 'abc', 'assets_leg_abc', 'abc.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 15, 185, 0.9
C0 = (-0.62, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx * 1.35, C0[1] + dy * 1.35, C0[2] + dz * 1.35)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrel', 'Receiver', 'Optic', 'SpinCollar', 'RecoilBolt'], 'lower': ['Lower', 'Trigger', 'Mag'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['fr'] = wornH('abc_frost', '#8c9299', '#7a8088', metal=0.95, rough=0.34, wear='#f4f8fc', edge=0.8, scratch=0.6, dirt=0.15, seed=13101)
    M['wh'] = wornH('abc_white', '#e2e4e8', '#d0d4d8', metal=0.3, rough=0.35, wear='#ffffff', edge=0.6, scratch=0.4, dirt=0.15, seed=13102)
    M['gm'] = wornH('abc_gm', '#3c4046', '#30343a', metal=1.0, rough=0.3, wear='#c8ccd4', edge=0.8, scratch=0.6, dirt=0.3, seed=13103)
    M['dk'] = wornH('abc_dk', '#1c1e22', '#16181c', metal=0.6, rough=0.45, wear='#60646c', edge=0.6, seed=13104)
    M['lea'] = wornH('abc_lea', '#7a5634', '#684628', metal=0.0, rough=0.7, wear='#b08860', edge=0.7, scratch=0.4, dirt=0.4, seed=13105)
    M['org'] = wornH('abc_org', '#d08a30', '#b87420', metal=0.2, rough=0.4, wear='#f8c888', edge=0.6, seed=13106)
    M['blu'] = wornH('abc_blu', '#2a4c88', '#203e70', metal=0.3, rough=0.4, wear='#7090c8', edge=0.6, seed=13107)
    M['stl'] = wornH('abc_stl', '#8a8e94', '#7a7e84', metal=1.0, rough=0.22, wear='#e8eaee', edge=0.6, scratch=0.6, seed=13108)
    energy('ice', '#7ff4ff', 6.0)
    M['lens'] = wornH('abc_lens', '#1a3040', '#14283a', metal=0.6, rough=0.05, wear='#5a8aa0', edge=0.2, seed=13109)

GL = []; LENS = []; BOLT = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        (GL if (o.data.materials and o.data.materials[0] == M['ice']) else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.6, ch=0.6): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def ring(a, b, r, zc, m, seg=24): return mat(bevel(plathe('rg', [(X(a), 0), (X(a), r), (X(b), r), (X(b), 0)], seg, Z(zc)), 0.4, 1), m)
def wire(pts, y, m, r=2.2, n=8): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def CUTT(ob, pts, hw=60): through(ob, pts, ch=0.6, hw=hw)

def crystals(cx, cy, y, n, seed, size=1.0, up=True):
    """mythic frost crystal cluster: elongated hex prisms fanning out of a surface point (Glow -> lit cyan in game)"""
    R = random.Random(seed); out = []
    for i in range(n):
        L = size * R.uniform(7, 16); r = size * R.uniform(1.3, 2.6)
        a = R.uniform(-0.9, 0.9) + (0 if up else math.pi); b = R.uniform(-0.5, 0.5)
        d = Vector((math.sin(a) * 0.7, math.sin(b) * 0.6 * (1 if y >= 0 else -1) + (0.5 if y > 0 else -0.5 if y < 0 else 0), math.cos(a))).normalized()
        p0 = Vector((X(cx) + R.uniform(-3, 3), y, Z(cy) + R.uniform(-2, 2)))
        out.append(mat(tube_path('ice', [p0, p0 + d * L * 0.75, p0 + d * L], r, M['ice'], 6), M['ice']))
    return out

def build_barrel():
    st = ostep(40, 120, 160, 212, 18.0, 14, 14, 19.0, 158, 212) + ostep(120, 470, 158, 212, 19.0, 15, 15, 21.0, 152, 214) + ostep(470, 600, 152, 214, 21.0, 16, 14, 23.0, 150, 220)
    b = oloft('Barrel', st, crown=0.7, sh=0.5)
    for x in range(180, 470, 46):                     # fuller grooves along the blade shroud
        for sg in (1, -1): cut(b, gbox('fg', X(x + 34), X(x), sg * 15.5, sg * 40.0, Z(178), Z(172)))
    parts = [mat(b, M['fr'])]
    parts.append(mat(bevel(plathe('tb', [(X(15), 0), (X(15), 9.0), (X(22), 18.0), (X(45), 18.0), (X(48), 14.0), (X(48), 0)], 16, Z(185)), 0.5, 1), M['stl']))
    parts.append(mat(plathe('bore', [(X(12), 0), (X(12), 6.0), (X(16), 6.0), (X(16), 0)], 16, Z(185)), M['dk']))
    parts.append(mat(plathe('GlowMz', [(X(13), 6.2), (X(13), 8.6), (X(16), 8.6), (X(16), 6.2)], 24, Z(185)), M['ice']) if False else None)
    # muzzle wire loop + under rod
    parts.append(wire([(38, 160), (28, 165), (24, 195), (30, 232), (42, 236), (46, 200), (42, 162), (38, 160)], 0.0, M['stl'], 2.0))
    parts.append(wire([(44, 232), (90, 228), (160, 205)], 13.0, M['stl'], 2.0)); parts.append(wire([(44, 232), (90, 228), (160, 205)], -13.0, M['stl'], 2.0))
    # truss under-rail with triangle windows
    tr = cprism('tr', cp([(160, 205), (500, 205), (500, 226), (170, 226)], 3), 12.0, 2.5)
    for k, x in enumerate(range(180, 490, 34)):
        tri = [(x, 222), (x + 26, 222), (x + 13, 209)] if k % 2 == 0 else [(x, 209), (x + 26, 209), (x + 13, 222)]
        CUTT(tr, tri)
    parts.append(mat(bevel(tr, 0.4, 1), M['gm']))
    for sgn in (1, -1):
        # nameplate blade
        parts.append(PL([(470, 177), (600, 175), (600, 198), (470, 197), (455, 187)], sgn, 21.0, M['gm'], 2.2, 1.0))
        parts += dstamp(['ABSOLUTE COLD'], 535, 186, sgn, 23.0, 100.0, M['wh'])
        for (x, y) in ((230, 166), (270, 166), (230, 207), (500, 166), (500, 207)):
            parts.append(mat(bevel(cyl('bs', P(x, y), 3.2, *yy(sgn, 16.0, 21.6), 'Y', 12), 0.3, 1), M['stl']))
        # frost engraving rails on the shroud
        parts.append(PL([(130, 196), (450, 194), (450, 200), (130, 202)], sgn, 18.6, M['stl'], 1.9, 0.4))
    # mythic frost: crystals crusting the shroud top + glowing cryo vent slots
    for k, x in enumerate((90, 210, 330, 430)): parts += crystals(x, 156, 0.0, 6, 500 + k, 1.8)
    for x in range(260, 440, 30):
        for sg in (1, -1): parts.append(mat(gbox('GlowVent', X(x + 18), X(x), sg * 18.4, sg * 19.8, Z(206), Z(202)), M['ice']))
    return J('Barrel', parts)

def build_receiver():
    st = (ostep(590, 700, 150, 226, 24.0, 16, 12, 26.0, 140, 230) + ostep(700, 830, 128, 246, 27.0, 20, 14, 30.0, 122, 246)
          + ostep(830, 1180, 122, 290, 31.0, 22, 14, 29.0, 128, 240))
    r = oloft('Receiver', st, crown=0.68, sh=0.5)
    pocket(r, rrect(835, 165, 952, 222, 10), 31.0, depth=7.0, sides=(1, -1), ch=0.6)
    pocket(r, rrect(742, 165, 802, 214, 8), 29.0, depth=5.0, sides=(1, -1), ch=0.5)
    parts = [mat(r, M['fr'])]
    for sgn in (1, -1):
        # white front shell with the orange + blue diagonal stripes
        parts.append(PL([(700, 128), (830, 122), (830, 160), (812, 246), (720, 246), (700, 226)], sgn, 29.6, M['wh'], 1.9, 1.2))
        parts.append(PL([(752, 128), (770, 128), (742, 246), (724, 246)], sgn, 31.4, M['org'], 0.8, 0.2))
        parts.append(PL([(776, 128), (790, 128), (762, 246), (748, 246)], sgn, 31.4, M['blu'], 0.8, 0.2))
        # engraved panels (raised steel tiles with a chamfered border)
        for pts in ([(840, 228), (960, 228), (960, 282), (840, 282)], [(960, 140), (1180, 136), (1180, 160), (960, 162)], [(1060, 170), (1170, 170), (1170, 230), (1060, 230)]):
            parts.append(PL(pts, sgn, 31.2, M['gm'], 2.2, 1.2))
        for y in (236, 248, 260, 272):
            parts.append(PL([(848, y), (952, y), (952, y + 5), (848, y + 5)], sgn, 33.4, M['stl'], 0.6, 0.1))
        # chevron badge + bolt knob
        parts.append(PL([(960, 166), (996, 166), (978, 186)], sgn, 33.0, M['blu'], 1.0, 0.2))
        BOLT.append(mat(bevel(cyl('bk', P(1010, 200), 9.0, *yy(sgn, 29.0, 38.0), 'Y', 16), 0.6, 1), M['stl']))
        BOLT.append(mat(bevel(cyl('bk2', P(1010, 200), 5.0, *yy(sgn, 37.0, 41.0), 'Y', 12), 0.4, 1), M['gm']))
        for (x, y) in ((712, 140), (712, 230), (1170, 145), (1170, 225), (850, 150)):
            parts.append(mat(bevel(cyl('rs', P(x, y), 3.5, *yy(sgn, 25.0, 32.6), 'Y', 12), 0.3, 1), M['stl']))
        # glowing cryo tube inside the side window: core + raised rings
        parts.append(mat(gbox('GlowCore', X(950), X(838), sgn * 23.5, sgn * 25.5, Z(218), Z(168)), M['ice']))
        for x in (868, 890, 912): parts.append(mat(bevel(gbox('cr', X(x + 8), X(x), sgn * 24.0, sgn * 30.4, Z(220), Z(166)), 0.4, 1), M['gm']))
        parts.append(mat(gbox('GlowCore2', X(800), X(744), sgn * 22.5, sgn * 24.5, Z(212), Z(167)), M['ice']))
    # front block wire hand guard loop
    parts.append(wire([(610, 165), (700, 160), (720, 225), (690, 236), (610, 236)], 30.0, M['stl'], 2.2))
    parts.append(wire([(610, 165), (700, 160), (720, 225), (690, 236), (610, 236)], -30.0, M['stl'], 2.2))
    # picatinny rail
    rl = oloft('rl', ostep(940, 1095, 110, 124, 15.0, 3, 1), crown=0.8)
    for x in range(948, 1090, 14): cut(rl, gbox('rt', X(x + 7), X(x), -20.0, 20.0, Z(115), Z(108)))
    parts.append(mat(rl, M['dk']))
    parts += crystals(705, 128, 0.0, 5, 611, 1.6)
    return J('Receiver', parts)

def build_optic():
    zc = 55
    o = plathe('Optic', [(X(925), 0), (X(925), 34.0), (X(930), 38.0), (X(980), 38.0), (X(985), 30.0), (X(1060), 30.0), (X(1065), 38.0), (X(1112), 38.0), (X(1116), 34.0), (X(1116), 0)], 12, Z(zc))
    cut(o, plathe('oh', [(X(918), 0), (X(918), 27.0), (X(940), 27.0), (X(940), 0)], 24, Z(zc)))
    cut(o, plathe('oh2', [(X(1104), 0), (X(1104), 27.0), (X(1124), 27.0), (X(1124), 0)], 24, Z(zc)))
    parts = [mat(bevel(o, 0.5, 1), M['gm'])]
    LENS.append(mat(plathe('OpticLens', [(X(936), 0), (X(936), 27.2), (X(939), 27.2), (X(939), 0)], 24, Z(zc)), M['lens']))
    LENS.append(mat(plathe('OpticLensR', [(X(1103), 0), (X(1103), 27.2), (X(1106), 27.2), (X(1106), 0)], 24, Z(zc)), M['lens']))
    parts.append(mat(plathe('GlowLensF', [(X(932), 22.0), (X(932), 27.2), (X(934), 27.2), (X(934), 22.0)], 24, Z(zc)), M['ice']))
    parts.append(mat(plathe('GlowLensR', [(X(1106), 22.0), (X(1106), 27.2), (X(1108), 27.2), (X(1108), 22.0)], 24, Z(zc)), M['ice']))
    for x in (980, 1058): parts.append(ring(x, x + 8, 40.0, zc, M['stl']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('ot', P(1020, zc), 16.0, *yy(sgn, 28.0, 40.0), 'Y', 20), 0.6, 1), M['dk']))
        parts.append(mat(gbox('GlowTurret', X(1028), X(1012), sgn * 40.0, sgn * 41.0, Z(zc + 2), Z(zc - 2)), M['ice']))
        parts.append(mat(gbox('GlowTurret2', X(1021), X(1019), sgn * 40.0, sgn * 41.0, Z(zc + 8), Z(zc - 8)), M['ice']))
        for x in (948, 1094): parts.append(mat(bevel(cyl('od', P(x, zc), 4.0, *yy(sgn, 35.0, 39.0), 'Y', 12), 0.3, 1), M['ice']) if False else mat(gbox('GlowDot', X(x + 3), X(x - 3), sgn * 37.5, sgn * 38.6, Z(zc + 3), Z(zc - 3)), M['ice']))
    mt = cprism('om', cp([(990, 92), (1045, 92), (1050, 112), (985, 112)], 4), 14.0, 4.0)
    CUTT(mt, rrect(1002, 97, 1033, 106, 3))
    parts.append(mat(bevel(mt, 0.4, 1), M['fr']))
    for sgn in (1, -1): parts.append(mat(bevel(cyl('oms', P(1018, 104), 4.0, *yy(sgn, 12.0, 17.0), 'Y', 12), 0.3, 1), M['stl']))
    return J('Optic', parts)

def build_collar():
    """finned cryo turbine collar round the barrel (spins in game)"""
    parts = [mat(bevel(plathe('col', [(X(605), 26.0), (X(605), 30.0), (X(612), 33.0), (X(648), 33.0), (X(655), 30.0), (X(655), 26.0)], 16, Z(185)), 0.5, 1), M['stl'])]
    for k in range(8):
        a = 2 * math.pi * k / 8
        f = gbox('fin', X(650), X(610), -1.6, 1.6, 30.0, 41.0)
        zc = Z(185); ca, sa = math.cos(a), math.sin(a)
        for v in f.data.vertices:
            y, z = v.co.y, v.co.z
            v.co.y, v.co.z = y * ca - z * sa, y * sa + z * ca + zc
        f.data.update()
        parts.append(mat(bevel(f, 0.4, 1), M['gm']))
    return join('SpinCollar', [p for p in parts if p])

def build_lower():
    fg = cprism('Lower', cp([(680, 226), (745, 226), (742, 300), (736, 332), (700, 336), (690, 300)], 14), 20.0, 13.0)
    parts = [mat(bevel(fg, 0.7, 1), M['lea'])]
    for sgn in (1, -1):
        for y in range(240, 330, 14): parts.append(PL([(684, y), (742, y - 4), (742, y + 3), (686, y + 7)], sgn, 19.6, M['lea'], 1.9, 0.6))
    parts.append(mat(bevel(cprism('fgc', cp([(676, 222), (750, 222), (750, 232), (676, 232)], 2), 22.0, 2.0), 0.4, 1), M['stl']))
    # trigger housing with the round guard
    tg = cprism('tg', cp([(960, 240), (1090, 240), (1080, 300), (1000, 305), (965, 290)], 14), 22.0, 13.0)
    CUTT(tg, [(992 + 18 * math.cos(a * math.pi / 8), 268 + 18 * math.sin(a * math.pi / 8)) for a in range(16)])
    parts.append(mat(bevel(tg, 0.6, 1), M['gm']))
    for sgn in (1, -1): parts.append(mat(bevel(cyl('tp', P(1050, 260), 4.0, *yy(sgn, 19.0, 23.6), 'Y', 12), 0.3, 1), M['stl']))
    return J('Lower', parts)

def build_mag():
    m = cprism('Mag', cp([(832, 280), (962, 280), (962, 372), (832, 372)], 14), 21.0, 13.0)
    pocket(m, rrect(925, 288, 952, 342, 6), 21.0, depth=4.0, sides=(1, -1), ch=0.5)
    parts = [mat(bevel(m, 0.5, 1), M['gm'])]
    for sgn in (1, -1):
        parts.append(mat(gbox('GlowCell', X(950), X(927), sgn * 16.0, sgn * 17.6, Z(340), Z(290)), M['ice']))
        for y in range(292, 366, 10): parts.append(PL([(840, y), (915, y), (915, y + 5), (840, y + 5)], sgn, 20.4, M['dk'], 1.9, 0.4))
    parts.append(mat(bevel(cprism('mb', cp([(828, 362), (966, 362), (966, 378), (828, 378)], 4), 23.0, 3.0), 0.4, 1), M['stl']))
    return J('Mag', parts)

def build_stock():
    s = cprism('Stock', cp([(1170, 145), (1385, 152), (1398, 170), (1395, 320), (1380, 332), (1345, 332), (1340, 300),
                             (1180, 300), (1150, 340), (1120, 372), (1088, 368), (1100, 300), (1100, 250), (1170, 235)], 26), 36.0, 24.0)
    CUTT(s, [(1190, 240), (1340, 240), (1345, 290), (1190, 290)])
    parts = [mat(bevel(s, 0.6, 1), M['fr'])]
    for sgn in (1, -1):
        parts.append(PL([(1200, 158), (1285, 158), (1285, 228), (1200, 228)], sgn, 35.4, M['lea'], 2.4, 1.4))
        parts.append(PL([(1300, 165), (1360, 165), (1360, 225), (1300, 225)], sgn, 35.4, M['gm'], 1.9, 1.0))
        parts.append(PL([(1100, 300), (1170, 300), (1135, 362), (1108, 362)], sgn, 35.4, M['lea'], 2.6, 1.2))
        for y in range(310, 360, 12): parts.append(PL([(1104, y), (1160, y - 2), (1150, y + 4), (1106, y + 6)], sgn, 37.6, M['lea'], 0.8, 0.2))
        parts.append(PL([(1360, 160), (1396, 172), (1394, 325), (1360, 325)], sgn, 35.4, M['gm'], 2.0, 0.8))
        for (x, y) in ((1210, 170), (1275, 216), (1375, 190), (1375, 300)): parts.append(mat(bevel(cyl('ss', P(x, y), 3.5, *yy(sgn, 33.0, 39.0), 'Y', 12), 0.3, 1), M['stl']))
    parts.append(mat(bevel(cprism('bp', cp([(1392, 160), (1408, 165), (1408, 330), (1392, 334)], 3), 38.0, 3.0), 0.5, 1), M['dk']))
    parts += crystals(1320, 330, 0.0, 6, 777, 1.8, up=False)
    parts += crystals(1240, 148, 0.0, 5, 778, 1.6)
    return J('Stock', parts)
TRG = [(990, 255), (1000, 255), (1004, 282), (994, 290), (988, 286), (994, 275)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic(); O['Lower'] = build_lower()
    O['Mag'] = build_mag(); O['Stock'] = build_stock()
    O['GlowIce'] = join('GlowIce', GL)
    O['RecoilBolt'] = join('RecoilBolt', BOLT)
    O['SpinCollar'] = build_collar()
    O['OpticLens'] = join('OpticLens', LENS)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['stl'])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(995, 260), 'Mag': P3(897, 280), 'RecoilBolt': P3(1010, 200), 'SpinCollar': P3(630, 185)})

run(build_all, 'abc')
