# BEAM OF KELPA-67 - Mythic "Son of Uranus" planetary-core beam rifle (aurora-purple iridescent chassis, gold filigree,
# glowing cyan sphere core, black receiver, worn steel mag).  Ref: "Beam of Kelpa-67 ref.jpg" left profile (refs/myth/bok_grid.png x1.6).
#  upper shroud 15-760 (py 110-190) sweeping into a high arched fin 600-1000 (py 55-175, open window 700-960);
#  barrel tube 50-600 (py 200-245) with a cyan vent strip 340-580; lower chassis 15-980 (py 250-335) with gold filigree;
#  planetary sphere core at (665, 222) r 70 in a steel cage ring; black receiver 740-1400 (py 140-300) with "SON OF URANUS";
#  slanted black grip 1000-1110, purple curved stock beam to a butt at 1060-1410; worn steel mag 740-920 (py 330-500).
# Moving parts (game): SpinCore (sphere), SpinRingRev (orbit ring), RecoilSleeve (vent sleeve kicks back).
# 1395 px ~ 950 mm -> 0.68 mm/px.
import os, math, random
from mathutils import Vector
GID, ASSETS, GLB = 'bok', 'assets_leg_bok', 'bok.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 15, 222, 0.68
C0 = (-0.48, 0, 0.0)
def rel(dx, dy, dz): return (C0[0] + dx * 1.05, C0[1] + dy * 1.05, C0[2] + dz * 1.05)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Shroud', 'Receiver', 'Cage', 'RecoilSleeve', 'SpinRingRev'], 'lower': ['Lower', 'Trigger', 'Mag'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['pur'] = wornH('bok_pur', '#5a3c9e', '#3e5aa8', metal=0.92, rough=0.24, wear='#c8b4f0', edge=0.7, scratch=0.5, dirt=0.2, seed=13201)
    M['gold'] = wornH('bok_gold', '#c8a050', '#b08838', metal=1.0, rough=0.22, wear='#f8e0a0', edge=0.5, seed=13202)
    M['blk'] = wornH('bok_blk', '#1c1c22', '#16161a', metal=0.7, rough=0.38, wear='#6a6a78', edge=0.7, scratch=0.5, seed=13203)
    M['stl'] = wornH('bok_stl', '#8a8a86', '#6e6c68', metal=1.0, rough=0.34, wear='#e0e0dc', edge=0.7, scratch=0.8, dirt=0.6, rust=0.25, seed=13204)
    M['gm'] = wornH('bok_gm', '#3a3a44', '#30303a', metal=1.0, rough=0.3, wear='#b8b8c8', edge=0.8, scratch=0.6, seed=13205)
    M['glass'] = wornH('bok_glass', '#9fe8ff', '#8fd8f0', metal=0.0, rough=0.03, wear='#d0f8ff', edge=0.1, seed=13206)
    _p = next(n for n in M['glass'].node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    for k, v in (('Alpha', 0.18), ('Transmission Weight', 1.0), ('IOR', 1.2)):
        if k in _p.inputs:
            for l in list(_p.inputs[k].links): M['glass'].node_tree.links.remove(l)
            _p.inputs[k].default_value = v
    M['glass'].blend_method = 'BLEND' if hasattr(M['glass'], 'blend_method') else None
    energy('cy', '#50f0ff', 6.0)

GL = []; LENS = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        (GL if (o.data.materials and o.data.materials[0] == M['cy']) else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.8, ch=0.7): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def CUTT(ob, pts, hw=80): through(ob, pts, ch=0.6, hw=hw)
def wire(pts, y, m, r=0.7, n=4): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)

def filigree(x0, x1, ymid, amp, y, seed):
    """gold Awoken filigree: a wavy vine with curled tendrils, proud of the side wall"""
    R = random.Random(seed); out = []; pts = []
    for i in range(17):
        x = x0 + (x1 - x0) * i / 16; pts.append((x, ymid + amp * math.sin(i * 1.35 + seed)))
    out.append(wire(pts, y, M['gold'], 0.75))
    for i in range(1, 16, 2):
        x, py = pts[i]; s = R.choice((-1, 1)); c = []
        for k in range(6):
            a = k / 5 * 4.2; r = 9 * (1 - k / 11)
            c.append((x + r * math.cos(a) * 0.9, py + s * (r * math.sin(a))))
        out.append(wire(c, y, M['gold'], 0.55))
    return out

