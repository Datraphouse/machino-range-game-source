# BURNING JUSTICE - Mythic maroon & gunmetal assault rifle with gold engraving, an amber crystal core and orange glow strips.
# Ref: "Burning Justice.jpg" (3/4 view, muzzle left), traced on refs/myth/bj_gridA/B_grid.png. Image px U = x, V = y; the
# perspective tilt is removed with V + 0.075 * (U - 19) so the bore sits on V 375.
#  suppressor 19-305 (r 34 px) with gold engraved collar + glow slot; thin barrel 305-380 + knurled cross knob; tall dark front
#  block 375-410; maroon engraved upper shroud 400-890 (sloped nose, oval slot); amber crystal window 897-972 behind a maroon
#  post; holo sight 894-1041; dark middle receiver 400-1147 with a ribbed vent block 520-690 and glow strips; maroon handguard
#  400-670 with rubber ribs + gold engraved cap; underslung grenade (brass, amber tip) 337-412; maroon engraved magwell plate
#  722-935; big gunmetal mag 760-925 with an emblem panel; raked carbon grip; gold pipe looping from the receiver to the grip;
#  skeleton stock: upper bar 1122-1322 with carbon panel, butt plate 1272-1347, maroon strut down to the grip.
# Moving parts: SpinCrystal (crystal turns in its window), RecoilHandle (gold charging handle), Mag, Trigger. 0.72 mm/px.
import os, math, random
from mathutils import Vector
GID, ASSETS, GLB = 'bjx', 'assets_leg_bjx', 'bjx.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 19, 375, 0.72
C0 = (-0.48, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx * 1.05, C0[1] + dy * 1.05, C0[2] + dz * 1.05)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Receiver', 'Shroud', 'Optic', 'SpinCrystal', 'RecoilHandle'], 'lower': ['Lower', 'Fore', 'Trigger', 'Mag', 'Barrel'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(3):').replace('t = k / 8', 't = k / 3'))
BZ = 375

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
    M['mar'] = wornH('bjx_mar', '#4e1216', '#3a0c10', metal=0.35, rough=0.34, wear='#9a6a5e', edge=0.7, scratch=0.6, dirt=0.4, seed=17101)
    M['gm'] = wornH('bjx_gm', '#2c2d30', '#222326', metal=0.9, rough=0.4, wear='#8a8c90', edge=0.8, scratch=0.7, dirt=0.5, seed=17102)
    M['blk'] = wornH('bjx_blk', '#151517', '#0e0e10', metal=0.6, rough=0.45, wear='#5a5c62', edge=0.7, scratch=0.5, dirt=0.4, seed=17103)
    M['gold'] = wornH('bjx_gold', '#b8904a', '#987430', metal=1.0, rough=0.24, wear='#f0dcaa', edge=0.6, dirt=0.4, seed=17104)
    M['brass'] = wornH('bjx_brass', '#a8803e', '#80602e', metal=1.0, rough=0.3, wear='#e8d0a0', edge=0.6, dirt=0.45, seed=17105)
    M['bron'] = wornH('bjx_bron', '#6a5434', '#4c3c26', metal=1.0, rough=0.34, wear='#d8c08a', edge=0.7, dirt=0.55, seed=17109)
    M['cu'] = wornH('bjx_cu', '#b07048', '#8a5236', metal=1.0, rough=0.26, wear='#f0c0a0', edge=0.6, dirt=0.3, seed=17106)
    M['cf'] = carbon_weave(wornH('bjx_cf', '#121316', '#1a1b1f', metal=0.35, rough=0.32, wear='#55585e', edge=0.6, scratch=0.4, dirt=0.3, seed=17107))
    M['rub'] = wornH('bjx_rub', '#1a1a1c', '#141416', metal=0.0, rough=0.7, wear='#45464a', edge=0.6, dirt=0.4, seed=17108)
    energy('fire', '#ff4a06', 3.2)
    energy('amb', '#ffa22a', 4.0)
    energy('lens', '#ffb040', 3.0)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m == M['fire'] else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.8, ch=0.7): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, y, m, r=0.7, n=4): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=2.0, m=None): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a, b), 'Y', 10), 0.3, 1), m or M['gold'])
def ring(x0, x1, r, m, z=BZ, seg=32, lip=1.0, r0=0.0):
    return mat(bevel(plathe('rg', [(X(x0), r0), (X(x0), r - lip), (X(x0) - lip, r), (X(x1) + lip, r), (X(x1), r - lip), (X(x1), r0)], seg, Z(z)), 0.3, 1), m)
