# ALL-TRUSTED v2 parts (exec'd by build_atx.py). px = refs/myth/atx_side.png (ref as-is, muzzle left),
# X = (970 - u) * 0.64, Z = (335 - v) * 0.64 (mm). Old game frame kept (muzzle X = 595). True ref widths (memory true-ref-widths).
# Ref parts: octagonal muzzle block + slotted brake; olive barrel shroud with top step plate, vent bars, serial + hazard decal;
# skeleton thumbhole fore-frame running into a slanted under-rail; dark coil housing with copper coil windows + hex mesh
# grilles (Drum spins); olive front clamp plate; olive charging Handle with red rings; railed receiver with boxed optic;
# rear receiver panel with LED readout, our gear emblem + "CITY ARMORY"; stock with round thumbhole and rubber butt pad;
# pistol grip + trigger. Moving: Drum, Handle, Trigger; Grenade hidden (reload prop).
exec(open(os.path.join(_d, 'spd_parts.py'), encoding='utf8').read().split('\ndef cp3')[0])
BV = 335
HS, HC, HK, HR, HG, HF = 20.0, 24.0, 28.0, 22.0, 14.0, 16.0
def sl(pts, hw, ch, m, r=4, yc=0.0): return slab('s', pts, hw, ch, m, r, yc)
def tube(u0, u1, r, v, m, seg=28): return mat(plathe('t', [(X(u0), 0), (X(u0), r), (X(u1), r), (X(u1), 0)], seg, Z(v)), m)
def ring(u0, u1, r0, r1, v, m, seg=28): return mat(plathe('r', [(X(u0), r0), (X(u0), r1), (X(u1), r1), (X(u1), r0)], seg, Z(v)), m)
def gear2(u, v, R, s, y, m, teeth=8):
    o = []
    for k in range(teeth):
        a = 2 * math.pi * k / teeth; t = 0.26
        P = [(u + R * .62 * math.cos(a - t), v + R * .62 * math.sin(a - t)), (u + R * math.cos(a - t * .6), v + R * math.sin(a - t * .6)),
             (u + R * math.cos(a + t * .6), v + R * math.sin(a + t * .6)), (u + R * .62 * math.cos(a + t), v + R * .62 * math.sin(a + t))]
        o.append(PL(P, s, y, m, 0.5, 0.1))
    o.append(loopl(circ(u, v, R * .5, 18), s * (y + .3), m, 0.9))
    return o

def build_brake():
    b = sl([(40, 252), (52, 236), (104, 232), (112, 248), (112, 384), (104, 398), (52, 400), (40, 384)], HS + 1.0, 7.0, M['dk'], 3)
    p = [b, sl([(108, 290), (160, 290), (160, 382), (108, 382)], HS - 4, 2.0, M['stl'], 3)]
    for u0 in (60, 86):
        for s in (1, -1): cut(b, gbox('bs', X(u0 + 16), X(u0), s * 6, s * 40, Z(352), Z(318)))
    p.append(tube(36, 46, 13.0, BV, M['blk'], 24))
    return J('Brake', p)

def build_shroud():
    S_ = OL('Shroud', [(110, 240, 386, HS - 4, 9, 8), (360, 230, 380, HS - 1.5, 10, 8), (470, 226, 374, HS, 12, 10), (560, 224, 372, HS - 1, 12, 10)], M['ol'], 1.0)
    for s in (1, -1):
        dside_slots(S_, s, HS, [(178, 308, 190, 352), (198, 308, 210, 352), (218, 308, 230, 352)], depth=3.0, r=2)
        dside_slots(S_, s, HS, [(256, 322, 270, 336)], depth=3.0, r=6)
    p = [S_]
    p.append(sl([(370, 228), (380, 220), (560, 214), (560, 232), (370, 240)], HS - 5, 1.6, M['ol'], 3))           # top step plate
    p.append(sl([(110, 236), (360, 228), (360, 240), (110, 248)], HS - 7, 1.0, M['dk'], 2))
    for s in (1, -1):
        y = s * HS
        p.append(line([(115, 290), (330, 290), (380, 356), (560, 352)], y, M['dk'], 0.5))
        p.append(text_plate('SN CT-AS-V98S4', 470, 284, 11, s, HS + 0.3, M['wh']))
        p.append(PL([(512, 296), (522, 314), (502, 314)], s, HS, M['brs'], 0.5, 0.1))
        p += dscrews([(130, 360), (540, 260)], s, HS, 1.8, M['stl'], 0.8)
        for u in (300, 420): p.append(sl([(u, 238), (u + 8, 238), (u + 8, 384), (u, 384)], HS + 0.6, 1.2, M['dk'], 2))
    return J('Shroud', snap2(p))

