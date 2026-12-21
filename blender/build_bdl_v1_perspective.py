# BOOMDILE - scrap-built croc-jaw rocket launcher: rusty olive scale-painted octagonal tube, toothed jaw muzzle, rope + leather wraps,
# dog tags and bottle caps, wooden foregrip block and carved pistol grip, chunky rear receiver with side housing, mirror sight on a post,
# bent-pipe loop stock. Ref: Legendary Grade/Boomdile.jpg is a strong-perspective 3/4 shot, so the side profile is re-drawn
# orthographically in mm (PX0=0, PY0=0, MMPX=1: "px" = mm rearwards / downwards, bore at 0).
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'bdl', 'assets_leg_bdl', 'bdl.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 0, 0, 1.0
C0 = (-0.55, 0, -0.02)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.6, 0.0), C0), 'hero': (rel(1.4, 1.8, 0.55), C0),
         'q_front_hi': (rel(1.4, 1.2, 0.9), C0), 'q_rear_hi': (rel(-1.4, 1.2, 0.9), C0),
         'q_front_low': (rel(1.4, -1.3, -0.5), C0), 'q_rear_right': (rel(-1.4, -1.4, 0.45), C0),
         'front': (rel(2.6, 0.0, 0.0), C0), 'rear': (rel(-2.6, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.6), C0), 'under': (rel(0.0, 0.001, -2.6), C0)}
GROUPS = {'upper': ['Tube', 'Jaw', 'Sight', 'Decals'], 'lower': ['Receiver', 'Grip', 'Trigger', 'Foregrip'], 'attach': ['Stock', 'Trinkets']}

def materials():
    base_materials()
    shiny('bdl', body='#4e6a3a', dark='#2a3020', trim='#8a5a30', seed=9890, rough=0.5)
    M['grn'] = worn('bdl_grn', '#56684a', '#4a5a3e', metal=0.6, rough=0.55, wear='#8a7a68', wear_rough=0.35, edge=0.7, patch=0.5, scratch=0.5, dirt=0.5, rust=0.6, seed=9891)
    M['rust'] = worn('bdl_rust', '#6a4a30', '#5a3a24', metal=0.7, rough=0.6, wear='#a08a70', wear_rough=0.35, edge=0.6, patch=0.5, scratch=0.4, dirt=0.4, rust=0.9, seed=9892)
    M['steel'] = worn('bdl_steel', '#7a7c7e', '#646668', metal=1.0, rough=0.35, wear='#c0c2c4', wear_rough=0.2, edge=0.6, patch=0.4, scratch=0.5, dirt=0.4, rust=0.4, seed=9893)
    M['wood'] = worn('bdl_wood', '#6a4a2c', '#583a22', metal=0.0, rough=0.7, wear='#a08060', wear_rough=0.5, edge=0.6, patch=0.4, scratch=0.5, dirt=0.4, seed=9894)
    M['rope'] = worn('bdl_rope', '#3a3426', '#2e2a1e', metal=0.0, rough=0.9, wear='#5a5240', wear_rough=0.8, edge=0.3, patch=0.3, scratch=0.2, dirt=0.4, seed=9895)
    M['lth'] = worn('bdl_lth', '#6a4428', '#5a3820', metal=0.0, rough=0.6, wear='#9a7050', wear_rough=0.4, edge=0.5, patch=0.4, scratch=0.4, dirt=0.4, seed=9896)
    M['tag'] = worn('bdl_tag', '#b8b4a0', '#a8a490', metal=1.0, rough=0.3, wear='#e0dcc8', wear_rough=0.2, edge=0.5, patch=0.3, scratch=0.5, dirt=0.3, seed=9897)
    M['red'] = worn('bdl_red', '#8a1a1a', '#701414', metal=0.8, rough=0.35, wear='#c0a080', wear_rough=0.3, edge=0.5, patch=0.3, scratch=0.4, dirt=0.3, seed=9898)
    M['wht'] = worn('bdl_wht', '#d8d4c4', '#c8c4b4', metal=0.0, rough=0.6, wear='#a09a8a', wear_rough=0.5, edge=0.4, patch=0.5, scratch=0.5, dirt=0.4, seed=9899)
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
ZC = Z(0)
def ring(x0, x1, r, m, seg=8): return mat(plathe('rg', [(X(x0), 0), (X(x0), r - 3), (X(x0) - 3, r), (X(x1) + 3, r), (X(x1), r - 3), (X(x1), 0)], seg, ZC), M[m])

