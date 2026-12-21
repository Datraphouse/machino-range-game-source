# ATOMIC AGE fusion rifle (Rare Grade). Ref: Rare Grade/Atomic Age.jpg, crop 0,60,1366,720, de-sheared y' = y + 0.1 x
# (refs/rare/atm_grid.png). Muzzle px 40, bore (middle rod) y 300, 1295 px -> 945 mm (rifle band).
# Identity: open 3-rod frame between a heavy toothed front block (twin cyan lens ports) and the receiver; blue top block with
# vent holes; grey receiver with two glowing glass orbs in steel bezels and a cyan coiled tube; tall mag; grey/blue thumbhole
# stock with a white diagonal stripe and a cyan canister on top; tilted dark butt pad; floating holo panel on an emitter post.
# Third-party marks replaced ("ATOMIC AGE", "NOVA WORKS"). Anti-slab: oloft sections + belts (skill anti-slab-weapon-sculpting).
import os
GID, ASSETS, GLB = 'atm', 'assets_rare_atm', 'atm.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 40, 300, 0.73
C0 = (-0.47, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.6, 0.0), C0), 'hero': (rel(1.2, 1.6, 0.4), C0),
         'q_front_hi': (rel(1.3, 1.15, 0.9), C0), 'q_rear_hi': (rel(-1.35, 1.05, 1.0), C0),
         'q_front_low': (rel(1.25, -1.35, -0.5), C0), 'q_rear_right': (rel(-1.25, -1.5, 0.42), C0),
         'front': (rel(2.7, 0.0, 0.0), C0), 'rear': (rel(-2.7, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.7), C0), 'under': (rel(0.0, 0.002, -2.7), C0)}
GROUPS = {'upper': ['Front', 'Rods', 'Receiver', 'Top', 'Orbs', 'Emitter', 'Decals'], 'lower': ['Stock', 'Pad', 'Can'],
          'attach': ['Mag', 'Trigger']}

def materials():
    base_materials()
    metals('atm', body='#24418a', dark='#2a2d31', seed=4300)
    M['core'] = worn('atm_core', '#4e5156', '#43464a', metal=0.9, rough=0.4, wear='#a2a6aa', wear_rough=0.22, edge=1.0, patch=0.3, scratch=0.5, dirt=0.5, seed=4307)
    M['stripe'] = simple('atm_stripe', '#dcdedf', metal=0.3, rough=0.45)

def chamf_ring(ob, sgn):
    """45-deg chamfer on the outer face rim of a Y bezel ring (flat facet, not round)"""
    bm = bmesh.new(); bm.from_mesh(ob.data); bm.normal_update()
    ys = [v.co.y * sgn for v in bm.verts]; yo = max(ys)
    es = [e for e in bm.edges if all(abs(v.co.y * sgn - yo) < 1e-3 for v in e.verts) and len(e.link_faces) == 2
          and any(abs(f.normal.y) < 0.3 for f in e.link_faces)]
    bmesh.ops.bevel(bm, geom=es, offset=3.5, segments=1, affect='EDGES', clamp_overlap=True)
    bm.to_mesh(ob.data); bm.free(); return ob

def sphere(name, c, r, sy=1.0, seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=c)
    o = bpy.context.active_object; o.name = name; o.scale = (1, sy, 1)
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    for f in o.data.polygons: f.use_smooth = True
    return o

# ------------------------------------------------------------------ front block + rods
def build_front():
    st = [(X(44), Z(206), Z(462), 22.0, 14, 12), (X(110), Z(206), Z(462), 24.0, 14, 12), (X(110), Z(236), Z(446), 20.0, 10, 10),
          (X(240), Z(250), Z(440), 19.0, 10, 10)]
    f = oloft('Front', st, crown=0.8, sh=0.5)
    for z in (300, 355):
        cut(f, cyl('port', (0, Z(z)), 9.0, X(30), X(80), 'X', 16))
    for k in range(7):                                         # toothed side ribs on the face plate (rhythm)
        pocket(f, [(66 + 0, 248 + 26 * k), (104, 248 + 26 * k), (104, 260 + 26 * k), (66, 260 + 26 * k)], 23.0, depth=3.0, ch=1)
    through(f, [(130, 268), (226, 268), (226, 330), (130, 330)], ch=6)       # see-through clamp window around the bore rod
    parts = [mat(bevel(f, 0.6, 1), M['an'])]
    drum = lathe('drum', [(X(26), 46), (X(26), 60), (X(32), 66), (X(64), 66), (X(64), 46)], 24, (0, Z(328)))
    parts.append(mat(bevel(drum, 0.5, 1), M['gm']))
    for z in (300, 355):
        parts.append(mat(lathe('lens', [(X(42), 0), (X(42), 8.5), (X(52), 8.5), (X(52), 0)], 16, (0, Z(z))), M['cyan']))
        parts.append(mat(lathe('rim', [(X(40), 8), (X(40), 12), (X(50), 12), (X(50), 8)], 16, (0, Z(z))), M['bare']))
    for sgn in (1, -1):
        parts.append(kplate([(130, 230), (230, 236), (230, 262), (130, 262)], sgn, 19.0, 2.4, M['core'], ch=5))
        parts.append(kplate([(130, 380), (232, 380), (232, 440), (130, 440)], sgn, 19.0, 2.4, M['core'], ch=6))
        parts.append(kpin((150, 220), sgn, 24.0, 7.0, M['gm'], h=3.0))
        parts.append(kpin((178, 392), sgn, 21.4, 6.0, M['gm'], h=3.0))
    return join('Front', parts)

