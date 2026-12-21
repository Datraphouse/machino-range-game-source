# THE ONE THAT KNOCKS - "Voidhawk Armory Model IV" crystal-core rocket launcher (violet, gunmetal, gold filigree).
# 3/4 photo tilted ~6.5 deg -> levelled to refs/leg/tok_level.png. Coordinates from that levelled grid.
# Part analysis:
#  bell: wide violet launch bell 100-300 (r 110 px) with a gold rim, dark bore, rear step collar, gold-engraved underside lug.
#  main tube: violet tube 280-600 (r 88) covered in gold geometric engraving, glowing violet split ring at 505-545.
#  receiver: gunmetal/violet block 590-860 with stacked plates, cable, gold filigree band, side shelf.
#  crystal cage: gunmetal cage 850-1010 with triangular windows showing glowing violet crystals.
#  rear tube: gunmetal tube 1000-1200 with triangular cut-out lattice, violet bulb end cap 1200-1300 + gold under-fin.
#  top: gunmetal carry handle 455-770 with gold inlays, front sight barrel 380-470, holo optic 770-1030 with violet screen,
#    swept fins 970-1060.
#  lower: frame 300-945 with "VOIDHAWK ARMORY" text, phoenix emblem, trigger guard, angled pistol grip with violet panel,
#    skeleton rear grip block, angled knurled violet foregrip on a swivel.
# 1200 px ~ 1140 mm -> 0.95 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'tok', 'assets_leg_tok', 'tok.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 100, 280, 0.95
C0 = (-0.57, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.5, 0.0), C0), 'hero': (rel(1.4, 1.6, 0.55), C0),
         'q_front_hi': (rel(1.4, 1.1, 0.85), C0), 'q_rear_hi': (rel(-1.4, 1.1, 0.85), C0),
         'q_front_low': (rel(1.4, -1.2, -0.45), C0), 'q_rear_right': (rel(-1.4, -1.3, 0.45), C0),
         'front': (rel(2.5, 0.0, 0.0), C0), 'rear': (rel(-2.5, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.5), C0), 'under': (rel(0.0, 0.001, -2.5), C0)}
