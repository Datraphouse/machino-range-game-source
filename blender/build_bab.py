# BIG AZZ BUSTA! - royal-blue & gold pinstriped rocket launcher: long tube with gold hex bell and bands, gold filigree, side rail plate,
# carry handle, side scope with glowing lens, amber LED rows, lower rail + vertical grip, gold-knurled pistol grip, rear breech gears.
# Ref: Legendary Grade/Big Ass Busta!.jpg (single 3/4 image), crop 10,140,1365,620 shear 0.113 scale 0.85. Muzzle px 5, bore py 195, 1.05 mm/px.
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'bab', 'assets_leg_bab', 'bab.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 195, 1.05
C0 = (-0.6, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.7, 0.0), C0), 'hero': (rel(1.45, 1.85, 0.6), C0),
         'q_front_hi': (rel(1.45, 1.25, 0.95), C0), 'q_rear_hi': (rel(-1.45, 1.25, 0.95), C0),
         'q_front_low': (rel(1.45, -1.35, -0.5), C0), 'q_rear_right': (rel(-1.45, -1.45, 0.45), C0),
         'front': (rel(2.7, 0.0, 0.0), C0), 'rear': (rel(-2.7, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.7), C0), 'under': (rel(0.0, 0.001, -2.7), C0)}
GROUPS = {'upper': ['Tube', 'Handle', 'Scope', 'Decals'], 'lower': ['Receiver', 'Grip', 'Trigger', 'Rail'], 'attach': ['Breech', 'Foregrip']}

def materials():
    base_materials()
    shiny('bab', body='#1a3aa8', dark='#10226a', trim='#d8b050', seed=9870, rough=0.18)
    M['blue'] = worn('bab_blue', '#1a3caa', '#16329a', metal=1.0, rough=0.16, wear='#6a8ae0', wear_rough=0.1, edge=0.4, patch=0.2, scratch=0.25, dirt=0.15, seed=9871)
    M['gold'] = worn('bab_gold', '#d4ac50', '#c49c48', metal=1.0, rough=0.18, wear='#f8e0a0', wear_rough=0.1, edge=0.5, patch=0.2, scratch=0.25, dirt=0.15, seed=9872)
    M['dark'] = worn('bab_dark', '#14183a', '#101430', metal=0.85, rough=0.3, wear='#5a6090', wear_rough=0.2, edge=0.5, patch=0.3, scratch=0.3, dirt=0.3, seed=9873)
    M['wht'] = M['gold']
    energy('amber', '#ff9a30', 1.7)
    energy('lens', '#ff6a20', 1.5)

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
ZC = Z(195)
def ring(x0, x1, r, m, seg=12): return mat(plathe('rg', [(X(x0), 0), (X(x0), r - 3), (X(x0) - 3, r), (X(x1) + 3, r), (X(x1), r - 3), (X(x1), 0)], seg, ZC), M[m])

GLOW, GLOW2, DEC = [], [], []