def glow(x0, x1, y, sgn, d, h=4): return mat(gbox('GlowStrip', X(x1), X(x0), sgn * d, sgn * (d + 0.8), Z(y + h), Z(y - h)), M['fire'])

def filigree(x0, x1, ymid, amp, y, seed, r=0.62, m=None, n=4, curls=True):
    R = random.Random(seed); out = []; pts = []
    for i in range(13):
        x = x0 + (x1 - x0) * i / 12; pts.append((x, ymid + amp * math.sin(i * 1.3 + seed)))
    out.append(wire(pts, y, m or M['gold'], r, n))
    for i in (range(1, 12, 2) if curls else ()):
        x, py = pts[i]; s = R.choice((-1, 1)); c = []
        for k in range(6):
            a = k / 5 * 4.2; rr = 7 * (1 - k / 7); c.append((x + rr * math.cos(a) * 0.9, py + s * rr * math.sin(a)))
        out.append(wire(c, y, m or M['gold'], r * 0.75, n))
    return out

def medallion(cx, cy, r, sgn, d, seed):
    """engraved sun-disc rosette (own design): rim ring, spokes, centre boss"""
    out = []
    for rr, w in ((r, 0.9), (r * 0.72, 0.4)):
        out.append(wire([(cx + rr * math.cos(k / 24 * 2 * math.pi), cy + rr * math.sin(k / 24 * 2 * math.pi)) for k in range(25)], sgn * (d + 0.6), M['gold'], w / MMPX * MMPX, 3))
    for k in range(10):
        a = k / 10 * 2 * math.pi; x0, y0 = cx + math.cos(a) * r * 0.35, cy + math.sin(a) * r * 0.35; x1, y1 = cx + math.cos(a) * r * 0.85, cy + math.sin(a) * r * 0.85
        out.append(wire([(x0, y0), (x1, y1)], sgn * (d + 0.5), M['gold'], 0.45, 3))
    out.append(wire([(cx + r * 0.3 * math.cos(k / 12 * 2 * math.pi), cy + r * 0.3 * math.sin(k / 12 * 2 * math.pi)) for k in range(13)], sgn * (d + 0.6), M['gold'], 0.6, 3))
    return out

# ------------------------------------------------------------------ barrel + suppressor + knob
def build_barrel():
    p = []
    s = plathe('Barrel', [(X(19), 0), (X(19), 34 * MMPX - 1.0), (X(23), 34 * MMPX + 0.5), (X(255), 34 * MMPX + 0.5), (X(255), 0)], 32, Z(BZ))
    cut(s, plathe('sb', [(X(15), 0), (X(15), 7.0), (X(60), 7.0), (X(60), 0)], 16, Z(BZ)))
    through(s, rrect(95, 352, 235, 360, 4), ch=0.4, hw=60)   # dark slot above the glow line
    p.append(mat(bevel(s, 0.5, 1), M['gm']))
    p.append(mat(bevel(plathe('cb', [(X(19), 6.0), (X(19), 9.0), (X(30), 9.0), (X(30), 6.0)], 16, Z(BZ)), 0.3, 1), M['blk']))
    for sgn in (1, -1):
        GP.append(glow(100, 250, 381, sgn, 24.4, 2.5))
        p.append(PL(rrect(94, 376, 256, 386, 4), sgn, 23.6, M['gold'], 0.8, 0.3))
        p += filigree(150, 250, 395, 4, sgn * 24.6, 3 + (sgn > 0), 0.4, M['gold'], 3, False)
    # gold engraved collar with flame tongues
    p.append(ring(255, 305, 36 * MMPX, M['gold'], lip=1.5))
    for k in range(10):
        a = k / 10 * 2 * math.pi; ca, sa = math.cos(a), math.sin(a)
        p.append(mat(tube_path('fl', [Vector((X(258), 26.4 * ca, Z(BZ) + 26.4 * sa)), Vector((X(240), 25.4 * ca, Z(BZ) + 25.4 * sa)), Vector((X(205), 24.9 * ca, Z(BZ) + 24.9 * sa))], 1.0, M['gold'], 3), M['gold']))
    for x in (262, 298): p.append(ring(x, x + 4, 37 * MMPX + 0.5, M['brass'], lip=0.5))
    # thin barrel, knurled cross knob (gas block) above it
    p.append(mat(bevel(plathe('bb', [(X(300), 0), (X(300), 8.5), (X(385), 8.5), (X(385), 0)], 20, Z(BZ)), 0.3, 1), M['blk']))
    p.append(ring(330, 345, 11.0, M['gm'], lip=0.6))
    kb = cyl('kn', P(318, 330), 13.0, -16.0, 16.0, 'Y', 16)
    p.append(mat(bevel(kb, 0.5, 1), M['blk']))
    for k in range(16):
        a = k / 16 * 2 * math.pi; c = Vector(P(318, 330))
        p.append(mat(gbox('kr', c.x + 13.6 * math.cos(a) + 1.0, c.x + 13.6 * math.cos(a) - 1.0, -15.0, 15.0, c.y + 13.6 * math.sin(a) - 1.0, c.y + 13.6 * math.sin(a) + 1.0), M['gm']))
    p.append(mat(bevel(cprism('kp', cp([(310, 344), (330, 344), (338, 368), (306, 368)], 2), 8.0, 1.5), 0.3, 1), M['gm']))
    return J('Barrel', p)

