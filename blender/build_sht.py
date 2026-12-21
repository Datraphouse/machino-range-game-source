# SHTGN-EXE - long carbon-plate energy shotgun: chisel shroud with lattice top, four strapped glowing cells with copper hooks,
# ribbed pump forend, coil + drum receiver, skeleton grip, disc-hinged arm stock with spike (Legendary Grade).
# Ref: Legendary Grade/ShtGun ref.jpg, middle profile crop 35,225,1140,505 MIRRORED (muzzle left). Muzzle px 0, bore py 110, 0.85 mm/px (~940 mm).
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'sht', 'assets_leg_sht', 'sht.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 0, 110, 0.85
C0 = (-0.46, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.2, 0.0), C0), 'hero': (rel(1.2, 1.5, 0.5), C0),
         'q_front_hi': (rel(1.2, 1.0, 0.8), C0), 'q_rear_hi': (rel(-1.2, 1.0, 0.8), C0),
         'q_front_low': (rel(1.2, -1.1, -0.45), C0), 'q_rear_right': (rel(-1.2, -1.2, 0.4), C0),
         'front': (rel(2.2, 0.0, 0.0), C0), 'rear': (rel(-2.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.2), C0), 'under': (rel(0.0, 0.001, -2.2), C0)}
GROUPS = {'upper': ['Shroud', 'Cells', 'Decals'], 'lower': ['Receiver', 'Grip', 'Trigger', 'Stock'], 'attach': ['Pump', 'Lower', 'Lines']}

def materials():
    base_materials()
    shiny('sht', body='#3a3a3a', dark='#262626', trim='#8a8a8a', seed=9790, rough=0.3)
    M['carbon'] = worn('sht_carbon', '#3a3b3d', '#2e2f31', metal=0.6, rough=0.34, wear='#8a8c8e', wear_rough=0.2, edge=0.6, patch=0.35, scratch=0.45, dirt=0.35, seed=9791)
    M['dark'] = worn('sht_dark', '#242527', '#1c1d1f', metal=0.8, rough=0.35, wear='#6a6c6e', wear_rough=0.2, edge=0.6, patch=0.3, scratch=0.4, dirt=0.35, seed=9792)
    M['steel'] = worn('sht_steel', '#505254', '#46484a', metal=0.95, rough=0.28, wear='#b0b2b4', wear_rough=0.15, edge=0.7, patch=0.25, scratch=0.45, dirt=0.3, seed=9793)
    M['copper'] = worn('sht_copper', '#a8683a', '#985c32', metal=1.0, rough=0.24, wear='#f0b080', wear_rough=0.12, edge=0.5, patch=0.2, scratch=0.3, dirt=0.25, seed=9794)
    M['glass'] = worn('sht_glass', '#c8a070', '#b89060', metal=0.3, rough=0.12, wear='#f0d8b0', wear_rough=0.1, edge=0.4, scratch=0.1, dirt=0.1, seed=9795)
    M['wht'] = worn('sht_wht', '#e4e6e8', None, metal=0.0, rough=0.45, wear='#a4a6a8', wear_metal=0.0, edge=0.2, scratch=0.1, dirt=0.1, seed=9796)
    energy('amber', '#ffa020', 1.7)
    energy('gold', '#ffd040', 1.3)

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
def pipe(pts_px, y, r=2.2, m='copper'): return mat(tube_path('pp', [Vector((P(*p)[0], y, P(*p)[1])) for p in pts_px], r, M[m], 6), M[m])

GLOW, GLOW2, DEC = [], [], []
CELLS = (405, 485, 545, 620)

