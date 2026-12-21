# CANNONBLASTER - iridescent violet + gold-trim heavy shotgun: deep box body with 4 recessed cyan windows, slatted cyan vent plate,
# white chevron armour plates, gold filigree panel, exposed cyan coil chamber with three gold shells, forked lower jaw, carbon pump,
# silver trigger guard, carbon grip, stock with gold scroll inlay and cyan light line.
# Ref: Legendary Grade/Cannonblaster.jpg, crop 150,180,1265,580 shear 0.02 scale 1.0. Muzzle px 10, bore py 150, 0.82 mm/px.
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'cnb', 'assets_leg_cnb', 'cnb.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 10, 150, 0.82
C0 = (-0.45, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.1, 0.0), C0), 'hero': (rel(1.15, 1.45, 0.5), C0),
         'q_front_hi': (rel(1.15, 1.0, 0.75), C0), 'q_rear_hi': (rel(-1.15, 1.0, 0.75), C0),
         'q_front_low': (rel(1.15, -1.05, -0.4), C0), 'q_rear_right': (rel(-1.15, -1.15, 0.35), C0),
         'front': (rel(2.1, 0.0, 0.0), C0), 'rear': (rel(-2.1, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.1), C0), 'under': (rel(0.0, 0.001, -2.1), C0)}
GROUPS = {'upper': ['Body', 'Plates', 'Decals'], 'lower': ['Receiver', 'Grip', 'Trigger', 'Pump'], 'attach': ['Stock', 'Chamber', 'Jaw']}

def materials():
    base_materials()
    shiny('cnb', body='#3a2a6a', dark='#1a1430', trim='#c8a858', seed=9930, rough=0.16)
    M['pur'] = worn('cnb_pur', '#3e2c70', '#2c3a68', metal=1.0, rough=0.16, wear='#8a7ac8', wear_rough=0.1, edge=0.4, patch=0.3, scratch=0.2, dirt=0.1, seed=9931)
    M['dk'] = worn('cnb_dk', '#1a1630', '#141026', metal=0.8, rough=0.28, wear='#5a5280', wear_rough=0.2, edge=0.4, patch=0.3, scratch=0.25, dirt=0.15, seed=9932)
    M['gold'] = worn('cnb_gold', '#c8a458', '#b8944a', metal=1.0, rough=0.18, wear='#f0dca0', wear_rough=0.1, edge=0.5, patch=0.2, scratch=0.25, dirt=0.15, seed=9933)
    M['wht'] = worn('cnb_wht', '#d8d6e0', '#c8c6d4', metal=0.9, rough=0.2, wear='#ffffff', wear_rough=0.1, edge=0.4, patch=0.3, scratch=0.25, dirt=0.1, seed=9934)
    M['carb'] = worn('cnb_carb', '#1a1a1e', '#26262c', metal=0.3, rough=0.3, wear='#4a4a52', wear_rough=0.25, edge=0.3, patch=0.6, scratch=0.2, dirt=0.15, seed=9935)
    M['steel'] = worn('cnb_steel', '#a8aab0', '#989aa0', metal=1.0, rough=0.22, wear='#e0e2e8', wear_rough=0.1, edge=0.4, patch=0.3, scratch=0.3, dirt=0.15, seed=9936)
    energy('cyan', '#30f0e8', 2.0)
    energy('cyan2', '#60ffe0', 1.3)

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
ZC = Z(150)
GLOW, GLOW2, DEC = [], [], []
HW = 40.0

