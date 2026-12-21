# CRIME STOPPER ("Money Maker") - candy-blue bullpup rifle (Legendary Grade). Ref: Legendary Grade/Crime Stopper ref.jpg, top-left
# profile crop 30,42,690,268 at x1.55 (refs/leg/crs_grid.png). Muzzle px 8, bore y 135, ~1010 px -> ~810 mm.
# Identity: Hakke candy-blue slide over a matte black chassis, gold pinstripe scrollwork, gold-plated brake collar / bolt / charging
# handle / trigger / pins, ported blue brake on a long thin barrel, open underbarrel window, long triangular trigger-guard loop,
# thumbhole circle, gold crown badge, MONEY MAKER script, monogram grip panel (generic "CS" monogram - the ref's sports-team
# logo is NOT reproduced), blue mag, square black butt, LED optic with an amber dot-matrix screen. FX: amber LED glow + dots.
import os, random
GID, ASSETS, GLB = 'crs', 'assets_leg_crs', 'crs.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 8, 135, 0.8
C0 = (-0.42, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.4, 0.0), C0), 'hero': (rel(1.1, 1.5, 0.4), C0),
         'q_front_hi': (rel(1.2, 1.1, 0.8), C0), 'q_rear_hi': (rel(-1.3, 1.0, 0.9), C0),
         'q_front_low': (rel(1.1, -1.2, -0.45), C0), 'q_rear_right': (rel(-1.1, -1.4, 0.35), C0),
         'front': (rel(2.4, 0.0, 0.0), C0), 'rear': (rel(-2.4, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.4), C0), 'under': (rel(0.0, 0.002, -2.4), C0)}
GROUPS = {'upper': ['Barrel', 'Slide', 'Optic', 'Decals'], 'lower': ['Chassis', 'Stock'], 'attach': ['Mag', 'Trigger', 'Handle']}

def materials():
    base_materials()
    shiny('crs', body='#0a3ab0', dark='#1e1f21', trim='#d4af37', seed=7700, rough=0.12)
    M['blue'] = M['body']
    M['blk'] = worn('crs_blk', '#212122', '#1a1a1b', metal=0.5, rough=0.5, wear='#5a5a5c', wear_rough=0.4, edge=0.6, patch=0.2, scratch=0.3, dirt=0.3, seed=7710)
    M['gold'] = worn('crs_gold', '#d4af37', '#c49a2a', metal=1.0, rough=0.16, wear='#f4dc80', wear_rough=0.1, edge=0.4, patch=0.15, scratch=0.25, dirt=0.15, seed=7711)
    M['pin'] = simple('crs_pin', '#d8b448', metal=1.0, rough=0.25)
    energy('amb', '#ffb900', 8.0)
    M['decal'] = M['pin']

def scroll(sgn, y, x0, z0, L, H, seed, flip=False):
    """gold pinstripe scrollwork: a few swept curl strokes (thin tubes) laid on a side"""
    R = random.Random(seed); out = []
    for k in range(3):
        pts = []
        for i in range(6):
            t = i / 5; xx = x0 + (L * t if not flip else -L * t); zz = z0 + H * (0.5 - 0.5 * cos(pi * t)) * (0.6 + 0.15 * k) + 6 * sin(t * 6 + k)
            pts.append(Vector((X(xx), sgn * y, Z(zz))))
        a = pts[-1]; c = 7 + 2 * k
        for j in range(1, 5):
            pts.append(a + Vector((c * cos(j * 0.9) * (1 if not flip else -1) * MMPX, 0, c * sin(j * 0.9) * MMPX)))
        out.append(tube_path('scr', pts, 0.45, M['pin'], 4))
    return out

def build_barrel():
    b = lathe('Barrel', [(X(60), 0), (X(60), 6.2), (X(330), 6.2), (X(330), 0)], 12, (0, 0))
    parts = [mat(b, M['blk'])]
    mz = lathe('mz', [(X(8), 4), (X(8), 9), (X(12), 10), (X(60), 10), (X(62), 8), (X(62), 4)], 12, (0, 0))
    for i in range(3):
        for a in range(4):
            ang = a * pi / 2 + pi / 4
            cut(mz, cyl('p', (X(18 + 13 * i), 0), 2.4, -14, 14, 'Y', 8)) if a == 0 else None
    cut(mz, cyl('p2', (0, 0), 2.4, X(30), X(32), 'X', 8))
    for i in range(3): cut(mz, cyl('p', P(18 + 13 * i, 135), 2.6, -14, 14, 'Y', 10)); cut(mz, box('pz', X(16 + 13 * i), X(20 + 13 * i) - 6, -2.6, 2.6, -14, 14))
    parts.append(mat(bevel(mz, 0.4, 1), M['blue']))
    parts.append(mat(bevel(lathe('col', [(X(62), 5), (X(62), 10.5), (X(90), 10.5), (X(90), 5)], 16, (0, 0)), 0.5, 1), M['gold']))
    for x in (68, 80): parts.append(mat(lathe('rg', [(X(x), 10), (X(x), 11.4), (X(x + 4), 11.4), (X(x + 4), 10)], 16, (0, 0)), M['gold']))
    return join('Barrel', parts)