def build_shroud():
    st = (ostep(15, 120, 135, 190, 20.0, 10, 7, 22.0, 128, 192) + ostep(120, 560, 128, 192, 24.0, 14, 9, 28.0, 112, 196)
          + ostep(560, 760, 112, 196, 30.0, 16, 10, 32.0, 120, 200))
    s = oloft('Shroud', st, crown=0.62, sh=0.45)
    parts = [mat(s, M['pur'])]
    # lower chassis under the barrel
    st2 = ostep(15, 140, 250, 318, 20.0, 9, 12, 24.0, 252, 328) + ostep(140, 600, 252, 328, 24.0, 10, 14, 30.0, 255, 336) + ostep(600, 980, 255, 336, 34.0, 12, 16, 30.0, 262, 300)
    lo = oloft('lo', st2, crown=0.85, sh=0.4)
    parts.append(mat(lo, M['pur']))
    # barrel tube + muzzle aperture
    parts.append(mat(bevel(plathe('bt', [(X(48), 0), (X(48), 14.0), (X(56), 16.0), (X(600), 16.0), (X(600), 0)], 16, Z(222)), 0.5, 1), M['gm']))
    parts.append(mat(plathe('bore', [(X(44), 0), (X(44), 8.0), (X(60), 8.0), (X(60), 0)], 16, Z(222)), M['blk']))
    parts.append(mat(plathe('mzg', [(X(46), 8.2), (X(46), 10.5), (X(50), 10.5), (X(50), 8.2)], 24, Z(222)), M['cy']))
    for x in (70, 130, 190): parts.append(mat(bevel(plathe('bc', [(X(x), 0), (X(x), 17.5), (X(x + 10), 17.5), (X(x + 10), 0)], 16, Z(222)), 0.4, 1), M['stl']))
    for sgn in (1, -1):
        parts += filigree(200, 560, 292, 7, sgn * 27.6, 3 + (sgn > 0))
        parts += filigree(250, 560, 160, 5, sgn * 26.0, 7 + (sgn > 0))
        parts.append(PL([(20, 140), (300, 132), (300, 140), (20, 150)], sgn, 22.0, M['blk'], 2.0, 0.6))
        for x in range(60, 560, 48):
            parts.append(PL([(x, 300), (x + 36, 300), (x + 40, 318), (x + 4, 318)], sgn, 22.0, M['gm'], 6.0, 0.8))
        parts.append(PL([(760, 266), (850, 266), (850, 280), (760, 280)], sgn, 33.0, M['blk'], 2.0, 0.6))
        parts.append(mat(gbox('GlowStrip', X(848), X(762), sgn * 34.6, sgn * 35.4, Z(278), Z(268)), M['cy']))
        for x in (40, 640): parts.append(mat(bevel(cyl('st', P(x, 140), 4.0, *yy(sgn, 20.0, 27.0), 'Y', 12), 0.3, 1), M['gold']))
    # high arched fin over the core
    arc = [(560, 122), (600, 84), (660, 58), (760, 52), (860, 66), (940, 100), (1010, 150), (996, 168), (928, 124), (852, 92),
           (760, 80), (688, 84), (650, 98), (618, 124)]
    fin = cprism('fin', cp(arc, 4), 13.0, 5.0)
    parts.append(mat(bevel(fin, 0.5, 1), M['pur']))
    for sgn in (1, -1): parts += filigree(640, 900, 80, 4, sgn * 13.6, 11 + (sgn > 0))
    parts.append(mat(bevel(cyl('fs', P(640, 98), 5.0, -15.0, 15.0, 'Y', 12), 0.4, 1), M['gold']))
    return J('Shroud', parts)

def build_sleeve():
    """cyan vent sleeve on the barrel - kicks back on every shot"""
    sl = plathe('sl', [(X(330), 0), (X(330), 17.0), (X(335), 19.0), (X(585), 19.0), (X(590), 17.0), (X(590), 0)], 12, Z(222))
    for x in range(345, 575, 14):
        for sg in (1, -1): cut(sl, gbox('sv', X(x + 7), X(x), sg * 12.0, sg * 30.0, Z(234), Z(210)))
    parts = [mat(bevel(sl, 0.4, 1), M['gm'])]
    parts.append(mat(plathe('GlowVent', [(X(338), 0), (X(338), 16.8), (X(582), 16.8), (X(582), 0)], 16, Z(222)), M['cy']))
    return J('RecoilSleeve', parts)

