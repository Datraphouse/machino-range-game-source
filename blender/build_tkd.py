# 1000 DEGREES suppressed heat sidearm (Uncommon Grade). Ref: Uncommon Grade/1000 Degrees.jpg (left-most view = LEFT PROFILE,
# muzzle up -> rotated 90 CCW) + 1000 Degress.jpg (3/4). Traced on refs/uncommon/tkd_grid.png (crop 30,35-380,560, rot 90, x2).
# Muzzle face px 15, bore y 235. Scale: slide 550 px = 192 mm (pistol band) -> 0.35 mm/px; overall 1000 px = 350 mm.
# Identity: long engraved steel suppressor with triangle-lattice etching, two carbon straps with steel D-ring buckles, three glowing
# orange vent windows and a glowing bore; heat-tinted (blue/violet/gold) front of the slide fading into dark gunmetal; picatinny
# side block; tall square red-dot on a top mount; slab-sided guardless polymer frame, stippled grip with finger horn and carbon
# base pad; under-mounted thermal module (knob ring, side knob, cyan read-out screen with cooling fins) cabled to the suppressor.
# Run: blender -b --python build_tkd.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'tkd', 'assets_uc_tkd', 'tkd.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 15, 235, 0.35
C0 = (-0.17, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(0.55, 0.72, 0.17), C0), 'side': (rel(0.0, 1.1, 0.0), C0), 'rear': (rel(-0.55, 0.66, 0.2), C0),
         'right': (rel(0.55, -0.85, 0.16), C0), 'detail': (rel(0.18, 0.24, 0.05), (-0.25, 0, 0.0))}
GROUPS = {'upper': ['Slide', 'Supp', 'Optic', 'Decals'], 'lower': ['Frame', 'Grip', 'Module'], 'attach': ['Mag', 'Trigger']}
HW = 15.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
SR = 22.75                                                            # suppressor radius
OZ = Z(67)                                                            # red-dot window centre

def tri_custom(nt, c):
    """etched triangle lattice on the suppressor"""
    def line(v):
        return nt.mr(nt.math('ABSOLUTE', nt.math('SINE', nt.mul(v, 0.19))), 0.0, 0.07, 1.0, 0.0)
    l = nt.math('MAXIMUM', line(c['x']), nt.math('MAXIMUM', line(nt.add(c['x'], nt.mul(c['z'], 1.73))), line(nt.sub(c['x'], nt.mul(c['z'], 1.73)))))
    base = nt.mixc(l, nt.mixc(nt.mr(c['n_med'], 0.3, 0.7), lin('#9a9c9e'), lin('#808284')), lin('#3a3c40'))
    return dict(base=base, bump=nt.mul(l, -0.12))

def heat_custom(nt, c):
    """heat tint on the front of the slide: gold -> violet -> blue fading into dark gunmetal at px ~650"""
    t = nt.mr(c['x'], X(600), X(455))
    t = nt.mul(nt.add(t, nt.mul(nt.sub(c['n_med'], 0.5), 0.4)), 0.8)
    c1 = nt.mixc(nt.mr(t, 0.0, 0.3), lin('#34363a'), lin('#56503e'))
    c2 = nt.mixc(nt.mr(t, 0.25, 0.55), c1, lin('#3c3848'))
    c3 = nt.mixc(nt.mr(t, 0.5, 0.85), c2, lin('#344454'))
    return dict(base=c3)

def carbon_custom(nt, c):
    w = nt.mul(nt.math('SINE', nt.mul(nt.add(c['x'], c['z']), 1.6)), nt.math('SINE', nt.mul(nt.sub(c['x'], c['z']), 1.6)))
    f = nt.mr(w, -0.4, 0.4)
    return dict(base=nt.mixc(f, lin('#16171a'), lin('#2c2e32')), bump=nt.mul(f, 0.08))

def stip_custom(nt, c):
    s = nt.noise(c['P'], 2.4, 2, 0.5)
    return dict(base=nt.mixc(nt.mr(s, 0.4, 0.6), lin('#1c1d20'), lin('#2a2c30')), bump=nt.mul(nt.mr(s, 0.35, 0.65), 0.25))

