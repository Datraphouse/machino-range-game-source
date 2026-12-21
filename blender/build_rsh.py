# RADICAL SHOTTY - "JR-01 First Timer" toy-bright pump shotgun: lime-green wide handguard with a top rail, slot rows and a clear blue
# window showing a green spring, gunmetal barrel with a ringed muzzle, white under-tube with a red ribbed cap and blue tip, clear blue
# receiver with green/orange gears inside, orange lower receiver + trigger guard, white strut, grey grip with orange base, white
# stock with orange collar and butt, "JR-01" and "FIRST TIMER" stamps, ammo pips, rear charging knob.
# Part research (pump shotgun): barrel over magazine tube, slide fore-end on action bars, receiver with ejection window, trigger
# group, grip, buttstock. Ref sheet gives side + top + front views, so widths are taken from the top view (hw per zone).
# Method: oloft chamfered sections, plathe tubes with ring rhythm, layered plates, rrect/_flat_prism cuts (never cp() through-cuts).
# Ref: Legendary Grade/Radical Shotty.jpg (side view top-left). 1010 px ~ 910 mm -> 0.9 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'rsh', 'assets_leg_rsh', 'rsh.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 10, 140, 0.9
C0 = (-0.45, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.2, 0.0), C0), 'hero': (rel(1.2, 1.45, 0.5), C0),
         'q_front_hi': (rel(1.2, 1.0, 0.8), C0), 'q_rear_hi': (rel(-1.2, 1.0, 0.8), C0),
         'q_front_low': (rel(1.2, -1.1, -0.42), C0), 'q_rear_right': (rel(-1.2, -1.2, 0.42), C0),
         'front': (rel(2.2, 0.0, 0.0), C0), 'rear': (rel(-2.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.2), C0), 'under': (rel(0.0, 0.001, -2.2), C0)}