# ------------------------------------------------------------------ middle receiver (dark core)
def build_receiver():
    p = []
    st = (ostep(375, 410, 271, 440, 28.0, 6, 6, 30.0, 271, 440) + ostep(410, 700, 330, 436, 30.0, 8, 8, 30.0, 330, 432)
          + ostep(700, 1150, 330, 432, 30.0, 8, 8, 28.0, 336, 420))
    r = oloft('Receiver', st, crown=0.7, sh=0.5)
    pocket(r, rrect(520, 344, 690, 378, 4), 30.0, depth=5.0, sides=(1, -1), ch=0.6)
    p.append(mat(r, M['gm']))
    for sgn in (1, -1):
        for k in range(11): p.append(mat(bevel(cprism('rb', cp(rrect(526 + k * 15, 346, 534 + k * 15, 376, 2), 1), 2.0, 0.6, sgn * 27.5), 0.2, 1), M['blk']))
        GP.append(glow(431, 525, 403, sgn, 30.2, 2.5)); GP.append(glow(566, 662, 397, sgn, 30.2, 2.5))
        GP.append(glow(660, 790, 330, sgn, 29.6, 2.5)); GP.append(glow(972, 1054, 404, sgn, 28.8, 2.5))
        for (a, b) in ((428, 528), (563, 665), (969, 1057)): p.append(PL(rrect(a, 397 if a < 900 else 398, b, 409 if a < 900 else 410, 3), sgn, 29.4 if a < 900 else 28.0, M['blk'], 0.8, 0.3))
        p.append(scr(460, 380, sgn, 28.0, 31.6, 7.0, M['blk'])); p.append(scr(460, 380, sgn, 30.0, 32.0, 3.0, M['gm']))
        p.append(scr(820, 420, sgn, 28.0, 31.4, 5.0, M['brass']))
        p.append(PL([(380, 280), (406, 280), (406, 430), (380, 430)], sgn, 29.0, M['blk'], 1.6, 0.6))
        for y in (300, 330, 360, 390, 420): p.append(scr(393, y, sgn, 28.0, 31.4, 2.2, M['gm']))
        p += filigree(1000, 1140, 400, 3, sgn * 29.4, 71 + (sgn > 0), 0.35, M['gold'], 3, False)
        p.append(PL(rrect(700, 400, 790, 420, 4), sgn, 30.6, M['blk'], 1.0, 0.4))
        p.append(PL(rrect(1000, 345, 1145, 390, 6), sgn, 28.0, M['blk'], 1.4, 0.5))
        p.append(PL([(910, 320), (1147, 320), (1147, 342), (910, 342)], sgn, 28.6, M['mar'], 1.6, 0.6))
    # gold pipe looping from the receiver down past the trigger and back up into the stock
    pipe = [(791, 330), (788, 380), (800, 440), (840, 470), (900, 470), (960, 455), (1040, 440), (1085, 420), (1097, 372), (1097, 340)]
    p.append(wire(pipe, 32.5, M['cu'], 3.4, 8)); p.append(wire(pipe, -32.5, M['cu'], 3.4, 8))
    for (x, y) in ((791, 330), (1097, 340)):
        for sgn in (1, -1): p.append(scr(x, y, sgn, 28.0, 33.0, 4.0, M['brass']))
    # pin bar + rear block + rear sight wedge
    for sgn in (1, -1): p.append(mat(bevel(cprism('pb', cp(rrect(810, 350, 860, 362, 5), 1.5), 2.0, 0.6, sgn * 30.4), 0.2, 1), M['cu']))
    p.append(mat(bevel(cprism('rw', cp([(1050, 250), (1080, 250), (1110, 320), (1040, 320)], 4), 18.0, 3.0), 0.4, 1), M['blk']))
    p.append(mat(oloft('rt', ostep(1000, 1145, 330, 338, 20.0, 4, 1, 18.0, 334, 340), crown=0.85), M['mar']))
    p.append(mat(oloft('rt2', ostep(1010, 1135, 324, 330, 10.0, 2, 1, 9.0, 328, 334), crown=0.9), M['gm']))
    return J('Receiver', p)

