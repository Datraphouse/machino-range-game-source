# LIL BESSIE ("OLD GATLER") - rope-wrapped rusted heavy machine gun (Legendary Grade). Ref: Legendary Grade/Lil Bessie Ref.jpg,
# left profile crop 60,90,990,345 x2 (refs/leg/lbs_grid.png). Muzzle px 30, bore line py 225, 0.69 mm/px (~1240 mm).
# Identity: octagonal rusted jacket with rope bundles + dangling rope ends, painted flag panel with X ropes, wood handguard under it,
# riveted receiver with belt window (brass cartridges), tall rear sight post, side cocking knob rods, brass OLD GATLER plates,
# twin brass/mesh ammo boxes, wood pistol grip + stock with chains + dog tags, thick butt pad.
# FX: muzzle heat ring (GlowArc on fire), glowing ember bore (Glow).
import os
from mathutils import Vector, Matrix
from math import atan2, pi, cos, sin
GID, ASSETS, GLB = 'lbs', 'assets_leg_lbs', 'lbs.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 30, 225, 0.69
C0 = (-0.62, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 3.4, 0.0), C0), 'hero': (rel(1.5, 2.0, 0.6), C0),
         'q_front_hi': (rel(1.6, 1.4, 1.1), C0), 'q_rear_hi': (rel(-1.6, 1.4, 1.1), C0),
         'q_front_low': (rel(1.6, -1.6, -0.6), C0), 'q_rear_right': (rel(-1.6, -1.7, 0.5), C0),
         'front': (rel(3.0, 0.0, 0.0), C0), 'rear': (rel(-3.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 3.2), C0), 'under': (rel(0.0, 0.001, -3.2), C0)}
GROUPS = {'upper': ['Jacket', 'Receiver', 'Rope', 'Flag', 'Sight', 'Decals'], 'lower': ['Handguard', 'Stock', 'Grip', 'Guard', 'Trigger'],
          'attach': ['Mag']}

def materials():
    base_materials()
    shiny('lbs', body='#5a4a3e', dark='#2b2622', trim='#8a8076', seed=9900, rough=0.5)
    M['rust'] = worn('lbs_rust', '#5b4232', '#4a4a48', metal=0.65, rough=0.62, wear='#8f8a84', wear_rough=0.35, edge=0.9, patch=0.85, scratch=0.6, dirt=0.75, seed=9901)
    M['iron'] = worn('lbs_iron', '#55565a', '#4a4b4e', metal=0.85, rough=0.42, wear='#b0aea8', wear_rough=0.2, edge=0.8, patch=0.5, scratch=0.6, dirt=0.6, seed=9902)
    M['wood'] = worn('lbs_wood', '#5e3a20', '#4a2d18', metal=0.0, rough=0.55, wear='#a87a50', wear_rough=0.45, edge=0.7, patch=0.4, scratch=0.5, dirt=0.5, seed=9903)
    M['rope'] = worn('lbs_rope', '#8a7048', '#6e5838', metal=0.0, rough=0.85, wear='#c8ad7e', wear_rough=0.8, edge=0.3, patch=0.4, scratch=0.2, dirt=0.4, seed=9904)
    M['brass'] = worn('lbs_brass', '#a88a46', '#94783c', metal=0.9, rough=0.32, wear='#e0c47a', wear_rough=0.2, edge=0.7, patch=0.4, scratch=0.4, dirt=0.5, seed=9905)
    M['fred'] = worn('lbs_fred', '#8e2a24', '#7a221e', metal=0.1, rough=0.6, wear='#9a8a80', wear_rough=0.5, edge=0.8, patch=0.5, scratch=0.5, dirt=0.4, seed=9906)
    M['fwht'] = worn('lbs_fwht', '#cfc6b4', '#bdb39f', metal=0.1, rough=0.6, wear='#8a7a6a', wear_rough=0.5, edge=0.8, patch=0.5, scratch=0.5, dirt=0.5, seed=9907)
    M['fblu'] = worn('lbs_fblu', '#2a3a5c', '#23314e', metal=0.1, rough=0.6, wear='#8a8a90', wear_rough=0.5, edge=0.7, patch=0.4, scratch=0.4, dirt=0.4, seed=9908)
    M['pad'] = worn('lbs_pad', '#5e3a24', '#4e301c', metal=0.0, rough=0.7, wear='#8a6448', wear_rough=0.6, edge=0.6, patch=0.3, scratch=0.3, dirt=0.5, seed=9909)
    M['mesh'] = worn('lbs_mesh', '#3a3630', '#2e2b26', metal=0.7, rough=0.5, wear='#8a8478', wear_rough=0.4, edge=0.6, patch=0.4, scratch=0.3, dirt=0.6, seed=9910)
    energy('heat', '#ff7a2a', 1.3)
    M['decal'] = M['brass']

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

