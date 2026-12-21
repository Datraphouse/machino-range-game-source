# DELTA - Mythic bullpup burst rifle (ref sheet titles it an exotic burst rifle): brushed gunmetal, carry-handle frame with a cyan
# conduit, engraved X-glyph panels, cyan glow window with a sliding bolt, orange LED studs, ribbed under-tube with amber
# triangles, scope, long knurled suppressor with a cyan tip ring, bullpup mag behind the raked grip, cheek riser + butt pad.
# Ref: "Delta ref.jpg" left side profile, traced on refs/myth/dlt_gA/gB.png (x2 grid). Bore V 263. 0.6 mm/px.
# Moving parts: SpinSup (cyan suppressor ring), RecoilBolt (glowing bolt in the side window), PulseCore (cyan core), Mag, Trigger.
import os, math, random
from mathutils import Vector
GID, ASSETS, GLB = 'dlt', 'assets_leg_dlt', 'dlt.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 28, 263, 0.6
C0 = (-0.46, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx * 1.22, C0[1] + dy * 1.22, C0[2] + dz * 1.22)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Receiver', 'Handle', 'Optic', 'PulseCore', 'RecoilBolt', 'SpinSup'], 'lower': ['Lower', 'Fore', 'Trigger', 'Mag', 'Barrel'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(3):').replace('t = k / 8', 't = k / 3'))
BZ = 263

def materials():
    base_materials()
    M['gm'] = wornH('dlt_gm', '#80838a', '#6a6d73', metal=0.95, rough=0.3, wear='#8a8c94', edge=0.8, scratch=0.7, dirt=0.5, seed=18101)
    M['sil'] = wornH('dlt_sil', '#8a8c90', '#6e7074', metal=1.0, rough=0.3, wear='#d8d8de', edge=0.7, scratch=0.6, dirt=0.75, seed=18102)
    M['blk'] = wornH('dlt_blk', '#111114', '#0b0b0d', metal=0.6, rough=0.42, wear='#4a4c54', edge=0.7, scratch=0.5, dirt=0.4, seed=18103)
    M['gold'] = wornH('dlt_gold', '#a8884a', '#806630', metal=1.0, rough=0.28, wear='#e8d4a0', edge=0.6, dirt=0.4, seed=18104)
    M['brz'] = wornH('dlt_brz', '#3c3d41', '#303135', metal=1.0, rough=0.32, wear='#b8b0a0', edge=0.8, dirt=0.6, seed=18105)
    M['rub'] = wornH('dlt_rub', '#18181b', '#121214', metal=0.0, rough=0.7, wear='#404248', edge=0.6, dirt=0.4, seed=18106)
    M['tube'] = wornH('dlt_tube', '#3a1a70', '#2a1050', metal=0.2, rough=0.12, wear='#7a50c0', edge=0.3, dirt=0.1, seed=18107)
    energy('void', '#2ee6ff', 4.5)
    energy('core', '#60f4ff', 6.0)
    energy('lens', '#0c4a52', 0.8)
    energy('led', '#ffa020', 5.0)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m in (M['void'], M['core'], M['led']) else keep).append(o)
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


def chev(cx, cy, s, sgn, d, m=None):
    """amber triangle inlay (own design)"""
    return mat(bevel(cprism('tv', cp([(cx - 8 * s, cy - 6 * s), (cx + 8 * s, cy - 6 * s), (cx, cy + 7 * s)], 0.5), 1.0, 0.4, sgn * d), 0.1, 1), m or M['led'])

def xglyph(cx, cy, s, sgn, d, m=None):
    """engraved X sigil: two crossed bars inside a triangle border (own design)"""
    o = [frame([(cx - 18 * s, cy - 14 * s), (cx + 18 * s, cy - 14 * s), (cx, cy + 16 * s)], [(cx - 12 * s, cy - 10 * s), (cx + 12 * s, cy - 10 * s), (cx, cy + 9 * s)], sgn, d, m or M['sil'], 0.8)]
    o.append(wire([(cx - 8 * s, cy - 8 * s), (cx + 5 * s, cy + 5 * s)], sgn * (d + 0.4), m or M['sil'], 0.6, 3))
    o.append(wire([(cx + 8 * s, cy - 8 * s), (cx - 5 * s, cy + 5 * s)], sgn * (d + 0.4), m or M['sil'], 0.6, 3))
    return o