GLOW, GLOW2, DEC = [], [], []

def build_tube():
    R = 82.0
    t = plathe('Tube', [(X(50), 52.0), (X(50), R - 6), (X(60), R), (X(560), R), (X(575), R - 8), (X(575), 52.0)], 6, ZC)
    parts = [mat(bevel(t, 0.4, 1), M['grn'])]
    for sgn in (1, -1):                                                       # scale plates, overlapping panels
        for k, (x0, x1) in enumerate(((70, 200), (210, 330), (340, 470), (480, 560))):
            parts.append(plate([(x0, -70 + 4 * k), (x1, -72 + 4 * k), (x1 + 6, -40), (x1, -12), (x0, -10)], 2.5, 1.4, 'grn' if k % 2 else 'rust', sgn * 80.5))
        for xs in range(90, 540, 22):
            parts.append(mat(cyl('sc', (X(xs), Z(-55 + (xs % 44) * 0.2)), 6.0, sgn * 82.5, sgn * 84.0, 'Y', 6), M['grn']))
    parts.append(mat(plathe('bore', [(X(30), 30.0), (X(30), 50.0), (X(120), 50.0), (X(120), 30.0)], 16, ZC), M['steel']))
    GLOW.append(mat(plathe('maw', [(X(110), 0.0), (X(110), 30.0), (X(118), 30.0), (X(118), 0.0)], 16, ZC), M['maw']))
    for (a, b) in ((120, 135), (250, 268), (290, 300), (520, 536)):          # rope wraps
        for k in range(3): parts.append(mat(plathe('rw', [(X(a + 5 * k), 0), (X(a + 5 * k), 84.0), (X(a + 5 * k + 4), 86.0), (X(a + 5 * k + 4), 0)], 10, ZC), M['rope']))
    parts.append(mat(plathe('strap', [(X(330), 0), (X(330), 85.0), (X(375), 85.0), (X(375), 0)], 6, ZC), M['lth']))
    for sgn in (1, -1):
        parts.append(mat(cyl('clamp', (X(115), Z(-30)), 10.0, sgn * 84.0, sgn * 92.0, 'Y', 10), M['rust']))
        for (x0, x1) in ((100, 550),): parts.append(mat(tube_path('rp', [Vector((X(x), sgn * 85.0, Z(-35 + 30 * sin(x / 60.0)))) for x in range(x0, x1, 25)], 3.0, M['rope'], 6), M['rope']))
    return join('Tube', parts)
def teeth(x0, x1, ybase, ytip, n):
    pts = []; w = (x1 - x0) / n
    for k in range(n): pts += [(x0 + w * k, ybase), (x0 + w * (k + 0.5), ytip)]
    return pts + [(x1, ybase)]
def build_jaw():
    parts = []
    up = [(-30, -95), (70, -95), (70, -55)] + list(reversed(teeth(-30, 70, -55, -35, 5)))
    lo = [(-30, 95), (70, 95), (70, 55)] + list(reversed(teeth(-30, 70, 55, 35, 5)))
    for pts in (up, lo):
        parts.append(mat(bevel(cprism('Jaw', cp(pts, 1), 72.0, 24.0), 0.4, 1), M['steel']))
    for sgn in (1, -1):
        side = [(-30, -60), (60, -60), (60, 60), (-30, 60)]
        sp = cprism('js', cp(side, 6), 8.0, 4.0, sgn * 74.0); through(sp, teeth(-25, 50, -20, 20, 4) + [(50, 30), (-25, 30)], ch=0.6)
        parts.append(mat(bevel(sp, 0.3, 1), M['rust']))
        for k in range(5):
            parts.append(mat(bevel(cprism('st', cp([(-30 + 20 * k, -95), (-20 + 20 * k, -118), (-10 + 20 * k, -95)], 1), 4.0, 1.2, sgn * 36.0), 0.2, 1), M['steel']))
            parts.append(mat(bevel(cprism('st', cp([(-30 + 20 * k, 95), (-20 + 20 * k, 118), (-10 + 20 * k, 95)], 1), 4.0, 1.2, sgn * 36.0), 0.2, 1), M['steel']))
    return join('Jaw', parts)