GLOW, ARC, DEC = [], [], []
JHW, JT, JB = 60.0, 132, 318          # jacket half-width, top/bottom py
def jring(x_px, off, n=10):
    """closed loop hugging the octagonal jacket section at x (rope wraps)"""
    zc = (Z(JT) + Z(JB)) / 2; hz = (Z(JT) - Z(JB)) / 2 + off; hy = JHW + off
    pts = []
    for k in range(n + 1):
        a = 2 * pi * k / n; c, s = cos(a), sin(a)
        e = 2.0 / 3.2     # superellipse exponent ~6 -> octagon-ish
        y = hy * (abs(c) ** e) * (1 if c >= 0 else -1); z = zc + hz * (abs(s) ** e) * (1 if s >= 0 else -1)
        pts.append(Vector((X(x_px), y, z)))
    return pts

# ---------------- rusted octagonal jacket with plates, rivets, bore + ember
def build_jacket():
    st = [(X(30), Z(142), Z(306), 54, 28, 28), (X(40), Z(132), Z(318), JHW, 34, 34), (X(1008), Z(132), Z(318), JHW, 34, 34)]
    j = oloft('Jacket', st, crown=0.9, sh=0.6)
    cut(j, cyl('bore', (0, Z(225)), 34.0, X(140), X(20), 'X', 24))
    parts = [mat(bevel(j, 0.5, 1), M['rust'])]
    parts.append(mat(bevel(plathe('liner', [(X(40), 22.0), (X(40), 34.0), (X(140), 34.0), (X(140), 22.0)], 24, Z(225)), 0.4, 1), M['iron']))
    parts.append(mat(bevel(plathe('brl', [(X(26), 0), (X(26), 14.0), (X(32), 16.0), (X(140), 16.0), (X(140), 0)], 20, Z(225)), 0.4, 1), M['iron']))
    lp = cprism('lp', cp([(320, 300), (550, 300), (550, 350), (360, 356), (320, 335)], 4), 44.0, 6.0)
    parts.append(mat(bevel(lp, 0.4, 1), M['iron']))
    for sgn in (1, -1):
        for a, b in ((40, 200), (210, 330), (340, 540)):
            parts.append(kplate(rrect(a, 152, b, 292, 6), sgn, JHW, 2.2, M['iron'] if a == 210 else M['rust'], ch=1, bev=0.3))
        parts.append(kplate(rrect(860, 150, 1000, 300, 6), sgn, JHW, 2.2, M['iron'], ch=1, bev=0.3))
        for x in range(60, 1000, 70):
            for y in (180, 272): parts.append(kpin((x, y), sgn, JHW, 3.4, M['iron'], h=1.8))
        parts.append(kpin((440, 340), sgn, 44.0, 6.0, M['iron'], h=2.0))
    GLOW.append(mat(plathe('ember', [(X(138), 0), (X(138), 15.0), (X(136), 15.0), (X(136), 0)], 20, Z(225)), M['heat']))
    ARC.append(mat(plathe('hr', [(X(28), 16.5), (X(28), 21.0), (X(34), 21.0), (X(34), 16.5)], 24, Z(225)), M['heat']))
    return join('Jacket', parts)

# ---------------- painted flag panel (both sides)
def build_flag():
    parts = []
    for sgn in (1, -1):
        y0 = JHW + 2.0
        parts.append(kplate(rrect(548, 166, 950, 262, 4), sgn, JHW, 2.0, M['fwht'], ch=0.8, bev=0.2))
        for k in range(7):
            if k % 2 == 0:
                z0 = 168 + k * 13.5
                parts.append(flat([(552, z0), (946, z0), (946, z0 + 12.5), (552, z0 + 12.5)], sgn, y0, 0.6, M['fred']))
        xs = (552, 652) if sgn > 0 else (846, 946)
        parts.append(flat([(xs[0], 168), (xs[1], 168), (xs[1], 220), (xs[0], 220)], sgn, y0 + 0.6, 0.6, M['fblu']))
        for r in range(4):
            for c in range(5):
                x = xs[0] + 10 + c * 19 + (r % 2) * 9; z = 175 + r * 12
                parts.append(flat([(x, z), (x + 5, z), (x + 5, z + 5), (x, z + 5)], sgn, y0 + 1.2, 0.4, M['fwht']))
    return join('Flag', parts)

