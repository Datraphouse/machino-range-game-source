# BLOODY MASSACRE - Mythic bayonet hand cannon. Ref: "Bloody Massacre red.jpg" side/top/front/rear sheet, traced on
# refs/myth/bm_gridA/B/C.png (image px; U = img x, V = img y). Bore V 205.
#  spiked muzzle crown 100-190 (r 45) + front bracket 145-185 (V 100-270); top rib 150-760 (V 135-150, rising to V 105 at 640);
#  slab shroud 205-560 (V 150-265) with 3 top spikes, studs, tally marks + skulls, red veins; cylinder window 600-710
#  (V 160-240), cylinder 612-700; rear frame 690-800 with hammer + notched rear post 800-840; lower frame 560-760 (V 240-300);
#  trigger guard 625-735 (V 290-345); bayonet blade 10-370 (V 245-300, serrated belly) + handle 370-440 + rail 440-600;
#  cloth-wrapped grip 760-930 down to V 600 with a gear window; skull red-dot 650-735 (V 40-110).
# Moving parts: SpinCylinder (indexes each shot), Mag (crane + ejector, swung on reload), RecoilHammer, Trigger, GlowVeins.
# 910 px ~ 546 mm -> 0.6 mm/px.
import os, math, random
from mathutils import Vector
GID, ASSETS, GLB = 'bmx', 'assets_leg_bmx', 'bmx.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 100, 205, 0.6
C0 = (-0.24, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx * 0.8, C0[1] + dy * 0.8, C0[2] + dz * 0.8)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Muzzle', 'Shroud', 'Receiver', 'RecoilHammer', 'Optic'], 'lower': ['Bayonet', 'SpinCylinder', 'Mag', 'Trigger'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()   # lighter tube_path: 3 samples per span
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(3):').replace('t = k / 8', 't = k / 3'))
BZ = 205

def materials():
    base_materials()
    M['stl'] = wornH('bmx_stl', '#8a8c8e', '#6e7072', metal=1.0, rough=0.38, wear='#d8dadc', edge=0.8, scratch=0.9, dirt=0.55, seed=16101)
    M['gm'] = wornH('bmx_gm', '#38393c', '#2a2b2e', metal=1.0, rough=0.42, wear='#9a9ca2', edge=0.8, scratch=0.7, dirt=0.5, seed=16102)
    M['red'] = wornH('bmx_red', '#6a2426', '#4e1a1c', metal=0.6, rough=0.45, wear='#b0605a', edge=0.7, dirt=0.4, seed=16103)
    M['blk'] = wornH('bmx_blk', '#161617', '#101011', metal=0.6, rough=0.5, wear='#505256', edge=0.6, seed=16104)
    M['blade'] = wornH('bmx_blade', '#2a2a2c', '#5a1414', metal=1.0, rough=0.3, wear='#c8c8cc', edge=0.9, scratch=0.6, dirt=0.7, seed=16105)
    M['cloth'] = wornH('bmx_cloth', '#2e2a26', '#24201c', metal=0.0, rough=0.85, wear='#5a5048', edge=0.6, dirt=0.5, seed=16106)
    M['bone'] = wornH('bmx_bone', '#c8c4ba', '#a8a498', metal=0.2, rough=0.5, wear='#f0ece0', edge=0.4, dirt=0.4, seed=16107)
    energy('vein', '#e0141c', 3.2)
    energy('lens', '#ff3030', 2.5)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m == M['vein'] else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.8, ch=0.7): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, y, m, r=0.7, n=4): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=2.0, m=None): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a, b), 'Y', 10), 0.3, 1), m or M['stl'])
def spike(base, tip, r, m=None, n=6):
    """cone from base point (U,V,y) to tip (U,V,y)"""
    b = Vector((X(base[0]), base[2], Z(base[1]))); t = Vector((X(tip[0]), tip[2], Z(tip[1]))); ax = (t - b).normalized()
    up = Vector((0, 0, 1)) if abs(ax.z) < 0.9 else Vector((1, 0, 0)); u = ax.cross(up).normalized(); v = ax.cross(u)
    bm = bmesh.new(); ring = [bm.verts.new(b + r * (math.cos(2 * math.pi * k / n) * u + math.sin(2 * math.pi * k / n) * v)) for k in range(n)]
    tv = bm.verts.new(t)
    for k in range(n): bm.faces.new((ring[k], ring[(k + 1) % n], tv))
    bm.faces.new(list(reversed(ring)))
    return mat(mk('sp', bm), m or M['stl'])

