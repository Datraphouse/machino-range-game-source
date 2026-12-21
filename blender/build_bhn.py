# BLACK HUNTER - Mythic void rifle: blackened gunmetal with engraved silver panels, purple void glow tubes arcing from the
# receiver into the stock, fox emblem, oval void core window, red-dot optic, angled grip + raked mag.
# Ref: "Black Hunter ref.jpg" left side profile (muzzle left), traced on refs/myth/bhn_gA/gB.png (x1.6 grid). Bore V 160.
#  muzzle 12-65; railed front tube 65-195; engraved sleeve 195-300; main shroud 300-900 (glow pills 350-420 / 510-570,
#  fox emblem 790); under rail 570-830; top rod 470-870 with two clamps; receiver 880-1180 (oval core 930-1000);
#  red dot 950-1080; twin void tubes 1150 -> 1475; skeleton stock frame 1170-1450 + butt 1460-1590; grip 1000-1180; mag 1200-1350.
# Moving parts: PulseCore (void core in the oval window), RecoilBolt (side charging bolt), SpinRing (void ring on the top rod),
# Mag, Trigger. 0.665 mm/px.
import os, math, random
from mathutils import Vector
GID, ASSETS, GLB = 'bhn', 'assets_leg_bhn', 'bhn.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 12, 160, 0.665
C0 = (-0.52, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx * 1.22, C0[1] + dy * 1.22, C0[2] + dz * 1.22)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Receiver', 'Shroud', 'Optic', 'PulseCore', 'RecoilBolt', 'SpinRing'], 'lower': ['Lower', 'Fore', 'Trigger', 'Mag', 'Barrel'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(3):').replace('t = k / 8', 't = k / 3'))
BZ = 160

def materials():
    base_materials()
    M['gm'] = wornH('bhn_gm', '#26272b', '#1c1d20', metal=0.9, rough=0.36, wear='#8a8c94', edge=0.8, scratch=0.7, dirt=0.5, seed=18101)
    M['sil'] = wornH('bhn_sil', '#7c7c80', '#5a5a60', metal=1.0, rough=0.3, wear='#d8d8de', edge=0.7, scratch=0.6, dirt=0.75, seed=18102)
    M['blk'] = wornH('bhn_blk', '#111114', '#0b0b0d', metal=0.6, rough=0.42, wear='#4a4c54', edge=0.7, scratch=0.5, dirt=0.4, seed=18103)
    M['gold'] = wornH('bhn_gold', '#a8884a', '#806630', metal=1.0, rough=0.28, wear='#e8d4a0', edge=0.6, dirt=0.4, seed=18104)
    M['brz'] = wornH('bhn_brz', '#56565c', '#424248', metal=1.0, rough=0.32, wear='#b8b0a0', edge=0.8, dirt=0.6, seed=18105)
    M['rub'] = wornH('bhn_rub', '#18181b', '#121214', metal=0.0, rough=0.7, wear='#404248', edge=0.6, dirt=0.4, seed=18106)
    M['tube'] = wornH('bhn_tube', '#3a1a70', '#2a1050', metal=0.2, rough=0.12, wear='#7a50c0', edge=0.3, dirt=0.1, seed=18107)
    energy('void', '#6a40ff', 4.5)
    energy('core', '#b070ff', 6.0)
    energy('lens', '#c02040', 3.0)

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