def build_receiver():
    r = cprism('Receiver', cp([(560, -90), (900, -95), (1000, -80), (1010, 70), (960, 95), (800, 110), (560, 85)], 10), 54.0, 28.0)
    parts = [mat(bevel(r, 0.4, 1), M['grn'])]
    parts.append(plate([(600, -110), (980, -112), (990, -92), (600, -90)], 36.0, 12.0, 'rust'))             # top cover
    for xs in range(620, 970, 18): parts.append(mat(gbox('fin', X(xs + 8), X(xs), -32.0, 32.0, Z(-112), Z(-120)), M['steel']))
    for sgn in (1, -1):
        h = cprism('hs', cp([(480, 30), (620, 20), (760, 40), (790, 140), (720, 210), (560, 215), (490, 150)], 10), 16.0, 14.0, sgn * 46.0)
        parts.append(mat(bevel(h, 0.4, 1), M['grn']))
        parts.append(plate([(520, 60), (720, 55), (740, 140), (690, 190), (560, 190), (520, 140)], 2.5, 1.2, 'steel', sgn * 64.5))
        parts.append(plate([(800, -60), (960, -65), (970, 40), (810, 50)], 3.0, 1.5, 'rust', sgn * 55.0))
        for (px, py) in ((820, -45), (950, -50), (820, 35), (955, 25), (540, 75), (700, 70)):
            parts.append(mat(cyl('bolt', (X(px), Z(py)), 5.0, sgn * 55.0, sgn * 68.0, 'Y', 6), M['steel']))
        for k, px in enumerate((850, 880, 910)): GLOW2.append(mat(cyl('led', (X(px), Z(80)), 4.0, sgn * 54.0, sgn * 58.0, 'Y', 8), M['rune']))
        GLOW2.append(flat([(600, -40), (640, -60), (680, -40), (640, -20)], sgn, 64.5, 1.2, M['rune']))
    parts.append(plate([(980, 60), (1100, 70), (1110, 110), (990, 120)], 32.0, 10.0, 'rust'))   # rear lower step
    return join('Receiver', parts)
def build_foregrip():
    g = cprism('Foregrip', cp([(170, 75), (430, 72), (440, 118), (180, 122)], 8), 36.0, 14.0)
    parts = [mat(bevel(g, 0.4, 1), M['wood'])]
    for sgn in (1, -1):
        for xs in (200, 260, 320, 380): parts.append(mat(gbox('gr', X(xs + 6), X(xs), sgn * 36.0 - 1.0, sgn * 36.0 + 1.0, Z(115), Z(80)), M['rust']))
    return join('Foregrip', parts)
GRIP = [(390, 115), (455, 112), (500, 330), (480, 350), (440, 352), (420, 330)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 20.0, 8.0)
    parts = [mat(bevel(g, 0.4, 1), M['wood'])]
    for sgn in (1, -1):
        for k in range(5):                                                   # carved bands
            parts.append(plate([(410 + 8 * k, 150 + 38 * k), (455 + 8 * k, 145 + 38 * k), (460 + 8 * k, 160 + 38 * k), (415 + 8 * k, 165 + 38 * k)], 1.5, 0.6, 'wood', sgn * 20.0))
    parts.append(plate([(375, 105), (470, 100), (470, 125), (378, 128)], 26.0, 7.0, 'rust'))
    return join('Grip', parts)
