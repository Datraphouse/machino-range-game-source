# ELECTROSTATIC - Mythic arc railgun ('Electromagneta, exotic arc system'): twin magnetic rails w/ brass tips + copper mesh + gold deco collars, glass arc chamber with a spinning emitter and cyan lightning, orange core eye, copper coils + brass emitter columns, skeletal stock with exposed wiring. Ref: Electrostatic.jpg (3/4 view, perspective ignored), 0.8 mm/px, bore V 330.
import os, math, random
from mathutils import Vector
GID, ASSETS, GLB = 'ems', 'assets_leg_ems', 'ems.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 30, 330, 0.8
C0 = (-0.52, 0, 0.0)
def rel(dx, dy, dz): return (C0[0] + dx * 1.22, C0[1] + dy * 1.22, C0[2] + dz * 1.22)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Receiver', 'Rails', 'Coils', 'PulseCore', 'SpinEmitter'], 'lower': ['Lower', 'Chamber', 'Trigger', 'Mag'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(3):').replace('t = k / 8', 't = k / 3'))
BZ = 330

def materials():
    base_materials()
    M['gm'] = wornH('ems_gm', '#6e7076', '#5a5c62', metal=0.95, rough=0.3, wear='#8a8c94', edge=0.8, scratch=0.7, dirt=0.5, seed=18101)
    M['sil'] = wornH('ems_sil', '#8a8c90', '#6e7074', metal=1.0, rough=0.3, wear='#d8d8de', edge=0.7, scratch=0.6, dirt=0.75, seed=18102)
    M['blk'] = wornH('ems_blk', '#111114', '#0b0b0d', metal=0.6, rough=0.42, wear='#4a4c54', edge=0.7, scratch=0.5, dirt=0.4, seed=18103)
    M['gold'] = wornH('ems_gold', '#b8944a', '#8a6c30', metal=1.0, rough=0.28, wear='#e8d4a0', edge=0.6, dirt=0.4, seed=18104)
    M['brz'] = wornH('ems_brz', '#3c3d41', '#303135', metal=1.0, rough=0.32, wear='#b8b0a0', edge=0.8, dirt=0.6, seed=18105)
    M['rub'] = wornH('ems_rub', '#18181b', '#121214', metal=0.0, rough=0.7, wear='#404248', edge=0.6, dirt=0.4, seed=18106)
    M['tube'] = wornH('ems_tube', '#3a1a70', '#2a1050', metal=0.2, rough=0.12, wear='#7a50c0', edge=0.3, dirt=0.1, seed=18107)
    energy('void', '#8ef4ff', 6.0)
    energy('core', '#ff7a18', 7.0)
    energy('lens', '#0c4a52', 0.8)
    M['cu'] = wornH('ems_cu', '#b06a3e', '#8a4f2c', metal=1.0, rough=0.28, wear='#f0b080', edge=0.6, dirt=0.4, seed=19108)
    M['mesh'] = wornH('ems_mesh', '#6a3424', '#4a2418', metal=0.8, rough=0.45, wear='#a06040', edge=0.3, dirt=0.5, seed=19109)
    M['glass'] = simple('ems_glass', '#c8e8f0', rough=0.02, transmission=1.0)
    energy('green', '#40ff60', 4.0)
    energy('led', '#ffa020', 5.0)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m in (M['void'], M['core'], M['led'], M['green']) else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.8, ch=0.7): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, y, m, r=0.7, n=4): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=2.0, m=None): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a, b), 'Y', 10), 0.3, 1), m or M['sil'])
def ring(x0, x1, r, m, z=BZ, seg=32, lip=1.0, r0=0.0):
    return mat(bevel(plathe('rg', [(X(x0), r0), (X(x0), r - lip), (X(x0) - lip, r), (X(x1) + lip, r), (X(x1), r - lip), (X(x1), r0)], seg, Z(z)), 0.3, 1), m)
