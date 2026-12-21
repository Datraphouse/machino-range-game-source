# BLACK CLANKER - gunmetal drum shotgun: octagonal vented shroud with cyan slots, ribbed upper, pump tube + carbon pump grip with gold grooves,
# glowing translucent cyan drum in gold cage, red-dot + front sight, purple/gold skeleton stock, purple-panelled grip.
# Ref: Legendary Grade/Black Clanker.jpg (single 3/4 image), crop 20,70,1580,620 shear 0.05 scale 0.85. Muzzle px 8, bore py 185, 0.76 mm/px.
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'bkc', 'assets_leg_bkc', 'bkc.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 8, 185, 0.76
C0 = (-0.5, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.3, 0.0), C0), 'hero': (rel(1.25, 1.6, 0.5), C0),
         'q_front_hi': (rel(1.25, 1.1, 0.8), C0), 'q_rear_hi': (rel(-1.25, 1.1, 0.8), C0),
         'q_front_low': (rel(1.25, -1.15, -0.45), C0), 'q_rear_right': (rel(-1.25, -1.25, 0.4), C0),
         'front': (rel(2.3, 0.0, 0.0), C0), 'rear': (rel(-2.3, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.3), C0), 'under': (rel(0.0, 0.001, -2.3), C0)}
GROUPS = {'upper': ['Shroud', 'Upper', 'Sights', 'Decals'], 'lower': ['Receiver', 'Grip', 'Trigger', 'Pump'], 'attach': ['Drum', 'Stock']}

def materials():
    base_materials()
    shiny('bkc', body='#4a4c52', dark='#202228', trim='#c8a860', seed=9880, rough=0.2)
    M['gm'] = worn('bkc_gm', '#5a5c62', '#4a4c52', metal=0.85, rough=0.34, wear='#a0a4ac', wear_rough=0.12, edge=0.5, patch=0.25, scratch=0.35, dirt=0.2, seed=9881)
    M['blk'] = worn('bkc_blk', '#1c1d22', '#16171b', metal=0.7, rough=0.35, wear='#60646e', wear_rough=0.25, edge=0.45, patch=0.3, scratch=0.3, dirt=0.3, seed=9882)
    M['gold'] = worn('bkc_gold', '#b89a58', '#a88a4c', metal=1.0, rough=0.2, wear='#ecd8a0', wear_rough=0.1, edge=0.5, patch=0.2, scratch=0.25, dirt=0.15, seed=9883)
    M['pur'] = worn('bkc_pur', '#4a3a6e', '#3e305e', metal=0.9, rough=0.25, wear='#8a78b8', wear_rough=0.15, edge=0.45, patch=0.2, scratch=0.25, dirt=0.15, seed=9884)
    M['wht'] = M['gold']
    energy('cyan', '#30f0e0', 1.8)
    energy('drum', '#40d8ff', 1.2)
    M['glass'] = worn('bkc_glass', '#1a3a4a', '#163040', metal=0.3, rough=0.08, wear='#4a8aa0', wear_rough=0.05, edge=0.3, patch=0.1, scratch=0.1, dirt=0.05, seed=9885)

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
ZC = Z(185)
def ring(x0, x1, r, m, seg=8, z=None): return mat(plathe('rg', [(X(x0), 0), (X(x0), r - 2.5), (X(x0) - 2.5, r), (X(x1) + 2.5, r), (X(x1), r - 2.5), (X(x1), 0)], seg, ZC if z is None else z), M[m])

GLOW, GLOW2, DEC = [], [], []

