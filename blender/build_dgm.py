# DAD GUM - pearl-white + bronze plasma hand cannon: ribbed white barrel shroud, gunmetal top rib with violet plasma channel,
# gunmetal under-lug with 7 violet lightning windows, bronze cylinder housing with circuit lines, hammer spur, squared trigger guard,
# carbon-fibre grip. Ref: Legendary Grade/Dad Gum.jpg, crop 100,110,1310,700 shear 0.035 scale 0.9. Muzzle px 15, bore py 165, 0.31 mm/px.
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'dgm', 'assets_leg_dgm', 'dgm.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 15, 165, 0.31
C0 = (-0.16, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 0.85, 0.0), C0), 'hero': (rel(0.48, 0.6, 0.2), C0),
         'q_front_hi': (rel(0.48, 0.42, 0.32), C0), 'q_rear_hi': (rel(-0.48, 0.42, 0.32), C0),
         'q_front_low': (rel(0.48, -0.45, -0.18), C0), 'q_rear_right': (rel(-0.48, -0.48, 0.16), C0),
         'front': (rel(0.85, 0.0, 0.0), C0), 'rear': (rel(-0.85, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 0.85), C0), 'under': (rel(0.0, 0.001, -0.85), C0)}
GROUPS = {'upper': ['Shroud', 'Rib', 'Sights', 'Decals'], 'lower': ['Frame', 'Grip', 'Trigger', 'Lug'], 'attach': ['Cylinder', 'Hammer']}

def materials():
    base_materials()
    shiny('dgm', body='#e8e4ee', dark='#55575c', trim='#9a6a2c', seed=9940, rough=0.14)
    M['pearl'] = worn('dgm_pearl', '#ece8f0', '#dcd8e8', metal=0.6, rough=0.14, wear='#ffffff', wear_rough=0.1, edge=0.35, patch=0.2, scratch=0.2, dirt=0.08, seed=9941)
    M['gm'] = worn('dgm_gm', '#6a6c72', '#5a5c62', metal=1.0, rough=0.22, wear='#b8bac0', wear_rough=0.12, edge=0.45, patch=0.3, scratch=0.35, dirt=0.15, seed=9942)
    M['brz'] = worn('dgm_brz', '#9a6a2c', '#8a5c24', metal=1.0, rough=0.2, wear='#e0b070', wear_rough=0.1, edge=0.5, patch=0.25, scratch=0.25, dirt=0.15, seed=9943)
    M['carb'] = worn('dgm_carb', '#1a1a1e', '#2a2a30', metal=0.3, rough=0.3, wear='#4a4a52', wear_rough=0.25, edge=0.3, patch=0.6, scratch=0.2, dirt=0.15, seed=9944)
    M['wht'] = M['brz']
    energy('vio', '#a040ff', 2.2)
    energy('vio2', '#c070ff', 1.4)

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
def plate(pts, hw, ch, m, yc=0.0, b=0.2): return mat(bevel(cprism('pl', cp(pts, 3), hw, ch, yc), b, 1), M[m])
ZC = Z(165)
GLOW, GLOW2, DEC = [], [], []

def build_shroud():
    s = cprism('Shroud', cp([(40, 108), (240, 103), (650, 92), (770, 62), (770, 240), (40, 246)], 14), 14.0, 5.0)
    parts = [mat(bevel(s, 0.2, 1), M['pearl'])]
    for sgn in (1, -1):
        for k in range(6): parts.append(plate([(95 + 26 * k, 128), (110 + 26 * k, 128), (110 + 26 * k, 238), (95 + 26 * k, 238)], 1.2, 0.6, 'pearl', sgn * 14.0))
        parts.append(plate([(260, 150), (750, 140), (750, 215), (260, 225)], 0.8, 0.4, 'pearl', sgn * 14.0))
        for (px, py) in ((280, 210), (420, 225), (730, 205)): parts.append(mat(cyl('sc', (X(px), Z(py)), 1.3, sgn * 14.0, sgn * 15.2, 'Y', 8), M['vio2']))
    parts.append(mat(plathe('mz', [(X(10), 4.5), (X(10), 11.5), (X(14), 13.0), (X(48), 13.0), (X(48), 4.5)], 12, ZC), M['gm']))
    parts.append(mat(plathe('bore', [(X(12), 0), (X(12), 5.0), (X(16), 5.0), (X(16), 0)], 12, ZC), M['carb']))
    for xs in range(280, 740, 45): parts.append(plate([(xs, 236), (xs + 14, 236), (xs + 14, 250), (xs, 250)], 10.0, 2.5, 'gm'))
    for xs in (20, 30, 40): parts.append(mat(plathe('mr', [(X(xs), 0), (X(xs), 14.0), (X(xs + 4), 14.0), (X(xs + 4), 0)], 12, ZC), M['carb']))
    return join('Shroud', parts)