def pill(x0, x1, y, h, sgn, d, m=None):
    return mat(gbox('GlowPill', X(x1), X(x0), sgn * d, sgn * (d + 1.2), Z(y + h), Z(y - h)), m or M['void'])

def scroll(x0, x1, ymid, amp, y, seed, r=0.5, m=None, n=3, curls=True):
    """engraved acanthus scroll: wavy stem + spiral curls (own design)"""
    R = random.Random(seed); out = []; pts = []
    for i in range(11):
        x = x0 + (x1 - x0) * i / 10; pts.append((x, ymid + amp * math.sin(i * 1.4 + seed)))
    out.append(wire(pts, y, m or M['sil'], r, n))
    for i in (range(1, 10, 2) if curls else ()):
        x, py = pts[i]; s = R.choice((-1, 1)); c = []
        for k in range(6):
            a = k / 5 * 4.4; rr = 6 * (1 - k / 7); c.append((x + rr * math.cos(a), py + s * rr * math.sin(a)))
        out.append(wire(c, y, m or M['sil'], r * 0.75, n))
    return out

def text_plate(txt, ux, vy, size_px, sgn, d, m, ext=0.25):
    cu = bpy.data.curves.new('tx', 'FONT'); cu.body = txt; cu.size = size_px * MMPX; cu.extrude = ext; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    ob = bpy.data.objects.new('tx', cu); bpy.context.scene.collection.objects.link(ob)
    ob.rotation_euler = (math.pi / 2, 0, math.pi if sgn > 0 else 0); ob.location = (X(ux), sgn * d, Z(vy))
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); me.transform(ob.matrix_world)
    bpy.data.objects.remove(ob); bpy.data.curves.remove(cu)
    o = bpy.data.objects.new('tx', me); bpy.context.scene.collection.objects.link(o)
    return mat(o, m)

def EYE(cx, cy, a, b, n=10):
    return [(cx - a + 2 * a * k / n, cy - b * math.sin(math.pi * k / n) ** 0.8) for k in range(n + 1)] + [(cx + a - 2 * a * k / n, cy + b * math.sin(math.pi * k / n) ** 0.8) for k in range(1, n)]

def engrave(x0, y0, x1, y1, sgn, d, seed, rows=None, r=0.38, m=None, border=True):
    """dense engraved fill: stacked scroll rows with curls between two border lines (own pattern)"""
    out = []; rows = rows or max(1, int((y1 - y0) / 16))
    for k in range(rows):
        yc = y0 + (y1 - y0) * (k + 0.5) / rows
        out += scroll(x0 + 3, x1 - 3, yc, min(4.0, (y1 - y0) / rows * 0.3), sgn * d, seed + k * 7, r, m, 3, True)
    if border: out.append(wire([(x0, y0), (x1, y0)], sgn * d, m or M['sil'], r * 1.1, 3)); out.append(wire([(x0, y1), (x1, y1)], sgn * d, m or M['sil'], r * 1.1, 3))
    return out

def frame(pts, inner, sgn, d, m, t=1.0):
    fr = cprism('fr', cp(pts, 2), t, 0.3, sgn * d); cut(fr, cprism('fh', cp(inner, 2), t + 2.0, 0.3, sgn * d))
    return mat(bevel(fr, 0.15, 1), m)

def fox(cx, cy, s, sgn, d):
    """stylised fox mask emblem (own design): faceted head plate + ear points + eye slits"""
    out = []
    head = [(cx - 22 * s, cy - 22 * s), (cx - 12 * s, cy - 8 * s), (cx, cy - 12 * s), (cx + 12 * s, cy - 8 * s), (cx + 22 * s, cy - 22 * s),
            (cx + 18 * s, cy + 4 * s), (cx, cy + 22 * s), (cx - 18 * s, cy + 4 * s)]
    out.append(mat(bevel(cprism('fx', cp(head, 1), 2.6, 1.6, sgn * d), 0.2, 1), M['sil']))
    for e in (-1, 1):
        out.append(mat(bevel(cprism('fe', cp([(cx + e * 4 * s, cy), (cx + e * 12 * s, cy - 3 * s), (cx + e * 10 * s, cy + 2 * s)], 0.5), 1.0, 0.3, sgn * (d + 2.4)), 0.1, 1), M['blk']))
    out.append(mat(bevel(cprism('fn', cp([(cx - 3 * s, cy + 14 * s), (cx + 3 * s, cy + 14 * s), (cx, cy + 20 * s)], 0.5), 1.0, 0.3, sgn * (d + 2.4)), 0.1, 1), M['blk']))
    return out



