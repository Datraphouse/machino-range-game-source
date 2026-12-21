# SPECIAL GIFT - rocket sidearm: floral-embossed olive muzzle cask with purple void core, weathered sand-metal body with orange emblem
# stripe, top rail + copper holographic optic, angled rear hood, olive polymer grip (Legendary Grade).
# Ref: Legendary Grade/Special Gift ref.jpg, left profile crop 100,180,840,510 (muzzle left). Muzzle px 15, bore py 110, 0.47 mm/px (~330 mm).
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'sgf', 'assets_leg_sgf', 'sgf.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 15, 110, 0.47
C0 = (-0.16, 0, -0.02)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 0.95, 0.0), C0), 'hero': (rel(0.5, 0.65, 0.22), C0),
         'q_front_hi': (rel(0.5, 0.45, 0.35), C0), 'q_rear_hi': (rel(-0.5, 0.45, 0.35), C0),
         'q_front_low': (rel(0.5, -0.5, -0.2), C0), 'q_rear_right': (rel(-0.5, -0.55, 0.18), C0),
         'front': (rel(0.95, 0.0, 0.0), C0), 'rear': (rel(-0.95, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 0.95), C0), 'under': (rel(0.0, 0.001, -0.95), C0)}
GROUPS = {'upper': ['Body', 'Optic', 'Decals'], 'lower': ['Rear', 'Grip', 'Trigger', 'Jaw'], 'attach': ['Cask']}

def materials():
    base_materials()
    shiny('sgf', body='#a8a290', dark='#4a5a2e', trim='#c8c2b0', seed=9810, rough=0.35)
    M['sand'] = worn('sgf_sand', '#aaa594', '#9e9888', metal=0.75, rough=0.36, wear='#e0dccc', wear_rough=0.2, edge=0.6, patch=0.35, scratch=0.5, dirt=0.4, seed=9811)
    M['olive'] = worn('sgf_olive', '#4e5e30', '#44542a', metal=0.2, rough=0.5, wear='#8a9a60', wear_rough=0.4, edge=0.5, patch=0.4, scratch=0.3, dirt=0.4, seed=9812)
    M['dark'] = worn('sgf_dark', '#2e302c', '#262824', metal=0.85, rough=0.35, wear='#7a7c76', wear_rough=0.2, edge=0.6, patch=0.3, scratch=0.4, dirt=0.35, seed=9813)
    M['copper'] = worn('sgf_copper', '#b8703e', '#a86436', metal=1.0, rough=0.24, wear='#f0b080', wear_rough=0.12, edge=0.5, patch=0.2, scratch=0.3, dirt=0.25, seed=9814)
    M['orange'] = worn('sgf_orange', '#d86a2a', '#c86026', metal=0.1, rough=0.5, wear='#a89a88', wear_rough=0.4, wear_metal=0.0, edge=0.3, patch=0.4, scratch=0.4, dirt=0.3, seed=9815)
    M['wht'] = worn('sgf_wht', '#3a3a36', None, metal=0.0, rough=0.5, wear='#5a5a56', wear_metal=0.0, edge=0.2, scratch=0.1, dirt=0.1, seed=9816)
    energy('void', '#9a40ff', 1.7)
    energy('holo', '#ff8a40', 1.2)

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

