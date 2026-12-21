# DUCK HUNTA - scrap-built twin-bore hunting rifle: slotted twin muzzle block, upper bore + lower rod, two lashed wooden planks with
# rope, burlap strips and hose clamps, dog tags and bottle caps, worn steel receiver with painted name, box magazine, long scope on an
# offset pipe mount, wooden grip, wooden stock with an angled steel butt plate.
# Ref: Legendary Grade/Duck Hunta red.jpg (turnaround sheet, middle = left view), crop 80,125,1340,390. 135 cm over 1242 px = 1.087 mm/px.
# Duck Hunta.jpg is the same gun in 3/4 (used for colours / wrap layout). Built with the showcase detail kit (leg_detail.py).
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'dkh', 'assets_leg_dkh', 'dkh.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 8, 145, 1.087
C0 = (-0.66, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.9, 0.0), C0), 'hero': (rel(1.55, 2.0, 0.6), C0),
         'q_front_hi': (rel(1.55, 1.35, 1.0), C0), 'q_rear_hi': (rel(-1.55, 1.35, 1.0), C0),
         'q_front_low': (rel(1.55, -1.45, -0.55), C0), 'q_rear_right': (rel(-1.55, -1.55, 0.5), C0),
         'front': (rel(2.9, 0.0, 0.0), C0), 'rear': (rel(-2.9, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.9), C0), 'under': (rel(0.0, 0.001, -2.9), C0)}
GROUPS = {'upper': ['Barrels', 'Planks', 'Scope', 'Decals'], 'lower': ['Receiver', 'Grip', 'Trigger', 'Magazine'], 'attach': ['Stock', 'Wraps', 'Trinkets', 'Bolt']}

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
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())

def materials():
    base_materials()
    shiny('dkh', body='#5a5c5e', dark='#2a2b2c', trim='#8a5a3a', seed=9960, rough=0.4)
    M['stl'] = wornH('dkh_stl', '#5c5e60', '#46484a', metal=1.0, rough=0.42, wear='#b8b9bb', wear_rough=0.25, rust=0.45, pits=0.7, gouge=0.6, seed=9961)
    M['dk'] = wornH('dkh_dk', '#2c2d2e', '#222324', metal=0.85, rough=0.5, wear='#96968f', edge=1.2, rust=0.3, seed=9962)
    M['wood'] = wornH('dkh_wood', '#6a4426', '#4e3018', rough=0.6, wear='#9a7a58', wear_metal=0.0, wear_rough=0.6, edge=1.2, patch=0.4, dirt=0.85, grain=0.05, seed=9963)
    M['rope'] = wornH('dkh_rope', '#8a7a50', '#6a5c3a', rough=0.95, wear='#a89a70', wear_metal=0.0, wear_rough=0.9, edge=0.3, patch=0.3, scratch=0.1, dirt=0.7, grain=0.08, seed=9964)
    M['cloth'] = wornH('dkh_cloth', '#5a5a32', '#46462a', rough=0.95, wear='#7a7a50', wear_metal=0.0, wear_rough=0.9, edge=0.3, patch=0.4, scratch=0.0, dirt=0.9, grain=0.1, seed=9965)
    M['cu'] = wornH('dkh_cu', '#8a5a3a', '#6a4430', metal=1.0, rough=0.35, wear='#d0a080', wear_rough=0.2, edge=1.0, patch=0.6, rust=0.3, seed=9966)
    M['tag'] = wornH('dkh_tag', '#a8a69a', '#989688', metal=1.0, rough=0.3, wear='#e0dcc8', wear_rough=0.2, edge=1.0, patch=0.4, seed=9967)
    M['red'] = wornH('dkh_red', '#9a2020', '#7a1818', metal=0.8, rough=0.35, wear='#d0b090', edge=1.0, patch=0.4, seed=9968)
    M['blu'] = wornH('dkh_blu', '#2a4a9a', '#203a80', metal=0.8, rough=0.35, wear='#d0c090', edge=1.0, patch=0.4, seed=9969)
    M['wht'] = wornH('dkh_wht', '#e0ddd0', '#cfcbbd', rough=0.6, wear='#8a8680', wear_metal=0.0, edge=0.8, patch=0.6, scratch=0.6, dirt=0.5, seed=9970)
    energy('lens', '#ff3020', 2.0)
    energy('led', '#ff5030', 1.6)

ZB = Z(118); ZM = Z(150); ZR = Z(182)
GLOW, GLOW2, DEC = [], [], []

