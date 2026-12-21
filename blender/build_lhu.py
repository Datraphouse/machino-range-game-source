# LIL HUSTLA - candy-blue lowrider pistol with gold pinstriping (Legendary Grade). Ref: Legendary Grade/Lil Hustla ref.jpg,
# right-hand profile crop 800,40,1340,420 x2 (refs/leg/lhu_grid.png; muzzle on the left there). Muzzle px 20, bore py 110, 0.2 mm/px (~210 mm).
# Identity: candy-blue slide with 5 gold rear serration bars, gold pinstripe scrolls, HUSTLIN' - LA PRECISION lettering, amber rear LED,
# dust cover with round LED light array medallion + small amber light, gold slide stop / button / trigger / mag base,
# checkered grip with inset HUSTLA panel + LA crown medallion and gold dots, sights.
# FX: light array + rear LED glow (Glow), amber accents (Glow2).
import os
from mathutils import Vector, Matrix
from math import atan2, pi, cos, sin
GID, ASSETS, GLB = 'lhu', 'assets_leg_lhu', 'lhu.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 20, 110, 0.2
C0 = (-0.10, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 0.7, 0.0), C0), 'hero': (rel(0.35, 0.45, 0.15), C0),
         'q_front_hi': (rel(0.35, 0.3, 0.25), C0), 'q_rear_hi': (rel(-0.35, 0.3, 0.25), C0),
         'q_front_low': (rel(0.35, -0.35, -0.15), C0), 'q_rear_right': (rel(-0.35, -0.38, 0.12), C0),
         'front': (rel(0.7, 0.0, 0.0), C0), 'rear': (rel(-0.7, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 0.7), C0), 'under': (rel(0.0, 0.001, -0.7), C0)}
GROUPS = {'upper': ['Slide', 'Sights', 'Decals'], 'lower': ['Frame', 'Grip', 'Trigger', 'Controls'], 'attach': ['Mag']}

def materials():
    base_materials()
    shiny('lhu', body='#0d2f8c', dark='#0a1a40', trim='#c8a24a', seed=9950, rough=0.2)
    M['blue'] = worn('lhu_blue', '#0a2672', '#081f60', metal=0.85, rough=0.16, wear='#4a78d8', wear_rough=0.12, edge=0.5, patch=0.15, scratch=0.2, dirt=0.15, seed=9951)
    M['dblue'] = worn('lhu_dblue', '#0a1f5e', '#08194c', metal=0.7, rough=0.3, wear='#3a5aa8', wear_rough=0.2, edge=0.5, patch=0.2, scratch=0.2, dirt=0.2, seed=9952)
    M['gold'] = worn('lhu_gold', '#c9a24c', '#b48e3e', metal=1.0, rough=0.24, wear='#f0d488', wear_rough=0.15, edge=0.5, patch=0.15, scratch=0.25, dirt=0.15, seed=9953)
    M['steel'] = worn('lhu_steel', '#b8bcc2', '#a8acb2', metal=1.0, rough=0.18, wear='#e8eaec', wear_rough=0.1, edge=0.4, patch=0.1, scratch=0.2, dirt=0.1, seed=9954)
    M['lens'] = worn('lhu_lens', '#30281c', None, metal=0.3, rough=0.1, wear='#605040', wear_metal=0.0, edge=0.2, scratch=0.05, dirt=0.0, seed=9955)
    energy('led', '#ffb84a', 1.2)
    energy('amber', '#ff7a1a', 1.1)
    M['wht'] = simple('lhu_wht', '#f0f0e8', metal=0.0, rough=0.4)
    M['decal'] = M['gold']

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t
def rrect(x0, y0, x1, y1, r, n=4):
    c = [(x1 - r, y0 + r, -pi / 2), (x1 - r, y1 - r, 0.0), (x0 + r, y1 - r, pi / 2), (x0 + r, y0 + r, pi)]
    return [(cx + r * cos(a0 + pi / 2 * i / n), cy + r * sin(a0 + pi / 2 * i / n)) for cx, cy, a0 in c for i in range(n + 1)]
def circ(cx, cy, r, n=16): return [(cx + r * cos(2 * pi * k / n), cy + r * sin(2 * pi * k / n)) for k in range(n)]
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
def stripe(pts_px, sgn, y, r=0.22):
    return mat(tube_path('ps', [Vector((P(*p)[0], sgn * y, P(*p)[1])) for p in pts_px], r, M['gold'], 4), M['gold'])

GLOW, GLOW2, DEC = [], [], []
SHW = 13.0       # slide half-width

