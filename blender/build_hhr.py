# HEADHUNTER - Mythic bolt-action marksman rifle: green carbon + silver engraved receiver + gold piping, amber coil window, cord-wrapped carbon comb, own compass-star emblem (ref's logo/bird replaced). Ref: 'Headhunter Ref.jpg' middle side view, refs/myth/hhr_gA/gB (x1.4 grid), 0.68 mm/px, bore V 170.
import os, math, random
from mathutils import Vector
GID, ASSETS, GLB = 'hhr', 'assets_leg_hhr', 'hhr.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 170, 0.68
C0 = (-0.55, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx * 1.3, C0[1] + dy * 1.3, C0[2] + dz * 1.3)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Receiver', 'Shroud', 'Optic', 'SpinCoil', 'RecoilBolt'], 'lower': ['Lower', 'Fore', 'Trigger', 'Mag', 'Barrel'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(3):').replace('t = k / 8', 't = k / 3'))
BZ = 170

def carbon_weave(m, light='#2a2f3a', scale=420.0):
    nt = m.node_tree; bs = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    tc = nt.nodes.new('ShaderNodeTexCoord'); ck = nt.nodes.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = scale
    nt.links.new(tc.outputs['Object'], ck.inputs['Vector'])
    ck.inputs['Color1'].default_value = (0, 0, 0, 1); ck.inputs['Color2'].default_value = (1, 1, 1, 1)
    src = bs.inputs['Base Color'].links[0].from_socket if bs.inputs['Base Color'].links else None
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MIX'; nt.links.new(ck.outputs['Fac'], mx.inputs[0])
    if src: nt.links.new(src, mx.inputs[6])
    else: mx.inputs[6].default_value = bs.inputs['Base Color'].default_value
    h = light.lstrip('#'); c = [((int(h[i:i + 2], 16) / 255) ** 2.2) for i in (0, 2, 4)]
    mx.inputs[7].default_value = (*c, 1); nt.links.new(mx.outputs[2], bs.inputs['Base Color'])
    return m

def materials():
    base_materials()
    M['gm'] = wornH('hhr_gm', '#3a3c40', '#2c2e32', metal=0.9, rough=0.34, wear='#8a8c94', edge=0.8, scratch=0.7, dirt=0.5, seed=18101)
    M['sil'] = wornH('hhr_sil', '#8c8e92', '#727478', metal=1.0, rough=0.3, wear='#d8d8de', edge=0.7, scratch=0.6, dirt=0.75, seed=18102)
    M['blk'] = wornH('hhr_blk', '#111114', '#0b0b0d', metal=0.6, rough=0.42, wear='#4a4c54', edge=0.7, scratch=0.5, dirt=0.4, seed=18103)
    M['gold'] = wornH('hhr_gold', '#a8884a', '#806630', metal=1.0, rough=0.28, wear='#e8d4a0', edge=0.6, dirt=0.4, seed=18104)
    M['brz'] = wornH('hhr_brz', '#56565c', '#424248', metal=1.0, rough=0.32, wear='#b8b0a0', edge=0.8, dirt=0.6, seed=18105)
    M['rub'] = wornH('hhr_rub', '#18181b', '#121214', metal=0.0, rough=0.7, wear='#404248', edge=0.6, dirt=0.4, seed=18106)
    M['cf'] = carbon_weave(wornH('hhr_cf', '#041611', '#08221a', metal=0.4, rough=0.28, wear='#2a5a4a', edge=0.5, scratch=0.4, dirt=0.3, seed=18107), '#0c2e25', 520.0)
    M['cord'] = wornH('hhr_cord', '#0e3428', '#0a281e', metal=0.0, rough=0.75, wear='#3a8a6a', edge=0.4, dirt=0.4, seed=18108)
    energy('void', '#ffb040', 4.0)
    energy('core', '#ffc060', 6.0)
    energy('lens', '#60ffb0', 1.5)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m in (M['void'], M['core']) else keep).append(o)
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

