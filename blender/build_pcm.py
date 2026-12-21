# PEACEMAKER - navy police/SWAT assault rifle with gold chevron badge, cryo-blue glow slots, folding strut stock (Legendary Grade).
# Ref: Legendary Grade/Peacemaker ref.jpg, left profile crop 45,55,705,250 x2 (grid px). Muzzle px 10, bore py 115, 0.63 mm/px (~800 mm).
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'pcm', 'assets_leg_pcm', 'pcm.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 10, 115, 0.63
C0 = (-0.4, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.6, 0.0), C0), 'hero': (rel(0.8, 1.0, 0.35), C0),
         'q_front_hi': (rel(0.8, 0.7, 0.5), C0), 'q_rear_hi': (rel(-0.8, 0.7, 0.5), C0),
         'q_front_low': (rel(0.8, -0.8, -0.3), C0), 'q_rear_right': (rel(-0.8, -0.9, 0.25), C0),
         'front': (rel(1.5, 0.0, 0.0), C0), 'rear': (rel(-1.5, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 1.6), C0), 'under': (rel(0.0, 0.001, -1.6), C0)}
GROUPS = {'upper': ['Barrel', 'Guard', 'Receiver', 'Optic', 'Rear', 'Decals'], 'lower': ['Lower', 'Grip', 'Trigger', 'Mag'], 'attach': ['Stock']}

def materials():
    base_materials()
    shiny('pcm', body='#0d1c44', dark='#212122', trim='#6a6c70', seed=9880, rough=0.3)
    M['navy'] = worn('pcm_navy', '#0f1e46', '#0b1838', metal=0.45, rough=0.32, wear='#4a5a88', wear_rough=0.25, edge=0.6, patch=0.2, scratch=0.3, dirt=0.25, seed=9881)
    M['grey'] = worn('pcm_grey', '#6c6e72', '#606266', metal=0.85, rough=0.3, wear='#b4b6b8', wear_rough=0.15, edge=0.5, patch=0.2, scratch=0.35, dirt=0.25, seed=9882)
    M['blk'] = worn('pcm_blk', '#212122', '#1a1a1b', metal=0.3, rough=0.5, wear='#5a5a5c', wear_rough=0.35, edge=0.5, patch=0.3, scratch=0.3, dirt=0.35, seed=9883)
    M['steel'] = worn('pcm_steel', '#38393c', '#303134', metal=1.0, rough=0.28, wear='#8a8c90', wear_rough=0.15, edge=0.6, patch=0.2, scratch=0.4, dirt=0.3, seed=9884)
    M['gold'] = worn('pcm_gold', '#d4af37', '#b89430', metal=1.0, rough=0.25, wear='#f0d888', wear_rough=0.12, edge=0.5, patch=0.1, scratch=0.2, dirt=0.15, seed=9885)
    M['wht'] = worn('pcm_wht', '#f1f1f1', None, metal=0.0, rough=0.45, wear='#a4a6a8', wear_metal=0.0, edge=0.2, scratch=0.1, dirt=0.1, seed=9886)
    M['glass'] = simple('GLASS', '#60d0ff', rough=0.03, transmission=1.0)
    energy('cryo', '#40e8ff', 1.4)
    energy('red', '#ff2a2a', 1.3)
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
def rod(name, x0, x1, py, r, seg=8): return plathe(name, [(X(x0), 0), (X(x0), r), (X(x1), r), (X(x1), 0)], seg, Z(py))

GLOW, ALT, DEC = [], [], []

def build_barrel():
    zc = Z(115)
    prof = [(X(4), 0), (X(4), 6.5), (X(10), 7.5), (X(96), 7.5), (X(100), 6.0), (X(104), 6.0), (X(108), 9.0), (X(160), 9.0), (X(165), 6.0), (X(230), 6.0), (X(230), 0)]
    b = plathe('Barrel', prof, 8, zc)
    cut(b, cyl('bore', (X(60), zc), 3.2, X(110), X(0), 'X', 12))
    parts = [mat(bevel(b, 0.3, 1), M['steel'])]
    for x0 in (30, 55, 80): parts.append(mat(plathe('cl', [(X(x0), 0), (X(x0), 8.3), (X(x0 + 6), 8.3), (X(x0 + 6), 0)], 8, zc), M['steel']))
    fs = cprism('fs', cp([(160, 60), (195, 60), (200, 150), (110, 150), (110, 128), (160, 125)], 4), 7.0, 2.5)
    cut(fs, gbox('fsn', X(186), X(172), -2.0, 2.0, Z(56), Z(80)))
    parts.append(mat(bevel(fs, 0.3, 1), M['blk']))
    parts.append(mat(rod('gas', 120, 560, 82, 4.2), M['grey']))
    for x0 in range(140, 560, 45): parts.append(mat(rod('gc', x0, x0 + 8, 82, 5.6), M['steel']))
    return join('Barrel', parts)