# ------------------------------------------------------------------ muzzle, railed front tube, engraved sleeve
def build_barrel():
    p = []
    m = plathe('Barrel', [(X(12), 0), (X(12), 11.0), (X(16), 12.6), (X(65), 12.6), (X(65), 0)], 28, Z(BZ))
    cut(m, plathe('bo', [(X(8), 0), (X(8), 5.5), (X(40), 5.5), (X(40), 0)], 16, Z(BZ)))
    p.append(mat(bevel(m, 0.4, 1), M['blk']))
    for x in (24, 36, 48): p.append(ring(x, x + 5, 13.4, M['gm'], lip=0.4))
    t = plathe('ft', [(X(62), 0), (X(62), 15.0), (X(66), 16.8), (X(198), 16.8), (X(198), 0)], 32, Z(BZ))
    p.append(mat(bevel(t, 0.4, 1), M['gm']))
    # top rail over the front tube with slots
    rl = oloft('rl', ostep(65, 196, 116, 140, 9.0, 3, 2, 9.0, 116, 140), crown=0.8)
    for x in range(80, 186, 26): through(rl, rrect(x, 124, x + 18, 130, 2), ch=0.3, hw=20)
    p.append(mat(rl, M['blk']))
    for sgn in (1, -1):
        p.append(PL(rrect(70, 146, 190, 152, 2), sgn, 16.0, M['blk'], 1.0, 0.4))
        for x in (100, 150): p.append(scr(x, 170, sgn, 14.0, 17.6, 2.2, M['sil']))
    # engraved sleeve 195-300 (silver, chamfered, spade badge)
    sl = oloft('sl', ostep(195, 210, 108, 214, 28.0, 10, 10, 31.0, 104, 216) + ostep(210, 300, 104, 216, 31.0, 12, 12, 30.0, 106, 214), crown=0.7, sh=0.5)
    p.append(mat(sl, M['brz']))
    for sgn in (1, -1):
        p.append(frame(rrect(212, 112, 292, 208, 8), rrect(218, 118, 286, 202, 6), sgn, 30.4, M['sil']))
        p += engrave(222, 120, 236, 200, sgn, 31.0, 3 + (sgn > 0), 5, 0.35)
        p += engrave(264, 120, 282, 200, sgn, 31.0, 5 + (sgn > 0), 5, 0.35)
        p += engrave(236, 120, 264, 142, sgn, 31.0, 7 + (sgn > 0), 1, 0.35)
        p += engrave(236, 186, 264, 200, sgn, 31.0, 9 + (sgn > 0), 1, 0.35)
        p.append(mat(bevel(cprism('sp', cp([(250, 148), (262, 160), (250, 176), (238, 160)], 1), 1.4, 0.4, sgn * 31.0), 0.1, 1), M['sil']))
        p.append(mat(bevel(cprism('sq', cp([(247, 170), (253, 170), (256, 182), (244, 182)], 0.5), 1.4, 0.4, sgn * 31.0), 0.1, 1), M['sil']))
    p.append(mat(oloft('sr', ostep(200, 296, 98, 106, 16.0, 4, 1, 16.0, 98, 106), crown=0.85), M['gm']))
    return J('Barrel', p)

