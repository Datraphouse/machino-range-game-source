# BREACHER BLASTER - iridescent gunmetal pump shotgun: gold-engraved perforated heat shield, carbon pump, glowing violet energy
# mag tube + violet coolant lines into the receiver, top rail, ghost-ring rear sight, carbon-panelled stock + pistol grip.
# Ref: Legendary Grade/Breacher Blaster.jpg (small 3/4 perspective) -> side profile re-drawn orthographically in mm
# (PX0=0, PY0=0, MMPX=1: "px" = mm rearwards / downwards, bore at 0).
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'brb', 'assets_leg_brb', 'brb.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 0, 0, 1.0
C0 = (-0.5, 0, -0.02)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.2, 0.0), C0), 'hero': (rel(1.2, 1.5, 0.5), C0),
         'q_front_hi': (rel(1.2, 1.05, 0.8), C0), 'q_rear_hi': (rel(-1.2, 1.05, 0.8), C0),
         'q_front_low': (rel(1.2, -1.1, -0.45), C0), 'q_rear_right': (rel(-1.2, -1.2, 0.4), C0),
         'front': (rel(2.2, 0.0, 0.0), C0), 'rear': (rel(-2.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.2), C0), 'under': (rel(0.0, 0.001, -2.2), C0)}
GROUPS = {'upper': ['Barrel', 'Shield', 'Sights', 'Decals'], 'lower': ['Receiver', 'Grip', 'Trigger', 'Pump'], 'attach': ['Stock', 'MagTube']}

def materials():
    base_materials()
    shiny('brb', body='#3a3448', dark='#1a1822', trim='#c8a860', seed=9920, rough=0.16)
    M['irid'] = worn('brb_irid', '#3c3650', '#2e3a4a', metal=1.0, rough=0.16, wear='#9a90c0', wear_rough=0.1, edge=0.45, patch=0.3, scratch=0.25, dirt=0.12, seed=9921)
    M['blk'] = worn('brb_blk', '#1c1a24', '#16141c', metal=0.8, rough=0.28, wear='#5a5670', wear_rough=0.2, edge=0.45, patch=0.3, scratch=0.3, dirt=0.2, seed=9922)
    M['carb'] = worn('brb_carb', '#1a1a1e', '#26262c', metal=0.3, rough=0.3, wear='#4a4a52', wear_rough=0.25, edge=0.3, patch=0.6, scratch=0.2, dirt=0.15, seed=9923)
    M['gold'] = worn('brb_gold', '#c8a45a', '#b8944c', metal=1.0, rough=0.2, wear='#f0dca0', wear_rough=0.1, edge=0.5, patch=0.2, scratch=0.25, dirt=0.15, seed=9924)
    M['wht'] = M['gold']
    energy('vio', '#b050ff', 2.0)
    energy('vio2', '#d080ff', 1.4)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t
def rrect(x0, y0, x1, y1, r, n=3):
    c = [(x1 - r, y0 + r, -pi / 2), (x1 - r, y1 - r, 0.0), (x0 + r, y1 - r, pi / 2), (x0 + r, y0 + r, pi)]
    return [(cx + r * cos(a0 + pi / 2 * i / n), cy + r * sin(a0 + pi / 2 * i / n)) for cx, cy, a0 in c for i in range(n + 1)]
def flat(pts_px, sgn, y0, t, m): return mat(_flat_prism('fp', PP(pts_px), 'Y', *yy(sgn, y0, y0 + t)), m)
def cprism(name, pts, hw, ch, yc=0.0):
    inner = _offset(pts, ch); bm = bmesh.new(); n = len(pts)
    A1 = [bm.verts.new((x, yc + hw - ch, z)) for x, z in pts]; A2 = [bm.verts.new((x, yc - (hw - ch), z)) for x, z in pts]
    B1 = [bm.verts.new((x, yc + hw, z)) for x, z in inner]; B2 = [bm.verts.new((x, yc - hw, z)) for x, z in inner]
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((A1[i], A1[j], A2[j], A2[i])); bm.faces.new((A1[i], B1[i], B1[j], A1[j])); bm.faces.new((A2[i], A2[j], B2[j], B2[i]))
    bm.faces.new(B1); bm.faces.new(B2)
    return mk(name, bm)
def plate(pts, hw, ch, m, yc=0.0, b=0.3): return mat(bevel(cprism('pl', cp(pts, 3), hw, ch, yc), b, 1), M[m])
ZC = Z(0); ZM = Z(38)
def ring(x0, x1, r, m, seg=10, z=None): return mat(plathe('rg', [(X(x0), 0), (X(x0), r - 1.5), (X(x0) - 1.5, r), (X(x1) + 1.5, r), (X(x1), r - 1.5), (X(x1), 0)], seg, ZC if z is None else z), M[m])