def build_barrels():
    parts = []
    mb = cprism('Barrels', cp([(8, 100), (100, 100), (100, 200), (8, 200)], 4), 22.0, 5.0)
    dvents(mb, 20, 14, 5, 104, 128, 6, 15.0)                                         # slotted bore guard (upper)
    dvents(mb, 20, 14, 5, 172, 196, 6, 15.0)
    through(mb, rrect(18, 135, 90, 160, 8), ch=0.6)
    parts.append(mat(bevel(mb, 0.4, 1), M['stl']))
    for sgn in (1, -1):
        parts += dscrews([(15, 106), (93, 106), (15, 194), (93, 194)], sgn, 22.0, 2.4, M['dk'])
        parts += dstamp(['DH-2 TWIN'], 55, 166, sgn, 22.0, 30.0, M['dk'])
    for (z, r, x0, x1) in ((ZB, 12.0, 100, 210), (ZM, 17.0, 100, 210), (ZR, 7.0, 100, 210)):
        parts.append(mat(plathe('tb', [(X(x0), r * 0.55), (X(x0), r), (X(x1), r), (X(x1), r * 0.55)], 16, z), M['stl']))
        for xs in (110, 150, 190): parts.append(mat(plathe('cl', [(X(xs), 0), (X(xs), r + 2.2), (X(xs + 6), r + 2.2), (X(xs + 6), 0)], 12, z), M['dk']))
    parts.append(mat(plathe('bore', [(X(6), 0), (X(6), 9.0), (X(10), 9.0), (X(10), 0)], 16, ZM), M['dk']))
    return join('Barrels', parts)
def build_planks():
    parts = []
    for (y0, y1, hw) in ((95, 146, 30.0), (148, 196, 27.0)):
        p = cprism('pk', cp([(185, y0), (830, y0 - 4), (830, y1), (185, y1)], 6), hw, 6.0)
        for sgn in (1, -1):
            dseams(p, [[(200, y0 + 12 + k * 9), (400, y0 + 14 + k * 9), (600, y0 + 11 + k * 9), (820, y0 + 13 + k * 9)] for k in range(4)], sgn, hw, w=0.8, d=0.6)
        parts.append(mat(bevel(p, 0.4, 1), M['wood']))
        for sgn in (1, -1):
            parts += dscrews([(205, y0 + 10), (500, y0 + 8), (800, y0 + 8)], sgn, hw, 2.6, M['dk'])
    return join('Planks', parts)
def boxwrap(x0, ztop, zbot, hw, pitch, turns, r, m, k=0):
    """rope wound round a rectangular section: corner points advancing pitch mm per quarter turn"""
    c = [(hw, ztop), (-hw, ztop), (-hw, zbot), (hw, zbot)]; pts = []; x = X(x0)
    for q in range(turns * 4 + 1):
        y, z = c[(q + k) % 4]; pts.append(Vector((x, y, z))); x -= pitch
    return mat(tube_path('rp', pts, r, m, 6), m)
def build_wraps():
    parts = []
    zt, zb = Z(92), Z(198)
    for (a, b) in ((230, 245), (380, 395), (470, 485), (610, 622), (720, 735)):         # hose clamps: flat bands + screw boxes
        parts.append(plate([(a, 90), (b, 90), (b, 200), (a, 200)], 32.5, 9.0, 'stl', b=0.2))
        for sgn in (1, -1):
            parts.append(mat(bevel(gbox('hs', X(b + 2), X(a - 2), sgn * 32.0, sgn * 37.0, Z(120), Z(104)), 0.4, 1), M['stl']))
            parts.append(dscrew(((a + b) / 2, 112), sgn, 37.0, 2.4, M['dk']))
    for k, x0 in enumerate((200, 300, 420, 540, 650, 760)):
        parts.append(boxwrap(x0, zt + 1.5, zb - 1.5, 32.0, 6.0, 2, 2.4, M['rope'], k))
    for k, (x0, w) in enumerate(((260, 40), (420, 55), (560, 50), (660, 45))):          # burlap strips (diagonal bands)
        for sgn in (1, -1):
            parts.append(plate([(x0, 92), (x0 + w, 92), (x0 + w + 40, 200), (x0 + 40, 200)], 1.4, 0.6, 'cloth', sgn * 31.5))
        parts.append(plate([(x0, 86), (x0 + w, 86), (x0 + w, 93), (x0, 93)], 32.5, 8.0, 'cloth'))
        parts.append(plate([(x0 + 40, 199), (x0 + w + 40, 199), (x0 + w + 40, 205), (x0 + 40, 205)], 32.5, 8.0, 'cloth'))
    return join('Wraps', parts)
