# ROOKIE'S FIRST DEFENDER - "CRIME-KILLER HK-44 tactical sidearm" (asset sheet: side, top, front, rear, details).
# Part analysis (rfd_z1 + detail boxes A/B/C):
#  slide: navy matte slide 50-340 (py 98-165) with a raked front, front sight, raised top rib, side seam lines and a gold
#    police-badge emblem (chevron shield); navy shroud panel 340-490 with a dark window, cyan + red LEDs.
#  receiver block: gunmetal block 455-500 with a gold top pin + rear sight aperture.
#  reaction cell: translucent cyan liquid canister 495-600 in a glass cylinder with gunmetal end caps, rear end cap +
#    hammer/charging spur 600-650.
#  frame: gunmetal frame 55-640 (py 165-195) with a picatinny rail under the dust cover, red/cyan ammo LED strip,
#    "CRIME-KILLER / HK-44 TACTICAL" text, blue/red status pads, two pins.
#  tactical light: 210-305 (py 200-232) on a rail clamp, lens front with ring, rear switch cap.
#  trigger guard: squared guard 325-440 that runs back into the grip front; curved trigger.
#  grip: raked grip with dark textured inset panels and finger groove, beavertail, very wide flared angled baseplate.
# 600 px ~ 222 mm -> 0.37 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'rfd', 'assets_leg_rfd', 'rfd.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 55, 140, 0.37
C0 = (-0.11, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx * 1.5, C0[1] + dy * 1.5, C0[2] + dz * 1.5)
SHOTS = {'side': (rel(0.0, 0.75, 0.0), C0), 'hero': (rel(0.42, 0.5, 0.18), C0),
         'q_front_hi': (rel(0.42, 0.35, 0.28), C0), 'q_rear_hi': (rel(-0.42, 0.35, 0.28), C0),
         'q_front_low': (rel(0.42, -0.38, -0.15), C0), 'q_rear_right': (rel(-0.42, -0.42, 0.15), C0),
         'front': (rel(0.75, 0.0, 0.0), C0), 'rear': (rel(-0.75, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 0.75), C0), 'under': (rel(0.0, 0.001, -0.75), C0)}
