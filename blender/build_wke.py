# WHACK EM assault rifle (Rare Grade). Ref: Rare Grade/WHACK EM.jpg, crop 20,90,1345,640, de-sheared k=0.06 (refs/rare/wke_grid.png).
# 0.73 mm/px, muzzle px 10, bore y 245 -> ~950 mm. Third-party brand text replaced with original decals.
# Feature list: segmented hex brake w/ window + 2 compensator collars, barrel, grey nose cap, rounded blue handguard (oloft) with
# oval slot + big window + glass canister cells, dashed cyan strip, diagonal white stripes, grey receiver with glowing cyan
# ejection port, side cyan bar + text plates, blue upper, blue red-dot with cyan lens on grey rail mount + holo reticle card,
# blue mag well with white stripes, black mag with grey base bracket, trigger guard, leather-wrap grip with black base,
# skeleton stock with big window, grey hinge ring + strap, white stripes, rear pad.
import os
GID, ASSETS, GLB = 'wke', 'assets_rare_wke', 'wke.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 10, 245, 0.73
C0 = (-0.47, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.2, 0.0), C0), 'hero': (rel(1.05, 1.35, 0.38), C0),
         'q_front_hi': (rel(1.1, 0.95, 0.8), C0), 'q_rear_hi': (rel(-1.15, 0.9, 0.82), C0),
         'q_front_low': (rel(1.1, -1.1, -0.42), C0), 'q_rear_right': (rel(-1.1, -1.2, 0.34), C0),
         'front': (rel(2.2, 0.0, 0.0), C0), 'rear': (rel(-2.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.2), C0), 'under': (rel(0.0, 0.002, -2.2), C0)}
GROUPS = {'upper': ['Hand', 'Brake', 'Receiver', 'Sight', 'Decals'], 'lower': ['Lower', 'Mag', 'Grip', 'Stock', 'Trigger'],
          'attach': ['Cells', 'SightGlass']}

def materials():
    base_materials()
    metals('wke', body='#2f57a8', dark='#3a3d42', seed=9500)
    M['grey'] = worn('wke_grey', '#7c8086', '#686c72', metal=1.0, rough=0.36, wear='#c8cbcf', wear_rough=0.18, edge=1.2, patch=0.5, scratch=0.7, dirt=0.5, seed=9504)
    M['steel'] = worn('wke_steel', '#3f4247', '#33363a', metal=1.0, rough=0.34, wear='#a8acb2', wear_rough=0.16, edge=1.0, patch=0.4, scratch=0.6, dirt=0.5, seed=9506)
    M['white'] = simple('WHITEPAINT', '#e8eaee', rough=0.45)
    M['leather'] = worn('wke_leather', '#4a2e22', '#3a241a', rough=0.7, wear='#7a5442', wear_metal=0.0, wear_rough=0.6, edge=0.8, patch=0.5, scratch=0.4, dirt=0.5, grain=0.3, seed=9508)

_kp = kplate
def kplate(pts_px, sgn, y0, t, m, **k):
    k.setdefault('bev', 2.0 if t >= 2.4 else 0.6)
    return _kp(pts_px, sgn, y0, t, m, **k)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t

def build_brake():
    zb = Z(245)
    b = plathe('Brake', [(X(10), 0), (X(10), 15), (X(16), 18), (X(104), 18), (X(110), 14), (X(110), 0)], 6, zb)
    through(b, [(22, 236), (52, 236), (52, 254), (22, 254)], ch=2)
    through(b, [(62, 236), (92, 236), (92, 254), (62, 254)], ch=2)
    cut(b, plathe('bb', [(X(0), 0), (X(0), 4), (X(120), 4), (X(120), 0)], 10, zb))
    parts = [mat(bevel(b, 0.4, 1), M['steel'])]
    for (a, c, r) in ((110, 150, 19.0), (155, 200, 16.5)):
        col = plathe('col', [(X(a), 0), (X(a), r - 3), (X(a + 6), r), (X(c - 6), r), (X(c), r - 3), (X(c), 0)], 6, zb)
        parts.append(mat(bevel(col, 0.4, 1), M['grey']))
    parts.append(mat(plathe('barrel', [(X(195), 0), (X(195), 8), (X(300), 8), (X(300), 0)], 12, zb), M['steel']))
    for x in (90, 130, 175):
        parts.append(mat(box('bk', X(x + 6), X(x), -20, 20, zb - 2.5, zb + 2.5), M['an']))
    return join('Brake', parts)