# ------------------------------------------------------------------ maroon engraved upper shroud + crystal window + post
def build_shroud():
    p = []
    st = (ostep(400, 420, 268, 330, 26.0, 8, 2, 28.0, 262, 332) + ostep(420, 560, 262, 332, 28.0, 10, 2, 30.0, 246, 334)
          + ostep(560, 872, 246, 334, 30.0, 12, 2, 30.0, 244, 334))
    s = oloft('Shroud', st, crown=0.6, sh=0.5)
    through(s, rrect(475, 300, 560, 318, 9), ch=0.8, hw=60)
    p.append(mat(s, M['mar']))
    for sgn in (1, -1):
        fr = cprism('of', cp(rrect(467, 293, 568, 325, 14), 3), 1.4, 0.5, sgn * 29.8); cut(fr, cprism('oh', cp(rrect(475, 300, 560, 318, 9), 2), 4.0, 0.5, sgn * 29.8))
        p.append(mat(bevel(fr, 0.2, 1), M['gold']))
        p.append(PL([(405, 300), (440, 270), (870, 252), (870, 258), (446, 276), (411, 306)], sgn, 29.6, M['gold'], 1.0, 0.3))
        p.append(PL([(440, 326), (870, 326), (870, 331), (440, 331)], sgn, 30.0, M['gold'], 1.0, 0.3))
        p += medallion(640, 290, 26, sgn, 30.2, 5)
        p += medallion(770, 285, 22, sgn, 30.2, 6)
        p += filigree(575, 860, 270, 4, sgn * 30.6, 7 + (sgn > 0), 0.45, M['gold'])
        p += filigree(420, 470, 315, 5, sgn * 29.4, 9 + (sgn > 0), 0.4, M['gold'], 3)
        p += filigree(680, 860, 315, 3, sgn * 30.6, 11 + (sgn > 0), 0.4, M['gold'], 3)
        p += filigree(440, 600, 285, 4, sgn * 30.2, 61 + (sgn > 0), 0.55, M['gold'])
        for pts in ([(574, 252), (866, 248), (866, 300), (574, 306)], [(600, 304), (866, 302), (866, 326), (600, 328)]):
            o = [(pts[0][0] - 4, pts[0][1] - 4), (pts[1][0] + 2, pts[1][1] - 4), (pts[2][0] + 2, pts[2][1] + 3), (pts[3][0] - 4, pts[3][1] + 3)]
            fr = cprism('ff', cp(o, 2), 1.0, 0.3, sgn * 31.0); cut(fr, cprism('fh', cp(pts, 2), 3.0, 0.3, sgn * 31.0)); p.append(mat(bevel(fr, 0.15, 1), M['gold']))
        p += filigree(580, 700, 312, 4, sgn * 30.6, 63 + (sgn > 0), 0.4, M['gold'])
        p += filigree(800, 868, 300, 6, sgn * 30.6, 65 + (sgn > 0), 0.4, M['gold'])
        for (cx, cy) in ((700, 300), (830, 270)): p += medallion(cx, cy, 9, sgn, 30.2, 7)
    rl = oloft('tr', ostep(600, 866, 236, 246, 12.0, 3, 1, 12.0, 236, 246), crown=0.9)
    for x in range(608, 860, 16): cut(rl, gbox('tn', X(x + 8), X(x), -20.0, 20.0, Z(241), Z(234)))
    p.append(mat(rl, M['gm']))
    p.append(mat(oloft('sp', ostep(600, 866, 230, 236, 6.0, 2, 1, 6.0, 230, 236), crown=0.9), M['gold']))
    for sgn in (1, -1): p.append(mat(bevel(cprism('lg', cp([(570, 246), (868, 244), (868, 252), (570, 254)], 2), 4.0, 1.4, sgn * 22.0), 0.3, 1), M['mar']))
    p.append(mat(oloft('rg', ostep(430, 600, 258, 264, 16.0, 3, 1, 18.0, 244, 250), crown=0.9), M['gold']))
    p.append(mat(oloft('rd', ostep(440, 590, 252, 258, 9.0, 2, 1, 10.0, 238, 244), crown=0.9), M['mar']))
    for x in (630, 700, 770, 840):
        for sgn in (1, -1): p.append(mat(bevel(cyl('ts', P(x, 242), 1.8, *yy(sgn, 11.0, 13.4), 'Y', 8), 0.2, 1), M['gold']))
    for k in range(5): GP.append(mat(gbox('GlowTop', X(700 + k * 34), X(680 + k * 34), -6.0, 6.0, Z(334 + 3), Z(334)), M['fire']))
    # crystal cage: maroon post at the front + gold-engraved frame around the window + top bridge to the optic
    for sgn in (1, -1):
        p.append(mat(bevel(cprism('po', cp([(872, 244), (897, 244), (902, 420), (876, 420)], 3), 4.0, 1.2, sgn * 28.0), 0.3, 1), M['mar']))
        fr = cprism('cf', cp([(895, 268), (985, 268), (1010, 300), (985, 360), (895, 360)], 4), 2.0, 0.6, sgn * 28.0)
        cut(fr, cprism('ch', cp([(905, 278), (978, 278), (998, 302), (978, 350), (905, 350)], 3), 5.0, 0.6, sgn * 28.0))
        p.append(mat(bevel(fr, 0.3, 1), M['gold']))
        p += filigree(900, 1000, 262, 3, sgn * 28.0, 13 + (sgn > 0), 0.4, M['gold'], 3, False)
    p.append(mat(bevel(cprism('br', cp([(872, 240), (1045, 240), (1060, 262), (872, 262)], 4), 26.0, 4.0), 0.4, 1), M['mar']))
    for sgn in (1, -1): p += filigree(890, 1040, 251, 3, sgn * 26.4, 15 + (sgn > 0), 0.4, M['gold'], 3)
    for x in (1068, 1090): p.append(mat(bevel(cprism('rf', cp([(x, 262), (x + 12, 262), (x + 12, 330), (x, 330)], 2), 22.0, 2.0), 0.3, 1), M['blk']))
    return J('Shroud', p)

