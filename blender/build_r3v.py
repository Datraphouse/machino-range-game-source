# R3V0LV3R - skeletal hand cannon: carbon drum cylinder, twin copper diamond cells with glowing spiral cores, X-wedge barrel shroud,
# top strap, lower rail with lightening hole, copper coolant lines, open-frame grip (Legendary Grade).
# Ref: Legendary Grade/R3V0LV3R ref.jpg, left profile crop 40,55,1145,565 MIRRORED (muzzle left), x1 grid px. Muzzle px 35, bore py 150, 0.38 mm/px (~400 mm).
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'r3v', 'assets_leg_r3v', 'r3v.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 35, 150, 0.38
C0 = (-0.2, 0, -0.02)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.0, 0.0), C0), 'hero': (rel(0.5, 0.65, 0.22), C0),
         'q_front_hi': (rel(0.5, 0.45, 0.35), C0), 'q_rear_hi': (rel(-0.5, 0.45, 0.35), C0),
         'q_front_low': (rel(0.5, -0.5, -0.2), C0), 'q_rear_right': (rel(-0.5, -0.55, 0.18), C0),
         'front': (rel(0.95, 0.0, 0.0), C0), 'rear': (rel(-0.95, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 1.0), C0), 'under': (rel(0.0, 0.001, -1.0), C0)}
GROUPS = {'upper': ['Shroud', 'Strap', 'Cells', 'Decals'], 'lower': ['Frame', 'Grip', 'Trigger', 'Rail'], 'attach': ['Cylinder', 'Lines']}

def materials():
    base_materials()
    shiny('r3v', body='#3a3c3e', dark='#262729', trim='#8a8c8e', seed=9770, rough=0.3)
    M['steel'] = worn('r3v_steel', '#4a4c4e', '#404244', metal=0.95, rough=0.3, wear='#a8aaac', wear_rough=0.15, edge=0.7, patch=0.25, scratch=0.45, dirt=0.35, seed=9771)
    M['dark'] = worn('r3v_dark', '#2a2b2d', '#232426', metal=0.8, rough=0.35, wear='#7a7c7e', wear_rough=0.2, edge=0.6, patch=0.25, scratch=0.4, dirt=0.35, seed=9772)
    M['bronze'] = worn('r3v_bronze', '#6a4a36', '#5a3e2e', metal=1.0, rough=0.3, wear='#c89a70', wear_rough=0.15, edge=0.6, patch=0.3, scratch=0.4, dirt=0.35, seed=9773)
    M['copper'] = worn('r3v_copper', '#b06a3a', '#a05e32', metal=1.0, rough=0.24, wear='#f0b080', wear_rough=0.12, edge=0.5, patch=0.2, scratch=0.3, dirt=0.25, seed=9774)
    M['carbon'] = worn('r3v_carbon', '#1e1f21', '#2a2b2e', metal=0.3, rough=0.32, wear='#55575a', wear_rough=0.3, edge=0.4, patch=0.4, scratch=0.2, dirt=0.2, seed=9775)
    M['wht'] = worn('r3v_wht', '#e4e6e8', None, metal=0.0, rough=0.45, wear='#a4a6a8', wear_metal=0.0, edge=0.2, scratch=0.1, dirt=0.1, seed=9776)
    energy('orb', '#ffa030', 1.6)
    energy('amber', '#ffc040', 1.3)
    M['decal'] = M['wht']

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
def pipe(pts_px, y, r=1.4): return mat(tube_path('pp', [Vector((P(*p)[0], y, P(*p)[1])) for p in pts_px], r, M['copper'], 6), M['copper'])

GLOW, GLOW2, DEC = [], [], []
CELLS = (240, 450)

def build_shroud():
    zc = Z(150)
    core = plathe('Shroud', [(X(40), 0), (X(40), 10.0), (X(48), 12.5), (X(600), 12.5), (X(600), 0)], 8, zc)
    cut(core, cyl('bore', (X(300), zc), 5.0, X(620), X(20), 'X', 14))
    parts = [mat(bevel(core, 0.3, 1), M['dark'])]
    # X-wedge plates between / in front of the cells: chamfered triangles pointing at the bore line, both sides
    for (a, b) in ((40, 160), (325, 365), (535, 600)):
        m = (a + b) / 2
        for top in (True, False):
            y0 = 60 if top else 240
            tri = [(a, y0), (b, y0), (m, 150)] if b - a > 60 else [(a - 25, y0), (b + 25, y0), (m, 150)]
            t = cprism('xw', cp(tri, 4), 15.0, 4.5); parts.append(mat(bevel(t, 0.3, 1), M['steel']))
    for x0 in (300, 380, 520): parts.append(mat(plathe('cl', [(X(x0), 0), (X(x0), 15.0), (X(x0 + 10), 15.0), (X(x0 + 10), 0)], 8, zc), M['steel']))
    ft = cprism('ft', cp([(35, 15), (200, 15), (190, 40), (120, 95)], 4), 9.0, 3.0)   # front sight wedge on the strap
    parts.append(mat(bevel(ft, 0.3, 1), M['dark']))
    return join('Shroud', parts)
