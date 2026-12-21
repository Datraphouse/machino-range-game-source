# BOOMDILE (v2) - croc-jaw scrap launcher, re-sculpted from the orthographic turnaround sheet:
# toothed alligator-jaw muzzle, lashed front tube with stencil, hickory fore-bar + slanted front grip, heavy drum housing with
# bottom rail, broken optic on a tall post, rope-X rear box, pistol grip, integrated pipework loop stock with leather butt,
# dog tags + bottle caps. Ref: Legendary Grade/Boomdyle Black.jpg left view, crop 30,30,870,340 scale 1.5. Muzzle px 20, bore py 160, 0.95 mm/px.
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'bdl', 'assets_leg_bdl', 'bdl.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 20, 160, 0.95
C0 = (-0.58, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.6, 0.0), C0), 'hero': (rel(1.4, 1.8, 0.55), C0),
         'q_front_hi': (rel(1.4, 1.2, 0.9), C0), 'q_rear_hi': (rel(-1.4, 1.2, 0.9), C0),
         'q_front_low': (rel(1.4, -1.3, -0.5), C0), 'q_rear_right': (rel(-1.4, -1.4, 0.45), C0),
         'front': (rel(2.6, 0.0, 0.0), C0), 'rear': (rel(-2.6, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.6), C0), 'under': (rel(0.0, 0.001, -2.6), C0)}
GROUPS = {'upper': ['Tube', 'Jaw', 'Sight', 'Decals'], 'lower': ['Receiver', 'Grip', 'Trigger', 'Foregrip'], 'attach': ['Stock', 'Trinkets', 'Drum']}

def materials():
    base_materials()
    shiny('bdl', body='#26282a', dark='#151617', trim='#4a5a3a', seed=9900, rough=0.4)
    M['blk'] = worn('bdl2_blk', '#4a5a3c', '#3e4c32', metal=0.6, rough=0.42, wear='#7a7c7a', wear_rough=0.25, edge=0.75, patch=0.5, scratch=0.55, dirt=0.45, rust=0.5, seed=9901)
    M['grn'] = worn('bdl2_grn', '#56684a', '#4a5a3e', metal=0.6, rough=0.5, wear='#7a7a60', wear_rough=0.35, edge=0.7, patch=0.5, scratch=0.5, dirt=0.5, rust=0.5, seed=9902)
    M['rust'] = worn('bdl2_rust', '#5a3a26', '#4a2e1e', metal=0.7, rough=0.6, wear='#9a7a60', wear_rough=0.35, edge=0.6, patch=0.5, scratch=0.4, dirt=0.4, rust=0.9, seed=9903)
    M['steel'] = worn('bdl2_steel', '#6a6c6e', '#5a5c5e', metal=1.0, rough=0.35, wear='#b8babc', wear_rough=0.2, edge=0.6, patch=0.4, scratch=0.5, dirt=0.4, rust=0.4, seed=9904)
    M['wood'] = worn('bdl2_wood', '#4a3422', '#3e2a1a', metal=0.0, rough=0.7, wear='#8a6a4a', wear_rough=0.5, edge=0.6, patch=0.4, scratch=0.5, dirt=0.4, seed=9905)
    M['rope'] = worn('bdl2_rope', '#3a3426', '#2e2a1e', metal=0.0, rough=0.9, wear='#5a5240', wear_rough=0.8, edge=0.3, patch=0.3, scratch=0.2, dirt=0.4, seed=9906)
    M['lth'] = worn('bdl2_lth', '#5a3a22', '#4a301c', metal=0.0, rough=0.6, wear='#8a6a4a', wear_rough=0.4, edge=0.5, patch=0.4, scratch=0.4, dirt=0.4, seed=9907)
    M['tag'] = worn('bdl2_tag', '#b0ac98', '#a09c88', metal=1.0, rough=0.3, wear='#e0dcc8', wear_rough=0.2, edge=0.5, patch=0.3, scratch=0.5, dirt=0.3, seed=9908)
    M['red'] = worn('bdl2_red', '#7a1a1a', '#601414', metal=0.8, rough=0.35, wear='#c0a080', wear_rough=0.3, edge=0.5, patch=0.3, scratch=0.4, dirt=0.3, seed=9909)
    M['wht'] = worn('bdl2_wht', '#d0ccbc', '#c0bcac', metal=0.0, rough=0.6, wear='#a09a8a', wear_rough=0.5, edge=0.4, patch=0.5, scratch=0.5, dirt=0.4, seed=9910)
    energy('maw', '#ff7a20', 2.0)
    energy('rune', '#7aff50', 1.6)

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
ZC = Z(162)
def ring(x0, x1, r, m, seg=6, z=None): return mat(plathe('rg', [(X(x0), 0), (X(x0), r - 3), (X(x0) - 3, r), (X(x1) + 3, r), (X(x1), r - 3), (X(x1), 0)], seg, ZC if z is None else z), M[m])
def teeth(x0, x1, ybase, ytip, n):
    pts = []; w = (x1 - x0) / n
    for k in range(n): pts += [(x0 + w * k, ybase), (x0 + w * (k + 0.5), ytip)]
    return pts + [(x1, ybase)]