def led(x, y, sgn, d): return mat(bevel(cyl('ld', P(x, y), 2.2, *yy(sgn, d - 1.0, d + 1.0), 'Y', 10), 0.2, 1), M['led'])

# ------------------------------------------------------------------ suppressor + coupler
def build_barrel():
    p = []
    s = plathe('Barrel', [(X(45), 0), (X(45), 21.5), (X(50), 22.8), (X(355), 22.8), (X(360), 21.0), (X(360), 0)], 32, Z(BZ))
    cut(s, plathe('bo', [(X(40), 0), (X(40), 8.0), (X(80), 8.0), (X(80), 0)], 16, Z(BZ)))
    p.append(mat(bevel(s, 0.4, 1), M['blk']))
    for x0 in (225, 262, 300, 330): p.append(ring(x0, x0 + 22, 23.6, M['gm'], lip=0.6))
    for k in range(24):                                                       # knurl ridges on the rear grip zone
        a = k / 24 * 2 * math.pi; c, sn = math.cos(a), math.sin(a)
        p.append(mat(gbox('kn', X(352), X(228), 23.2 * c - 0.7, 23.2 * c + 0.7, Z(BZ) + 23.2 * sn - 0.7, Z(BZ) + 23.2 * sn + 0.7), M['gm']))
    for x in (140, 170): p.append(ring(x, x + 4, 23.2, M['gm'], lip=0.4))
    p.append(mat(bevel(plathe('cp', [(X(358), 0), (X(358), 15.0), (X(398), 15.0), (X(398), 0)], 24, Z(BZ)), 0.4, 1), M['brz']))
    p.append(ring(372, 388, 17.0, M['blk'], lip=0.6))
    return J('Barrel', p)

def build_sup_ring():
    p = [mat(bevel(plathe('SpinSup', [(X(28), 8.5), (X(28), 21.0), (X(32), 22.6), (X(46), 22.6), (X(46), 8.5)], 32, Z(BZ)), 0.3, 1), M['brz'])]
    for k in range(6):
        a = k / 6 * 2 * math.pi; c, sn = math.cos(a), math.sin(a)
        p.append(mat(gbox('sg', X(44), X(30), 22.4 * c - 3, 22.4 * c + 3, Z(BZ) + 22.4 * sn - 1.5, Z(BZ) + 22.4 * sn + 1.5), M['void']))
    return join('SpinSup', p)