def build_rib():
    r = cprism('Rib', cp([(45, 55), (660, 55), (672, 70), (770, 70), (770, 100), (650, 104), (45, 116)], 4), 8.0, 3.0)
    for sgn in (1, -1): pocket(r, rrect(70, 66, 640, 90, 6), 8.0, depth=3.0, sides=(sgn,), ch=0.3)
    parts = [mat(bevel(r, 0.2, 1), M['gm'])]
    for sgn in (1, -1):
        GLOW.append(flat(rrect(80, 72, 630, 84, 5), sgn, 5.4, 0.6, M['vio']))
        for k in range(6): parts.append(mat(tube_path('ln', [Vector((X(150 + 70 * k + d * 15), sgn * 8.2, Z(68 + (d % 2) * 20))) for d in range(3)], 0.25, M['gm'], 4), M['gm']))
    return join('Rib', parts)
def build_lug():
    l = cprism('Lug', cp([(45, 240), (540, 236), (655, 232), (660, 352), (45, 370)], 8), 10.0, 4.0)
    SL = [(205, 270, 270, 295), (310, 265, 375, 290), (415, 260, 480, 285), (145, 328, 215, 352), (255, 322, 320, 346), (360, 318, 425, 342), (455, 312, 520, 336)]
    for w in SL: through(l, rrect(*w, 10), ch=0.4)
    parts = [mat(bevel(l, 0.2, 1), M['gm'])]
    GLOW.append(mat(bevel(cprism('core', cp([(120, 268), (530, 256), (530, 345), (120, 356)], 4), 6.0, 2.0), 0.2, 1), M['vio']))
    for sgn in (1, -1):
        parts.append(plate([(545, 238), (655, 236), (658, 350), (545, 352)], 1.0, 0.5, 'gm', sgn * 10.0))
        for px in (185, 295, 395, 490): parts.append(mat(cyl('dot', (X(px), Z(278 if px < 400 else 270)), 1.2, sgn * 10.0, sgn * 11.0, 'Y', 8), M['carb']))
        parts.append(mat(cyl('pv', (X(95), Z(292)), 3.0, sgn * 10.0, sgn * 11.5, 'Y', 10), M['vio2']))
    parts.append(plate([(655, 245), (700, 245), (700, 330), (660, 330)], 9.0, 3.0, 'gm'))
    for xs in range(90, 640, 110): parts.append(plate([(xs, 362), (xs + 16, 360), (xs + 16, 372), (xs, 374)], 7.0, 2.0, 'carb'))
    return join('Lug', parts)
def build_cylinder():
    c = cprism('Cylinder', cp([(760, 62), (900, 62), (918, 110), (912, 238), (772, 242)], 10), 21.0, 7.5)
    for sgn in (1, -1): through(c, rrect(800, 95, 860, 110, 6), ch=0.4) if sgn == 1 else None
    parts = [mat(bevel(c, 0.2, 1), M['brz'])]
    for sgn in (1, -1):
        parts.append(plate([(805, 140), (870, 140), (870, 180), (805, 180)], 1.0, 0.4, 'gm', sgn * 21.0))
        for pts in (((790, 200), (820, 175), (870, 175), (895, 150)), ((780, 225), (840, 210), (905, 215)), ((800, 120), (840, 125), (880, 100))):
            parts.append(mat(tube_path('ck', [Vector((X(x), sgn * 21.1, Z(y))) for x, y in pts], 0.3, M['pearl'], 4), M['pearl']))
        for k in range(3): parts.append(mat(cyl('pin', (X(860), Z(275 + 18 * k)), 2.2, sgn * 9.0, sgn * 10.5, 'Y', 8), M['gm']))
    return join('Cylinder', parts)