GLOW, GLOW2, DEC = [], [], []

def build_tube():
    R = 62.0
    t = plathe('Tube', [(X(60), 40.0), (X(60), R - 6), (X(68), R), (X(455), R), (X(462), R - 6), (X(462), 40.0)], 6, ZC)
    parts = [mat(bevel(t, 0.4, 1), M['blk'])]
    for sgn in (1, -1):
        for k, (x0, x1) in enumerate(((70, 170), (180, 260), (300, 370), (400, 455))):
            parts.append(plate([(x0, 108 + 3 * k), (x1, 106 + 3 * k), (x1 + 5, 140), (x1, 150), (x0, 152)], 2.2, 1.2, 'grn' if k % 2 == 0 else 'rust', sgn * 58.0))
        for xs in range(80, 450, 60): parts.append(mat(cyl('rv', (X(xs), Z(112)), 2.6, sgn * 59.0, sgn * 61.5, 'Y', 6), M['steel']))
        parts.append(mat(tube_path('rp', [Vector((X(x), sgn * 61.0, Z(172 + 18 * sin(x / 40.0)))) for x in range(70, 450, 22)], 2.6, M['rope'], 6), M['rope']))
    parts.append(mat(plathe('bore', [(X(25), 22.0), (X(25), 38.0), (X(100), 38.0), (X(100), 22.0)], 16, ZC), M['steel']))
    GLOW.append(mat(plathe('maw', [(X(92), 0.0), (X(92), 22.0), (X(98), 22.0), (X(98), 0.0)], 16, ZC), M['maw']))
    for (a, b) in ((270, 300), (370, 400)):
        for k in range(4): parts.append(mat(plathe('rw', [(X(a + 7 * k), 0), (X(a + 7 * k), 64.0), (X(a + 7 * k + 5), 66.0), (X(a + 7 * k + 5), 0)], 8, ZC), M['rope']))
    parts.append(mat(plathe('strap', [(X(285), 0), (X(285), 65.0), (X(300), 65.0), (X(300), 0)], 6, ZC), M['lth']))
    return join('Tube', parts)
def build_jaw():
    parts = []
    up = [(15, 98), (75, 98), (75, 128)] + list(reversed(teeth(15, 75, 128, 145, 4)))
    lo = [(15, 230), (75, 230), (75, 198)] + list(reversed(teeth(15, 75, 198, 180, 4)))
    for pts in (up, lo): parts.append(mat(bevel(cprism('Jaw', cp(pts, 1), 50.0, 20.0), 0.4, 1), M['steel']))
    for sgn in (1, -1):
        sp = cprism('js', cp([(15, 120), (75, 120), (75, 205), (15, 205)], 5), 6.0, 3.0, sgn * 54.0)
        parts.append(mat(bevel(sp, 0.3, 1), M['rust']))
        for k in range(3):
            parts.append(mat(bevel(cprism('st', cp([(20 + 18 * k, 98), (28 + 18 * k, 82), (36 + 18 * k, 98)], 1), 3.0, 1.0, sgn * 30.0), 0.2, 1), M['steel']))
    return join('Jaw', parts)
def build_foregrip():
    g = cprism('Foregrip', cp([(125, 220), (300, 220), (305, 252), (130, 256)], 8), 24.0, 11.0)
    through(g, rrect(150, 228, 240, 246, 6), ch=0.6)
    parts = [mat(bevel(g, 0.4, 1), M['wood'])]
    fg = cprism('fg', cp([(262, 255), (318, 252), (362, 420), (345, 432), (305, 432)], 10), 22.0, 8.0)
    parts.append(mat(bevel(fg, 0.4, 1), M['wood']))
    for sgn in (1, -1):
        for k in range(4): parts.append(plate([(275 + 10 * k, 290 + 35 * k), (318 + 10 * k, 287 + 35 * k), (322 + 10 * k, 300 + 35 * k), (279 + 10 * k, 303 + 35 * k)], 1.2, 0.5, 'wood', sgn * 22.0))
        parts.append(plate([(260, 252), (320, 250), (322, 262), (262, 264)], 2.5, 1.0, 'rust', sgn * 24.0))
    return join('Foregrip', parts)