# ---------------- ropes: wrap bundles, X-ties over the flag, loose dangling ends
def build_rope():
    parts = []
    for xb, turns in ((95, 4), (135, 3), (205, 4), (245, 3), (420, 4), (460, 3), (520, 4), (965, 5)):
        for t in range(turns):
            parts.append(mat(tube_path('rp', jring(xb + t * 6, 5.0 + (t % 2) * 1.5), 3.6, M["rope"], 5), M["rope"]))
    for sgn in (1, -1):
        y = sgn * (JHW + 6.0)
        for a, b in (((555, 170), (945, 258)), ((555, 258), (945, 170)), ((95, 140), (250, 300)), ((250, 140), (95, 300)), ((420, 140), (525, 300))):
            pa, pb = P(*a), P(*b)
            parts.append(mat(tube_path('xt', [Vector((pa[0], y, pa[1])), Vector(((pa[0] + pb[0]) / 2, y * 1.04, (pa[1] + pb[1]) / 2)), Vector((pb[0], y, pb[1]))], 3.2, M['rope'], 6), M['rope']))
        for x, l in ((120, 50), (185, 30), (270, 34)):     # dangling frayed ends
            p0 = P(x, 318)
            parts.append(mat(tube_path('de', [Vector((p0[0], y * 0.9, p0[1])), Vector((p0[0] + 3, y * 0.9, p0[1] - l * 0.5)), Vector((p0[0] - 2, y * 0.88, p0[1] - l))], 2.6, M['rope'], 6), M['rope']))
    return join('Rope', parts)

# ---------------- wood handguard
def build_handguard():
    h = cprism('Handguard', cp([(545, 302), (1005, 302), (1005, 372), (560, 378), (545, 360)], 5), 42.0, 7.0)
    for sgn in (1, -1):
        for x0 in range(580, 980, 60): pocket(h, rrect(x0, 320, x0 + 40, 360, 6), 42.0, depth=3.0, sides=(sgn,), ch=1.0)
    return mat(bevel(h, 0.5, 1), M['wood'])

# ---------------- receiver: riveted box, belt window with cartridges, rail, side knob rods, brass plates
def build_receiver():
    r = cprism('Receiver', cp([(1005, 120), (1300, 120), (1305, 300), (1240, 322), (1005, 322)], 5), 50.0, 8.0)
    for sgn in (1, -1): pocket(r, rrect(1125, 158, 1295, 218, 6), 50.0, depth=26.0, sides=(sgn,), ch=1.5)
    parts = [mat(bevel(r, 0.5, 1), M['iron'])]
    rl = cprism('rail', cp([(1075, 102), (1300, 102), (1300, 122), (1075, 122)], 3), 20.0, 4.0)
    parts.append(mat(bevel(rl, 0.4, 1), M['rust']))
    rr = cprism('rr', cp([(1300, 120), (1450, 136), (1450, 300), (1305, 300)], 5), 42.0, 8.0)
    parts.append(mat(bevel(rr, 0.5, 1), M['rust']))
    for k in range(9):                                                   # cartridges in the belt window
        x = X(1140 + 17 * k)
        parts.append(mat(cyl('ammo', (x, Z(188)), 6.5, -34.0, 34.0, 'Y', 12), M['brass']))
    parts.append(mat(cyl('lnk', (X(1210), Z(206)), 3.0, -30.0, 30.0, 'Y', 8) if False else gbox('lnk', X(1135), X(1295), -30.0, 30.0, Z(212), Z(204)), M['iron']))
    for sgn in (1, -1):
        parts.append(kplate(rrect(1000, 205, 1072, 302, 4), sgn, 50.0, 2.6, M['brass'], ch=1, bev=0.3))
        parts.append(kplate(rrect(1084, 274, 1242, 300, 4), sgn, 50.0, 2.4, M['brass'], ch=0.8, bev=0.2))
        DEC.append(mat(textw('OLD GATLER', 92.0, 1163, Z(287), sgn, lambda x, z: 52.6), M['iron']))
        for x in range(1020, 1300, 40):
            for y in (132, 245): parts.append(kpin((x, y), sgn, 50.0, 3.6, M['rust'], h=1.8))
        for c in ((1036, 220), (1036, 288)): parts.append(kpin(c, sgn, 52.6, 3.0, M['iron'], h=1.2))
        rod = cyl('rod', (X(1160), Z(165)), 4.0, sgn * 50.0, sgn * 110.0, 'Y', 10) if sgn > 0 else cyl('rod', (X(1160), Z(165)), 4.0, -110.0, -50.0, 'Y', 10)
        parts.append(mat(rod, M['iron']))
        for k in range(5):
            yc = sgn * (62.0 + 11 * k)
            parts.append(mat(bevel(cyl('kb', (X(1160), Z(165)), 8.5, yc - 4.0, yc + 4.0, 'Y', 12), 0.8, 1), M['iron']))
    return join('Receiver', parts)