def build_trinkets():
    parts = []
    for sgn in (1, -1):
        for (px, py) in ((490, 110), (560, 105)):
            tg = cprism('tag', cp(rrect(px - 12, py, px + 12, py + 40, 8), 1), 0.9, 0.3, sgn * 33.0); through(tg, rrect(px - 3, py + 3, px + 3, py + 8, 2), ch=0.2)
            parts.append(mat(bevel(tg, 0.2, 1), M['tag']))
            parts += dstamp(['D.HUNT', '0-1'], px, py + 16, sgn, 33.5, 14.0, M['dk'])
        for k, (px, py, m) in enumerate(((620, 120, 'red'), (680, 108, 'blu'), (720, 125, 'red'), (690, 175, 'red'))):
            parts.append(mat(cyl('cap', P(px, py), 14.0, *yy(sgn, 31.0, 34.0), 'Y', 18), M[m]))
            parts.append(mat(cyl('cpl', P(px, py), 9.0, *yy(sgn, 33.8, 34.4), 'Y', 18), M['wht']))
        tg = cprism('hang', cp([(620, 190), (700, 190), (690, 235), (630, 235)], 6), 1.2, 0.4, sgn * 32.0)
        parts.append(mat(bevel(tg, 0.2, 1), M['cu']))
    return join('Trinkets', parts)
def build_receiver():
    r = cprism('Receiver', cp([(820, 88), (1015, 92), (1015, 200), (960, 205), (830, 200)], 6), 28.0, 7.0)
    for sgn in (1, -1): dseams(r, [[(840, 100), (1005, 102)], [(900, 100), (900, 195)], [(840, 188), (1005, 190)]], sgn, 28.0)
    pocket(r, rrect(930, 104, 1000, 126, 4), 28.0, depth=3.0, sides=(1,), ch=0.4)            # ejection port
    parts = [mat(bevel(r, 0.4, 1), M['stl'])]
    parts.append(drail(830, 1005, 88, 10.0, M['dk'], pitch_px=9))
    for sgn in (1, -1):
        parts += dscrews([(842, 108), (985, 118), (842, 185), (995, 185), (900, 150)], sgn, 28.0, 2.6, M['dk'])
        parts += drivets(840, 1000, 16, 196, sgn, 28.0, 1.3, M['dk'])
        parts.append(dlever([(965, 150), (990, 145), (992, 155), (967, 158)], sgn, 28.0, M['dk']))
        parts.append(dled((1000, 165), sgn, 28.0, 2.5, M['led']) if sgn > 0 else dscrew((1000, 165), sgn, 28.0, 2.0, M['dk']))
    parts.append(mat(gbox('mc', X(915), X(900), -9.0, 9.0, Z(215), Z(200)), M['dk']))     # mag catch
    gd = cprism('gd', cp([(950, 198), (1000, 198), (995, 232), (955, 228)], 5), 8.0, 2.5); through(gd, rrect(960, 204, 990, 224, 7), ch=0.5)
    parts.append(mat(bevel(gd, 0.3, 1), M['stl']))
    return join('Receiver', parts)
def build_bolt():
    parts = [mat(plathe('bb', [(X(930), 0), (X(930), 8.0), (X(995), 8.0), (X(995), 0)], 12, Z(115), 18.0), M['dk'])]
    parts.append(mat(tube_path('bh', [Vector((X(985), 18.0, Z(115))), Vector((X(990), 40.0, Z(120))), Vector((X(994), 46.0, Z(135)))], 3.0, M['stl'], 8), M['stl']))
    parts.append(mat(plathe('knob', [(X(992), 0), (X(992), 6.0), (X(997), 7.0), (X(1003), 6.0), (X(1003), 0)], 10, Z(135), 46.0) if False else cyl('knob', P(994, 137), 6.5, 42.0, 52.0, 'Y', 14), M['dk']))
    return join('Bolt', parts)
def build_magazine():
    mg = cprism('Magazine', cp([(815, 182), (905, 182), (903, 262), (817, 262)], 5), 22.0, 6.0)
    for sgn in (1, -1): dseams(mg, [[(835, 190), (835, 255)], [(860, 190), (860, 255)], [(885, 190), (885, 255)]], sgn, 22.0)
    parts = [mat(bevel(mg, 0.4, 1), M['stl'])]
    parts.append(plate([(812, 256), (908, 256), (908, 268), (812, 268)], 24.0, 3.0, 'dk'))
    for sgn in (1, -1): parts += dscrews([(825, 262), (895, 262)], sgn, 24.0, 1.8, M['stl'], 0.8)
    return join('Magazine', parts)