def build_cells():
    zc = Z(150); parts = []
    for cx in CELLS:
        d = [(cx - 62, 150), (cx, 88), (cx + 62, 150), (cx, 212)]          # diamond housing (side), copper
        h = cprism('cell', cp(d, 8), 19.0, 6.0);
        for sgn in (1, -1): pocket(h, [(cx - 38, 150), (cx, 112), (cx + 38, 150), (cx, 188)], 19.0, depth=4.0, sides=(sgn,), ch=1.2)
        parts.append(mat(bevel(h, 0.3, 1), M['bronze']))
        for sgn in (1, -1):
            for (px, py) in ((cx - 42, 150), (cx + 42, 150), (cx, 108), (cx, 192)): parts.append(kpin((px, py), sgn, 19.0, 2.2, M['steel'], h=1.2))
            GLOW.append(mat(cyl('orb', (X(cx), zc), 6.0, sgn * 14.5, sgn * 17.2, 'Y', 16), M['orb']))
            for k in range(3):                                            # spiral arms on the core
                a0 = k * 2.09
                GLOW.append(mat(tube_path('sp', [Vector((X(cx) + (3 + 1.6 * t) * cos(a0 + t * 0.9), sgn * 17.6, zc + (3 + 1.6 * t) * sin(a0 + t * 0.9))) for t in range(6)], 0.6, M['orb'], 4), M['orb']))
    for sgn in (1, -1): DEC.append(mat(textw('HAMMR-EXE', 34.0, 345, Z(80), sgn, lambda x, z: 15.0), M['wht']))
    return join('Cells', parts)
def build_cylinder():
    zc = Z(130)
    prof = [(X(598), 0), (X(598), 22.0), (X(604), 24.5), (X(705), 24.5), (X(708), 23.5), (X(712), 24.5), (X(718), 23.5), (X(722), 24.5), (X(728), 23.5), (X(732), 24.5), (X(745), 24.5), (X(752), 20.0), (X(752), 0)]
    c = plathe('Cylinder', prof, 12, zc)
    for k in range(6):                                                    # flutes
        a = k * pi / 3; y, z = 24.5 * cos(a), zc + 24.5 * sin(a)
        cut(c, cyl('fl', (y, z), 4.0, X(690), X(615), 'X', 8) if False else gbox('fl', X(690), X(615), y - 3.0, y + 3.0, z - 3.0, z + 3.0))
    parts = [mat(bevel(c, 0.3, 1), M['carbon'])]
    parts.append(mat(plathe('ax', [(X(590), 0), (X(590), 6.0), (X(770), 6.0), (X(770), 0)], 8, zc), M['steel']))
    return join('Cylinder', parts)
def build_strap():
    s = cprism('Strap', cp([(195, 18), (820, 18), (900, 48), (905, 70), (870, 80), (815, 42), (200, 42)], 5), 8.0, 3.0)
    parts = [mat(bevel(s, 0.3, 1), M['steel'])]
    for xa in (200, 470, 580, 760): parts.append(mat(bevel(cprism('cl', cp([(xa, 8), (xa + 25, 8), (xa + 25, 52), (xa, 52)], 3), 10.0, 2.5), 0.2, 1), M['dark']))
    rs = cprism('rs', cp([(615, 2), (650, 2), (652, 22), (612, 22)], 2), 5.0, 1.5); cut(rs, gbox('n', X(636), X(628), -1.2, 1.2, Z(0), Z(12)))
    parts.append(mat(bevel(rs, 0.2, 1), M['dark']))
    hm = cprism('hm', cp([(860, 70), (900, 45), (945, 40), (905, 85)], 2), 4.0, 1.4)   # hammer spur
    parts.append(mat(bevel(hm, 0.2, 1), M['steel']))
    for sgn in (1, -1): DEC.append(mat(textw('TACTICAL DRAWBAR', 40.0, 470, Z(30), sgn, lambda x, z: 8.0), M['wht']))
    return join('Strap', parts)