def materials():
    base_materials()
    M['gm'] = worn('tkd_gm', '#383a3e', '#2e3034', metal=1.0, rough=0.4, wear='#7c8086', wear_rough=0.25, edge=1.0, patch=0.2, scratch=0.4, dirt=0.6, seed=1201)
    M['heat'] = worn('tkd_heat', '#383a3e', metal=1.0, rough=0.32, wear='#8a8e94', wear_rough=0.2, edge=1.0, patch=0.15, scratch=0.4, dirt=0.4, custom=heat_custom, seed=1203)
    M['supp'] = worn('tkd_supp', '#707274', metal=1.0, rough=0.34, wear='#a4a8ac', wear_rough=0.2, edge=1.0, patch=0.2, scratch=0.5, dirt=0.6, custom=tri_custom, seed=1205)
    M['carbon'] = worn('tkd_carbon', '#202226', metal=0.2, rough=0.45, wear='#5a5c60', wear_metal=0.2, edge=1.0, patch=0.3, scratch=0.5, dirt=0.5, custom=carbon_custom, seed=1207)
    M['pol'] = worn('tkd_pol', '#25272a', '#1e2023', metal=0.0, rough=0.6, wear='#55585c', wear_metal=0.0, wear_rough=0.5, edge=1.2, patch=0.4, scratch=0.7, dirt=0.6, seed=1209)
    M['stip'] = worn('tkd_stip', '#222428', metal=0.0, rough=0.75, wear='#4a4c50', wear_metal=0.0, wear_rough=0.7, edge=0.8, patch=0.3, scratch=0.3, dirt=0.6, custom=stip_custom, seed=1211)
    M['hot'] = simple('GlowHot', '#ff6a1a', rough=0.3, emit='#ff6a1a')
    M['scr'] = simple('Screen', '#0e5c62', rough=0.2)

def tube_path(name, pts, r, m, sides=10, step=1.0):
    """swept round tube along a catmull-rom path of (x, y, z) points"""
    P_ = [Vector(p) for p in pts]; ext = [P_[0]] + P_ + [P_[-1]]; dense = []
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        for k in range(10):
            t = k / 10
            dense.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    dense.append(P_[-1])
    bm = bmesh.new(); prev = None
    for i, p in enumerate(dense):
        T = (dense[min(i + 1, len(dense) - 1)] - dense[max(i - 1, 0)]).normalized()
        N1 = Vector((0, 1, 0)); N1 = (N1 - T * N1.dot(T)).normalized(); N2 = T.cross(N1)
        ring = [bm.verts.new(p + r * (cos(2 * pi * j / sides) * N1 + sin(2 * pi * j / sides) * N2)) for j in range(sides)]
        if prev:
            for j in range(sides): bm.faces.new((prev[j], prev[(j + 1) % sides], ring[(j + 1) % sides], ring[j]))
        else: bm.faces.new(ring[::-1])
        prev = ring
    bm.faces.new(prev)
    return mat(mk(name, bm), m)

# ------------------------------------------------------------------ suppressor + straps + glow
def build_supp():
    s = lathe('Supp', [(X(15), 6.5), (X(15), 17.0), (X(19), 19.3), (X(44), 19.3), (X(48), SR), (X(436), SR), (X(442), 20.5), (X(442), 6.5)], 48, (0, 0))
    cs = [cyl('c', (0, 0), 8.0, X(60), X(10), 'X', 32)]                 # deep muzzle recess
    for x0, x1 in ((215, 245), (265, 295), (360, 386)):                  # vent windows (both sides, upper flank)
        for sgn in (1, -1):
            cs.append(box('c', X(x1), X(x0), *yy(sgn, 12, 30), Z(240), Z(203)))
    cut(s, *cs)
    parts = [mat(bevel(s, 0.6, 2), M['supp'])]
    parts.append(mat(lathe('cap', [(X(16), 8.0), (X(16), 15.5), (X(14), 15.5), (X(14), 8.0)], 36, (0, 0)), M['gm']))
    for x in (60, 420):
        parts.append(mat(lathe('ring', [(X(x + 5), 0), (X(x + 5), SR + 0.5), (X(x), SR + 0.5), (X(x), 0)], 48, (0, 0)), M['gm']))
    parts.append(mat(lathe('collar', [(X(458), 0), (X(458), 18.5), (X(440), 18.5), (X(440), 0)], 36, (0, 0)), M['gm']))
    for x0, x1 in ((100, 154), (310, 362)):                              # carbon straps + D-ring buckles (left)
        parts.append(mat(bevel(lathe('strap', [(X(x1), SR - 0.5), (X(x1), SR + 1.6), (X(x0), SR + 1.6), (X(x0), SR - 0.5)], 48, (0, 0)), 0.4, 1), M['carbon']))
        for py in (210, 260):
            fr = _flat_prism('dr', stadium(P((x0 + x1) / 2, py)[0], P(0, py)[1], 15, 9), 'Y', SR + 1.4, SR + 3.2)
            cut(fr, _flat_prism('c', stadium(P((x0 + x1) / 2, py)[0], P(0, py)[1], 11, 5), 'Y', SR, SR + 5))
            parts.append(mat(bevel(fr, 0.3, 1), M['steel']))
        parts.append(mat(bevel(box('tab', X(x1 - 6), X(x0 + 6), SR + 1.2, SR + 2.6, Z(250), Z(220)), 0.3, 1), M['carbon']))
    return join('Supp', parts)