def build_receiver():
    r = cprism('Receiver', cp([(400, 95), (610, 95), (640, 85), (1000, 88), (1005, 215), (700, 230), (610, 250), (400, 250)], 10), 46.0, 30.0)
    parts = [mat(bevel(r, 0.4, 1), M['blk'])]
    parts.append(plate([(470, 80), (700, 78), (710, 96), (470, 98)], 30.0, 9.0, 'grn'))        # top cover
    for xs in range(480, 700, 24): parts.append(mat(gbox('fin', X(xs + 6), X(xs), -24.0, 24.0, Z(78), Z(72)), M['steel']))
    for sgn in (1, -1):
        parts.append(plate([(420, 110), (600, 108), (600, 200), (420, 205)], 2.5, 1.2, 'grn', sgn * 46.0))
        parts.append(plate([(440, 130), (580, 128), (580, 150), (440, 152)], 2.0, 0.8, 'steel', sgn * 48.5))
        parts.append(plate([(720, 100), (990, 100), (990, 145), (720, 145)], 2.5, 1.2, 'grn', sgn * 46.0))
        for (px, py) in ((430, 115), (590, 115), (430, 195), (590, 195), (730, 110), (980, 110)):
            parts.append(mat(cyl('bolt', (X(px), Z(py)), 4.0, sgn * 46.0, sgn * 50.0, 'Y', 6), M['steel']))
        for px in (520, 545, 570): GLOW2.append(mat(cyl('led', (X(px), Z(225)), 3.5, sgn * 45.0, sgn * 48.0, 'Y', 8), M['rune']))
    bx = plathe('box', [(X(810), 0), (X(810), 62.0), (X(820), 72.0), (X(990), 72.0), (X(1000), 62.0), (X(1000), 0)], 6, Z(232))
    parts.append(mat(bevel(bx, 0.4, 1), M['grn']))
    for sgn in (1, -1):
        for (a, b) in (((825, 175), (985, 290)), ((985, 175), (825, 290))):
            parts.append(mat(tube_path('rx', [Vector((X(a[0]), sgn * 63.0, Z(a[1]))), Vector((X(b[0]), sgn * 63.0, Z(b[1])))], 2.6, M['rope'], 6), M['rope']))
    gd = cprism('gd', cp([(610, 240), (710, 228), (705, 285), (620, 280)], 5), 10.0, 3.0); through(gd, rrect(625, 250, 695, 272, 8), ch=0.8)
    parts.append(mat(bevel(gd, 0.3, 1), M['blk']))
    return join('Receiver', parts)
def build_drum():
    d = cprism('Drum', cp([(405, 250), (610, 250), (612, 330), (590, 342), (420, 342), (405, 330)], 10), 44.0, 26.0)
    for sgn in (1, -1): pocket(d, [(430, 265), (590, 265), (590, 325), (430, 325)], 44.0, depth=2.0, sides=(sgn,), ch=0.8)
    parts = [mat(bevel(d, 0.4, 1), M['rust'])]
    parts.append(plate([(420, 340), (600, 340), (600, 352), (420, 352)], 24.0, 6.0, 'blk'))          # bottom rail
    for xs in range(425, 600, 24): parts.append(mat(gbox('rt', X(xs + 6), X(xs), -25.0, 25.0, Z(358), Z(352)), M['blk']))
    for sgn in (1, -1):
        parts.append(mat(tube_path('hd', [Vector((X(415), sgn * 44.0, Z(255))), Vector((X(415), sgn * 60.0, Z(255))), Vector((X(415), sgn * 60.0, Z(335))), Vector((X(415), sgn * 44.0, Z(335)))], 4.0, M['steel'], 6), M['steel']))
    return join('Drum', parts)
GRIP = [(700, 250), (762, 244), (815, 368), (790, 398), (752, 385), (735, 310)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 21.0, 10.0)
    parts = [mat(bevel(g, 0.4, 1), M['lth'])]
    for sgn in (1, -1):
        for k in range(5): parts.append(mat(tube_path('wr', [Vector((X(722 + 12 * k), sgn * 22.0, Z(275 + 22 * k))), Vector((X(768 + 12 * k), sgn * 22.0, Z(268 + 22 * k)))], 1.6, M['rope'], 4), M['rope']))
    return join('Grip', parts)