def text_plate(txt, ux, vy, size_px, sgn, d, m, ext=0.25):
    cu = bpy.data.curves.new('tx', 'FONT'); cu.body = txt; cu.size = size_px * MMPX; cu.extrude = ext; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    ob = bpy.data.objects.new('tx', cu); bpy.context.scene.collection.objects.link(ob)
    ob.rotation_euler = (math.pi / 2, 0, math.pi if sgn > 0 else 0); ob.location = (X(ux), sgn * d, Z(vy))
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); me.transform(ob.matrix_world)
    bpy.data.objects.remove(ob); bpy.data.curves.remove(cu)
    o = bpy.data.objects.new('tx', me); bpy.context.scene.collection.objects.link(o)
    return mat(o, m)

def vcyl(n, x, y, r, z0, z1, m, seg=16):
    """vertical (Z-axis) cylinder at image px x, Y offset y (mm), image py z0 (top) .. z1"""
    o = cyl(n, (X(x), y), r, Z(z1), Z(z0), 'Z', seg); return mat(bevel(o, 0.3, 1), m)

def deco_frame(x0, y0, x1, y1, sgn, d):
    """gold art-deco corner frame around a mesh panel (own design)"""
    o = [frame(rrect(x0, y0, x1, y1, 4), rrect(x0 + 5, y0 + 5, x1 - 5, y1 - 5, 3), sgn, d, M['gold'], 1.2)]
    for (cx, s) in ((x0 + 6, 1), (x1 - 6, -1)):
        o.append(mat(bevel(cprism('dc', cp([(cx, y0 + 5), (cx + s * 30, y0 + 5), (cx, y1 - 5)], 0.5), 1.2, 0.4, sgn * d), 0.1, 1), M['gold']))
    return o

# ------------------------------------------------------------------ twin magnetic rails with brass tips, copper mesh, gold collars
def build_rails():
    p = []
    for (x0, x1, t, b, tip, tx0) in ((95, 690, 168, 255, 'top', 30), (115, 570, 422, 530, 'bot', 45)):
        r = oloft('Rails', ostep(x0, x0 + 20, t + 4, b - 4, 20.0, 8, 8, 24.0, t, b) + ostep(x0 + 20, x1, t, b, 24.0, 9, 9, 24.0, t, b), crown=0.7, sh=0.5)
        pocket(r, rrect(x0 + 50, t + 22, x1 - 50, b - 22, 6), 24.0, depth=3.0, sides=(1, -1), ch=0.6)
        p.append(mat(r, M['gm']))
        m = (t + b) / 2
        nose = [(tx0, m - 18), (tx0 + 25, m - 30), (x0 + 2, m - 34), (x0 + 2, m + 34), (tx0 + 25, m + 30), (tx0, m + 18)]
        p.append(mat(bevel(cprism('tip', cp(nose, 4), 19.0, 7.0), 0.5, 1), M['gold']))
        for sgn in (1, -1):
            p.append(PL([(x0 + 52, t + 24), (x1 - 52, t + 24), (x1 - 52, b - 24), (x0 + 52, b - 24)], sgn, 22.0, M['mesh'], 1.6, 0.4))
            for k in range(int((x1 - x0 - 110) / 14)):
                p.append(wire([(x0 + 58 + k * 14, t + 25), (x0 + 58 + k * 14 + 18, b - 25)], sgn * 23.8, M['cu'], 0.35, 3))
            p += deco_frame(x0 + 44, t + 16, x1 - 44, b - 16, sgn, 23.6)
            for x in (x0 + 24, x1 - 24): p.append(scr(x, m, sgn, 22.0, 25.4, 2.6, M['gold']))
        if tip == 'bot':
            for k in range(28): p.append(mat(bevel(cprism('tth', cp(rrect(140 + k * 15, 412, 150 + k * 15, 424, 2), 1), 16.0, 1.5), 0.2, 1), M['gm']))
    # gold collars clamping the rails to the receiver
    for (x0, x1, t, b) in ((680, 745, 158, 300), (560, 632, 368, 492)):
        c = oloft('col', ostep(x0, x1, t, b, 28.0, 8, 8, 28.0, t, b), crown=0.7, sh=0.5)
        p.append(mat(c, M['gold']))
        for sgn in (1, -1):
            for k in range(3): p.append(wire([(x0 + 14 + k * 8, t + 10), (x0 + 14 + k * 8, b - 40), (x0 + 40, b - 14)], sgn * 28.6, M['brz'], 0.6, 3))
            p.append(frame(rrect(x0 + 6, t + 6, x1 - 6, b - 6, 4), rrect(x0 + 10, t + 10, x1 - 10, b - 10, 3), sgn, 28.2, M['brz'], 0.8))
    return J('Rails', p)