def star(cx, cy, s, sgn, d, m=None):
    """own emblem: 8-point compass star inside a ring (replaces the ref's logo/bird)"""
    pts = []
    for k in range(16):
        a = k / 16 * 2 * math.pi - math.pi / 2; r = (18 if k % 4 == 0 else 7 if k % 2 == 0 else 5) * s
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    o = [mat(bevel(cprism('st', cp(pts, 0.3), 1.0, 0.4, sgn * d), 0.1, 1), m or M['gold'])]
    o.append(wire([(cx + 14 * s * math.cos(k / 20 * 2 * math.pi), cy + 14 * s * math.sin(k / 20 * 2 * math.pi)) for k in range(21)], sgn * (d + 0.4), m or M['gold'], 0.5, 3))
    return o

def deco_lines(x0, y0, x1, y1, sgn, d, seed):
    """gold circuit/deco linework on the green carbon panel (own pattern)"""
    R = random.Random(seed); o = [frame(rrect(x0, y0, x1, y1, 10), rrect(x0 + 5, y0 + 5, x1 - 5, y1 - 5, 8), sgn, d, M['gold'], 0.9)]
    for k in range(5):
        y = y0 + 16 + k * (y1 - y0 - 32) / 4; x = x0 + 12 + R.randint(0, 30)
        o.append(wire([(x, y), (x + R.randint(40, 90), y), (x + R.randint(100, 140), y + R.choice((-12, 12)))], sgn * (d + 0.5), M['gold'], 0.45, 3))
    o.append(wire([(x0 + 10, y1 - 10), (x0 + 90, y0 + 12)], sgn * (d + 0.5), M['gold'], 0.45, 3))
    o.append(wire([(x0 + 30, y1 - 10), (x0 + 110, y0 + 12)], sgn * (d + 0.5), M['gold'], 0.45, 3))
    return o

# ------------------------------------------------------------------ barrel, under-tube, handguard rail
def build_barrel():
    p = []
    b = plathe('Barrel', [(X(0), 0), (X(0), 30.0), (X(4), 33.0), (X(22), 33.0), (X(26), 26.0), (X(330), 26.0), (X(330), 0)], 32, Z(BZ))
    cut(b, plathe('bo', [(X(-4), 0), (X(-4), 9.0), (X(60), 9.0), (X(60), 0)], 16, Z(BZ)))
    p.append(mat(bevel(b, 0.4, 1), M['gm']))
    for k in range(6):                                  # muzzle ports
        a = k / 6 * 2 * math.pi
        cut(p[-1], cyl('mp', (X(12) , 0), 2.0, -40, 40, 'Y', 8)) if False else None
    for x in (95, 112): p.append(ring(x, x + 12, 30.0, M['blk'], lip=0.8))
    p.append(mat(bevel(plathe('ut', [(X(15), 0), (X(15), 20.0), (X(20), 22.0), (X(640), 22.0), (X(640), 0)], 28, Z(236)), 0.4, 1), M['sil']))
    for x in (40, 300): p.append(ring(x, x + 10, 23.0, M['blk'], z=236, lip=0.6))
    for sgn in (1, -1):
        GP.append(pill(140, 270, 190, 3, sgn, 22.0))
        p.append(frame(rrect(136, 184, 274, 196, 6), rrect(140, 187, 270, 193, 3), sgn, 22.0, M['gold'], 0.8))
    return J('Barrel', p)

def build_fore():
    p = []
    f = oloft('Fore', ostep(70, 90, 252, 300, 18.0, 8, 8, 21.0, 250, 306) + ostep(90, 650, 250, 306, 21.0, 10, 12, 22.0, 250, 306), crown=0.7, sh=0.5)
    through(f, rrect(145, 266, 515, 286, 9), ch=0.6, hw=60)
    p.append(mat(f, M['gm']))
    for sgn in (1, -1):
        p.append(PL([(80, 250), (650, 250), (650, 255), (80, 255)], sgn, 21.4, M['gold'], 0.8, 0.3))
    return J('Fore', p)

# ------------------------------------------------------------------ green carbon shroud with gold piping
def build_shroud():
    p = []
    st = ostep(330, 440, 125, 205, 24.0, 14, 8, 28.0, 96, 205) + ostep(440, 660, 96, 205, 28.0, 16, 8, 30.0, 96, 205)
    s = oloft('Shroud', st, crown=0.6, sh=0.5)
    p.append(mat(s, M['cf']))
    for sgn in (1, -1):
        p.append(wire([(340, 160), (420, 158), (440, 150), (620, 150), (640, 140), (656, 140)], sgn * 28.4, M['gold'], 0.7, 4))
        p.append(PL([(345, 138), (420, 138), (430, 145), (345, 152)], sgn, 30.0, M['blk'], 1.0, 0.4))
        for (x, y) in ((350, 145), (640, 145)): p.append(scr(x, y, sgn, 28.0, 31.6, 2.2, M['gold']))
        p.append(PL(rrect(340, 176, 650, 196, 8), sgn, 29.6, M['gm'], 1.2, 0.4))
        for x in (420, 560): p.append(scr(x, 186, sgn, 28.0, 31.6, 2.4, M['blk']))
        GP.append(pill(770 - 0, 830, 176, 3, sgn, 30.0)) if False else None
    return J('Shroud', p)