def build_hand():
    st = [(X(290), Z(178), Z(336), 22, 18, 16), (X(330), Z(174), Z(334), 25, 22, 18), (X(550), Z(178), Z(330), 25, 22, 18),
          (X(640), Z(182), Z(350), 25, 22, 20), (X(700), Z(184), Z(356), 24, 22, 20), (X(780), Z(188), Z(330), 23, 18, 16)]
    h = oloft('Hand', st, crown=0.82, sh=0.55)
    through(h, [(365, 224), (395, 222), (398, 240), (368, 242)], ch=4)                       # oval slot
    through(h, [(405, 222), (440, 220), (442, 240), (408, 242)], ch=6)
    through(h, [(470, 222), (522, 220), (525, 246), (472, 248)], ch=5)                       # big window
    through(h, [(558, 196), (692, 194), (692, 250), (558, 252)], ch=4)                     # canister bay (open, cells visible)
    parts = [mat(bevel(h, 0.4, 1), M['body'])]
    cap = oloft('cap', [(X(255), Z(185), Z(338), 20, 10, 10), (X(300), Z(180), Z(340), 26, 12, 12)], crown=0.85)
    cut(cap, cyl('capb', (0, Z(245)), 10.0, X(240), X(320), 'X', 12))
    parts.append(mat(bevel(cap, 0.4, 1), M['grey']))
    for sgn in (1, -1):
        parts.append(kplate([(460, 176), (500, 176), (465, 262), (430, 262)], sgn, 24.2, 1.0, M['white'], ch=0, bev=0.3))
        parts.append(kplate([(505, 177), (522, 177), (480, 262), (468, 262)], sgn, 24.2, 1.0, M['white'], ch=0, bev=0.3))
        parts.append(kplate([(430, 280), (450, 280), (430, 330), (412, 330)], sgn, 24.4, 1.0, M['white'], ch=0, bev=0.3))
        parts.append(kplate([(455, 280), (465, 280), (445, 330), (437, 330)], sgn, 24.4, 1.0, M['white'], ch=0, bev=0.3))
        parts.append(kplate([(330, 296), (700, 296), (700, 310), (330, 312)], sgn, 24.4, 2.0, M['grey'], ch=1))     # lower rail band
        for x in range(345, 700, 28):
            parts.append(kplate([(x, 314), (x + 16, 314), (x + 16, 324), (x, 324)], sgn, 23.2, 1.6, M['steel'], ch=0))
        for x in range(560, 700, 34):
            parts.append(kplate([(x, 198), (x + 6, 198), (x + 6, 250), (x, 250)], sgn, 22.6, 1.6, M['grey'], ch=0))   # bay bars
    for x in range(340, 670, 52):
        parts.append(mat(box('GlowStripFake', X(x + 36), X(x), -25.4, 25.4, Z(272), Z(262)), M['cyan']))
    return belt(join('Hand', parts), Z(290), Z(292), 0.8)

def build_cells():
    out = []
    for x in (562, 596, 630, 662):
        c = plathe('Cells', [(X(x), 0), (X(x), 13), (X(x + 28), 13), (X(x + 28), 0)], 12, Z(222))
        out.append(mat(c, M['glass']))
        out.append(mat(plathe('cr', [(X(x + 10), 0), (X(x + 10), 9), (X(x + 18), 9), (X(x + 18), 0)], 12, Z(222)), M['cyan']))
        out.append(mat(plathe('cc', [(X(x - 3), 0), (X(x - 3), 14), (X(x + 2), 14), (X(x + 2), 0)], 12, Z(222)), M['grey']))
    return join('Cells', out)