# ------------------------------------------------------------------ glass arc chamber + arcs
def build_chamber():
    p = []
    R0 = 52.0
    prof = [(X(84) - 0.0, 0)] + [(X(84 + 60 * (1 - math.cos(a))), R0 * math.sin(a)) for a in [k / 8 * math.pi / 2 for k in range(1, 9)]] + [(X(700), R0), (X(700), 0)]
    g = plathe('Chamber', prof, 32, Z(BZ))
    cut(g, plathe('gi', [(X(150), 0), (X(150), R0 - 2.5), (X(705), R0 - 2.5), (X(705), 0)], 32, Z(BZ)))
    p.append(mat(g, M['glass']))
    p.append(mat(bevel(plathe('cr', [(X(560), 0), (X(560), R0 + 2.5), (X(700), R0 + 2.5), (X(700), 0)], 32, Z(BZ)), 0.4, 1), M['gm']))
    p.append(ring(553, 566, R0 + 4.0, M['gold'], lip=1.0))
    # lightning: arcs from the emitter tip to the glass front, in several planes
    for k, y in enumerate((-20.0, 0.0, 18.0)):
        GP.extend(arcs(X(150), X(310), Z(BZ) - 26, Z(BZ) + 26, y, M['void'], n=2, seed=7 + k))
        GP.extend(arcs(X(420), X(540), Z(BZ) - 40, Z(BZ) + 40, y, M['void'], n=1, seed=21 + k))
    return J('Chamber', p)

def build_emitter():
    p = []
    pr = [(X(300), 0), (X(300), 8.0), (X(318), 10.0), (X(330), 14.0), (X(560), 14.0), (X(560), 0)]
    p.append(mat(bevel(plathe('SpinEmitter', pr, 24, Z(BZ)), 0.3, 1), M['sil']))
    for k in range(8): p.append(ring(400 + k * 14, 408 + k * 14, 20.0, M['cu'] if k % 2 else M['gm'], lip=0.8))
    for x in (340, 372): p.append(ring(x, x + 12, 18.0, M['gm'], lip=0.8))
    p.append(ring(520, 548, 24.0, M['brz'], lip=1.5))
    return join('SpinEmitter', p)