def build_frame():
    F = sl([(210, 388), (560, 372), (560, 640), (470, 652), (420, 630), (392, 604), (292, 426), (226, 426), (210, 410)], HF, 9.0, M['ol'], 8)
    through(F, [(372, 402), (500, 402), (500, 572), (474, 586), (450, 586)], ch=1.0, hw=40)
    p = [F]
    bar = sl([(540, 600), (1000, 520), (1004, 548), (560, 640)], HF - 3, 6.5, M['dk'], 3); p.append(bar)
    for k in range(10):
        u = 600 + 40 * k; v = 600 - (u - 540) * 80 / 460
        p.append(sl([(u, v - 4), (u + 12, v - 6), (u + 12, v + 30), (u, v + 32)], HF - 1.5, 2.0, M['dk'], 2))
    p.append(sl([(520, 252), (636, 252), (644, 270), (644, 600), (560, 604), (520, 566)], HC + 4, 8.0, M['ol'], 5))   # front clamp plate
    for s in (1, -1):
        p += dscrews([(600, 560)], s, HC + 4, 2.0, M['stl'], 0.9)
        p.append(sl(rrect(594, 320, 612, 336, 4), 1.0, 0.3, M['dk'], 2, s * (HC + 4.4)))
    return J('Frame', snap2(p))

def build_receiver():
    p = []
    H = OL('hs', [(600, 240, 530, HC - 5, 9, 9), (640, 236, 560, HC, 12, 12), (900, 236, 560, HC, 12, 12), (906, 250, 556, HC - 3, 10, 10)], M['dk'], 1.0)
    for s in (1, -1):
        pocket(H, rrect(644, 266, 792, 332, 8), HC, depth=10, sides=(s,), ch=1.0)
        pocket(H, rrect(644, 482, 860, 542, 8), HC, depth=10, sides=(s,), ch=1.0)
        pocket(H, rrect(800, 262, 846, 340, 6), HC, depth=2.0, sides=(s,), ch=0.6)
        pocket(H, rrect(674, 360, 760, 398, 8), HC, depth=2.0, sides=(s,), ch=0.6); pocket(H, rrect(770, 360, 850, 398, 8), HC, depth=2.0, sides=(s,), ch=0.6)
    p.append(H)
    R_ = OL('Receiver', [(540, 222, 260, HR - 4, 8, 5), (900, 216, 380, HR, 11, 8), (980, 206, 380, HR + 1, 11, 8), (1240, 190, 330, HR + 1, 11, 8)], M['ol'], 1.0)
    p.append(R_)
    p.append(sl([(546, 202), (1000, 198), (1000, 222), (546, 226)], 11.0, 1.6, M['dk'], 2))                      # top rail
    for k in range(18): p.append(sl(rrect(552 + 24 * k, 194, 566 + 24 * k, 202, 1), 11.0, 0.5, M['dk'], 1))
    for s in (1, -1):
        p.append(sl(rrect(926, 252, 1106, 336, 10), 1.6, 0.6, M['dk'], 3, s * (HR + 0.9)))                       # readout panel
        p += gear2(1052, 276, 15, s, HR + 1.6, M['wh'])
        p.append(text_plate('CITY ARMORY', 1056, 302, 11, s, HR + 1.95, M['wh']))
        p.append(text_plate('MODEL 8-06110', 1180, 270, 10, s, HR + 1.95, M['wh']))
        p.append(sl(rrect(1114, 252, 1236, 274, 4), 1.0, 0.3, M['dk'], 2, s * (HR + 1.4)))
        p.append(sl(rrect(1150, 284, 1236, 300, 4), 1.0, 0.3, M['dk'], 2, s * (HR + 1.4)))
        p += dscrews([(918, 230), (960, 236), (1010, 236)], s, HR, 1.8, M['stl'], 0.8)
    return J('Receiver', snap2(p))

def build_drum():
    p = []
    for v, r in ((300, 18.0), (512, 16.0)):
        p.append(tube(650, 860, r - 5, v, M['dk'], 24))
        for k in range(14): p.append(ring(656 + 14 * k, 666 + 14 * k, r - 5, r, v, M['cop'], 28))
    for v in (379,):
        for u0, u1 in ((674, 760), (770, 850)):
            g = sl(rrect(u0 + 3, v - 16, u1 - 3, v + 16, 6), HC - 2.4, 0.4, M['blk'], 2)
            for s in (1, -1):
                for i in range(int((u1 - u0 - 10) / 9)):
                    for j in range(3): cut(g, cyl('mh', (X(u0 + 8 + 9 * i + (4 if j % 2 else 0)), Z(v - 10 + 10 * j)), 1.6, s * (HC - 3), s * (HC + 1), 'Y', 6))
            p.append(g)
    return J('Drum', p)