def build_glow():
    g = [mat(cyl('gi', (0, 0), 17.5, X(400), X(200), 'X', 32), M['hot'])]          # hot core seen through the vents
    g.append(mat(lathe('gb', [(X(58), 0), (X(58), 8.1), (X(40), 7.0), (X(40), 0)], 32, (0, 0)), M['hot']))
    for sgn in (1, -1):
        g.append(mat(box('ind', X(728), X(680), *yy(sgn, HW - 0.4, HW + 0.4), Z(318), Z(304)), M['hot']))   # heat indicator window
    return join('GlowHot', g)

# ------------------------------------------------------------------ slide (fixed: energy-assisted, no cycling)
def build_slide():
    s = prism('Slide', cp([(452, 158), (1000, 152), (1000, 300), (600, 300), (560, 330), (470, 332), (452, 318)], 6), 'Y', -HW, HW)
    cut(s, box('c', X(800), X(700), *yy(-1, HW - 3, HW + 3), Z(200), Z(166)),         # ejection port (right)
        cyl('c', (0, 0), 9.0, X(480), X(440), 'X', 24))
    for sgn in (1, -1):
        kgroove(s, [(612, 160), (588, 200), (560, 250), (522, 300)], sgn, HW, 1.0, 0.7)
        kgroove(s, [(650, 246), (990, 246)], sgn, HW, 0.9, 0.6)
        kgroove(s, [(650, 262), (990, 262)], sgn, HW, 0.9, 0.6)
        for k in range(7):                                                # rear serrations
            kgroove(s, [(938 + 8 * k, 200), (938 + 8 * k, 240)], sgn, HW, 1.6, 0.8)
    parts = [mat(bevel(s, 0.8, 2), M['heat'])]
    for sgn in (1, -1):
        parts.append(kplate([(872, 154), (996, 154), (996, 194), (872, 194)], sgn, HW - 0.2, 1.0, M['steel'], ch=3))
    parts.append(mat(bevel(box('rsb', X(921), X(872), -10, 10, Z(155), Z(128)), 0.5, 2), M['gm']))   # rear sight block
    cut(parts[-1], box('c', X(925), X(868), -2.2, 2.2, Z(140), Z(124)))
    parts.append(mat(bevel(prism('fs', cp([(471, 159), (509, 159), (504, 144), (476, 144)], 1.5), 'Y', -4, 4), 0.4, 1), M['gm']))
    rb = prism('rail', cp([(521, 228), (646, 228), (646, 294), (521, 294)], 2), 'Y', HW - 0.5, HW + 4.5)   # side picatinny block (left)
    cut(rb, *[box('c', X(540 + 22 * k + 6), X(540 + 22 * k), HW + 2.2, HW + 8, Z(296), Z(226)) for k in range(5)],
        cyl('c', P(568, 259), 3.6, HW, HW + 8, 'Y', 16), cyl('c', P(612, 257), 3.6, HW, HW + 8, 'Y', 16))
    parts.append(mat(bevel(rb, 0.5, 1), M['gm']))
    return join('Slide', parts)