def build_guard():
    st = [(X(140), Z(88), Z(160), 15.0, 10.0, 7.0), (X(300), Z(80), Z(168), 17.0, 11.0, 7.5), (X(500), Z(72), Z(178), 18.0, 11.5, 8.0), (X(640), Z(68), Z(186), 18.5, 11.5, 8.0)]
    g = oloft('Guard', st, crown=0.7, sh=0.6)
    for sgn in (1, -1):
        pocket(g, rrect(170, 110, 450, 140, 8), 17.0, depth=2.5, sides=(sgn,), ch=0.8)
        pocket(g, rrect(470, 130, 640, 172, 8), 18.0, depth=2.5, sides=(sgn,), ch=0.8)
    parts = [mat(bevel(g, 0.3, 1), M['navy'])]
    for sgn in (1, -1):
        for xa in (280, 380): GLOW.append(flat(rrect(xa, 121, xa + 38, 127, 2.5, 2), sgn, 16.0, 1.2, M['cryo']))
        for xa in (562, 590, 618): GLOW.append(flat(rrect(xa, 140, xa + 6, 170, 2.5, 2), sgn, 15.5, 1.5, M['cryo']))
        for xa in (520, 545, 640, 665): parts.append(kpin((xa, 175), sgn, 17.5, 2.2, M['steel'], h=1.0))
        parts.append(kplate(rrect(180, 150, 330, 162, 5), sgn, 16.5, 2.4, M['blk'], ch=0.8, bev=0.1))
        for xa in range(160, 640, 60): parts.append(kplate(rrect(xa, 92, xa + 40, 104, 4), sgn, 16.5, 2.2, M['steel'], ch=0.7, bev=0.1))
    return join('Guard', parts)
def build_receiver():
    r = cprism('Receiver', cp([(600, 62), (930, 62), (945, 100), (940, 200), (760, 200), (640, 195), (600, 150)], 12), 20.0, 8.0)
    for sgn in (1, -1): pocket(r, rrect(860, 115, 935, 160, 8), 20.0, depth=2.5, sides=(sgn,), ch=0.8)
    parts = [mat(bevel(r, 0.3, 1), M['grey'])]
    for sgn in (1, -1):
        sh = [(690, 110), (755, 110), (755, 160), (722, 190), (690, 160)]
        parts.append(kplate(sh, sgn, 20.0, 1.6, M['navy'], ch=0.6, bev=0.1))
        for k in range(3):
            y = 135 + k * 14
            parts.append(flat([(696, y), (722, y + 14), (748, y), (748, y + 7), (722, y + 21), (696, y + 7)], sgn, 21.6, 0.8, M['gold']))
        parts.append(flat([(716, 116), (728, 116), (722, 128)], sgn, 21.6, 0.8, M['gold']))
        DEC.append(mat(textw('TAC-UNIT 72', 40.0, 800, Z(103), sgn, lambda x, z: 20.0), M['wht']))
        DEC.append(mat(textw('POLICE / SWAT', 38.0, 800, Z(160), sgn, lambda x, z: 20.0), M['wht']))
        parts.append(kplate(rrect(780, 70, 880, 95, 5), sgn, 20.0, 1.4, M['navy'], ch=0.5, bev=0.1))
        GLOW.append(flat(rrect(850, 100, 880, 106, 2.5, 2), sgn, 20.0, 1.2, M['cryo']))
        for xa in (615, 900): parts.append(kpin((xa, 180), sgn, 20.0, 2.6, M['steel'], h=1.2))
    rl = cprism('rl', cp([(600, 55), (940, 55), (940, 66), (600, 66)], 2), 10.0, 2.0)
    for i in range(14): cut(rl, gbox('t', X(612 + i * 23), X(602 + i * 23), -11, 11, Z(52), Z(58)))
    parts.append(mat(bevel(rl, 0.2, 1), M['blk']))
    return join('Receiver', parts)
def build_optic():
    o = cprism('Optic', cp([(770, 58), (775, 35), (835, 22), (862, 30), (865, 58)], 4), 9.0, 3.0)
    cut(o, gbox('w', X(850), X(785), -20, 20, Z(30), Z(52)))
    parts = [mat(bevel(o, 0.3, 1), M['blk'])]
    parts.append(mat(_flat_prism('ln', PP([(785, 32), (850, 30), (850, 52), (785, 52)]), 'Y', -6.0, 6.0), M['glass']))
    ALT.append(mat(cyl('dot', (X(818), Z(42)), 0.8, -0.5, 0.5, 'Y', 8), M['red']))
    return join('Optic', parts)