def build_cage():
    zc = 222
    parts = []
    # side rings of the cage (seen as the big circle on the side)
    for sgn in (1, -1):
        t = plathe('tor', [(X(593), 0), (X(593), 1.0), (X(737), 1.0), (X(737), 0)], 32, Z(zc))
        for v in t.data.vertices: v.co.x, v.co.y = v.co.x, v.co.y
        ring = cyl('rg', P(665, zc), 48.0, *yy(sgn, 34.0, 40.0), 'Y', 32)
        cut(ring, cyl('rh', P(665, zc), 40.0, *yy(sgn, 30.0, 44.0), 'Y', 32))
        parts.append(mat(bevel(ring, 0.5, 1), M['stl']))
        for a in range(4):
            ang = a * math.pi / 2 + math.pi / 4
            cx, cy = 665 + 64 * math.cos(ang), zc + 64 * math.sin(ang)
            parts.append(mat(bevel(cyl('cb', P(cx, cy), 4.0, *yy(sgn, 38.0, 42.0), 'Y', 12), 0.3, 1), M['gold']))
        LENS.append(mat(cyl('dome', P(665, zc), 40.0, *yy(sgn, 34.0, 36.0), 'Y', 32), M['glass']))
    return J('Cage', parts)

def build_ring():
    """gyroscope orbit hoops round the core: flat rings in the side plane, they tumble about the bore when it spins"""
    parts = []
    for r0, w in ((58.0, 3.0), (51.0, 2.2)):
        h = cyl('rr', P(665, 222), r0 / MMPX * 0.0 + r0, -w, w, 'Y', 40) if False else None
        o = cyl('rr', P(665, 222), r0, -w, w, 'Y', 40); cut(o, cyl('rh', P(665, 222), r0 - 3.0, -w - 2, w + 2, 'Y', 40))
        parts.append(mat(bevel(o, 0.4, 1), M['gold']))
        for k in range(6):
            a = k * math.pi / 3; parts.append(mat(gbox('GlowNode', X(665) + (r0 - 1.5) * math.cos(a) - 1.6, X(665) + (r0 - 1.5) * math.cos(a) + 1.6, -w - 0.6, w + 0.6, Z(222) + (r0 - 1.5) * math.sin(a) - 1.6, Z(222) + (r0 - 1.5) * math.sin(a) + 1.6), M['cy']))
    keep = [o for o in parts if o.data.materials[0] != M['cy']]
    glow = [o for o in parts if o.data.materials[0] == M['cy']]
    return join('SpinRingRev', keep), join('GlowSpinNodes', glow)

def build_receiver():
    st = ostep(740, 1300, 140, 300, 30.0, 14, 10, 32.0, 142, 255) + ostep(1300, 1395, 142, 255, 32.0, 14, 10, 30.0, 150, 255)
    r = oloft('Receiver', st, crown=0.7, sh=0.5)
    pocket(r, rrect(750, 208, 830, 238, 6), 30.0, depth=8.0, sides=(1, -1), ch=0.5)
    CUTT(r, [(1050, 262), (1290, 262), (1290, 300), (1120, 300)], 80) if False else None
    parts = [mat(r, M['blk'])]
    for sgn in (1, -1):
        parts += dstamp(['SON OF URANUS'], 855, 168, sgn, 23.0, 120.0, M['stl'])
        parts += dstamp(['CONTAINMENT CORE'], 850, 186, sgn, 26.0, 70.0, M['gold'])
        parts.append(PL([(870, 195), (1290, 195), (1290, 245), (870, 245)], sgn, 31.0, M['gm'], 2.2, 1.2))
        parts.append(PL([(930, 225), (990, 225), (990, 240), (930, 240)], sgn, 33.0, M['pur'], 1.6, 0.4))
        for x in range(1240, 1300, 8): parts.append(PL([(x, 178), (x + 4, 178), (x + 4, 190), (x, 190)], sgn, 28.0, M['stl'], 4.5, 0.3))
        parts.append(PL([(1340, 160), (1400, 160), (1400, 255), (1340, 255)], sgn, 31.0, M['stl'], 2.4, 1.0))
        for (x, y) in ((1385, 200), (760, 160), (1290, 160)): parts.append(mat(bevel(cyl('rs', P(x, y), 3.5, *yy(sgn, 14.0, 34.6), 'Y', 12), 0.3, 1), M['gold']))
    rl = oloft('rl', ostep(860, 1220, 128, 141, 13.0, 3, 1), crown=0.8)
    for x in range(868, 1215, 14): cut(rl, gbox('rt', X(x + 7), X(x), -20.0, 20.0, Z(133), Z(126)))
    parts.append(mat(rl, M['gm']))
    return J('Receiver', parts)