def build_crystal():
    """amber crystal in the window: faceted bipyramid + glowing core, turns slowly (SpinCrystal)"""
    c = Vector(P(945, 314)); p = []
    pts = []
    for k in range(6):
        a = k / 6 * 2 * math.pi; pts.append((math.cos(a), math.sin(a)))
    import bmesh
    bm = bmesh.new(); top = bm.verts.new((c.x, 0, c.y + 30)); bot = bm.verts.new((c.x, 0, c.y - 28))
    ring_v = [bm.verts.new((c.x + 24 * u, 22 * v, c.y + (5 if k % 2 else -5))) for k, (u, v) in enumerate(pts)]
    for k in range(6):
        j = (k + 1) % 6; bm.faces.new((top, ring_v[k], ring_v[j])); bm.faces.new((bot, ring_v[j], ring_v[k]))
    me = bpy.data.meshes.new('cr'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('cr', me); bpy.context.collection.objects.link(o)
    p.append(mat(o, M['amb']))
    p.append(mat(bevel(cyl('ca', P(945, 314), 3.0, -27.0, 27.0, 'Y', 10), 0.2, 1), M['gold']))
    return join('SpinCrystal', p)

def build_optic():
    p = []
    p.append(mat(bevel(cprism('om', cp([(900, 238), (1040, 238), (1040, 226), (900, 226)], 3), 16.0, 3.0), 0.4, 1), M['gm']))
    lb = cprism('lb', cp([(894, 196), (946, 196), (950, 228), (894, 228)], 6), 15.0, 3.0)
    p.append(mat(bevel(lb, 0.4, 1), M['blk']))
    hood = cprism('hd', cp([(944, 168), (1024, 164), (1044, 184), (1044, 228), (944, 228)], 12), 19.0, 5.0)
    through(hood, rrect(952, 182, 1000, 222, 6), ch=0.8, hw=40)
    p.append(mat(bevel(hood, 0.5, 1), M['bron']))
    for sgn in (1, -1):
        p += filigree(948, 1036, 176, 2, sgn * 19.2, 17 + (sgn > 0), 0.35, M['gold'], 3, False)
        fr = cprism('wf', cp(rrect(948, 178, 1004, 226, 8), 2), 1.0, 0.3, sgn * 19.0); cut(fr, cprism('wh', cp(rrect(952, 182, 1000, 222, 6), 2), 3.0, 0.3, sgn * 19.0))
        p.append(mat(bevel(fr, 0.15, 1), M['gold']))
        p += medallion(976, 172, 6, sgn, 19.0, 3)
        p.append(PL(rrect(1004, 190, 1036, 218, 4), sgn, 17.8, M['blk'], 1.0, 0.3))
        p.append(mat(bevel(cyl('kb', P(1020, 204), 6.0, *yy(sgn, 18.0, 21.0), 'Y', 14), 0.3, 1), M['blk']))
        p.append(glow(980, 1020, 212, sgn, 18.0, 1.2))
    GL.append(mat(gbox('OpticLens', X(1002), X(998), -14.0, 14.0, Z(220), Z(184)), M['lens']))
    GP.append(mat(bevel(plathe('ret', [(X(996.5), 4.0), (X(996.5), 5.6), (X(996.0), 5.6), (X(996.0), 4.0)], 12, Z(202)), 0.05, 1), M['fire']))
    return J('Optic', p)

# ------------------------------------------------------------------ handguard + underslung grenade
def build_fore():
    p = []
    f = oloft('Fore', ostep(400, 420, 437, 520, 26.0, 6, 8, 30.0, 434, 525) + ostep(420, 672, 434, 525, 30.0, 8, 10, 30.0, 434, 520), crown=0.7, sh=0.5)
    p.append(mat(f, M['mar']))
    for sgn in (1, -1):
        p.append(PL(rrect(470, 452, 668, 516, 10), sgn, 29.0, M['rub'], 2.2, 0.8))
        for k in range(6): p.append(mat(bevel(cprism('rr', cp(rrect(482 + k * 30, 458, 500 + k * 30, 510, 8), 1.5), 2.4, 0.8, sgn * 30.8), 0.3, 1), M['rub']))
        p.append(PL([(420, 440), (466, 440), (466, 520), (424, 524)], sgn, 30.4, M['mar'], 1.4, 0.5))
        p += filigree(426, 462, 480, 8, sgn * 32.0, 21 + (sgn > 0), 0.45, M['gold'], 3)
        p.append(PL([(420, 438), (466, 438), (466, 442), (420, 442)], sgn, 31.6, M['gold'], 0.8, 0.3))
        GP.append(glow(408, 440, 436, sgn, 30.4, 3))
        p.append(PL([(642, 440), (672, 440), (672, 520), (642, 520)], sgn, 30.4, M['mar'], 1.4, 0.5))
        p += filigree(646, 668, 480, 6, sgn * 32.0, 25 + (sgn > 0), 0.4, M['gold'], 3)
        p.append(PL([(470, 518), (668, 518), (668, 522), (470, 522)], sgn, 30.6, M['gold'], 0.8, 0.3))
    # underslung grenade: brass casing + copper band + faceted amber tip
    g = Z(478)
    p.append(mat(bevel(plathe('gr', [(X(412), 0), (X(412), 16.0), (X(372), 16.0), (X(366), 14.0), (X(360), 0)], 24, g), 0.4, 1), M['brass']))
    p.append(ring(372, 380, 17.0, M['cu'], z=478, lip=0.6)); p.append(ring(395, 400, 16.8, M['gold'], z=478, lip=0.5))
    p.append(mat(plathe('gt', [(X(366), 0), (X(366), 10.0), (X(352), 6.0), (X(338), 0)], 6, g), M['amb']))
    return J('Fore', p)

# ------------------------------------------------------------------ magwell plate, trigger guard, grip
def build_lower():
    p = []
    w = oloft('Lower', ostep(722, 740, 434, 494, 28.0, 6, 8, 32.0, 432, 498) + ostep(740, 935, 432, 498, 32.0, 8, 8, 30.0, 432, 486), crown=0.7, sh=0.5)
    p.append(mat(w, M['mar']))
    for sgn in (1, -1):
        p.append(PL([(745, 438), (930, 438), (930, 442), (745, 442)], sgn, 31.6, M['gold'], 0.8, 0.3))
        p += filigree(750, 925, 466, 7, sgn * 32.6, 31 + (sgn > 0), 0.5, M['gold'])
        p += filigree(750, 925, 486, 3, sgn * 32.0, 33 + (sgn > 0), 0.35, M['gold'], 3, False)
        p += filigree(750, 925, 450, 4, sgn * 32.6, 35 + (sgn > 0), 0.4, M['gold'])
        p.append(PL([(724, 492), (935, 482), (935, 488), (726, 498)], sgn, 31.0, M['gold'], 1.0, 0.3))
        p.append(scr(735, 460, sgn, 28.0, 33.0, 4.0, M['gold']))
    # trigger guard
    tg = cprism('tg', cp([(928, 462), (1004, 462), (1004, 528), (992, 552), (936, 552), (926, 530)], 6), 10.0, 2.8)
    through(tg, rrect(940, 472, 994, 540, 10), ch=0.5, hw=30)
    p.append(mat(bevel(tg, 0.4, 1), M['gm']))
    p.append(mat(bevel(cprism('tb', cp(rrect(955, 466, 985, 474, 3), 1), 10.0, 1.0), 0.3, 1), M['brass']))
    # raked carbon pistol grip with gold inlay outline
    gp = cprism('gp', cp([(978, 420), (1070, 420), (1088, 500), (1112, 584), (1120, 624), (1104, 644), (1040, 646), (1022, 612), (1018, 590), (1024, 570), (1004, 530), (990, 470)], 14), 18.0, 6.8)
    p.append(mat(bevel(gp, 0.6, 1), M['cf']))
    for sgn in (1, -1):
        o = [(1016, 500), (1056, 498), (1084, 590), (1080, 612), (1046, 614), (1034, 592)]
        fr = cprism('gi', cp(o, 3), 1.0, 0.3, sgn * 17.2); cut(fr, cprism('gh', cp([(1022, 506), (1052, 504), (1078, 590), (1074, 606), (1050, 608), (1040, 590)], 2), 3.0, 0.3, sgn * 17.2))
        p.append(mat(bevel(fr, 0.15, 1), M['gold']))
    return J('Lower', p)

TRG = [(958, 474), (972, 474), (978, 506), (968, 526), (960, 516), (963, 494)]

def build_mag():
    p = []
    m = oloft('Mag', [(X(760), Z(498), Z(706), 18.0, 4, 6), (X(925), Z(498), Z(712), 18.0, 4, 6)], crown=0.85, sh=0.5)
    p.append(mat(m, M['gm']))
    p.append(mat(bevel(cprism('mb', cp([(752, 700), (932, 704), (934, 724), (752, 722)], 4), 20.0, 3.0), 0.4, 1), M['blk']))
    for sgn in (1, -1):
        ep = cprism('ep', cp(rrect(810, 545, 880, 650, 6), 2), 1.2, 0.4, sgn * 18.0); p.append(mat(bevel(ep, 0.2, 1), M['blk']))
        fr = cprism('ef', cp(rrect(806, 541, 884, 654, 8), 2), 1.0, 0.3, sgn * 18.6); cut(fr, cprism('eh', cp(rrect(812, 547, 878, 648, 6), 2), 3.0, 0.3, sgn * 18.6))
        p.append(mat(bevel(fr, 0.15, 1), M['gold']))
        p += medallion(845, 595, 17, sgn, 19.0, 41)
        p.append(PL([(812, 664), (878, 664), (884, 694), (806, 694)], sgn, 18.0, M['gold'], 1.2, 0.4))
        for k in range(6): p.append(PL(rrect(892, 520 + k * 26, 916, 528 + k * 26, 3), sgn, 17.6, M['blk'], 0.8, 0.2))
        p.append(PL(rrect(770, 520, 800, 690, 6), sgn, 17.4, M['blk'], 1.0, 0.3))
        for k in range(5): p.append(PL(rrect(774, 530 + k * 30, 796, 546 + k * 30, 4), sgn, 18.4, M['gm'], 0.8, 0.3))
        p.append(PL([(760, 500), (925, 500), (925, 512), (760, 512)], sgn, 18.2, M['mar'], 1.0, 0.3))
        p += filigree(812, 878, 676, 3, sgn * 19.4, 43 + (sgn > 0), 0.35, M['blk'], 3, False)
    return J('Mag', p)

def build_handle():
    p = [mat(bevel(cprism('ch', cp(rrect(818, 340, 858, 352, 5), 2), 34.0, 2.5), 0.3, 1), M['cu'])]
    for sgn in (1, -1): p.append(mat(bevel(cyl('ck', P(852, 346), 5.0, *yy(sgn, 33.0, 38.0), 'Y', 12), 0.3, 1), M['gold']))
    return join('RecoilHandle', p)

# ------------------------------------------------------------------ skeleton stock
def build_stock():
    p = []
    bar = oloft('Stock', ostep(1122, 1150, 300, 372, 24.0, 8, 6, 26.0, 296, 372) + ostep(1150, 1280, 296, 372, 26.0, 10, 6, 24.0, 300, 368), crown=0.7, sh=0.5)
    p.append(mat(bar, M['mar']))
    for sgn in (1, -1):
        p.append(PL(rrect(1170, 302, 1270, 345, 8), sgn, 25.4, M['cf'], 1.6, 0.6))
        p.append(PL(rrect(1192, 314, 1250, 320, 3), sgn, 27.0, M['gold'], 0.8, 0.3))
        p.append(PL([(1160, 352), (1270, 352), (1276, 360), (1160, 362)], sgn, 25.4, M['gold'], 1.0, 0.3))
        p += filigree(1130, 1165, 335, 6, sgn * 26.4, 73 + (sgn > 0), 0.4, M['gold'], 3)
        p += filigree(1110, 1260, 590, 3, sgn * 12.4, 75 + (sgn > 0), 0.35, M['gold'], 3, False) if False else []
    p.append(mat(oloft('sk', ostep(1160, 1270, 290, 298, 10.0, 3, 1, 10.0, 292, 300), crown=0.9), M['cf']))
    p.append(mat(oloft('sg', ostep(1180, 1250, 284, 290, 3.0, 1, 1, 3.0, 286, 292), crown=0.9), M['gold']))
    bp = oloft('bp', ostep(1272, 1300, 300, 560, 24.0, 8, 8, 24.0, 300, 566) + ostep(1300, 1347, 300, 566, 24.0, 10, 10, 20.0, 306, 560), crown=0.7, sh=0.5)
    p.append(mat(bp, M['mar']))
    for sgn in (1, -1):
        p.append(PL([(1312, 320), (1340, 320), (1340, 550), (1312, 550)], sgn, 22.4, M['gold'], 1.4, 0.5))
        p.append(PL([(1318, 340), (1334, 340), (1334, 520), (1318, 520)], sgn, 23.6, M['blk'], 1.0, 0.3))
        for y in (380, 470): p.append(scr(1296, y, sgn, 22.0, 25.0, 3.4, M['gm']))
    p.append(mat(bevel(cprism('pad', cp([(1344, 296), (1356, 300), (1356, 566), (1344, 570)], 3), 20.0, 3.0), 0.4, 1), M['rub']))
    # maroon strut from the grip heel to the butt + carbon under-strut
    st = cprism('st', cp([(1070, 614), (1285, 520), (1290, 556), (1096, 652), (1072, 648)], 6), 12.0, 4.0)
    p.append(mat(bevel(st, 0.5, 1), M['mar']))
    for sgn in (1, -1):
        p.append(PL([(1100, 600), (1270, 540), (1272, 546), (1102, 606)], sgn, 12.2, M['gold'], 0.8, 0.3))
        p.append(scr(1270, 540, sgn, 10.0, 13.6, 3.0, M['gm']))
    # cheek riser link + rail
    p.append(mat(bevel(cprism('lk', cp([(1147, 372), (1220, 372), (1260, 388), (1240, 400), (1147, 396)], 4), 12.0, 3.0), 0.4, 1), M['gm']))
    for sgn in (1, -1): p.append(mat(bevel(cyl('lp', P(1250, 386), 5.0, *yy(sgn, 11.0, 14.0), 'Y', 12), 0.3, 1), M['brass']))
    return J('Stock', p)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Receiver'] = build_receiver(); O['Shroud'] = build_shroud(); O['SpinCrystal'] = build_crystal()
    O['Optic'] = build_optic(); O['Fore'] = build_fore(); O['Lower'] = build_lower(); O['Mag'] = build_mag()
    O['RecoilHandle'] = build_handle(); O['Stock'] = build_stock()
    O['GlowStrips'] = join('GlowStrips', GP)
    O['GlowLens'] = join('GlowLens', GL)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gold'])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(964, 490), 'Mag': P3(842, 500), 'SpinCrystal': P3(945, 314), 'RecoilHandle': P3(838, 346)})

run(build_all, 'bjx')