def veins(x0, x1, y0, y1, y, seed, n=4):
    """branching blood veins: a wandering trunk + forks"""
    R = random.Random(seed); out = []
    for k in range(n):
        py = y0 + (y1 - y0) * (k + 0.5) / n; pts = []; x = x0
        while x <= x1:
            pts.append((x, py)); x += R.uniform(18, 30); py = min(y1, max(y0, py + R.uniform(-9, 9)))
        out.append(wire(pts, y, M['vein'], 0.9, 4))
        for i in range(1, len(pts) - 1, 2):
            bx, by = pts[i]; s = R.choice((-1, 1)); f = [(bx, by)]
            for j in range(3): f.append((f[-1][0] + R.uniform(6, 14), f[-1][1] + s * R.uniform(4, 9)))
            out.append(wire(f, y, M['vein'], 0.5, 3))
    return out

def skull(cx, cy, sgn, y, m):
    out = [mat(bevel(cyl('sk', P(cx, cy - 2), 6.0, *yy(sgn, y, y + 0.8), 'Y', 14), 0.15, 1), m)]
    out.append(mat(bevel(cprism('jw', cp([(cx - 5, cy + 3), (cx + 5, cy + 3), (cx + 4, cy + 9), (cx - 4, cy + 9)], 1), 0.4, 0.15, sgn * (y + 0.4)), 0.1, 1), m))
    for dx in (-3, 3): out.append(mat(cyl('ey', P(cx + dx, cy - 2), 1.8, *yy(sgn, y + 0.6, y + 1.0), 'Y', 8), M['blk']))
    return out

# ------------------------------------------------------------------ muzzle crown + front bracket
def build_muzzle():
    p = []
    p.append(mat(bevel(plathe('cr', [(X(150), 13.0), (X(150), 26.0), (X(158), 28.0), (X(196), 28.0), (X(204), 24.0), (X(204), 13.0)], 12, Z(BZ)), 0.6, 1), M['stl']))
    p.append(mat(bevel(plathe('bo', [(X(140), 10.0), (X(140), 14.0), (X(206), 14.0), (X(206), 10.0)], 16, Z(BZ)), 0.4, 1), M['gm']))
    for k in range(10):                                    # forward-raking spikes around the crown
        a = k / 10 * 2 * math.pi; ca, sa = math.cos(a), math.sin(a)
        b = (165, BZ - 24 / MMPX * sa, 24 * ca); t = (112 - 6 * (k % 2), BZ - 36 / MMPX * sa, 34 * ca)
        p.append(spike(b, t, 5.5, M['stl'], 5))
    for k in range(6): p.append(scr(172, BZ, 1, 0, 0, 0.1) if False else None)
    for k in range(6):
        a = k / 6 * 2 * math.pi + 0.5
        p.append(mat(bevel(cyl('bt', Vector((X(185), 27.5 * math.cos(a), Z(BZ) + 27.5 * math.sin(a))), 2.4, X(185) - 1, X(185) + 1, 'X', 8), 0.2, 1), M['gm']) if False else None)
    # front bracket: post rising above the rib (front sight) and dropping to clamp the bayonet
    br = cprism('br', cp([(145, 110), (162, 100), (175, 128), (188, 140), (188, 270), (148, 270), (148, 150)], 4), 14.0, 3.0)
    cut(br, gbox('w', X(184), X(152), -20.0, 20.0, Z(196), Z(170)))
    p.append(mat(bevel(br, 0.5, 1), M['gm']))
    for sgn in (1, -1):
        for y in (195, 222, 248, 262): p.append(scr(166, y, sgn, 12.0, 15.6, 2.4, M['stl']))
        p += veins(188, 210, 190, 220, sgn * 9.0, 3 + (sgn > 0), 1)
    return J('Muzzle', p)