def build_cask():
    c = cprism('Cask', cp([(15, 35), (108, 32), (112, 190), (18, 192)], 10), 30.0, 13.0)
    cut(c, cyl('bore', (X(0), Z(110)), 20.0, X(60), X(-10), 'X', 20))
    for sgn in (1, -1):
        for k in range(4): pocket(c, [(25, 45 + 36 * k), (100, 45 + 36 * k), (100, 70 + 36 * k), (25, 70 + 36 * k)], 30.0, depth=1.0, sides=(sgn,), ch=0.5)
    parts = [mat(bevel(c, 0.4, 1), M['olive'])]
    parts.append(mat(plathe('ring', [(X(18), 17.0), (X(18), 22.5), (X(30), 22.5), (X(30), 17.0)], 20, Z(110)), M['dark']))
    for sgn in (1, -1):                                                    # floral embossing: raised petal rosettes
        for (fx, fy) in ((40, 70), (80, 120), (45, 160), (85, 55)):
            for k in range(5):
                a = k * 2 * pi / 5
                parts.append(flat([(fx, fy), (fx + 9 * cos(a - 0.35), fy + 9 * sin(a - 0.35)), (fx + 12 * cos(a), fy + 12 * sin(a)), (fx + 9 * cos(a + 0.35), fy + 9 * sin(a + 0.35))], sgn, 30.0, 0.6, M['olive']))
    GLOW.append(mat(cyl('void', (X(40), Z(110)), 19.0, -19.0, 19.0, 'X', 20) if False else plathe('void', [(X(42), 0), (X(42), 19.0), (X(46), 19.0), (X(46), 0)], 20, Z(110)), M['void']))
    for k in range(8):                                                     # void matrix spokes
        a = k * pi / 4
        GLOW.append(mat(gbox('vs', X(41.5), X(40), 14.0 * cos(a) - 0.6, 14.0 * cos(a) + 0.6, Z(110) + 14.0 * sin(a) - 0.6, Z(110) + 14.0 * sin(a) + 0.6), M['void']))
    return join('Cask', parts)
def build_body():
    b = cprism('Body', cp([(100, 55), (200, 40), (490, 40), (505, 75), (505, 165), (100, 165)], 9), 22.0, 12.0)
    for sgn in (1, -1):
        pocket(b, rrect(130, 85, 175, 110, 4), 24.0, depth=2.5, sides=(sgn,), ch=0.8)
        pocket(b, [(110, 128), (500, 120), (500, 132), (110, 140)], 24.0, depth=1.0, sides=(sgn,), ch=0.4)
        for xs in (300, 480): pocket(b, [(xs, 45), (xs + 8, 45), (xs + 8, 160), (xs, 160)], 24.0, depth=1.2, sides=(sgn,), ch=0.4)
    parts = [mat(bevel(b, 0.4, 1), M['sand'])]
    r = cprism('rail', cp([(240, 30), (470, 30), (470, 42), (240, 42)], 2), 11.0, 2.0)
    for xs in range(250, 465, 14): cut(r, gbox('rt', X(xs + 7), X(xs), -12.0, 12.0, Z(34), Z(28)))
    parts.append(mat(bevel(r, 0.2, 1), M['dark']))
    for sgn in (1, -1):
        parts.append(flat([(200, 98), (500, 92), (500, 98), (200, 103)], sgn, 24.5, 0.5, M['orange']))
        parts.append(flat([(405, 65), (465, 65), (465, 125), (440, 125), (440, 95), (405, 95)], sgn, 24.5, 0.5, M['orange']))
        DEC.append(mat(textw('UNIT-33-56', 40.0, 155, Z(125), sgn, lambda x, z: 22.3), M['wht']))
        DEC.append(mat(textw('SPECIAL GIFT', 50.0, 635, Z(80), sgn, lambda x, z: 26.3), M['wht']))
    for xs in (115, 180, 300, 400, 480):                                     # collars / clamp bands
        parts.append(mat(bevel(cprism('cb', cp([(xs, 36), (xs + 12, 36), (xs + 12, 168), (xs, 168)], 3), 24.5, 4.0), 0.2, 1), M['dark']))
    for sgn in (1, -1):
        for (a, b) in ((190, 295), (310, 395)):
            pl = cprism('pl', cp([(a, 52), (b, 52), (b, 120), (a, 120)], 5), 2.0, 1.2, sgn * 22.5)
            parts.append(mat(bevel(pl, 0.2, 1), M['sand']))
    return join('Body', parts)