def build_rods():
    out = []
    for z, r, x0, x1 in ((216, 10.0, 100, 660), (300, 12.0, 100, 600), (420, 9.0, 200, 640)):
        out.append(rod((X(x0), 0, Z(z)), (X(x1), 0, Z(z)), r, M['gm'], 12))
        for x in (x0 + 40, x1 - 30):                                  # clamp collars (width steps)
            out.append(rod((X(x - 8), 0, Z(z)), (X(x + 8), 0, Z(z)), r + 3.5, M['bare'], 8))
    out.append(rod((X(600), 0, Z(300)), (X(668), 0, Z(300)), 20.0, M['an'], 10))       # bore sleeve into the receiver
    out.append(rod((X(560), 0, Z(420)), (X(640), 0, Z(330)), 6.0, M['gm'], 8))        # diagonal brace
    return join('Rods', out)

# ------------------------------------------------------------------ receiver, top block, orbs, coil
def build_receiver():
    st = [(X(600), Z(296), Z(470), 24.0, 12, 12), (X(660), Z(296), Z(540), 27.0, 14, 14), (X(900), Z(300), Z(560), 28.0, 14, 16),
          (X(900), Z(300), Z(470), 26.0, 12, 10), (X(950), Z(290), Z(450), 25.0, 12, 10)]
    r = oloft('Receiver', st, crown=0.82, sh=0.5)
    pocket(r, [(700, 360), (790, 360), (790, 500), (700, 500)], 28.0, depth=5.0, ch=6)      # coil bay
    parts = [mat(bevel(r, 0.6, 1), M['core'])]
    for sgn in (1, -1):
        parts.append(kplate([(664, 300), (916, 300), (916, 330), (664, 330)], sgn, 28.0, 2.0, M['an'], ch=4))
        for x, y in ((676, 346), (676, 520), (890, 346), (906, 470), (812, 340)):
            parts.append(kpin((x, y), sgn, 28.0, 2.6, M['bare']))
    return belt(join('Receiver', parts), Z(480), Z(486), 4.0)

def build_top():
    st = [(X(660), Z(224), Z(300), 29.0, 12, 4), (X(916), Z(226), Z(300), 30.0, 12, 4), (X(916), Z(236), Z(300), 27.0, 10, 4), (X(940), Z(240), Z(300), 25.0, 9, 4)]
    t = oloft('Top', st, crown=0.72, sh=0.45)
    for k in range(4):
        pocket(t, [(724 + 30 * k, 284), (734 + 30 * k, 284), (734 + 30 * k, 294), (724 + 30 * k, 294)], 30.0, depth=3.0, ch=1)
    parts = [mat(bevel(t, 0.6, 1), M['body'])]
    rail = tprism('rail', cp([(700, 198), (840, 198), (840, 216), (700, 216)], 2), 11.0, top=2, bot=0, ends=2)
    for k in range(9):
        cut(rail, box('c', X(708 + 15 * k + 7), X(708 + 15 * k), -14, 14, Z(206), Z(192)))
    parts.append(mat(bevel(rail, 0.3, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(886, 232), (910, 232), (896, 296), (872, 296)], sgn, 30.0, 0.5, M['stripe'], ch=0, bev=0.2))
    return join('Top', parts)