# ------------------------------------------------------------------ shroud slab with spikes, tallies, skulls, veins
def build_shroud():
    st = ostep(205, 215, 156, 262, 15.0, 9, 9, 19.0, 150, 266) + ostep(215, 440, 150, 266, 19.0, 12, 11, 20.0, 150, 266) + ostep(440, 560, 150, 266, 20.0, 12, 11, 21.0, 148, 268)
    s = oloft('Shroud', st, crown=0.5, sh=0.62)
    p = [mat(s, M['stl'])]
    for sgn in (1, -1):
        p.append(PL([(220, 158), (555, 158), (555, 236), (220, 236)], sgn, 20.0, M['stl'], 1.4, 0.6))
        p.append(PL([(220, 240), (555, 240), (555, 258), (220, 258)], sgn, 20.0, M['gm'], 1.6, 0.5))
        for x in (240, 300, 340, 395, 455): p.append(scr(x, 249, sgn, 18.0, 23.0, 3.2, M['gm']))
        for x in (255, 335, 415): p.append(spike((x, 236, sgn * 21.0), (x, 236, sgn * 32.0), 5.0, M['gm'], 6))
        for x in (230, 300, 380, 470): p.append(spike((x, 190, sgn * 21.0), (x + 4, 190, sgn * 30.0), 4.2, M['gm'], 6))
        # tally marks (groups of 4 + a slash) and skulls, scratched into the rear half
        for g, gx in enumerate((440, 470, 500)):
            for t in range(4): p.append(PL([(gx + t * 5, 178), (gx + t * 5 + 2, 178), (gx + t * 5 + 5, 198), (gx + t * 5 + 3, 198)], sgn, 21.4, M['bone'], 0.3, 0.1))
            p.append(PL([(gx - 3, 196), (gx + 22, 180), (gx + 23, 182), (gx - 2, 198)], sgn, 21.5, M['bone'], 0.3, 0.1))
        for (cx, cy) in ((535, 188), (560, 188), (455, 222), (490, 222), (525, 222)): p += skull(cx, cy, sgn, 21.4, M['bone'])
        p += veins(215, 440, 165, 232, sgn * 21.6, 11 + (sgn > 0), 4)
    p.append(mat(bevel(cprism('ts', cp([(222, 146), (552, 146), (552, 152), (222, 152)], 2), 12.0, 2.5), 0.3, 1), M['gm']))
    for sgn in (1, -1):
        p.append(mat(bevel(cprism('tl', cp([(222, 150), (552, 150), (552, 160), (222, 160)], 2), 3.0, 1.0, sgn * 15.5), 0.3, 1), M['red']))
        p.append(PL([(225, 262), (555, 262), (555, 270), (225, 270)], sgn, 16.0, M['gm'], 1.6, 0.6))
    for x in (255, 335, 415): p.append(spike((x, 146, 0.0), (x, 124, 0.0), 6.0, M['gm'], 6))
    for x in (290, 370, 450): p.append(spike((x, 150, 0.0), (x, 136, 0.0), 4.0, M['gm'], 6))
    GP.append(mat(plathe('glow', [(X(204), 0), (X(204), 15.0), (X(214), 15.0), (X(214), 0)], 16, Z(BZ)), M['vein']))
    return J('Shroud', p)