def build_shroud():
    R = 46.0                                                                 # octagonal vented shroud
    s = plathe('Shroud', [(X(40), 38.0), (X(40), R), (X(385), R), (X(395), R - 6.0), (X(395), 38.0)], 8, ZC)
    for sgn in (1, -1):                                                      # irregular vent holes, cut as side pockets through to the bore
        for (x0, y0, x1, y1) in ((165, 135, 190, 150), (200, 132, 225, 148), (235, 135, 255, 150), (265, 132, 290, 148),
                                 (160, 225, 185, 238), (200, 228, 225, 240), (245, 225, 270, 238), (285, 228, 305, 240)):
            if sgn == 1: cut(s, gbox('vh', X(x1), X(x0), -60.0, 60.0, Z(y1), Z(y0)))
        pocket(s, [(100, 170), (115, 158), (150, 158), (162, 185), (150, 212), (115, 212), (100, 200)], 47.0, depth=3.0, sides=(sgn,), ch=1.0)
    parts = [mat(bevel(s, 0.3, 1), M['gm'])]
    parts.append(mat(plathe('bell', [(X(8), 40.0), (X(8), 54.0), (X(14), 57.0), (X(40), 57.0), (X(46), 50.0), (X(46), 40.0)], 8, ZC), M['blk']))
    parts.append(mat(plathe('bore', [(X(10), 14.0), (X(10), 40.5), (X(60), 40.5), (X(60), 14.0)], 16, ZC), M['blk']))
    for (a, b) in ((150, 160), (305, 318)): parts.append(ring(a, b, 48.5, 'blk'))
    for xs in range(320, 375, 7): parts.append(ring(xs, xs + 3, 49.0, 'blk'))   # ribbed fins
    for sgn in (1, -1):
        for (x0, x1) in ((235, 285), (330, 370)): GLOW.append(flat(rrect(x0, 180, x1, 190, 4), sgn, 46.5, 1.2, M['cyan']))
    return join('Shroud', parts)
def build_upper():
    u = cprism('Upper', cp([(370, 128), (640, 128), (670, 120), (840, 118), (860, 135), (860, 240), (370, 245)], 8), 34.0, 16.0)
    for sgn in (1, -1):
        pass
    parts = [mat(bevel(u, 0.3, 1), M['gm'])]
    for sgn in (1, -1):
        for xs in range(420, 545, 18): parts.append(mat(gbox('rb', X(xs + 9), X(xs), sgn * 35.5 - 1.5, sgn * 35.5 + 1.5, Z(205), Z(172)), M['blk']))
        parts.append(plate([(640, 160), (820, 150), (840, 175), (830, 225), (650, 225)], 2.0, 1.0, 'blk', sgn * 34.5))
        parts.append(plate([(670, 160), (760, 150), (760, 168), (670, 176)], 2.0, 1.0, 'gold', sgn * 36.0))
        for (x0, x1) in ((500, 530), (555, 585), (595, 625), (635, 665)): GLOW.append(flat(rrect(x0, 136, x1, 146, 4), sgn, 34.5, 1.0, M['cyan']))
    parts.append(plate([(400, 118), (640, 118), (640, 130), (400, 130)], 12.0, 3.5, 'blk'))      # top rail
    for xs in range(405, 635, 12): parts.append(mat(gbox('rt', X(xs + 6), X(xs), -13.0, 13.0, Z(118), Z(113)), M['blk']))
    parts.append(plate([(645, 112), (700, 102), (820, 100), (845, 118), (650, 124)], 26.0, 8.0, 'gm'))   # raised top hump
    return join('Upper', parts)
def build_sights():
    parts = [plate([(380, 100), (470, 100), (480, 120), (375, 120)], 13.0, 3.5, 'blk')]
    parts.append(plate([(390, 88), (420, 88), (425, 100), (388, 100)], 7.0, 2.0, 'blk'))
    parts.append(mat(cyl('kn', (X(450), Z(115)), 6.0, 13.0, 18.0, 'Y', 10), M['gm']))
    parts.append(plate([(950, 110), (1060, 110), (1060, 135), (950, 135)], 16.0, 4.0, 'blk'))
    rd = cprism('rd', cp([(950, 65), (1020, 65), (1050, 90), (1055, 112), (955, 112)], 5), 18.0, 5.0); through(rd, rrect(960, 72, 1030, 105, 6), ch=0.8)
    parts.append(mat(bevel(rd, 0.3, 1), M['blk']))
    GLOW.append(mat(bevel(cprism('lens', cp(rrect(962, 74, 1028, 103, 6), 1), 0.6, 0.2), 0.1, 1), M['cyan']))
    parts.append(mat(cyl('kn', (X(1050), Z(130)), 7.0, 16.0, 22.0, 'Y', 10), M['gm']))
    return join('Sights', parts)