# ------------------------------------------------------------------ main shroud 300-900
def build_shroud():
    p = []
    st = (ostep(300, 320, 110, 214, 27.0, 8, 8, 28.0, 108, 214) + ostep(320, 570, 108, 214, 28.0, 10, 8, 28.0, 108, 212)
          + ostep(570, 900, 108, 200, 28.0, 10, 6, 29.0, 106, 196))
    s = oloft('Shroud', st, crown=0.65, sh=0.5)
    for (a, b, y, h) in ((350, 420, 151, 11), (510, 570, 189, 9)):
        pocket(s, rrect(a, y - h, b, y + h, h - 1), 28.0, depth=5.0, sides=(1, -1), ch=0.6)
    through(s, rrect(600, 176, 760, 186, 4), ch=0.5, hw=60)   # long dark slot under the emblem line
    p.append(mat(s, M['gm']))
    # lower spine (black) running under the shroud
    p.append(mat(oloft('spn', ostep(300, 900, 176, 198, 30.0, 3, 3, 30.0, 176, 198), crown=0.7), M['blk']))
    for sgn in (1, -1):
        for (a, b, y, h) in ((350, 420, 151, 9), (510, 570, 189, 7)): GP.append(pill(a + 4, b - 4, y, h, sgn, 24.4))
        for (a, b, y, h) in ((350, 420, 151, 11), (510, 570, 189, 9)): p.append(frame(rrect(a - 4, y - h - 4, b + 4, y + h + 4, h + 3), rrect(a, y - h, b, y + h, h - 1), sgn, 28.2, M['sil']))
        # silver engraved band along the top with a curling scroll, sleek bone-silver blade panel 380-470
        p.append(PL([(300, 112), (900, 110), (900, 124), (300, 126)], sgn, 28.6, M['sil'], 1.2, 0.4))
        p += scroll(310, 880, 118, 3, sgn * 30.0, 11 + (sgn > 0), 0.4, M['gm'], 3, False)
        p.append(PL([(330, 140), (470, 128), (484, 134), (470, 142), (340, 146)], sgn, 28.8, M['sil'], 1.6, 0.6))
        p += scroll(450, 600, 166, 5, sgn * 29.4, 13 + (sgn > 0), 0.5)
        p += engrave(306, 168, 340, 196, sgn, 28.6, 17 + (sgn > 0), 2, 0.38)
        p += engrave(430, 180, 500, 198, sgn, 28.6, 19 + (sgn > 0), 1, 0.38)
        # sleek bevelled side plate 600-880 with gold inlay
        p.append(PL([(600, 130), (870, 128), (880, 150), (870, 172), (600, 170), (590, 150)], sgn, 28.6, M['blk'], 1.4, 0.6))
        p.append(PL([(610, 134), (860, 132), (860, 135), (610, 137)], sgn, 30.2, M['gold'], 0.6, 0.2))
        p.append(PL([(610, 165), (860, 167), (860, 170), (610, 168)], sgn, 30.2, M['gold'], 0.6, 0.2))
        p += scroll(640, 750, 150, 4, sgn * 30.4, 15 + (sgn > 0), 0.4)
        p += fox(795, 150, 0.95, sgn, 30.0)
        GP.append(pill(700, 880, 191, 2.5, sgn, 30.2))
        for x in (320, 580, 890): p.append(scr(x, 190, sgn, 28.0, 31.4, 2.6, M['sil']))
    # top rod with two clamps (+ ring spinning on it is its own part)
    p.append(mat(bevel(plathe('rod', [(X(470), 0), (X(470), 5.0), (X(872), 5.0), (X(872), 0)], 16, Z(88)), 0.3, 1), M['blk']))
    for x in (468, 532):
        c = cprism('cl', cp([(x, 74), (x + 22, 74), (x + 22, 124), (x, 124)], 3), 10.0, 2.0)
        p.append(mat(bevel(c, 0.3, 1), M['sil']))
        for sgn in (1, -1): p += scroll(x + 4, x + 18, 100, 4, sgn * 10.4, 21 + x, 0.35, M['gm'], 3, False)
    p.append(mat(bevel(cprism('rp', cp([(860, 80), (884, 80), (884, 110), (860, 110)], 3), 9.0, 2.0), 0.3, 1), M['gm']))
    return J('Shroud', p)

def build_spin_ring():
    p = [mat(bevel(plathe('SpinRing', [(X(690), 5.4), (X(690), 9.0), (X(694), 10.4), (X(712), 10.4), (X(716), 9.0), (X(716), 5.4)], 8, Z(88)), 0.3, 1), M['sil'])]
    for k in range(4):
        a = k / 4 * 2 * math.pi + 0.4
        p.append(mat(gbox('rgl', X(714), X(692), -1.0, 1.0, Z(88) + 10.2 * math.sin(a) - 1, Z(88) + 10.2 * math.sin(a) + 1), M['void']))
        p[-1].location.y = 10.2 * math.cos(a)
    return join('SpinRing', p)

# ------------------------------------------------------------------ under rail / foregrip area 570-830
def build_fore():
    p = []
    f = oloft('Fore', ostep(570, 590, 198, 228, 22.0, 6, 6, 25.0, 198, 232) + ostep(590, 830, 198, 232, 25.0, 6, 8, 24.0, 198, 230), crown=0.7, sh=0.5)
    p.append(mat(f, M['blk']))
    for sgn in (1, -1):
        p.append(PL(rrect(600, 206, 820, 226, 6), sgn, 24.0, M['rub'], 1.6, 0.6))
        for k in range(10): p.append(mat(bevel(cprism('rr', cp(rrect(606 + k * 21, 208, 618 + k * 21, 224, 4), 1), 1.4, 0.5, sgn * 25.6), 0.2, 1), M['rub']))
    p.append(mat(oloft('fb', ostep(580, 826, 230, 238, 14.0, 3, 1, 14.0, 230, 238), crown=0.85), M['gm']))
    return J('Fore', p)