# ------------------------------------------------------------------ receiver frame + top rib
def build_receiver():
    fr = [(560, 150), (600, 150), (600, 158), (710, 158), (720, 140), (760, 135), (800, 138), (800, 260), (780, 300), (560, 300)]
    r = cprism('Receiver', cp(fr, 8), 20.0, 8.0)
    through(r, rrect(602, 160, 710, 242, 8), ch=1.0, hw=40)
    p = [mat(bevel(r, 0.6, 1), M['gm'])]
    rib = cprism('rib', cp([(150, 135), (500, 133), (640, 100), (690, 100), (700, 118), (760, 122), (760, 150), (640, 150), (500, 150), (150, 150)], 5), 11.0, 3.5)
    p.append(mat(bevel(rib, 0.5, 1), M['stl']))
    p.append(mat(bevel(cprism('rib2', cp([(510, 128), (636, 98), (692, 98), (700, 112), (600, 124), (520, 136)], 3), 6.0, 1.6), 0.3, 1), M['gm']))
    for sgn in (1, -1): p.append(mat(bevel(cprism('rw', cp([(560, 140), (800, 132), (800, 150), (560, 152)], 3), 3.0, 1.0, sgn * 21.0), 0.3, 1), M['stl']))
    for sgn in (1, -1):
        p.append(PL([(565, 245), (775, 245), (770, 292), (565, 292)], sgn, 22.0, M['red'], 1.6, 0.6))
        p.append(PL([(600, 152), (716, 152), (716, 158), (600, 158)], sgn, 22.0, M['stl'], 1.2, 0.4))
        # raised vein channels framing the window and running up to the rib (ref: thick glowing tubes)
        ch = [(592, 248), (600, 266), (680, 270), (725, 262), (740, 230), (760, 205), (765, 170), (742, 150), (700, 140), (640, 132), (560, 136)]
        p.append(wire(ch, sgn * 23.0, M['red'], 3.2, 6)); p.append(wire(ch, sgn * 25.6, M['vein'], 1.4, 4))
        p += veins(560, 600, 160, 240, sgn * 22.6, 21 + (sgn > 0), 2)
        p.append(mat(bevel(cyl('pv', P(760, 262), 12.0, *yy(sgn, 20.0, 26.0), 'Y', 18), 0.6, 1), M['stl']))
        p.append(mat(bevel(cyl('pv2', P(760, 262), 6.0, *yy(sgn, 24.0, 27.4), 'Y', 14), 0.3, 1), M['gm']))
        for (x, y) in ((575, 280), (690, 280), (780, 160)): p.append(scr(x, y, sgn, 20.0, 24.6, 2.6))
        p += dstamp(['MASSACRE'], 605, 283, sgn, 23.8, 40.0, M['bone'])
    # rear post with notch (rear sight) + rib rail teeth
    rp = cprism('rp', cp([(800, 140), (845, 140), (845, 215), (800, 215)], 3), 6.0, 1.5)
    cut(rp, gbox('n', X(838), X(818), -10.0, 10.0, Z(165), Z(140)))
    cut(rp, cyl('h', P(832, 190), 5.0, -10.0, 10.0, 'Y', 12))
    p.append(mat(bevel(rp, 0.4, 1), M['red']))
    for x in range(160, 500, 24): p.append(mat(gbox('rt', X(x + 12), X(x), -8.0, 8.0, Z(133), Z(130)), M['gm']))
    return J('Receiver', p)

def build_hammer():
    h = cprism('hm', cp([(770, 118), (790, 104), (800, 110), (792, 132), (782, 150), (768, 150)], 3), 5.0, 1.5)
    return J('RecoilHammer', [mat(bevel(h, 0.3, 1), M['gm'])])

def build_optic():
    p = [mat(bevel(cprism('ob', cp([(645, 92), (735, 92), (735, 106), (645, 106)], 3), 12.0, 2.5), 0.3, 1), M['gm'])]
    hd = cprism('oh', cp([(650, 92), (650, 52), (660, 40), (682, 40), (686, 70), (700, 78), (700, 92)], 4), 14.0, 3.0)
    through(hd, rrect(654, 50, 680, 82, 4), ch=0.6, hw=40)
    p.append(mat(bevel(hd, 0.4, 1), M['gm']))
    for sgn in (1, -1):
        for x in (660, 720): p.append(scr(x, 99, sgn, 11.0, 13.6, 2.2))
    GL.append(mat(gbox('OpticLens', X(668), X(665), -10.0, 10.0, Z(80), Z(52)), M['lens']))
    return J('Optic', p)