def build_frame():
    f = cprism('Frame', cp([(770, 232), (905, 228), (985, 208), (992, 245), (905, 300), (770, 300)], 6), 11.0, 4.0)
    parts = [mat(bevel(f, 0.2, 1), M['pearl'])]
    gd = cprism('gd', cp([(740, 255), (880, 255), (875, 345), (760, 345), (740, 320)], 8), 6.0, 2.0); through(gd, rrect(770, 268, 848, 330, 12), ch=0.4)
    parts.append(mat(bevel(gd, 0.2, 1), M['gm']))
    parts.append(plate([(900, 105), (1000, 150), (995, 172), (960, 182), (912, 215)], 11.0, 4.0, 'pearl'))   # backstrap tang
    return join('Frame', parts)
def build_hammer():
    return mat(bevel(cprism('Hammer', cp([(915, 95), (935, 60), (955, 62), (950, 80), (935, 110)], 2), 4.0, 1.2), 0.2, 1), M['gm'])
def build_sights():
    parts = [plate([(48, 40), (75, 40), (75, 58), (48, 58)], 2.0, 0.6, 'gm')]
    rs = cprism('rs', cp([(750, 42), (830, 42), (830, 62), (750, 62)], 3), 7.0, 2.0); pocket(rs, rrect(782, 40, 798, 52, 2), 7.0, depth=2.0, sides=(1,), ch=0.3)
    parts.append(mat(bevel(rs, 0.2, 1), M['gm']))
    parts.append(plate([(835, 44), (858, 44), (858, 62), (835, 62)], 5.0, 1.5, 'gm'))
    return join('Sights', parts)
GRIP = [(880, 215), (990, 205), (1075, 500), (1062, 545), (962, 552), (928, 400), (895, 285)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 14), 15.0, 5.5)
    parts = [mat(bevel(g, 0.2, 1), M['carb'])]
    for sgn in (1, -1):
        for (px, py) in ((975, 235), (1040, 515)): parts.append(mat(cyl('gs', (X(px), Z(py)), 4.0, sgn * 15.0, sgn * 16.2, 'Y', 12), M['gm']))
        parts.append(plate([(890, 220), (985, 212), (990, 228), (895, 236)], 1.0, 0.4, 'gm', sgn * 15.0))
    return join('Grip', parts)
TRG = [(812, 275), (826, 275), (830, 318), (815, 320)]
def build_decals():
    for sgn in (1, -1):
        DEC.append(mat(textw('DAD GUM', 22.0, 790, Z(128), sgn, lambda x, z: 21.4), M['pearl']))
        DEC.append(mat(textw('MODEL 3-PRIME', 32.0, 520, Z(195), sgn, lambda x, z: 15.0), M['brz']))
        DEC.append(mat(textw('CALIBER .30 PLASMA', 26.0, 270, Z(165), sgn, lambda x, z: 15.0), M['brz']))
    return join('Decals', DEC)

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Rib'] = build_rib(); O['Lug'] = build_lug(); O['Cylinder'] = build_cylinder()
    O['Frame'] = build_frame(); O['Hammer'] = build_hammer(); O['Sights'] = build_sights(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['gm'])
    O['Decals'] = build_decals()
    O['GlowPlasma'] = join('GlowPlasma', GLOW)
    O['Glow2Pins'] = join('Glow2Pins', [o for o in [] ] or [mat(cyl('led', (X(905), Z(205)), 2.5, -12.0, 12.0, 'Y', 10), M['vio2'])])
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'HandCannon', par, {'Trigger': P3(815, 277), 'Hammer': P3(930, 100), 'Cylinder': P3(840, 165)})

run(build_all, 'dgm')