def build_sight():
    s = cprism('Sight', cp([(1198, 44), (1242, 44), (1242, 122), (1198, 122)], 3), 7.0, 2.0)
    through(s, rrect(1210, 56, 1230, 78, 6), ch=0.8)
    return mat(bevel(s, 0.3, 1), M['rust'])

# ---------------- stock, grip, guard, chains + dog tags
def build_stock():
    s = cprism('Stock', cp([(1440, 150), (1785, 148), (1785, 350), (1700, 340), (1500, 318), (1440, 302)], 6), 30.0, 8.0)
    parts = [mat(bevel(s, 0.5, 1), M['wood'])]
    bp = cprism('butt', cp([(1782, 142), (1832, 142), (1832, 368), (1782, 368)], 6), 34.0, 8.0)
    parts.append(mat(bevel(bp, 0.5, 1), M['pad']))
    for sgn in (1, -1):
        for x0, l in ((1595, 160), (1672, 150)):                       # hanging bead chains
            for k in range(14):
                parts.append(mat(cyl('bd', (X(x0 + 2 * (k % 2)), Z(158 + k * l / 14)), 2.6, *yy(sgn, 30.5, 33.5), 'Y', 8), M['iron']))
            parts.append(mat(bevel(gbox('tag', X(x0 - 14), X(x0 + 16), *yy(sgn, 33.0, 35.0), Z(212), Z(182)), 0.6, 1), M['iron']))
        kgroove(parts[0], [(1460, 300), (1770, 330)], sgn, 30.0, w=2.0, d=1.8)
    return join('Stock', parts)
def build_grip():
    g = cprism('Grip', cp([(1300, 330), (1388, 330), (1432, 466), (1418, 500), (1362, 500), (1322, 400), (1300, 380)], 4), 15.0, 4.0)
    parts = [mat(bevel(g, 0.4, 1), M['wood'])]
    for sgn in (1, -1):
        for k in range(5): kgroove(parts[0], [(1340 + 6 * k, 380 + 18 * k), (1385 + 6 * k, 376 + 18 * k)], sgn, 15.0, w=1.8, d=1.8)
    return join('Grip', parts)
def build_guard():
    g = cprism('Guard', cp([(1232, 318), (1305, 318), (1305, 390), (1250, 390), (1232, 362)], 2), 7.0, 2.0)
    through(g, rrect(1246, 330, 1293, 380, 10), ch=0.8)
    return mat(bevel(g, 0.3, 1), M['iron'])
TRG = [(1262, 330), (1274, 330), (1282, 352), (1278, 372), (1266, 378), (1264, 368), (1270, 354)]

# ---------------- twin ammo boxes (brass top band + mesh lower)
def build_mag():
    parts = []
    for yc in (40.0, -40.0):
        b = cprism('box', cp([(1040, 322), (1226, 322), (1226, 508), (1040, 508)], 6), 37.0, 6.0, yc=yc)
        bx = mat(bevel(b, 0.5, 1), M['mesh']); parts.append(bx)
        sgn = 1 if yc > 0 else -1; yo = yc + sgn * 37.0
        bnd = cprism('band', cp([(1036, 348), (1230, 348), (1230, 392), (1036, 392)], 3), 38.5, 3.0, yc=yc)
        parts.append(mat(bevel(bnd, 0.3, 1), M['brass']))
        for k in range(6): parts.append(kpin((1062 + 30 * k, 370), sgn, abs(yo) + 1.5, 9.0, M['brass'], h=2.2))
        for y in range(404, 500, 9): kgroove(bx, [(1050, y), (1216, y)], sgn, abs(yo), w=2.2, d=1.8)
        for x0 in (1095, 1170):                                          # leather straps
            parts.append(mat(bevel(gbox('st', X(x0), X(x0 + 18), *yy(sgn, abs(yo) - 0.5, abs(yo) + 2.0), Z(510), Z(322)), 0.4, 1), M['pad']))
    return join('Mag', parts)

def build_all():
    materials()
    O = {}
    O['Jacket'] = build_jacket(); O['Flag'] = build_flag(); O['Rope'] = build_rope(); log('jacket')
    O['Handguard'] = build_handguard(); O['Receiver'] = build_receiver(); O['Sight'] = build_sight()
    O['Stock'] = build_stock(); O['Grip'] = build_grip(); O['Guard'] = build_guard(); O['Mag'] = build_mag()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 1.0), 0.3, 1), M['iron'])
    O['Decals'] = join('Decals', DEC)
    O['GlowEmber'] = join('GlowEmber', GLOW)
    O['GlowArcHeat'] = join('GlowArcHeat', ARC)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'LilBessie', par, {'Trigger': P3(1268, 334), 'Mag': P3(1133, 322)})

run(build_all, 'lbs')