# ------------------------------------------------------------------ receiver: front block, engraved side panels, glow window
def build_receiver():
    p = []
    st = (ostep(385, 420, 196, 332, 26.0, 8, 6, 30.0, 196, 332) + ostep(420, 890, 198, 300, 34.0, 10, 6, 34.0, 198, 300)
          + ostep(890, 910, 198, 300, 34.0, 10, 6, 30.0, 200, 300) + ostep(910, 1220, 200, 300, 32.0, 10, 6, 32.0, 204, 300))
    r = oloft('Receiver', st, crown=0.7, sh=0.5)
    pocket(r, rrect(790, 238, 880, 288, 22), 34.0, depth=7.0, sides=(1, -1), ch=0.6)       # glow window
    pocket(r, rrect(500, 252, 700, 272, 9), 34.0, depth=2.0, sides=(1, -1), ch=0.4)        # long slot
    p.append(mat(r, M['gm']))
    for sgn in (1, -1):
        p.append(frame(rrect(784, 232, 886, 294, 26), rrect(790, 238, 880, 288, 22), sgn, 34.0, M['sil'], 1.4))
        GP.append(pill(800, 830, 263, 8, sgn, 26.4, M['void']))
        p.append(PL([(420, 212), (880, 212), (880, 240), (420, 240)], sgn, 34.0, M['brz'], 1.2, 0.5))     # engraved band
        p += engrave(430, 216, 780, 236, sgn, 35.4, 3 + (sgn > 0), 1, 0.4)
        for x in (520, 640, 740): p += xglyph(x, 226, 0.45, sgn, 35.4)
        p.append(frame(rrect(438, 250, 488, 274, 11), rrect(444, 255, 482, 269, 7), sgn, 34.0, M['sil'], 1.0))
        for x in (744, 762): p.append(frame(rrect(x - 8, 254, x + 8, 272, 7), rrect(x - 5, 257, x + 5, 269, 4), sgn, 34.0, M['sil'], 1.0))
        for (x, y) in ((430, 224), (430, 290), (880, 224), (880, 290)): p.append(scr(x, y, sgn, 32.0, 35.4, 2.6, M['sil']))
        # rear receiver side: stepped slot plate, X glyph panel, triangle notch, LED row
        p.append(PL(rrect(960, 212, 1050, 238, 11), sgn, 30.6, M['brz'], 1.4, 0.5))
        p.append(frame(rrect(970, 217, 1040, 233, 8), rrect(975, 221, 1035, 229, 4), sgn, 32.0, M['sil'], 0.8))
        p += xglyph(1070, 226, 0.6, sgn, 31.0)
        p.append(PL([(1000, 250), (1100, 250), (1060, 290), (990, 290)], sgn, 30.6, M['brz'], 1.4, 0.5))
        p += xglyph(1040, 266, 0.5, sgn, 32.0)
        for x in (994, 1018, 1046): p.append(led(x, 318, sgn, 29.4))
        p.append(PL(rrect(980, 310, 1060, 326, 6), sgn, 28.6, M['blk'], 1.0, 0.4))
    for (a, b, t, hw) in ((920, 1090, 190, 18.0), (940, 1060, 184, 8.0), (430, 880, 192, 24.0), (500, 820, 186, 12.0), (1000, 1090, 194, 26.0), (1010, 1080, 188, 20.0), (1020, 1070, 182, 12.0), (386, 420, 192, 26.0), (390, 416, 186, 16.0)):
        p.append(mat(oloft('tr', ostep(a, b, t, t + 10, hw, 3, 1, hw, t, t + 10), crown=0.55), M['brz']))
    # dark front block (the suppressor coupler sits in it)
    p.append(mat(bevel(cprism('fb', cp([(385, 200), (420, 200), (420, 332), (385, 332)], 4), 30.0, 4.0), 0.4, 1), M['brz']))
    return J('Receiver', p)