GROUPS = {'upper': ['Barrel', 'Pump', 'Receiver'], 'lower': ['Lower', 'Trigger'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['lime'] = wornH('rsh_lime', '#8acc28', '#7abc20', metal=0.1, rough=0.35, wear='#d0f090', edge=0.4, patch=0.1, scratch=0.15, seed=11501)
    M['org'] = wornH('rsh_org', '#f06418', '#e05410', metal=0.1, rough=0.35, wear='#ffb080', edge=0.4, patch=0.1, seed=11502)
    M['wht'] = wornH('rsh_wht', '#e8eaee', '#dcdee4', metal=0.1, rough=0.3, wear='#ffffff', edge=0.3, patch=0.1, seed=11503)
    M['gm'] = wornH('rsh_gm', '#6a6c70', '#5a5c60', metal=1.0, rough=0.28, wear='#c0c4c8', edge=0.6, scratch=0.4, seed=11504)
    M['gry'] = wornH('rsh_gry', '#5a5c62', '#4a4c52', metal=0.1, rough=0.6, wear='#909098', edge=0.3, seed=11505)
    M['red'] = wornH('rsh_red', '#a01828', '#901020', metal=0.6, rough=0.3, wear='#e07080', edge=0.4, seed=11506)
    M['blu'] = wornH('rsh_blu', '#2a6ad0', '#1a5ac0', metal=0.2, rough=0.12, wear='#90c0ff', edge=0.3, seed=11507)
    M['dk'] = wornH('rsh_dk', '#1e2024', '#16181c', metal=0.5, rough=0.45, wear='#505458', edge=0.5, seed=11508)
    energy('cyan', '#40f0ff', 1.6)

GLOW = []
def ring(n, a, b, r, z, m, segs=24): return mat(plathe(n, [(X(a), 0), (X(a), r), (X(b), r), (X(b), 0)], segs, Z(z)), m)
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def gear(cx, cy, r, sgn, d, m, n=12):
    out = [mat(bevel(cyl('g', P(cx, cy), r, *yy(sgn, d - 3.0, d), 'Y', 24), 0.4, 1), m)]
    for k in range(n):
        a = 2 * math.pi * k / n; rp = r / MMPX + 1.5
        out.append(mat(gbox('gt', X(cx + rp * math.cos(a) + 2.5), X(cx + rp * math.cos(a) - 2.5), *yy(sgn, d - 3.0, d), Z(cy + rp * math.sin(a) + 2.5), Z(cy + rp * math.sin(a) - 2.5)), m))
    out.append(mat(cyl('gh', P(cx, cy), r * 0.3, *yy(sgn, d - 3.5, d + 0.8), 'Y', 6), M['dk']))
    return out

def build_barrel():
    b = plathe('Barrel', [(X(85), 0), (X(85), 12.0), (X(270), 12.0), (X(270), 0)], 24, Z(140))
    parts = [mat(b, M['gm'])]
    parts.append(mat(plathe('mz', [(X(10), 0), (X(10), 12.5), (X(88), 12.5), (X(88), 0)], 24, Z(140)), M['gm']))
    for x in range(14, 84, 12): parts.append(mat(bevel(plathe('mr', [(X(x), 0), (X(x), 14.5), (X(x + 7), 14.5), (X(x + 7), 0)], 24, Z(140)), 0.4, 1), M['gm']))
    parts.append(mat(plathe('mzi', [(X(8), 0), (X(8), 9.0), (X(12), 9.0), (X(12), 0)], 16, Z(140)), M['dk']))
    t = plathe('tube', [(X(65), 0), (X(65), 13.0), (X(72), 15.0), (X(195), 15.0), (X(195), 0)], 24, Z(180))
    parts.append(mat(t, M['wht']))
    parts.append(mat(plathe('cap', [(X(192), 0), (X(192), 16.0), (X(250), 16.0), (X(250), 0)], 24, Z(180)), M['red']))
    for x in range(196, 246, 8): parts.append(mat(bevel(plathe('cr', [(X(x), 0), (X(x), 17.5), (X(x + 4), 17.5), (X(x + 4), 0)], 24, Z(180)), 0.3, 1), M['red']))
    parts.append(mat(plathe('tip', [(X(60), 0), (X(60), 6.0), (X(125), 6.0), (X(125), 0)], 12, Z(205)), M['blu']))
    parts.append(mat(gbox('tipm', X(125), X(110), -5.0, 5.0, Z(205), Z(190)), M['gm']))
    parts.append(mat(gbox('clamp', X(190), X(178), -10.0, 10.0, Z(196), Z(146)), M['gm']))
    return join('Barrel', parts)

def build_pump():
    st = ostep(220, 250, 200, 240, 28.0, 8, 8, 40.0, 112, 245) + ostep(250, 495, 112, 245, 40.0, 14, 12, 40.0, 112, 236) + ostep(495, 540, 112, 236, 40.0, 14, 12, 34.0, 112, 215)
    p = oloft('Pump', st, crown=0.78, sh=0.5)
    for x in range(265, 520, 40): through(p, rrect(x, 124, x + 26, 132, 3), ch=0.3, hw=90)
    pocket(p, rrect(318, 148, 488, 214, 8), 40.0, depth=9.0, sides=(1, -1), ch=1.0)
    for x in range(258, 530, 14): cut(p, gbox('rt', X(x + 6), X(x), -24.0, 24.0, Z(114), Z(108)))
    parts = [mat(p, M['lime'])]
    for sgn in (1, -1):
        parts.append(PL([(320, 150), (486, 150), (486, 212), (320, 212)], sgn, 30.6, M['blu'], 0.8, 0.3))
        pts = [Vector((X(330 + t * 2.0), sgn * 33.0, Z(181) + 18.0 * math.sin(t * 0.55))) for t in range(76)]
        parts.append(mat(tube_path('spring', pts, 1.8, M['lime'], 6), M['lime']))
        parts += dstamp(['FIRST', 'TIMER'], 282, 195, sgn, 39.8, 48.0, M['wht'])
        for k in range(4): GLOW.append(mat(bevel(gbox('pip', X(494 + k * 7 + 5), X(494 + k * 7), *yy(sgn, 35.0, 39.0), Z(156), Z(146)), 0.3, 1), M['cyan']))
        parts.append(mat(bevel(gbox('sl', X(510), X(490), *yy(sgn, 38.0, 41.0), Z(190), Z(184)), 0.4, 1), M['dk']))
    return join('Pump', parts)

def build_receiver():
    st = ostep(535, 550, 118, 212, 30.0, 10, 8, 34.0, 115, 214) + ostep(550, 790, 115, 214, 34.0, 12, 8, 32.0, 120, 205) + ostep(790, 802, 120, 205, 32.0, 10, 8, 28.0, 126, 200)
    r = oloft('Receiver', st, crown=0.74, sh=0.55)
    pocket(r, rrect(560, 125, 770, 170, 10), 34.0, depth=8.0, sides=(1, -1), ch=0.8)
    parts = [mat(r, M['blu'])]
    for sgn in (1, -1):
        parts += gear(575, 160, 13.0, sgn, 31.0, M['org'], 12)
        parts += gear(612, 145, 16.0, sgn, 31.5, M['lime'], 14)
        parts.append(mat(bevel(cyl('blob', P(705, 150), 14.0, *yy(sgn, 28.0, 31.2), 'Y', 16), 0.6, 1), M['blu']))
        parts.append(mat(bevel(cyl('gbtn', P(690, 188), 9.0, *yy(sgn, 33.0, 37.0), 'Y', 16), 0.5, 1), M['lime']))
        parts.append(mat(bevel(cyl('gbtn2', P(690, 188), 5.0, *yy(sgn, 34.0, 38.0), 'Y', 12), 0.4, 1), M['dk']))
        parts.append(PL([(560, 120), (790, 122), (790, 132), (560, 130)], sgn, 31.5, M['wht'], 1.0))
    knob = oloft('knob', ostep(640, 660, 82, 115, 6.0, 2, 1), crown=0.8)
    parts.append(mat(knob, M['org']))
    parts.append(mat(bevel(cyl('kb', P(650, 88), 6.0, -10.0, 10.0, 'Y', 12), 0.5, 1), M['org']))
    return join('Receiver', parts)

def build_lower():
    st = ostep(560, 575, 178, 212, 22.0, 6, 5, 28.0, 172, 216) + ostep(575, 830, 172, 216, 28.0, 8, 6, 28.0, 140, 205)
    l = oloft('Lower', st, crown=0.8, sh=0.5)
    parts = [mat(l, M['org'])]
    tg = cprism('tg', cp([(640, 205), (790, 205), (780, 238), (700, 245), (655, 232)], 10), 9.0, 3.0)
    through(tg, rrect(672, 212, 768, 236, 10), ch=0.3, hw=30)
    parts.append(mat(bevel(tg, 0.5, 1), M['org']))
    for sgn in (1, -1):
        parts.append(mat(tube_path('strut', [Vector((X(x), sgn * 24.0, Z(y))) for x, y in ((540, 205), (600, 185), (660, 160), (740, 140))], 4.0, M['wht'], 8), M['wht']))
        parts.append(mat(bevel(gbox('arrow', X(752), X(738), *yy(sgn, 27.5, 30.0), Z(194), Z(186)), 0.3, 1), M['blu']))
    g = cprism('grip', cp([(735, 215), (800, 215), (815, 300), (790, 315), (760, 300), (745, 260)], 12), 14.0, 6.0)
    parts.append(mat(bevel(g, 0.8, 1), M['gry']))
    for sgn in (1, -1):
        for y in range(240, 300, 10): parts.append(mat(gbox('gr', X(800), X(755 + (y - 240) * 0.3), *yy(sgn, 12.5, 14.6), Z(y + 4), Z(y)), M['dk']))
    parts.append(mat(bevel(cprism('gbase', cp([(755, 295), (815, 290), (825, 318), (770, 325)], 8), 16.0, 5.0), 0.6, 1), M['org']))
    return join('Lower', parts)

def build_stock():
    st = ostep(780, 830, 128, 205, 28.0, 9, 6, 28.0, 126, 210) + ostep(830, 842, 130, 210, 28.0, 9, 6, 24.0, 134, 214)
    st += ostep(842, 988, 134, 214, 24.0, 10, 8, 20.0, 136, 250) + ostep(988, 1000, 132, 252, 20.0, 8, 6, 18.0, 128, 252) + ostep(1000, 1020, 128, 252, 18.0, 6, 5, 16.0, 140, 245)
    s = oloft('Stock', st, crown=0.78, sh=0.5)
    parts = [mat(s, M['wht'])]
    col = plathe('col', [(X(780), 0), (X(780), 27.0), (X(830), 27.0), (X(830), 0)], 8, Z(168))
    parts.append(mat(bevel(col, 1.5, 1), M['org']))
    parts.append(mat(oloft('butt', ostep(988, 1022, 128, 252, 21.0, 7, 6), crown=0.8), M['org']))
    for sgn in (1, -1):
        parts += dstamp(['JR-01'], 935, 165, sgn, 23.0, 75.0, M['lime']) if False else []
        parts.append(PL([(885, 150), (985, 150), (985, 180), (885, 180)], sgn, 22.5, M['wht'], 1.2))
        parts += dstamp(['JR 01'], 935, 165, sgn, 23.8, 70.0, M['lime'])
        parts.append(mat(bevel(gbox('lstrip', X(985), X(890), *yy(sgn, 22.0, 24.6), Z(188), Z(182)), 0.3, 1), M['lime']))
        parts.append(mat(bevel(gbox('bsl', X(870), X(845), *yy(sgn, 23.0, 25.5), Z(175), Z(158)), 0.5, 1), M['org']))
    return join('Stock', parts)
TRG = [(720, 205), (732, 205), (735, 232), (724, 234)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Pump'] = build_pump(); O['Receiver'] = build_receiver(); O['Lower'] = build_lower(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['org'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(726, 205), 'Pump': P3(380, 180)})

run(build_all, 'rsh')