def build_rear():
    r = oloft('Rear', [(X(930), Z(62), Z(175), 19.0, 9.0, 6.0), (X(1060), Z(72), Z(165), 15.0, 8.0, 6.0), (X(1160), Z(80), Z(150), 12.0, 7.0, 5.0)], crown=0.7, sh=0.6)
    for sgn in (1, -1): pocket(r, rrect(980, 120, 1130, 145, 6), 14.0, depth=2.0, sides=(sgn,), ch=0.6)
    parts = [mat(bevel(r, 0.3, 1), M['navy'])]
    for sgn in (1, -1):
        for xa in range(950, 1140, 40): parts.append(kplate(rrect(xa, 150, xa + 26, 160, 3), sgn, 13.5, 2.2, M['blk'], ch=0.6, bev=0.1))
        DEC.append(mat(textw('PCM-72 MOD 4', 34.0, 1050, Z(108), sgn, lambda x, z: 16.0), M['wht']))
        ALT.append(flat(rrect(1140, 115, 1150, 140, 2, 2), sgn, 12.5, 0.8, M['red']))
    return join('Rear', parts)
def build_stock():
    parts = []
    for py, yc in ((86, 0.0), (104, 0.0)): parts.append(mat(rod('sr', 940, 1160, py, 3.6), M['steel']))
    blk = cprism('sb', cp([(1150, 74), (1225, 74), (1230, 150), (1200, 160), (1150, 150)], 6), 14.0, 4.0)
    cut(blk, cyl('h', (X(1205), Z(95)), 4.0, -20, 20, 'Y', 10))
    parts.append(mat(bevel(blk, 0.3, 1), M['navy']))
    tab = cprism('tb', cp([(1215, 72), (1238, 52), (1255, 62), (1232, 90)], 3), 6.0, 2.0)
    parts.append(mat(bevel(tab, 0.2, 1), M['blk']))
    for sgn in (1, -1):
        st = cprism('st', cp([(1205, 150), (1222, 145), (1272, 280), (1262, 292), (1248, 290)], 4), 4.0, 1.4, yc=sgn * 9.0)
        parts.append(mat(bevel(st, 0.2, 1), M['navy']))
    parts.append(mat(cyl('hp', (X(1212), Z(152)), 6.0, -13, 13, 'Y', 10), M['steel']))
    ft = cprism('ft', cp([(1240, 280), (1280, 283), (1282, 300), (1245, 298)], 3), 14.0, 3.0)
    parts.append(mat(bevel(ft, 0.2, 1), M['blk']))
    return join('Stock', parts)
def build_lower():
    l = cprism('Lower', cp([(640, 190), (950, 190), (950, 210), (880, 214), (850, 245), (790, 245), (780, 214), (640, 214)], 6), 16.0, 6.0)
    through(l, rrect(796, 214, 846, 238, 8), ch=0.6)
    parts = [mat(bevel(l, 0.3, 1), M['blk'])]
    for sgn in (1, -1):
        DEC.append(mat(textw('PEACEKEEPER', 50.0, 712, Z(205), sgn, lambda x, z: 16.0), M['wht']))
        parts.append(kpin((900, 200), sgn, 16.0, 2.6, M['steel'], h=1.0))
    return join('Lower', parts)
GRIP = [(872, 210), (940, 200), (968, 240), (1000, 290), (998, 338), (980, 350), (930, 352), (915, 300), (895, 260)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 14.0, 7.0)
    parts = [mat(bevel(g, 0.3, 1), M['blk'])]
    for sgn in (1, -1):
        parts.append(kplate([(915, 240), (955, 238), (982, 300), (980, 330), (942, 335)], sgn, 14.0, 1.8, M['steel'], ch=0.6, bev=0.1))
        GLOW.append(flat(rrect(940, 306, 962, 314, 3, 2), sgn, 15.6, 0.8, M['cryo']))
    return join('Grip', parts)
MAG = [(642, 212), (762, 212), (752, 260), (718, 385), (606, 355), (628, 270)]
def build_mag():
    m = cprism('Mag', cp(MAG, 10), 13.0, 6.5)
    for sgn in (1, -1): pocket(m, [(645, 250), (735, 250), (708, 350), (622, 330)], 13.0, depth=2.0, sides=(sgn,), ch=0.6)
    parts = [mat(bevel(m, 0.3, 1), M['blk'])]
    for sgn in (1, -1):
        for k in range(2):
            y = 270 + k * 18
            parts.append(flat([(650, y), (685, y + 16), (720, y + 6), (720, y + 13), (685, y + 23), (650, y + 7)], sgn, 11.0, 1.0, M['grey']))
    bp = cprism('mb', cp([(598, 352), (722, 384), (716, 396), (594, 364)], 3), 15.0, 3.0)
    parts.append(mat(bevel(bp, 0.2, 1), M['steel']))
    return join('Mag', parts)
TRG = [(808, 205), (820, 205), (830, 232), (836, 238), (824, 240), (812, 225)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Guard'] = build_guard(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic()
    O['Rear'] = build_rear(); O['Stock'] = build_stock(); O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Mag'] = build_mag()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['steel'])
    O['Decals'] = join('Decals', DEC)
    O['GlowCryo'] = join('GlowCryo', GLOW)
    O['GlowAltRed'] = join('GlowAltRed', ALT)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Peacemaker', par, {'Trigger': P3(812, 207), 'Mag': P3(700, 214)})

run(build_all, 'pcm')