# ------------------------------------------------------------------ receiver: lower plate w/ text + circuitry, upper block, core eye
def build_receiver():
    p = []
    st = ostep(570, 600, 310, 410, 28.0, 10, 8, 33.0, 300, 412) + ostep(600, 1000, 300, 412, 33.0, 10, 8, 33.0, 268, 410) + ostep(1000, 1060, 268, 410, 33.0, 10, 8, 28.0, 272, 380)
    r = oloft('Receiver', st, crown=0.7, sh=0.5)
    p.append(mat(r, M['gm']))
    up = oloft('ub', ostep(690, 710, 150, 300, 26.0, 8, 6, 30.0, 146, 300) + ostep(710, 820, 146, 300, 30.0, 10, 6, 30.0, 146, 300), crown=0.7, sh=0.5)
    p.append(mat(up, M['gm']))
    p.append(mat(oloft('dk', ostep(820, 1020, 252, 272, 26.0, 4, 2, 26.0, 252, 272), crown=0.55), M['brz']))
    for sgn in (1, -1):
        p.append(text_plate('ELECTROMAGNETA', 668, 318, 15, sgn, 33.2, M['sil'], 0.5))
        p.append(text_plate('EXOTIC ARC SYSTEM', 660, 338, 8, sgn, 33.2, M['sil'], 0.4))
        p.append(PL([(586, 304), (748, 304), (748, 307), (586, 307)], sgn, 33.2, M['sil'], 0.6, 0.2))
        # circuit traces (own pattern) on the rear side plate
        R = random.Random(5 + (sgn > 0))
        for k in range(9):
            y = 290 + k * 10; x = 860 + R.randint(0, 20); pts = [(x, y)]
            for j in range(4): x += R.randint(14, 28); y += R.choice((0, 0, 6, -6)); pts.append((x, min(392, max(282, y))))
            p.append(wire(pts, sgn * 33.4, M['sil'], 0.45, 3))
            p.append(mat(bevel(cyl('pd', P(*pts[-1]), 1.8, *yy(sgn, 32.6, 34.0), 'Y', 8), 0.1, 1), M['sil']))
        p.append(PL(rrect(860, 312, 940, 326, 3), sgn, 33.0, M['blk'], 1.0, 0.3))
        p.append(PL(rrect(944, 310, 960, 330, 3), sgn, 33.0, M['blk'], 1.0, 0.3))
        # core eye bezel (core itself is PulseCore)
        p.append(mat(bevel(cyl('ez', P(800, 335), 44.0, *yy(sgn, 30.0, 36.0), 'Y', 32), 0.8, 1), M['brz']))
        e = cyl('ez2', P(800, 335), 34.0, *yy(sgn, 35.0, 38.0), 'Y', 32); cut(e, cyl('eh', P(800, 335), 24.0, *yy(sgn, 33.0, 40.0), 'Y', 28))
        p.append(mat(bevel(e, 0.5, 1), M['gm']))
        for k in range(8):
            a = k / 8 * 2 * math.pi; p.append(scr(800 + 40 * math.cos(a), 335 + 40 * math.sin(a), sgn, 34.0, 37.0, 1.6, M['sil']))
        for (x, y) in ((600, 395), (640, 395), (720, 395)): p.append(scr(x, y, sgn, 31.0, 34.6, 2.4, M['sil']))
        p.append(mat(bevel(cprism('uw', cp(rrect(740, 170, 790, 210, 4), 1.5), 1.2, 0.4, sgn * 29.6), 0.15, 1), M['blk']))
    p.append(mat(bevel(cprism('tb', cp(rrect(716, 138, 806, 148, 3), 2), 22.0, 3.0), 0.3, 1), M['brz']))
    return J('Receiver', p)

def build_core():
    p = []
    for sgn in (1, -1):
        p.append(mat(bevel(cyl('cc', P(800, 335), 24.0, *yy(sgn, 30.0, 35.5), 'Y', 28), 0.5, 1), M['core']))
        p.append(mat(bevel(cyl('cc2', P(800, 335), 10.0, *yy(sgn, 35.0, 36.6), 'Y', 20), 0.3, 1), M['led']))
    return join('PulseCore', p)