def build_body():
    b = cprism('Body', cp([(15, 84), (700, 80), (870, 84), (870, 225), (560, 232), (380, 230), (15, 225)], 8), HW, 12.0)
    WIN = [(120, 92, 225, 128), (245, 92, 345, 128), (355, 92, 445, 128), (460, 92, 545, 128)]
    for sgn in (1, -1):
        for w in WIN: pocket(b, rrect(*w, 6), HW, depth=6.0, sides=(sgn,), ch=0.8)
        pocket(b, rrect(715, 125, 895, 205, 8), HW, depth=32.0, sides=(sgn,), ch=0.8)
    parts = [mat(bevel(b, 0.3, 1), M['pur'])]
    parts.append(mat(bevel(cprism('roof', cp([(15, 60), (700, 54), (870, 60), (870, 92), (15, 92)], 6), 24.0, 9.0), 0.3, 1), M['pur']))
    parts.append(mat(bevel(cprism('keel', cp([(15, 220), (380, 224), (560, 226), (870, 220), (870, 248), (560, 252), (15, 244)], 6), 25.0, 9.0), 0.3, 1), M['dk']))
    for xs in range(60, 860, 130): parts.append(plate([(xs, 52), (xs + 10, 52), (xs + 10, 62), (xs, 62)], 18.0, 4.0, 'gold'))
    for sgn in (1, -1):
        for w in WIN: GLOW.append(flat(rrect(w[0] + 4, w[1] + 4, w[2] - 4, w[3] - 4, 4), sgn, HW - 5.5, 1.0, M['cyan']))
        for w in WIN: parts.append(flat(rrect(w[0] - 4, w[1] - 4, w[2] + 4, w[3] + 4, 8), sgn, HW, 0.0001, M['gold']) if False else plate([(w[0] - 4, w[3] + 2), (w[2] + 4, w[3] + 2), (w[2] + 4, w[3] + 5), (w[0] - 4, w[3] + 5)], 0.6, 0.3, 'gold', sgn * HW))
        vp = cprism('vp', cp([(165, 150), (300, 150), (300, 240), (165, 240)], 5), 2.5, 1.2, sgn * (HW + 1.5))
        parts.append(mat(bevel(vp, 0.2, 1), M['steel']))
        for k in range(5): GLOW.append(flat(rrect(192 + 20 * k, 165, 204 + 20 * k, 225, 3), sgn, HW + 4.0, 1.0, M['cyan']))
        for (a, b2) in (((15, 86), (700, 82)), ((15, 222), (380, 227))):
            parts.append(mat(tube_path('gt', [Vector((X(a[0]), sgn * (HW - 1), Z(a[1]))), Vector((X(b2[0]), sgn * (HW - 1), Z(b2[1])))], 1.4, M['gold'], 4), M['gold']))
        parts.append(mat(cyl('sc', (X(105), Z(150)), 5.0, sgn * HW, sgn * (HW + 2), 'Y', 10), M['steel']))
    parts.append(plate([(20, 52), (690, 46), (700, 56), (20, 62)], 14.0, 5.0, 'gold'))      # gold top rib
    GLOW2.append(mat(cyl('eye', (X(15), Z(105)), 9.0, -6.0, 6.0, 'Y', 12) if False else plathe('eye', [(X(8), 0), (X(8), 10.0), (X(14), 10.0), (X(14), 0)], 14, Z(105)), M['cyan2']))
    parts.append(mat(plathe('mz', [(X(6), 0), (X(6), 22.0), (X(18), 22.0), (X(18), 0)], 8, Z(170)), M['dk']))
    return join('Body', parts)
def build_plates():
    parts = []
    for sgn in (1, -1):
        for dx in (0, 85):                                                   # white chevrons
            parts.append(plate([(400 + dx, 72), (470 + dx, 72), (505 + dx, 160), (470 + dx, 250), (400 + dx, 250), (435 + dx, 160)], 4.0, 2.0, 'wht', sgn * (HW + 1.0)))
        pn = cprism('pn', cp([(565, 140), (710, 140), (710, 240), (565, 240)], 5), 2.0, 1.0, sgn * (HW + 1.0))
        parts.append(mat(bevel(pn, 0.2, 1), M['gold']))
        for k in range(3):
            cx = 590 + 45 * k
            parts.append(mat(tube_path('fil', [Vector((X(cx + 16 * cos(t * 0.7)), sgn * (HW + 3.3), Z(190 - 22 * sin(t * 0.7) + 2 * t))) for t in range(10)], 1.0, M['dk'], 4), M['dk']))
            parts.append(mat(cyl('gem', (X(cx + 10), Z(160 + 30 * (k % 2))), 5.0, sgn * (HW + 3.0), sgn * (HW + 5.0), 'Y', 6), M['dk']))
    return join('Plates', parts)
def build_chamber():
    parts = []
    for sgn in (1, -1):
        fr = cprism('fr', cp([(705, 115), (905, 115), (905, 215), (705, 215)], 5), 3.0, 1.2, sgn * (HW + 1.5)); through(fr, rrect(715, 125, 895, 205, 8), ch=0.6)
        parts.append(mat(bevel(fr, 0.2, 1), M['gold']))
    GLOW.append(mat(plathe('coil', [(X(720), 0), (X(720), 16.0), (X(890), 16.0), (X(890), 0)], 12, Z(165)), M['cyan']))
    for xs in range(725, 890, 12): parts.append(mat(plathe('cr', [(X(xs), 0), (X(xs), 19.0), (X(xs + 5), 19.0), (X(xs + 5), 0)], 12, Z(165)), M['steel']))
    for px in (775, 825, 865):                                              # gold shells on top, primers facing out
        parts.append(mat(cyl('sh', (X(px), Z(100)), 17.0 / MMPX * 0.82, -HW - 4.0, HW + 4.0, 'Y', 16), M['gold']))
        for sgn in (1, -1): parts.append(mat(cyl('pr', (X(px), Z(100)), 6.0, sgn * (HW + 4.0), sgn * (HW + 5.0), 'Y', 12), M['steel']))
    parts.append(plate([(740, 80), (900, 80), (900, 118), (740, 118)], 20.0, 6.0, 'dk'))
    parts.append(plate([(685, 70), (735, 70), (740, 90), (680, 90)], 22.0, 6.0, 'dk'))
    for px in (775, 812): parts.append(plate([(px - 6, 60), (px + 6, 60), (px + 3, 32), (px - 3, 32)], 3.0, 1.0, 'gold'))   # sight fins
    return join('Chamber', parts)