def build_slide():
    st = [(X(235), Z(96), Z(120), 20.0, 8, 2), (X(300), Z(62), Z(120), 24.0, 12, 2), (X(420), Z(62), Z(120), 24.0, 12, 2), (X(420), Z(64), Z(120), 21.0, 11, 2),
          (X(515), Z(62), Z(120), 21.0, 11, 2), (X(520), Z(52), Z(120), 28.0, 13, 2), (X(720), Z(52), Z(120), 28.0, 13, 2), (X(725), Z(54), Z(120), 24.0, 12, 2), (X(830), Z(54), Z(120), 24.0, 12, 2)]
    s = oloft('Slide', st, crown=0.74, sh=0.5)
    through(s, [(250, 104), (300, 104), (300, 116), (250, 116)], ch=2)
    pocket(s, [(540, 84), (780, 84), (780, 98), (540, 98)], 24.0, depth=2.6, ch=3)
    parts = [mat(bevel(s, 0.5, 1), M['blue'])]
    top = oloft('rtop', [(X(700), Z(64), Z(100), 22.0, 8, 2), (X(840), Z(64), Z(100), 22.0, 8, 2), (X(840), Z(70), Z(100), 18.0, 7, 2), (X(985), Z(70), Z(100), 18.0, 7, 2)], crown=0.75)
    parts.append(mat(bevel(top, 0.5, 1), M['blk']))
    for sgn in (1, -1):
        parts += scroll(sgn, 21.4, 360, 72, 150, 30, 3 + sgn)
        parts += scroll(sgn, 21.4, 520, 72, 120, 26, 5 + sgn, flip=True)
        parts.append(kplate([(240, 100), (830, 100), (830, 102), (240, 102)], sgn, 24.0, 0.6, M['pin'], ch=0, bev=0.15))
        for k in range(14): parts.append(kplate([(300 + 37 * k, 104), (308 + 37 * k, 104), (308 + 37 * k, 118), (300 + 37 * k, 118)], sgn, 21.0 if 420 <= 300 + 37 * k < 515 else (28.0 if 520 <= 300 + 37 * k < 720 else 24.0), 2.6, M['blk'], ch=1))
        for x in (560, 580, 600, 620): parts.append(kplate([(x, 88), (x + 12, 88), (x + 12, 94), (x, 94)], sgn, 21.4, 0.8, M['amb'] if x < 580 else M['gm'], ch=0, bev=0.2))
    return belt(join('Slide', parts), Z(108), Z(112), 2.5)

def build_chassis():
    C = [(245, 120), (985, 100), (985, 250), (870, 250), (870, 320), (640, 318), (618, 306), (560, 196), (245, 186)]
    c = tprism('Chassis', cp(C, 10), 20.0, top=6, bot=9, ends=6)
    through(c, [(584, 204), (676, 198), (690, 240), (700, 300), (640, 302)], ch=8)       # big trigger-guard loop window (open triangle)
    through(c, [(250, 192), (540, 196), (540, 200), (250, 196)], ch=0)
    cut(c, cyl('thumb', P(738, 160), 22.0, -40, 40, 'Y', 24))                            # thumbhole circle
    through(c, [(250, 124), (300, 124), (300, 172), (250, 172)], ch=4)                  # underbarrel window
    for k in range(4): pocket(c, [(320 + 50 * k, 150), (360 + 50 * k, 150), (360 + 50 * k, 176), (320 + 50 * k, 176)], 20.0, depth=2.0, ch=2)
    parts = [mat(bevel(c, 0.6, 1), M['blk'])]
    for sgn in (1, -1):
        parts.append(kplate([(800, 150), (980, 140), (980, 200), (870, 210), (820, 196)], sgn, 20.0, 1.8, M['blue'], ch=8))     # blue stock panel
        parts += scroll(sgn, 21.8, 830, 150, 120, 40, 11 + sgn)
        parts += scroll(sgn, 20.4, 270, 170, 110, -20, 13 + sgn)
        # crown badge
        parts.append(kplate([(665, 148), (695, 148), (695, 162), (665, 162)], sgn, 20.0, 1.6, M['gold'], ch=1))
        for k in range(3): parts.append(kplate([(667 + 10 * k, 148), (673 + 10 * k, 148), (670 + 10 * k, 140)], sgn, 20.0, 1.6, M['gold'], ch=0, bev=0.2))
        # monogram grip panel
        parts.append(kplate([(690, 196), (740, 190), (762, 300), (720, 310), (700, 250)], sgn, 20.0, 1.2, M['blk'], ch=6, rim=2.5, depth=0.8))
        for x, y in ((540, 130), (620, 130), (900, 122), (600, 178), (690, 170)): parts.append(kpin((x, y), sgn, 20.0, 2.0, M['gold']))
        for k in range(7): parts.append(kplate([(250 + 44 * k, 176), (258 + 44 * k, 176), (258 + 44 * k, 186), (250 + 44 * k, 186)], sgn, 20.0, 2.6, M['gm'], ch=1))
        for k in range(5): parts.append(kplate([(880 + 18 * k, 214), (888 + 18 * k, 214), (888 + 18 * k, 246), (880 + 18 * k, 246)], sgn, 20.0, 2.6, M['gm'], ch=1))
    mod = oloft('mod', [(X(245), Z(122), Z(180), 24.0, 6, 8), (X(330), Z(122), Z(182), 24.0, 6, 8)], crown=0.9)
    through(mod, [(256, 128), (296, 128), (296, 170), (256, 170)], ch=4)
    parts.append(mat(bevel(mod, 0.5, 1), M['blk']))
    return belt(join('Chassis', parts), Z(180), Z(184), 2.5)

