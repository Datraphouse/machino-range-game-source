# FLYING SKIES - Mythic eagle rocket launcher. Ref: "Flying Skies ref.jpg" (left/right profile, top, bottom, muzzle, rear).
# Traced on refs/myth/fsk_grid.png (left profile flipped, muzzle left, 1.2x): 1.0 mm/px, bore V 165. No maker emblem (left off on purpose).
# Signature: long grey launch tube with ornate gold nose + fin spikes, gold collars, white bands and a gold mid ornament with an amber lamp;
# fat rear housing tube with gold dot rows and chevrons; white eagle housing on top with gold trim, a sculpted gold eagle (layered feathers);
# chrono-targeting pod with red stripes and a gold emblem; three stacked solar thruster vents; white + gold chassis with a skeleton frame
# and gold eagle relief; leather-wrapped stabilizer grip angled down at the rear.  Moving: Mag (rocket/warhead), Trigger, PulseLamp.
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'fsk', 'assets_leg_fsk', 'fsk.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 10, 165, 1.0
C0 = (-0.58, 0, 0.0)
def rel(dx, dy, dz): return (C0[0] + dx * 2.3, C0[1] + dy * 2.3, C0[2] + dz * 2.3)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Receiver', 'GlowVents', 'GlowLens'], 'lower': ['Lower', 'Mag', 'Trigger'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9901)
ZC = 165

def materials():
    base_materials()
    M['wh'] = wornH('fsk_wh', '#d8d2c4', '#c4bdae', metal=0.2, rough=0.38, wear='#8a8478', edge=0.7, scratch=0.4, dirt=0.45, seed=99101)
    M['gld'] = wornH('fsk_gld', '#a88a52', '#86693a', metal=1.0, rough=0.3, wear='#e8d4a0', edge=0.6, scratch=0.4, dirt=0.55, seed=99102)
    M['tube'] = wornH('fsk_tube', '#8e9196', '#7b7e83', metal=0.9, rough=0.4, wear='#d0d3d8', edge=0.5, scratch=0.55, dirt=0.5, seed=99103)
    M['gm'] = wornH('fsk_gm', '#3a3c40', '#2c2e32', metal=0.9, rough=0.36, wear='#9a9ea4', edge=0.6, seed=99104)
    M['red'] = wornH('fsk_red', '#8c2a2a', '#6e1e1e', metal=0.3, rough=0.4, wear='#c88a80', edge=0.5, seed=99105)
    M['lth'] = wornH('fsk_lth', '#3a2a20', '#2c1f17', metal=0.0, rough=0.7, wear='#7a5a44', edge=0.5, dirt=0.4, seed=99106)
    M['wd'] = wornH('fsk_wd', '#4a3a2a', '#3a2c1e', metal=0.1, rough=0.6, wear='#8a7058', edge=0.5, seed=99107)
    energy('lens', '#ffcf80', 1.2); energy('vg', '#ffa030', 4.0)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m == M['vg'] else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 2), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, y, m, r=0.8, n=6): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=2.4, m=None, n=10): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a - 4.0, b), 'Y', n), 0.3, 1), m or M['gld'])
def rotX(o, a, zc, yc=0.0):
    o.data.transform(Matrix.Translation((0, yc, zc)) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, -yc, -zc))); return o
def ring(u0, u1, r0, r1, m, n=36): return mat(bevel(plathe('rg', [(X(u0), r0), (X(u0), r1), (X(u1), r1), (X(u1), r0)], n, Z(ZC)), 0.6, 1), m)
def text_plate(txt, ux, vy, size_px, sgn, d, m, ext=0.3):
    cu = bpy.data.curves.new('tx', 'FONT'); cu.body = txt; cu.size = size_px * MMPX; cu.extrude = ext; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    ob = bpy.data.objects.new('tx', cu); bpy.context.scene.collection.objects.link(ob)
    ob.rotation_euler = (math.pi / 2, 0, math.pi if sgn > 0 else 0); ob.location = (X(ux), sgn * d, Z(vy))
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); me.transform(ob.matrix_world)
    bpy.data.objects.remove(ob); bpy.data.curves.remove(cu)
    o = bpy.data.objects.new('tx', me); bpy.context.scene.collection.objects.link(o)
    return mat(o, m)

