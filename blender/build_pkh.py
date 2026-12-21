# PACKIN HEAT - navy/silver filigree energy pistol with a teal power canister (Legendary Grade).
# Ref: Legendary Grade/Packin Heat ref.jpg, left profile crop 25,370,695,735 x2. Muzzle px 20, bore py 150, 0.23 mm/px (~300 mm).
# Identity: long navy shroud with gold filigree over a gunmetal rail, silver receiver with star-triangle emblem + slot window + red LED,
# rear block clamping a glowing teal canister, hammer spur, rear sight, lower frame with PACKIN HEAT lettering + red/blue LEDs,
# square trigger guard, raked navy grip with silver side plates, big angled base plate.
# FX: teal canister glow (Glow) alternating with red LEDs (GlowAlt).
import os
from mathutils import Vector, Matrix
from math import atan2, pi, cos, sin
GID, ASSETS, GLB = 'pkh', 'assets_leg_pkh', 'pkh.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 20, 150, 0.23
C0 = (-0.15, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 0.95, 0.0), C0), 'hero': (rel(0.45, 0.6, 0.2), C0),
         'q_front_hi': (rel(0.45, 0.4, 0.32), C0), 'q_rear_hi': (rel(-0.45, 0.4, 0.32), C0),
         'q_front_low': (rel(0.45, -0.45, -0.2), C0), 'q_rear_right': (rel(-0.45, -0.5, 0.15), C0),
         'front': (rel(0.9, 0.0, 0.0), C0), 'rear': (rel(-0.9, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 0.95), C0), 'under': (rel(0.0, 0.001, -0.95), C0)}
GROUPS = {'upper': ['Shroud', 'Receiver', 'Rear', 'Sight', 'Decals'], 'lower': ['Frame', 'Grip', 'Trigger'], 'attach': ['Canister']}

def materials():
    base_materials()
    shiny('pkh', body='#1c2540', dark='#2a2c30', trim='#b8bcc0', seed=9990, rough=0.22)
    M['navy'] = worn('pkh_navy', '#1b2442', '#161e38', metal=0.6, rough=0.26, wear='#58668c', wear_rough=0.2, edge=0.6, patch=0.2, scratch=0.3, dirt=0.2, seed=9991)
    M['silver'] = worn('pkh_silver', '#b4b8bc', '#a6aaae', metal=1.0, rough=0.22, wear='#e6e8ea', wear_rough=0.1, edge=0.5, patch=0.15, scratch=0.35, dirt=0.2, seed=9992)
    M['gun'] = worn('pkh_gun', '#4a4c50', '#414347', metal=0.9, rough=0.3, wear='#a4a8ac', wear_rough=0.15, edge=0.6, patch=0.2, scratch=0.4, dirt=0.3, seed=9993)
    M['gold'] = worn('pkh_gold', '#b8944c', '#a08040', metal=1.0, rough=0.28, wear='#e8cc88', wear_rough=0.15, edge=0.5, patch=0.15, scratch=0.25, dirt=0.2, seed=9994)
    M['grp'] = worn('pkh_grp', '#2a2c30', '#232528', metal=0.2, rough=0.55, wear='#6a6c70', wear_rough=0.45, edge=0.5, patch=0.3, scratch=0.3, dirt=0.4, seed=9995)
    M['wht'] = worn('pkh_wht', '#e4e6e8', None, metal=0.0, rough=0.45, wear='#a4a6a8', wear_metal=0.0, edge=0.2, scratch=0.1, dirt=0.1, seed=9996)
    M['glass'] = simple('GLASS', '#40c8c8', rough=0.03, transmission=1.0)
    energy('teal', '#2ae0d8', 1.2)
    energy('red', '#ff2a2a', 1.3)
    energy('blu', '#6aa8ff', 1.2)
    M['decal'] = M['wht']

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t
def rrect(x0, y0, x1, y1, r, n=4):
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
def stripe(pts_px, sgn, y, r=0.3):
    return mat(tube_path('ps', [Vector((P(*p)[0], sgn * y, P(*p)[1])) for p in pts_px], r, M['gold'], 4), M['gold'])

GLOW, ALT, DEC = [], [], []

def build_shroud():
    s = oloft('Shroud', [(X(20), Z(86), Z(200), 11.0, 5.0, 2.0), (X(40), Z(80), Z(200), 13.5, 6.0, 2.5), (X(640), Z(80), Z(200), 13.5, 6.0, 2.5)], crown=0.9, sh=0.6)
    cut(s, cyl('bore', (0, 0), 4.5, X(70), X(10), 'X', 16))
    for sgn in (1, -1): pocket(s, rrect(80, 120, 300, 150, 6), 13.5, depth=2.0, sides=(sgn,), ch=0.5)
    parts = [mat(bevel(s, 0.3, 1), M['navy'])]
    rl = cprism('rl', cp([(20, 198), (870, 198), (870, 250), (60, 250), (20, 232)], 6), 11.0, 4.0)
    for sgn in (1, -1): pocket(rl, rrect(110, 212, 240, 236, 4), 11.0, depth=2.0, sides=(sgn,), ch=0.5)
    parts.append(mat(bevel(rl, 0.3, 1), M['gun']))
    for sgn in (1, -1):
        parts.append(stripe([(40, 190), (90, 170), (150, 185), (200, 175), (300, 190), (400, 178), (520, 190)], sgn, 13.6))
        parts.append(stripe([(560, 90), (600, 110), (640, 100)], sgn, 13.6))
        ALT.append(flat([(30, 236), (60, 236), (60, 242), (30, 242)], sgn, 11.0, 0.6, M['red']))
    return join('Shroud', parts)