def build_orbs():
    out = []; glow = []
    for cx, cy, R in ((848, 420, 33.0), (780, 532, 23.0)):
        c = P(cx, cy)
        for sgn in (1, -1):
            bz = cyl('bez', c, R + 8.0, *yy(sgn, 24.0, 36.0), 'Y', 16)
            cut(bz, cyl('c', c, R - 1.0, *yy(sgn, 20, 40), 'Y', 16))
            out.append(mat(bevel(chamf_ring(bz, sgn), 0.5, 1), M['bare']))
            out.append(mat(bevel(cyl('bez2', c, R + 8.0, *yy(sgn, 22.0, 27.0), 'Y', 12), 0.5, 1), M['gm']))
            for k in range(6):
                a = 2 * pi * k / 6
                out.append(kpin((cx + (R + 4.5) / MMPX * cos(a), cy + (R + 4.5) / MMPX * sin(a)), sgn, 36.0, 1.8, M['an']))
            g = sphere('g', (c[0], sgn * 26.0, c[1]), R, 0.33)
            glow.append(mat(g, M['cyan']))
    coil = [(X(a), 30.0, Z(b)) for a, b in [(712, 470), (720, 420), (752, 380), (770, 400), (760, 452), (730, 470), (740, 500), (770, 512)]]
    glow.append(tube_path('coil', coil, 4.6, M['cyan'], 10))
    glow.append(tube_path('coil2', [(x, -y, z) for x, y, z in coil], 4.6, M['cyan'], 10))
    for x, y in ((712, 470), (770, 512)):
        for sgn in (1, -1):
            out.append(mat(bevel(cyl('cl', P(x, y), 7.0, *yy(sgn, 26.0, 32.0), 'Y', 12), 0.4, 1), M['gm']))
    return join('Orbs', out), join('GlowOrbs', glow)

def build_emitter():
    e = tprism('Emitter', cp([(834, 150), (880, 150), (896, 170), (896, 216), (834, 216)], 6), 14.0, top=6, bot=2, ends=4)
    parts = [mat(bevel(e, 0.5, 1), M['body'])]
    parts.append(mat(bevel(cyl('knob', P(880, 182), 11.0, 14, 21, 'Y', 16), 0.6, 1), M['gm']))
    parts.append(mat(bevel(tprism('base', cp([(826, 212), (900, 212), (900, 228), (826, 228)], 3), 16.0, top=3, bot=0, ends=3), 0.4, 1), M['gm']))
    return join('Emitter', parts)

# ------------------------------------------------------------------ mag, stock, pad, canister, trigger
def build_mag():
    m = oloft('Mag', [(X(656), Z(556), Z(696), 17.0, 4, 6), (X(806), Z(556), Z(700), 17.0, 4, 6)], crown=1.0)
    parts = [mat(bevel(m, 0.6, 1), M['an'])]
    for sgn in (1, -1):
        parts.append(kplate([(676, 600), (790, 600), (790, 680), (676, 680)], sgn, 17.0, 1.6, M['gm'], ch=6, rim=2.0, depth=1.0))
        parts.append(kpin((736, 654), sgn, 18.6, 3.0, M['bare']))
    return belt(join('Mag', parts), Z(590), Z(594), 2.5)

STOCK = [(930, 296), (1000, 276), (1180, 290), (1262, 300), (1262, 398), (1200, 470), (1110, 600), (1062, 660), (968, 662),
         (958, 622), (1010, 566), (996, 488), (944, 488), (920, 430)]
def build_stock():
    s = tprism('Stock', smooth(PP(STOCK), 1), 22.0, top=16, bot=10, ends=10)
    through(s, [(1010, 416), (1072, 404), (1094, 452), (1068, 512), (1028, 508), (1006, 462)], ch=10)   # thumbhole
    through(s, [(1110, 482), (1190, 420), (1206, 436), (1128, 500)], ch=4)                             # lightening slot
    pocket(s, [(960, 330), (1240, 330), (1240, 342), (960, 342)], 22.0, depth=2.4, ch=1)
    parts = [mat(bevel(s, 0.6, 1), M['body'])]
    for sgn in (1, -1):
        
        parts.append(kplate([(1176, 346), (1226, 346), (1118, 640), (1068, 640)], sgn, 22.4, 0.8, M['stripe'], ch=0, bev=0.2))
        parts.append(kplate([(944, 494), (1004, 494), (1012, 560), (962, 618), (944, 600)], sgn, 22.0, 2.0, M['rub'], ch=6, rim=2.0, depth=0.8))
        parts.append(kplate([(1140, 520), (1188, 470), (1214, 490), (1166, 548)], sgn, 22.0, 2.0, M['core'], ch=4))
        for x, y in ((1072, 340), (1230, 340), (1236, 372), (1218, 380)):
            parts.append(kpin((x, y), sgn, 22.0, 2.6, M['bare']))
    arm = oloft('arm', [(X(930), Z(282), Z(328), 26.0, 12, 5), (X(1000), Z(266), Z(326), 27.0, 14, 5), (X(1180), Z(282), Z(330), 26.0, 14, 5),
                        (X(1180), Z(290), Z(330), 23.0, 12, 5), (X(1250), Z(294), Z(334), 22.0, 11, 5)], crown=0.7, sh=0.4)   # raised grey top arm
    pocket(arm, [(1040, 300), (1100, 300), (1100, 312), (1040, 312)], 27.0, depth=2.5, ch=2)
    parts.append(mat(bevel(arm, 0.5, 1), M['core']))
    return belt(belt(join('Stock', parts), Z(420), Z(426), 4.0), Z(560), Z(566), 3.0)