def build_receiver():
    r = tprism('Receiver', cp([(700, 190), (1000, 195), (1100, 225), (1100, 300), (960, 300), (950, 290), (740, 300), (700, 260)], 8), 22.0, top=9, bot=6, ends=6)
    parts = [mat(bevel(r, 0.5, 1), M['body'])]
    g = tprism('rg', cp([(745, 178), (965, 182), (965, 300), (745, 300)], 6), 24.5, top=8, bot=4, ends=5)
    through(g, [(820, 222), (875, 222), (875, 258), (820, 258)], ch=3)                       # ejection port
    parts.append(mat(bevel(g, 0.5, 1), M['grey']))
    for sgn in (1, -1):
        parts.append(kplate([(760, 230), (810, 228), (812, 300), (770, 300)], sgn, 24.5, 2.6, M['steel']))
        parts.append(kplate([(880, 230), (950, 228), (950, 255), (880, 257)], sgn, 24.5, 2.6, M['body']))
        parts.append(kplate([(960, 240), (1060, 240), (1060, 285), (960, 285)], sgn, 22.0, 2.0, M['grey'], ch=2))
        parts.append(kpin((790, 245), sgn, 27.0, 3.0, M['bare']))
        parts.append(kplate([(1030, 236), (1060, 234), (1060, 250), (1030, 252)], sgn, 24.0, 2.0, M['steel'], ch=1))
    parts.append(mat(cyl('port', (0, Z(240)), 10.0, X(870), X(825), 'X', 12), M['steel']))
    return belt(join('Receiver', parts), Z(268), Z(270), 0.8)

def build_lower():
    l = tprism('Lower', cp([(810, 290), (960, 290), (1005, 300), (1005, 370), (950, 375), (935, 415), (815, 415), (810, 370)], 6), 19.0, top=4, bot=5, ends=5)
    through(l, [(950, 315), (998, 315), (995, 360), (952, 360)], ch=4)                       # trigger guard
    parts = [mat(bevel(l, 0.5, 1), M['grey'])]
    w = tprism('well', cp([(815, 360), (935, 360), (935, 415), (820, 418)], 5), 20.5, top=3, bot=4, ends=4)
    parts.append(mat(bevel(w, 0.5, 1), M['body']))
    for sgn in (1, -1):
        parts.append(kplate([(840, 300), (935, 300), (935, 340), (840, 340)], sgn, 19.0, 2.4, M['steel'], ch=2))
        parts.append(kplate([(840, 372), (856, 372), (838, 415), (825, 415)], sgn, 20.5, 1.0, M['white'], ch=0, bev=0.3))
        parts.append(kplate([(865, 372), (885, 372), (862, 415), (845, 415)], sgn, 20.5, 1.0, M['white'], ch=0, bev=0.3))
        parts.append(kplate([(880, 342), (930, 342), (930, 355), (880, 355)], sgn, 19.0, 2.0, M['grey'], ch=1))
    return join('Lower', parts)

def build_mag():
    m = tprism('Mag', cp([(765, 410), (905, 410), (895, 500), (755, 505)], 5), 15.0, top=2, bot=3, ends=4)
    parts = [mat(bevel(m, 0.5, 1), M['steel'])]
    for sgn in (1, -1):
        for x in (785, 820, 855):
            parts.append(kplate([(x, 425), (x + 20, 425), (x + 18, 490), (x - 2, 490)], sgn, 15.0, 1.8, M['an'], ch=1))
    b = tprism('mbase', cp([(735, 495), (890, 490), (890, 545), (840, 560), (735, 545)], 6), 19.0, top=4, bot=5, ends=5)
    parts.append(mat(bevel(b, 0.5, 1), M['grey']))
    for sgn in (1, -1):
        parts.append(kplate([(800, 505), (880, 500), (880, 540), (840, 550), (800, 540)], sgn, 19.0, 2.4, M['grey']))
        for x in (815, 840):
            parts.append(kpin((x, 520), sgn, 21.4, 2.0, M['bare']))
    return join('Mag', parts)