# ------------------------------------------------------------------ red dot
def build_optic():
    parts = [mat(bevel(box('mount', X(840), X(584), -11, 11, Z(152), Z(140)), 0.6, 2), M['gm'])]
    for k in range(9):
        parts.append(mat(box('tooth', X(596 + 26 * k + 12), X(596 + 26 * k), -11.6, 11.6, Z(141), Z(137)), M['gm']))
    outer = chamfer_poly([(-14, Z(140)), (14, Z(140)), (14, Z(31)), (-14, Z(31))], 4)
    hood = prism('hood', outer, 'X', X(736), X(680))
    inner = [(-10.5, OZ - 8.5), (10.5, OZ - 8.5), (10.5, OZ + 8.5), (-10.5, OZ + 8.5)]
    cut(hood, prism('c', chamfer_poly(inner, 2), 'X', X(760), X(660)))
    parts.append(mat(bevel(hood, 0.8, 2), M['gm']))
    body = prism('obody', cp([(736, 88), (812, 92), (818, 100), (818, 140), (736, 140)], 2), 'Y', -12, 12)
    parts.append(mat(bevel(body, 0.6, 2), M['gm']))
    for sgn in (1, -1):
        for x in (762, 790):
            parts.append(mat(bevel(box('btn', X(x + 18), X(x), *yy(sgn, 12, 13.6), Z(108), Z(96)), 0.3, 1), M['dark']))
        parts.append(mat(bevel(cyl('kn', P(712, 112), 5.5, *yy(sgn, 14, 17), 'Y', 18), 0.4, 1), M['dark']))
        parts.append(screw('os', P(712, 112), 2.2, *yy(sgn, 17, 17.6), M['steel']))
    parts.append(mat(bevel(box('led', X(744), X(738), -3, 3, Z(92), Z(88)), 0.2, 1), M['red']))
    return join('Optic', parts), inner

# ------------------------------------------------------------------ frame, grip, mag pad, trigger
def build_frame():
    f = prism('Frame', cp([(470, 332), (560, 332), (600, 300), (1000, 300), (1004, 316), (988, 332), (790, 348), (600, 348), (470, 348)], 3), 'Y', -HW + 0.6, HW - 0.6)
    parts = [mat(bevel(f, 0.8, 2), M['pol'])]
    for sgn in (1, -1):
        parts.append(kplate([(781, 280), (887, 282), (887, 304), (790, 306)], sgn, HW, 1.4, M['gm'], ch=4))     # slide-release lever
        parts.append(mat(bevel(cyl('btn', P(980, 284), 6.0, *yy(sgn, HW - 2, HW + 1.8), 'Y', 24), 0.6, 2), M['gm']))
        parts.append(kpin((620, 340), sgn, HW - 0.6, 1.8, M['steel'])); parts.append(kpin((760, 340), sgn, HW - 0.6, 1.8, M['steel']))
    for k in range(5):                                                   # accessory rail under the dust cover
        parts.append(mat(bevel(box('rt', X(480 + 24 * k + 14), X(480 + 24 * k), -9, 9, Z(354), Z(347)), 0.3, 1), M['gm']))
    return join('Frame', parts)

GRIP = [(787, 345), (780, 380), (756, 432), (741, 452), (738, 466), (772, 480), (795, 520), (815, 590), (826, 636), (1030, 622), (1012, 560), (990, 490), (970, 400), (968, 372), (985, 330), (1002, 312), (1000, 300), (790, 300)]
def build_grip():
    g = prism('Grip', smooth(PP(GRIP), 1), 'Y', -HW + 0.4, HW - 0.4)
    parts = [mat(bevel(g, 2.2, 3), M['pol'])]
    for sgn in (1, -1):
        parts.append(kplate([(840, 392), (970, 392), (988, 520), (1000, 600), (850, 610), (828, 520)], sgn, HW - 0.6, 1.4, M['stip'], ch=6))
        parts.append(kplate([(822, 318), (940, 318), (946, 356), (826, 356)], sgn, HW - 0.6, 1.0, M['stip'], ch=4))
    return join('Grip', parts)

def build_mag():
    m = prism('Mag', smooth(PP([(826, 630), (1030, 616), (1036, 640), (1000, 662), (930, 678), (870, 688), (836, 680)]), 1), 'Y', -HW - 0.6, HW + 0.6)
    parts = [mat(bevel(m, 1.6, 3), M['carbon'])]
    return join('Mag', parts)