def build_pad():
    p = tprism('Pad', cp([(1244, 286), (1300, 280), (1334, 300), (1320, 546), (1250, 546)], 8), 22.0, top=8, bot=8, ends=8)
    pocket(p, [(1262, 320), (1314, 320), (1308, 520), (1262, 520)], 22.0, depth=2.0, ch=6)
    parts = [mat(bevel(p, 0.6, 1), M['rub'])]
    parts.append(mat(bevel(tprism('hinge', cp([(1180, 252), (1220, 252), (1228, 290), (1180, 290)], 4), 14.0, top=4, bot=2, ends=3), 0.4, 1), M['gm']))
    return join('Pad', parts)

def build_can():
    a, b = (X(1036), 0, Z(250)), (X(1150), 0, Z(270))
    parts = [rod(a, (X(1060), 0, Z(254)), 24.0, M['bare'], 20), rod((X(1132), 0, Z(267)), b, 22.0, M['bare'], 20)]
    parts.append(rod((X(984), 0, Z(250)), (X(1036), 0, Z(250)), 6.0, M['gm'], 10))
    for x, y in ((1000, 236), (1180, 260)):
        parts.append(mat(bevel(tprism('clamp', cp([(x - 10, y), (x + 10, y), (x + 14, 300), (x - 14, 300)], 3), 10.0, top=3, bot=0, ends=2), 0.4, 1), M['gm']))
    glow = rod((X(1060), 0, Z(254)), (X(1132), 0, Z(267)), 21.0, M['cyan'], 20)
    return join('Can', parts), glow

def build_all():
    materials()
    O = {}
    O['Front'] = build_front(); O['Rods'] = build_rods(); O['Receiver'] = build_receiver(); O['Top'] = build_top(); log('upper')
    O['Orbs'], O['GlowOrbs'] = build_orbs(); O['Emitter'] = build_emitter()
    pan = tprism('GlowHolo', cp([(690, 100), (756, 100), (764, 116), (764, 180), (690, 190)], 4), 0.8, top=0, bot=0, ends=0)
    for v in pan.data.vertices:
        v.co.x, v.co.y = X(727) + v.co.y, (v.co.x - X(727))
    O['GlowHolo'] = mat(pan, M['cyan'])
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(145)), 1.5, X(727) - 1.2, X(727) + 1.2, 'X', 16), M['dot'])
    O['Mag'] = build_mag(); O['Stock'] = build_stock(); O['Pad'] = build_pad(); O['Can'], O['GlowCan'] = build_can(); log('lower')
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(930, 444), (944, 444), (950, 466), (940, 484), (932, 482), (936, 464)]), 1), 'Y', -3.2, 3.2), 0.4, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('ATOMIC AGE', 100), lambda u, v, s=sgn: (X(760) - s * u, s * 30.2, Z(256) + v)))
        d.append(place(text_mesh('NOVA WORKS  MK II', 70), lambda u, v, s=sgn: (X(800) - s * u, s * 30.2, Z(276) + v)))
        d.append(place(text_mesh('AA-7', 30), lambda u, v, s=sgn: (X(1120) - s * u, s * 26.2, Z(350) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(727), 1), round(Z(145), 1))
    return finish(O, 'AtomicAge', dict(Decals='Top', GlowHolo='Emitter', OpticDot='Emitter', GlowOrbs='Orbs'),
                  {'Trigger': P3(934, 444), 'Mag': P3(730, 556)})

run(build_all, 'atm')