def build_pump():
    t = plathe('tube', [(X(355), 0), (X(355), 24.0), (X(360), 27.0), (X(850), 27.0), (X(850), 0)], 12, Z(272))
    parts = [mat(bevel(t, 0.2, 1), M['gm'])]
    parts.append(mat(plathe('cap', [(X(430), 0), (X(430), 30.0), (X(436), 34.0), (X(500), 34.0), (X(500), 0)], 12, Z(330)), M['blk']))
    parts.append(mat(plathe('capr', [(X(425), 0), (X(425), 22.0), (X(432), 22.0), (X(432), 0)], 12, Z(330)), M['gold']))
    g = cprism('Pump', cp([(490, 268), (740, 262), (742, 345), (700, 355), (530, 358), (495, 340)], 14), 33.0, 16.0)
    for k in range(4): cut(g, gbox('gv', X(560 + 50 * k + 10), X(560 + 50 * k), -34.0, 34.0, Z(355), Z(312)))
    parts.append(mat(bevel(g, 0.3, 1), M['blk']))
    for sgn in (1, -1):
        for k in range(4): parts.append(mat(tube_path('gg', [Vector((X(565 + 50 * k), sgn * 33.5, Z(352))), Vector((X(565 + 50 * k), sgn * 33.5, Z(318))), Vector((X(575 + 50 * k), sgn * 33.5, Z(314)))], 1.2, M['gold'], 4), M['gold']))
        parts.append(plate([(520, 262), (720, 258), (720, 270), (520, 274)], 2.0, 1.0, 'gold', sgn * 33.0))
        parts.append(flat(rrect(430, 255, 790, 262, 3), sgn, 27.0, 1.0, M['pur']))
    return join('Pump', parts)
def build_receiver():
    r = cprism('Receiver', cp([(840, 125), (1110, 130), (1112, 245), (1060, 270), (1000, 275), (840, 250)], 8), 30.0, 14.0)
    for sgn in (1, -1): pocket(r, [(1000, 175), (1100, 170), (1100, 215), (1000, 220)], 30.0, depth=1.5, sides=(sgn,), ch=0.6)
    parts = [mat(bevel(r, 0.3, 1), M['gm'])]
    for sgn in (1, -1):
        parts.append(plate([(860, 135), (1000, 132), (1000, 150), (860, 152)], 2.5, 1.0, 'blk', sgn * 30.0))
        parts.append(mat(cyl('pin', (X(985), Z(185)), 8.0, sgn * 30.0, sgn * 33.0, 'Y', 10), M['gold']))
        parts.append(plate([(1040, 255), (1070, 255), (1070, 270), (1040, 270)], 1.5, 0.6, 'pur', sgn * 30.0))
    gd = cprism('gd', cp([(990, 265), (1060, 268), (1050, 330), (1000, 325)], 4), 10.0, 3.0); through(gd, rrect(1003, 280, 1045, 318, 7), ch=0.8)
    parts.append(mat(bevel(gd, 0.3, 1), M['gm']))
    return join('Receiver', parts)
DC = (900, 290)
def build_drum():
    cx, cy = DC; DZ = Z(cy); DX = X(cx)
    def dl(name, r, y0, y1, seg=24):
        return cyl(name, (DX, DZ), r, y0, y1, 'Y', seg)
    parts = [mat(bevel(dl('Drum', 105 * MMPX, -26.0, 26.0, 16), 7.0, 1), M['gm'])]
    for sgn in (1, -1):
        parts.append(mat(dl('cage', 108 * MMPX, sgn * 26.0, sgn * 30.0), M['gold']))
        parts.append(mat(dl('rim', 98 * MMPX, sgn * 30.0, sgn * 32.0), M['blk']))
        parts.append(mat(dl('core', 85 * MMPX, sgn * 31.0, sgn * 33.0), M['glass']))
        GLOW2.append(mat(dl('cr', 90 * MMPX, sgn * 30.2, sgn * 31.0), M['drum']))
        parts.append(mat(dl('hub', 28 * MMPX, sgn * 32.0, sgn * 36.0, 12), M['gm']))
        for k in range(6):                                                # cage spokes
            a = k * pi / 3 + 0.3
            parts.append(mat(gbox('sp', DX - 4.0, DX + 4.0, sgn * 33.0 - 1.0, sgn * 33.0 + 1.0, DZ - 82 * MMPX, DZ + 82 * MMPX), M['gold']) if False else
                         mat(tube_path('sp', [Vector((DX + 28 * MMPX * cos(a), sgn * 33.5, DZ + 28 * MMPX * sin(a))), Vector((DX + 96 * MMPX * cos(a), sgn * 33.5, DZ + 96 * MMPX * sin(a)))], 1.6, M['gold'], 4), M['gold']))
        for k in range(5): GLOW.append(flat(rrect(cx - 30 + (k % 2) * 20, cy - 60 + 25 * k, cx + 25 + (k % 2) * 10, cy - 53 + 25 * k, 2), sgn, 33.2, 0.8, M['cyan']))
    parts.append(plate([(860, 180), (990, 180), (995, 200), (855, 200)], 34.0, 5.0, 'gold'))   # cage top bracket
    return join('Drum', parts)