def build_core():
    c = Vector(P(855, 263))
    import bmesh
    bm = bmesh.new(); a = bm.verts.new((c.x + 12, 0, c.y)); b = bm.verts.new((c.x - 12, 0, c.y))
    rg = [bm.verts.new((c.x, 28 * math.cos(k / 8 * 2 * math.pi), c.y + 11 * math.sin(k / 8 * 2 * math.pi))) for k in range(8)]
    for k in range(8):
        j = (k + 1) % 8; bm.faces.new((a, rg[k], rg[j])); bm.faces.new((b, rg[j], rg[k]))
    me = bpy.data.meshes.new('pc'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('pc', me); bpy.context.collection.objects.link(o)
    return join('PulseCore', [mat(o, M['core'])])

def build_bolt():
    p = [mat(bevel(cprism('bt', cp(rrect(812, 256, 850, 270, 6), 1.5), 3.0, 0.8, 27.0), 0.2, 1), M['blk'])]
    p.append(mat(bevel(cyl('bk', P(846, 263), 5.0, *yy(1, 27.0, 38.0), 'Y', 14), 0.3, 1), M['blk']))
    p.append(mat(bevel(cyl('bk2', P(846, 263), 5.4, *yy(1, 37.0, 39.0), 'Y', 14), 0.2, 1), M['void']))
    return join('RecoilBolt', [o for o in p if o.data.materials[0] != M['void']] + [p[-1]])

# ------------------------------------------------------------------ carry-handle frame with cyan conduit
def build_handle():
    p = []
    h = cprism('Handle', cp([(398, 200), (402, 140), (430, 116), (620, 112), (650, 104), (820, 100), (842, 112), (920, 140), (930, 200),
                             (900, 200), (880, 176), (800, 176), (800, 196), (470, 196), (462, 160), (430, 160), (428, 200)], 6), 16.0, 4.0)
    through(h, rrect(470, 150, 800, 192, 12), ch=0.8, hw=40)
    p.append(mat(bevel(h, 0.5, 1), M['gm']))
    for sgn in (1, -1):
        cond = [(420, 196), (420, 150), (440, 130), (620, 128), (650, 120), (800, 118), (830, 124), (842, 140)]
        GP.append(wire(cond, sgn * 16.6, M['void'], 1.8, 6))
        p.append(wire([(x, y + 6) for x, y in cond], sgn * 16.2, M['blk'], 1.2, 4))
        for k in range(3): GP.append(mat(gbox('gl', X(872 + k * 9), X(866 + k * 9), sgn * 16.0, sgn * 17.4, Z(140 + k * 8), Z(136 + k * 8)), M['void']))
        p += xglyph(632, 112, 0.35, sgn, 16.4)
        for (x, y) in ((414, 184), (838, 130), (912, 180), (860, 160)): p.append(scr(x, y, sgn, 14.0, 17.6, 2.4, M['sil']))
    p.append(mat(oloft('hs', ostep(430, 840, 104, 112, 10.0, 3, 1, 10.0, 96, 104), crown=0.55), M['brz']))
    p.append(mat(oloft('hs2', ostep(480, 640, 98, 104, 5.0, 1, 1, 5.0, 98, 104), crown=0.9), M['gm']))
    return J('Handle', p)

def build_optic():
    p = []
    p.append(mat(bevel(plathe('st', [(X(720), 0), (X(720), 28.0), (X(726), 30.5), (X(790), 30.5), (X(800), 20.0), (X(860), 20.0), (X(866), 32.0), (X(966), 32.0), (X(970), 29.0), (X(970), 0)], 32, Z(60)), 0.5, 1), M['gm']))
    for x0 in (740, 880, 930): p.append(ring(x0, x0 + 8, 33.0 if x0 > 800 else 31.6, M['gm'], z=60, lip=0.5))
    GP.append(ring(806, 812, 21.4, M['void'], z=60, lip=0.3)); GP.append(ring(846, 852, 21.4, M['void'], z=60, lip=0.3))
    for sgn in (1, -1): GP.append(mat(gbox('sl', X(912), X(896), sgn * 32.0, sgn * 33.0, Z(56), Z(64)), M['void']))
    p.append(mat(bevel(cyl('tt', (X(830), 0.0), 9.0, Z(34), Z(14), 'Z', 16), 0.4, 1), M['gm']))
    tt = cyl('tt2', (X(830), 0.0), 12.0, Z(16), Z(4), 'Z', 20); p.append(mat(bevel(tt, 0.4, 1), M['blk']))
    for sgn in (1, -1): p.append(mat(bevel(cyl('wd', P(830, 60), 9.0, *yy(sgn, 20.0, 30.0), 'Y', 16), 0.4, 1), M['blk']))
    for x in (780, 900):
        p.append(mat(bevel(cprism('mt', cp(rrect(x - 14, 84, x + 14, 106, 4), 2), 14.0, 3.0), 0.4, 1), M['gm']))
    GL.append(mat(plathe('OpticLens', [(X(722), 0), (X(722), 27.0), (X(724), 27.0), (X(724), 0)], 24, Z(60)), M['lens']))
    GL.append(mat(plathe('OpticLens2', [(X(968), 0), (X(968), 29.0), (X(970.5), 29.0), (X(970.5), 0)], 24, Z(60)), M['lens']))
    return J('Optic', p)

# ------------------------------------------------------------------ rail clamps + ribbed under-tube
def build_fore():
    p = []
    t = oloft('Fore', ostep(456, 470, 330, 420, 22.0, 8, 10, 25.0, 328, 422) + ostep(470, 1000, 328, 422, 25.0, 10, 12, 24.0, 330, 418), crown=0.7, sh=0.5)
    p.append(mat(t, M['blk']))
    for sgn in (1, -1):
        for k in range(8):
            x = 480 + k * 64
            p.append(mat(bevel(cprism('rb', cp(rrect(x, 334, x + 50, 412, 8), 2), 1.6, 0.6, sgn * 24.6), 0.2, 1), M['rub']))
            p.append(frame([(x + 10, 350), (x + 40, 350), (x + 25, 374)], [(x + 15, 353), (x + 35, 353), (x + 25, 368)], sgn, 26.0, M['gm'], 0.8))
            p.append(chev(x + 25, 360, 0.85, sgn, 26.2))
        for x in (920, 940): p.append(led(x, 372, sgn, 25.2))
    for (a, b) in ((480, 560), (680, 760)):                     # rail clamps
        c = cprism('cl', cp([(a, 292), (b, 292), (b - 8, 334), (a + 8, 334)], 4), 33.0, 4.0)
        p.append(mat(bevel(c, 0.4, 1), M['gm']))
        for sgn in (1, -1): p.append(scr((a + b) / 2, 318, sgn, 31.0, 35.0, 4.0, M['blk']))
    # front lower block
    p.append(mat(bevel(cprism('lb', cp([(396, 332), (460, 332), (460, 420), (440, 430), (398, 430)], 4), 27.0, 4.0), 0.4, 1), M['gm']))
    for sgn in (1, -1): p.append(led(410, 414, sgn, 26.0))
    return J('Fore', p)

# ------------------------------------------------------------------ trigger guard + raked grip
def build_lower():
    p = []
    p.append(mat(oloft('Lower', ostep(900, 920, 300, 336, 26.0, 6, 6, 28.0, 300, 340) + ostep(920, 1220, 300, 340, 28.0, 6, 6, 28.0, 300, 340), crown=0.7, sh=0.5), M['gm']))
    tg = cprism('tg', cp([(900, 334), (1060, 334), (1060, 380), (1040, 408), (980, 412), (940, 404), (906, 360)], 6), 9.0, 2.5)
    through(tg, [(930, 344), (1040, 344), (1040, 378), (1024, 398), (980, 400), (948, 392), (930, 366)], ch=0.5, hw=30)
    p.append(mat(bevel(tg, 0.4, 1), M['gm']))
    G = [(1070, 336), (1170, 336), (1176, 380), (1196, 440), (1210, 500), (1200, 526), (1150, 534), (1126, 512), (1112, 470), (1090, 420), (1078, 380)]
    gp = cprism('gp', cp(G, 14), 20.0, 8.0)
    for (x, y) in ((1088, 418), (1104, 458), (1118, 496)): cut(gp, cyl('fg', P(x - 10, y), 8.0, -40.0, 40.0, 'Y', 16))
    p.append(mat(bevel(gp, 0.7, 1), M['rub']))
    for sgn in (1, -1):
        pan = [(1110, 380), (1160, 380), (1180, 440), (1190, 494), (1162, 500), (1138, 460), (1120, 420)]
        p.append(PL(pan, sgn, 19.0, M['blk'], 2.0, 0.8))
        for k in range(5):
            for j in range(3):
                p.append(mat(bevel(cyl('st', P(1132 + k * 9 + j * 6, 396 + k * 22 + j * 8), 1.6, *yy(sgn, 20.0, 21.6), 'Y', 6), 0.2, 1), M['rub']))
    p.append(mat(bevel(cprism('gc', cp([(1146, 526), (1206, 518), (1214, 532), (1150, 544)], 3), 21.0, 4.0), 0.4, 1), M['blk']))
    return J('Lower', p)

TRG = [(1022, 334), (1034, 334), (1040, 360), (1032, 386), (1026, 376), (1028, 352)]

def build_mag():
    p = []
    m = cprism('Mag', cp([(1236, 400), (1322, 400), (1330, 470), (1340, 540), (1256, 546), (1244, 470)], 4), 16.0, 3.5)
    p.append(mat(bevel(m, 0.4, 1), M['blk']))
    p.append(mat(bevel(cprism('mb', cp([(1248, 540), (1346, 534), (1352, 556), (1250, 562)], 3), 18.0, 3.0), 0.4, 1), M['gm']))
    for sgn in (1, -1):
        for k in range(5): p.append(PL(rrect(1256 + k * 1.2, 416 + k * 24, 1316 + k * 1.6, 428 + k * 24, 4), sgn, 15.6, M['brz'], 1.0, 0.3))
        p.append(PL(rrect(1300, 420, 1316, 520, 6), sgn, 16.0, M['gm'], 0.8, 0.3))
        for y in (440, 470, 500): p.append(scr(1308, y, sgn, 15.0, 17.6, 2.4, M['blk']))
    return J('Mag', p)

# ------------------------------------------------------------------ bullpup stock: cheek riser, mag well body, butt
def build_stock():
    p = []
    ch = oloft('Stock', ostep(1090, 1120, 170, 210, 20.0, 8, 4, 24.0, 150, 214) + ostep(1120, 1330, 150, 214, 24.0, 10, 4, 25.0, 136, 214)
               + ostep(1330, 1410, 136, 214, 25.0, 10, 4, 22.0, 150, 214), crown=0.55, sh=0.5)
    p.append(mat(ch, M['gm']))
    body = oloft('sb', ostep(1220, 1240, 214, 396, 26.0, 6, 8, 31.0, 214, 404) + ostep(1240, 1420, 214, 404, 31.0, 8, 10, 30.0, 214, 404), crown=0.7, sh=0.5)
    pocket(body, rrect(1240, 330, 1400, 390, 10), 31.0, depth=4.0, sides=(1, -1), ch=0.6)
    p.append(mat(body, M['gm']))
    for sgn in (1, -1):
        p.append(PL([(1130, 172), (1330, 166), (1330, 176), (1130, 180)], sgn, 24.4, M['brz'], 1.2, 0.5))
        p += engrave(1140, 182, 1320, 204, sgn, 24.0, 41 + (sgn > 0), 1, 0.38)
        for k in range(4): p.append(wire([(1330 + k * 10, 168), (1318 + k * 10, 204)], sgn * 24.4, M['sil'], 0.6, 3))
        p.append(frame(rrect(1360, 168, 1400, 200, 12), rrect(1366, 174, 1394, 194, 8), sgn, 22.6, M['sil'], 1.2))
        p += xglyph(1320, 248, 1.0, sgn, 30.4)
        p.append(PL([(1250, 230), (1410, 230), (1410, 236), (1250, 236)], sgn, 30.2, M['brz'], 0.8, 0.3))
        p.append(PL([(1250, 300), (1300, 300), (1320, 316), (1410, 316), (1410, 322), (1250, 322)], sgn, 30.0, M['brz'], 1.0, 0.4))
        p.append(mat(bevel(cyl('bt', P(1386, 370), 10.0, *yy(sgn, 27.0, 30.6), 'Y', 18), 0.4, 1), M['gm']))
        p.append(mat(bevel(cyl('bt2', P(1386, 370), 5.0, *yy(sgn, 29.0, 31.2), 'Y', 14), 0.3, 1), M['sil']))
    # connector + butt plate + rubber pad
    p.append(mat(bevel(cprism('cn', cp(rrect(1406, 184, 1476, 240, 8), 3), 16.0, 4.0), 0.4, 1), M['brz']))
    p.append(mat(bevel(cprism('bp', cp([(1470, 160), (1500, 156), (1500, 420), (1470, 416)], 6), 34.0, 6.0), 0.5, 1), M['gm']))
    p.append(mat(bevel(cprism('pd', cp([(1500, 154), (1560, 160), (1560, 416), (1500, 422)], 10), 33.0, 8.0), 0.5, 1), M['rub']))
    for sgn in (1, -1):
        for y in range(180, 400, 24): p.append(PL(rrect(1510, y, 1552, y + 10, 4), sgn, 32.4, M['blk'], 1.0, 0.3))
    p.append(mat(bevel(cprism('bc', cp(rrect(1466, 146, 1562, 160, 4), 2), 20.0, 3.0), 0.3, 1), M['brz']))
    for (a, b, t, hw) in ((1140, 1320, 128, 14.0), (1180, 1290, 122, 8.0)):
        p.append(mat(oloft('tc', ostep(a, b, t, t + 10, hw, 3, 1, hw, t + 8 if a > 1150 else t + 6, t + 16), crown=0.55), M['brz']))
    return J('Stock', p)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['SpinSup'] = build_sup_ring(); O['Receiver'] = build_receiver(); O['PulseCore'] = build_core()
    O['RecoilBolt'] = build_bolt(); O['Handle'] = build_handle(); O['Optic'] = build_optic(); O['Fore'] = build_fore()
    O['Lower'] = build_lower(); O['Mag'] = build_mag(); O['Stock'] = build_stock()
    O['GlowStrips'] = join('GlowStrips', GP)
    O['GlowLens'] = join('GlowLens', GL)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gm'])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(1028, 340), 'Mag': P3(1280, 402), 'PulseCore': P3(855, 263), 'RecoilBolt': P3(830, 263), 'SpinSup': P3(37, 263)})

run(build_all, 'dlt')