def build_shroud():
    s = cprism('Shroud', cp([(0, 42), (22, 22), (690, 22), (720, 40), (740, 100), (380, 102), (0, 100)], 10), 26.0, 9.0)
    cut(s, cyl('bore', (X(300), Z(110)), 14.0, X(760), X(-10), 'X', 16))
    for sgn in (1, -1):
        pocket(s, [(30, 35), (370, 35), (370, 60), (30, 60)], 26.0, depth=2.5, sides=(sgn,), ch=1.2)
        pocket(s, rrect(120, 68, 360, 92, 6), 26.0, depth=2.0, sides=(sgn,), ch=0.8)
    for xs in range(60, 360, 45): through(s, [(xs, 26), (xs + 25, 26), (xs + 18, 33), (xs + 7, 33)], ch=0.5)
    parts = [mat(bevel(s, 0.4, 1), M['carbon'])]
    lat = cprism('lat', cp([(380, 10), (700, 10), (720, 28), (380, 28)], 4), 22.0, 5.0)      # raised lattice deck
    for xs in range(400, 690, 40): through(lat, [(xs, 14), (xs + 30, 14), (xs + 15, 24)], ch=0.4)
    parts.append(mat(bevel(lat, 0.3, 1), M['dark']))
    for xs in range(410, 700, 70):                                                          # diagonal straps over the deck
        parts.append(mat(bevel(cprism('st', cp([(xs, 6), (xs + 14, 6), (xs - 15, 120), (xs - 29, 120)], 2), 28.5, 2.0), 0.2, 1), M['dark']))
    for sgn in (1, -1):
        DEC.append(mat(textw('SHTGN-EXE - PATTERN: CW-V1.2', 220.0, 245, Z(128), sgn, lambda x, z: 22.5), M['wht']))
        parts.append(flat([(40, 40), (70, 40), (55, 65)], sgn, 26.0, 1.2, M['steel']))
        GLOW.append(mat(gbox('gl', X(100), X(40), sgn * 14.0, sgn * 15.2, Z(128), Z(104)), M['amber']))
    GLOW.append(mat(cyl('mz', (0.0, Z(110)), 11.0, -2.0, 1.5, 'X', 16), M['amber']))
    return join('Shroud', parts)
def build_lower():
    l = cprism('Lower', cp([(10, 195), (0, 140), (380, 105), (380, 135), (200, 140), (200, 195)], 8), 20.0, 7.0)
    parts = [mat(bevel(l, 0.4, 1), M['carbon'])]
    parts.append(mat(plathe('bt', [(X(0), 0), (X(0), 12.0), (X(760), 12.0), (X(760), 0)], 10, Z(115)), M['steel']))
    parts.append(mat(plathe('mt', [(X(160), 0), (X(160), 9.0), (X(740), 9.0), (X(740), 0)], 10, Z(165)), M['dark']))
    return join('Lower', parts)
def build_pump():
    p = cprism('Pump', cp([(255, 145), (500, 145), (495, 195), (262, 195)], 7), 24.0, 7.0)
    for xs in range(270, 490, 9):
        for sgn in (1, -1): cut(p, gbox('rb', X(xs + 4), X(xs), sgn * 25.0 - 3.0, sgn * 25.0 + 3.0, Z(188), Z(152)))
    return mat(bevel(p, 0.3, 1), M['dark'])
def build_cells():
    parts = []
    for cx in CELLS:
        for sgn in (1, -1):
            yc = sgn * 30.0
            c = cprism('cell', cp([(cx - 20, 100), (cx + 20, 100), (cx + 20, 140), (cx - 20, 140)], 5), 14.0, 4.0, yc)
            parts.append(mat(bevel(c, 0.3, 1), M['glass']))
            GLOW.append(mat(cyl('core', (X(cx), Z(120)), 9.0, yc - 15.0, yc + 15.0, 'Y', 12), M['amber']))
            parts.append(pipe([(cx - 5, 100), (cx - 10, 70), (cx + 15, 45), (cx + 35, 20), (cx + 50, 15)], yc * 0.95))
            for k in (-1, 1): parts.append(mat(gbox('cl', X(cx + 22), X(cx - 22), yc - 15.0, yc + 15.0, Z(120) + k * 12.0 - 1.5, Z(120) + k * 12.0 + 1.5), M['steel']))
    return join('Cells', parts)