GRIP = [(1010, 275), (1065, 268), (1100, 345), (1118, 445), (1105, 470), (1060, 478), (1040, 465), (1035, 400), (1020, 330)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 8), 20.0, 9.0)
    parts = [mat(bevel(g, 0.3, 1), M['blk'])]
    for sgn in (1, -1):
        parts.append(plate([(1045, 340), (1090, 335), (1105, 440), (1060, 455), (1050, 400)], 1.5, 0.8, 'pur', sgn * 20.2))
        for k in range(7): parts.append(mat(gbox('kn', X(1098 - 1 * k), X(1055 - 1 * k), sgn * 21.8 - 0.6, sgn * 21.8 + 0.6, Z(362 + 12 * k), Z(359 + 12 * k)), M['blk']))
        parts.append(plate([(1035, 455), (1110, 445), (1112, 462), (1040, 470)], 2.0, 1.0, 'gold', sgn * 20.0))
    return join('Grip', parts)
def build_stock():
    parts = [mat(plathe('st', [(X(1105), 0), (X(1105), 14.0), (X(1200), 14.0), (X(1200), 0)], 10, Z(205)), M['pur'])]
    s = cprism('Stock', cp([(1115, 128), (1290, 135), (1320, 165), (1312, 345), (1262, 348), (1245, 285), (1200, 250), (1160, 245), (1125, 235)], 8), 16.0, 7.0)
    through(s, [(1180, 175), (1270, 175), (1280, 300), (1255, 300), (1225, 250), (1185, 230)], ch=0.8)
    parts.append(mat(bevel(s, 0.3, 1), M['gm']))
    parts.append(plate([(1120, 128), (1285, 132), (1300, 150), (1125, 150)], 22.0, 6.0, 'blk'))   # cheek rest
    parts.append(plate([(1295, 160), (1325, 160), (1322, 345), (1298, 345)], 20.0, 6.0, 'blk'))  # butt pad
    for sgn in (1, -1):
        for (px, py) in ((1125, 185), (1275, 210), (1225, 250)): parts.append(mat(cyl('bs', (X(px), Z(py)), 9.0, sgn * 16.0, sgn * 20.0, 'Y', 12), M['gold']))
        parts.append(plate([(1190, 240), (1240, 275), (1255, 335), (1265, 335), (1250, 270), (1200, 232)], 1.5, 0.6, 'pur', sgn * 16.0))
    parts.append(plate([(1110, 150), (1130, 150), (1140, 245), (1112, 245)], 26.0, 5.0, 'gold'))   # gold rear collar
    return join('Stock', parts)
TRG = [(1015, 285), (1025, 285), (1030, 312), (1018, 314)]
def build_decals():
    for sgn in (1, -1):
        DEC.append(mat(textw('BLACK CLANKER', 95.0, 720, Z(195), sgn, lambda x, z: 37.0), M['gold']))
        DEC.append(mat(textw('MODEL 7 DRUM-12', 60.0, 1000, Z(160), sgn, lambda x, z: 31.6), M['gold']))
    return join('Decals', DEC)

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Upper'] = build_upper(); O['Sights'] = build_sights(); O['Pump'] = build_pump()
    O['Receiver'] = build_receiver(); O['Drum'] = build_drum(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gold'])
    O['Decals'] = build_decals()
    O['GlowSlots'] = join('GlowSlots', GLOW)
    O['Glow2Drum'] = join('Glow2Drum', GLOW2)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Launcher', par, {'Trigger': P3(1016, 287), 'Pump': P3(615, 310)})

run(build_all, 'bkc')