# ------------------------------------------------------------------ engraved silver receiver + coil window + green lower panel
def build_receiver():
    p = []
    st = ostep(650, 670, 96, 340, 28.0, 14, 14, 31.0, 92, 344) + ostep(670, 1000, 92, 344, 31.0, 16, 14, 31.0, 92, 336) + ostep(1000, 1110, 92, 336, 31.0, 16, 14, 30.0, 96, 280)
    r = oloft('Receiver', st, crown=0.45, sh=0.4)
    pocket(r, rrect(1020, 110, 1090, 176, 12), 31.0, depth=10.0, sides=(1, -1), ch=0.6)
    p.append(mat(r, M['sil']))
    for sgn in (1, -1):
        p += engrave(680, 104, 860, 150, sgn, 31.4, 3 + (sgn > 0), 3, 0.42)
        p += engrave(870, 104, 1010, 150, sgn, 31.4, 7 + (sgn > 0), 3, 0.42)
        p.append(frame(rrect(864, 112, 900, 144, 3), rrect(868, 116, 896, 140, 2), sgn, 31.4, M['gold'], 0.8))
        p.append(wire([(868, 116), (896, 140)], sgn * 32.2, M['gold'], 0.5, 3)); p.append(wire([(896, 116), (868, 140)], sgn * 32.2, M['gold'], 0.5, 3))
        p.append(frame(rrect(1014, 104, 1096, 182, 14), rrect(1020, 110, 1090, 176, 12), sgn, 25.6, M['gold'], 1.2))
        # green carbon lower panel with gold deco + own star emblem
        p.append(PL([(656, 200), (980, 200), (995, 220), (995, 330), (980, 336), (660, 336)], sgn, 31.0, M['cf'], 1.4, 0.6))
        p += deco_lines(664, 206, 900, 330, sgn, 32.4, 11 + (sgn > 0))
        p += star(940, 268, 1.3, sgn, 32.4)
        p.append(mat(bevel(cyl('dl', P(760, 288), 14.0, *yy(sgn, 31.0, 34.0), 'Y', 24), 0.4, 1), M['gold']))
        p.append(mat(bevel(cyl('dl2', P(760, 288), 7.0, *yy(sgn, 33.0, 35.0), 'Y', 18), 0.3, 1), M['gm']))
        p.append(PL(rrect(690, 280, 750, 296, 7), sgn, 32.6, M['gm'], 1.0, 0.4))
        p.append(PL([(1000, 186), (1100, 190), (1100, 200), (1000, 196)], sgn, 29.4, M['gold'], 0.8, 0.3))
        p.append(mat(bevel(cyl('bt', P(1070, 212), 9.0, *yy(sgn, 29.0, 32.6), 'Y', 18), 0.4, 1), M['gm']))
    p.append(mat(oloft('rt', ostep(660, 1000, 86, 92, 16.0, 3, 1, 16.0, 86, 92), crown=0.55), M['gold']))
    p.append(mat(oloft('rt2', ostep(700, 900, 80, 86, 8.0, 2, 1, 8.0, 80, 86), crown=0.55), M['gm']))
    p.append(mat(bevel(cprism('rs', cp([(1100, 96), (1130, 76), (1150, 76), (1150, 96)], 3), 8.0, 2.0), 0.3, 1), M['gm']))
    return J('Receiver', p)

def build_coil():
    c0 = 1055; p = [mat(bevel(plathe('SpinCoil', [(X(1022), 0), (X(1022), 24.0), (X(1088), 24.0), (X(1088), 0)], 20, Z(143)), 0.3, 1), M['core'])]
    for k in range(8): p.append(mat(plathe('cw', [(X(1026 + k * 8), 23.5), (X(1026 + k * 8), 26.0), (X(1030 + k * 8), 26.0), (X(1030 + k * 8), 23.5)], 16, Z(143)), M['gold']))
    return join('SpinCoil', p)

