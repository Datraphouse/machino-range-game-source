# OFFICERS BELOVED (sheet "OFFICER'S TRUSTED - HK-72") - navy/gunmetal tactical pump shotgun (Legendary Grade).
# Ref: Legendary Grade/Officers Beloved ref.jpg, left profile crop 30,85,715,285 x2. Muzzle px 16, bore py 90, 0.75 mm/px (~1000 mm).
# Identity: steel barrel + twin mag tube with red-tipped cap, black ribbed pump, navy upper with glowing cryo-blue slots + lettering,
# gunmetal receiver with gold badge + red tactical lights, rear sight, black stock with tall butt, ribbed pistol grip.
# FX: cryo-blue slots (Glow) alternating with red tactical lights (GlowAlt).
import os
from mathutils import Vector, Matrix
from math import atan2, pi, cos, sin
GID, ASSETS, GLB = 'ofb', 'assets_leg_ofb', 'ofb.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 16, 90, 0.75
C0 = (-0.50, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.8, 0.0), C0), 'hero': (rel(1.3, 1.8, 0.5), C0),
         'q_front_hi': (rel(1.4, 1.2, 0.9), C0), 'q_rear_hi': (rel(-1.4, 1.2, 0.9), C0),
         'q_front_low': (rel(1.4, -1.4, -0.5), C0), 'q_rear_right': (rel(-1.4, -1.5, 0.4), C0),
         'front': (rel(2.6, 0.0, 0.0), C0), 'rear': (rel(-2.6, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.8), C0), 'under': (rel(0.0, 0.001, -2.8), C0)}
GROUPS = {'upper': ['Barrel', 'Upper', 'Receiver', 'Sight', 'Decals'], 'lower': ['Tube', 'Stock', 'Grip', 'Trigger'], 'attach': ['Pump']}

def materials():
    base_materials()
    shiny('ofb', body='#0b1d3f', dark='#1a1a1b', trim='#616263', seed=9980, rough=0.28)
    M['navy'] = worn('ofb_navy', '#0d2048', '#0a1a3c', metal=0.7, rough=0.3, wear='#5a6e98', wear_rough=0.2, edge=0.7, patch=0.25, scratch=0.4, dirt=0.3, seed=9981)
    M['gun'] = worn('ofb_gun', '#5e5f61', '#535456', metal=0.9, rough=0.28, wear='#b8babc', wear_rough=0.15, edge=0.7, patch=0.25, scratch=0.45, dirt=0.3, seed=9982)
    M['blk'] = worn('ofb_blk', '#1c1c1d', '#171718', metal=0.2, rough=0.55, wear='#5a5a5c', wear_rough=0.45, edge=0.6, patch=0.3, scratch=0.35, dirt=0.4, seed=9983)
    M['steel'] = worn('ofb_steel', '#8e9296', '#83878b', metal=1.0, rough=0.22, wear='#d8dadc', wear_rough=0.1, edge=0.6, patch=0.2, scratch=0.4, dirt=0.3, seed=9984)
    M['gold'] = worn('ofb_gold', '#c19951', '#a88444', metal=1.0, rough=0.26, wear='#ecd08c', wear_rough=0.15, edge=0.5, patch=0.15, scratch=0.25, dirt=0.2, seed=9985)
    M['wht'] = worn('ofb_wht', '#c8ccd2', None, metal=0.0, rough=0.5, wear='#8a8e94', wear_metal=0.0, edge=0.2, scratch=0.1, dirt=0.1, seed=9986)
    energy('cryo', '#22d4e0', 1.3)
    energy('tred', '#ff2a2a', 1.3)
    M['decal'] = M['wht']

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t
def rrect(x0, y0, x1, y1, r, n=4):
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

GLOW, ALT, DEC = [], [], []

def build_barrel():
    b = plathe('Barrel', [(X(16), 9.0), (X(16), 16.5), (X(20), 17.5), (X(60), 17.5), (X(64), 15.0), (X(740), 15.0), (X(740), 9.0)], 8, 0.0)
    for k in range(5): cut(b, cyl('mg', (X(24 + 8 * k), 0.0), 1.6, -20.0, 20.0, 'Z', 8))
    parts = [mat(bevel(b, 0.3, 1), M['steel'])]
    for x in range(80, 340, 26): parts.append(mat(bevel(plathe('bc', [(X(x), 0), (X(x), 17.5), (X(x + 8), 17.5), (X(x + 8), 0)], 16, 0.0), 0.3, 1), M['gun']))
    return join('Barrel', parts)