# ------------------------------------------------------------------ thermal module under the dust cover + cable to the suppressor
def build_module():
    parts = [mat(bevel(prism('brk', cp([(465, 352), (565, 352), (565, 368), (540, 376), (480, 376), (465, 366)], 2), 'Y', -10, 10), 0.6, 2), M['gm'])]
    parts.append(mat(bevel(cyl('ring', P(521, 381), 8.75, -12, 12, 'Y', 32), 0.8, 2), M['gm']))
    for sgn in (1, -1):
        parts.append(mat(cyl('lens', P(521, 381), 4.6, *yy(sgn, 11, 12.6), 'Y', 24), M['glass']))
        parts.append(mat(cyl('lr', P(521, 381), 6.4, *yy(sgn, 11.5, 12.4), 'Y', 24), M['steel']))
    scr = prism('scr', cp([(493, 397), (605, 397), (605, 475), (493, 475)], 3), 'Y', -12, 12)
    parts.append(mat(bevel(scr, 0.8, 2), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(500, 404), (578, 404), (578, 450), (500, 450)], sgn, 12, 0.5, M['scr'], ch=1.5))
        for k in range(6):
            parts.append(mat(box('vent', X(600), X(586), *yy(sgn, 11.5, 12.6), Z(412 + 9 * k + 4), Z(412 + 9 * k)), M['dark']))
    for k in range(10):
        parts.append(mat(bevel(box('fin', X(500 + 10 * k + 5), X(500 + 10 * k), -9, 9, Z(484), Z(474)), 0.2, 1), M['gm']))
    kn = lathe('knob', [(X(492), 0), (X(492), 9.5), (X(488), 11), (X(446), 11), (X(442), 9.5), (X(442), 0)], 28, (6, Z(431)))
    cut(kn, *[box('c', X(486), X(448), 10 * cos(2 * pi * k / 14) - 0.8, 10 * cos(2 * pi * k / 14) + 0.8, Z(431) + 10 * sin(2 * pi * k / 14) - 0.8, Z(431) + 10 * sin(2 * pi * k / 14) + 0.8) for k in range(14)])
    parts.append(mat(bevel(kn, 0.4, 1), M['gm']))
    parts.append(mat(bevel(box('kb', X(494), X(484), -6, 10, Z(440), Z(420)), 0.4, 1), M['gm']))
    parts.append(tube_path('cable', [P3(432, 282) + Vector((0, 9, 0)), P3(420, 318) + Vector((0, 11, 0)), P3(413, 370) + Vector((0, 11, 0)), P3(420, 410) + Vector((0, 10, 0)), P3(440, 432) + Vector((0, 8, 0))], 1.6, M['rubber']))
    return join('Module', parts)

def build_all():
    materials()
    O = {}
    O['Supp'] = build_supp(); O['GlowHot'] = build_glow(); O['Slide'] = build_slide(); log('upper')
    O['Optic'], inner = build_optic()
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', X(709), X(708)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.6, X(730), X(729.8), 'X', 12), M['dot'])])
    O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['Module'] = build_module(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(708, 340), (730, 340), (738, 372), (752, 428), (744, 446), (732, 440), (722, 392)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['gm'])
    yS = HW + 0.15
    def both(txt, w, cpx, py, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    d = both('1000 DEGREES', 58, 775, 210) + both('FR  HEAT-DRIVEN', 26, 700, 232) + both('SN 1K0-212', 14, 950, 280, HW - 0.6 + 0.15)
    for sgn in (1, -1):
        for k, t in enumerate(('THERMAL 1000', 'CORE 0987 K', 'VENT  OK')):
            d.append(place(text_mesh(t, 22), lambda u, v, s=sgn, k=k: (X(539) - s * u, s * 12.65, Z(415 + 12 * k) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('optic dot', round(X(730), 1), round(OZ, 1))
    return finish(O, 'ThousandDegrees', dict(Decals='Slide', OpticLens='Optic', OpticDot='Optic', GlowHot='Supp'),
                  {'Trigger': P3(715, 342), 'Mag': P3(930, 630)})

run(build_all, 'tkd')