# ------------------------------------------------------------------ cylinder + crane
CZ, CR = 200, 30.0
def build_cylinder():
    d = plathe('SpinCylinder', [(X(612), 0), (X(612), CR - 3), (X(616), CR), (X(698), CR), (X(702), CR - 3), (X(702), 0)], 24, Z(CZ))
    for k in range(6):
        a = k / 6 * 2 * math.pi + math.pi / 6
        cut(d, gbox('fl', X(690), X(628), CR * math.cos(a) - 3.5, CR * math.cos(a) + 3.5, Z(CZ) + CR * math.sin(a) - 3.5, Z(CZ) + CR * math.sin(a) + 3.5))
        cut(d, plathe('ch', [(X(605), 0), (X(605), 6.0), (X(625), 6.0), (X(625), 0)], 12, Z(CZ) + 17 * math.sin(a + math.pi / 6), 17 * math.cos(a + math.pi / 6)))
    p = [mat(bevel(d, 0.5, 1), M['stl'])]
    for k in range(6):
        a = k / 6 * 2 * math.pi + math.pi / 6 + math.pi / 6
        p.append(mat(plathe('cs', [(X(608), 0), (X(608), 5.8), (X(616), 5.8), (X(616), 0)], 12, Z(CZ) + 17 * math.sin(a), 17 * math.cos(a)), M['bone']))
    for k in range(6):                                     # veins wrapping the cylinder
        a0 = k / 6 * 2 * math.pi; pts = []
        for i in range(6):
            u = i / 5; a = a0 + 0.4 * math.sin(u * 6 + k)
            pts.append(Vector((X(618 + 76 * u), (CR + 0.3) * math.cos(a), Z(CZ) + (CR + 0.3) * math.sin(a))))
        GP.append(mat(tube_path('cv', pts, 0.9, M['vein'], 4), M['vein']))
    return J('SpinCylinder', p)

def build_mag():
    p = [mat(bevel(cprism('cr', cp([(606, 244), (706, 244), (706, 258), (606, 258)], 3), 12.0, 3.0), 0.4, 1), M['gm'])]
    p.append(mat(bevel(plathe('ej', [(X(700), 0), (X(700), 5.0), (X(724), 5.0), (X(724), 0)], 12, Z(CZ)), 0.3, 1), M['stl']))
    return J('Mag', p)

# ------------------------------------------------------------------ bayonet + rail
def build_bayonet():
    p = []
    bl = [(12, 292), (40, 262), (60, 248), (360, 248), (360, 296)]
    for x in range(340, 60, -16): bl += [(x, 296), (x - 8, 303)]
    bl += [(52, 296), (30, 300)]
    b = cprism('bl', cp(bl, 0.5), 3.0, 1.6)
    cut(b, cyl('hole', P(88, 266), 5.0, -6.0, 6.0, 'Y', 12))
    p.append(mat(bevel(b, 0.3, 1), M['blade']))
    for sgn in (1, -1): p.append(PL([(70, 252), (340, 252), (340, 258), (70, 258)], sgn, 2.6, M['stl'], 0.6, 0.2))
    p.append(mat(bevel(cprism('gd', cp([(352, 242), (366, 242), (366, 322), (352, 322)], 2), 8.0, 2.0), 0.3, 1), M['gm']))
    hd = plathe('hd', [(X(366), 0), (X(366), 13.0), (X(440), 14.0), (X(440), 0)], 12, Z(272))
    p.append(mat(bevel(hd, 0.4, 1), M['blk']))
    for x in range(372, 436, 8): p.append(mat(plathe('rb', [(X(x), 0), (X(x), 14.6), (X(x + 3), 14.6), (X(x + 3), 0)], 12, Z(272)), M['blk']))
    rail = cprism('rl', cp([(440, 246), (600, 246), (600, 292), (440, 292)], 4), 13.0, 3.0)
    p.append(mat(bevel(rail, 0.4, 1), M['red']))
    for sgn in (1, -1):
        for x in (455, 520, 585): p.append(scr(x, 270, sgn, 11.0, 14.6, 2.4))
        p.append(PL([(450, 252), (590, 252), (590, 258), (450, 258)], sgn, 13.0, M['gm'], 1.0, 0.3))
    return J('Bayonet', p)

def build_lower():
    tg = cprism('tg', cp([(625, 296), (740, 296), (735, 345), (720, 350), (645, 350), (628, 338)], 6), 6.0, 2.0)
    cut(tg, cprism('th', cp([(640, 300), (725, 300), (720, 335), (648, 335)], 5), 10.0, 1.0))
    return [mat(bevel(tg, 0.4, 1), M['red'])]