def build_sight():
    parts = [plate([(620, 60), (680, 60), (685, 92), (615, 92)], 16.0, 5.0, 'rust')]
    parts.append(mat(cyl('post', (X(632), Z(40)), 6.0, -6.0, 6.0, 'Y', 8) if False else plathe('post', [(X(625), 0), (X(625), 6.0), (X(640), 6.0), (X(640), 0)], 8, Z(40)), M['steel']))
    parts.append(plate([(624, 5), (642, 5), (642, 62), (624, 62)], 6.0, 2.0, 'steel'))
    fr = cprism('fr', cp([(612, -40), (620, -78), (648, -78), (656, -40), (650, 6), (618, 6)], 5), 6.0, 2.0); through(fr, [(622, -36), (628, -70), (642, -70), (648, -36), (644, 0), (624, 0)], ch=0.5)
    parts.append(mat(bevel(fr, 0.3, 1), M['rust']))
    GLOW.append(mat(bevel(cprism('lens', cp([(622, -36), (628, -70), (642, -70), (648, -36), (644, 0), (624, 0)], 1), 0.8, 0.2), 0.1, 1), M['rune']))
    return join('Sight', parts)
def build_stock():
    parts = []
    lines = [[(1000, 105), (1180, 105), (1210, 120), (1218, 150), (1218, 300)],
             [(1000, 155), (1130, 155), (1135, 195)],
             [(1000, 228), (1060, 232), (1105, 280), (1140, 310), (1218, 310)]]
    for sgn in (1,):
        for ln, r in zip(lines, (15.0, 9.0, 15.0)):
            pp = [Vector((X(x), 0.0, Z(y))) for x, y in ln]
            parts.append(mat(tube_path('Stock', pp, r, M['steel'], 10), M['steel']))
        for (px, py) in ((1060, 105), (1210, 200), (1170, 310)): parts.append(mat(cyl('cl', (X(px), Z(py)), 19.0, -16.0, 16.0, 'Y', 8), M['rust']))
    parts.append(mat(tube_path('pad', [Vector((X(1214), 0.0, Z(y))) for y in (150, 240, 330)], 24.0, M['lth'], 8), M['lth']))
    parts.append(plate([(1000, 95), (1025, 95), (1025, 240), (1000, 240)], 30.0, 13.0, 'rust'))
    return join('Stock', parts)
def build_trinkets():
    parts = []
    for sgn in (1, -1):
        for k, (px, py, yo) in enumerate(((315, 105, 62), (335, 150, 62), (380, 190, 62), (690, 115, 52), (720, 160, 52), (760, 115, 52))):
            tg = cprism('tag', cp(rrect(px - 10, py, px + 10, py + 36, 6), 1), 0.9, 0.3, sgn * (yo + 3.0 + k % 2))
            parts.append(mat(bevel(tg, 0.2, 1), M['tag']))
        for k, py in enumerate((250, 287, 324)):
            parts.append(mat(cyl('cap', (X(380), Z(py)), 18.0, sgn * 44.0, sgn * 48.0, 'Y', 14), M['red'] if k != 1 else M['tag']))
            parts.append(mat(cyl('cpl', (X(380), Z(py)), 13.0, sgn * 48.0, sgn * 49.0, 'Y', 14), M['wht']))
    return join('Trinkets', parts)
TRG = [(648, 252), (660, 252), (664, 280), (650, 282)]
def build_decals():
    for sgn in (1, -1):
        DEC.append(mat(textw('CROCODYLE', 130.0, 95, Z(170), sgn, lambda x, z: 59.6), M['wht']))
        GLOW2.append(mat(textw('AM X', 50.0, 740, Z(122), sgn, lambda x, z: 48.2), M['rune']))
    return join('Decals', DEC)

def build_all():
    materials()
    O = {}
    O['Tube'] = build_tube(); O['Jaw'] = build_jaw(); O['Receiver'] = build_receiver(); O['Foregrip'] = build_foregrip()
    O['Drum'] = build_drum(); O['Grip'] = build_grip(); O['Sight'] = build_sight(); O['Stock'] = build_stock(); O['Trinkets'] = build_trinkets()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['steel'])
    O['Decals'] = build_decals()
    O['GlowMaw'] = join('GlowMaw', GLOW)
    O['Glow2Runes'] = join('Glow2Runes', GLOW2)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Launcher', par, {'Trigger': P3(650, 254)})

run(build_all, 'bdl')