def build_bolt():
    p = [mat(bevel(cprism('bb', cp(rrect(976, 150, 1010, 162, 5), 1.5), 3.0, 0.8, -32.0), 0.2, 1), M['gm'])]
    p.append(mat(bevel(cyl('bk', P(1004, 156), 6.0, *yy(-1, 32.0, 44.0), 'Y', 14), 0.3, 1), M['gold']))
    p.append(mat(bevel(cyl('bk2', P(1004, 156), 8.0, *yy(-1, 43.0, 47.0), 'Y', 16), 0.3, 1), M['gm']))
    return join('RecoilBolt', p)

def build_optic():
    p = []
    p.append(mat(bevel(cprism('om', cp(rrect(906, 70, 1016, 86, 3), 2), 14.0, 3.0), 0.3, 1), M['gm']))
    hood = cprism('hd', cp([(930, 70), (936, 38), (990, 24), (1010, 30), (1012, 70)], 4), 15.0, 4.0)
    through(hood, rrect(950, 40, 1000, 66, 4), ch=0.6, hw=40)
    p.append(mat(bevel(hood, 0.4, 1), M['blk']))
    for sgn in (1, -1): p.append(mat(bevel(cyl('ok', P(990, 62), 4.0, *yy(sgn, 14.0, 17.0), 'Y', 12), 0.3, 1), M['gold']))
    GL.append(mat(gbox('OpticLens', X(976), X(972), -11.0, 11.0, Z(66), Z(42)), M['lens']))
    return J('Optic', p)

# ------------------------------------------------------------------ grip, engraved rear frame, trigger
def build_lower():
    p = []
    G = [(1062, 290), (1180, 290), (1186, 330), (1210, 400), (1222, 440), (1206, 486), (1150, 492), (1126, 470), (1098, 400), (1072, 340)]
    gp = cprism('Lower', cp(G, 12), 21.0, 7.5)
    p.append(mat(bevel(gp, 0.6, 1), M['gm']))
    for sgn in (1, -1):
        p.append(PL([(1100, 320), (1166, 320), (1194, 404), (1204, 456), (1170, 470), (1138, 410)], sgn, 20.6, M['blk'], 2.0, 0.8))
        for k in range(7): p.append(mat(bevel(cprism('gr', cp(rrect(1106 + k * 4, 340 + k * 16, 1150 + k * 6, 346 + k * 16, 2), 0.5), 1.0, 0.3, sgn * 22.8), 0.1, 1), M['gm']))
        p.append(scr(1168, 470, sgn, 20.0, 23.0, 2.6, M['gold']))
    # trigger guard blade
    tg = cprism('tg', cp([(1000, 336), (1062, 330), (1070, 350), (1040, 356), (1010, 352)], 2), 6.0, 1.5)
    p.append(mat(bevel(tg, 0.3, 1), M['gold']))
    return J('Lower', p)

TRG = [(1030, 282), (1044, 282), (1052, 310), (1046, 336), (1038, 330), (1040, 306)]

def build_mag():
    p = []
    m = cprism('Mag', cp([(1282, 330), (1478, 330), (1478, 470), (1290, 470)], 4), 20.0, 4.0)
    p.append(mat(bevel(m, 0.4, 1), M['gm']))
    p.append(mat(bevel(cprism('mb', cp([(1270, 468), (1482, 468), (1486, 500), (1272, 500)], 3), 22.0, 3.0), 0.4, 1), M['gold']))
    for sgn in (1, -1):
        for k in range(3): p.append(PL(rrect(1300 + k * 58, 344, 1346 + k * 58, 456, 4), sgn, 19.8, M['blk'], 1.0, 0.3))
        p.append(PL(rrect(1310, 476, 1440, 488, 4), sgn, 21.8, M['gold'], 0.8, 0.3))
        for k in range(10): p.append(PL(rrect(1450, 340 + k * 12, 1472, 346 + k * 12, 1.5), sgn, 20.2, M['blk'], 0.6, 0.2))
    return J('Mag', p)