def build_sight():
    parts = [plate([(845, -95), (875, -95), (872, -175), (848, -175)], 8.0, 2.5, 'rust')]
    fr = cprism('fr', cp([(830, -180), (845, -265), (880, -265), (895, -180)], 6), 6.0, 2.0); through(fr, [(842, -190), (852, -255), (873, -255), (883, -190)], ch=0.5)
    parts.append(mat(bevel(fr, 0.3, 1), M['rust']))
    parts.append(mat(bevel(cprism('glass', cp([(842, -190), (852, -255), (873, -255), (883, -190)], 1), 0.8, 0.2), 0.1, 1), M['tag']))
    parts.append(mat(cyl('kn', (X(860), Z(-150)), 8.0, 8.0, 18.0, 'Y', 10), M['steel']))
    return join('Sight', parts)
def build_stock():
    pts = [Vector((X(x), 0.0, Z(z))) for x, z in ((1000, -50), (1090, -55), (1130, -40), (1145, 0), (1140, 80), (1120, 120), (1080, 130), (1020, 125))]
    parts = []
    for sgn in (1, -1):
        pp = [Vector((p.x, sgn * 24.0, p.z)) for p in pts]
        parts.append(mat(tube_path('Stock', pp, 18.0, M['steel'], 10), M['steel']))
        for k in (1, 4, 6): parts.append(mat(cyl('cl', (pp[k].x, pp[k].z), 22.0, sgn * 22.0, sgn * 48.0, 'Y', 10) if False else plathe('cl', [(pp[k].x - 0.012 * 1000 + 6, 0), (pp[k].x - 6, 0)], 8, pp[k].z) if False else cyl('cl', (pp[k].x, pp[k].z), 19.0, sgn * 14.0, sgn * 34.0, 'Y', 10), M['rust']))
    parts.append(plate([(1120, -20), (1160, -20), (1160, 110), (1120, 110)], 26.0, 15.0, 'lth'))   # butt pad
    parts.append(plate([(1000, -40), (1040, -40), (1040, 40), (1000, 40)], 30.0, 13.0, 'rust'))
    return join('Stock', parts)
def build_trinkets():
    parts = []
    for sgn in (1, -1):
        for k, (px, py) in enumerate(((345, 70), (395, 40), (660, -40), (700, 20))):     # dog tags on bead chains
            tg = cprism('tag', cp(rrect(px - 12, py, px + 12, py + 45, 8), 1), 1.0, 0.4, sgn * ((86.0 if px < 500 else 66.0) + 2 * k))
            parts.append(mat(bevel(tg, 0.2, 1), M['tag']))
            parts.append(mat(tube_path('ch', [Vector((X(px), sgn * ((85.5 if px < 500 else 65.5) + 2 * k), Z(py))), Vector((X(px - 8), sgn * ((84.5 if px < 500 else 64.5) + 2 * k), Z(py - 60)))], 0.8, M['steel'], 4), M['steel']))
        for k, (px, py) in enumerate(((600, 115), (612, 155), (624, 195))):           # bottle caps
            parts.append(mat(cyl('cap', (X(px), Z(py)), 18.0, sgn * 64.0, sgn * 68.0, 'Y', 14), M['red'] if k != 1 else M['tag']))
            parts.append(mat(cyl('cpl', (X(px), Z(py)), 13.0, sgn * 68.0, sgn * 69.0, 'Y', 14), M['wht']))
    return join('Trinkets', parts)
TRG = [(460, 125), (472, 125), (476, 160), (462, 162)]
def build_decals():
    for sgn in (1, -1):
        DEC.append(mat(textw('CROCODYLE', 220.0, 150, Z(8), sgn, lambda x, z: 85.2), M['wht']))
        GLOW2.append(mat(textw('AM X', 60.0, 640, Z(-75), sgn, lambda x, z: 56.6), M['rune']))
    return join('Decals', DEC)

def build_all():
    materials()
    O = {}
    O['Tube'] = build_tube(); O['Jaw'] = build_jaw(); O['Receiver'] = build_receiver(); O['Foregrip'] = build_foregrip()
    O['Grip'] = build_grip(); O['Sight'] = build_sight(); O['Stock'] = build_stock(); O['Trinkets'] = build_trinkets()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['steel'])
    O['Decals'] = build_decals()
    O['GlowMaw'] = join('GlowMaw', GLOW)
    O['Glow2Runes'] = join('Glow2Runes', GLOW2)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Launcher', par, {'Trigger': P3(462, 127)})

run(build_all, 'bdl')