GLOW, GLOW2, DEC = [], [], []

def build_barrel():
    b = plathe('Barrel', [(X(8), 9.0), (X(8), 13.0), (X(560), 13.0), (X(560), 9.0)], 12, ZC)
    parts = [mat(bevel(b, 0.2, 1), M['irid'])]
    parts.append(mat(plathe('mz', [(X(0), 9.5), (X(0), 15.0), (X(4), 17.0), (X(30), 17.0), (X(34), 14.0), (X(34), 9.5)], 10, ZC), M['blk']))
    parts.append(mat(plathe('bore', [(X(1), 0), (X(1), 9.6), (X(3), 9.6), (X(3), 0)], 12, ZC), M['blk']))
    for xs in (60, 100, 140, 440, 480, 520): parts.append(ring(xs, xs + 8, 15.5 if xs % 80 else 17.0, 'blk'))
    return join('Barrel', parts)
def build_shield():
    s = cprism('Shield', cp([(150, -24), (420, -24), (428, -12), (428, 16), (150, 16), (144, -6)], 6), 24.0, 8.0)
    for k, cx in enumerate(range(168, 412, 22)): through(s, rrect(cx - 6, -16 + (k % 2) * 14, cx + 6, -6 + (k % 2) * 14, 5), ch=0.5)
    parts = [mat(bevel(s, 0.3, 1), M['irid'])]
    for sgn in (1, -1):
        for (x0, x1) in ((160, 285), (295, 415)):
            for (ya, yb) in ((-20, -17), (11, 14)): parts.append(plate([(x0, ya), (x1, ya), (x1, yb), (x0, yb)], 0.6, 0.3, 'gold', sgn * 24.0))
            for k in range(4):
                cx = x0 + 15 + k * (x1 - x0 - 30) / 3.0
                parts.append(mat(tube_path('fil', [Vector((X(cx + 9 * cos(t * 0.8)), sgn * 24.4, Z(-2 + 7 * sin(t * 0.8)))) for t in range(9)], 0.6, M['gold'], 4), M['gold']))
        DEC.append(mat(textw('BREACHER', 70.0, 250, Z(2), sgn, lambda x, z: 24.9), M['blk']))
        DEC.append(mat(cyl('crest', (X(290), Z(-4)), 11.0, sgn * 24.6, sgn * 25.4, 'Y', 6), M['blk']))
    parts.append(plate([(285, -28), (300, -28), (300, 18), (285, 18)], 26.0, 4.0, 'blk'))
    return join('Shield', parts)
def build_magtube():
    t = plathe('MagTube', [(X(160), 0), (X(160), 13.0), (X(560), 13.0), (X(560), 0)], 12, ZM)
    parts = [mat(bevel(t, 0.2, 1), M['blk'])]
    parts.append(mat(plathe('cap', [(X(20), 0), (X(20), 11.0), (X(26), 14.0), (X(50), 14.0), (X(50), 0)], 10, ZM), M['irid']))
    GLOW.append(mat(plathe('core', [(X(50), 0), (X(50), 11.0), (X(165), 11.0), (X(165), 0)], 12, ZM), M['vio']))
    for xs in range(60, 160, 18): parts.append(mat(plathe('cr', [(X(xs), 0), (X(xs), 13.5), (X(xs + 5), 13.5), (X(xs + 5), 0)], 12, ZM), M['blk']))
    parts.append(mat(plathe('bk', [(X(165), 0), (X(165), 17.0), (X(185), 17.0), (X(185), 0)], 8, ZM), M['blk']))   # barrel clamp
    parts.append(plate([(165, 5), (185, 5), (185, 30), (165, 30)], 9.0, 2.5, 'blk'))
    return join('MagTube', parts)
def build_pump():
    p = plathe('Pump', [(X(195), 0), (X(195), 19.0), (X(202), 26.0), (X(395), 26.0), (X(402), 19.0), (X(402), 0)], 10, ZM)
    parts = [mat(bevel(p, 0.3, 1), M['carb'])]
    for xs in (195, 395): parts.append(mat(plathe('pr', [(X(xs), 0), (X(xs), 28.0), (X(xs + 7), 28.0), (X(xs + 7), 0)], 10, ZM), M['irid']))
    for xs in range(215, 390, 16): parts.append(mat(plathe('rb', [(X(xs), 0), (X(xs), 26.8), (X(xs + 3), 26.8), (X(xs + 3), 0)], 10, ZM), M['blk']))
    return join('Pump', parts)