# ------------------------------------------------------------------ receiver 880-1180 + oval core window
def build_receiver():
    p = []
    st = (ostep(880, 900, 74, 196, 28.0, 10, 8, 31.0, 70, 196) + ostep(900, 1120, 70, 196, 31.0, 12, 8, 31.0, 70, 190)
          + ostep(1120, 1180, 70, 190, 31.0, 12, 8, 28.0, 80, 186))
    r = oloft('Receiver', st, crown=0.7, sh=0.5)
    pocket(r, EYE(965, 106, 42, 13), 31.0, depth=8.0, sides=(1, -1), ch=0.6)
    p.append(mat(r, M['brz']))
    for sgn in (1, -1):
        # engraved silver plates: front cartouche, rear triangle sigil panel, lower band
        p.append(frame(EYE(965, 106, 54, 20), EYE(965, 106, 42, 13), sgn, 31.0, M['sil'], 1.4))
        p.append(PL(rrect(1030, 78, 1170, 140, 6), sgn, 30.6, M['sil'], 1.4, 0.5))
        for (a, b) in ((1040, 1090), (1100, 1160)):
            cx = (a + b) / 2
            p.append(frame([(a, 86), (b, 86), (cx, 132)], [(a + 7, 90), (b - 7, 90), (cx, 124)], sgn, 32.0, M['gm'], 0.8))
            p.append(wire([(cx, 92), (cx, 116)], sgn * 32.4, M['gm'], 0.5, 3))
        p += engrave(896, 128, 1026, 154, sgn, 31.6, 31 + (sgn > 0), 2, 0.4)
        p += engrave(1034, 142, 1168, 154, sgn, 31.6, 35 + (sgn > 0), 1, 0.35)
        p += engrave(1016, 80, 1028, 126, sgn, 31.6, 37 + (sgn > 0), 3, 0.3)
        p += engrave(896, 177, 1176, 184, sgn, 31.4, 39 + (sgn > 0), 1, 0.35)
        p += scroll(1030, 1170, 152, 4, sgn * 31.6, 33 + (sgn > 0), 0.45)
        p.append(PL([(890, 160), (1180, 156), (1180, 170), (890, 174)], sgn, 31.0, M['blk'], 1.4, 0.5))
        GP.append(pill(900, 1060, 167, 2.0, sgn, 32.0))
        p.append(PL([(940, 176), (1080, 150), (1086, 154), (946, 182)], sgn, 32.6, M['gold'], 0.8, 0.3))   # gold diagonal inlay
        for (x, y) in ((906, 182), (1166, 92), (1166, 176)): p.append(scr(x, y, sgn, 26.0, 32.6, 2.6, M['sil']))
    # top deck + rear hump the tubes come out of
    p.append(mat(oloft('td', ostep(900, 1150, 64, 72, 20.0, 4, 1, 20.0, 64, 72), crown=0.85), M['gm']))
    p.append(mat(bevel(cprism('hm', cp([(1120, 66), (1170, 66), (1186, 86), (1186, 140), (1120, 140)], 6), 26.0, 4.0), 0.4, 1), M['gm']))
    # bolt channel (bolt is its own part)
    for sgn in (-1,): p.append(PL(rrect(960, 136, 1110, 148, 5), sgn, 30.4, M['blk'], 1.6, 0.6))
    return J('Receiver', p)