def build_slide():
    s = oloft('Slide', [(X(20), Z(52), Z(176), 9.0, 7.0, 3.0), (X(34), Z(44), Z(180), 11.5, 9.0, 4.0), (X(560), Z(42), Z(180), SHW, 9.0, 4.0), (X(992), Z(42), Z(178), SHW, 9.0, 4.0)], crown=0.9, sh=0.6)
    cut(s, cyl('bore', (0, 0), 3.6, X(60), X(10), 'X', 20))
    for k in range(6): cut(s, gbox('tg', X(120 + 60 * k), X(150 + 60 * k), -4.0, 4.0, Z(40), Z(52)))
    cut(s, gbox('port', X(560), X(700), -6.0, SHW + 2, Z(40), Z(60)))           # ejection port on top
    for sgn in (1, -1):
        for k in range(5): pocket(s, rrect(722 + 40 * k, 70, 746 + 40 * k, 172, 4), SHW, depth=2.4, sides=(sgn,), ch=0.4)
        for x0 in (30, 60): pocket(s, rrect(x0, 80, x0 + 16, 160, 3), SHW, depth=2.0, sides=(sgn,), ch=0.3)
    parts = [mat(bevel(s, 0.25, 1), M['blue'])]
    for sgn in (1, -1):
        for k in range(5): parts.append(mat(bevel(gbox('sb', X(724 + 40 * k), X(744 + 40 * k), *yy(sgn, SHW - 2.4, SHW - 0.2), Z(170), Z(72)), 0.2, 1), M['gold']))
        parts.append(kplate(rrect(372, 62, 700, 82, 3), sgn, SHW, 0.5, M['gold'], ch=0.3, bev=0.1))
        for pts in ([(40, 120), (120, 95), (200, 130), (300, 150), (420, 140), (500, 150), (540, 165)], [(60, 160), (150, 150), (250, 120), (330, 110)],
                    [(40, 210), (90, 200), (140, 215), (200, 205)], [(30, 70), (120, 60), (360, 60)]):
            parts.append(stripe(pts, sgn, SHW + 0.1))
        parts.append(stripe([(925, 60), (980, 60), (980, 170), (925, 170), (925, 60)], sgn, SHW + 0.1))
        GLOW.append(mat(_flat_prism('rl', chamfer_poly(PP(rrect(944, 86, 966, 132, 6)), 0.5), 'Y', *yy(sgn, SHW - 0.5, SHW + 0.35)), M['led']))
    DEC.append(mat(textw("HUSTLIN - LA PRECISION", 60.0, 535, Z(112), 1, lambda x, z: SHW), M['gold']))
    parts.append(mat(bevel(plathe('crown', [(X(22), 3.6), (X(22), 5.5), (X(26), 5.5), (X(26), 3.6)], 20, 0.0), 0.2, 1), M['steel']))
    return join('Slide', parts)
def build_sights():
    f = cprism('fs', cp([(45, 22), (95, 22), (100, 44), (45, 44)], 1.5), 2.2, 0.6)
    r = cprism('rs', cp([(930, 16), (980, 16), (980, 44), (920, 44)], 1.5), 7.0, 1.0)
    cut(r, gbox('notch', X(944), X(966), -1.6, 1.6, Z(14), Z(30)))
    parts = [mat(bevel(f, 0.2, 1), M['steel']), mat(bevel(r, 0.2, 1), M['steel'])]
    for y in (-4.0, 4.0): parts.append(mat(cyl('dot', (X(955), Z(26)), 0.9, y - 0.1 if y > 0 else y - 0.4, y + 0.4 if y > 0 else y + 0.1, 'Y', 8), M['wht']))
    return join('Sights', parts)

# ---------------- frame: dust cover with LED array medallion, trigger guard
FRAME = [(22, 178), (990, 178), (990, 240), (920, 205), (760, 205), (740, 325), (720, 330), (720, 470), (480, 486), (462, 460),
         (470, 330), (410, 325), (210, 325), (210, 278), (22, 278)]