GROUPS = {'upper': ['Tube', 'Receiver', 'Optic'], 'lower': ['Frame', 'Trigger', 'Fore'], 'attach': ['Rear']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['vio'] = wornH('tok_vio', '#3a2a7a', '#2e2066', metal=0.9, rough=0.25, wear='#9a88d8', edge=0.5, scratch=0.3, seed=12401)
    M['gm'] = wornH('tok_gm', '#5a5a5e', '#4a4a4e', metal=1.0, rough=0.3, wear='#c0c0c6', edge=0.6, scratch=0.6, seed=12402)
    M['gld'] = wornH('tok_gld', '#c8a058', '#b08840', metal=1.0, rough=0.22, wear='#f0dca0', edge=0.5, seed=12403)
    M['dk'] = wornH('tok_dk', '#17171c', '#111116', metal=0.5, rough=0.45, wear='#45454e', edge=0.4, seed=12404)
    M['cry'] = wornH('tok_cry', '#7a40d0', '#6030b0', metal=0.3, rough=0.1, wear='#d0b0ff', edge=0.3, seed=12405)
    energy('vglow', '#a050ff', 3.2); energy('scr', '#8060ff', 1.6)

GLOW = []
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def CUT(ob, pts, h=150): cut(ob, _flat_prism('c', PP(pts), 'Y', -h, h))
def wire(pts, sgn, y, m, r=0.5, n=3): return mat(tube_path('w', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, n), m)
def ring(a, b, r, zc, m, seg=32): return mat(bevel(plathe('rg', [(X(a), 0), (X(a), r), (X(b), r), (X(b), 0)], seg, Z(zc)), 0.6, 1), m)
def R(px): return px * MMPX
def engrave_tube(x0, x1, r, zc, n):
    # bold art-deco gold engraving wrapped on the tube (matches the ref): per sector nested V chevrons, a centre diamond,
    # axial sector borders and circumferential cell borders - raised wires following the surface
    out = []; rr = lambda xx: (r(xx) if callable(r) else r) + 0.2
    def P(xx, a): q = rr(xx); return Vector((X(xx), q * math.sin(a), Z(zc) + q * math.cos(a)))
    def W(pts, w=0.75): out.append(mat(tube_path('eg', pts, w, M['gld'], 3), M['gld']))
    da = 2 * math.pi / n; cw = max(40, (x1 - x0) // max(1, round((x1 - x0) / 58.0)))
    for k in range(n):
        a0 = da * k; e = da * 0.08
        W([P(x0, a0), P((x0 + x1) / 2.0, a0), P(x1, a0)], 0.85)            # axial sector border
        for xa in range(x0, x1 - cw + 1, cw):
            xc = xa + cw * 0.55
            for o in (0, 7, 14):                                                # nested chevrons
                W([P(xa + 3 + o, a0 + e + o * 0.004), P(xc + o * 0.6, a0 + da / 2), P(xa + 3 + o, a0 + da - e - o * 0.004)], 0.7 if o else 0.85)
            dx, dd = cw * 0.12, da * 0.12; xm = xa + cw * 0.82                 # centre diamond
            W([P(xm - dx, a0 + da / 2), P(xm, a0 + da / 2 + dd), P(xm + dx, a0 + da / 2), P(xm, a0 + da / 2 - dd), P(xm - dx, a0 + da / 2)], 0.6)
            if k == 0:
                pass
    for xb in range(x0, x1 + 1, cw):                                            # circumferential cell borders
        W([P(xb, da * t / 3.0) for t in range(3 * n + 1)], 0.8)
    return out

def build_tube():
    rb, rt = R(110), R(88)
    bell = plathe('Tube', [(X(100), rb - 10), (X(100), rb), (X(118), rb), (X(125), rb - 4), (X(215), rb - 4), (X(225), rb - 12), (X(300), rb - 12), (X(310), rt), (X(600), rt - 4), (X(600), 0), (X(250), 0), (X(250), rb - 16), (X(100), rb - 16)], 40, Z(282))
    parts = [mat(bevel(bell, 1.2, 1), M['vio'])]
    parts.append(mat(plathe('bore', [(X(244), 0), (X(244), rb - 15.5), (X(251), rb - 15.5), (X(251), 0)], 40, Z(282)), M['dk']))
    parts.append(mat(bevel(plathe('rim', [(X(97), rb - 13), (X(97), rb + 1.5), (X(106), rb + 1.5), (X(106), rb - 13)], 40, Z(282)), 0.5, 1), M['gld']))
    parts.append(ring(205, 218, rb - 2, 282, M['gm'], 40))
    for x in (318, 590): parts.append(ring(x, x + 10, rt + 2.5, 280, M['gm'], 36))
    tp = lambda x: rt - 4.0 * (x - 310) / 290.0 - 0.6
    parts += engrave_tube(330, 505, tp, 282, 10); parts += engrave_tube(548, 590, tp, 282, 10); parts += engrave_tube(240, 296, rb - 12.4, 282, 10)
    GLOW.append(mat(plathe('gr', [(X(510), rt - 6), (X(510), rt + 6), (X(522), rt + 6), (X(522), rt - 6)], 40, Z(280)), M['vglow']))
    GLOW.append(mat(plathe('gr2', [(X(532), rt - 6), (X(532), rt + 6), (X(544), rt + 6), (X(544), rt - 6)], 40, Z(280)), M['vglow']))
    parts.append(ring(522, 532, rt + 4, 280, M['gld'], 40))
    # gold underside lug
    lug = oloft('lug', ostep(220, 320, 380, 440, 26.0, 6, 4), crown=0.7)
    parts.append(mat(lug, M['gm']))
    for sgn in (1, -1):
        parts.append(PL([(232, 392), (305, 392), (300, 430), (240, 430)], sgn, 26.0, M['gld'], 0.8))
        parts.append(wire([(240, 425), (268, 398), (296, 425)], sgn, 26.9, M['dk'], 0.6))
    return join('Tube', parts)

def build_receiver():
    st = ostep(590, 605, 160, 370, 36.0, 10, 8, 44.0, 150, 375) + ostep(605, 720, 150, 375, 44.0, 12, 9, 44.0, 140, 375) + ostep(720, 735, 140, 375, 40.0, 11, 8, 40.0, 140, 375) + ostep(735, 860, 140, 375, 40.0, 11, 8, 36.0, 150, 365)
    r = oloft('Receiver', st, crown=0.62, sh=0.5)
    pocket(r, rrect(615, 300, 720, 340, 8), 44.0, depth=6.0, sides=(1, -1), ch=0.8)
    pocket(r, rrect(745, 190, 850, 235, 8), 40.0, depth=5.0, sides=(1, -1), ch=0.8)
    parts = [mat(r, M['gm'])]
    for sgn in (1, -1):
        parts.append(PL([(610, 160), (725, 152), (725, 230), (610, 235)], sgn, 44.0, M['vio'], 2.0, 0.8))
        parts.append(PL([(625, 255), (840, 255), (840, 290), (625, 290)], sgn, 42.0, M['gm'], 2.0, 0.6))
        parts.append(PL([(700, 262), (790, 262), (790, 284), (700, 284)], sgn, 44.0, M['gld'], 0.8, 0.3))
        for x in range(708, 785, 12): parts.append(wire([(x, 280), (x + 6, 266), (x + 12, 280)], sgn, 44.9, M['dk'], 0.5))
        parts.append(PL([(545, 165), (600, 160), (600, 200), (545, 205)], sgn, 40.0, M['gld'], 0.8, 0.3))
        for (x, y) in ((620, 175), (710, 175), (630, 320), (790, 330), (840, 300)): parts.append(mat(bevel(cyl('sc', P(x, y), 3.5, *yy(sgn, 33.0, 46.5), 'Y', 12), 0.3, 1), M['gm']))
        parts.append(mat(tube_path('cab', [Vector((X(x), sgn * 45.0, Z(y))) for x, y in ((735, 240), (770, 228), (820, 232), (860, 222))], 2.4, M['dk'], 6), M['dk']))
    # carry handle
    h = cprism('hd', cp([(455, 150), (480, 70), (505, 50), (690, 50), (730, 75), (770, 150), (745, 150), (700, 90), (680, 72), (520, 72), (500, 95), (485, 150)], 6), 14.0, 4.0)
    parts.append(mat(bevel(h, 0.6, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(PL([(525, 54), (680, 54), (680, 68), (525, 68)], sgn, 14.0, M['gld'], 0.7, 0.2))
        parts.append(PL([(487, 100), (500, 80), (505, 140), (492, 145)], sgn, 14.0, M['gld'], 0.7, 0.2))
    # front sight barrel
    fs = plathe('fs', [(X(380), 0), (X(380), 12.0), (X(470), 12.0), (X(470), 0)], 20, Z(130))
    parts.append(mat(bevel(fs, 0.5, 1), M['gm']))
    parts.append(mat(plathe('fsb', [(X(378), 0), (X(378), 7.0), (X(383), 7.0), (X(383), 0)], 16, Z(130)), M['dk']))
    parts.append(mat(bevel(gbox('fsm', X(475), X(445), -10.0, 10.0, Z(185), Z(135)), 0.8, 1), M['gm']))
    return join('Receiver', parts)

def build_optic():
    o = oloft('Optic', ostep(780, 800, 60, 150, 22.0, 6, 4, 26.0, 50, 150) + ostep(800, 1000, 50, 150, 26.0, 7, 5, 24.0, 55, 145) + ostep(1000, 1028, 70, 130, 20.0, 5, 4, 16.0, 80, 120), crown=0.68)
    through(o, rrect(805, 62, 880, 128, 8), ch=0.6, hw=40)
    parts = [mat(o, M['gm'])]
    GLOW.append(mat(gbox('scr', X(880), X(805), -1.0, 1.0, Z(128), Z(62)), M['scr']))
    for sgn in (1, -1):
        parts.append(PL([(890, 58), (995, 62), (995, 140), (890, 140)], sgn, 26.0, M['vio'], 1.6, 0.6))
        parts.append(wire([(895, 135), (945, 70), (990, 135)], sgn, 27.8, M['gld'], 0.6))
        parts.append(mat(bevel(cyl('ok', P(998, 100), 9.0, *yy(sgn, 22.0, 30.0), 'Y', 16), 0.6, 1), M['gm']))
    parts.append(mat(bevel(gbox('om', X(960), X(820), -16.0, 16.0, Z(158), Z(145)), 0.6, 1), M['dk']))
    for x in (830, 940): parts.append(mat(bevel(gbox('oc', X(x + 18), X(x), -20.0, 20.0, Z(162), Z(140)), 0.5, 1), M['gm']))
    # swept fins
    for sgn in (1, -1):
        parts.append(mat(bevel(cprism('fin', cp([(965, 160), (1030, 168), (1060, 192), (980, 192)], 3), 3.0, 0.8, sgn * 30.0), 0.3, 1), M['gm']))
    return join('Optic', parts)

def build_rear():
    rc = R(76); rr = R(46); rbulb = R(58)
    cage = plathe('Rear', [(X(1005), 0), (X(1005), rc - 4), (X(1020), rr + 6), (X(1200), rr), (X(1200), 0)], 32, Z(262))
    for k in range(6):
        a = 2 * math.pi * k / 6 + 0.5
        cz, cy = math.cos(a), math.sin(a)
        # triangular windows around the cage
        for (x0, flip) in ((880, 1), (945, -1)):
            pts = [(x0, -12 * flip), (x0 + 55, -12 * flip), (x0 + 27, 14 * flip)]
            vs = [Vector((X(px), 0, 0)) for px, _ in pts]
    for x0 in (1040, 1095, 1150):
        through(cage, [(x0, 275), (x0 + 45, 275), (x0 + 22, 245)], ch=0.6, hw=120)
    parts = [mat(cage, M['gm'])]
    # open crystal cage 850-1010: end collars + zigzag struts forming triangular windows
    parts.append(mat(bevel(plathe('cg0', [(X(848), rc - 14), (X(848), rc), (X(866), rc), (X(866), rc - 14)], 32, Z(262)), 0.6, 1), M['gm']))
    parts.append(mat(bevel(plathe('cg1', [(X(990), rc - 14), (X(990), rc), (X(1008), rc), (X(1008), rc - 14)], 32, Z(262)), 0.6, 1), M['gm']))
    parts.append(mat(bevel(plathe('cg2', [(X(924), rc - 8), (X(924), rc - 2), (X(934), rc - 2), (X(934), rc - 8)], 32, Z(262)), 0.4, 1), M['gld']))
    NS = 7
    for k in range(NS):
        pts = []
        for j, xx in enumerate((864, 897, 929, 961, 992)):
            aa = 2 * math.pi * (k + 0.5 * (j % 2)) / NS
            pts.append(Vector((X(xx), (rc - 4) * math.sin(aa), Z(262) + (rc - 4) * math.cos(aa))))
        parts.append(mat(tube_path('st', pts, 2.6, M['gm'], 6), M['gm']))
    # faceted crystal shards pushing out through the cage windows (6-sided, pointed)
    for k in range(7):
        a = 2 * math.pi * k / 7 + 0.3
        xc = 880 + (k * 19) % 120
        L = 30.0 + (k % 3) * 8
        sh = plathe('shard', [(-L * 0.6, 0), (-L * 0.3, 7.0), (L * 0.3, 7.0), (L * 0.6, 0)], 6, 0)
        sh.rotation_euler = (-a, 0, 0.5 * (1 if k % 2 else -1)); sh.rotation_mode = 'XYZ'
        sh.location = (X(xc), (rc - 14) * math.sin(a), Z(262) + (rc - 14) * math.cos(a))
        parts.append(mat(sh, M['cry']))
    GLOW.append(mat(plathe('coreg', [(X(852), 0), (X(852), rc - 20), (X(1015), rc - 20), (X(1015), 0)], 24, Z(262)), M['vglow']))
    parts.append(mat(plathe('rcore', [(X(1020), 0), (X(1020), rr - 10), (X(1195), rr - 10), (X(1195), 0)], 20, Z(255)), M['vio']))
    for x in (850, 1000, 1030, 1195): parts.append(ring(x, x + 12, (rc if x < 1010 else rr) + 3, 262 if x < 1010 else 255, M['gm'], 32))
    bulb = plathe('bulb', [(X(1195), 0), (X(1195), rbulb - 10), (X(1210), rbulb), (X(1280), rbulb), (X(1300), rbulb - 14), (X(1300), 0)], 36, Z(248))
    parts.append(mat(bevel(bulb, 0.8, 1), M['vio']))
    parts.append(ring(1268, 1280, rbulb + 1.5, 248, M['gld'], 36))
    fin = oloft('rfin', ostep(1185, 1245, 290, 345, 16.0, 5, 4), crown=0.7)
    parts.append(mat(fin, M['gm']))
    for sgn in (1, -1): parts.append(PL([(1195, 300), (1240, 300), (1236, 338), (1198, 338)], sgn, 16.0, M['gld'], 0.8))
    return join('Rear', parts)

def build_frame():
    st = ostep(300, 320, 365, 445, 26.0, 7, 6, 30.0, 360, 460) + ostep(320, 600, 360, 460, 30.0, 8, 7, 30.0, 360, 455) + ostep(600, 615, 360, 455, 28.0, 8, 7, 28.0, 360, 400) + ostep(615, 945, 360, 400, 28.0, 8, 7, 26.0, 360, 395)
    f = oloft('Frame', st, crown=0.66, sh=0.5)
    pocket(f, rrect(345, 375, 465, 440, 8), 30.0, depth=4.0, sides=(1, -1), ch=0.6)
    parts = [mat(f, M['vio'])]
    for sgn in (1, -1):
        parts += dstamp(['VOIDHAWK ARMORY  MODEL IV'], 790, 382, sgn, 26.6, 150.0, M['gld'])
        parts += dstamp(['UBB 5396568'], 680, 388, sgn, 27.4, 45.0, M['gld'])
        parts += dstamp(['WARNING HIGH ENERGY', 'KEEP CLEAR OF BELL'], 400, 400, sgn, 26.1, 80.0, M['gld'])
        parts.append(PL([(462, 388), (472, 380), (482, 388), (478, 410), (472, 418), (466, 410)], sgn, 30.6, M['gld'], 0.6, 0.1))
        for f2 in (1, -1): parts.append(PL([(472 + f2 * 3, 392), (472 + f2 * 16, 380), (472 + f2 * 14, 396), (472 + f2 * 5, 404)], sgn, 30.6, M['gld'], 0.6, 0.1))
        for (x, y) in ((330, 405), (590, 440), (625, 375), (930, 380)): parts.append(mat(bevel(cyl('fs', P(x, y), 3.5, *yy(sgn, 25.0, 31.5), 'Y', 12), 0.3, 1), M['gm']))
    # trigger guard + grip + rear block
    sk = cprism('sk', cp([(600, 400), (800, 395), (945, 385), (930, 440), (840, 500), (795, 545), (715, 540), (700, 500), (690, 485), (610, 485)], 12), 18.0, 5.0)
    through(sk, rrect(625, 410, 690, 470, 14), ch=0.6, hw=40)
    through(sk, [(790, 470), (830, 425), (900, 410), (860, 455)], ch=0.6, hw=40)
    parts.append(mat(bevel(sk, 0.6, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(PL([(712, 440), (770, 420), (790, 520), (730, 530)], sgn, 18.0, M['vio'], 2.0, 0.6))
        for y in range(450, 520, 12): parts.append(wire([(722, y), (778, y - 8)], sgn, 20.3, M['dk'], 0.6))
        parts.append(PL([(820, 400), (930, 395), (920, 425), (830, 445)], sgn, 18.0, M['vio'], 1.6, 0.6))
        parts += dstamp(['CAUTION'], 880, 410, sgn, 19.8, 34.0, M['gld'])
    return join('Frame', parts)

def build_fore():
    sw = plathe('Fore', [(X(410), 0), (X(410), 14.0), (X(500), 14.0), (X(500), 0)], 20, Z(462))
    parts = [mat(bevel(sw, 0.6, 1), M['gm'])]
    parts.append(mat(bevel(gbox('swm', X(470), X(440), -10.0, 10.0, Z(462), Z(448)), 0.5, 1), M['gm']))
    from mathutils import Matrix
    a = Vector((X(440), 0.0, Z(475))); b = Vector((X(290), 0.0, Z(670)))
    d = b - a; L = d.length
    prof = [(0, 0), (0, 15.0), (0.06 * L, 15.0), (0.06 * L, 17.0)]
    x = 0.12 * L
    prof.append((x, 17.0))
    for k in range(10):
        prof += [(x, 18.2), (x + 0.025 * L, 18.2), (x + 0.025 * L, 17.0), (x + 0.075 * L, 17.0)]
        x += 0.075 * L
    prof += [(0.88 * L, 17.0), (0.88 * L, 15.0), (0.93 * L, 15.0), (0.93 * L, 17.5), (L, 17.5), (L, 0)]
    fg = plathe('fg', prof, 20, 0.0)
    th = math.atan2(-d.z, d.x)
    fg.data.transform(Matrix.Translation(a) @ Matrix.Rotation(th, 4, 'Y')); fg.data.update()
    parts.append(mat(bevel(fg, 0.4, 1), M['vio']))
    return join('Fore', parts)
TRG = [(640, 405), (655, 405), (660, 432), (648, 448), (640, 444), (650, 430)]

def build_all():
    materials()
    O = {}
    O['Tube'] = build_tube(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic(); O['Rear'] = build_rear()
    O['Frame'] = build_frame(); O['Fore'] = build_fore()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gld'])
    O['GlowVio'] = join('GlowVio', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(645, 405)})

run(build_all, 'tok')
