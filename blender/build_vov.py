# VICTORY OF VICTORIES - pink/navy hand cannon: LED-dot slide with diagonal yellow/blue racing stripes, bronze phoenix cylinder,
# slotted underbarrel shroud, top rail + mini holo sight, rubber grip with raised panels (Legendary Grade).
# Ref: Legendary Grade/Victory Of Victories ref.jpg, side crop 85,40,790,435 (muzzle left). Muzzle px 5, bore py 120, 0.43 mm/px (~300 mm).
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'vov', 'assets_leg_vov', 'vov.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 120, 0.43
C0 = (-0.15, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 0.9, 0.0), C0), 'hero': (rel(0.45, 0.6, 0.2), C0),
         'q_front_hi': (rel(0.45, 0.42, 0.32), C0), 'q_rear_hi': (rel(-0.45, 0.42, 0.32), C0),
         'q_front_low': (rel(0.45, -0.46, -0.18), C0), 'q_rear_right': (rel(-0.45, -0.5, 0.16), C0),
         'front': (rel(0.9, 0.0, 0.0), C0), 'rear': (rel(-0.9, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 0.9), C0), 'under': (rel(0.0, 0.001, -0.9), C0)}
GROUPS = {'upper': ['Slide', 'Optic', 'Decals'], 'lower': ['Frame', 'Grip', 'Trigger', 'Shroud'], 'attach': ['Cylinder']}

def materials():
    base_materials()
    shiny('vov', body='#d86a8e', dark='#2a3a5e', trim='#e8a0b8', seed=9820, rough=0.3)
    M['pink'] = worn('vov_pink', '#d4708e', '#c86282', metal=0.6, rough=0.32, wear='#e8e4e6', wear_rough=0.2, wear_metal=0.9, edge=0.7, patch=0.35, scratch=0.5, dirt=0.3, seed=9821)
    M['navy'] = worn('vov_navy', '#2e3e62', '#283656', metal=0.6, rough=0.36, wear='#a8acb4', wear_rough=0.2, wear_metal=0.9, edge=0.7, patch=0.35, scratch=0.5, dirt=0.35, seed=9822)
    M['silver'] = worn('vov_silver', '#a8acb2', '#9ca0a6', metal=0.95, rough=0.28, wear='#e0e2e6', wear_rough=0.15, edge=0.6, patch=0.3, scratch=0.5, dirt=0.35, seed=9823)
    M['dark'] = worn('vov_dark', '#2a2c30', '#222428', metal=0.85, rough=0.35, wear='#7a7c80', wear_rough=0.2, edge=0.6, patch=0.3, scratch=0.4, dirt=0.35, seed=9824)
    M['bronze'] = worn('vov_bronze', '#8a6a48', '#7a5c3e', metal=1.0, rough=0.3, wear='#d0b08a', wear_rough=0.15, edge=0.6, patch=0.3, scratch=0.4, dirt=0.4, seed=9825)
    M['yellow'] = worn('vov_yellow', '#e0b830', '#d0a828', metal=0.4, rough=0.4, wear='#e8e4e6', wear_rough=0.2, wear_metal=0.9, edge=0.6, patch=0.3, scratch=0.5, dirt=0.3, seed=9826)
    M['blue'] = worn('vov_blue', '#3a7ad0', '#3470c0', metal=0.4, rough=0.4, wear='#e8e4e6', wear_rough=0.2, wear_metal=0.9, edge=0.6, patch=0.3, scratch=0.5, dirt=0.3, seed=9827)
    M['grip'] = worn('vov_grip', '#6a6e76', '#5e626a', metal=0.2, rough=0.6, wear='#9a9ea6', wear_rough=0.5, edge=0.4, patch=0.4, scratch=0.3, dirt=0.4, seed=9828)
    M['wht'] = worn('vov_wht', '#f0e8ec', None, metal=0.0, rough=0.45, wear='#a4a6a8', wear_metal=0.0, edge=0.2, scratch=0.1, dirt=0.1, seed=9829)
    energy('pink', '#ff40c0', 1.6)
    energy('holo', '#ff60d0', 1.3)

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

GLOW, GLOW2, DEC = [], [], []