def build_tube():
    zc = Z(148)
    parts = [mat(bevel(plathe('Tube', [(X(80), 0), (X(80), 12.0), (X(90), 15.5), (X(120), 15.5), (X(124), 14.0), (X(740), 14.0), (X(740), 0)], 8, zc), 0.3, 1), M['gun'])]
    for a, b in ((180, 200), (240, 256)): parts.append(mat(bevel(plathe('cl', [(X(a), 0), (X(a), 17.0), (X(b), 17.0), (X(b), 0)], 16, zc), 0.4, 1), M['blk']))
    parts.append(mat(gbox('br', X(200), X(240), -6.0, 6.0, Z(126), Z(110)), M['blk']))
    parts.append(mat(plathe('tip', [(X(66), 0), (X(66), 5.0), (X(80), 8.0), (X(80), 0)], 12, Z(178)), M['blk']))
    GLOW.append(mat(plathe('tg', [(X(74), 0), (X(74), 6.2), (X(78), 6.2), (X(78), 0)], 12, Z(178)), M['tred'])) if False else ALT.append(mat(plathe('tg', [(X(70), 0), (X(70), 6.0), (X(76), 7.0), (X(76), 0)], 12, Z(178)), M['tred']))
    return join('Tube', parts)
def build_pump():
    p = cprism('Pump', cp([(320, 112), (650, 112), (650, 214), (380, 222), (330, 190), (320, 150)], 22), 27.0, 18.0)
    for sgn in (1, -1):
        for k in range(8): pocket(p, rrect(400 + 30 * k, 135, 418 + 30 * k, 200, 4), 27.0, depth=4.0, sides=(sgn,), ch=0.8)
    parts = [mat(bevel(p, 0.5, 1), M['blk'])]
    for sgn in (1, -1):
        for x0 in (340, 620): parts.append(kplate(rrect(x0, 125, x0 + 22, 205, 4), sgn, 27.0, 2.6, M['gun'], ch=0.8, bev=0.2))
        for y0 in (120, 204): parts.append(kplate(rrect(380, y0, 600, y0 + 8, 3), sgn, 27.0, 2.2, M['blk'], ch=0.6, bev=0.2))
    return join('Pump', parts)
def build_upper():
    u = cprism('Upper', cp([(355, 56), (735, 50), (735, 118), (355, 118)], 12), 22.0, 10.0)
    for sgn in (1, -1):
        for k in range(5): pocket(u, rrect(390 + 66 * k, 64, 440 + 66 * k, 76, 4), 22.0, depth=3.0, sides=(sgn,), ch=0.5)
    for sgn in (1, -1):
        for x in range(372, 730, 33): kgroove(u, [(x, 80), (x, 116)], sgn, 22.0, w=2.0, d=2.0)
    parts = [mat(bevel(u, 0.4, 1), M['navy'])]
    rail = cprism('rail', cp([(370, 44), (930, 38), (930, 52), (370, 58)], 3), 10.0, 2.5)
    for k in range(26): cut(rail, gbox('rt', X(380 + 21 * k), X(380 + 21 * k) - 6.0, -12.0, 12.0, Z(46), Z(34)))
    parts.append(mat(bevel(rail, 0.3, 1), M['blk']))
    for sgn in (1, -1):
        for k in range(5): GLOW.append(flat([(394 + 66 * k, 67), (436 + 66 * k, 67), (436 + 66 * k, 73), (394 + 66 * k, 73)], sgn, 20.2, 1.4, M['cryo']))
        DEC.append(mat(textw('OFFICERS BELOVED', 60.0, 470, Z(96), sgn, lambda x, z: 22.0), M['wht']))
        DEC.append(mat(textw('LTD. EDITION TAC-SHOTGUN', 76.0, 640, Z(108), sgn, lambda x, z: 22.0), M['wht']))
    return join('Upper', parts)