def build_scope():
    zs = Z(35)
    parts = [mat(plathe('Scope', [(X(810), 16.0), (X(810), 24.0), (X(820), 26.0), (X(850), 26.0), (X(860), 20.0), (X(930), 20.0), (X(940), 26.0), (X(968), 26.0), (X(968), 16.0)], 18, zs), M['stl'])]
    for (a, b) in ((862, 868), (874, 880), (886, 892), (898, 904)): parts.append(mat(plathe('kr', [(X(a), 0), (X(a), 22.0), (X(b), 22.0), (X(b), 0)], 18, zs), M['dk']))
    parts.append(mat(plathe('cu', [(X(822), 0), (X(822), 27.5), (X(846), 27.5), (X(846), 0)], 18, zs), M['cu']))
    parts.append(mat(ribbed('trt', X(905), X(885), zs + 20.0, zs + 34.0, -9.0, 9.0, 10, M['dk']), M['dk']))
    GLOW.append(mat(plathe('lens', [(X(808), 0), (X(808), 16.5), (X(812), 16.5), (X(812), 0)], 18, zs), M['lens']))
    GLOW.append(mat(plathe('lens2', [(X(964), 0), (X(964), 16.5), (X(970), 16.5), (X(970), 0)], 18, zs), M['lens']))
    pm = [Vector((X(x), 0.0, Z(y))) for x, y in ((605, 92), (610, 72), (640, 66), (800, 66), (815, 62))]
    parts.append(mat(tube_path('pipe', pm, 6.0, M['stl'], 10), M['stl']))
    parts.append(plate([(795, 50), (815, 50), (815, 92), (795, 92)], 9.0, 3.0, 'stl'))
    parts.append(plate([(905, 55), (930, 55), (930, 92), (905, 92)], 9.0, 3.0, 'stl'))
    for sgn in (1, -1): parts += dscrews([(805, 60), (918, 62)], sgn, 9.0, 2.0, M['dk'], 0.8)
    return join('Scope', parts)
GRIP = [(958, 200), (1010, 195), (1052, 248), (1040, 268), (1012, 262), (990, 228)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 8), 17.0, 6.0)
    parts = [mat(bevel(g, 0.4, 1), M['wood'])]
    for sgn in (1, -1):
        parts.append(dknurl(1000, 1030, 210, 250, sgn, 17.0, 7, M['wood'], vertical=False))
        parts.append(dscrew((1015, 232), sgn, 18.5, 2.4, M['dk']))
    return join('Grip', parts)
def build_stock():
    s = cprism('Stock', cp([(1010, 95), (1180, 100), (1190, 112), (1190, 160), (1100, 162), (1010, 168)], 6), 24.0, 7.0)
    for sgn in (1, -1): dseams(s, [[(1020, 110 + 10 * k), (1180, 112 + 10 * k)] for k in range(4)], sgn, 24.0, w=0.8, d=0.6)
    parts = [mat(bevel(s, 0.4, 1), M['wood'])]
    bp = cprism('bp', cp([(1170, 88), (1215, 82), (1250, 92), (1235, 140), (1215, 250), (1175, 250), (1170, 160)], 6), 18.0, 6.0)
    through(bp, rrect(1190, 175, 1210, 235, 6), ch=0.5)
    parts.append(mat(bevel(bp, 0.4, 1), M['stl']))
    for sgn in (1, -1):
        parts += dscrews([(1180, 100), (1180, 150), (1200, 240)], sgn, 18.0, 2.2, M['dk'])
        parts += dstamp(['DH ARMS', 'NO. 0451'], 1200, 160, sgn, 18.0, 22.0, M['dk'])
        parts.append(dloop((1120, 168), sgn, 24.0, 7.0, M['stl']))
    for k, x0 in enumerate((1040, 1110)): parts.append(boxwrap(x0, Z(95) + 1.5, Z(166) - 1.5, 25.0, 5.0, 2, 2.2, M['rope'], k))
    return join('Stock', parts)
TRG = [(970, 206), (978, 206), (982, 224), (972, 225)]
def build_decals():
    for sgn in (1, -1):
        DEC.append(mat(textw('DUCK', 70.0, 880, Z(118), sgn, lambda x, z: 28.3), M['wht']))
        DEC.append(mat(textw('HUNTA', 85.0, 885, Z(148), sgn, lambda x, z: 28.3), M['wht']))
        DEC.extend(dstamp(['CAL .50 HUNT', 'SER DK-1135'], 870, 183, sgn, 28.0, 40.0, M['dk']))
    return join('Decals', DEC)

def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['Planks'] = build_planks(); O['Wraps'] = build_wraps(); O['Trinkets'] = build_trinkets()
    O['Receiver'] = build_receiver(); O['Bolt'] = build_bolt(); O['Magazine'] = build_magazine(); O['Scope'] = build_scope()
    O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['dk'])
    O['Decals'] = build_decals()
    O['GlowLens'] = join('GlowLens', GLOW)
    O['Glow2Led'] = join('Glow2Led', [mat(cyl('ld', P(1000, 140), 2.0, -29.0, 29.0, 'Y', 10), M['led'])])
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(972, 208), 'Bolt': P3(960, 115), 'Magazine': P3(860, 185)})

run(build_all, 'dkh')