def build_grip():
    g = tprism('Grip', cp([(1005, 300), (1080, 300), (1105, 360), (1110, 410), (1100, 455), (1025, 460), (1010, 380)], 8), 16.0, top=5, bot=5, ends=6)
    parts = [mat(bevel(g, 0.5, 1), M['leather'])]
    for sgn in (1, -1):
        for y in range(355, 450, 18):
            kgroove(g, [(1015, y), (1100, y - 6)], sgn, 16.0, w=1.4, d=1.0)
        parts.append(kplate([(1005, 300), (1080, 300), (1085, 335), (1010, 338)], sgn, 16.0, 2.6, M['grey']))
        parts.append(kplate([(1040, 380), (1080, 376), (1082, 410), (1042, 414)], sgn, 16.0, 1.2, M['decal'], ch=1))
        for k in range(4):
            parts.append(kplate([(1045, 384 + 5 * k), (1045 + (30 if k % 2 else 22), 383 + 5 * k), (1045 + (30 if k % 2 else 22), 385 + 5 * k), (1045, 386 + 5 * k)], sgn, 17.2, 0.4, M['rub'], ch=0))
        for k in range(9):
            w = 1.2 if k % 3 else 2.2
            parts.append(kplate([(1048 + 3 * k, 404), (1048 + 3 * k + w, 404), (1048 + 3 * k + w, 410), (1048 + 3 * k, 410)], sgn, 17.2, 0.4, M['rub'], ch=0))
    parts.append(mat(bevel(tprism('gbase', cp([(1020, 450), (1105, 445), (1100, 488), (1030, 490)], 6), 17.0, top=4, bot=5, ends=4), 0.5, 1), M['rub']))
    return join('Grip', parts)

def build_stock():
    s = tprism('Stock', cp([(1100, 228), (1300, 232), (1310, 250), (1305, 440), (1290, 448), (1180, 440), (1100, 420), (1100, 300)], 10), 20.0, top=10, bot=8, ends=7)
    through(s, [(1160, 262), (1282, 262), (1282, 395), (1255, 405), (1160, 400)], ch=10)      # skeleton window
    parts = [mat(bevel(s, 0.5, 1), M['body'])]
    parts.append(mat(bevel(tprism('hinge', cp([(1128, 228), (1150, 228), (1150, 290), (1128, 290)], 4), 22.5, top=6, bot=4, ends=3), 0.5, 1), M['grey']))
    parts.append(mat(bevel(tprism('strap', cp([(1150, 328), (1190, 326), (1190, 352), (1150, 354)], 3), 21.5, top=3, bot=3, ends=2), 0.4, 1), M['grey']))
    parts.append(mat(bevel(tprism('pad', cp([(1296, 236), (1318, 240), (1320, 440), (1296, 448)], 4), 21.0, top=6, bot=6, ends=4), 0.4, 1), M['rub']))
    for sgn in (1, -1):
        parts.append(kplate([(1270, 330), (1290, 330), (1220, 440), (1200, 440)], sgn, 20.0, 1.0, M['white'], ch=0, bev=0.3))
        parts.append(kplate([(1290, 360), (1300, 360), (1240, 440), (1230, 440)], sgn, 20.0, 1.0, M['white'], ch=0, bev=0.3))
        parts.append(kplate([(1150, 245), (1290, 245), (1290, 258), (1150, 258)], sgn, 20.0, 2.0, M['grey'], ch=1))
        parts.append(kplate([(1100, 405), (1290, 412), (1290, 425), (1100, 418)], sgn, 20.0, 2.0, M['grey'], ch=1))
    return belt(join('Stock', parts), Z(350), Z(352), 0.8)