def build_tube():
    R = 55.0
    t = plathe('Tube', [(X(40), 44.0), (X(40), R), (X(1135), R - 6.0), (X(1145), R - 12.0), (X(1145), 44.0)], 12, ZC)
    parts = [mat(bevel(t, 0.3, 1), M['blue'])]
    parts.append(mat(plathe('bell', [(X(5), 48.0), (X(5), 76.0), (X(12), 80.0), (X(62), 80.0), (X(70), 70.0), (X(70), 48.0)], 6, ZC), M['gold']))
    parts.append(mat(plathe('bin', [(X(10), 0), (X(10), 48.0), (X(70), 48.0), (X(70), 0)], 12, ZC) if False else plathe('bin', [(X(12), 44.0), (X(12), 48.5), (X(70), 48.5), (X(70), 44.0)], 12, ZC), M['dark']))
    for (a, b, r) in ((280, 320, 62.0), (400, 412, 59.0), (828, 850, 60.0), (960, 990, 60.0), (1095, 1110, 56.0), (130, 140, 58.0)):
        parts.append(ring(a, b, r, 'gold'))
    for sgn in (1, -1):                                                     # gold filigree scrollwork + pinstripes
        for (y0) in (150, 240):
            parts.append(mat(tube_path('ps', [Vector((X(x), sgn * 45.0 * (1 if y0 < 195 else 1), Z(y0 + (8 if y0 < 195 else -8) * sin(x / 25.0)))) for x in range(150, 820, 20)], 0.8, M['gold'], 4), M['gold']))
        for cx in (230, 480, 700, 1040):
            pts = [Vector((X(cx + 30 * cos(t * 0.6)), sgn * 52.5, Z(175 - 18 * sin(t * 0.6) + 2 * t))) for t in range(10)]
            parts.append(mat(tube_path('fil', pts, 0.9, M['gold'], 4), M['gold']))
        rp = cprism('rp', cp([(160, 183), (300, 183), (300, 215), (160, 215)], 3), 3.0, 1.5, sgn * 54.0)
        parts.append(mat(bevel(rp, 0.2, 1), M['gold']))
        for xs in range(175, 290, 12): parts.append(mat(gbox('rt', X(xs + 6), X(xs), sgn * 57.0 - 1.5, sgn * 57.0 + 1.5, Z(212), Z(186)), M['gold']))
        DEC.append(mat(textw('BIG AZZ BUSTA!', 260.0, 470, Z(198), sgn, lambda x, z: 55.5), M['gold']))
    return join('Tube', parts)
def build_handle():
    parts = [plate([(470, 84), (690, 84), (690, 100), (470, 100)], 14.0, 4.0, 'blue')]
    for xs in range(480, 685, 14): parts.append(mat(gbox('hg', X(xs + 7), X(xs), -15.0, 15.0, Z(88), Z(84)), M['dark']))
    parts.append(plate([(430, 140), (450, 140), (480, 90), (470, 84), (440, 100)], 9.0, 2.5, 'gold'))
    parts.append(plate([(690, 84), (700, 90), (705, 140), (690, 140)], 9.0, 2.5, 'gold'))
    parts.append(plate([(400, 132), (760, 128), (760, 145), (400, 148)], 22.0, 5.0, 'blue'))
    return join('Handle', parts)
def build_scope():
    parts = [mat(plathe('Scope', [(X(590), 0), (X(590), 20.0), (X(598), 24.0), (X(720), 24.0), (X(720), 0)], 12, Z(205), 72.0), M['blue'])]
    for xs in (600, 650, 700): parts.append(mat(plathe('sr', [(X(xs), 0), (X(xs), 26.0), (X(xs + 8), 26.0), (X(xs + 8), 0)], 12, Z(205), 72.0), M['gold']))
    GLOW.append(mat(cyl('lens', (X(588), Z(205)), 17.0, 60.0, 84.0, 'Y', 16) if False else plathe('lens', [(X(584), 0), (X(584), 18.0), (X(590), 18.0), (X(590), 0)], 16, Z(205), 72.0), M['lens']))
    parts.append(plate([(620, 225), (700, 225), (700, 245), (620, 245)], 14.0, 3.0, 'gold', 58.0))
    for sgn in (1, -1):
        for px in (740, 765, 790): GLOW2.append(mat(cyl('led', (X(px), Z(195)), 4.0, sgn * 54.0, sgn * 58.0, 'Y', 10), M['amber']))
    return join('Scope', parts)
def build_rail():
    r = cprism('Rail', cp([(175, 248), (535, 245), (535, 290), (190, 298)], 5), 26.0, 8.0)
    parts = [mat(bevel(r, 0.3, 1), M['blue'])]
    parts.append(plate([(185, 288), (530, 282), (530, 298), (185, 304)], 20.0, 4.0, 'gold'))
    return join('Rail', parts)
def build_foregrip():
    parts = [plate([(430, 285), (495, 285), (495, 310), (430, 310)], 22.0, 5.0, 'blue')]
    g = cprism('Foregrip', cp([(440, 305), (488, 305), (485, 430), (443, 430)], 8), 18.0, 6.5)
    for k in range(5): cut(g, gbox('fr', X(487), X(441), -19.0, 19.0, Z(330 + 20 * k), Z(326 + 20 * k)) if False else gbox('fr', X(441), X(487), -19.0, 19.0, Z(330 + 20 * k), Z(326 + 20 * k)))
    parts.append(mat(bevel(g, 0.3, 1), M['blue']))
    parts.append(plate([(438, 428), (490, 428), (488, 452), (440, 452)], 20.0, 5.0, 'gold'))
    return join('Foregrip', parts)