def build_frame():
    f = cprism('Frame', cp(FRAME, 14), 9.5, 2.8)
    through(f, rrect(508, 322, 650, 456, 22), ch=0.6)
    for sgn in (1, -1):
        pocket(f, circ(285, 230, 44, 20), 9.5, depth=2.4, sides=(sgn,), ch=0.4)
        pocket(f, rrect(410, 206, 455, 272, 5), 9.5, depth=2.0, sides=(sgn,), ch=0.3)
        for k in range(4): kgroove(f, [(250 + 60 * k, 310), (280 + 60 * k, 310)], sgn, 9.5, w=1.2, d=0.6)
    parts = [mat(bevel(f, 0.25, 1), M['blue'])]
    for sgn in (1, -1):
        parts.append(kplate(rrect(220, 190, 395, 272, 8), sgn, 7.0, 0.4, M['dblue'], ch=0.3, bev=0.1))
        parts.append(stripe([c for c in circ(285, 230, 48, 20)] + [circ(285, 230, 48, 20)[0]], sgn, 9.95))
        parts.append(stripe([(40, 212), (100, 196), (160, 222), (200, 206)], sgn, 9.6))
        for i in range(-3, 4):
            for j in range(-3, 4):
                if i * i + j * j <= 10:
                    GLOW.append(mat(cyl('led', (X(285 + 11 * i), Z(230 + 11 * j)), 0.85, *yy(sgn, 7.5, 8.5), 'Y', 8), M['led']))
        GLOW2.append(mat(_flat_prism('al', PP(rrect(424, 218, 444, 262, 3)), 'Y', *yy(sgn, 7.6, 8.2)), M['amber']))
    return join('Frame', parts)
GRIP = [(740, 205), (920, 205), (990, 240), (1060, 640), (1058, 668), (790, 690), (770, 640), (720, 330), (740, 325)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 6), 15.0, 7.5)
    for sgn in (1, -1): pocket(g, [(760, 230), (905, 230), (1010, 655), (800, 670)], 15.0, depth=2.2, sides=(sgn,), ch=0.5)
    parts = [mat(bevel(g, 0.3, 1), M['blue'])]
    for sgn in (1, -1):
        pn = kplate([(790, 360), (900, 360), (990, 640), (835, 650)], sgn, 12.8, 2.6, M['dblue'], ch=0.4, bev=0.1)
        parts.append(pn)
        for k in range(14):                                                # checkering ridges on the surround
            y0 = 240 + k * 30
            kgroove(parts[0], [(770 + k * 3, y0), (1000 + k * 5, y0)], sgn, 15.0, w=1.4, d=1.9)
        parts.append(stripe([(790, 360), (900, 360), (990, 640), (835, 650), (790, 360)], sgn, 15.5))
        parts.append(stripe(circ(870, 480, 58, 18) + [circ(870, 480, 58, 18)[0]], sgn, 15.2))
        parts.append(kpin((870, 480), sgn, 15.4, 9.0, M['gold'], h=0.6))
        for c, r in (((822, 340), 4.0), ((920, 632), 4.4)): parts.append(kpin(c, sgn, 15.0, r, M['gold'], h=0.8))
    DEC.append(mat(textw('HUSTLA', 24.0, 880, Z(400), 1, lambda x, z: 15.55), M['gold']))
    DEC.append(mat(textw('HUSTLA', 24.0, 905, Z(570), 1, lambda x, z: 15.55), M['gold']))
    DEC.append(mat(textw('LA', 8.0, 870, Z(486), 1, lambda x, z: 16.3), M['dblue']))
    return join('Grip', parts)
def build_controls():
    parts = []
    for sgn in (1, -1):
        parts.append(kplate([(548, 198), (700, 194), (720, 208), (700, 222), (548, 222)], sgn, 9.5, 1.6, M['gold'], ch=0.4, bev=0.1))
        parts.append(kpin((570, 210), sgn, 11.1, 2.0, M['gold'], h=0.6))
        parts.append(kpin((710, 270), sgn, 9.5, 4.0, M['gold'], h=1.4))
    return join('Controls', parts)
TRG = [(612, 326), (650, 330), (690, 360), (714, 420), (712, 458), (690, 458), (672, 410), (640, 372), (612, 360)]
def build_mag():
    m = cprism('Mag', cp([(780, 660), (1010, 650), (1012, 700), (1000, 750), (790, 752), (780, 720)], 4), 15.6, 3.0)
    return mat(bevel(m, 0.3, 1), M['gold'])

def build_all():
    materials()
    O = {}
    O['Slide'] = build_slide(); O['Sights'] = build_sights(); O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Controls'] = build_controls()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 1.0), 0.2, 1), M['gold'])
    O['Mag'] = build_mag()
    O['Decals'] = join('Decals', DEC)
    O['GlowLeds'] = join('GlowLeds', GLOW)
    O['Glow2Amber'] = join('Glow2Amber', GLOW2)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'LilHustla', par, {'Trigger': P3(630, 330), 'Mag': P3(900, 660)})

run(build_all, 'lhu')