def build_rail():
    r = cprism('Rail', cp([(40, 258), (700, 255), (712, 270), (700, 300), (60, 300), (40, 285)], 6), 10.0, 3.5)
    through(r, [(85 + 14 * cos(a * pi / 6), 278 + 14 * sin(a * pi / 6)) for a in range(12)], ch=0.8)
    for sgn in (1, -1): pocket(r, rrect(140, 266, 560, 290, 6), 10.0, depth=2.0, sides=(sgn,), ch=0.6)
    parts = [mat(bevel(r, 0.3, 1), M['dark'])]
    for xa in (220, 435):
        parts.append(mat(cyl('bt', (X(xa), Z(318)), 8.0, -9.0, 9.0, 'Y', 10), M['steel']))
        parts.append(mat(bevel(cprism('bk', cp([(xa - 15, 232), (xa + 15, 232), (xa + 15, 315), (xa - 15, 315)], 3), 14.0, 3.0), 0.2, 1), M['steel']))
    parts.append(mat(bevel(cprism('lk', cp([(520, 200), (570, 200), (580, 300), (515, 300)], 6), 13.0, 4.0), 0.3, 1), M['steel']))
    return join('Rail', parts)
GRIP = [(830, 190), (905, 70), (985, 190), (1065, 385), (1062, 465), (1010, 500), (950, 490), (935, 400), (885, 305), (840, 290)]
def build_frame():
    f = cprism('Frame', cp([(700, 190), (850, 160), (900, 200), (880, 300), (845, 300), (840, 330), (720, 330), (705, 300)], 6), 13.0, 4.5)
    through(f, rrect(760, 240, 838, 300, 10), ch=0.6)
    parts = [mat(bevel(f, 0.3, 1), M['steel'])]
    gb = cprism('gb', cp([(718, 300), (850, 330), (848, 345), (720, 318)], 3), 8.0, 2.5); parts.append(mat(bevel(gb, 0.2, 1), M['dark']))
    return join('Frame', parts)
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 15.0, 5.5)
    for hole in ([(920, 230), (965, 225), (950, 280)], [(960, 300), (1010, 300), (1000, 360), (950, 345)], [(1020, 360), (1040, 410), (1005, 405)], [(915, 270), (945, 300), (905, 300)]):
        through(g, hole, ch=3.0)
    parts = [mat(bevel(g, 0.3, 1), M['dark'])]
    for sgn in (1, -1):
        for (px, py) in ((900, 140), (990, 330), (1040, 440), (960, 470)): parts.append(kpin((px, py), sgn, 15.0, 2.4, M['steel'], h=1.2))
        GLOW2.append(mat(cyl('led', (X(890), Z(245)), 3.2, sgn * 15.0, sgn * 16.4, 'Y', 12), M['amber']))
        parts.append(flat([(985, 430), (1010, 420), (1035, 430), (1010, 455)], sgn, 15.0, 1.0, M['dark']))
    lan = cprism('ln', cp([(1010, 495), (1055, 480), (1060, 500), (1015, 512)], 2), 5.0, 1.5); parts.append(mat(bevel(lan, 0.2, 1), M['dark']))
    return join('Grip', parts)
def build_lines():
    parts = []
    for sgn in (1, -1):
        y = sgn * 16.5
        parts.append(pipe([(850, 100), (820, 140), (800, 215), (700, 222), (600, 230), (500, 245), (480, 200), (470, 110)], y))
        parts.append(pipe([(500, 250), (300, 255), (255, 240), (260, 110), (300, 95)], y * 0.98))
    return join('Lines', parts)
TRG = [(805, 240), (820, 240), (835, 285), (830, 300), (818, 300), (808, 270)]

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Cells'] = build_cells(); O['Cylinder'] = build_cylinder(); O['Strap'] = build_strap()
    O['Rail'] = build_rail(); O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Lines'] = build_lines()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['steel'])
    O['Decals'] = join('Decals', DEC)
    O['GlowOrb'] = join('GlowOrb', GLOW)
    O['Glow2Led'] = join('Glow2Led', GLOW2)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Revolver', par, {'Trigger': P3(810, 242), 'Cylinder': P3(675, 130)})

run(build_all, 'r3v')