def build_jaw():
    j = cprism('Jaw', cp([(140, 160), (330, 160), (320, 190), (300, 212), (180, 212), (150, 190)], 8), 18.0, 8.0)
    for sgn in (1, -1): pocket(j, rrect(190, 170, 300, 195, 5), 20.0, depth=2.0, sides=(sgn,), ch=0.7)
    parts = [mat(bevel(j, 0.4, 1), M['sand'])]
    parts.append(mat(bevel(cprism('jl', cp([(230, 200), (300, 200), (290, 220), (240, 220)], 3), 14.0, 3.0), 0.2, 1), M['dark']))
    return join('Jaw', parts)
def build_optic():
    base = cprism('Optic', cp([(212, 20), (288, 20), (295, 42), (205, 42)], 5), 14.0, 4.0)
    parts = [mat(bevel(base, 0.3, 1), M['olive'])]
    fr = cprism('fr', cp([(226, -28), (254, -28), (254, 22), (226, 22)], 3), 13.0, 3.0)
    through(fr, rrect(230, -24, 250, 15, 2), ch=0.4)
    parts.append(mat(bevel(fr, 0.2, 1), M['copper']))
    GLOW2.append(mat(gbox('holo', X(242), X(238), -10.0, 10.0, Z(15), Z(-24)), M['holo']))
    return join('Optic', parts)
def build_rear():
    r = cprism('Rear', cp([(495, 75), (560, 45), (680, 18), (702, 58), (706, 120), (690, 146), (560, 165), (500, 165)], 10), 26.0, 12.0)
    for sgn in (1, -1): pocket(r, rrect(580, 95, 690, 130, 6), 26.0, depth=1.5, sides=(sgn,), ch=0.6)
    parts = [mat(bevel(r, 0.4, 1), M['sand'])]
    parts.append(mat(bevel(cprism('hood', cp([(560, 40), (680, 12), (700, 50), (640, 52), (570, 62)], 5), 28.0, 7.0), 0.3, 1), M['olive']))
    for sgn in (1, -1):
        for (px, py) in ((520, 115), (630, 115)): parts.append(mat(cyl('sc', (X(px), Z(py)), 3.0, sgn * 26.0, sgn * 27.5, 'Y', 8), M['dark']))
    return join('Rear', parts)
GRIP = [(550, 158), (648, 146), (655, 230), (662, 290), (632, 302), (602, 292), (582, 222), (560, 200)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 17.0, 6.0)
    for sgn in (1, -1): pocket(g, [(595, 190), (635, 185), (648, 280), (612, 285)], 17.0, depth=1.5, sides=(sgn,), ch=0.8)
    parts = [mat(bevel(g, 0.3, 1), M['olive'])]
    for sgn in (1, -1):
        for k in range(8): parts.append(flat([(600 + 2 * k, 195 + 11 * k), (640 + 2 * k, 192 + 11 * k), (641 + 2 * k, 196 + 11 * k), (601 + 2 * k, 199 + 11 * k)], sgn, 15.5, 1.8, M['dark']))
    gd = cprism('gd', cp([(520, 160), (570, 160), (570, 175), (540, 215), (525, 210)], 3), 9.0, 2.5); through(gd, [(535, 172), (558, 172), (540, 200)], ch=1.0)
    parts.append(mat(bevel(gd, 0.2, 1), M['dark']))
    return join('Grip', parts)
TRG = [(548, 170), (558, 170), (556, 198), (548, 200)]

def build_all():
    materials()
    O = {}
    O['Cask'] = build_cask(); O['Body'] = build_body(); O['Jaw'] = build_jaw(); O['Optic'] = build_optic()
    O['Rear'] = build_rear(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['steel'] if 'steel' in M else M['dark'])
    O['Decals'] = join('Decals', DEC)
    O['GlowVoid'] = join('GlowVoid', GLOW)
    O['Glow2Holo'] = join('Glow2Holo', GLOW2)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Body' for n in O if n != 'Body'}
    return finish(O, 'Launcher', par, {'Trigger': P3(550, 172)})

run(build_all, 'sgf')