# ------------------------------------------------------------------ launch tube, nose, collars, mid ornament, rear housing tube
def build_barrels():
    p = []; zc = Z(ZC)
    p.append(mat(bevel(plathe('Barrels', [(X(130), 30.0), (X(130), 36.0), (X(560), 36.0), (X(560), 30.0)], 40, zc), 0.6, 1), M['tube']))
    for (u0, u1) in ((262, 278), (372, 388)): p.append(ring(u0, u1, 35.0, 39.5, M['wh']))                                        # white bands
    for (u0, u1) in ((290, 300), (360, 370)): p.append(ring(u0, u1, 35.0, 38.5, M['gld']))
    # ornate gold nose: stepped crown + 4 fin spikes + lug ring
    p.append(mat(bevel(plathe('ns', [(X(10), 30.0), (X(10), 34.0), (X(20), 38.0), (X(60), 40.0), (X(110), 38.5), (X(140), 37.0), (X(140), 30.0)], 40, zc), 0.8, 1), M['gld']))
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        fin = cprism('fin', cp([(30, ZC - 40), (130, ZC - 38), (150, ZC - 36), (70, ZC - 56)], 2), 3.0, 1.0)
        p.append(rotX(mat(bevel(fin, 0.4, 1), M['gld']), a, zc))
    for k in range(10):
        a = 2 * math.pi * k / 10; p.append(rotX(mat(bevel(gbox('nr', X(100), X(76), -3.0, 3.0, zc + 37.5, zc + 42.0), 0.6, 1), M['gld']), a, zc))   # engraved ribs
    lug = plathe('lug', [(X(4), 14.0), (X(4), 20.0), (X(10), 20.0), (X(10), 14.0)], 20, Z(ZC - 2), 0)
    p.append(mat(bevel(rotX(lug, 0, zc), 0.4, 1), M['gld']))
    # gold mid ornament with amber lamp (Pulse lamp separate)
    p.append(mat(bevel(plathe('mo', [(X(420), 35.0), (X(420), 38.0), (X(450), 44.0), (X(500), 46.0), (X(540), 42.0), (X(560), 38.0), (X(560), 35.0)], 36, zc), 0.8, 1), M['gld']))
    for k in range(8):
        a = 2 * math.pi * k / 8; p.append(rotX(mat(bevel(gbox('mr', X(530), X(456), -2.0, 2.0, zc + 43.0, zc + 47.5), 0.5, 1), M['gld']), a, zc))
    # fat rear housing tube with dot rows, chevrons and gold end caps
    p.append(mat(bevel(plathe('rh', [(X(560), 30.0), (X(560), 44.0), (X(570), 46.0), (X(1170), 46.0), (X(1180), 44.0), (X(1180), 30.0)], 44, zc), 0.8, 1), M['tube']))
    p.append(ring(1100, 1180, 44.0, 48.5, M['gld'])); p.append(ring(560, 590, 44.0, 48.0, M['gld']))
    for k in range(6): p.append(ring(1108 + k * 12, 1114 + k * 12, 48.0, 49.5, M['gld']))
    for sgn in (1, -1):
        for row in (172, 186):
            for k in range(14):
                u = 880 + k * 14 + (6 if row == 186 else 0); dd = math.sqrt(46.0 ** 2 - (row - ZC) ** 2); GP.append(mat(bevel(cyl('dt', P(u, row), 2.0, *yy(sgn, dd - 2.5, dd + 1.0), 'Y', 8), 0.3, 1), M['vg']))
        for k in range(3):
            u = 960 + k * 46; p.append(PL([(u, 148), (u + 22, 148), (u + 44, 160), (u + 22, 160)], sgn, 43.6, M['wh'], 2.4, 0.4))
    p.append(mat(plathe('bo', [(X(6), 0), (X(6), 30.0), (X(1186), 30.0), (X(1186), 0)], 36, zc), M['gm']))       # bore liner
    return J('Barrels', p)

# ------------------------------------------------------------------ eagle housing, eagle sculpture, chrono pod, thruster stacks
def feather(u0, v0, L, w, ang, sgn, d, m, t=2.0):
    ca, sa = math.cos(ang), math.sin(ang)
    loc = [(0, 0), (L * 0.35, -w / 2), (L, -w * 0.15), (L * 1.05, 0), (L, w * 0.15), (L * 0.35, w / 2)]
    pts = [(u0 + x * ca - y * sa, v0 + x * sa + y * ca) for x, y in loc]
    return PL(pts, sgn, d, m, t, 0.6)