# ------------------------------------------------------------------ copper coils + brass emitter columns on top
def build_coils():
    p = []
    for (a, b) in ((828, 888), (894, 954), (960, 1016)):
        p.append(mat(bevel(cprism('cb', cp(rrect(a, 236, b, 254, 3), 2), 24.0, 3.0), 0.3, 1), M['gm']))
        for k in range(int((b - a - 8) / 4)):
            p.append(mat(plathe('cw', [(X(a + 4 + k * 4), 0), (X(a + 4 + k * 4), 13.0), (X(a + 7 + k * 4), 13.0), (X(a + 7 + k * 4), 0)], 12, Z(222)), M['cu']))
        for sgn in (1, -1): p.append(mat(bevel(cyl('cn', P(a + 8, 214), 4.0, *yy(sgn, 0.0, 10.0), 'Y', 10), 0.3, 1), M['cu']))
    for x in (852, 912):
        p.append(vcyl('em', x, 0.0, 15.0, 188, 236, M['gold']))
        for k in range(6): p.append(vcyl('er', x, 0.0, 17.0 if k % 2 else 16.0, 190 + k * 7, 194 + k * 7, M['cu'] if k % 2 else M['gold']))
        p.append(vcyl('et', x, 0.0, 19.0, 176, 190, M['gold']))
        p.append(vcyl('et2', x, 0.0, 12.0, 170, 178, M['brz']))
    # copper cable from the coils back into the stock
    for dy in (6.0, -6.0):
        p.append(mat(tube_path('cab', [Vector((X(x), dy, Z(y))) for x, y in ((1016, 230), (1060, 214), (1120, 200), (1200, 205), (1240, 230))], 3.0, M['cu'], 8), M['cu']))
    return J('Coils', p)

# ------------------------------------------------------------------ magwell, grip with exposed wiring, trigger
def build_lower():
    p = []
    p.append(mat(oloft('Lower', ostep(800, 820, 405, 440, 24.0, 6, 6, 28.0, 405, 444) + ostep(820, 955, 405, 444, 28.0, 6, 6, 26.0, 405, 440), crown=0.7, sh=0.5), M['gm']))
    for sgn in (1, -1): p.append(scr(850, 425, sgn, 26.0, 30.0, 3.0, M['sil']))
    G = [(990, 360), (1060, 356), (1090, 400), (1120, 470), (1132, 512), (1118, 528), (1076, 528), (1058, 490), (1036, 440), (1008, 410)]
    gp = cprism('gp', cp(G, 12), 20.0, 7.0)
    through(gp, [(1050, 400), (1074, 396), (1104, 470), (1110, 500), (1088, 502), (1070, 460)], ch=0.8, hw=30)
    p.append(mat(bevel(gp, 0.6, 1), M['gm']))
    for k in range(5):        # exposed copper wiring inside the grip window
        dy = -8.0 + k * 4.0
        p.append(mat(tube_path('gw', [Vector((X(x), dy, Z(y))) for x, y in ((1062, 392), (1080, 430), (1092, 470), (1098, 506))], 1.6, M['cu'], 6), M['cu']))
    tg = cprism('tg', cp([(960, 404), (990, 404), (1000, 440), (990, 470), (960, 470)], 3), 8.0, 2.0)
    through(tg, [(966, 414), (988, 414), (992, 440), (984, 460), (966, 460)], ch=0.4, hw=20)
    p.append(mat(bevel(tg, 0.3, 1), M['gm']))
    return J('Lower', p)

TRG = [(972, 408), (982, 408), (986, 430), (980, 450), (974, 440), (976, 424)]

def build_mag():
    p = []
    m = cprism('Mag', cp([(818, 440), (944, 440), (942, 600), (930, 614), (822, 614)], 6), 18.0, 4.0)
    p.append(mat(bevel(m, 0.4, 1), M['gm']))
    for sgn in (1, -1):
        p.append(PL([(838, 460), (900, 460), (930, 500), (930, 590), (838, 590)], sgn, 18.0, M['brz'], 1.0, 0.4))
        p.append(wire([(846, 472), (896, 472), (920, 504), (920, 580)], sgn * 19.2, M['sil'], 0.5, 3))
        for k in range(6): p.append(PL(rrect(848, 500 + k * 12, 890, 504 + k * 12, 1.5), sgn, 18.6, M['blk'], 0.6, 0.2))
        GP.append(mat(gbox('led', X(868), X(862), sgn * 18.2, sgn * 19.6, Z(612), Z(586)), M['green']))
    return J('Mag', p)