def build_stock():
    b = tprism('Stock', cp([(968, 94), (1018, 92), (1018, 250), (970, 252)], 6), 22.0, top=8, bot=8, ends=4)
    for k in range(6): pocket(b, [(1004, 110 + 22 * k), (1014, 110 + 22 * k), (1014, 124 + 22 * k), (1004, 124 + 22 * k)], 22.0, depth=2.0, ch=1)
    return mat(bevel(b, 0.6, 1), M['rub'])

def build_mag():
    m = tprism('Mag', cp([(780, 250), (868, 250), (866, 346), (786, 348)], 6), 15.0, top=1, bot=6, ends=5)
    for k in range(3): pocket(m, [(796 + 22 * k, 266), (808 + 22 * k, 266), (808 + 22 * k, 336), (796 + 22 * k, 336)], 15.0, depth=1.8, ch=2)
    return belt(mat(bevel(m, 0.5, 1), M['blue']), Z(300), Z(304), 2.0)

def build_optic():
    o = tprism('Optic', cp([(536, 50), (548, 16), (600, 8), (712, 8), (722, 20), (722, 50)], 6), 20.0, top=10, bot=2, ends=4)
    cut(o, box('scr', X(578), X(662), -30, 30, Z(46), Z(18)))
    parts = [mat(bevel(o, 0.5, 1), M['blk'])]
    parts.append(mat(bevel(tprism('hood', cp([(690, 8), (722, 6), (726, 30), (690, 26)], 3), 21.0, top=4, bot=1, ends=2), 0.4, 1), M['blue']))
    parts.append(mat(bevel(tprism('mnt', cp([(560, 50), (700, 50), (700, 60), (560, 60)], 2), 14.0, top=1, bot=0, ends=1), 0.3, 1), M['gm']))
    return join('Optic', parts)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Slide'] = build_slide(); O['Chassis'] = build_chassis(); O['Stock'] = build_stock(); log('upper')
    O['Mag'] = build_mag(); O['Optic'] = build_optic()
    dots = []
    for sgn in (1, -1):
        for i in range(12):
            for j in range(4):
                if (i - 7) ** 2 + (j - 1.5) ** 2 < 4.5 or i < 8:
                    dots.append(mat(box('d', X(582 + 6.5 * i) - 1.9, X(582 + 6.5 * i) + 1.9, *sorted((sgn * 17.5, sgn * 18.3)), Z(22 + 6.5 * j) - 1.9, Z(22 + 6.5 * j) + 1.9), M['amb']))
    O['GlowLED'] = join('GlowLED', dots + [mat(box('panel', X(662), X(578), -17.4, 17.4, Z(46), Z(18)), M['blk'])])
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(30)), 1.2, X(700) - 1, X(700) + 1, 'X', 12), M['dot'])
    O['Handle'] = join('Handle', [mat(bevel(cyl('h', (X(640), Z(133)), 4.0, 20, 34, 'Y', 12), 0.4, 1), M['gold']),
                                  mat(bevel(lathe('bolt', [(X(330), 0), (X(330), 8), (X(410), 8), (X(410), 0)], 16, (0, Z(130))), 0.5, 1), M['gold']),
                                  mat(bevel(box('hb', X(700), X(620), 18, 22, Z(136), Z(130)), 0.4, 1), M['gold'])])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(622, 182), (630, 182), (634, 200), (626, 210), (620, 206), (624, 194)]), 1), 'Y', -3.0, 3.0), 0.4, 1), M['gold'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('MONEY MAKER', 110), lambda u, v, s=sgn: ((X(480) if s > 0 else X(620)) - s * u, s * 20.9, Z(156) + v)))
        d.append(place(text_mesh('CS', 26), lambda u, v, s=sgn: ((X(716) if s > 0 else X(744)) - s * u, s * 21.4, Z(262) + v)))
    for o in d: mat(o, M['pin'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'CrimeStopper', dict(Decals='Chassis', GlowLED='Optic', OpticDot='Optic'), {'Trigger': P3(624, 182), 'Mag': P3(826, 250), 'Handle': P3(640, 133)})

run(build_all, 'crs')