def build_slide():
    s = cprism('Slide', cp([(15, 60), (405, 58), (405, 160), (15, 160)], 8), 15.0, 9.0)
    cut(s, cyl('bore', (X(200), Z(120)), 6.5, X(420), X(0), 'X', 16))
    for sgn in (1, -1): pocket(s, rrect(230, 120, 395, 150, 4), 15.0, depth=1.0, sides=(sgn,), ch=0.4)
    parts = [mat(bevel(s, 0.3, 1), M['pink'])]
    for xs in range(78, 112, 6): parts.append(mat(gbox('sr', X(xs + 3), X(xs), -15.6, 15.6, Z(150), Z(92)), M['dark']))
    parts.append(mat(bevel(cprism('mz', cp([(3, 92), (25, 92), (25, 148), (3, 148)], 3), 13.0, 3.5), 0.3, 1), M['dark']))
    parts.append(mat(bevel(cprism('fs', cp([(25, 60), (45, 60), (42, 48), (28, 48)], 2), 3.0, 1.0), 0.2, 1), M['dark']))
    r = cprism('rail', cp([(270, 50), (410, 50), (410, 60), (270, 60)], 2), 8.0, 1.8)
    for xs in range(275, 405, 10): cut(r, gbox('rt', X(xs + 5), X(xs), -9.0, 9.0, Z(54), Z(48)))
    parts.append(mat(bevel(r, 0.2, 1), M['dark']))
    for sgn in (1, -1):
        parts.append(flat([(290, 160), (330, 160), (420, 60), (380, 60)], sgn, 15.0, 0.5, M['navy']))      # diagonal racing stripes
        parts.append(flat([(330, 160), (350, 160), (440, 60), (420, 60)], sgn, 15.0, 0.6, M['yellow']))
        parts.append(flat([(350, 160), (366, 160), (456, 60), (440, 60)], sgn, 15.0, 0.6, M['blue']))
        for row in range(2):
            for k in range(17): GLOW2.append(mat(cyl('ld', (X(32 + 10 * k), Z(66 + 9 * row)), 1.5, sgn * 15.0, sgn * 15.7, 'Y', 6), M['pink']))
        for row in range(4):
            for k in range(8): GLOW2.append(mat(cyl('ld', (X(125 + 10 * k), Z(104 + 10 * row)), 1.5, sgn * 15.0, sgn * 15.7, 'Y', 6), M['pink']))
        DEC.append(mat(textw('VICTORIOUS // L.A. FOUNDRY // LOT A-1', 70.0, 312, Z(132), sgn, lambda x, z: 14.2), M['wht']))
    for xs in (60, 215):
        parts.append(mat(bevel(cprism('ss', cp([(xs, 56), (xs + 8, 56), (xs + 8, 162), (xs, 162)], 2), 16.2, 3.0), 0.2, 1), M['silver']))
    return join('Slide', parts)
def build_shroud():
    s = cprism('Shroud', cp([(15, 165), (380, 165), (380, 215), (15, 215)], 8), 13.0, 7.5)
    for xs in (100, 160, 220): through(s, rrect(xs, 172, xs + 35, 182, 5), ch=0.6)
    for xs in (70, 130, 190, 250): through(s, rrect(xs, 199, xs + 40, 209, 5), ch=0.6)
    parts = [mat(bevel(s, 0.3, 1), M['navy'])]
    for sgn in (1, -1): parts.append(mat(cyl('sc', (X(40), Z(185)), 5.0, sgn * 13.0, sgn * 14.5, 'Y', 10), M['dark']))
    for xs in (30, 85, 290, 350):
        parts.append(mat(bevel(cprism('sb', cp([(xs, 162), (xs + 10, 162), (xs + 10, 218), (xs, 218)], 2), 14.5, 3.0), 0.2, 1), M['dark']))
    return join('Shroud', parts)