# ------------------------------------------------------------------ skeletal stock with wiring + gold emblem + strut rod
def build_stock():
    p = []
    sb = cprism('Stock', cp([(1000, 196), (1250, 184), (1320, 182), (1334, 200), (1334, 380), (1300, 398), (1250, 398), (1244, 300), (1210, 270), (1000, 272)], 8), 26.0, 6.0)
    through(sb, rrect(1050, 206, 1220, 252, 8), ch=0.8, hw=40)
    through(sb, [(1262, 260), (1312, 250), (1312, 370), (1266, 376)], ch=0.8, hw=40)
    p.append(mat(bevel(sb, 0.5, 1), M['gm']))
    for k in range(4):        # wiring loom through the stock windows
        dy = -10.0 + k * 6.6
        p.append(mat(tube_path('sw', [Vector((X(x), dy, Z(y))) for x, y in ((1050, 240), (1120, 226), (1200, 232), (1250, 262), (1288, 300), (1290, 360))], 2.0, M['cu'], 6), M['cu']))
    for sgn in (1, -1):
        em = [(1270, 214), (1300, 200), (1318, 214), (1318, 256), (1294, 278), (1270, 256)]
        p.append(mat(bevel(cprism('em', cp(em, 2), 2.0, 0.6, sgn * 26.0), 0.2, 1), M['gold']))
        p.append(mat(bevel(cyl('ed', P(1294, 236), 9.0, *yy(sgn, 27.0, 29.6), 'Y', 20), 0.3, 1), M['sil']))
        p.append(mat(bevel(cyl('ed2', P(1294, 236), 3.0, *yy(sgn, 29.0, 30.4), 'Y', 12), 0.2, 1), M['led']))
        p.append(PL(rrect(1020, 258, 1200, 266, 3), sgn, 26.0, M['brz'], 0.8, 0.3))
        p.append(mat(bevel(cyl('sk', P(1240, 296), 5.0, *yy(sgn, 24.0, 30.0), 'Y', 14), 0.3, 1), M['blk']))
    p.append(mat(bevel(cprism('bf', cp([(1250, 396), (1310, 396), (1316, 412), (1246, 412)], 3), 22.0, 3.0), 0.3, 1), M['rub']))
    p.append(mat(bevel(cprism('bpad', cp([(1326, 190), (1346, 196), (1346, 384), (1326, 392)], 3), 22.0, 3.0), 0.3, 1), M['rub']))
    # strut rod from grip heel to stock foot
    a, b = Vector((X(1110), 0, Z(500))), Vector((X(1262), 0, Z(388)))
    p.append(mat(tube_path('rod', [a, a.lerp(b, 0.5), b], 4.0, M['sil'], 10), M['sil']))
    for q in (a, b): p.append(mat(bevel(cyl('rj', (q.x, q.z), 7.0, -10.0, 10.0, 'Y', 14), 0.3, 1), M['blk']))
    return J('Stock', p)

def build_all():
    materials()
    O = {}
    O['Rails'] = build_rails(); O['Chamber'] = build_chamber(); O['SpinEmitter'] = build_emitter(); O['Receiver'] = build_receiver()
    O['PulseCore'] = build_core(); O['Coils'] = build_coils(); O['Lower'] = build_lower(); O['Mag'] = build_mag(); O['Stock'] = build_stock()
    O['GlowStrips'] = join('GlowStrips', GP)
    if GL: O['GlowLens'] = join('GlowLens', GL)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gm'])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(978, 410), 'Mag': P3(880, 440), 'PulseCore': P3(800, 335), 'SpinEmitter': P3(430, 330)})

run(build_all, 'ems')