def build_jaw():
    j = cprism('Jaw', cp([(10, 262), (75, 242), (380, 250), (380, 300), (110, 330), (40, 380), (12, 380)], 10), 22.0, 10.0)
    through(j, [(40, 270), (75, 258), (90, 300), (45, 335)], ch=0.8)
    parts = [mat(bevel(j, 0.3, 1), M['pur'])]
    for sgn in (1, -1):
        parts.append(mat(tube_path('gt', [Vector((X(x), sgn * 20.5, Z(y))) for x, y in ((15, 378), (45, 330), (110, 318), (375, 292))], 1.4, M['gold'], 4), M['gold']))
    return join('Jaw', parts)
def build_pump():
    p = cprism('Pump', cp([(380, 252), (560, 252), (562, 300), (380, 302)], 8), 27.0, 11.0)
    parts = [mat(bevel(p, 0.3, 1), M['carb'])]
    for xs in range(395, 550, 20): parts.append(plate([(xs, 250), (xs + 8, 250), (xs + 8, 304), (xs, 304)], 29.0, 3.0, 'carb'))
    for sgn in (1, -1): parts.append(plate([(375, 296), (565, 296), (565, 303), (375, 303)], 1.0, 0.4, 'gold', sgn * 27.0))
    parts.append(mat(plathe('rod', [(X(560), 0), (X(560), 6.0), (X(720), 6.0), (X(720), 0)], 10, Z(275)), M['steel']))
    return join('Pump', parts)
def build_receiver():
    r = cprism('Receiver', cp([(860, 60), (960, 90), (960, 240), (860, 240)], 8), 26.0, 12.0)
    parts = [mat(bevel(r, 0.3, 1), M['pur'])]
    gd = cprism('gd', cp([(735, 215), (865, 220), (860, 262), (740, 250)], 6), 10.0, 3.5); through(gd, rrect(770, 225, 850, 252, 8), ch=0.6)
    parts.append(mat(bevel(gd, 0.3, 1), M['steel']))
    for sgn in (1, -1):
        parts.append(plate([(880, 75), (955, 95), (955, 105), (880, 90)], 1.2, 0.5, 'wht', sgn * 26.0))
        GLOW2.append(flat(rrect(880, 75, 945, 84, 3), sgn, 26.2, 0.8, M['cyan2']))
    return join('Receiver', parts)
GRIP = [(858, 225), (898, 222), (935, 325), (915, 350), (880, 348), (868, 280)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 8), 15.0, 6.0)
    parts = [mat(bevel(g, 0.3, 1), M['carb'])]
    parts.append(plate([(850, 218), (905, 215), (910, 240), (855, 242)], 19.0, 5.0, 'steel'))
    return join('Grip', parts)
def build_stock():
    s = cprism('Stock', cp([(950, 92), (1100, 96), (1102, 230), (1050, 248), (955, 240)], 10), 21.0, 9.0)
    parts = [mat(bevel(s, 0.3, 1), M['pur'])]
    for sgn in (1, -1):
        parts.append(plate([(970, 115), (1080, 112), (1085, 200), (975, 205)], 1.5, 0.7, 'gold', sgn * 21.0))
        for k in range(3): parts.append(mat(tube_path('fil', [Vector((X(1000 + 25 * k + 14 * cos(t * 0.7)), sgn * 22.9, Z(160 - 20 * sin(t * 0.7) + 2 * t))) for t in range(9)], 0.9, M['dk'], 4), M['dk']))
        GLOW2.append(mat(tube_path('ln', [Vector((X(x), sgn * 23.0, Z(y))) for x, y in ((900, 175), (980, 175), (1000, 195), (1095, 195))], 1.8, M['cyan2'], 6), M['cyan2']))
    parts.append(plate([(1095, 94), (1112, 94), (1112, 232), (1096, 234)], 22.0, 6.0, 'dk'))
    return join('Stock', parts)
TRG = [(790, 228), (800, 228), (804, 250), (792, 251)]
def build_decals():
    for sgn in (1, -1):
        DEC.append(mat(textw('CANNONBLASTER', 110.0, 570, Z(130), sgn, lambda x, z: HW + 0.6), M['gold']))
        DEC.append(mat(textw('CB-12 GAUGE', 55.0, 320, Z(255), sgn, lambda x, z: 27.6), M['wht']))
    return join('Decals', DEC)

def build_all():
    materials()
    O = {}
    O['Body'] = build_body(); O['Plates'] = build_plates(); O['Chamber'] = build_chamber(); O['Jaw'] = build_jaw()
    O['Pump'] = build_pump(); O['Receiver'] = build_receiver(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['gold'])
    O['Decals'] = build_decals()
    O['GlowCyan'] = join('GlowCyan', GLOW)
    O['Glow2Lines'] = join('Glow2Lines', GLOW2)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Launcher', par, {'Trigger': P3(792, 230), 'Pump': P3(470, 276)})

run(build_all, 'cnb')