def build_stock():
    p = []
    fr = oloft('Stock', ostep(1100, 1120, 196, 330, 22.0, 10, 12, 26.0, 190, 340) + ostep(1120, 1520, 190, 340, 26.0, 12, 14, 25.0, 196, 336), crown=0.5, sh=0.4)
    p.append(mat(fr, M['sil']))
    for sgn in (1, -1):
        p += engrave(1210, 226, 1380, 300, sgn, 24.4, 31 + (sgn > 0), 5, 0.42, border=False)
        p.append(frame(rrect(1200, 210, 1392, 310, 10), rrect(1206, 216, 1386, 304, 8), sgn, 26.0, M['gold'], 1.0))
        p.append(PL([(1400, 220), (1500, 220), (1500, 260), (1400, 290)], sgn, 25.6, M['gold'], 1.0, 0.4))
        for k in range(6): p.append(wire([(1410 + k * 14, 226), (1410 + k * 14, 254)], sgn * 26.8, M['brz'], 0.5, 3))
        for k in range(4):
            for j in range(3): p.append(mat(bevel(cyl('dp', P(1420 + k * 14, 300 + j * 12), 2.0, *yy(sgn, 22.6, 25.6), 'Y', 8), 0.1, 1), M['blk']))
        p.append(mat(bevel(cyl('pv', P(1260, 320), 9.0, *yy(sgn, 23.0, 27.6), 'Y', 18), 0.4, 1), M['gold']))
    # green carbon comb wrapped with cord
    cb = oloft('cb', ostep(1150, 1200, 120, 196, 15.0, 10, 2, 18.0, 100, 196) + ostep(1200, 1560, 100, 196, 18.0, 12, 2, 18.0, 116, 200), crown=0.45, sh=0.5)
    p.append(mat(cb, M['cf']))
    for k in range(17):
        x = 1200 + k * 21; t = 100 + (x - 1200) * 0.045
        loop = [Vector((X(x) + 3 * math.sin(a * 0.5), 19.4 * math.cos(a), Z((t + 196) / 2) + (196 - t) / 2 * 1.04 * math.sin(a))) for a in [j / 16 * 2 * math.pi for j in range(17)]]
        p.append(mat(tube_path('cd', loop, 3.6, M['cord'], 6), M['cord']))
        if k % 2 == 0:
            for sgn in (1, -1): p.append(mat(bevel(cprism('ct', cp(rrect(x - 2, t + 20, x + 2, t + 60, 1), 0.3), 1.0, 0.3, sgn * 21.4), 0.1, 1), M['gold']))
    # butt
    bp = oloft('bp', ostep(1540, 1560, 96, 360, 32.0, 14, 14, 40.0, 90, 370) + ostep(1560, 1620, 90, 370, 40.0, 16, 16, 37.0, 96, 360), crown=0.5, sh=0.4)
    p.append(mat(bp, M['cf']))
    for sgn in (1, -1):
        p.append(wire([(1546, 100), (1566, 92), (1600, 110), (1612, 230), (1600, 350), (1566, 366)], sgn * 38.6, M['gold'], 0.9, 4))
        p.append(mat(bevel(cyl('bm', P(1580, 250), 8.0, *yy(sgn, 37.0, 40.6), 'Y', 18), 0.4, 1), M['gold']))
    p.append(mat(bevel(cprism('bpd', cp([(1614, 92), (1632, 98), (1632, 360), (1614, 368)], 4), 34.0, 8.0), 0.4, 1), M['rub']))
    return J('Stock', p)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Fore'] = build_fore(); O['Shroud'] = build_shroud(); O['Receiver'] = build_receiver()
    O['SpinCoil'] = build_coil(); O['RecoilBolt'] = build_bolt(); O['Optic'] = build_optic(); O['Lower'] = build_lower()
    O['Mag'] = build_mag(); O['Stock'] = build_stock()
    O['GlowStrips'] = join('GlowStrips', GP)
    O['GlowLens'] = join('GlowLens', GL)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gold'])
    from mathutils import Matrix
    for n, o in O.items():
        if n not in ('Optic', 'GlowLens', 'SpinCoil', 'Barrel', 'Fore', 'GlowStrips'): o.data.transform(Matrix.Scale(1.28, 4, (0, 1, 0)))
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(1040, 286), 'Mag': P3(1380, 332), 'SpinCoil': P3(1055, 143), 'RecoilBolt': P3(990, 156)})

run(build_all, 'hhr')