def build_receiver():
    r = cprism('Receiver', cp([(530, 245), (790, 240), (792, 300), (760, 350), (640, 346), (610, 330), (560, 300)], 8), 30.0, 10.0)
    for sgn in (1, -1): pocket(r, [(580, 265), (770, 262), (770, 300), (745, 335), (640, 330), (600, 300)], 30.0, depth=1.5, sides=(sgn,), ch=0.6)
    parts = [mat(bevel(r, 0.3, 1), M['blue'])]
    for sgn in (1, -1):
        for px in (580, 610, 680, 710, 735): GLOW2.append(mat(cyl('led', (X(px), Z(258)), 3.5, sgn * 30.0, sgn * 33.5, 'Y', 10), M['amber']))
        for cx in (650, 720):
            pts = [Vector((X(cx + 26 * cos(t * 0.7)), sgn * 30.4, Z(305 - 14 * sin(t * 0.7) + 1.5 * t))) for t in range(9)]
            parts.append(mat(tube_path('fil', pts, 0.8, M['gold'], 4), M['gold']))
        parts.append(flat([(750, 280), (770, 270), (790, 280), (785, 300), (755, 300)], sgn, 30.0, 1.0, M['gold']))
    gd = cprism('gd', cp([(600, 340), (690, 345), (690, 385), (612, 385)], 5), 12.0, 3.5); through(gd, rrect(615, 350, 680, 375, 8), ch=0.8)
    parts.append(mat(bevel(gd, 0.3, 1), M['blue']))
    return join('Receiver', parts)
GRIP = [(700, 342), (752, 336), (778, 450), (765, 462), (742, 460), (715, 440), (705, 390)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 8), 18.0, 6.5)
    parts = [mat(bevel(g, 0.3, 1), M['blue'])]
    for sgn in (1, -1):
        parts.append(plate([(720, 365), (752, 360), (768, 440), (740, 445)], 1.5, 0.8, 'gold', sgn * 18.4))
        for k in range(8): parts.append(mat(gbox('kn', X(767 - 2 * k), X(726 - 2 * k), sgn * 19.8 - 0.6, sgn * 19.8 + 0.6, Z(372 + 9 * k), Z(370 + 9 * k)), M['dark']))
    return join('Grip', parts)
def build_breech():
    parts = [ring(840, 960, 66.0, 'gold', 10)]
    for xs in (850, 880, 910, 940): parts.append(ring(xs, xs + 10, 70.0, 'gold', 10))
    for sgn in (1, -1):
        parts.append(plate([(860, 160), (910, 160), (910, 230), (860, 230)], 6.0, 2.0, 'gold', sgn * 64.0))
        for k in range(4): parts.append(mat(cyl('gt', (X(875 + 10 * (k % 2)), Z(170 + 18 * k)), 6.0, sgn * 68.0, sgn * 74.0, 'Y', 8), M['gold']))
    parts.append(plate([(850, 245), (880, 245), (875, 285), (855, 285)], 10.0, 3.0, 'blue'))
    return join('Breech', parts)
TRG = [(660, 348), (670, 348), (672, 375), (662, 377)]

def build_all():
    materials()
    O = {}
    O['Tube'] = build_tube(); O['Handle'] = build_handle(); O['Scope'] = build_scope(); O['Rail'] = build_rail()
    O['Foregrip'] = build_foregrip(); O['Receiver'] = build_receiver(); O['Grip'] = build_grip(); O['Breech'] = build_breech()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gold'])
    O['Decals'] = join('Decals', DEC)
    O['GlowLens'] = join('GlowLens', GLOW)
    O['GlowAltLeds'] = join('GlowAltLeds', GLOW2)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Launcher', par, {'Trigger': P3(662, 350)})

run(build_all, 'bab')