def build_receiver():
    p = []
    st = (ostep(570, 600, 112, 125, 36.0, 10, 8, 40.0, 90, 125) + ostep(600, 880, 50, 125, 50.0, 12, 10, 52.0, 30, 125)
          + ostep(880, 1060, 30, 125, 52.0, 12, 10, 44.0, 60, 125))
    hs = oloft('Receiver', st, crown=0.82, sh=0.5)
    p.append(mat(hs, M['wh']))
    for sgn in (1, -1):
        p.append(PL([(580, 112), (640, 48), (880, 30), (1060, 60), (1060, 70), (880, 40), (646, 58), (592, 116)], sgn, 50.5, M['gld'], 2.0, 0.6))   # gold top trim
        p.append(PL(rrect(620, 100, 1040, 112, 5), sgn, 51.0, M['gld'], 1.6, 0.4))
        p.append(text_plate('FLYING SKIES', 880, 92, 14, sgn, 52.2, M['gld']))
        for u in (650, 760, 1000): p.append(scr(u, 106, sgn, 51.5, 53.5, 3.2))
    p.append(mat(bevel(cyl('bt', P(740, 44), 6.0, -8.0, 8.0, 'Y', 14), 0.6, 1), M['gm']))        # top release button
    # sculpted gold eagle: head + beak + layered wing feathers fanning back, on both flanks + a centre crest
    for sgn in (1, -1):
        for k in range(9): p.append(feather(1000, 74, 150 - k * 12, 26, math.radians(-112 - k * 7), sgn, 6.0 + k * 3.2, M['gld'], 3.2))
        for k in range(6): p.append(feather(1010, 80, 80 - k * 8, 18, math.radians(-150 - k * 6), sgn, 36.0 + k * 2.4, M['gld'], 3.0))
    head = cprism('hd', cp([(1040, 40), (1070, 34), (1094, 46), (1100, 62), (1084, 70), (1060, 86), (1040, 92), (1030, 70)], 4), 16.0, 6.0)
    p.append(mat(bevel(head, 0.6, 1), M['gld']))
    p.append(mat(bevel(cprism('bk', cp([(1086, 52), (1110, 58), (1104, 72), (1090, 66)], 2), 8.0, 3.0), 0.4, 1), M['gld']))          # beak
    for sgn in (1, -1): p.append(mat(bevel(cyl('ey', P(1068, 52), 2.4, *yy(sgn, 15.0, 17.5), 'Y', 10), 0.3, 1), M['gm']))
    for k in range(3): p.append(mat(bevel(cprism('cr', cp([(1040 - k * 30, 50 + k * 6), (1010 - k * 30, 22 + k * 6), (990 - k * 30, 32 + k * 6), (1020 - k * 30, 58 + k * 6)], 2), 4.0 - k * 0.3, 1.2), 0.3, 1), M['gld']))   # crest feathers
    # chrono-targeting pod: drum with red stripes + gold emblem (left side)
    pod = cyl('pod', P(750, 106), 44.0, -64.0, 64.0, 'Y', 40)
    p.append(mat(bevel(pod, 1.2, 1), M['wh']))
    for sgn in (1, -1):
        p.append(mat(bevel(cyl('pr', P(750, 106), 46.0, *yy(sgn, 60.0, 66.0), 'Y', 40), 0.8, 1), M['gld']))      # gold drum rims
        p.append(mat(cyl('pl', P(750, 106), 40.0, *yy(sgn, 63.0, 64.6), 'Y', 36), M['wh']))
    for sgn in (1, -1):
        for k in (-1, 1): p.append(PL(rrect(728 + k * 14, 64, 744 + k * 14, 148, 3), sgn, 64.4, M['red'], 1.0, 0.3))
        p.append(mat(bevel(cyl('pe', P(750, 126), 12.0, *yy(sgn, 63.0, 66.4), 'Y', 24), 0.5, 1), M['gld']))
        for k in range(5): p.append(feather(750, 126, 14, 6, math.radians(-90 + (k - 2) * 28), sgn, 66.2, M['gld'], 1.0))
    # solar thruster stacks (3 x stepped blocks with glowing slits)
    for k in range(3):
        u = 596 + k * 30
        for sgn in (1, -1):
            for j in range(3):
                v = 150 + j * 32
                p.append(PL(rrect(u, v, u + 24, v + 26, 3), sgn, 47.0, M['gld'], 6.0, 1.2))
                GP.append(PL(rrect(u + 4, v + 10, u + 20, v + 15, 2), sgn, 53.2, M['vg'], 0.6, 0.2))
    return J('Receiver', p)