def build_core():
    """PulseCore: faceted void crystal in the oval window"""
    c = Vector(P(965, 106)); p = []
    import bmesh
    bm = bmesh.new()
    a = bm.verts.new((c.x + 24, 0, c.y)); b = bm.verts.new((c.x - 24, 0, c.y))
    rg = [bm.verts.new((c.x + (6 if k % 2 else -6), 26 * math.cos(k / 6 * 2 * math.pi), c.y + 6 * math.sin(k / 6 * 2 * math.pi))) for k in range(6)]
    for k in range(6):
        j = (k + 1) % 6; bm.faces.new((a, rg[k], rg[j])); bm.faces.new((b, rg[j], rg[k]))
    me = bpy.data.meshes.new('pc'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('pc', me); bpy.context.collection.objects.link(o)
    p.append(mat(o, M['core']))
    return join('PulseCore', p)

def build_bolt():
    p = [mat(bevel(cprism('bt', cp(rrect(1040, 137, 1100, 147, 4), 1.5), 3.0, 0.8, -32.0), 0.2, 1), M['sil'])]
    p.append(mat(bevel(cyl('bk', P(1046, 142), 5.0, *yy(-1, 32.0, 40.0), 'Y', 14), 0.3, 1), M['blk']))
    p.append(mat(bevel(cyl('bk2', P(1046, 142), 3.0, *yy(-1, 39.0, 41.0), 'Y', 12), 0.2, 1), M['sil']))
    return join('RecoilBolt', p)

def build_optic():
    p = []
    p.append(mat(bevel(cprism('om', cp([(950, 66), (1080, 66), (1080, 56), (950, 56)], 3), 14.0, 3.0), 0.4, 1), M['blk']))
    hood = cprism('hd', cp([(968, 22), (990, 8), (1050, 8), (1070, 22), (1074, 56), (962, 56)], 6), 17.0, 4.0)
    through(hood, rrect(988, 18, 1052, 50, 6), ch=0.8, hw=40)
    p.append(mat(bevel(hood, 0.5, 1), M['blk']))
    for sgn in (1, -1):
        p.append(frame(rrect(984, 14, 1056, 54, 8), rrect(988, 18, 1052, 50, 6), sgn, 17.0, M['gm']))
        p.append(mat(bevel(cyl('kb', P(1062, 38), 5.0, *yy(sgn, 16.0, 19.0), 'Y', 14), 0.3, 1), M['gm']))
        for x in (960, 1068): p.append(scr(x, 61, sgn, 13.0, 15.6, 2.0, M['sil']))
    GL.append(mat(gbox('OpticLens', X(1022), X(1018), -13.0, 13.0, Z(50), Z(18)), M['lens']))
    GP.append(mat(bevel(plathe('ret', [(X(1018.2), 1.4), (X(1018.2), 2.6), (X(1017.6), 2.6), (X(1017.6), 1.4)], 12, Z(34)), 0.05, 1), M['void']))
    return J('Optic', p)

# ------------------------------------------------------------------ grip + frame + trigger guard
def build_lower():
    p = []
    # receiver underside block the grip hangs from
    p.append(mat(oloft('Lower', ostep(990, 1010, 186, 206, 24.0, 6, 6, 26.0, 186, 210) + ostep(1010, 1290, 186, 210, 26.0, 6, 6, 26.0, 176, 196), crown=0.7, sh=0.5), M['gm']))
    # sculpted angled grip (front strap concave, finger notch, flared heel)
    G = [(1044, 190), (1142, 190), (1160, 240), (1178, 298), (1188, 338), (1182, 366), (1152, 376), (1124, 360), (1090, 320), (1064, 280), (1050, 240), (1038, 212)]
    gp = cprism('gp', cp(G, 14), 22.0, 9.0)                      # thick core, big chamfer -> rounded section
    p.append(mat(bevel(gp, 0.8, 1), M['brz']))
    # palm swell: narrower second layer standing proud (layered, not one extrusion)
    sw = [(1060, 204), (1130, 204), (1150, 252), (1168, 310), (1170, 350), (1150, 360), (1102, 318), (1074, 274), (1060, 236)]
    p.append(mat(bevel(cprism('sw', cp(sw, 12), 25.5, 8.0), 0.6, 1), M['brz']))
    for sgn in (1, -1):
        # hollowed dark palm recess like the ref's scooped grip
        p.append(PL([(1088, 238), (1118, 228), (1140, 280), (1152, 328), (1138, 338), (1106, 300)], sgn, 24.2, M['blk'], 2.2, 1.0))
        p.append(wire([(1060, 204), (1130, 204), (1150, 252), (1168, 310), (1170, 350)], sgn * 23.0, M['sil'], 0.7, 4))
        for (x, y, r) in ((1094, 226, 8.0), (1146, 318, 6.5)):
            p.append(mat(bevel(cyl('tb', P(x, y), r, *yy(sgn, 20.0, 27.0), 'Y', 18), 0.6, 1), M['gm']))
            p.append(mat(bevel(cyl('tb2', P(x, y), r * 0.5, *yy(sgn, 26.5, 28.0), 'Y', 14), 0.3, 1), M['sil']))
    # flared heel cap
    p.append(mat(bevel(cprism('hc', cp([(1124, 362), (1184, 360), (1196, 340), (1202, 356), (1188, 386), (1130, 384)], 4), 22.0, 6.0), 0.5, 1), M['gm']))
    # skeleton frame triangle (behind the grip) carrying the DARK HUNTER plate, merges into the stock
    fr = cprism('tf', cp([(1090, 172), (1300, 140), (1310, 250), (1290, 300), (1226, 330), (1186, 320)], 8), 22.0, 4.5)
    through(fr, [(1166, 196), (1262, 170), (1194, 288)], ch=0.8, hw=40)
    p.append(mat(bevel(fr, 0.5, 1), M['brz']))
    for sgn in (1, -1):
        p.append(PL(rrect(1206, 182, 1300, 204, 6), sgn, 22.4, M['blk'], 1.4, 0.5))
        p.append(text_plate('DARK HUNTER', 1253, 194, 13, sgn, 23.4, M['sil'], 0.6))
        p += engrave(1200, 208, 1300, 252, sgn, 22.6, 41 + (sgn > 0), 3, 0.4)
        for (x, y) in ((1220, 260), (1250, 280)): p.append(mat(bevel(cyl('bt', P(x, y), 6.0, *yy(sgn, 21.0, 24.0), 'Y', 14), 0.3, 1), M['blk']))
        p.append(PL([(1198, 312), (1290, 268), (1294, 276), (1204, 320)], sgn, 22.6, M['gold'], 0.8, 0.3))
    # trigger guard bar from the grip front to the receiver
    tg = cprism('tg', cp([(1000, 200), (1016, 200), (1020, 262), (1050, 302), (1040, 310), (1004, 266)], 4), 7.0, 2.0)
    p.append(mat(bevel(tg, 0.3, 1), M['gm']))
    return J('Lower', [o for o in p if o is not None])

TRG = [(1030, 196), (1042, 196), (1048, 226), (1042, 246), (1036, 238), (1038, 218)]

def build_mag():
    p = []
    pts = [(1210, 320), (1320, 292), (1366, 452), (1256, 482)]
    m = cprism('Mag', cp(pts, 6), 18.0, 4.0)
    p.append(mat(bevel(m, 0.5, 1), M['blk']))
    p.append(mat(bevel(cprism('mb', cp([(1250, 476), (1366, 446), (1372, 466), (1256, 494)], 3), 20.0, 3.0), 0.4, 1), M['gm']))
    for sgn in (1, -1):
        p.append(frame([(1270, 330), (1318, 318), (1340, 400), (1292, 412)], [(1276, 336), (1314, 326), (1334, 396), (1296, 406)], sgn, 18.2, M['sil']))
        tri = [(1290, 350), (1318, 343), (1312, 380)]
        p.append(frame(tri, [(1295, 352), (1313, 347), (1310, 372)], sgn, 18.8, M['sil'], 0.8))
        for k in range(5):
            a = (1228 + k * 4, 340 + k * 26); p.append(PL([(a[0], a[1]), (a[0] + 26, a[1] - 7), (a[0] + 29, a[1] + 3), (a[0] + 3, a[1] + 10)], sgn, 17.6, M['gm'], 0.8, 0.2))
        for k in range(3): p.append(PL(rrect(1300 + k * 4, 420 + k * 14, 1340 + k * 4, 426 + k * 14, 2), sgn, 17.8, M['gm'], 0.8, 0.2))
    return J('Mag', p)

# ------------------------------------------------------------------ stock: twin void tubes + frame + butt
def build_stock():
    p = []
    # stock spine from the frame up to the butt
    sp = cprism('sp', cp([(1180, 84), (1300, 92), (1400, 130), (1462, 180), (1466, 300), (1440, 304), (1430, 200), (1380, 160), (1290, 140), (1180, 140)], 10), 18.0, 4.0)
    through(sp, [(1310, 150), (1376, 170), (1420, 210), (1424, 280), (1404, 280), (1396, 214), (1360, 182), (1310, 168)], ch=0.6, hw=30)
    p.append(mat(bevel(sp, 0.5, 1), M['gm']))
    for sgn in (1, -1):
        p += engrave(1190, 98, 1290, 128, sgn, 18.4, 51 + (sgn > 0), 2, 0.38)
        p.append(PL([(1190, 132), (1290, 132), (1380, 152), (1376, 158), (1290, 138), (1190, 138)], sgn, 18.4, M['sil'], 0.8, 0.3))
    # twin glowing void tubes (translucent sleeve + glowing core) arcing from the receiver hump to the butt
    for dy, off in ((10.0, 0), (-10.0, 0), (0.0, 14)):
        path = [(1170, 92 + off), (1260, 88 + off), (1350, 104 + off), (1420, 150 + off), (1458, 220 + off), (1466, 300)]
        GP.append(mat(tube_path('vc', [Vector((X(x), dy, Z(y))) for x, y in path], 2.6, M['void'], 8), M['void']))
        p.append(mat(tube_path('vs', [Vector((X(x), dy, Z(y))) for x, y in path], 4.6, M['tube'], 10), M['tube']))
    for (x, y) in ((1220, 90), (1340, 102), (1430, 166)):
        p.append(mat(bevel(cprism('tc', cp(rrect(x - 7, y - 14, x + 7, y + 20, 3), 1), 18.0, 2.0), 0.3, 1), M['sil']))
    # butt: engraved silver plate frame + rubber pad + adjustable foot
    bp = oloft('bp', ostep(1460, 1480, 124, 300, 24.0, 10, 8, 26.0, 120, 302) + ostep(1480, 1580, 120, 302, 26.0, 12, 10, 24.0, 124, 300), crown=0.7, sh=0.5)
    p.append(mat(bp, M['brz']))
    for sgn in (1, -1):
        p.append(frame(rrect(1486, 130, 1572, 292, 8), rrect(1494, 138, 1564, 284, 6), sgn, 25.4, M['sil'], 1.2))
        p += engrave(1498, 160, 1560, 204, sgn, 25.0, 61 + (sgn > 0), 3, 0.4, border=False)
        p += engrave(1498, 234, 1560, 280, sgn, 25.0, 63 + (sgn > 0), 3, 0.4, border=False)
        p.append(mat(bevel(cprism('fd', cp([(1520, 200), (1532, 214), (1520, 230), (1508, 214)], 1), 1.4, 0.4, sgn * 26.0), 0.1, 1), M['sil']))
    p.append(mat(bevel(cprism('pad', cp([(1578, 118), (1592, 122), (1592, 300), (1578, 304)], 3), 22.0, 3.0), 0.4, 1), M['rub']))
    p.append(mat(bevel(cprism('ft', cp([(1500, 300), (1560, 300), (1572, 318), (1490, 318)], 3), 12.0, 2.0), 0.3, 1), M['blk']))
    p.append(mat(bevel(cprism('ft2', cp([(1494, 318), (1584, 318), (1584, 330), (1494, 330)], 3), 16.0, 2.0), 0.3, 1), M['gm']))
    return J('Stock', p)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Shroud'] = build_shroud(); O['SpinRing'] = build_spin_ring(); O['Fore'] = build_fore()
    O['Receiver'] = build_receiver(); O['PulseCore'] = build_core(); O['RecoilBolt'] = build_bolt(); O['Optic'] = build_optic()
    O['Lower'] = build_lower(); O['Mag'] = build_mag(); O['Stock'] = build_stock()
    O['GlowStrips'] = join('GlowStrips', GP)
    O['GlowLens'] = join('GlowLens', GL)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gold'])
    from mathutils import Matrix
    for n, o in O.items():
        if n not in ('Optic', 'GlowLens', 'SpinRing'): o.data.transform(Matrix.Scale(1.22, 4, (0, 1, 0)))
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(1038, 214), 'Mag': P3(1265, 320), 'PulseCore': P3(965, 106), 'RecoilBolt': P3(1070, 142), 'SpinRing': P3(703, 88)})

run(build_all, 'bhn')