def build_receiver():
    r = cprism('Receiver', cp([(730, 42), (940, 50), (945, 182), (735, 182)], 20), 24.0, 16.0)
    for sgn in (1, -1): pocket(r, rrect(800, 70, 930, 110, 8), 24.0, depth=3.0, sides=(sgn,), ch=0.8)
    for sgn in (1, -1):
        for x in range(745, 935, 24): kgroove(r, [(x, 118), (x, 176)], sgn, 24.0, w=2.0, d=2.0)
    parts = [mat(bevel(r, 0.5, 1), M['gun'])]
    for sgn in (1, -1):
        parts.append(kplate([(820, 78), (920, 78), (935, 92), (920, 104), (820, 104), (805, 92)], sgn, 21.0, 4.2, M['navy'], ch=1, bev=0.3))
        GLOW.append(flat([(840, 89), (905, 89), (905, 95), (840, 95)], sgn, 25.2, 0.8, M['cryo']))
        parts.append(kplate([(755, 108), (795, 108), (795, 140), (775, 152), (755, 140)], sgn, 24.0, 1.4, M['gold'], ch=0.6, bev=0.2))
        for c in ((785, 72), (790, 160), (935, 120), (900, 160)): ALT.append(mat(cyl('rl', (X(c[0]), Z(c[1])), 2.6, *yy(sgn, 23.5, 25.6), 'Y', 10), M['tred']))
        for c in ((760, 165), (930, 60)): parts.append(kpin(c, sgn, 24.0, 3.4, M['steel'], h=1.4))
    return join('Receiver', parts)
def build_sight():
    s = cprism('Sight', cp([(845, 12), (885, 12), (890, 40), (840, 40)], 2), 9.0, 2.0)
    cut(s, gbox('n', X(860), X(870), -1.6, 1.6, Z(8), Z(26)))
    for wing in (-7.0, 7.0): pass
    return mat(bevel(s, 0.3, 1), M['blk'])
def build_stock():
    s = cprism('Stock', cp([(940, 80), (1325, 80), (1360, 76), (1362, 232), (1320, 234), (1100, 186), (945, 186)], 20), 22.0, 16.0)
    for sgn in (1, -1): pocket(s, [(990, 105), (1290, 105), (1290, 185), (1100, 160), (990, 160)], 22.0, depth=3.0, sides=(sgn,), ch=1.0)
    parts = [mat(bevel(s, 0.5, 1), M['blk'])]
    for sgn in (1, -1):
        for x0 in range(1010, 1280, 45): parts.append(kplate(rrect(x0, 112, x0 + 30, 150, 4), sgn, 19.0, 2.6, M['gun'], ch=0.8, bev=0.2))
    for sgn in (1, -1):
        for k in range(10): kgroove(parts[0], [(1330, 95 + 13 * k), (1355, 95 + 13 * k)], sgn, 22.0, w=2.0, d=1.8)
    return join('Stock', parts)
def build_grip():
    g = cprism('Grip', cp([(925, 180), (1005, 180), (1050, 370), (1040, 392), (985, 392), (955, 300), (930, 230)], 6), 15.0, 4.5)
    for sgn in (1, -1):
        for k in range(7): kgroove(g, [(960 + 8 * k, 250 + 18 * k), (1005 + 8 * k, 246 + 18 * k)], sgn, 15.0, w=2.0, d=1.8)
    parts = [mat(bevel(g, 0.4, 1), M['blk'])]
    gd = cprism('gd', cp([(850, 178), (930, 178), (930, 232), (865, 236), (850, 210)], 3), 7.0, 2.0)
    through(gd, rrect(866, 186, 922, 226, 12), ch=0.8)
    parts.append(mat(bevel(gd, 0.3, 1), M['gun']))
    for sgn in (1, -1): GLOW.append(flat([(985, 300), (1000, 300), (1018, 370), (1003, 370)], sgn, 15.2, 0.8, M['cryo']))
    return join('Grip', parts)
TRG = [(880, 186), (892, 186), (902, 206), (898, 222), (888, 224), (886, 212), (890, 200)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Tube'] = build_tube(); O['Pump'] = build_pump(); O['Upper'] = build_upper()
    O['Receiver'] = build_receiver(); O['Sight'] = build_sight(); O['Stock'] = build_stock(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 1.0), 0.3, 1), M['steel'])
    O['Decals'] = join('Decals', DEC)
    O['GlowCryo'] = join('GlowCryo', GLOW)
    O['GlowAltRed'] = join('GlowAltRed', ALT)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'OfficersBeloved', par, {'Trigger': P3(886, 188), 'Pump': P3(485, 112)})

run(build_all, 'ofb')