def build_receiver():
    r = cprism('Receiver', cp([(520, 82), (870, 82), (870, 205), (520, 205)], 6), 15.0, 4.5)
    for sgn in (1, -1): pocket(r, rrect(640, 110, 860, 180, 10), 15.0, depth=3.0, sides=(sgn,), ch=0.8)
    parts = [mat(bevel(r, 0.3, 1), M['silver'])]
    parts.append(mat(cyl('rod', (X(750), Z(145)), 7.0, -12.5, 12.5, 'Y', 12) if False else plathe('rod', [(X(650), 0), (X(650), 7.5), (X(855), 7.5), (X(855), 0)], 12, Z(145)), M['gun']))
    for sgn in (1, -1):
        parts.append(flat([(560, 100), (620, 100), (590, 150)], sgn, 15.0, 1.2, M['gun']))
        parts.append(flat([(560, 145), (620, 145), (590, 95)], sgn, 15.0, 1.0, M['gun']))
        ALT.append(flat([(530, 130), (540, 130), (540, 185), (530, 185)], sgn, 15.0, 0.8, M['red']))
    return join('Receiver', parts)
def build_rear():
    r = cprism('Rear', cp([(860, 72), (1230, 80), (1236, 262), (860, 262)], 8), 16.0, 5.0)
    cut(r, gbox('can', X(930), X(1210), -20.0, 20.0, Z(76), Z(200)))
    parts = [mat(bevel(r, 0.3, 1), M['silver'])]
    for x0 in (930, 1170): parts.append(mat(bevel(plathe('clp', [(X(x0), 0), (X(x0), 13.5), (X(x0 + 30), 13.5), (X(x0 + 30), 0)], 16, Z(140)), 0.3, 1), M['silver']))
    hm = cprism('hm', cp([(1225, 90), (1270, 70), (1290, 80), (1250, 120), (1230, 130)], 2), 5.0, 1.5)
    parts.append(mat(bevel(hm, 0.2, 1), M['gun']))
    for sgn in (1, -1): parts.append(kpin((1210, 230), sgn, 16.0, 3.0, M['gun'], h=1.2))
    return join('Rear', parts)
def build_canister():
    zc = Z(140)
    c = plathe('Canister', [(X(955), 0), (X(955), 11.0), (X(960), 11.8), (X(1165), 11.8), (X(1170), 11.0), (X(1170), 0)], 20, zc)
    parts = [mat(c, M['glass'])]
    GLOW.append(mat(plathe('cg', [(X(965), 0), (X(965), 9.5), (X(1160), 9.5), (X(1160), 0)], 16, zc), M['teal']))
    for sgn in (1, -1): DEC.append(mat(textw('O', 6.0, 1010, zc, sgn, lambda x, z: 12.2), M['wht']))
    return join('Canister', parts)
def build_sight():
    s = cprism('Sight', cp([(905, 10), (938, 10), (945, 76), (898, 76)], 2), 4.0, 1.2)
    cut(s, gbox('n', X(918), X(926), -1.0, 1.0, Z(6), Z(22)))
    return mat(bevel(s, 0.2, 1), M['gun'])
def build_frame():
    f = cprism('Frame', cp([(585, 248), (1075, 248), (1075, 300), (830, 300), (830, 462), (600, 462), (585, 440)], 6), 13.0, 4.0)
    through(f, rrect(610, 300, 812, 440, 14), ch=0.8)
    parts = [mat(bevel(f, 0.3, 1), M['gun'])]
    for sgn in (1, -1):
        parts.append(kplate(rrect(605, 256, 760, 282, 6), sgn, 13.0, 1.6, M['grp'], ch=0.5, bev=0.1))
        ALT.append(flat([(640, 265), (668, 265), (668, 273), (640, 273)], sgn, 14.6, 0.6, M['red']))
        GLOW.append(flat([(690, 265), (718, 265), (718, 273), (690, 273)], sgn, 14.6, 0.6, M['blu']))
        DEC.append(mat(textw('PACKIN HEAT', 26.0, 900, Z(270), sgn, lambda x, z: 13.0), M['wht']))
    return join('Frame', parts)
GRIP = [(820, 290), (1075, 290), (1085, 520), (1070, 560), (930, 610), (890, 520), (850, 400)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 8), 15.0, 5.0)
    parts = [mat(bevel(g, 0.3, 1), M['navy'])]
    for sgn in (1, -1):
        parts.append(kplate([(930, 380), (1010, 360), (1040, 500), (960, 560)], sgn, 15.0, 2.2, M['grp'], ch=0.8, bev=0.2))
        parts.append(stripe([(870, 300), (900, 420), (930, 560)], sgn, 15.1))
        parts.append(stripe([(1060, 300), (1070, 450), (1060, 540)], sgn, 15.1))
    bp = cprism('bp', cp([(640, 700), (1075, 560), (1095, 575), (1095, 600), (680, 735), (640, 728)], 6), 22.0, 5.0)
    parts.append(mat(bevel(bp, 0.3, 1), M['navy']))
    pd = cprism('pd', cp([(760, 690), (830, 668), (832, 700), (765, 720)], 3), 10.0, 2.0)
    parts.append(mat(bevel(pd, 0.2, 1), M['gun']))
    return join('Grip', parts)
TRG = [(730, 308), (748, 308), (770, 350), (768, 400), (752, 410), (748, 380), (740, 340)]

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Receiver'] = build_receiver(); O['Rear'] = build_rear(); O['Canister'] = build_canister(); O['Sight'] = build_sight()
    O['Frame'] = build_frame(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['silver'])
    O['Decals'] = join('Decals', DEC)
    O['GlowTeal'] = join('GlowTeal', GLOW)
    O['GlowAltRed'] = join('GlowAltRed', ALT)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'PackinHeat', par, {'Trigger': P3(738, 310)})

run(build_all, 'pkh')