def build_frame():
    f = cprism('Frame', cp([(380, 60), (530, 62), (580, 70), (595, 110), (560, 170), (525, 175), (520, 250), (440, 250), (440, 195), (380, 215)], 8), 17.0, 9.0)
    through(f, rrect(455, 195, 515, 240, 10), ch=1.0)
    for sgn in (1, -1): pocket(f, [(505, 80), (570, 85), (580, 110), (510, 160)], 17.0, depth=1.0, sides=(sgn,), ch=0.4)
    parts = [mat(bevel(f, 0.3, 1), M['silver'])]
    for sgn in (1, -1):
        parts.append(flat([(500, 70), (530, 70), (480, 165), (450, 165)], sgn, 17.0, 0.6, M['yellow']))
        parts.append(flat([(530, 70), (550, 70), (500, 165), (480, 165)], sgn, 17.0, 0.6, M['blue']))
        parts.append(mat(cyl('pn', (X(480), Z(232)), 3.0, sgn * 17.0, sgn * 18.2, 'Y', 8), M['dark']))
    hm = cprism('hm', cp([(570, 75), (600, 65), (605, 80), (585, 100)], 2), 4.0, 1.3); parts.append(mat(bevel(hm, 0.2, 1), M['dark']))
    return join('Frame', parts)
def build_cylinder():
    zc = Z(120)
    c = plathe('Cylinder', [(X(410), 0), (X(410), 15.0), (X(416), 18.5), (X(494), 18.5), (X(500), 15.0), (X(500), 0)], 14, zc)
    for k in range(6):
        a = k * pi / 3; y, z = 18.5 * cos(a), zc + 18.5 * sin(a)
        cut(c, gbox('fl', X(488), X(422), y - 2.2, y + 2.2, z - 2.2, z + 2.2))
    parts = [mat(bevel(c, 0.3, 1), M['bronze'])]
    for sgn in (1, -1):                                                     # phoenix crest plate on the cylinder window
        crest = [(430, 100), (455, 92), (480, 100), (475, 120), (455, 145), (435, 120)]
        parts.append(flat(crest, sgn, 18.3, 0.8, M['bronze']))
        for k in range(3): parts.append(flat([(437 + 3 * k, 104 + 5 * k), (473 - 3 * k, 104 + 5 * k), (471 - 3 * k, 107 + 5 * k), (439 + 3 * k, 107 + 5 * k)], sgn, 19.1, 0.5, M['bronze']))
    return join('Cylinder', parts)
def build_optic():
    b = cprism('Optic', cp([(420, 48), (500, 48), (500, 30), (470, 8), (440, 8), (425, 30)], 5), 11.0, 3.5)
    through(b, rrect(440, 15, 480, 40, 4), ch=0.5)
    parts = [mat(bevel(b, 0.3, 1), M['dark'])]
    GLOW.append(mat(gbox('holo', X(462), X(458), -8.0, 8.0, Z(40), Z(15)), M['holo']))
    return join('Optic', parts)
GRIP = [(525, 165), (630, 150), (662, 200), (700, 378), (690, 392), (605, 392), (578, 300), (548, 222)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 18.0, 9.0)
    parts = [mat(bevel(g, 0.3, 1), M['grip'])]
    for sgn in (1, -1):
        for pan in ([(600, 230), (640, 215), (655, 265), (615, 285)], [(615, 295), (660, 280), (680, 350), (635, 370)]):
            parts.append(mat(bevel(cprism('gp', cp(pan, 4), 1.2, 0.8, sgn * 18.4), 0.2, 1), M['silver']))
        parts.append(mat(cyl('gs', (X(600), Z(190)), 5.0, sgn * 18.0, sgn * 19.2, 'Y', 12), M['dark']))
        DEC.append(mat(textw('SENSORY', 28.0, 655, Z(372), sgn, lambda x, z: 19.0), M['wht']))
    return join('Grip', parts)
TRG = [(468, 200), (480, 200), (485, 235), (474, 238)]

def build_all():
    materials()
    O = {}
    O['Slide'] = build_slide(); O['Shroud'] = build_shroud(); O['Frame'] = build_frame(); O['Cylinder'] = build_cylinder()
    O['Optic'] = build_optic(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['dark'])
    O['Decals'] = join('Decals', DEC)
    O['GlowHolo'] = join('GlowHolo', GLOW)
    O['GlowAltLeds'] = join('GlowAltLeds', GLOW2)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'HandCannon', par, {'Trigger': P3(472, 202), 'Cylinder': P3(455, 120)})

run(build_all, 'vov')