def build_receiver():
    r = cprism('Receiver', cp([(540, -28), (700, -32), (790, -30), (800, 40), (720, 50), (560, 52), (540, 30)], 6), 15.0, 6.0)
    for sgn in (1, -1): pocket(r, [(575, -12), (780, -14), (780, 30), (575, 32)], 15.0, depth=1.2, sides=(sgn,), ch=0.5)
    parts = [mat(bevel(r, 0.3, 1), M['irid'])]
    parts.append(plate([(540, -40), (690, -40), (690, -30), (540, -30)], 9.0, 2.5, 'blk'))
    for xs in range(545, 685, 10): parts.append(mat(gbox('rt', X(xs + 5), X(xs), -10.0, 10.0, Z(-40), Z(-44)), M['blk']))
    for sgn in (1, -1):
        parts.append(plate([(590, 5), (640, 4), (640, 14), (590, 15)], 1.5, 0.6, 'blk', sgn * 15.2))
        parts.append(mat(cyl('pin', (X(760), Z(20)), 4.5, sgn * 15.0, sgn * 17.5, 'Y', 10), M['gold']))
        DEC.append(mat(textw('MODEL 17 VIOLET', 70.0, 650, Z(-4), sgn, lambda x, z: 15.9), M['gold']))
        pts = [Vector((X(x), sgn * 17.5, Z(y))) for x, y in ((420, 30), (470, 30), (520, 14), (560, 4), (640, -8), (720, -8), (790, -22))]
        GLOW2.append(mat(tube_path('cl', pts, 3.5, M['vio2'], 8), M['vio2']))
        for px in (600, 690): parts.append(mat(cyl('cb', (X(px), Z(-6)), 6.0, sgn * 15.0, sgn * 21.0, 'Y', 10), M['blk']))
    gd = cprism('gd', cp([(640, 48), (725, 48), (720, 82), (650, 80)], 4), 8.0, 2.5); through(gd, rrect(655, 52, 712, 74, 7), ch=0.6)
    parts.append(mat(bevel(gd, 0.3, 1), M['blk']))
    return join('Receiver', parts)
def build_sights():
    parts = [plate([(30, -14), (55, -14), (50, -34), (36, -34)], 5.0, 1.5, 'blk')]
    rs = cprism('rs', cp([(700, -32), (740, -32), (736, -62), (704, -62)], 4), 9.0, 3.0); through(rs, rrect(710, -56, 730, -40, 6), ch=0.5)
    parts.append(mat(bevel(rs, 0.3, 1), M['blk']))
    return join('Sights', parts)
GRIP = [(795, 40), (840, 38), (885, 140), (872, 158), (845, 158), (822, 110)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 8), 15.0, 5.5)
    parts = [mat(bevel(g, 0.3, 1), M['blk'])]
    for sgn in (1, -1): parts.append(plate([(812, 60), (845, 56), (875, 140), (850, 148), (828, 105)], 1.2, 0.6, 'carb', sgn * 13.2))
    return join('Grip', parts)
def build_stock():
    s = cprism('Stock', cp([(790, -30), (860, -34), (1000, -58), (1012, -50), (1015, 85), (995, 92), (930, 70), (860, 40), (800, 42)], 10), 25.0, 9.0)
    through(s, [(880, 15), (960, -20), (975, 50), (930, 52)], ch=0.8)
    parts = [mat(bevel(s, 0.3, 1), M['irid'])]
    for sgn in (1, -1):
        parts.append(plate([(900, -38), (995, -52), (1000, -20), (905, -8)], 1.2, 0.6, 'carb', sgn * 25.2))
        DEC.append(mat(cyl('crest', (X(985), Z(30)), 14.0, sgn * 25.2, sgn * 26.2, 'Y', 6), M['gold']))
        GLOW2.append(mat(tube_path('sl', [Vector((X(x), sgn * 21.0, Z(y))) for x, y in ((790, -22), (840, -26), (880, -10))], 3.0, M['vio2'], 8), M['vio2']))
    parts.append(plate([(1008, -55), (1022, -55), (1024, 90), (1010, 92)], 27.0, 6.0, 'blk'))
    parts.append(mat(cyl('sw', (X(1000), Z(90)), 5.0, -6.0, 6.0, 'Y', 10), M['blk']))
    return join('Stock', parts)
TRG = [(668, 52), (676, 52), (680, 72), (670, 73)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Shield'] = build_shield(); O['MagTube'] = build_magtube(); O['Pump'] = build_pump()
    O['Receiver'] = build_receiver(); O['Sights'] = build_sights(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['gold'])
    O['Decals'] = join('Decals', DEC)
    O['GlowCore'] = join('GlowCore', GLOW)
    O['Glow2Lines'] = join('Glow2Lines', GLOW2)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Launcher', par, {'Trigger': P3(670, 54), 'Pump': P3(300, 38)})

run(build_all, 'brb')