def build_sight():
    m = tprism('Sight', cp([(770, 165), (935, 165), (935, 190), (770, 190)], 3), 14.0, top=3, bot=1, ends=3)
    parts = [mat(bevel(m, 0.4, 1), M['grey'])]
    for x in range(780, 930, 16):
        parts.append(mat(box('rt', X(x + 9), X(x), -15, 15, Z(170), Z(176)), M['an']))
    h = tprism('rdot', cp([(792, 125), (835, 115), (900, 150), (900, 168), (792, 168)], 4), 15.0, top=5, bot=1, ends=4)
    cut(h, box('rw', X(835), X(790), -11, 11, Z(165), Z(128)))
    parts.append(mat(bevel(h, 0.4, 1), M['body']))
    for sgn in (1, -1):
        parts.append(kpin((870, 160), sgn, 15.0, 2.4, M['grey']))
        parts.append(kplate([(840, 172), (880, 172), (880, 185), (840, 185)], sgn, 14.0, 1.4, M['steel'], ch=0))
    glass = mat(box('SightGlass', X(803), X(799), -10, 10, Z(164), Z(130)), M['glass'])
    holo = mat(box('GlowHolo', X(705), X(704), -0.6, 0.6, Z(160), Z(65)), M['cyan'])
    rings = []
    for (r, w) in ((32, 2.2), (14, 1.2)):
        o = cyl('hr', (0, Z(112)), r, X(706), X(705), 'X', 24); i = cyl('hi', (0, Z(112)), r - w, X(707), X(704), 'X', 24)
        cut(o, i); rings.append(mat(o, M['cyan']))
    for dz in (-22, -11, 11, 22):
        rings.append(mat(box('tk', X(706), X(705), -1.2, 1.2, Z(112) + dz - 0.8, Z(112) + dz + 0.8), M['cyan']))
    for dy in (-22, -11, 11, 22):
        rings.append(mat(box('tk', X(706), X(705), dy - 0.8, dy + 0.8, Z(112) - 1.2, Z(112) + 1.2), M['cyan']))
    for k in range(6):
        rings.append(mat(box('txt', X(706), X(705), 36, 36 + (14 if k % 2 else 9), Z(80) + 9 * k, Z(80) + 9 * k + 1.6), M['cyan']))
    bpy.data.objects.remove(holo); holo = join('GlowHolo', rings)
    return join('Sight', parts), glass, holo

def build_all():
    materials()
    O = {}
    O['Brake'] = build_brake(); O['Hand'] = build_hand(); O['Cells'] = build_cells(); log('front')
    O['Receiver'] = build_receiver(); O['Lower'] = build_lower(); O['Mag'] = build_mag(); O['Grip'] = build_grip()
    O['Stock'] = build_stock(); O['Sight'], O['SightGlass'], O['GlowHolo'] = build_sight()
    O['GlowPort'] = mat(cyl('GlowPort', (0, Z(240)), 10.6, X(862), X(832), 'X', 12), M['cyan'])
    O['GlowBar'] = mat(box('GlowBar', X(1060), X(970), -24.6, 24.6, Z(272), Z(266)), M['cyan'])
    O['Trigger'] = mat(bevel(tprism('Trigger', cp([(962, 322), (972, 322), (978, 350), (968, 355), (966, 340)], 1), 3.0, top=1, bot=1, ends=1), 0.3, 1), M['steel'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('WHACK-EM', 14), lambda u, v, s=sgn: ((X(670) if s > 0 else X(760)) - s * u, s * 24.6, Z(300) + v)))
        d.append(place(text_mesh('FORGEWORKS', 9), lambda u, v, s=sgn: ((X(670) if s > 0 else X(760)) - s * u, s * 24.6, Z(285) + v)))
        d.append(place(text_mesh('WK-9 AUTO', 8), lambda u, v, s=sgn: ((X(845) if s > 0 else X(930)) - s * u, s * 21.6, Z(325) + v)))
        d.append(place(text_mesh('SER 4471', 7), lambda u, v, s=sgn: ((X(1165) if s > 0 else X(1240)) - s * u, s * 22.2, Z(272) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'WhackEm', dict(Decals='Receiver', Brake='Hand', Hand='Receiver', Cells='Hand', Lower='Receiver', Mag='Lower',
                                     Grip='Lower', Stock='Receiver', Sight='Receiver', SightGlass='Sight', GlowHolo='Sight',
                                     GlowPort='Receiver', GlowBar='Receiver'),
                  {'Trigger': P3(967, 322), 'Mag': P3(830, 410)})

run(build_all, 'wke')