TRG = [(700, 300), (712, 300), (716, 330), (708, 352), (700, 346), (706, 328)]

# ------------------------------------------------------------------ grip: cloth wrapped, gear window
def build_grip():
    g = [(760, 260), (800, 255), (845, 270), (880, 330), (920, 470), (935, 560), (920, 585), (840, 600), (820, 560), (800, 470), (775, 390), (755, 340), (745, 300)]
    gr = cprism('Grip', cp(g, 14), 18.0, 8.0)
    through(gr, rrect(800, 300, 850, 360, 8), ch=0.8, hw=40)
    p = [mat(bevel(gr, 0.6, 1), M['stl'])]
    for sgn in (1, -1):                                    # gears visible through the window
        for (cx, cy, r, n) in ((815, 335, 15.0, 12), (838, 318, 10.0, 10)):
            p += gear_badge(cx, cy, sgn, sgn * 4.0 if False else 4.0 * sgn, r * 0.6, M['gm'], n) if False else []
    for (cx, cy, r, t) in ((815, 335, 15.0, 12), (838, 318, 10.0, 10)):
        pts = [(cx + (r if (k // 2) % 2 == 0 else r * 0.78) / MMPX * math.cos(math.pi * k / t) * 0, 0) for k in range(1)]
        gg = plathe('gear', [(0, 0)], 3, 0) if False else None
        teeth = [(X(cx) + (r if k % 2 == 0 else r * 0.8) * math.cos(math.pi * k / t), Z(cy) + (r if k % 2 == 0 else r * 0.8) * math.sin(math.pi * k / t)) for k in range(2 * t)]
        ge = _flat_prism('gear', teeth, 'Y', -5.0, 5.0)
        cut(ge, cyl('ax', P(cx, cy), r * 0.3, -7.0, 7.0, 'Y', 10))
        p.append(mat(bevel(ge, 0.3, 1), M['stl']))
    GP.append(mat(gbox('gw', X(848), X(802), -3.0, 3.0, Z(358), Z(302)), M['vein']))
    # cloth wraps: slanted bands proud of the grip all the way round
    for k in range(7):
        y0 = 390 + k * 30; sl = 22
        fe = lambda y: 775 + (y - 390) * 0.26; re = lambda y: 880 + (y - 330) * 0.3 if y < 470 else 922 + (y - 470) * 0.14
        band = cprism('wr', cp([(fe(y0) - 1.5, y0), (re(y0 - sl) + 1.5, y0 - sl), (re(y0 - sl + 24) + 1.5, y0 - sl + 24), (fe(y0 + 24) - 1.5, y0 + 24)], 4), 19.6 + (k % 2) * 0.6, 3.0)
        p.append(mat(bevel(band, 0.6, 1), M['cloth']))
    p.append(mat(bevel(cprism('bp', cp([(838, 585), (925, 572), (930, 592), (842, 606)], 4), 17.0, 4.0), 0.4, 1), M['gm']))
    for sgn in (1, -1):
        GP.append(mat(gbox('gv', X(905), X(890), sgn * 17.0, sgn * 18.2, Z(560), Z(548)), M['vein']))
        p += veins(780, 880, 268, 300, sgn * 18.4, 31 + (sgn > 0), 1)
    return J('Grip', p)

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Shroud'] = build_shroud(); O['Receiver'] = build_receiver(); O['RecoilHammer'] = build_hammer()
    O['Optic'] = build_optic(); O['SpinCylinder'] = build_cylinder(); O['Mag'] = build_mag(); O['Bayonet'] = build_bayonet()
    lo = build_lower(); O['Receiver'] = join('Receiver', [O['Receiver']] + lo)
    O['Grip'] = build_grip()
    O['GlowVeins'] = join('GlowVeins', GP)
    O['GlowLens'] = join('GlowLens', GL)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gm'])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Pistol', par, {'Trigger': P3(706, 302), 'Mag': P3(656, CZ), 'SpinCylinder': P3(656, CZ), 'RecoilHammer': P3(785, 150)})

run(build_all, 'bmx')