# ------------------------------------------------------------------ chassis: lower box, skeleton frame, eagle relief, trigger guard
def build_lower():
    p = []
    st = ostep(420, 440, 210, 256, 22.0, 6, 6, 30.0, 208, 268) + ostep(440, 1060, 208, 268, 34.0, 8, 8, 34.0, 208, 300) + ostep(1060, 1080, 210, 290, 34.0, 8, 8, 26.0, 214, 280)
    lb = oloft('Lower', st, crown=0.82, sh=0.5)
    for k in range(4): through(lb, rrect(470 + k * 44, 232, 500 + k * 44, 250, 6), ch=0.5, hw=50)
    p.append(mat(lb, M['wh']))
    for sgn in (1, -1):
        p.append(PL([(430, 214), (1060, 214), (1060, 224), (430, 224)], sgn, 32.6, M['gld'], 2.8, 0.4))
        p.append(PL([(440, 254), (1050, 254), (1050, 260), (440, 260)], sgn, 33.0, M['gld'], 2.4, 0.4))
        p.append(text_plate('SKYWARD AERIE', 730, 241, 12, sgn, 35.0, M['gm']))
        p.append(PL(rrect(870, 232, 1030, 250, 6), sgn, 34.2, M['gm'], 1.4, 0.4))
    # skeleton front frame: angled white panel with a cut-out and gold eagle relief at its toe
    sk = cprism('sk', cp([(430, 262), (590, 262), (700, 370), (700, 400), (650, 400), (430, 300)], 6), 24.0, 6.0)
    through(sk, cp([(470, 282), (570, 282), (650, 364), (620, 370)], 4), ch=0.5, hw=40)
    p.append(mat(bevel(sk, 0.6, 1), M['wh']))
    for sgn in (1, -1):
        p.append(PL([(434, 296), (650, 398), (700, 398), (700, 404), (646, 404), (430, 302)], sgn, 24.4, M['gld'], 1.6, 0.4))
        for k in range(6): p.append(feather(610, 380, 70 - k * 8, 14, math.radians(-170 + k * 8), sgn, 24.5 + k * 0.6, M['gld'], 1.6))
    # rear grip block (pistol grip housing) + trigger guard
    gb = cprism('gb', cp([(700, 262), (930, 262), (930, 300), (800, 300), (760, 330), (740, 380), (700, 400)], 5), 22.0, 5.0)
    through(gb, cp([(760, 290), (900, 290), (900, 298), (790, 300), (770, 320)], 2), ch=0.3, hw=40)
    p.append(mat(bevel(gb, 0.6, 1), M['wd']))
    for sgn in (1, -1):
        for k in range(8): p.append(mat(bevel(gbox('wr', X(712 + k * 6), X(708 + k * 6), *yy(sgn, 22.0, 23.2), Z(390 - k * 14), Z(300 - k * 4)), 0.3, 1), M['lth']))
    p.append(mat(bevel(cprism('tg', cp([(760, 300), (930, 300), (930, 312), (800, 316), (780, 340), (768, 336)], 2), 6.0, 2.0), 0.4, 1), M['gm']))
    return J('Lower', p)

def build_grip():                                                    # leather-wrapped stabilizer grip, angled down at the rear
    p = []; a0 = Vector((X(940), 0, Z(296))); a1 = Vector((X(1060), 0, Z(440)))
    ax = (a1 - a0).normalized(); L = (a1 - a0).length
    def seg(t0, t1, r, m, n=20):
        o = plathe('g', [(0, 0), (0, r), (L * (t1 - t0), r), (L * (t1 - t0), 0)], n, 0)
        o.data.transform(Matrix.Translation((L * t0, 0, 0)))
        q = Vector((1, 0, 0)).rotation_difference(ax); o.data.transform(Matrix.Translation(a0) @ q.to_matrix().to_4x4())
        return mat(bevel(o, 0.4, 1), m)
    p.append(seg(0.0, 0.18, 17.0, M['gld'])); p.append(seg(0.18, 0.94, 15.5, M['lth'])); p.append(seg(0.94, 1.0, 16.5, M['gld']))
    for k in range(14):
        t = 0.2 + k * 0.053; o = seg(t, t + 0.022, 16.6, M['lth'], 16); p.append(o)                                  # wrap ridges
    hub = cyl('hb', P(940, 290), 18.0, -24.0, 24.0, 'Y', 20); p.append(mat(bevel(hub, 0.8, 1), M['gld']))
    p[0].name = 'Grip'
    return J('Grip', p)

def build_mag():                                                     # warhead seated in the muzzle with a glowing amber ring
    p = [mat(bevel(plathe('Mag', [(X(18), 0), (X(18), 10.0), (X(26), 22.0), (X(40), 28.0), (X(90), 29.6), (X(90), 0)], 32, Z(ZC)), 0.6, 1), M['gld'])]
    GP.append(mat(plathe('wr', [(X(14), 22.0), (X(14), 29.6), (X(18), 29.6), (X(18), 22.0)], 36, Z(ZC)), M['vg']))
    GL.append(mat(plathe('lamp', [(X(474), 0), (X(474), 5.0), (X(486), 5.0), (X(486), 0)], 14, Z(178)) if False else bevel(cyl('lamp', P(480, 178), 6.0, 44.0, 48.5, 'Y', 16), 0.5, 1), M['lens']))
    return J('Mag', p)

TRG = [(820, 300), (842, 300), (848, 322), (836, 344), (824, 340), (830, 320)]
def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['Receiver'] = build_receiver(); O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Mag'] = build_mag()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 4.0, 1.0), 0.3, 1), M['gm'])
    O['GlowVents'] = join('GlowVents', GP); O['GlowLens'] = join('GlowLens', GL)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(830, 302), 'Mag': P3(50, ZC)})

run(build_all, 'fsk')