def build_handle():
    p = []
    for sg in (1, -1):
        yy = sg * (HC + 1)
        p.append(mat(plathe('hd', [(X(616), 0), (X(616), 13), (X(624), 17.6), (X(896), 17.6), (X(904), 13), (X(904), 0)], 32, Z(432), yy), M['ol']))
        for u in (700, 722, 858, 878): p.append(mat(plathe('hr', [(X(u), 17.2), (X(u), 18.4), (X(u + 5), 18.4), (X(u + 5), 17.2)], 32, Z(432), yy), M['red']))
        for u in (640, 880): p.append(mat(plathe('hm', [(X(u - 8), 0), (X(u - 8), 8), (X(u + 8), 8), (X(u + 8), 0)], 16, Z(432), sg * (HC - 2)), M['dk']))
    return J('Handle', p)

def build_stock():
    S_ = OL('sk', [(980, 380, 520, HK - 9, 8, 8), (1004, 330, 548, HK - 6, 12, 12), (1120, 330, 503, HK - 5, 12, 12), (1240, 330, 458, HK - 4, 12, 12)], M['ol'], 1.0)
    through(S_, circ(1043, 382, 34, 24), ch=1.2, hw=40)
    for sg in (1, -1): pocket(S_, [(1090, 350), (1220, 350), (1220, 450), (1100, 490)], HK - 5, depth=2.5, sides=(sg,), ch=1.0)
    p = [S_]
    for u in (1010, 1060, 1110, 1160, 1210): p.append(sl([(u, 326), (u + 14, 326), (u + 14, 336), (u, 336)], HK - 7, 2.0, M['dk'], 2))
    p.append(sl([(1230, 186), (1270, 186), (1292, 210), (1294, 430), (1276, 456), (1230, 458)], HK - 1, 10.0, M['grp'], 8))   # butt pad
    for s in (1, -1):
        p.append(sl(rrect(1100, 404, 1144, 454, 4), 2.0, 0.4, M['dk'], 2, s * (HK - 7.0)))
        p.append(text_plate('PROPERTY OF THE CITY', 1180, 312, 8, s, HR + 0.3, M['wh']))
        p += dscrews([(1218, 404), (1040, 452)], s, HK - 5, 1.8, M['stl'], 0.8)
    GS = [((930, 380), (992, 378), HG), ((944, 450), (1004, 446), HG), ((956, 516), (1012, 510), HG - 0.5)]
    p.append(gloft('Grip', GS, M['ol'], 22, .82, 4))
    return J('Stock', snap2(p))

def build_sights():
    o = sl([(810, 196), (814, 156), (884, 150), (892, 102), (976, 100), (998, 128), (1000, 196)], 15.0, 3.0, M['dk'], 6)
    through(o, [(902, 112), (966, 112), (972, 158), (902, 158)], ch=0.8, hw=40)
    return J('Sights', [o, sl([(820, 186), (1000, 186), (1000, 200), (820, 200)], 11.5, 1.0, M['dk'], 2)])
def build_trigger():
    return J('Trigger', [sl([(918, 380), (934, 380), (938, 410), (930, 440), (922, 436), (926, 410)], 3.0, 0.8, M['dk'], 3)])
def build_grenade():
    return J('Grenade', [tube(700, 760, 14, 430, M['brs'], 20), ring(690, 700, 0, 12, 430, M['red'], 20)])

def build_all():
    materials(); M['cop'] = wornH('atx_cop', '#9a5a32', '#7a4426', metal=1.0, rough=0.38, wear='#d89060', edge=1.0, dirt=0.8, seed=74111); brushed(M['stl']); O = {}
    for n, f in (('Brake', build_brake), ('Shroud', build_shroud), ('Frame', build_frame), ('Receiver', build_receiver), ('Drum', build_drum),
                 ('Handle', build_handle), ('Stock', build_stock), ('Sights', build_sights), ('Trigger', build_trigger), ('Grenade', build_grenade)):
        O[n] = f(); O[n].name = n
    gl = []
    for s in (1, -1):
        for u in (1008, 1022): gl.append(mat(cprism('ld', cp(rrect(u, 286, u + 10, 296, 2), 1), 0.4, 0.1, s * (HR + 2.3)), M['lens']))
    O['Glow'] = join('Glow', gl)
    tri_report(O)
    return finish(O, 'AllTrusted', {'Glow': 'Receiver'}, {'Drum': P3(755, 400), 'Handle': P3(760, 430), 'Trigger': P3(926, 380), 'Grenade': P3(730, 430)})