def build_lower():
    g = cprism('Lower', cp([(990, 272), (1070, 272), (1110, 400), (1100, 455), (1060, 462), (1010, 370)], 12), 18.0, 12.0)
    parts = [mat(bevel(g, 0.6, 1), M['blk'])]
    for sgn in (1, -1):
        parts.append(PL([(1022, 330), (1058, 330), (1092, 410), (1085, 445), (1062, 448), (1025, 370)], sgn, 18.0, M['gm'], 2.2, 0.8))
        for (x, y) in ((1040, 345), (1075, 430)): parts.append(mat(bevel(cyl('gs', P(x, y), 3.5, *yy(sgn, 16.0, 21.0), 'Y', 12), 0.3, 1), M['gold']))
    ring = cyl('tgr', P(975, 350), 36.0, -8.0, 8.0, 'Y', 28)
    cut(ring, cyl('tgh', P(975, 350), 26.0, -12.0, 12.0, 'Y', 28))
    parts.append(mat(bevel(ring, 0.5, 1), M['pur']))
    return J('Lower', parts)

def build_mag():
    m = cprism('Mag', cp([(742, 285), (920, 285), (912, 498), (750, 498)], 12), 20.0, 12.0)
    parts = [mat(bevel(m, 0.5, 1), M['stl'])]
    for sgn in (1, -1):
        parts.append(mat(gbox('GlowCell', X(880), X(866), sgn * 19.6, sgn * 20.8, Z(492), Z(452)), M['cy']))
        parts.append(PL([(770, 360), (850, 360), (850, 470), (770, 470)], sgn, 20.0, M['gm'], 1.9, 0.8))
        parts.append(mat(bevel(cyl('mp', P(790, 480), 3.5, *yy(sgn, 18.0, 22.6), 'Y', 12), 0.3, 1), M['stl']))
    parts.append(mat(bevel(cprism('mb', cp([(740, 490), (922, 490), (922, 505), (740, 505)], 4), 23.0, 3.0), 0.4, 1), M['gm']))
    return J('Mag', parts)

def build_stock():
    beam = [(1290, 262), (1395, 250), (1440, 260), (1420, 330), (1330, 420), (1210, 500), (1110, 530), (1060, 525), (1065, 480),
            (1180, 445), (1290, 370), (1330, 300)]
    s = cprism('Stock', cp(beam, 14), 26.0, 16.0)
    parts = [mat(bevel(s, 0.6, 1), M['pur'])]
    fr = cprism('fr', cp([(1040, 240), (1400, 240), (1400, 300), (1260, 300), (1110, 300)], 6), 24.0, 10.0)
    parts.append(mat(bevel(fr, 0.5, 1), M['blk']))
    for sgn in (1, -1):
        parts += filigree(1120, 1360, 440, 10, sgn * 26.6, 21 + (sgn > 0)) if False else []
        f = []
        for i in range(14):
            t = i / 13; x = 1100 + 290 * t; y = 500 - 210 * t + 6 * math.sin(i * 0.9)
            f.append((x, y))
        parts.append(wire(f, sgn * 26.4, M['gold'], 0.75))
        parts.append(PL([(1060, 485), (1110, 478), (1110, 528), (1062, 525)], sgn, 26.0, M['gm'], 2.0, 0.6))
    return J('Stock', parts)
TRG = [(990, 315), (1002, 315), (1006, 345), (996, 356), (990, 352), (996, 340)]

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['RecoilSleeve'] = build_sleeve(); O['Cage'] = build_cage(); O['Receiver'] = build_receiver()
    O['Lower'] = build_lower(); O['Mag'] = build_mag(); O['Stock'] = build_stock(); O['SpinRingRev'], O['GlowSpinNodes'] = build_ring()
    O['GlowPulseCore'] = mat(plathe('GlowPulseCore', [(X(665 - 44), 0)] + [(X(665 - 44 * math.cos(k * math.pi / 14)), 30.0 * math.sin(k * math.pi / 14)) for k in range(1, 14)] + [(X(665 + 44), 0)], 24, Z(222)), M['cy'])
    O['GlowCy'] = join('GlowCy', GL)
    O['OpticLens'] = join('OpticLens', LENS)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['stl'])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(996, 320), 'Mag': P3(830, 330), 'RecoilSleeve': P3(460, 222), 'SpinRingRev': P3(665, 222), 'GlowPulseCore': P3(665, 222), 'GlowSpinNodes': P3(665, 222)})

run(build_all, 'bok')