GROUPS = {'upper': ['Slide', 'Cell'], 'lower': ['Frame', 'Trigger', 'Light'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['nav'] = wornH('rfd_nav', '#1e2a48', '#18223c', metal=0.3, rough=0.55, wear='#6a7aa0', edge=0.5, scratch=0.3, seed=11901)
    M['gm'] = wornH('rfd_gm', '#8a8d94', '#7a7d84', metal=1.0, rough=0.3, wear='#d8dae0', edge=0.6, scratch=0.5, seed=11902)
    M['dk'] = wornH('rfd_dk', '#2a2c30', '#222428', metal=0.6, rough=0.45, wear='#60646a', edge=0.5, seed=11903)
    M['gld'] = wornH('rfd_gld', '#c8a858', '#b09040', metal=1.0, rough=0.22, wear='#f0e0a8', edge=0.5, seed=11904)
    M['glass'] = wornH('rfd_gl', '#a8e8f0', '#90d8e8', metal=0.2, rough=0.05, wear='#ffffff', edge=0.2, seed=11905)
    M['wht'] = wornH('rfd_wht', '#d8dade', '#c8cace', metal=0.2, rough=0.4, wear='#ffffff', edge=0.2, seed=11906)
    energy('cyan', '#30e8f8', 2.2); energy('red', '#ff3040', 2.0)

GLOW = []; GLOWR = []
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def CUT(ob, pts, h=60): cut(ob, _flat_prism('c', PP(pts), 'Y', -h, h))

def build_slide():
    st = ostep(50, 62, 110, 160, 11.0, 4, 3, 13.0, 98, 166) + ostep(62, 340, 98, 166, 13.0, 4, 3, 13.0, 98, 166) + ostep(340, 352, 108, 166, 12.0, 3, 3, 12.0, 112, 166) + ostep(352, 490, 112, 166, 12.0, 3, 3, 12.0, 112, 166)
    s = oloft('Slide', st, crown=0.72, sh=0.55)
    CUT(s, [(48, 98), (62, 98), (48, 160)])
    for x in range(250, 330, 10): cut(s, gbox('ser', X(x + 4), X(x), -20.0, 20.0, Z(150), Z(112)) if False else gbox('ser', X(x + 4), X(x), 12.0, 20.0, Z(158), Z(112)))
    for x in range(250, 330, 10): cut(s, gbox('ser2', X(x + 4), X(x), -20.0, -12.0, Z(158), Z(112)))
    parts = [mat(s, M['nav'])]
    parts.append(mat(oloft('rib', ostep(70, 330, 94, 100, 4.0, 1, 0), crown=0.8), M['nav']))
    parts.append(mat(oloft('fs', ostep(62, 78, 88, 96, 2.0, 0.6, 0), crown=0.8), M['dk']))
    for sgn in (1, -1):
        parts.append(PL([(100, 118), (330, 112), (330, 150), (240, 150), (210, 130), (100, 132)], sgn, 12.8, M['nav'], 1.0))
        parts.append(PL([(370, 128), (445, 128), (445, 160), (370, 160)], sgn, 11.6, M['dk'], 1.0))
        GLOW.append(mat(cyl('ld', P(375, 125), 1.4, *yy(sgn, 11.8, 13.0), 'Y', 10), M['cyan']))
        GLOWR.append(mat(cyl('ld2', P(430, 125), 1.4, *yy(sgn, 11.8, 13.0), 'Y', 10), M['red']))
        # badge: chevron shield
        parts.append(PL([(255, 122), (285, 122), (285, 142), (270, 156), (255, 142)], sgn, 13.6, M['gld'], 1.2, 0.3))
        for k in range(3): parts.append(PL([(259, 132 + k * 6), (270, 126 + k * 6), (281, 132 + k * 6), (281, 135 + k * 6), (270, 129 + k * 6), (259, 135 + k * 6)], sgn, 14.6, M['dk'], 0.6, 0.1))
        parts.append(mat(bevel(gbox('bt', X(282), X(258), *yy(sgn, 13.6, 15.0), Z(122), Z(118)), 0.2, 1), M['gld']))
    # receiver block + rear sight + gold pin
    rb = oloft('rb', ostep(455, 500, 106, 170, 14.0, 4, 2), crown=0.75)
    parts.append(mat(rb, M['gm']))
    parts.append(mat(bevel(cyl('gp', P(478, 104), 2.6, -2.5, 2.5, 'Z', 12) if False else gbox('gp', X(484), X(472), -2.5, 2.5, Z(106), Z(98)), 0.3, 1), M['gld']))
    rs = cprism('rs', cp([(458, 98), (500, 98), (500, 108), (458, 108)], 2), 6.0, 1.0); through(rs, rrect(474, 99, 484, 104, 2), ch=0.1, hw=20)
    parts.append(mat(bevel(rs, 0.3, 1), M['dk']))
    return join('Slide', parts)

def build_cell():
    g = plathe('Cell', [(X(505), 0), (X(505), 16.0), (X(590), 16.0), (X(590), 0)], 28, Z(136))
    parts = [mat(g, M['glass'])]
    GLOW.append(mat(plathe('liq', [(X(508), 0), (X(508), 14.6), (X(587), 14.6), (X(587), 0)], 24, Z(137)), M['cyan']))
    for xa, xb in ((495, 508), (587, 602)):
        parts.append(mat(bevel(plathe('ec', [(X(xa), 0), (X(xa), 17.5), (X(xb), 17.5), (X(xb), 0)], 28, Z(136)), 0.6, 1), M['gm']))
    for x in (520, 545, 570): parts.append(mat(plathe('rng', [(X(x), 0), (X(x), 16.4), (X(x + 2), 16.4), (X(x + 2), 0)], 28, Z(136)), M['gm']))
    rc = plathe('rc', [(X(600), 0), (X(600), 15.0), (X(632), 15.0), (X(638), 11.0), (X(638), 0)], 24, Z(132))
    parts.append(mat(bevel(rc, 0.5, 1), M['gm']))
    hs = cprism('hs', cp([(632, 118), (652, 112), (655, 122), (638, 132)], 2), 3.0, 0.8)
    parts.append(mat(bevel(hs, 0.3, 1), M['wht']))
    return join('Cell', parts)

def build_frame():
    st = ostep(55, 65, 168, 192, 10.0, 3, 3, 13.0, 165, 196) + ostep(65, 320, 165, 196, 13.0, 3, 3, 13.0, 165, 196) + ostep(320, 640, 165, 205, 13.0, 3, 3, 12.0, 165, 200)
    f = oloft('Frame', st, crown=0.82, sh=0.55)
    for x in range(70, 300, 18): cut(f, gbox('rt', X(x + 9), X(x), -20.0, 20.0, Z(197), Z(191)))
    rl = oloft('rl', ostep(65, 310, 194, 202, 10.0, 2, 1), crown=0.8)
    for x in range(72, 305, 18): cut(rl, gbox('rlt', X(x + 9), X(x), -20.0, 20.0, Z(204), Z(198)))
    parts = [mat(f, M['gm']), mat(rl, M['dk'])]
    # trigger guard (square) and grip-front link
    tg = cprism('tg', cp([(318, 195), (440, 195), (440, 285), (330, 288), (318, 270)], 6), 6.0, 1.8)
    through(tg, rrect(332, 200, 428, 272, 8), ch=0.3, hw=20)
    parts.append(mat(bevel(tg, 0.4, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(PL([(318, 182), (360, 182), (360, 192), (318, 192)], sgn, 12.6, M['dk'], 1.0))
        GLOWR.append(mat(gbox('lr', X(330), X(320), *yy(sgn, 13.2, 14.0), Z(190), Z(185)), M['red']))
        GLOW.append(mat(gbox('lc', X(352), X(336), *yy(sgn, 13.2, 14.0), Z(190), Z(185)), M['cyan']))
        parts += dstamp(['CRIME KILLER'], 430, 180, sgn, 13.1, 46.0, M['wht'])
        parts += dstamp(['HK44 TACTICAL'], 430, 190, sgn, 13.1, 34.0, M['wht'])
        parts.append(PL([(555, 172), (622, 172), (622, 184), (555, 184)], sgn, 12.6, M['dk'], 1.0))
        GLOW.append(mat(gbox('bp', X(585), X(560), *yy(sgn, 13.2, 13.9), Z(181), Z(175)), M['cyan']))
        GLOWR.append(mat(gbox('rp', X(617), X(592), *yy(sgn, 13.2, 13.9), Z(181), Z(175)), M['red']))
        for (x, y) in ((485, 185), (500, 185)): parts.append(mat(bevel(cyl('pin', P(x, y), 2.2, *yy(sgn, 11.5, 14.0), 'Y', 10), 0.3, 1), M['dk']))
    return join('Frame', parts)

def build_light():
    b = oloft('Light', ostep(225, 300, 202, 232, 11.0, 3, 2), crown=0.8)
    parts = [mat(b, M['nav'])]
    parts.append(mat(oloft('cl', ostep(245, 290, 195, 204, 9.0, 1, 1), crown=0.8), M['dk']))
    parts.append(mat(bevel(plathe('lh', [(X(208), 0), (X(208), 13.0), (X(228), 13.0), (X(228), 0)], 24, Z(217)), 0.5, 1), M['dk']))
    parts.append(mat(plathe('ln', [(X(205), 0), (X(205), 9.0), (X(209), 9.0), (X(209), 0)], 20, Z(217)), M['glass']))
    parts.append(mat(bevel(plathe('lc', [(X(298), 0), (X(298), 10.0), (X(310), 10.0), (X(310), 0)], 20, Z(217)), 0.5, 1), M['dk']))
    for sgn in (1, -1): parts.append(mat(bevel(cyl('ls', P(265, 217), 2.5, *yy(sgn, 10.0, 12.2), 'Y', 10), 0.3, 1), M['gm']))
    return join('Light', parts)

GRIP = [(440, 195), (500, 185), (535, 190), (548, 260), (560, 330), (570, 370), (560, 395), (460, 412), (440, 360), (430, 290), (432, 240)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 14), 14.0, 5.0)
    parts = [mat(bevel(g, 0.8, 1), M['gm'])]
    bp = cprism('bp', cp([(455, 398), (660, 318), (672, 330), (668, 338), (470, 420), (455, 415)], 6), 18.0, 4.0)
    parts.append(mat(bevel(bp, 0.6, 1), M['gm']))
    parts.append(mat(bevel(cprism('bpd', cp([(470, 412), (560, 378), (566, 392), (478, 424)], 4), 14.0, 3.0), 0.4, 1), M['dk']))
    bt = cprism('bt', cp([(500, 170), (545, 170), (545, 195), (505, 200)], 6), 11.0, 3.0)
    parts.append(mat(bevel(bt, 0.4, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(PL([(448, 245), (490, 235), (508, 330), (470, 395), (455, 330)], sgn, 13.6, M['dk'], 1.4, 0.6))
        parts.append(PL([(505, 215), (532, 215), (552, 330), (522, 340)], sgn, 13.6, M['dk'], 1.4, 0.6))
        for y in range(250, 390, 8):
            parts.append(mat(gbox('kn', X(495 - (y - 250) * 0.05), X(458 + (y - 250) * 0.1), *yy(sgn, 14.8, 15.4), Z(y + 3), Z(y)), M['gm']))
    return join('Grip', parts)
TRG = [(385, 205), (398, 205), (405, 240), (392, 262), (386, 258), (393, 238)]

def build_all():
    materials()
    O = {}
    O['Slide'] = build_slide(); O['Cell'] = build_cell(); O['Frame'] = build_frame(); O['Light'] = build_light(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['gm'])
    O['GlowCyan'] = join('GlowCyan', GLOW); O['GlowRed'] = join('GlowRed', GLOWR)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(390, 205), 'Slide': P3(300, 135)})

run(build_all, 'rfd')