def build_receiver():
    r = cprism('Receiver', cp([(700, 30), (770, 55), (780, 70), (860, 105), (862, 150), (840, 158), (760, 158), (740, 145), (700, 130)], 8), 22.0, 7.0)
    parts = [mat(bevel(r, 0.4, 1), M['dark'])]
    for k in range(7): parts.append(mat(plathe('cs', [(X(738 + 5 * k), 0), (X(738 + 5 * k), 16.0), (X(741 + 5 * k), 16.0), (X(741 + 5 * k), 0)], 8, Z(75)), M['copper']))
    dr = plathe('drum', [(X(780), 0), (X(780), 30.0), (X(785), 34.0), (X(835), 34.0), (X(840), 30.0), (X(840), 0)], 14, Z(90))
    parts.append(mat(bevel(dr, 0.3, 1), M['dark']))
    for sgn in (1, -1):
        parts.append(mat(cyl('dc', (X(810), Z(90)), 24.0, sgn * 22.0, sgn * 26.0, 'Y', 16), M['steel']))
        parts.append(mat(cyl('dh', (X(810), Z(90)), 9.0, sgn * 25.0, sgn * 28.0, 'Y', 12), M['dark']))
    parts.append(pipe([(790, 60), (800, 40), (830, 38), (848, 50)], 0.0, 2.5, 'steel'))
    parts.append(mat(bevel(cprism('rl', cp([(835, 75), (1000, 75), (1000, 110), (835, 110)], 6), 14.0, 4.5), 0.3, 1), M['carbon']))
    return join('Receiver', parts)
def build_stock():
    b = cprism('Stock', cp([(900, 70), (920, 52), (1030, 55), (1045, 70), (1040, 105), (905, 105)], 8), 20.0, 7.0)
    for sgn in (1, -1): pocket(b, rrect(925, 65, 1025, 95, 5), 20.0, depth=2.0, sides=(sgn,), ch=0.8)
    parts = [mat(bevel(b, 0.4, 1), M['carbon'])]
    arm = cprism('arm', cp([(855, 105), (900, 105), (1010, 150), (995, 185), (860, 125)], 8), 16.0, 5.5)
    parts.append(mat(bevel(arm, 0.3, 1), M['dark']))
    for k in range(3): parts.append(mat(cyl('ac', (X(925 + 25 * k), Z(140 + 10 * k)), 13.0, -17.0, 17.0, 'Y', 12), M['steel']))
    for sgn in (1, -1):
        parts.append(mat(cyl('ds', (X(1040), Z(160)), 42.0, sgn * 0.0, sgn * 18.0, 'Y', 20), M['dark']))
        for rr in (32.0, 20.0): parts.append(mat(cyl('dr', (X(1040), Z(160)), rr, sgn * 18.0, sgn * 20.0, 'Y', 20), M['steel']))
    parts.append(mat(bevel(cprism('sp', cp([(1060, 105), (1065, 60), (1092, 60), (1080, 105)], 3), 9.0, 3.0), 0.2, 1), M['dark']))
    parts.append(mat(bevel(cprism('bp', cp([(1075, 120), (1090, 120), (1090, 200), (1075, 200)], 3), 18.0, 4.0), 0.2, 1), M['dark']))
    return join('Stock', parts)
GRIP = [(790, 150), (840, 140), (880, 245), (870, 275), (825, 278), (800, 200)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 6), 15.0, 5.0)
    for hole in ([(812, 165), (835, 162), (830, 200)], [(818, 210), (845, 200), (855, 245)], [(825, 225), (850, 260), (830, 265)]):
        through(g, hole, ch=2.0)
    parts = [mat(bevel(g, 0.3, 1), M['dark'])]
    gd = cprism('gd', cp([(760, 140), (800, 140), (800, 175), (770, 175)], 4), 8.0, 2.5); through(gd, rrect(770, 148, 795, 170, 4), ch=0.5)
    parts.append(mat(bevel(gd, 0.2, 1), M['steel']))
    return join('Grip', parts)
def build_lines():
    parts = []
    for sgn in (1, -1):
        y = sgn * 27.0
        parts.append(pipe([(380, 78), (520, 80), (690, 82), (740, 75)], y, 1.8))
        parts.append(pipe([(380, 85), (520, 88), (690, 90), (750, 95)], y, 1.4, 'steel'))
    return join('Lines', parts)
TRG = [(775, 140), (788, 140), (792, 165), (782, 170)]

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Lower'] = build_lower(); O['Pump'] = build_pump(); O['Cells'] = build_cells()
    O['Receiver'] = build_receiver(); O['Stock'] = build_stock(); O['Grip'] = build_grip(); O['Lines'] = build_lines()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['steel'])
    O['Decals'] = join('Decals', DEC)
    O['GlowCells'] = join('GlowCells', GLOW)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Shotgun', par, {'Trigger': P3(780, 142), 'Pump': P3(380, 170)})

run(build_all, 'sht')
